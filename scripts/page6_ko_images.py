#!/usr/bin/env python3
"""Prepare page 6 Korean images.

Duomi gpt-image-2 only for the five marketing banners that carry English headlines.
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
PAGE_NUM = 6

DUOMI_MAP: dict[tuple[int, int], str] = {
    (0, 0): (
        "This is a 3:2 marketing banner: eight inverter and all-in-one units on a gold platform "
        "against a pale desert sky. Translate only the two-line English headline to Korean, "
        "keeping the two-line layout and the gold type: "
        "'What You Should Know About' → '태양광 시스템 구축 전 알아야 할'; "
        "'Hybrid Inverter Before Building Solar System?' → '하이브리드 인버터'. "
        "Keep every product, the platform and the background unchanged. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER, SPLIT PHASE INVERTER, "
        "ALL IN ONE SOLAR GENERATOR, Low Frequency), the xindun logo, CE marks or displays. "
        "Do not redesign."
    ),
    (1, 0): (
        "This is a 3:2 night banner with a clock, a white hybrid inverter and a lithium battery. "
        "Translate only the headline to Korean. Keep the orange highlight on the first words: "
        "'24 Hours' → '24시간'; 'Backup Inverter' → '백업 인버터'. "
        "Keep both products, the clock and the starry background unchanged. "
        "Do NOT change casing text (HYBRID SOLAR INVERTER, LiFePO4 Lithium Battery), "
        "the xindun logo, CE marks, 51.2V or the display. Do not redesign."
    ),
    (2, 0): (
        "This is a 3:2 pale-blue product lineup on a white round podium. "
        "Translate only the two-line headline to Korean, keeping 48 large and blue: "
        "'48 Volt' → '48볼트'; 'Off Grid Inverter' → '오프그리드 인버터'. "
        "Keep every product and the podium unchanged. "
        "Do NOT change product casing text (ALL IN ONE SOLAR GENERATOR and other model labels), "
        "the xindun logo or displays. Do not redesign."
    ),
    (3, 0): (
        "This is a 3:2 daylight banner: a house with rooftop solar and a row of inverters on grass. "
        "Translate only the headline to Korean. Keep the orange pill around the product name: "
        "'What Can' and 'Do?' become the Korean question around the pill, "
        "and the orange pill text '8KW Solar Hybrid Inverter' → '8KW 태양광 하이브리드 인버터'. "
        "The full headline should read '8KW 태양광 하이브리드 인버터는 무엇을 할 수 있을까요?'. "
        "Keep the house, panels, lawn and every product unchanged. "
        "Do NOT change product casing text, the xindun logo or displays. Do not redesign."
    ),
    (4, 0): (
        "This is a 3:2 night scene: a lit house, moon, solar panels, an inverter and a lithium battery. "
        "Translate only the two-line headline to Korean. Keep the first line white and the second line red: "
        "'DOES THE SOLAR INVERTER' → '태양광 인버터는'; "
        "'TURN OFF AT NIGHT?' → '밤에 꺼질까요?'. "
        "Keep the house, car, plug graphic, panels and both products unchanged. "
        "Do NOT change casing text (HYBRID SOLAR INVERTER, LiFePO4 Lithium Battery), "
        "the xindun logo or the display. Do not redesign."
    ),
}

IMAGE_SOURCES = [
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/18/202512181628389949.jpg",
            "alt_ko": "하이브리드 인버터 소개",
            "title_ko": "하이브리드 인버터 소개",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/15/202507151500223519.jpg",
            "alt_ko": "HFP 하이브리드 인버터",
            "title_ko": "HFP 하이브리드 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/15/202510151404306156.jpg",
            "alt_ko": "HU 스플릿 페이즈 하이브리드 인버터",
            "title_ko": "HU 스플릿 페이즈 하이브리드 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/08/21/202508211412417185.jpg",
            "alt_ko": "HP PLUS+ 병렬 하이브리드 인버터",
            "title_ko": "HP PLUS+ 병렬 하이브리드 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/08/21/202508211416117011.jpg",
            "alt_ko": "LU 하이브리드 인버터",
            "title_ko": "LU 하이브리드 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/15/202507151505009158.jpg",
            "alt_ko": "HDSX 삼상 하이브리드 인버터",
            "title_ko": "HDSX 삼상 하이브리드 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/15/202507151709439605.jpg",
            "alt_ko": "LF 하이브리드 인버터",
            "title_ko": "LF 하이브리드 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/21/202507211353482657.jpg",
            "alt_ko": "ESS 일체형 태양광 발전기",
            "title_ko": "ESS 일체형 태양광 발전기",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/21/202507211107597731.jpg",
            "alt_ko": "ESS-Li 태양광 발전기",
            "title_ko": "ESS-Li 태양광 발전기",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091544188167.jpg",
            "alt_ko": "24시간 백업 인버터",
            "title_ko": "24시간 백업 인버터",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/18/202512181609357954.jpg",
            "alt_ko": "48볼트 오프그리드 인버터",
            "title_ko": "48볼트 오프그리드 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091124155414.jpg",
            "alt_ko": "HU 48볼트 스플릿 페이즈 인버터",
            "title_ko": "HU 48볼트 스플릿 페이즈 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091124506499.jpg",
            "alt_ko": "HP PLUS+ 48볼트 병렬 인버터",
            "title_ko": "HP PLUS+ 48볼트 병렬 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/06/21/202506211756314825.png",
            "alt_ko": "HFP 48볼트 오프그리드 인버터",
            "title_ko": "HFP 48볼트 오프그리드 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/14/202507141551587220.jpg",
            "alt_ko": "HFP-E 48볼트 오프그리드 인버터",
            "title_ko": "HFP-E 48볼트 오프그리드 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/18/202512181614417438.jpg",
            "alt_ko": "HDSX 48볼트 삼상 인버터",
            "title_ko": "HDSX 48볼트 삼상 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091125237036.jpg",
            "alt_ko": "LU 48볼트 스플릿 페이즈 인버터",
            "title_ko": "LU 48볼트 스플릿 페이즈 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/18/202512181616085997.jpg",
            "alt_ko": "WF 48볼트 인버터",
            "title_ko": "WF 48볼트 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/18/202512181616422042.jpg",
            "alt_ko": "ESS 48볼트 태양광 발전기",
            "title_ko": "ESS 48볼트 태양광 발전기",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091013036397.jpg",
            "alt_ko": "8kW 태양광 하이브리드 인버터",
            "title_ko": "8kW 태양광 하이브리드 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/15/202507151500223519.jpg",
            "alt_ko": "8kW 하이브리드 인버터",
            "title_ko": "8kW 하이브리드 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091015453907.jpg",
            "alt_ko": "8kW 인버터 태양광",
            "title_ko": "8kW 인버터 태양광",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/15/202507151505009158.jpg",
            "alt_ko": "8kW 삼상 인버터",
            "title_ko": "8kW 삼상 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/08/21/202508211416117011.jpg",
            "alt_ko": "8kW 스플릿 페이즈 하이브리드 인버터",
            "title_ko": "8kW 스플릿 페이즈 하이브리드 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091019088117.jpg",
            "alt_ko": "태양광 인버터 8kW",
            "title_ko": "태양광 인버터 8kW",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091020017762.jpg",
            "alt_ko": "태양광 인버터",
            "title_ko": "태양광 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/15/202507151709439605.jpg",
            "alt_ko": "인버터 태양광 8kW",
            "title_ko": "인버터 태양광 8kW",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091529333216.jpg",
            "alt_ko": "8kW 인버터",
            "title_ko": "8kW 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091038043837.jpg",
            "alt_ko": "8kW 태양광 하이브리드 인버터 사례",
            "title_ko": "8kW 태양광 하이브리드 인버터 사례",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091057481969.jpg",
            "alt_ko": "밤에 태양광 인버터가 꺼지는가",
            "title_ko": "밤에 태양광 인버터가 꺼지는가",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/15/202510151404306156.jpg",
            "alt_ko": "스플릿 페이즈 태양광 인버터",
            "title_ko": "스플릿 페이즈 태양광 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/08/21/202508211412417185.jpg",
            "alt_ko": "병렬 태양광 인버터",
            "title_ko": "병렬 태양광 인버터",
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
