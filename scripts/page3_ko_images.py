#!/usr/bin/env python3
"""Prepare page 3 Korean images.

Duomi gpt-image-2 only for English marketing/diagram overlays.
Product photos and the home install collage are compressed and renamed only.
Outputs stay in output/duomi/ko/ so they do not collide with other language tasks.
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

from page1_ko_images import (  # noqa: E402
    OUT,
    assert_ko_progress_current,
    compress_only,
    filename_from_alt,
    run_duomi,
    size_for,
    unique_stem,
)

UA = "Mozilla/5.0 (compatible; XindunKoreanBot/1.0)"
PAGE_NUM = 3

DUOMI_MAP: dict[tuple[int, int], str] = {
    (0, 0): (
        "This is a daylight marketing banner: wind turbine, solar panels, a house, six inverters, "
        "a transmission tower, trees, and grass. "
        "Translate only the three-line English overlay headline to Korean, keeping the same layout "
        "and the large yellow middle line: "
        "'What Can Run Off a' → '5000와트 전력 변환기로'; "
        "'5000 Watt' → '무엇을 구동할'; "
        "'Power Converter?' → '수 있을까요?'. "
        "Keep the products, solar panels, wind turbine, house, tower, trees, and landscape exactly. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER, SPLIT PHASE INVERTER, "
        "Low Frequency Inverter, ENERGY STORAGE SYSTEM, ALL IN ONE SOLAR GENERATOR), "
        "the xindun logo, CE marks, or LCD readings. Do not add or remove objects. Do not redesign the poster."
    ),
    (1, 0): (
        "This is a split day-and-night marketing diagram: solar panel and house on the left, "
        "grid towers and houses on the right, a white inverter in the center, and a white battery below. "
        "Translate only the English overlay headline and the three labels to Korean: "
        "'Can inverter run only on sun panel?' → '인버터는 태양광 패널만으로 운전할 수 있을까요?'; "
        "'Sun Panel' → '태양광 패널'; "
        "'Grid' → '계통'; "
        "'Battery' → '배터리'. "
        "Keep the yellow highlight on the solar-panel wording if possible, the arrows, products, houses, "
        "sun, moon, and power towers. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER, LiFePO4 Lithium Battery), "
        "the xindun logo, or CE marks. Do not redesign."
    ),
    (2, 0): (
        "This is a marketing diagram banner with solar panels, a white inverter, a white lithium battery, "
        "a power curve, and three capacity bars. "
        "Translate only the English overlay text to Korean, keeping every number unchanged "
        "and keeping the same three-line headline with the yellow emphasis on the middle line: "
        "'How to do' → '어떻게 계산할까요'; "
        "'Inverter Battery Size Calculation' → '인버터 배터리 용량'; "
        "'to Choose the Right Lithium Battery?' → '알맞은 리튬 배터리를 고르려면?'; "
        "'Inverter Output Power' → '인버터 출력 전력'; "
        "'Battery Capacity in kWh' → '배터리 용량(kWh)'. "
        "Keep 10kW, 5KWh, 10KWh, and 15KWh exactly, and keep the curve, bars, panels, and products. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER, LiFePO4 Lithium Battery), "
        "the xindun logo, CE marks, or LCD readings. Do not redesign."
    ),
    (3, 0): (
        "This is a daylight marketing banner: solar panels, mountains, a white inverter, a white battery, "
        "and a transmission tower. "
        "Translate only the two-line English overlay headline to Korean, keeping the yellow second line: "
        "'What Is a' → '스플릿 페이즈'; "
        "'Split Phase Parallel Hybrid Inverter?' → '병렬 하이브리드 인버터란?'. "
        "Keep the products, solar panels, mountains, tower, grass, and sky exactly. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER, LiFePO4 Lithium Battery), "
        "the xindun logo, CE marks, or LCD readings. Do not redesign."
    ),
    (4, 0): (
        "This is a night marketing banner of a house with rooftop solar panels, a cutaway wall showing "
        "a white inverter and a white battery, plus a refrigerator and household loads. "
        "Translate only the two English overlay lines to Korean: "
        "'Solar Inverter and Battery for Home' → '가정용 태양광 인버터와 배터리'; "
        "'Stable Power, Day & Night' → '낮과 밤, 안정적인 전력'. "
        "Keep the house, moon, lights, arrows, refrigerator, TV, and products exactly. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER, LiFePO4 Lithium Battery), "
        "the xindun logo, or CE marks. Do not redesign."
    ),
}

IMAGE_SOURCES = [
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/24/202601241659115926.jpg",
            "alt_ko": "5000와트 전력 변환기",
            "title_ko": "5000와트 전력 변환기",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/24/202601241700361463.jpg",
            "alt_ko": "HFP 5000와트 변환기",
            "title_ko": "HFP 5000와트 변환기",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/24/202601241701207934.jpg",
            "alt_ko": "LU 스플릿 페이즈 전력 변환기",
            "title_ko": "LU 스플릿 페이즈 전력 변환기",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/24/202601241702338686.jpg",
            "alt_ko": "WF 5000와트 전력 변환기",
            "title_ko": "WF 5000와트 전력 변환기",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/24/202601241704337778.jpg",
            "alt_ko": "LF 5000와트 변환기",
            "title_ko": "LF 5000와트 변환기",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/24/202601241712586945.jpg",
            "alt_ko": "ESS-Li 일체형 5000와트 전력 변환기",
            "title_ko": "ESS-Li 일체형 5000와트 전력 변환기",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/24/202601241715091918.jpg",
            "alt_ko": "ESS 5000와트 태양광 전력 변환기",
            "title_ko": "ESS 5000와트 태양광 전력 변환기",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/24/202601241649054608.jpg",
            "alt_ko": "태양광 패널 인버터",
            "title_ko": "태양광 패널 인버터",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/23/202601231503001875.jpg",
            "alt_ko": "인버터 배터리 용량 계산",
            "title_ko": "인버터 배터리 용량 계산",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/22/202601221743309376.jpg",
            "alt_ko": "스플릿 페이즈 병렬 하이브리드 인버터",
            "title_ko": "스플릿 페이즈 병렬 하이브리드 인버터",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/16/202601161559208083.jpg",
            "alt_ko": "가정용 태양광 인버터와 배터리",
            "title_ko": "가정용 태양광 인버터와 배터리",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/16/202601161601195480.jpg",
            "alt_ko": "가정용 태양광 인버터와 배터리 사례",
            "title_ko": "가정용 태양광 인버터와 배터리 사례",
        },
    ],
]

IMAGE_LOG: list[dict] = []


def prepare_all() -> list[list[dict]]:
    assert_ko_progress_current()
    prepared_all: list[list[dict]] = []
    for article_idx, images in enumerate(IMAGE_SOURCES):
        prepared: list[dict] = []
        for img_idx, im in enumerate(images):
            stem = unique_stem(filename_from_alt(im["alt_ko"]))
            ext = Path(im["src"]).suffix.lower() or ".jpg"
            if ext not in {".jpg", ".jpeg", ".png", ".webp", ".bmp"}:
                ext = ".jpg"
            local = OUT / f"_src_ko_p{PAGE_NUM}_a{article_idx}_i{img_idx}{ext}"
            if not local.exists() or local.stat().st_size == 0:
                rr = requests.get(im["src"], timeout=60, headers={"User-Agent": UA})
                rr.raise_for_status()
                local.write_bytes(rr.content)
            with Image.open(local) as pil:
                orig_wh = pil.size

            need_duomi = (article_idx, img_idx) in DUOMI_MAP
            method = "duomi" if need_duomi else "compress"
            duomi_path = None
            final: Path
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
                    attempts=3,
                )
                if result is None:
                    raise RuntimeError(
                        f"Duomi edit failed layout checks for a{article_idx}_i{img_idx}; "
                        "not publishing the untranslated original"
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
                    {"method": stored_method, "src": im["src"], "duomi_path": duomi_path},
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )
            entry = {
                "local": final,
                "alt_ko": im["alt_ko"],
                "title_ko": im["title_ko"],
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
    Path(f"/tmp/page{PAGE_NUM}_ko_image_log.json").write_text(
        json.dumps(IMAGE_LOG, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return prepared_all


if __name__ == "__main__":
    prepare_all()
    print(json.dumps(IMAGE_LOG, ensure_ascii=False, indent=2))
