# -*- coding: utf-8 -*-
"""Publish model pack 1.5.1 delta + signed latest.json/.sig for Linda 2.6.0.0 to Hugging Face."""
from __future__ import annotations

import base64
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

from cryptography.hazmat.primitives import serialization
from huggingface_hub import CommitOperationAdd, HfApi

ROOT = Path(r"D:\Linda_2600_Dev")
sys.path.insert(0, str(ROOT))
from linda_desktop.updater import validate_manifest, verify_signature  # noqa: E402

PACK_DIR = Path(r"D:\Linda_pack_1_5_1")
KEY_PATH = Path(r"C:\Users\ninja\Desktop\linda_signing.key")
SETUP_PATH = Path(r"C:\Users\ninja\Desktop\Linda_2.6.0.0\Linda-Setup.exe")
REPO_ID = "Lindarixon/Linda-Pro"
VER = "2.6.0.0"
PACK_VER = "1.5.1"

DELTA_PATHS = [
    "calibration/routing.json",
    "calibration/routing.with_lite.json",
    "calibration/token_heads_v2.json",
    "models/seg_v3/config.json",
    "models/seg_v3/dp.json",
    "models/seg_v3/onnx/model.onnx",
    "models/seg_v3/special_tokens_map.json",
    "models/seg_v3/summary.json",
    "models/seg_v3/tokenizer.json",
    "models/seg_v3/tokenizer_config.json",
]


def sha256_file(path: Path) -> tuple[int, str]:
    h = hashlib.sha256()
    size = 0
    with path.open("rb") as f:
        while chunk := f.read(1 << 20):
            h.update(chunk)
            size += len(chunk)
    return size, h.hexdigest()


def main() -> None:
    base = f"https://huggingface.co/{REPO_ID}/resolve/main/"
    raw_cur = urllib.request.urlopen(base + "latest.json", timeout=60).read()
    sig_cur = urllib.request.urlopen(base + "latest.json.sig", timeout=60).read()
    verify_signature(raw_cur, sig_cur)
    m = json.loads(raw_cur.decode("utf-8"))
    print(f"Verified current HF manifest: pack={m.get('version')} app={m.get('installer', {}).get('version')} files={len(m['files'])}")

    loc = json.loads((PACK_DIR / "latest.json").read_text(encoding="utf-8"))
    loc_map = {f["path"]: f for f in loc["files"]}

    # Build new files list on top of HF 1.5.0's 61 files (preserving tok_head_ru.npz, speed_conformal.json, etc.; excluding onnx/fp32_stable_v1)
    files_map = {f["path"]: dict(f) for f in m["files"]}
    for rel in DELTA_PATHS:
        assert rel in loc_map, f"missing in local 1.5.1 manifest: {rel}"
        fp = PACK_DIR / rel
        assert fp.is_file(), f"missing file on disk: {fp}"
        sz, digest = sha256_file(fp)
        assert sz == loc_map[rel]["size"] and digest == loc_map[rel]["sha256"], f"hash/size mismatch for {rel}"
        entry = dict(loc_map[rel])
        files_map[rel] = entry

    m["files"] = [files_map[k] for k in sorted(files_map)]
    assert len(m["files"]) == 68, f"expected 68 files, got {len(m['files'])}"

    setup_size, setup_sha = sha256_file(SETUP_PATH)
    dl_url = f"https://github.com/Lendarixon/Linda/releases/download/v{VER}/Linda-Setup.exe"
    head_req = urllib.request.Request(dl_url, method="HEAD")
    with urllib.request.urlopen(head_req, timeout=60) as resp:
        assert resp.status == 200, f"GitHub installer HEAD returned {resp.status}"

    m["version"] = PACK_VER
    m["released"] = "2026-11-28"
    m["min_app"] = VER
    m["installer"] = {
        "version": VER,
        "app_id": "B6D1E7F4-5E1C-4B8E-9D2A-4C8F0A11D0A1",
        "url": dl_url,
        "size": setup_size,
        "sha256": setup_sha,
    }
    m["notes"] = (
        "Linda-Pro 2.6.0.0 / weights 1.5.1: Fluent 2.0 UI overhaul, Ctrl+K Command Palette, "
        "one-pass ONNX span segmenter seg_v3 (Sentence F1 0.9538 across EN/PL/RU, ~183 ms/doc CPU), "
        "64-entry LRU check cache, humanizer quality guards, and updater prune_stale fix."
    )
    m["notes_i18n"] = {
        "en": "Linda-Pro 2.6.0.0 / weights 1.5.1: Fluent 2.0 UI overhaul, seg_v3 ONNX span segmenter (F1 0.9538), 64-entry LRU cache, humanizer guards.",
        "ru": "Linda-Pro 2.6.0.0 / веса 1.5.1: интерфейс Fluent 2.0, ONNX-сегментатор seg_v3 (F1 0,9538), LRU-кэш на 64 проверки, гварды гуманайзера.",
        "pl": "Linda-Pro 2.6.0.0 / wagi 1.5.1: interfejs Fluent 2.0, segmenter ONNX seg_v3 (F1 0,9538), pamięć LRU (64 wpisy), strażniki humanizatora.",
    }

    cl_entry = json.loads((ROOT / "CHANGELOG.json").read_text(encoding="utf-8"))[0]
    assert cl_entry["version"] == VER
    m["changelog"] = [cl_entry] + [e for e in m.get("changelog", []) if e.get("version") != VER]

    validate_manifest(m)
    new_raw = json.dumps(m, indent=1, ensure_ascii=False).encode("utf-8")
    key = serialization.load_pem_private_key(KEY_PATH.read_bytes(), password=None)
    sig_bytes = base64.b64encode(key.sign(new_raw))
    verify_signature(new_raw, sig_bytes)

    staging = ROOT / "tmp_hf_publish"
    staging.mkdir(parents=True, exist_ok=True)
    (staging / "latest.json").write_bytes(new_raw)
    (staging / "latest.json.sig").write_bytes(sig_bytes)

    api = HfApi()
    ops_delta = [
        CommitOperationAdd(path_in_repo=rel, path_or_fileobj=str(PACK_DIR / rel))
        for rel in DELTA_PATHS
    ]
    c1 = api.create_commit(
        REPO_ID,
        ops_delta,
        commit_message="Add seg_v3 ONNX segmenter and 1.5.1 calibration",
    )
    print("HF commit 1 (delta):", c1.commit_url)

    ops_manifest = [
        CommitOperationAdd(path_in_repo="latest.json", path_or_fileobj=str(staging / "latest.json")),
        CommitOperationAdd(path_in_repo="latest.json.sig", path_or_fileobj=str(staging / "latest.json.sig")),
    ]
    c2 = api.create_commit(
        REPO_ID,
        ops_manifest,
        commit_message=f"Signed update manifest: app {VER}, model pack {PACK_VER}",
    )
    print("HF commit 2 (manifest):", c2.commit_url)

    # Verify live HF manifest
    live_raw = urllib.request.urlopen(base + "latest.json", timeout=60).read()
    live_sig = urllib.request.urlopen(base + "latest.json.sig", timeout=60).read()
    verify_signature(live_raw, live_sig)
    live_m = json.loads(live_raw.decode("utf-8"))
    assert live_m["version"] == PACK_VER
    assert live_m["installer"]["version"] == VER
    print(f"VERIFIED LIVE HF: pack={live_m['version']} app={live_m['installer']['version']} files={len(live_m['files'])}")


if __name__ == "__main__":
    main()
