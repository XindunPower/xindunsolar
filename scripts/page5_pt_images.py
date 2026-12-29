#!/usr/bin/env python3
"""Prepare page 5 Portuguese images.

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

PAGE_NUM = 5

DUOMI_MAP: dict[tuple[int, int], str] = {
    (0, 0): (
        "This is a daylight marketing banner: a house with rooftop solar panels, eight white/black inverters "
        "in the foreground, a solar farm, and a wind turbine. Translate only the English overlay text to Portuguese, "
        "keeping the three-line headline layout and the gold 'Photovoltaic Power Converter' emphasis: "
        "'How to Choose the Right' → 'Como escolher o'; "
        "'Photovoltaic Power Converter' → 'conversor fotovoltaico certo'; "
        "'For Residential, Commercial & Industrial Applications' → "
        "'Para aplicações residenciais, comerciais e industriais'. "
        "Keep the house, panels, inverters, farm, turbine, sky, and grass. "
        "Do NOT change product casing text, the xindun logo, CE marks, or model markings. Do not redesign the poster."
    ),
    (1, 0): (
        "This is a studio marketing banner of three white inverters on a round white podium against a blue background. "
        "Translate only the English overlay headline to Portuguese: "
        "'10KW Split Phase Inverter' → 'Inversor de fase dividida 10KW'. "
        "Keep 10KW, the three products, podium, and blue background. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER, Low Frequency Inverter, SPLIT PHASE INVERTER), "
        "the xindun logo, or model markings. Do not redesign."
    ),
    (1, 1): (
        "This is a wiring diagram of three hybrid solar inverters in single-phase parallel. "
        "Translate only the English diagram labels to Portuguese: "
        "'Battery' → 'Bateria'; "
        "'Power Grid' → 'Rede elétrica'; "
        "'AC Loads' → 'Cargas CA'; "
        "'PV Array' → 'Matriz FV'. "
        "Keep L1, L2, N, plus/minus signs, wire colors, inverters, icons, and layout. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER), the xindun logo, or terminal markings. Do not redesign."
    ),
    (1, 2): (
        "This is a wiring diagram of three hybrid solar inverters in split-phase parallel. "
        "Translate only the English diagram labels to Portuguese: "
        "'Battery' → 'Bateria'; "
        "'Power Grid' → 'Rede elétrica'; "
        "'AC Loads' → 'Cargas CA'; "
        "'PV Array' → 'Matriz FV'. "
        "Keep L1, L2, N, plus/minus signs, wire colors, inverters, icons, and layout. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER), the xindun logo, or terminal markings. Do not redesign."
    ),
    (1, 3): (
        "This is a wiring diagram of three hybrid solar inverters in two-phase split-phase parallel, with P1 and P2 brackets. "
        "Translate only the English diagram labels to Portuguese: "
        "'Battery' → 'Bateria'; "
        "'Power Grid' → 'Rede elétrica'; "
        "'AC Loads' → 'Cargas CA'; "
        "'PV Array' → 'Matriz FV'. "
        "Keep P1, P2, L1, L2, N, plus/minus signs, wire colors, inverters, icons, and layout. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER), the xindun logo, or terminal markings. Do not redesign."
    ),
    (1, 4): (
        "This is a wiring diagram of three hybrid solar inverters in three-phase parallel. "
        "Translate only the English diagram labels to Portuguese: "
        "'Battery' → 'Bateria'; "
        "'Power Grid' → 'Rede elétrica'; "
        "'AC Loads' → 'Cargas CA'; "
        "'PV Array' → 'Matriz FV'. "
        "Keep U, V, W, L1, L2, L3, N, plus/minus signs, wire colors, inverters, icons, and layout. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER), the xindun logo, or terminal markings. Do not redesign."
    ),
    (1, 5): (
        "This is a single-phase system wiring diagram of a wall-mounted split-phase inverter. "
        "Translate only the English diagram labels to Portuguese: "
        "'Solar Panels' → 'Painéis solares'; "
        "'Battery' → 'Bateria'; "
        "'Power Grid' → 'Rede elétrica'; "
        "'AC Loads' → 'Cargas CA'. "
        "Keep L1, N, L2, 120V, 240V, wire colors, products, icons, and layout. "
        "Do NOT change product casing text (SPLIT PHASE INVERTER), the xindun logo, or battery label text. Do not redesign."
    ),
    (1, 6): (
        "This is a split-phase system wiring diagram of a wall-mounted split-phase inverter. "
        "Translate only the English diagram labels to Portuguese: "
        "'Solar Panels' → 'Painéis solares'; "
        "'Battery' → 'Bateria'; "
        "'Power Grid' → 'Rede elétrica'; "
        "'AC Loads' → 'Cargas CA'. "
        "Keep L1, N, L2, 120V, 240V, wire colors, products, icons, and layout. "
        "Do NOT change product casing text (SPLIT PHASE INVERTER), the xindun logo, or battery label text. Do not redesign."
    ),
    (1, 7): (
        "This is a single-phase system diagram with solar panels, a floor-standing inverter, a battery, a generator, "
        "and household loads. Translate only the English diagram labels to Portuguese: "
        "'Solar Panels' → 'Painéis solares'; "
        "'AC Input' → 'Entrada CA'; "
        "'or' → 'ou'; "
        "'Generator' → 'Gerador'; "
        "'Battery' → 'Bateria'; "
        "'AC Output' → 'Saída CA'; "
        "'Laptop' → 'Portátil'; "
        "'Printer' → 'Impressora'; "
        "'TV' → 'TV'; "
        "'Fans' → 'Ventoinhas'; "
        "'Water pump' → 'Bomba de água'. "
        "Keep the products, arrows, and layout. "
        "Do NOT change product casing text (Low Frequency Inverter, Pure Sine Wave), the xindun logo, or CE marks. Do not redesign."
    ),
    (1, 8): (
        "This is a split-phase system diagram with solar panels, a floor-standing inverter, a battery, grid/generator, "
        "and two AC load groups. Translate only the English diagram labels to Portuguese: "
        "'Solar Panels' → 'Painéis solares'; "
        "'Utility Grid' → 'Rede elétrica'; "
        "'OR' → 'OU'; "
        "'Generator' → 'Gerador'; "
        "'Battery' → 'Bateria'; "
        "'AC OUTPUT' → 'SAÍDA CA'; "
        "'AC Loads' → 'Cargas CA'. "
        "Keep L1, N, L2, 120V, 240V, products, arrows, and layout. "
        "Do NOT change product casing text (Low Frequency Inverter, Pure Sine Wave), the xindun logo, or battery label text. Do not redesign."
    ),
    (2, 0): (
        "This is a night marketing banner: a white inverter at left and a cutaway house with appliances at right. "
        "Translate only the English overlay headline to Portuguese, keeping the two-line layout and the green "
        "'3000 Watt' and 'Run a House?' emphasis: "
        "'Will 3000 Watt Pure Sine Wave Inverter' → 'Um inversor de onda senoidal pura de 3000 W'; "
        "'Run a House?' → 'consegue alimentar uma casa?'. "
        "Keep 3000, the inverter, house, appliances, waveform, and night background. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER), the xindun logo, CE marks, or LCD readings. Do not redesign."
    ),
    (3, 0): (
        "This is a marketing banner of a white LiFePO4 battery cabinet and a white hybrid inverter in front of a modern house. "
        "Translate only the English overlay headline to Portuguese: "
        "'Solar Battery Backup Inverter' → 'Inversor solar de backup com bateria'. "
        "Keep both products, the house, lawn, and sky. "
        "Do NOT change product casing text (LiFePO4 Lithium Battery, HYBRID SOLAR INVERTER), "
        "the xindun logo, CE marks, or model markings. Do not redesign."
    ),
    (4, 0): (
        "This is a studio marketing banner of eight inverters/solar generators in a row. "
        "Translate only the English overlay text to Portuguese: "
        "'12 Volt' → '12 Volt'; "
        "'220 Volt' → '220 Volt'; "
        "'INVERTER' → 'INVERSOR'. "
        "Keep the orange and blue voltage boxes, the white arc, products, and light-blue background. "
        "Do NOT change product casing text, logos, model numbers, or LCD readings. Do not redesign."
    ),
}

IMAGE_SOURCES = [
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/26/202512261347465141.jpg",
            "alt_pt": "conversor de energia fotovoltaica",
            "title_pt": "conversor de energia fotovoltaica",
            "stem": "conversor-de-energia-fotovoltaica",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/26/202512261348523657.jpg",
            "alt_pt": "casos de conversor de energia fotovoltaica",
            "title_pt": "casos de conversor de energia fotovoltaica",
            "stem": "casos-de-conversor-de-energia-fotovoltaica",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/06/21/202506211757093016.png",
            "alt_pt": "conversor fotovoltaico híbrido",
            "title_pt": "conversor fotovoltaico híbrido",
            "stem": "conversor-fotovoltaico-hibrido",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091124155414.jpg",
            "alt_pt": "conversor de energia solar",
            "title_pt": "conversor de energia solar",
            "stem": "conversor-de-energia-solar",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/06/21/202506211756314825.png",
            "alt_pt": "conversor fotovoltaico",
            "title_pt": "conversor fotovoltaico",
            "stem": "conversor-fotovoltaico",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091125487765.jpg",
            "alt_pt": "conversor de energia fotovoltaica trifásico",
            "title_pt": "conversor de energia fotovoltaica trifásico",
            "stem": "conversor-de-energia-fotovoltaica-trifasico",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091125237036.jpg",
            "alt_pt": "conversor fotovoltaico de fase dividida",
            "title_pt": "conversor fotovoltaico de fase dividida",
            "stem": "conversor-fotovoltaico-de-fase-dividida",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/18/202512181616085997.jpg",
            "alt_pt": "conversor de energia FV",
            "title_pt": "conversor de energia FV",
            "stem": "conversor-de-energia-fv",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/06/21/202506211757379506.jpg",
            "alt_pt": "conversor fotovoltaico lf",
            "title_pt": "conversor fotovoltaico lf",
            "stem": "conversor-fotovoltaico-lf",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091126518485.jpg",
            "alt_pt": "gerador fotovoltaico tudo-em-um",
            "title_pt": "gerador fotovoltaico tudo-em-um",
            "stem": "gerador-fotovoltaico-tudo-em-um",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/23/202512231811267150.jpg",
            "alt_pt": "inversor de fase dividida 10kw",
            "title_pt": "inversor de fase dividida 10kw",
            "stem": "inversor-de-fase-dividida-10kw",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141154031704.jpg",
            "alt_pt": "hu paralelo monofásico",
            "title_pt": "hu paralelo monofásico",
            "stem": "hu-paralelo-monofasico",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141155069284.jpg",
            "alt_pt": "inversor hu paralelo de fase dividida",
            "title_pt": "inversor hu paralelo de fase dividida",
            "stem": "inversor-hu-paralelo-de-fase-dividida",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141157382346.jpg",
            "alt_pt": "inversor paralelo bifásico de fase dividida",
            "title_pt": "inversor paralelo bifásico de fase dividida",
            "stem": "inversor-paralelo-bifasico-de-fase-dividida",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141155496791.jpg",
            "alt_pt": "inversor de fase dividida paralelo trifásico",
            "title_pt": "inversor de fase dividida paralelo trifásico",
            "stem": "inversor-de-fase-dividida-paralelo-trifasico",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/23/202512231759127889.jpg",
            "alt_pt": "inversor de fase dividida",
            "title_pt": "inversor de fase dividida",
            "stem": "inversor-de-fase-dividida",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141426036849.jpg",
            "alt_pt": "inversor de fase dividida 10kw lu",
            "title_pt": "inversor de fase dividida 10kw lu",
            "stem": "inversor-de-fase-dividida-10kw-lu",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2024/11/09/202411091606366102.jpg",
            "alt_pt": "inversor de fase dividida wf",
            "title_pt": "inversor de fase dividida wf",
            "stem": "inversor-de-fase-dividida-wf",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141432533866.jpg",
            "alt_pt": "inversor 10kw",
            "title_pt": "inversor 10kw",
            "stem": "inversor-10kw",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/23/202512231745238361.jpg",
            "alt_pt": "inversor de onda senoidal pura 3000 watt",
            "title_pt": "inversor de onda senoidal pura 3000 watt",
            "stem": "inversor-de-onda-senoidal-pura-3000-watt",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/20/202512201713589748.jpg",
            "alt_pt": "inversor solar de backup com bateria",
            "title_pt": "inversor solar de backup com bateria",
            "stem": "inversor-solar-de-backup-com-bateria",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/20/202512201646268458.jpg",
            "alt_pt": "inversor 12 volt 220 volt",
            "title_pt": "inversor 12 volt 220 volt",
            "stem": "inversor-12-volt-220-volt",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/20/202512201649052138.jpg",
            "alt_pt": "inversor hfp 12 220 volt",
            "title_pt": "inversor hfp 12 220 volt",
            "stem": "inversor-hfp-12-220-volt",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/20/202512201650119960.jpg",
            "alt_pt": "inversor lf 12 volt 220 volt",
            "title_pt": "inversor lf 12 volt 220 volt",
            "stem": "inversor-lf-12-volt-220-volt",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/20/202512201650488303.jpg",
            "alt_pt": "inversor df 220 volt",
            "title_pt": "inversor df 220 volt",
            "stem": "inversor-df-220-volt",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/20/202512201651201692.jpg",
            "alt_pt": "inversor ls 12 volt",
            "title_pt": "inversor ls 12 volt",
            "stem": "inversor-ls-12-volt",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/20/202512201652418130.jpg",
            "alt_pt": "inversor wf 220 volt",
            "title_pt": "inversor wf 220 volt",
            "stem": "inversor-wf-220-volt",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/20/202512201653434694.jpg",
            "alt_pt": "inversor wd 12 volt 220 volt",
            "title_pt": "inversor wd 12 volt 220 volt",
            "stem": "inversor-wd-12-volt-220-volt",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/20/202512201655539810.jpg",
            "alt_pt": "gerador solar ess-li 220 volt",
            "title_pt": "gerador solar ess-li 220 volt",
            "stem": "gerador-solar-ess-li-220-volt",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/20/202512201656447609.jpg",
            "alt_pt": "gerador solar 12 volt 220 volt",
            "title_pt": "gerador solar 12 volt 220 volt",
            "stem": "gerador-solar-12-volt-220-volt",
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
