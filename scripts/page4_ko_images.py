#!/usr/bin/env python3
"""Prepare page 4 Korean images.

Duomi gpt-image-2 only for English marketing/diagram overlays.
Product photos are compressed and renamed only.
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
PAGE_NUM = 4

DUOMI_MAP: dict[tuple[int, int], str] = {
    (0, 0): (
        "This is a marketing diagram banner: solar panel, battery pack, a tall white all-in-one unit, "
        "household appliances, a transmission tower, a generator, sun, and light bulb. "
        "Translate only the English overlay text to Korean: "
        "'What Is All In One Hybrid Solar Inverter?' → '일체형 하이브리드 태양광 인버터란 무엇일까요?'; "
        "'Inverter+Solar Controller+Battery in One System' → '인버터+태양광 컨트롤러+배터리를 하나의 시스템으로'; "
        "'Grid' → '계통'; "
        "'Generator' → '발전기'. "
        "Keep every product, arrow, sun, bulb, appliances, tower, and background exactly. "
        "Do NOT change product casing text (ENERGY STORAGE SYSTEM, LiFePO4+MPPT+INVERTER), "
        "the xindun logo, or warning marks. Do not redesign the poster."
    ),
    (0, 1): (
        "This is a product photo of two grey batteries, a paper/manual graphic, and a black-and-white "
        "all-in-one solar generator with a green circular arrow. "
        "Translate only the English overlay on the paper graphic: "
        "'LOW FREQUENCY SOLAR GENERATOR' → '저주파 태양광 발전기'. "
        "Keep the batteries, cabinet, wheels, green arrow, and layout exactly. "
        "Do NOT change battery casing text (xindun, CE, ISO, XD 200-12, 12V200AH) or logos. Do not redesign."
    ),
    (0, 2): (
        "This is a two-panel structural diagram of a white all-in-one solar generator, front and rear. "
        "Translate only the English diagram labels to Korean, keeping the green leader lines: "
        "'LED Indicator' → 'LED 표시등'; "
        "'LCD Display' → 'LCD 디스플레이'; "
        "'12VDC Output' → '12VDC 출력'; "
        "'USB 5VDC Output' → 'USB 5VDC 출력'; "
        "'AC Output Socket' → 'AC 출력 콘센트'; "
        "'DC Output Switch' → 'DC 출력 스위치'; "
        "'AC Input / Output Switch' → 'AC 입출력 스위치'; "
        "'AC INPUT/OUTPUT SOLAR INPUT Terminal Block' → 'AC 입출력 태양광 입력 단자대'; "
        "'Battery Switch' → '배터리 스위치'; "
        "'Spare Battery' → '예비 배터리'; "
        "'RS232 Communication Interface' → 'RS232 통신 인터페이스'; "
        "'RS485 Communication Interface' → 'RS485 통신 인터페이스'. "
        "Keep the product photos, LCD, sockets, fan, and layout exactly. "
        "Do NOT change the xindun logo or labels printed on the product casing. Do not redesign."
    ),
    (0, 3): (
        "This is a cutaway product diagram of a white-and-black all-in-one unit showing internal boards and a battery. "
        "Translate only the English overlay labels to Korean: "
        "'Solar Controller' → '태양광 컨트롤러'; "
        "'Built-in MPPT' → '내장 MPPT'; "
        "'Inverter' → '인버터'; "
        "'Pure Sine Wave' → '순수 정현파'; "
        "'LiFePO4 Battery' → 'LiFePO4 배터리'; "
        "'Longer Lifespan' → '더 긴 수명'. "
        "Keep the product, internals, battery, and green leader lines exactly. "
        "Do NOT change product casing text (ENERGY STORAGE SYSTEM, LiFePO4+MPPT+INVERTER), "
        "the xindun logo, or battery label text. Do not redesign."
    ),
    (0, 4): (
        "This is a three-view structural diagram of a white-and-black all-in-one unit: front, left, and right. "
        "Translate only the English diagram labels to Korean: "
        "'LCD Display' → 'LCD 디스플레이'; "
        "'Function keys' → '기능 키'; "
        "'Up keys' → '위 키'; "
        "'Down keys' → '아래 키'; "
        "'Inverter Switch' → '인버터 스위치'; "
        "'Handle' → '손잡이'; "
        "'Battery Switch' → '배터리 스위치'; "
        "'DC Output Switch' → 'DC 출력 스위치'; "
        "'WiFi/GPRS' → 'WiFi/GPRS'; "
        "'RS485' → 'RS485'. "
        "Keep the product photos, LCD, ports, fans, and green leader lines exactly. "
        "Do NOT change the xindun logo or labels printed on the product casing "
        "(BATTERY ON, BATTERY OFF, USB, DC OUTPUT). Do not redesign."
    ),
    (0, 5): (
        "This is a marketing diagram titled Multiple Output, showing a close-up of rear ports, "
        "the full rear panel, and four icons. "
        "Translate only the English overlay text to Korean: "
        "'Multiple Output' → '다양한 출력'; "
        "'4*DC 12V 、4*USB 、 AC Output Socket and Terminal Strip' → "
        "'4*DC 12V 、4*USB 、 AC 출력 콘센트 및 단자대'; "
        "'DC OUTPUT' → 'DC 출력'; "
        "'USB' → 'USB'; "
        "'AC Output Socket' → 'AC 출력 콘센트'; "
        "'Terminal Strip' → '단자대'. "
        "Keep the product photos, icons, magnifier circle, and layout exactly. "
        "Do NOT change labels printed on the product casing "
        "(USB 5V, DC OUTPUT, AC OUTPUT, AC INPUT, BATTERY ON/OFF, CAUTION). Do not redesign."
    ),
    (1, 0): (
        "This is a green marketing infographic comparing standalone batteryless operation with a parallel system. "
        "Translate only the English overlay text to Korean: "
        "'Can Parallel Hybrid Inverter Use Batteryless Operation Mode?' → "
        "'병렬 하이브리드 인버터는 배터리 없이 운전할 수 있을까요?'; "
        "'POWER SOURCES' → '전원'; "
        "'Solar Power' → '태양광 전력'; "
        "'Mains Power' → '상용 전원'; "
        "'NO BATTERY REQUIRED' → '배터리 불필요'; "
        "'RUNS WITHOUT BATTERY' → '배터리 없이 운전'; "
        "'PARALLEL SYSTEM' → '병렬 시스템'; "
        "'BATTERY REQUIRED FOR PARALLEL OPERATION' → '병렬 운전에는 배터리 필요'; "
        "'NO BATTERYLESS MODE' → '배터리 없는 모드 불가'; "
        "'NO BACKUP POWER' → '예비 전원 없음'; "
        "'NO ENERGY STORAGE' → '에너지 저장 없음'; "
        "'GRID FAILURE' → '계통 고장'; "
        "'DIRECT POWER USE ONLY' → '직접 전력 사용만 가능'. "
        "Keep the inverters, solar panel, towers, house, meter, icons, and layout exactly. "
        "Do NOT change product casing text or the xindun logo. Do not redesign."
    ),
    (2, 0): (
        "This is a green marketing infographic about fault codes and protection, with a central white inverter. "
        "Translate only the English overlay text to Korean: "
        "'Parallel Hybrid Inverter' → '병렬 하이브리드 인버터'; "
        "'Fault Codes & Protection Functions' → '고장 코드 및 보호 기능'; "
        "'Battery Fault Codes' → '배터리 고장 코드'; "
        "'Battery Undervoltage' → '배터리 저전압'; "
        "'Overcurrent' → '과전류'; "
        "'Connection Error' → '연결 오류'; "
        "'Solar Protection' → '태양광 보호'; "
        "'Overvoltage Shield' → '과전압 차단'; "
        "'Current Limiting' → '전류 제한'; "
        "'Reverse Charging Protection' → '역충전 보호'; "
        "'Inverter Circuit Protection' → '인버터 회로 보호'; "
        "'Overload Safety' → '과부하 안전'; "
        "'Short Circuit Protection' → '단락 보호'; "
        "'Overheat Defense' → '과열 방어'; "
        "'Output Protection' → '출력 보호'; "
        "'Short Circuit Guard' → '단락 가드'; "
        "'Overload Control' → '과부하 제어'; "
        "'AC Reverse Protection' → 'AC 역류 보호'; "
        "'FAULT ALARM' → '고장 경보'. "
        "Keep the inverter, solar panel, alarm light, clipboard, magnifier, and layout exactly. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER) or the xindun logo. Do not redesign."
    ),
    (3, 0): (
        "This is an autumn marketing banner with maple leaves, solar panels, a house, a white inverter, "
        "and a white LiFePO4 battery. "
        "Translate only the English overlay text to Korean, keeping the yellow emphasis on Split Phase: "
        "'Why the Best' → '최고의'; "
        "'Split Phase' → '스플릿 페이즈'; "
        "'Solar Inverter' → '태양광 인버터가'; "
        "'Matters for Solar System?' → '태양광 시스템에 중요한 이유는?'; "
        "'Day/Night Smart Scheduling' → '주야간 스마트 스케줄링'; "
        "'Up to 6x Parallel Connection' → '최대 6대 병렬 연결'. "
        "Keep the products, house, panels, tower, leaves, and sunset exactly. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER, LiFePO4 Lithium Battery), "
        "the xindun logo, or CE marks. Do not redesign."
    ),
    (4, 0): (
        "This is a three-column marketing diagram: too many panels, proper ratio, and too few panels, "
        "each with solar panels and a white inverter. "
        "Translate only the English overlay text to Korean: "
        "'What Happens If You Connect Too Many Solar Panels to Inverter?' → "
        "'인버터에 태양광 패널을 너무 많이 연결하면 어떻게 될까요?'; "
        "'Too Many' → '너무 많음'; "
        "'Proper Ratio' → '적정 비율'; "
        "'Too Few' → '너무 적음'; "
        "'Clipping' → '클리핑'; "
        "'Power Wasted' → '전력 낭비'; "
        "'Best Efficiency' → '최고 효율'; "
        "'Grid Support' → '계통 지원'; "
        "'Battery Backup' → '배터리 백업'. "
        "Keep the panels, inverters, icons, columns, and layout exactly. "
        "Do NOT change product casing text, the xindun logo, or CE marks. Do not redesign."
    ),
}

IMAGE_SOURCES = [
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/16/202601161544446666.jpg",
            "alt_ko": "일체형 하이브리드 인버터",
            "title_ko": "일체형 하이브리드 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/16/202601161545443780.jpg",
            "alt_ko": "일체형 인버터",
            "title_ko": "일체형 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/16/202601161546138528.jpg",
            "alt_ko": "일체형 하이브리드 태양광 인버터",
            "title_ko": "일체형 하이브리드 태양광 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/16/202601161547032380.jpg",
            "alt_ko": "일체형 태양광 인버터",
            "title_ko": "일체형 태양광 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/16/202601161547371441.jpg",
            "alt_ko": "하이브리드 인버터",
            "title_ko": "하이브리드 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/16/202601161548072528.jpg",
            "alt_ko": "일체형 인버터 출력",
            "title_ko": "일체형 인버터 출력",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/13/202601131758599588.jpg",
            "alt_ko": "하이브리드 인버터 병렬",
            "title_ko": "하이브리드 인버터 병렬",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/06/21/202506211756314825.png",
            "alt_ko": "HFP 배터리리스 하이브리드 인버터",
            "title_ko": "HFP 배터리리스 하이브리드 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/06/21/202506211757093016.png",
            "alt_ko": "HFP-C 배터리리스 하이브리드 인버터",
            "title_ko": "HFP-C 배터리리스 하이브리드 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/14/202507141550028678.jpg",
            "alt_ko": "HFP-S 하이브리드 인버터",
            "title_ko": "HFP-S 하이브리드 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/14/202507141551587220.jpg",
            "alt_ko": "HFP-E 배터리리스 인버터",
            "title_ko": "HFP-E 배터리리스 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091124155414.jpg",
            "alt_ko": "HU 병렬 하이브리드 인버터",
            "title_ko": "HU 병렬 하이브리드 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091124506499.jpg",
            "alt_ko": "HP PLUS+ 병렬 하이브리드 인버터",
            "title_ko": "HP PLUS+ 병렬 하이브리드 인버터",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/13/20260113173404LoDdKT.jpg",
            "alt_ko": "병렬 하이브리드 인버터 고장 및 보호",
            "title_ko": "병렬 하이브리드 인버터 고장 및 보호",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091124506499.jpg",
            "alt_ko": "인버터 고장",
            "title_ko": "인버터 고장",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091124155414.jpg",
            "alt_ko": "인버터 보호",
            "title_ko": "인버터 보호",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/27/202512271351579370.jpg",
            "alt_ko": "최고의 스플릿 페이즈 인버터",
            "title_ko": "최고의 스플릿 페이즈 인버터",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/26/202512261546573452.jpg",
            "alt_ko": "태양광 패널과 인버터",
            "title_ko": "태양광 패널과 인버터",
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
