#!/usr/bin/env python3
"""Prepare page 2 Korean images.

Duomi gpt-image-2 only for English marketing/diagram overlays.
The SHS install collage is a field photo and is compressed and renamed only.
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
PAGE_NUM = 2

DUOMI_MAP: dict[tuple[int, int], str] = {
    (0, 0): (
        "This is a daylight marketing banner: solar panel and white hybrid inverter on the left, "
        "a green shield in the center, a white lithium battery on the right, jungle background. "
        "Translate only the English overlay headline and the three circular badge labels to Korean, "
        "keeping the same two-line headline layout and short badge labels: "
        "'How to Prevent' → '인버터 손상을'; "
        "'INVERTER DAMAGE?' → '어떻게 예방할까요?'; "
        "'Overvoltage' → '과전압'; "
        "'Overcurrent' → '과전류'; "
        "'Load Surge' → '부하 급변'. "
        "Keep the question mark, lightning icon, gauge, pump icon, shield, products, solar panel, and jungle. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER, LiFePO4 Lithium Battery), "
        "the xindun logo, CE marks, or model markings. Do not add or remove objects. Do not redesign the poster."
    ),
    (1, 0): (
        "This is a dusk-to-night marketing banner with two white inverters, a clock, a battery gauge, "
        "a light bulb, solar panels, houses, and power lines. "
        "Translate only the English overlay headline and the two speech-bubble labels to Korean, "
        "keeping the two-line headline and the short bubble labels: "
        "'Should I Leave My' → '인버터를'; "
        "'Inverter On All The Time?' → '항상 켜 두어야 할까요?'; "
        "'Keep ON?' → '계속 켜기?'; "
        "'Turn OFF?' → '끄기?'. "
        "Keep the question-mark graphic, green check mark, red power icon, yellow warning triangle, clock, battery gauge, light bulb, products, and landscape exactly. "
        "The smaller left inverter must keep its green LCD and buttons. "
        "The larger right inverter must keep its black rounded front display panel; do not replace that panel with ventilation slots or remove the display. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER), the xindun logo, or CE marks. "
        "Do not add or remove objects. Do not redesign the poster."
    ),
    (2, 0): (
        "This is a diagram banner on a green background: wind turbine and solar panels at left, "
        "one white inverter at right, and three gauges along the bottom. "
        "Translate only the English overlay text to Korean, keeping every number unchanged "
        "and keeping the two-line headline: "
        "'How Many Amps of Current Does a' → '2000와트 인버터는'; "
        "'2000 Watt Inverter Consume?' → '몇 암페어를 소비할까요?'; "
        "'12V DC INPUT' → '12V 직류 입력'; "
        "'24V DC INPUT' → '24V 직류 입력'; "
        "'48V DC INPUT' → '48V 직류 입력'; "
        "'HIGH' → '높음'; "
        "'MEDIUM' → '중간'; "
        "'LOW' → '낮음'. "
        "Keep 185.2A, 92.6A, and 46.3A exactly, and keep the arrows and gauge colors. "
        "Do NOT change product casing text (Low Frequency PV Inverter), the xindun logo, or CE marks. "
        "Do not redesign."
    ),
    (3, 0): (
        "This is a day-and-night marketing banner: sun and moon, a house with rooftop panels, "
        "a white battery, an orange MPPT controller, and a white inverter on a wooden table. "
        "Translate only the English overlay headline, subtitle, and three icon captions to Korean, "
        "keeping the two-line headline and one short subtitle line: "
        "'What Is' → 'SHS 태양광'; "
        "'SHS Solar Home System?' → '홈 시스템이란?'; "
        "'Reliable Off-Grid Power Solution for Your Home.' → '가정을 위한 믿을 수 있는 오프그리드 전원'; "
        "'Reduce Electricity Costs' → '전기 요금 절감'; "
        "'24/7 Energy Security' → '24시간 전력 확보'; "
        "'Green & Sustainable' → '친환경·지속가능'. "
        "Keep the dollar, shield, and leaf icons, the house, sun, moon, and products. "
        "Do NOT change product casing text (LiFePO4 Lithium Battery, MPPT Solar Charge Controller), "
        "the xindun logo, the controller display readings, or CE marks. Do not redesign."
    ),
}

IMAGE_SOURCES = [
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/03/31/202603311201351097.jpg",
            "alt_ko": "인버터 손상",
            "title_ko": "인버터 손상",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/03/28/202603281528155286.jpg",
            "alt_ko": "인버터를 항상 켜 두어야 하는가",
            "title_ko": "인버터를 항상 켜 두어야 하는가",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/30/202601301718427091.jpg",
            "alt_ko": "2000와트 인버터 전류 암페어",
            "title_ko": "2000와트 인버터 전류 암페어",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/27/202601271623259348.jpg",
            "alt_ko": "SHS 태양광 솔루션",
            "title_ko": "SHS 태양광 솔루션",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/27/202601271622219263.jpg",
            "alt_ko": "SHS 태양광 홈 시스템 사례",
            "title_ko": "SHS 태양광 홈 시스템 사례",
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
