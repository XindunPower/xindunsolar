#!/usr/bin/env python3
"""Prepare page 6 Portuguese images.

Duomi gpt-image-2 only for English marketing/diagram overlays.
Product photos are compressed and renamed only.
Outputs stay in output/duomi/pt/ so they do not collide with other language tasks.
Marketing edits that fail layout checks are discarded and retried.
They are not replaced by drawing text onto the original.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import requests
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))

from page1_pt_images import (  # noqa: E402
    OUT,
    UA,
    assert_pt_progress_current,
    compress_only,
    encode_jpeg,
    image_mean_diff,
    run_duomi,
    size_for,
    slugify,
    unique_stem,
)

PAGE_NUM = 6

DUOMI_MAP: dict[tuple[int, int], str] = {
    (0, 0): (
        "This is a studio marketing banner of eight hybrid inverters and solar generators on a gold podium. "
        "Translate only the English overlay headline to Portuguese, keeping the two-line layout and the gold lettering: "
        "'What You Should Know About' → 'O que deve saber sobre'; "
        "'Hybrid Inverter Before Building Solar System?' → 'o inversor híbrido antes de construir o sistema solar?'. "
        "Keep every product, podium, beige background, and gold curves. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER, ALL IN ONE SOLAR GENERATOR, SPLIT PHASE INVERTER), "
        "the xindun logo, CE marks, LCD readings, or model markings. Do not redesign the poster."
    ),
    (1, 0): (
        "This is a night marketing banner of a white hybrid inverter and a white LiFePO4 battery against a clock/earth background. "
        "Translate only the English overlay headline to Portuguese: "
        "'24 Hours Backup Inverter' → 'Inversor de backup de 24 horas'. "
        "Keep the orange '24 Hours' box style if it still fits, both products, clock graphic, earth, and dark background. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER, LiFePO4 Lithium Battery), "
        "the xindun logo, CE marks, LCD readings, or battery specifications. Do not redesign."
    ),
    (2, 0): (
        "This is a studio marketing banner of eight inverters and solar generators on a round white podium against a light-blue background. "
        "Translate only the English overlay headline to Portuguese, keeping the two-line layout: "
        "'48 Volt' → '48 Volt'; "
        "'Off Grid Inverter' → 'Inversor off-grid'. "
        "Keep 48, every product, podium, and blue background. "
        "Do NOT change product casing text (ALL IN ONE SOLAR GENERATOR, HYBRID SOLAR INVERTER, SPLIT PHASE INVERTER), "
        "the xindun logo, CE/ISO marks, or LCD readings. Do not redesign."
    ),
    (3, 0): (
        "This is a daylight marketing banner of eight inverters in front of a house with rooftop solar panels. "
        "Translate only the English overlay headline to Portuguese, keeping the orange highlight on the middle phrase: "
        "'What Can 8KW Solar Hybrid Inverter Do?' → 'O que pode fazer o inversor solar híbrido 8KW?'. "
        "Keep 8KW, every inverter, the house, panels, lawn, and sky. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER, Low Frequency PV Inverter), "
        "the xindun logo, CE marks, LCD readings, or RGB ring. Do not redesign."
    ),
    (4, 0): (
        "This is a night marketing banner: a house, solar panels, a white hybrid inverter, a LiFePO4 battery, and a plug graphic. "
        "Translate only the English overlay headline to Portuguese, keeping the two-line layout and the red second line: "
        "'DOES THE SOLAR INVERTER' → 'O INVERSOR SOLAR'; "
        "'TURN OFF AT NIGHT?' → 'DESLIGA À NOITE?'. "
        "Keep the house, car, moon, panels, products, plug, lightning bolts, and night sky. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER, LiFePO4 Lithium Battery), "
        "the xindun logo, CE marks, LCD readings, or battery specifications. Do not redesign."
    ),
}

IMAGE_SOURCES = [
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/18/202512181628389949.jpg",
            "alt_pt": "sobre o inversor híbrido",
            "title_pt": "sobre o inversor híbrido",
            "stem": "sobre-o-inversor-hibrido",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/15/202507151500223519.jpg",
            "alt_pt": "inversor híbrido HFP",
            "title_pt": "inversor híbrido HFP",
            "stem": "inversor-hibrido-hfp",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/15/202510151404306156.jpg",
            "alt_pt": "inversor híbrido de fase dividida HU",
            "title_pt": "inversor híbrido de fase dividida HU",
            "stem": "inversor-hibrido-de-fase-dividida-hu",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/08/21/202508211412417185.jpg",
            "alt_pt": "inversor híbrido paralelo HP PLUS+",
            "title_pt": "inversor híbrido paralelo HP PLUS+",
            "stem": "inversor-hibrido-paralelo-hp-plus",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/08/21/202508211416117011.jpg",
            "alt_pt": "sobre o inversor híbrido LU",
            "title_pt": "sobre o inversor híbrido LU",
            "stem": "sobre-o-inversor-hibrido-lu",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/15/202507151505009158.jpg",
            "alt_pt": "inversor híbrido trifásico HDSX",
            "title_pt": "inversor híbrido trifásico HDSX",
            "stem": "inversor-hibrido-trifasico-hdsx",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/15/202507151709439605.jpg",
            "alt_pt": "inversor híbrido LF",
            "title_pt": "inversor híbrido LF",
            "stem": "inversor-hibrido-lf",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/21/202507211353482657.jpg",
            "alt_pt": "gerador solar tudo-em-um ESS",
            "title_pt": "gerador solar tudo-em-um ESS",
            "stem": "gerador-solar-tudo-em-um-ess",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/21/202507211107597731.jpg",
            "alt_pt": "gerador solar ESS-Li",
            "title_pt": "gerador solar ESS-Li",
            "stem": "gerador-solar-ess-li",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091544188167.jpg",
            "alt_pt": "inversor com backup de 24 horas",
            "title_pt": "inversor com backup de 24 horas",
            "stem": "inversor-com-backup-de-24-horas",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/18/202512181609357954.jpg",
            "alt_pt": "inversor off-grid de 48 volts",
            "title_pt": "inversor off-grid de 48 volts",
            "stem": "inversor-off-grid-de-48-volts",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091124155414.jpg",
            "alt_pt": "inversor HU de fase dividida de 48 volts",
            "title_pt": "inversor HU de fase dividida de 48 volts",
            "stem": "inversor-hu-de-fase-dividida-de-48-volts",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091124506499.jpg",
            "alt_pt": "inversor paralelo HP Plus+ de 48 volts",
            "title_pt": "inversor paralelo HP Plus+ de 48 volts",
            "stem": "inversor-paralelo-hp-plus-de-48-volts",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/06/21/202506211756314825.png",
            "alt_pt": "inversor off-grid HFP de 48 volts",
            "title_pt": "inversor off-grid HFP de 48 volts",
            "stem": "inversor-off-grid-hfp-de-48-volts",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/14/202507141551587220.jpg",
            "alt_pt": "inversor off-grid HFP-E de 48 volts",
            "title_pt": "inversor off-grid HFP-E de 48 volts",
            "stem": "inversor-off-grid-hfp-e-de-48-volts",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/18/202512181614417438.jpg",
            "alt_pt": "inversor trifásico HDSX de 48 volts",
            "title_pt": "inversor trifásico HDSX de 48 volts",
            "stem": "inversor-trifasico-hdsx-de-48-volts",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091125237036.jpg",
            "alt_pt": "inversor LU de fase dividida de 48 volts",
            "title_pt": "inversor LU de fase dividida de 48 volts",
            "stem": "inversor-lu-de-fase-dividida-de-48-volts",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/18/202512181616085997.jpg",
            "alt_pt": "inversor WF de 48 volts",
            "title_pt": "inversor WF de 48 volts",
            "stem": "inversor-wf-de-48-volts",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/18/202512181616422042.jpg",
            "alt_pt": "gerador solar ESS de 48 volts",
            "title_pt": "gerador solar ESS de 48 volts",
            "stem": "gerador-solar-ess-de-48-volts",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091013036397.jpg",
            "alt_pt": "inversor solar híbrido de 8 kw",
            "title_pt": "inversor solar híbrido de 8 kw",
            "stem": "inversor-solar-hibrido-de-8-kw",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/15/202507151500223519.jpg",
            "alt_pt": "inversor híbrido de 8 kw",
            "title_pt": "inversor híbrido de 8 kw",
            "stem": "inversor-hibrido-de-8-kw",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091015453907.jpg",
            "alt_pt": "inversor solar 8 kw",
            "title_pt": "inversor solar 8 kw",
            "stem": "inversor-solar-8-kw",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/15/202507151505009158.jpg",
            "alt_pt": "inversor trifásico de 8 kw",
            "title_pt": "inversor trifásico de 8 kw",
            "stem": "inversor-trifasico-de-8-kw",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/08/21/202508211416117011.jpg",
            "alt_pt": "inversor híbrido de fase dividida de 8 kw",
            "title_pt": "inversor híbrido de fase dividida de 8 kw",
            "stem": "inversor-hibrido-de-fase-dividida-de-8-kw",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091019088117.jpg",
            "alt_pt": "inversor solar de 8kw",
            "title_pt": "inversor solar de 8kw",
            "stem": "inversor-solar-de-8kw",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091020017762.jpg",
            "alt_pt": "inversor solar",
            "title_pt": "inversor solar",
            "stem": "inversor-solar",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/15/202507151709439605.jpg",
            "alt_pt": "inversor solar 8kw",
            "title_pt": "inversor solar 8kw",
            "stem": "inversor-solar-8kw",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091529333216.jpg",
            "alt_pt": "inversor 8 kw",
            "title_pt": "inversor 8 kw",
            "stem": "inversor-8-kw",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091038043837.jpg",
            "alt_pt": "caso de inversor solar híbrido de 8 kw",
            "title_pt": "caso de inversor solar híbrido de 8 kw",
            "stem": "caso-de-inversor-solar-hibrido-de-8-kw",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091057481969.jpg",
            "alt_pt": "o inversor solar desliga à noite",
            "title_pt": "o inversor solar desliga à noite",
            "stem": "o-inversor-solar-desliga-a-noite",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/15/202510151404306156.jpg",
            "alt_pt": "inversor solar de fase dividida",
            "title_pt": "inversor solar de fase dividida",
            "stem": "inversor-solar-de-fase-dividida",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/08/21/202508211412417185.jpg",
            "alt_pt": "inversor solar paralelo",
            "title_pt": "inversor solar paralelo",
            "stem": "inversor-solar-paralelo",
        },
    ],
]

IMAGE_LOG: list[dict] = []


def prepare_all() -> list[list[dict]]:
    assert_pt_progress_current()
    prepared_all: list[list[dict]] = []
    for article_idx, images in enumerate(IMAGE_SOURCES):
        prepared: list[dict] = []
        for img_idx, im in enumerate(images):
            stem = unique_stem(slugify(im["stem"]))
            ext = Path(im["src"]).suffix.lower() or ".jpg"
            if ext not in {".jpg", ".jpeg", ".png", ".webp", ".bmp"}:
                ext = ".jpg"
            local = OUT / f"_src_pt_p{PAGE_NUM}_a{article_idx}_i{img_idx}{ext}"
            if not local.exists() or local.stat().st_size == 0:
                rr = requests.get(im["src"], timeout=60, headers={"User-Agent": UA})
                rr.raise_for_status()
                local.write_bytes(rr.content)
            with Image.open(local) as pil:
                orig_wh = pil.size

            need_duomi = (article_idx, img_idx) in DUOMI_MAP
            method = "duomi" if need_duomi else "compress"
            duomi_path = None
            tagged = OUT / f"{stem}.jpg"
            marker = OUT / f"{stem}.method.json"
            reused = False
            if tagged.exists() and tagged.stat().st_size > 0 and tagged.stat().st_size <= 100 * 1024 and marker.exists():
                meta = json.loads(marker.read_text(encoding="utf-8"))
                with Image.open(tagged) as chk:
                    size_ok = chk.size == orig_wh
                expected = "duomi" if need_duomi else "compress"
                if size_ok and meta.get("method") == expected and meta.get("src") == im["src"]:
                    final = tagged
                    method = "duomi-reuse" if need_duomi else "compress-reuse"
                    duomi_path = meta.get("duomi_path")
                    reused = True
                    print(f"[img] reuse {tagged.name} method={method}", flush=True)
            if reused:
                pass
            elif need_duomi:
                size = size_for(*orig_wh)
                result = run_duomi(
                    im["src"],
                    DUOMI_MAP[(article_idx, img_idx)],
                    stem,
                    size,
                    orig_wh,
                    local,
                )
                if result is None:
                    raise RuntimeError(
                        f"Duomi failed layout checks for a{article_idx}_i{img_idx}; "
                        "refusing to publish an untranslated marketing image"
                    )
                final = result
                duomi_path = str(result)
            else:
                final = compress_only(local, stem, orig_wh)

            if final.stat().st_size > 100 * 1024:
                raise RuntimeError(f"image exceeds 100KB: {final}")
            with Image.open(final) as chk:
                if chk.size != orig_wh:
                    raise RuntimeError(f"image dimensions changed for {final}: {chk.size} vs {orig_wh}")

            stored_method = "duomi" if method.startswith("duomi") else "compress"
            marker.write_text(
                json.dumps(
                    {
                        "method": stored_method,
                        "src": im["src"],
                        "duomi_path": duomi_path,
                    },
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )

            entry = {
                "local": final,
                "alt_pt": im["alt_pt"],
                "title_pt": im["title_pt"],
                "src_orig": im["src"],
                "method": method,
                "duomi_path": duomi_path,
                "orig_wh": orig_wh,
            }
            IMAGE_LOG.append(
                {
                    "article": article_idx,
                    "img": img_idx,
                    **{k: (str(v) if k == "local" else v) for k, v in entry.items()},
                }
            )
            prepared.append(entry)
            print(
                f"[img] a{article_idx}_i{img_idx} method={method} -> {final.name} "
                f"{final.stat().st_size}b {orig_wh}",
                flush=True,
            )
        prepared_all.append(prepared)
    Path(f"/tmp/page{PAGE_NUM}_pt_image_log.json").write_text(
        json.dumps(IMAGE_LOG, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return prepared_all


if __name__ == "__main__":
    prepare_all()
    print(json.dumps(IMAGE_LOG, ensure_ascii=False, indent=2))
