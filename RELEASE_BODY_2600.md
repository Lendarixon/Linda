# Linda 2.6.0.0 — 28 November 2026

Windows app 2.6.0.0 with model pack **1.5.1**: a Fluent 2.0 interface overhaul, the one-pass ONNX span segmenter `seg_v3`, a 64-entry LRU detection cache, humanizer quality guards, and updater fixes.

Only the installer (`Linda-Setup.exe`) is attached to this release; the source code archives are added automatically by GitHub.

## What is new
- **Fluent 2.0 interface overhaul**: updated dark, light, and high-contrast themes, `Ctrl+K` Command Palette, quick EN/PL/RU sample bar, `Segmenter v3` / `Cached` badges, and word-level diff toggle in Humanizer. Verified across all pages, themes, and languages (`en` / `ru` / `pl`) with table, contrast, alignment, and keyboard navigation fixes.
- **Model pack 1.5.1 (`seg_v3` + `token_heads_v2`)**: one-pass ONNX span segmenter (`563 MB`, opset 17). On the 60-document dev evaluation (20 EN, 20 PL, 20 RU, CPU 4 threads): Sentence F1@0.5 `0.9538` (EN `0.8702`, PL `0.9396`, RU `0.9946`), DP Pure-Human FPR `4.55%` (1/22), `183 ms/doc`.
- **Engine optimizations**: automatic routing to `seg_v3` in Pro `auto` mode, thread-safe 64-entry LRU detection cache (`sha256` key, `no_cache` bypass, `cached` indicator), and proper segmenter resource cleanup on `unload()`.
- **Humanizer quality guards**: meta-wrapper stripping, markdown-injection guard, Latin/Cyrillic glued-word guards, and natural edit-distance candidate selection (`~0.68` similarity).

## Bug fixes
- Fixed `updater.prune_stale()` deleting manifest-owned `onnx/<bucket>/<model>` directories (such as `onnx/fp32_stable_v1`) right after applying a model update.
- Fixed table header width, horizontal overflow in History, Contrast/Light theme active-state contrast, statusbar symmetry, and `Ctrl+K` keyboard navigation in the desktop shell.

## Licence and packs
Personal non-commercial use is free; commercial use and optional Trace and Humanizer packs require a licence key. Models download from Hugging Face `Lindarixon/Linda-Pro` (pack **1.5.1**).

## Limits
Silent uninstall (`/SILENT`) always preserves downloaded models, settings and licence keys by design. External PL set (SMIGIEL/PolEval 2025, CC BY-4.0, n=6934 humans): FPR 2.86% — short prose is the known weak spot. RU token F1 at the fixed 0.20 threshold is conservative — read the AUC.

**SHA-256 of Linda-Setup.exe:** 2fbefefe4c9954c2bc7ff59a12e58d14d4e134dc565de3b48ca123f91de6dcf3

Windows may show a SmartScreen notice because the installer is not code-signed yet: choose More info, then Run anyway.
