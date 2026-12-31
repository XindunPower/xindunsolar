#!/usr/bin/env python3
"""Prepare page 8 Korean images.

Duomi gpt-image-2 for marketing banners and wiring diagrams that carry English
overlay labels. Product studio shots and the installation photo are compressed
only. Outputs stay in output/duomi/ko/ so they do not collide with other
language tasks. Marketing edits that fail layout checks are discarded and
retried. They are not replaced by drawing text onto the original.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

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

PAGE_NUM = 8

DUOMI_MAP: dict[tuple[int, int], str] = {
    (0, 0): (
        "This is a 3:2 studio marketing banner of four inverter/charger units on white podiums. "
        "Translate only the two-line English headline to Korean, keeping the two-line layout, "
        "bold first line and lighter second line: "
        "'Pure Sine Wave' → '순수 정현파'; "
        "'Combined Inverter & Charger' → '일체형 인버터 충전기'. "
        "Keep every product, podium and background unchanged. "
        "Do NOT change product casing text (ENERGY STORAGE SYSTEM, SOLAR INVERTER, "
        "Low Frequency PV Inverter), the xindun logo, CE marks or displays. Do not redesign."
    ),
    (0, 1): (
        "This is a DF inverter wiring diagram with solar panels, a white low-frequency inverter, "
        "battery, AC input from grid towers or a generator, and household loads. "
        "Translate only the English diagram overlay labels to Korean: "
        "'Solar Panels' → '태양광 패널'; 'AC Output' → 'AC 출력'; "
        "'Refrigerator' → '냉장고'; 'Fan heater' → '팬 히터'; "
        "'Air conditioner' → '에어컨'; 'Heater' → '히터'; "
        "'Percussion drill' → '해머 드릴'; 'AC Input' → 'AC 입력'; "
        "'or' → '또는'; 'Generator' → '발전기'; 'Battery' → '배터리'. "
        "Keep arrows, wire colors and every product unchanged. "
        "Do NOT change product casing text (Low Frequency PV Inverter), the xindun logo, "
        "CE marks or displays. Do not redesign."
    ),
    (0, 2): (
        "This is an LS inverter wiring diagram with a blue wall-mounted inverter, solar panels, "
        "AC input from grid towers or a generator, batteries, and loads. "
        "Translate only the English diagram overlay labels to Korean: "
        "'SOLAR PANELS' → '태양광 패널'; 'AC INPUT' → 'AC 입력'; "
        "'Generator' → '발전기'; 'BATTERIES' → '배터리'; 'AC OUTPUT' → 'AC 출력'; "
        "'LAPTOP' → '노트북'; 'LAMP' → '조명'; 'PRINTER' → '프린터'; "
        "'TV' → 'TV'; 'FAN' → '선풍기'. "
        "Keep arrows, wire colors and every product unchanged. "
        "Do NOT change product casing text, the xindun logo, or the display. Do not redesign."
    ),
    (0, 3): (
        "This is an ESS-Li all-in-one wiring diagram with a white energy storage unit, "
        "solar panel, AC input from grid towers or a generator, AC loads and DC loads. "
        "Translate only the English diagram overlay labels to Korean: "
        "'Solar Panel' → '태양광 패널'; 'AC Output' → 'AC 출력'; "
        "'Laptop' → '노트북'; 'Refrigerator' → '냉장고'; "
        "'Air-conditioning' → '에어컨'; 'Hair drier' → '헤어드라이어'; "
        "'Water dispenser' → '정수기'; 'AC Input' → 'AC 입력'; "
        "'or' → '또는'; 'Generator' → '발전기'; 'DC Output' → 'DC 출력'; "
        "'Lamp' → '조명'; 'Mobile Phone' → '휴대폰'; "
        "'Wireless Earphone' → '무선 이어폰'. "
        "Keep arrows, wire colors and the product unchanged. "
        "Do NOT change product casing text (ENERGY STORAGE SYSTEM, LiFePO4+MPPT+INVERTER), "
        "the xindun logo or the display. Do not redesign."
    ),
    (0, 4): (
        "This is an ESS inverter wiring diagram with solar panels, power grid or generator, "
        "two portable inverter units, AC loads and DC loads. "
        "Translate only the English diagram overlay labels to Korean: "
        "'INVERTER' → '인버터'; 'SOLAR PANELS' → '태양광 패널'; "
        "'POWER GRID' → '전력망'; 'or' → '또는'; 'GENERATOR' → '발전기'; "
        "'Fan' → '선풍기'; 'Notebook Computer' → '노트북'; "
        "'Hair Drier' → '헤어드라이어'; 'Electric kettle' → '전기 주전자'; "
        "'AC LOADS' → 'AC 부하'; 'DC LOADS' → 'DC 부하'. "
        "Keep N, L, +, −, wire colors, arrows and both products unchanged. "
        "Do NOT change product casing text (SOLAR GENERATOR), the xindun logo or displays. "
        "Do not redesign."
    ),
    (1, 0): (
        "This is a 3:2 marketing banner of two solar panels and a white split-phase inverter "
        "in front of a house. Translate only the headline overlay to Korean: "
        "'Solar Panel Direct To Inverter' → '태양광 패널을 인버터에 직접 연결'. "
        "Keep the panels, inverter, arrow, house, lawn and sky unchanged. "
        "Do NOT change product casing text (SPLIT PHASE INVERTER), the xindun logo or the display. "
        "Do not redesign."
    ),
    (2, 0): (
        "This is a 3:2 studio marketing banner of a white hybrid inverter, closed and open, on a podium. "
        "Translate only the two-line English headline to Korean, keeping the two-line layout: "
        "'Solar Charge Controller Inverter' → '태양광 충전 컨트롤러 인버터'; "
        "'Combination' → '일체형'. "
        "Keep both product views, the podium, sky and the small MPPT overlay badge unchanged. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER), the xindun logo, CE marks "
        "or the display. Do not redesign."
    ),
    (3, 0): (
        "This is a 3:2 marketing diagram banner: solar panels, solar controller, lithium battery "
        "and solar inverter on a white rounded panel, with a house and sky behind. "
        "Translate only the English overlay labels to Korean: "
        "'How Does Solar Panel to Battery' → '태양광 패널에서 배터리,'; "
        "'to Inverter Work?' → '인버터까지 어떻게 작동할까요?'; "
        "'Solar Controller' → '태양광 컨트롤러'; 'Solar Panels' → '태양광 패널'; "
        "'Battery' → '배터리'; 'Solar Inverter' → '태양광 인버터'. "
        "Keep every product, arrows, the rounded panel and background unchanged. "
        "Do NOT change product casing text (LiFePO4 Lithium Battery, HYBRID SOLAR INVERTER), "
        "the xindun logo or displays. Do not redesign."
    ),
    (4, 0): (
        "This is a 3:2 studio marketing banner of five white hybrid inverters on gray platforms. "
        "Translate only the headline overlay to Korean. Keep the green rounded box: "
        "'Inverter Solar To 220 Volts' → '인버터로 태양광을 220볼트로'; "
        "and the boxed words 'Without Battery' → '배터리 없이'. "
        "Keep every product, platforms, spheres and background unchanged. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER), the xindun logo, CE marks "
        "or displays. Do not redesign."
    ),
}

IMAGE_SOURCES = [
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/29/20251029110530nAzTrq.jpg",
            "alt_ko": "순수 정현파 일체형 인버터 충전기",
            "title_ko": "순수 정현파 일체형 인버터 충전기",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2023/11/25/20231125171345fMB3JT.jpg",
            "alt_ko": "DF 순수 정현파 일체형 인버터 충전기",
            "title_ko": "DF 순수 정현파 일체형 인버터 충전기",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/01/20/202501201454429424.jpg",
            "alt_ko": "LS 인버터 충전기",
            "title_ko": "LS 인버터 충전기",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2024/03/19/20240319180514Fw1B02.jpg",
            "alt_ko": "ESS-LI 순수 정현파 일체형 인버터 충전기",
            "title_ko": "ESS-LI 순수 정현파 일체형 인버터 충전기",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2024/10/31/202410311726521839.jpg",
            "alt_ko": "ESS 인버터 충전기 순수 정현파",
            "title_ko": "ESS 인버터 충전기 순수 정현파",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/24/202510241506246986.jpg",
            "alt_ko": "태양광 패널 인버터 직접 연결",
            "title_ko": "태양광 패널 인버터 직접 연결",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/24/202510241448493461.jpg",
            "alt_ko": "태양광 충전 컨트롤러 인버터 일체형",
            "title_ko": "태양광 충전 컨트롤러 인버터 일체형",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/15/202510151404306156.jpg",
            "alt_ko": "HU 태양광 충전 컨트롤러 인버터 일체형",
            "title_ko": "HU 태양광 충전 컨트롤러 인버터 일체형",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/15/202507151500223519.jpg",
            "alt_ko": "HFP 태양광 충전 컨트롤러 인버터",
            "title_ko": "HFP 태양광 충전 컨트롤러 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/24/202510241453376522.jpg",
            "alt_ko": "HFP-S 태양광 충전 컨트롤러 인버터",
            "title_ko": "HFP-S 태양광 충전 컨트롤러 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/15/202507151501334463.jpg",
            "alt_ko": "HFP-C 태양광 컨트롤러 인버터 일체형",
            "title_ko": "HFP-C 태양광 컨트롤러 인버터 일체형",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/15/202507151502199748.jpg",
            "alt_ko": "HFP-E 태양광 컨트롤러 인버터",
            "title_ko": "HFP-E 태양광 컨트롤러 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/08/21/202508211412417185.jpg",
            "alt_ko": "HP PLUS+ 태양광 인버터와 충전 컨트롤러 일체형",
            "title_ko": "HP PLUS+ 태양광 인버터와 충전 컨트롤러 일체형",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/22/20251022162327Mp17mX.jpg",
            "alt_ko": "태양광 패널에서 배터리 인버터까지",
            "title_ko": "태양광 패널에서 배터리 인버터까지",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/22/202510221626318952.jpg",
            "alt_ko": "HFP 태양광 패널 배터리 인버터",
            "title_ko": "HFP 태양광 패널 배터리 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/22/202510221627174500.jpg",
            "alt_ko": "HDSX 태양광 패널 배터리 인버터",
            "title_ko": "HDSX 태양광 패널 배터리 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/22/202510221628024529.jpg",
            "alt_ko": "WF 태양광 인버터 시스템",
            "title_ko": "WF 태양광 인버터 시스템",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/22/202510221628358086.jpg",
            "alt_ko": "ESS 올인원 태양광 발전기 시스템",
            "title_ko": "ESS 올인원 태양광 발전기 시스템",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/22/202510221629169116.jpg",
            "alt_ko": "ESS-Li 태양광 발전기 시스템",
            "title_ko": "ESS-Li 태양광 발전기 시스템",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/24/202510241514554488.jpg",
            "alt_ko": "배터리 없이 태양광 220볼트",
            "title_ko": "배터리 없이 태양광 220볼트",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/24/202510241516254008.jpg",
            "alt_ko": "태양광 220볼트 적용 사례",
            "title_ko": "태양광 220볼트 적용 사례",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/14/202507141552243253.jpg",
            "alt_ko": "배터리 없는 태양광 인버터",
            "title_ko": "배터리 없는 태양광 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/06/21/202506211756314825.png",
            "alt_ko": "배터리 없는 인버터",
            "title_ko": "배터리 없는 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/14/202507141550028678.jpg",
            "alt_ko": "배터리 없는 하이브리드 인버터",
            "title_ko": "배터리 없는 하이브리드 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/06/21/202506211757093016.png",
            "alt_ko": "배터리 없이 태양광 220볼트 인버터",
            "title_ko": "배터리 없이 태양광 220볼트 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/14/202507141551587220.jpg",
            "alt_ko": "배터리 없는 하이브리드 태양광 인버터",
            "title_ko": "배터리 없는 하이브리드 태양광 인버터",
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
                import requests

                rr = requests.get(
                    im["src"],
                    timeout=60,
                    headers={"User-Agent": "Mozilla/5.0 (compatible; XindunKoreanBot/1.0)"},
                )
                rr.raise_for_status()
                local.write_bytes(rr.content)
            from PIL import Image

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
                named = {
                    "1:1": 1.0,
                    "3:2": 1.5,
                    "2:3": 2 / 3,
                    "16:9": 16 / 9,
                    "9:16": 9 / 16,
                    "4:3": 4 / 3,
                    "3:4": 3 / 4,
                    "21:9": 21 / 9,
                    "2:1": 2.0,
                    "3:1": 3.0,
                }
                orig_ratio = orig_wh[0] / orig_wh[1] if orig_wh[1] else 1.0
                if abs(named.get(size, orig_ratio) - orig_ratio) > 0.15:
                    tw = 1024
                    th = max(1, round(1024 * orig_wh[1] / orig_wh[0]))
                    size = f"{tw}x{th}"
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
