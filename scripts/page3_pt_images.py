#!/usr/bin/env python3
"""Prepare page 3 Portuguese images.

Duomi gpt-image-2 only for English marketing/diagram overlays.
Product photos and install collages are compressed and renamed only.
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

PAGE_NUM = 3

DUOMI_MAP: dict[tuple[int, int], str] = {
    (0, 0): (
        "This is a daylight marketing banner: six white/black inverters in a row, solar panels, "
        "a wind turbine, a transmission tower, trees, and a bright sun. "
        "Translate only the English overlay headline to Portuguese, keeping the same three-line layout "
        "and the large gold '5000 Watt' emphasis: "
        "'What Can Run Off a' → 'O que um'; "
        "'5000 Watt' → '5000 Watt'; "
        "'Power Converter?' → 'conversor pode alimentar?'. "
        "Keep 5000, the question mark, products, solar panels, wind turbine, tower, trees, and sun. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER, SOLAR CHARGE INVERTER), "
        "the xindun logo, CE marks, or model markings. Do not add or remove objects. Do not redesign the poster."
    ),
    (1, 0): (
        "This is a day-and-night diagram banner: solar panel at left, white inverter in the center, "
        "grid towers at right, a house below, a white battery, and yellow arrows. "
        "Translate only the English overlay headline and the three diagram labels to Portuguese: "
        "'Can inverter run only on sun panel?' → 'O inversor pode funcionar só com painel solar?'; "
        "'Sun Panel' → 'Painel solar'; "
        "'Grid' → 'Rede'; "
        "'Battery' → 'Bateria'. "
        "Keep 'sun panel' highlighted in yellow if possible, and keep the question mark, arrows, "
        "inverter, battery, houses, panels, towers, sun, and moon. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER, LiFePO4 Lithium Battery), "
        "the xindun logo, or CE marks. Do not redesign."
    ),
    (2, 0): (
        "This is a marketing infographic with solar panel rows, a white inverter, a white lithium battery, "
        "a line chart, and a bar chart. Translate only the English overlay text to Portuguese, "
        "keeping every number unchanged: "
        "'How to do' → 'Como fazer o'; "
        "'Inverter Battery Size Calculation' → 'cálculo do tamanho da bateria do inversor'; "
        "'to Choose the Right Lithium Battery?' → 'para escolher a bateria de lítio certa?'; "
        "'Inverter Output Power' → 'Potência de saída do inversor'; "
        "'Battery Capacity in kWh' → 'Capacidade da bateria em kWh'. "
        "Keep 10kW, 5KWh, 10KWh, 15KWh, the charts, products, and solar-farm background. "
        "Do NOT change product casing text (LiFePO4 Lithium Battery), the xindun logo, or CE marks. "
        "Do not redesign."
    ),
    (3, 0): (
        "This is a daylight marketing banner: solar panels, a white hybrid inverter, a white lithium battery, "
        "mountains, trees, and a transmission tower. "
        "Translate only the English overlay headline to Portuguese, keeping the two-line layout "
        "and the yellow second line: "
        "'What Is a' → 'O que é um'; "
        "'Split Phase Parallel Hybrid Inverter?' → 'inversor híbrido paralelo de fase dividida?'. "
        "Keep the question mark, products, panels, mountains, and tower. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER, LiFePO4 Lithium Battery), "
        "the xindun logo, or CE marks. Do not redesign."
    ),
    (4, 0): (
        "This is a night marketing banner of a house with rooftop solar panels, a white inverter, "
        "a white battery, a refrigerator, a TV, and a glowing bulb. "
        "Translate only the English overlay headline and subtitle to Portuguese: "
        "'Solar Inverter and Battery for Home' → 'Inversor solar e bateria para casa'; "
        "'Stable Power, Day & Night' → 'Energia estável, dia e noite'. "
        "Keep the house, moon, products, appliances, wiring arrows, and night sky. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER, LiFePO4 Lithium Battery), "
        "the xindun logo, or CE marks. Do not redesign."
    ),
}

IMAGE_SOURCES = [
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/24/202601241659115926.jpg",
            "alt_pt": "conversor de energia de 5000 watts",
            "title_pt": "conversor de energia de 5000 watts",
            "stem": "conversor-de-energia-de-5000-watts",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/24/202601241700361463.jpg",
            "alt_pt": "conversor hfp de 5000 watts",
            "title_pt": "conversor hfp de 5000 watts",
            "stem": "conversor-hfp-de-5000-watts",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/24/202601241701207934.jpg",
            "alt_pt": "conversor de energia lu de fase dividida",
            "title_pt": "conversor de energia lu de fase dividida",
            "stem": "conversor-de-energia-lu-de-fase-dividida",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/24/202601241702338686.jpg",
            "alt_pt": "conversor de energia wf 5000 watts",
            "title_pt": "conversor de energia wf 5000 watts",
            "stem": "conversor-de-energia-wf-5000-watts",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/24/202601241704337778.jpg",
            "alt_pt": "conversor lf de 5000 watts",
            "title_pt": "conversor lf de 5000 watts",
            "stem": "conversor-lf-de-5000-watts",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/24/202601241712586945.jpg",
            "alt_pt": "conversor de energia tudo-em-um ess-li 5000 watts",
            "title_pt": "conversor de energia tudo-em-um ess-li 5000 watts",
            "stem": "conversor-de-energia-tudo-em-um-ess-li-5000-watts",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/24/202601241715091918.jpg",
            "alt_pt": "conversor solar ess de 5000 watts",
            "title_pt": "conversor solar ess de 5000 watts",
            "stem": "conversor-solar-ess-de-5000-watts",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/24/202601241649054608.jpg",
            "alt_pt": "inversor de painel solar",
            "title_pt": "inversor de painel solar",
            "stem": "inversor-de-painel-solar",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/23/202601231503001875.jpg",
            "alt_pt": "cálculo do tamanho da bateria do inversor",
            "title_pt": "cálculo do tamanho da bateria do inversor",
            "stem": "calculo-do-tamanho-da-bateria-do-inversor",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/22/202601221743309376.jpg",
            "alt_pt": "inversor híbrido paralelo de fase dividida",
            "title_pt": "inversor híbrido paralelo de fase dividida",
            "stem": "inversor-hibrido-paralelo-de-fase-dividida",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/16/202601161559208083.jpg",
            "alt_pt": "inversor solar e bateria para casa",
            "title_pt": "inversor solar e bateria para casa",
            "stem": "inversor-solar-e-bateria-para-casa",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/16/202601161601195480.jpg",
            "alt_pt": "caso de inversor solar e bateria para casa",
            "title_pt": "caso de inversor solar e bateria para casa",
            "stem": "caso-de-inversor-solar-e-bateria-para-casa",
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
