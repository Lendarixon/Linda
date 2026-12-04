# -*- coding: utf-8 -*-
"""Update C:/Users/ninja/Desktop/gh_pages_site for Linda 2.6.0.0 + model pack 1.5.1."""
from __future__ import annotations

import io
import json
import re
from pathlib import Path

SITE = Path(r"C:\Users\ninja\Desktop\gh_pages_site")
DATE = "2026-11-28"
APP = "2.6.0.0"
PACK = "1.5.1"
SETUP_SHA = "2fbefefe4c9954c2bc7ff59a12e58d14d4e134dc565de3b48ca123f91de6dcf3"
SETUP_SIZE_EN = "509,317,627"
SETUP_SIZE_SP = "509 317 627"


def rd(p: str) -> str:
    return io.open(SITE / p, encoding="utf-8", newline="").read()


def wr(p: str, s: str) -> None:
    io.open(SITE / p, "w", encoding="utf-8", newline="").write(s)


def sub1(text: str, old: str, new: str, label: str = "") -> str:
    n = text.count(old)
    assert n == 1, f"{label}: expected 1 of {old[:80]!r}, found {n}"
    return text.replace(old, new)


def update_news() -> None:
    news = json.loads(rd("news.json"))
    if news and news[0].get("date") == DATE and APP in news[0].get("title", ""):
        print("news.json already updated")
        return
    title = {
        "en": f"Linda {APP} + models {PACK} — Fluent 2.0 UI, one-pass Segmenter v3, 64-entry LRU cache",
        "ru": f"Linda {APP} + модели {PACK} — интерфейс Fluent 2.0, Segmenter v3 и LRU-кэш",
        "pl": f"Linda {APP} + modele {PACK} — interfejs Fluent 2.0, Segmenter v3 i pamięć LRU",
    }
    text = {
        "en": (
            "• Fluent 2.0 interface overhaul: dark, light and high-contrast themes, Ctrl+K Command Palette, "
            "quick EN/PL/RU sample bar, Segmenter v3 / Cached badges, and word-level diff toggle in Humanizer.\n"
            "• Model pack 1.5.1: one-pass ONNX span segmenter seg_v3 (563 MB, Sentence F1@0.5 0.9538 across EN/PL/RU, "
            "DP pure-human FPR 4.55%, ~183 ms/doc on CPU) plus token_heads_v2.\n"
            "• Engine optimizations: automatic routing to seg_v3 in Pro auto mode and a thread-safe 64-entry LRU check cache.\n"
            "• Humanizer quality guards (meta-prefix stripping, markdown-injection guard, EN/PL/RU glued-word guards) "
            "and updater prune_stale() fix preserving manifest-owned onnx/fp32_stable_v1 directories."
        ),
        "ru": (
            "• Обновление интерфейса в стиле Fluent 2.0: тёмная, светлая и контрастная темы, палитра команд Ctrl+K, "
            "быстрые примеры EN/PL/RU, плашки Segmenter v3 / Cached и режим word-diff в гуманайзере.\n"
            "• Пакет моделей 1.5.1: однопроходный ONNX-сегментатор seg_v3 (563 МБ, Sentence F1@0.5 0,9538 по EN/PL/RU, "
            "FPR на чистых текстах людей 4,55%, ~183 мс/док на CPU) и token_heads_v2.\n"
            "• Оптимизация движка: автовыбор seg_v3 в режиме Pro auto и потокобезопасный LRU-кэш проверок на 64 записи.\n"
            "• Гварды качества гуманайзера (очистка мета-префиксов, защита от markdown-инъекций и склеенных слов EN/PL/RU) "
            "и исправление prune_stale(), сохраняющее каталоги onnx/fp32_stable_v1 при обновлении моделей."
        ),
        "pl": (
            "• Odświeżony interfejs Fluent 2.0: motywy ciemny, jasny i wysokiego kontrastu, paleta poleceń Ctrl+K, "
            "szybkie przykłady EN/PL/RU, etykiety Segmenter v3 / Cached oraz podgląd różnic słów w humanizatorze.\n"
            "• Pakiet modeli 1.5.1: jednoprzebiegowy segmenter ONNX seg_v3 (563 MB, Sentence F1@0.5 0,9538 dla EN/PL/RU, "
            "FPR na tekstach ludzkich 4,55%, ~183 ms/dok na CPU) oraz token_heads_v2.\n"
            "• Optymalizacje silnika: automatyczne kierowanie do seg_v3 w trybie Pro auto i pamięć podręczna LRU na 64 sprawdzenia.\n"
            "• Strażniki jakości humanizatora (usuwanie metaprefiksów, ochrona przed wstrzykiwaniem markdown i sklejonymi słowami EN/PL/RU) "
            "oraz poprawka prune_stale() chroniąca katalogi onnx/fp32_stable_v1 podczas aktualizacji."
        ),
    }
    entry = {
        "date": DATE,
        "title": title["en"],
        "text": text["en"],
        "title_i18n": title,
        "text_i18n": text,
    }
    news.insert(0, entry)
    wr("news.json", json.dumps(news, indent=1, ensure_ascii=False))


def update_updates_pages() -> None:
    specs = {
        "updates.html": {
            "kicker": "Linda Detector · Current Windows release",
            "old_summary": (
                "Models folder space from the real pack size. Model pack 1.5.0 is unchanged: about 5.8 GB for Assay "
                "(English plus Polish/Russian networks), 0.3 GB for Loupe. The installer is not code-signed yet, so "
                "SmartScreen may show a notice; compare the SHA-256: "
                "<code>5cf7807cef544ddde806414d437ee53ce81017721230d26432aad0a5839d687d</code>"
            ),
            "new_summary": (
                f"Fluent 2.0 interface overhaul (Ctrl+K Command Palette, quick samples, word-diff in Humanizer), "
                f"model pack {PACK} with one-pass ONNX span segmenter seg_v3 (Sentence F1 0.9538 across EN/PL/RU), "
                f"64-entry LRU check cache, and updater fixes. The installer is not code-signed yet, so SmartScreen "
                f"may show a notice; compare the SHA-256: <code>{SETUP_SHA}</code>"
            ),
            "new_li": (
                "<li>Fluent 2.0 interface overhaul: dark, light and high-contrast themes, Ctrl+K Command Palette, "
                "quick EN/PL/RU sample bar, Segmenter v3 / Cached badges, and word-level diff toggle in Humanizer.</li>"
                "<li>Model pack 1.5.1: one-pass ONNX span segmenter seg_v3 (563 MB, Sentence F1@0.5 0.9538 across EN/PL/RU, "
                "DP pure-human FPR 4.55%, ~183 ms/doc on CPU) and token_heads_v2.</li>"
                "<li>Engine and humanizer optimizations: auto-routing to seg_v3 in Pro auto mode, 64-entry LRU cache, "
                "meta-prefix and glued-word guards, and updater prune_stale() fix for onnx/fp32_stable_v1.</li>"
            ),
            "arch_title": "Linda 2.5.0.6 — models folder space from the real pack size",
            "dl": f"Download {APP}",
            "old_dl": "Download 2.5.0.6",
            "full": "Full release notes",
            "arch_marker": '<h2 class="archive-title">Previous releases</h2><p class="note">New release notes are available in English, Russian and Polish; older entries remain in English.</p>',
        },
        "updates-ru.html": {
            "kicker": "Linda Detector · Текущий выпуск для Windows",
            "old_summary": None,
            "new_summary": (
                f"Интерфейс Fluent 2.0 (палитра Ctrl+K, быстрые примеры, word-diff в гуманайзере), "
                f"пакет моделей {PACK} с однопроходным ONNX-сегментатором seg_v3 (Sentence F1 0,9538 по EN/PL/RU), "
                f"LRU-кэш на 64 проверки и исправления обновления. Установщик пока не подписан кодом, поэтому "
                f"SmartScreen может показать предупреждение; сверьте SHA-256: <code>{SETUP_SHA}</code>"
            ),
            "new_li": (
                "<li>Интерфейс Fluent 2.0: тёмная, светлая и контрастная темы, палитра команд Ctrl+K, быстрые примеры "
                "EN/PL/RU, плашки Segmenter v3 / Cached и word-diff в гуманайзере.</li>"
                "<li>Пакет моделей 1.5.1: однопроходный ONNX-сегментатор seg_v3 (563 МБ, Sentence F1@0.5 0,9538 по EN/PL/RU, "
                "FPR 4,55%, ~183 мс/док на CPU) и token_heads_v2.</li>"
                "<li>Оптимизация движка и гуманайзера: автовыбор seg_v3, LRU-кэш на 64 проверки, гварды склеенных слов "
                "и исправление prune_stale() для каталогов onnx/fp32_stable_v1.</li>"
            ),
            "arch_title": "Linda 2.5.0.6 — проверка места для папки моделей по реальному размеру пакета",
            "dl": f"Скачать {APP}",
            "old_dl": "Скачать 2.5.0.6",
            "full": "Полный список изменений",
            "arch_marker": '<h2 class="archive-title">Предыдущие выпуски</h2><p class="note">Новые примечания доступны на английском, русском и польском; старые записи остаются на английском.</p>',
        },
        "updates-pl.html": {
            "kicker": "Linda Detector · Aktualne wydanie Windows",
            "old_summary": None,
            "new_summary": (
                f"Interfejs Fluent 2.0 (paleta Ctrl+K, szybkie przykłady, word-diff w humanizatorze), "
                f"pakiet modeli {PACK} z jednoprzebiegowym segmenterem ONNX seg_v3 (Sentence F1 0,9538 dla EN/PL/RU), "
                f"pamięć podręczna LRU (64 wpisy) i poprawki aktualizacji. Instalator nie jest jeszcze podpisany kodem, "
                f"więc SmartScreen może wyświetlić ostrzeżenie; porównaj SHA-256: <code>{SETUP_SHA}</code>"
            ),
            "new_li": (
                "<li>Interfejs Fluent 2.0: motywy ciemny, jasny i wysokiego kontrastu, paleta poleceń Ctrl+K, "
                "szybkie przykłady EN/PL/RU, etykiety Segmenter v3 / Cached oraz podgląd różnic słów w humanizatorze.</li>"
                "<li>Pakiet modeli 1.5.1: jednoprzebiegowy segmenter ONNX seg_v3 (563 MB, Sentence F1@0.5 0,9538 dla EN/PL/RU, "
                "FPR 4,55%, ~183 ms/dok na CPU) oraz token_heads_v2.</li>"
                "<li>Optymalizacje silnika i humanizatora: automatyczne kierowanie do seg_v3, pamięć LRU (64 wpisy), "
                "strażniki sklejonych słów i poprawka prune_stale() dla katalogów onnx/fp32_stable_v1.</li>"
            ),
            "arch_title": "Linda 2.5.0.6 — sprawdzanie miejsca na folder modeli według rzeczywistego rozmiaru pakietu",
            "dl": f"Pobierz {APP}",
            "old_dl": "Pobierz 2.5.0.6",
            "full": "Pełna lista zmian",
            "arch_marker": '<h2 class="archive-title">Poprzednie wydania</h2><p class="note">Nowe listy zmian są dostępne po angielsku, polsku i rosyjsku; starsze wpisy pozostają po angielsku.</p>',
        },
    }

    for fn, sp in specs.items():
        s = rd(fn)
        if f"<h2>{APP}</h2>" in s:
            print(f"{fn} already updated")
            continue
        cur_start = '<article class="release-current">'
        cur_end = "</article>"
        i0 = s.index(cur_start)
        i1 = s.index(cur_end, i0) + len(cur_end)
        old_block = s[i0:i1]
        ul_start = old_block.index('<ul class="release-changes">')
        ul_end = old_block.index("</ul>", ul_start) + len("</ul>")
        old_ul = old_block[ul_start:ul_end]

        new_block = (
            f'<article class="release-current"><div class="release-heading"><div>'
            f'<span class="release-kicker">{sp["kicker"]}</span><h2>{APP}</h2>'
            f'<time datetime="{DATE}">28.11.2026</time></div>'
            f'<a class="btn acc" href="https://github.com/Lendarixon/Linda/releases/latest/download/Linda-Setup.exe">{sp["dl"]}</a></div>'
            f'<p class="release-summary">{sp["new_summary"]}</p>'
            f'<details class="release-details"><summary>{sp["full"]}</summary>'
            f'<ul class="release-changes">{sp["new_li"]}</ul></details></article>'
        )
        arch_entry = f'<details class="release-archive"><summary><time>2026-11-25</time><span>{sp["arch_title"]}</span></summary>{old_ul}</details>'
        s = s[:i0] + new_block + s[i1:]
        s, cnt = re.subn(r'(<h2 class="archive-title">[^<]*</h2><p class="note">[^<]*</p>)', lambda m: m.group(1) + arch_entry, s, count=1)
        assert cnt == 1, f"{fn}: archive-title marker not found"
        wr(fn, s)


def update_versions_and_trust() -> None:
    for fn in ("versions.html", "versions-ru.html", "versions-pl.html"):
        s = rd(fn)
        s = s.replace("2.5.0.6", APP).replace("1.5.0", PACK)
        wr(fn, s)

    trust_dates = {
        "trust.html": ("25 November 2026", "28 November 2026"),
        "trust-ru.html": ("25 ноября 2026", "28 ноября 2026"),
        "trust-pl.html": ("25 listopada 2026", "28 listopada 2026"),
    }
    for fn, (old_d, new_d) in trust_dates.items():
        s = rd(fn)
        s = s.replace(old_d, new_d)
        s = s.replace("v2.5.0.6", f"v{APP}")
        s = s.replace("2.5.0.6", APP)
        s = s.replace("1.5.0", PACK)
        s = s.replace("509,299,108", SETUP_SIZE_EN).replace("509 299 108", SETUP_SIZE_SP)
        s = s.replace("5cf7807cef544ddde806414d437ee53ce81017721230d26432aad0a5839d687d", SETUP_SHA)
        wr(fn, s)

    for fn in ("demo.html", "benchmark-brief.html"):
        s = rd(fn)
        s = s.replace("2.5.0.6", APP).replace("1.5.0", PACK)
        wr(fn, s)

    for fn in ("detector-results.html", "detector-results-ru.html", "detector-results-pl.html",
               "results.html", "results-ru.html", "results-pl.html"):
        s = rd(fn)
        s = s.replace("Linda Assay</span> 1.5.0", f"Linda Assay</span> {PACK}")
        s = s.replace("1.5.0", PACK)
        wr(fn, s)


def main() -> None:
    update_news()
    update_updates_pages()
    update_versions_and_trust()
    print("SITE UPDATE COMPLETE")


if __name__ == "__main__":
    main()
