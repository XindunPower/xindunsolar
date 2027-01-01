#!/usr/bin/env python3
"""Prepare page 9 Korean images.

Duomi gpt-image-2 for marketing banners and wiring diagrams that carry English
overlay labels. HP PLUS+ and HU studio product shots are compressed only.
Outputs stay in output/duomi/ko/ so they do not collide with other language
tasks. Marketing edits that fail layout checks are discarded and retried.
They are not replaced by drawing text onto the original.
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

PAGE_NUM = 9

KEEP_CASE = (
    " Do NOT change product casing text (HYBRID SOLAR INVERTER, HYBRID INVERTER, "
    "LiFePO4 Lithium Battery), the xindun logo, CE, ISO, or the display."
)
WIRE = (
    "This is a wiring diagram on a white background. Translate only the English labels to Korean. "
    "Keep every wire, color, arrow, breaker, DB9 plug, solar panel, house icon and battery icon. "
    "Keep the exact inverter count and which units share a bracket labeled P1, P2 or P3. "
    "Keep electrical symbols exactly: P1, P2, P3, N, L1, L2, L3, PV1+, PV1-. "
    "Do NOT change product faces, the xindun logo, or displays. Do not add or remove inverters. "
    "Do not redesign. Keep any small red annotation mark exactly where it is."
)
LABELS = (
    " Labels: 'Battery' → '배터리'; 'Utility Grid' → '상용 전력망'; "
    "'Loads' → '부하'; 'PV array' → 'PV 어레이'."
)

DUOMI_MAP: dict[tuple[int, int], str] = {
    (0, 0): (
        "This is a dark-blue marketing banner: a white clock ring, an alarm-clock icon, "
        "a gear icon, a lithium battery on the left and a hybrid inverter on the right. "
        "Translate only the white headline to Korean, keeping two lines: "
        "'Does The Scheduled Charge And Discharge Function of Off Grid Hybrid Inverter "
        "Affect Battery Life?' → "
        "'오프그리드 하이브리드 인버터의 예약 충방전 기능은 배터리 수명에 영향을 줄까요?'. "
        "Keep the ring, icons, products and blue background unchanged."
        + KEEP_CASE
        + " Do not redesign."
    ),
    (1, 0): (
        "This is a dark marketing banner: a hybrid inverter on the left, a lithium battery "
        "on the right, an orange clock and two white arrows between them. "
        "Translate only the headline to Korean and keep the second line orange: "
        "'Can The Off Grid Hybrid Inverter Be Set To' → "
        "'오프그리드 하이브리드 인버터에'; "
        "'Timed Charging And Discharging?' → '시간 지정 충방전을 설정할 수 있을까요?'. "
        "Keep the clock, arrows, products and background unchanged."
        + KEEP_CASE
        + " Do not redesign."
    ),
    (2, 0): (
        "This is a blue-gray marketing banner: a hybrid inverter on the left, a lithium "
        "battery on the right, a dashed double arrow, and the large word BMS in the center. "
        "Translate only the white headline to Korean. Keep the large center letters BMS unchanged: "
        "'What Are The Function of The Communication Connection Between Inverter And "
        "Lithium Battery BMS?' → "
        "'인버터와 리튬 배터리 BMS의 통신 연결에는 어떤 기능이 있을까요?'. "
        "Keep the center BMS, the arrow, the rounded frame, products and background unchanged."
        + KEEP_CASE
        + " Do not redesign."
    ),
    (3, 0): (
        "This is a daylight marketing diagram: solar panels, a power pylon, AC loads, "
        "three white inverters and a lithium battery, with mountains and a solar farm behind. "
        "Translate only the headline and the diagram labels to Korean: "
        "'Can Single Phase Hybrid Inverter Output Three Phase AC Power?' → "
        "'단상 하이브리드 인버터는 삼상 교류를 출력할 수 있을까요?'; "
        "'Three phase parallel operation' → '삼상 병렬 운전'; "
        "'Solar Panels' → '태양광 패널'; 'Power Grid' → '전력망'; "
        "'AC Loads' → 'AC 부하'; 'Battery' → '배터리'. "
        "Keep L1, L2, L3, N and 380V exactly. Keep three inverters, one battery, arrows and background."
        + KEEP_CASE
        + " Do not redesign."
    ),
    (3, 1): (
        WIRE + LABELS
        + " Three inverters in one row. Top labels are P1, P2 and P3, one inverter each. "
        "This is the 1+1+1 three-phase diagram. Six PV array labels along the bottom."
    ),
    (3, 2): (
        WIRE + LABELS
        + " Four inverters. The P1 bracket covers the first two inverters. "
        "P2 and P3 are one inverter each. This is the 2+1+1 diagram."
    ),
    (3, 3): (
        WIRE + LABELS
        + " Five inverters. P1 covers two, P2 covers two, P3 is one. "
        "This is the 2+2+1 diagram. Keep the small red mark in the middle of the wires."
    ),
    (3, 4): (
        WIRE + LABELS
        + " Five inverters. P1 covers the first three. P2 and P3 are one inverter each. "
        "This is the 3+1+1 diagram."
    ),
    (3, 5): (
        WIRE + LABELS
        + " Six inverters. P1, P2 and P3 each cover two inverters. "
        "This is the 2+2+2 diagram."
    ),
    (3, 6): (
        WIRE + LABELS
        + " Six inverters. P1 covers the first three, P2 covers the next two, P3 is the last one. "
        "This is the 3+2+1 diagram. Keep the small red mark near the bottom-left plugs."
    ),
    (3, 7): (
        WIRE + LABELS
        + " Six inverters. The P1 bracket covers the first four. "
        "P2 and P3 are one inverter each. This is the 4+1+1 diagram."
    ),
    (4, 0): (
        "This is a sunset marketing diagram over a solar farm: panels, a pylon, AC loads, "
        "three white inverters and a lithium battery. "
        "Translate only the headline and the diagram labels to Korean: "
        "'Can Hybrid Inverter Support Parallel Operation?' → "
        "'하이브리드 인버터는 병렬 운전을 지원할까요?'; "
        "'Inverter Parallel Operation' → '인버터 병렬 운전'; "
        "'Solar Panels' → '태양광 패널'; 'Power Grid' → '전력망'; "
        "'AC Loads' → 'AC 부하'; 'Battery' → '배터리'. "
        "Keep three inverters, one battery, arrows, sunset and solar-farm background."
        + KEEP_CASE
        + " Do not redesign."
    ),
}

IMAGE_SOURCES = [
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/15/20251015141934Q1iFl3.jpg",
            "alt_ko": "인버터 배터리 수명",
            "title_ko": "인버터 배터리 수명",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/15/20251015135824gYTtGy.jpg",
            "alt_ko": "오프그리드 하이브리드 인버터",
            "title_ko": "오프그리드 하이브리드 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/08/21/202508211412417185.jpg",
            "alt_ko": "HP PLUS+ 오프그리드 하이브리드 태양광 인버터",
            "title_ko": "HP PLUS+ 오프그리드 하이브리드 태양광 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/15/202510151404306156.jpg",
            "alt_ko": "HU 시리즈 오프그리드 하이브리드 인버터",
            "title_ko": "HU 시리즈 오프그리드 하이브리드 인버터",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/15/202510151351572844.jpg",
            "alt_ko": "인버터와 리튬 배터리 BMS",
            "title_ko": "인버터와 리튬 배터리 BMS",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/14/202510141455215992.jpg",
            "alt_ko": "단상 하이브리드 인버터 출력",
            "title_ko": "단상 하이브리드 인버터 출력",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/14/202510141439441653.jpg",
            "alt_ko": "단상 하이브리드 인버터에서 삼상 하이브리드 인버터로",
            "title_ko": "단상 하이브리드 인버터에서 삼상 하이브리드 인버터로",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/14/202510141441107491.jpg",
            "alt_ko": "인버터 4대로 삼상 하이브리드 출력",
            "title_ko": "인버터 4대로 삼상 하이브리드 출력",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/14/202510141441527553.jpg",
            "alt_ko": "인버터 5대로 삼상 하이브리드 출력",
            "title_ko": "인버터 5대로 삼상 하이브리드 출력",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/14/202510141443026342.jpg",
            "alt_ko": "삼상 하이브리드 인버터",
            "title_ko": "삼상 하이브리드 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/14/202510141447436781.jpg",
            "alt_ko": "인버터 6대로 삼상 하이브리드 출력",
            "title_ko": "인버터 6대로 삼상 하이브리드 출력",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/14/202510141448025033.jpg",
            "alt_ko": "하이브리드 인버터 병렬 구성",
            "title_ko": "하이브리드 인버터 병렬 구성",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/14/202510141448369932.jpg",
            "alt_ko": "단상 하이브리드 인버터는 삼상 교류를 출력할 수 있을까요",
            "title_ko": "단상 하이브리드 인버터는 삼상 교류를 출력할 수 있을까요",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/14/202510141520491752.jpg",
            "alt_ko": "병렬 하이브리드 인버터",
            "title_ko": "병렬 하이브리드 인버터",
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
