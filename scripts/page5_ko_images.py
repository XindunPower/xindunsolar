#!/usr/bin/env python3
"""Prepare page 5 Korean images.

Duomi gpt-image-2 only for English marketing headlines and wiring-diagram labels.
Product studio shots and the installation photo collage are compressed only.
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
PAGE_NUM = 5

WIRE = (
    "This is a wiring diagram. Translate only the English diagram labels to Korean. "
    "Keep every wire, color, arrow, icon, product photo and terminal mark. "
    "Keep electrical symbols exactly: L, N, L1, L2, L3, P1, P2, +, −, and the figures 12V, 120V, 240V. "
    "Do NOT change product casing text (HYBRID SOLAR INVERTER, SPLIT PHASE INVERTER, "
    "Low Frequency Inverter, LiFePO4 Lithium Battery), the xindun logo, or displays. Do not redesign."
)

DUOMI_MAP: dict[tuple[int, int], str] = {
    (0, 0): (
        "This is a 3:2 marketing banner: a house with rooftop solar, a field of panels, wind turbines, "
        "and eight white or black power products on grass. Translate only the English headline to Korean: "
        "'How to Choose the Right' → '용도에 맞는'; "
        "'Photovoltaic Power Converter' → '태양광 전력 변환기'; "
        "'For Residential, Commercial & Industrial Applications' → '주거·상업·산업 용도'. "
        "Keep products, house, panels, sky and grass unchanged. "
        "Do NOT change product casing text, the xindun logo or displays. Do not redesign."
    ),
    (1, 0): (
        "This is a 3:2 product banner on a pale blue background: three white units on a round podium. "
        "Translate only the headline to Korean: "
        "'10KW Split Phase Inverter' → '10KW 스플릿 페이즈 인버터'. "
        "Keep 10KW readable. Keep the three products, podium and background unchanged. "
        "Do NOT change casing text (HYBRID SOLAR INVERTER, Low Frequency Inverter, SPLIT PHASE INVERTER), "
        "the xindun logo or displays. Do not redesign."
    ),
    (1, 1): (
        WIRE + " Labels: 'Battery' → '배터리'; 'Power Grid' → '전력망'; "
        "'AC Loads' → 'AC 부하'; 'PV Array' → 'PV 어레이' (every occurrence). "
        "Three inverters in one row. This is single-phase parallel wiring."
    ),
    (1, 2): (
        WIRE + " Labels: 'Battery' → '배터리'; 'Power Grid' → '전력망'; "
        "'AC Loads' → 'AC 부하'; 'PV Array' → 'PV 어레이' (every occurrence). "
        "Three inverters. This is split-phase parallel wiring."
    ),
    (1, 3): (
        WIRE + " Labels: 'Battery' → '배터리'; 'Power Grid' → '전력망'; "
        "'AC Loads' → 'AC 부하'; 'PV Array' → 'PV 어레이' (every occurrence). "
        "Keep the top labels P1 and P2. This is two-phase split-phase parallel wiring."
    ),
    (1, 4): (
        WIRE + " Labels: 'Battery' → '배터리'; 'Power Grid' → '전력망'; "
        "'AC Loads' → 'AC 부하'; 'PV Array' → 'PV 어레이' (every occurrence). "
        "Three inverters with green, red and blue phase wires. This is three-phase parallel wiring. "
        "Keep L1, L2, L3 and N."
    ),
    (1, 5): (
        WIRE + " Labels: 'Solar Panels' → '태양광 패널'; 'Battery' → '배터리'; "
        "'Power Grid' → '전력망'; 'AC Loads' → 'AC 부하'. "
        "One inverter. Grid is 120V between L1 and N. Loads show 240V and 120V. Single-phase system."
    ),
    (1, 6): (
        WIRE + " Labels: 'Solar Panels' → '태양광 패널'; 'Battery' → '배터리'; "
        "'Power Grid' → '전력망'; 'AC Loads' → 'AC 부하'. "
        "Grid shows L1, L2, N with 120V and 240V. Split-phase system."
    ),
    (1, 7): (
        WIRE + " Labels: 'Solar Panels' → '태양광 패널'; 'AC Input' → 'AC 입력'; "
        "'or' → '또는'; 'Generator' → '발전기'; 'Battery' → '배터리'; "
        "'AC Output' → 'AC 출력'; 'Laptop' → '노트북'; 'Printer' → '프린터'; "
        "'TV' → 'TV'; 'Fans' → '선풍기'; 'Water pump' → '워터 펌프'."
    ),
    (1, 8): (
        WIRE + " Labels: 'Solar Panels' → '태양광 패널'; 'Utility Grid' → '상용 전력망'; "
        "'OR' → '또는'; 'Generator' → '발전기'; 'Battery' → '배터리'; "
        "'AC OUTPUT' → 'AC 출력'; 'AC Loads' → 'AC 부하' (both occurrences). "
        "Keep 12V, 240V, L1, L2 and N."
    ),
    (2, 0): (
        "This is a night marketing banner: a white inverter on the left and a cutaway house on the right. "
        "Translate only the two-line headline to Korean, keeping 3000 large and green: "
        "'Will 3000 Watt Pure Sine Wave Inverter' → '3000와트 순수 정현파 인버터로'; "
        "'Run a House?' → '집을 가동할 수 있을까요?'. "
        "Keep the question mark, inverter, house, fridge, air conditioner, TV and sine wave unchanged. "
        "Do NOT change HYBRID SOLAR INVERTER, the xindun logo, CE, ISO or the display. Do not redesign."
    ),
    (3, 0): (
        "This is a dusk banner of two white units on a lawn in front of a house. "
        "Translate only the headline to Korean: "
        "'Solar Battery Backup Inverter' → '태양광 배터리 백업 인버터'. "
        "Keep both products, house, grass and sky unchanged. "
        "Do NOT change casing text (LiFePO4 Lithium Battery, HYBRID SOLAR INVERTER), "
        "the xindun logo or displays. Do not redesign."
    ),
    (4, 0): (
        "This is a pale-blue product lineup banner with eight units. "
        "Translate only the stacked headline to Korean, keeping the orange and blue blocks: "
        "'12 Volt' → '12볼트'; '220 Volt' → '220볼트'; 'INVERTER' → '인버터'. "
        "Keep every product unchanged. "
        "Do NOT change product casing text, the xindun logo or displays. Do not redesign."
    ),
}

IMAGE_SOURCES = [
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/26/202512261347465141.jpg",
            "alt_ko": "태양광 전력 변환기",
            "title_ko": "태양광 전력 변환기",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/26/202512261348523657.jpg",
            "alt_ko": "태양광 전력 변환기 적용 사례",
            "title_ko": "태양광 전력 변환기 적용 사례",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/06/21/202506211757093016.png",
            "alt_ko": "하이브리드 태양광 전력 변환기",
            "title_ko": "하이브리드 태양광 전력 변환기",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091124155414.jpg",
            "alt_ko": "태양광 파워 컨버터",
            "title_ko": "태양광 파워 컨버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/06/21/202506211756314825.png",
            "alt_ko": "태양광 변환기",
            "title_ko": "태양광 변환기",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091125487765.jpg",
            "alt_ko": "삼상 태양광 전력 변환기",
            "title_ko": "삼상 태양광 전력 변환기",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091125237036.jpg",
            "alt_ko": "스플릿 페이즈 태양광 변환기",
            "title_ko": "스플릿 페이즈 태양광 변환기",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/18/202512181616085997.jpg",
            "alt_ko": "PV 전력 변환기",
            "title_ko": "PV 전력 변환기",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/06/21/202506211757379506.jpg",
            "alt_ko": "태양광 컨버터",
            "title_ko": "태양광 컨버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091126518485.jpg",
            "alt_ko": "일체형 태양광 발전기",
            "title_ko": "일체형 태양광 발전기",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/23/202512231811267150.jpg",
            "alt_ko": "10kW 스플릿 페이즈 인버터",
            "title_ko": "10kW 스플릿 페이즈 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141154031704.jpg",
            "alt_ko": "HU 단상 병렬",
            "title_ko": "HU 단상 병렬",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141155069284.jpg",
            "alt_ko": "HU 스플릿 페이즈 병렬 인버터",
            "title_ko": "HU 스플릿 페이즈 병렬 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141157382346.jpg",
            "alt_ko": "2상 스플릿 페이즈 병렬 인버터",
            "title_ko": "2상 스플릿 페이즈 병렬 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141155496791.jpg",
            "alt_ko": "스플릿 페이즈 인버터 삼상 병렬",
            "title_ko": "스플릿 페이즈 인버터 삼상 병렬",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/23/202512231759127889.jpg",
            "alt_ko": "스플릿 페이즈 인버터 단상 시스템",
            "title_ko": "스플릿 페이즈 인버터 단상 시스템",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141426036849.jpg",
            "alt_ko": "10kW 스플릿 페이즈 인버터 배선",
            "title_ko": "10kW 스플릿 페이즈 인버터 배선",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2024/11/09/202411091606366102.jpg",
            "alt_ko": "스플릿 페이즈 인버터 단상 배선",
            "title_ko": "스플릿 페이즈 인버터 단상 배선",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141432533866.jpg",
            "alt_ko": "10kW 인버터",
            "title_ko": "10kW 인버터",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/23/202512231745238361.jpg",
            "alt_ko": "3000와트 순수 정현파 인버터",
            "title_ko": "3000와트 순수 정현파 인버터",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/20/202512201713589748.jpg",
            "alt_ko": "태양광 배터리 백업 인버터",
            "title_ko": "태양광 배터리 백업 인버터",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/20/202512201646268458.jpg",
            "alt_ko": "12볼트 220볼트 인버터",
            "title_ko": "12볼트 220볼트 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/20/202512201649052138.jpg",
            "alt_ko": "HFP 12볼트 220볼트 인버터",
            "title_ko": "HFP 12볼트 220볼트 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/20/202512201650119960.jpg",
            "alt_ko": "LF 12볼트 220볼트 인버터",
            "title_ko": "LF 12볼트 220볼트 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/20/202512201650488303.jpg",
            "alt_ko": "DF 220볼트 인버터",
            "title_ko": "DF 220볼트 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/20/202512201651201692.jpg",
            "alt_ko": "LS 12볼트 인버터",
            "title_ko": "LS 12볼트 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/20/202512201652418130.jpg",
            "alt_ko": "WF 220볼트 인버터",
            "title_ko": "WF 220볼트 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/20/202512201653434694.jpg",
            "alt_ko": "WD 12볼트 220볼트 인버터",
            "title_ko": "WD 12볼트 220볼트 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/20/202512201655539810.jpg",
            "alt_ko": "ESS-Li 220볼트 태양광 발전기",
            "title_ko": "ESS-Li 220볼트 태양광 발전기",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/20/202512201656447609.jpg",
            "alt_ko": "12볼트 220볼트 태양광 발전기",
            "title_ko": "12볼트 220볼트 태양광 발전기",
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
