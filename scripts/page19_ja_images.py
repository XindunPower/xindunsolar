#!/usr/bin/env python3
"""Prepare page 19 Japanese images.

Duomi gpt-image-2 only for English marketing headlines and diagram labels.
Listing crops are the WordPress featured images. The factory collage and the
installation photo strip have no English marketing overlay and are compressed
only. Product casing text, logos, model marks and terminal silkscreen stay
unchanged. Outputs stay in output/duomi/ja/.
"""

from __future__ import annotations

import json
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))

from page1_ja_images import (  # noqa: E402
    OUT,
    assert_ja_progress_current,
    compress_only,
    run_duomi,
    size_for,
    unique_stem,
)
from page7_ja_images import SIZE_RATIOS, run_duomi_fit  # noqa: E402

UA = "Mozilla/5.0 (compatible; XindunJapaneseBot/1.0)"
PAGE_NUM = 19

NO_INV = (
    " Use Japanese characters for the translated overlay. Do not use Chinese characters. "
    "Do not write the katakana インバータ or インバーター. "
    "Do not leave the original English overlay. Do not add or remove objects. Do not redesign."
)

KEEP = (
    " Do NOT change the xindun logo, Xindun GREEN POWER, product casing text, "
    "model numbers, CE marks, ISO marks, display readings, button labels, "
    "or words printed on the product such as HYBRID SOLAR INVERTER, INVERTER on a ring, "
    "Low Frequency Inverter, Pure Sine Wave, MPPT Solar Charge Controller, "
    "LiFePO4 Lithium Battery, or SOLAR GENERATOR. "
    "Do not change terminal silkscreen. Do not move products, arrows, wires or icons."
    + NO_INV
)

HEAD_33 = (
    "Translate only the green headline. Keep it one line. "
    "'3.3 KW INVERTER?' → '3.3kWの電源は？'. "
    "Keep the four white units, the green studio background and the floor reflection. "
    + KEEP
)

BEST_33 = (
    "Translate only the red badge and the three-line headline. Keep three lines and the red badge. "
    "Red badge: 'NEW' → '新製品'. "
    "Line 1: 'WHAT IS' → '何が'. "
    "Line 2: 'THE BEST' → '最適か'. "
    "Line 3: '3.3 KW INVERTER?' → '3.3kWの電源は？'. "
    "Keep the four white units and the green background. "
    + KEEP
)

HYBRID_USE = (
    "Translate only the yellow title and the white caption lines. Keep the slash separators. "
    "'HYBRID INVERTER' → 'ハイブリッド電源'. "
    "'Remote Area' → '遠隔地'. "
    "'Home Office' → '自宅オフィス'. "
    "'Farm Agriculture' → '農場'. "
    "'Emergency Backup Power' → '非常用電源'. "
    "'RV Campervan' → 'RV・キャンパー'. "
    "Keep every installation photo and the green background. "
    + KEEP
)

LF_CROP = (
    "Translate only the large white word and the two orange badges. "
    "'INVERTER' → '電源'. "
    "Upper badge: '10kva 96v inverter' → '10kVA 96V'. "
    "Lower badge: '15kva 96v inverter' → '15kVA 96V'. "
    "Keep the white, black and yellow cabinets, solar panels, sky and grass. "
    "Do not change 'Low Frequency Inverter' or 'Pure Sine Wave' printed on the white cabinet. "
    + KEEP
)

LF_WIDE = (
    "Translate only the two-line white headline and the two orange badges. "
    "Line 1: 'LOW FREQUENCY' → '低周波'. "
    "Line 2: 'INVERTER' → '電源'. "
    "Upper badge: '10kva 96v inverter' → '10kVA 96V'. "
    "Lower badge: '15kva 96v inverter' → '15kVA 96V'. "
    "Keep the three cabinets, solar panels, sky and grass. "
    "Do not change 'Low Frequency Inverter' or 'Pure Sine Wave' printed on the white cabinet. "
    + KEEP
)

SPS = (
    "Translate only the white headline. Keep it one line. "
    "'Solar Power System' → 'ソーラー電源システム'. "
    "Keep both black cabinets, the open battery rack, solar panels, sky and buildings. "
    + KEEP
)

SPS_3P = (
    "Translate only the green badge and the white headline. "
    "Green badge: 'Three Phase Inverter' → '三相の電源'. "
    "White line: 'Solar Power System' → 'ソーラー電源システム'. "
    "Keep both black cabinets, the open battery rack, solar panels and the sky. "
    + KEEP
)

IRR = (
    "Translate only the two white lines on the green band. Keep two lines. "
    "Line 1: 'What Solar System' → 'どんなソーラーシステムが'. "
    "Line 2: 'Suitable For Irrigation?' → '灌漑に向くか？'. "
    "Keep the greenhouse, the spray bar, the black cabinet and the green grass. "
    + KEEP
)

BOAT = (
    "Translate only the two headline lines. Keep the first line white and the second line yellow. "
    "Line 1: 'How To Choose' → '選び方'. "
    "Line 2: 'The Boat Solar Panel System?' → '船舶のソーラーパネルは？'. "
    "Keep the boat, the person, the solar panels, the hull number and the sea. "
    + KEEP
)

DIAG_HFP = (
    "This is a wiring diagram of one white hybrid unit. Translate only the English diagram labels. "
    "'On&Off Grid Hybrid Solar Inverter' → '系統連系・オフグリッド両用'. "
    "'Solar Panels' → '太陽光パネル'. "
    "'Battery' → 'バッテリー'. "
    "'Power Grid' → '電力系統'. "
    "'Electric Meter' → '電力量計'. "
    "'or' → 'または'. "
    "'Generator' → '発電機'. "
    "'AC Loads' → '交流負荷'. "
    "Write または only once. "
    "Do not change 'HYBRID SOLAR INVERTER' printed on the white unit. "
    "Keep arrows, icons and the white background. "
    + KEEP
)

DIAG_DUAL = (
    "This is a wiring diagram of one white hybrid unit with two AC outputs. "
    "Translate only the English diagram labels. "
    "'On&Off Grid Hybrid Solar Inverter' → '系統連系・オフグリッド両用'. "
    "'Solar Panels' → '太陽光パネル'. "
    "'Battery' or 'Batteries' → 'バッテリー'. "
    "'Power Grid' → '電力系統'. "
    "'Electric Meter' → '電力量計'. "
    "'or' → 'または'. "
    "'Generator' → '発電機'. "
    "'AC Loads' → '交流負荷'. "
    "'Uninterrupted Power Supply(Main output)' or 'Uninterrupted Power Supply(Main Output)' → '無停電（主出力）'. "
    "'Uninterrupted Power Supply(Second output)' or 'Uninterrupted Power Supply(Second Output)' → '無停電（副出力）'. "
    "Write または only once. Write 無停電（主出力） once and 無停電（副出力） once. "
    "Do not change text printed on the unit, including INVERTER on the ring and HYBRID SOLAR INVERTER. "
    "Keep arrows, icons and the white background. "
    + KEEP
)

DIAG_HDSX = (
    "This is a three-phase cabinet wiring diagram. Translate only the English callout labels. "
    "Do not change silkscreen on the cabinet terminals. "
    "Top label 'INVERTER' → '電源'. "
    "'SOLAR PANELS' → '太陽光パネル'. "
    "'PV COMBINER' → 'PV接続箱'. "
    "'SOLAR CONTROLLER' → 'ソーラー制御器'. "
    "'12V200Ah Battery' → '12V200Ahバッテリー'. Keep 12V200Ah. "
    "'BATTERIES' → 'バッテリー'. "
    "'3-PHASE LOADS' → '三相負荷'. "
    "'1-PHASE LOADS' → '単相負荷'. "
    "'POWER GRID' → '電力系統'. "
    "'Earth Wire (GND)' → 'アース線（GND）'. "
    "'BREAKER' → 'ブレーカー'. "
    "'A Phase' → 'A相'. 'B Phase' → 'B相'. 'C Phase' → 'C相'. Keep the letter N. "
    "Keep arrows, wire colors and the white background. "
    + KEEP
)

DIAG_WD = (
    "This is a WD low-frequency cabinet wiring diagram. Translate only the English diagram labels. "
    "'RS232 (Optional)' → 'RS232（オプション）'. "
    "'RS485 (Optional)' → 'RS485（オプション）'. "
    "'Power Grid' → '電力系統'. "
    "'or' → 'または'. "
    "'Generator' → '発電機'. "
    "'Solar Panels' → '太陽光パネル'. "
    "'Solar Controller' → 'ソーラー制御器'. "
    "'Ground Line' → 'アース線'. "
    "'Batteries' → 'バッテリー'. "
    "'Rice cooker' → '炊飯器'. "
    "'Water dispenser' → 'ウォーターサーバー'. "
    "'Electromagnetic furnace' → '電磁調理器'. "
    "'Refrigerator' → '冷蔵庫'. "
    "'AIR CONDITIONER' → 'エアコン'. "
    "Write または only once. "
    "Do not change MPPT printed on the orange controller. "
    "Keep arrows, icons and the white background. "
    + KEEP
)

DIAG_WF = (
    "This is a wiring diagram of a white low-frequency unit. Translate only the English diagram labels. "
    "'Solar Panels' → '太陽光パネル'. "
    "'AC Output' → '交流出力'. "
    "'Laptop' → 'ノートパソコン'. "
    "'Printer' → 'プリンター'. "
    "'TV' → 'テレビ'. "
    "'Fans' → '扇風機'. "
    "'Water pump' → '揚水ポンプ'. "
    "'AC Input' → '交流入力'. "
    "'or' → 'または'. "
    "'Generator' → '発電機'. "
    "'Battery' → 'バッテリー'. "
    "Write または only once, between the power towers and the generator. "
    "Do not change 'Low Frequency Inverter' or 'Pure Sine Wave' printed on the white unit. "
    "Keep arrows, icons and the white background. "
    + KEEP
)

DIAG_IRR = (
    "This is an irrigation wiring diagram. Translate only the English diagram labels. "
    "'RS232 (Optional)' → 'RS232（オプション）'. "
    "'RS485 (Optional)' → 'RS485（オプション）'. "
    "'RS485-1 (Optional)' → 'RS485-1（オプション）'. "
    "'RS485-2 (Optional)' → 'RS485-2（オプション）'. "
    "'Power Grid' → '電力系統'. "
    "'or' → 'または'. "
    "'Generator' → '発電機'. "
    "'Solar Panels' → '太陽光パネル'. "
    "'Solar Controller' → 'ソーラー制御器'. "
    "'Ground Line' → 'アース線'. "
    "'Battery' → 'バッテリー'. "
    "'Water Pump' → '揚水ポンプ'. "
    "'Percussion Drill' → 'ハンマードリル'. "
    "'Irrigator' → '灌漑装置'. "
    "'AC Loads' → '交流負荷'. "
    "'A Phase' → 'A相'. 'B Phase' → 'B相'. 'C Phase' → 'C相'. Keep the letter N. "
    "Write または only once. "
    "Do not change 'MPPT Solar Charge Controller' printed on the orange controller. "
    "Do not change silkscreen on the cabinet terminals. "
    "Keep arrows, icons and the white background. "
    + KEEP
)

DIAG_DF = (
    "This is a wiring diagram of a white low-frequency unit. Translate only the English diagram labels. "
    "'Solar Panels' → '太陽光パネル'. "
    "'AC Output' → '交流出力'. "
    "'Refrigerator' → '冷蔵庫'. "
    "'Fan heater' → '温風ヒーター'. "
    "'Air conditioner' → 'エアコン'. "
    "'Heater' → 'ヒーター'. "
    "'Percussion drill' → 'ハンマードリル'. "
    "'AC Input' → '交流入力'. "
    "'or' → 'または'. "
    "'Generator' → '発電機'. "
    "'Battery' → 'バッテリー'. "
    "Write または only once, between the power towers and the generator. "
    "Do not change 'LOW FREQUENCY PV Inverter' printed on the white unit. "
    "Keep arrows, icons and the white background. "
    + KEEP
)

DIAG_ESS = (
    "This is a dense portable solar-generator wiring diagram. Translate only the English callout labels. "
    "Do not change SOLAR GENERATOR printed on the black unit, USB 5V port marks, or the 4mm² mark. "
    "Title line 1: 'Solar Generrtor: Built-in 500W 12V inverter' → 'ソーラー電源：内蔵500W 12V'. "
    "Title line 2: '+12V 20A PWM+1pc 12V 50Ah Gel battery' → '＋12V 20A PWM＋ゲル電池12V 50Ah×1'. "
    "'1pcs 160W solar panel' → '160W太陽光パネル1枚'. "
    "'Diesel generators' → 'ディーゼル発電機'. "
    "'Power Grid' → '電力系統'. "
    "'OR' → 'または'. "
    "'Breaker' → 'ブレーカー'. "
    "'Live Wire(L)' → '活線（L）'. "
    "'Neutral Wire(N)' → '中性線（N）'. "
    "'USB 5V Loads (DC 5V Output)' → 'USB 5V負荷（直流5V出力）'. "
    "'DC Loads (DC 12V Output)' → '直流負荷（直流12V出力）'. "
    "'AC Loads' → '交流負荷'. "
    "'Battery negative (connected to the black wire)' → 'バッテリー負極（黒線）'. "
    "'Battery positive (connected to the red wire)' → 'バッテリー正極（赤線）'. "
    "'12V50Ah Battery' → '12V50Ahバッテリー'. "
    "Write または only once. Keep wire colors, the + and - marks, and the white background. "
    + KEEP
)

DIAG_BOAT_WD = (
    "This is a boat-system wiring diagram of a white cabinet. Translate only the English diagram labels. "
    "Do not change silkscreen on the cabinet terminals. "
    "'Battery' → 'バッテリー'. "
    "'12V200Ah Battery' → '12V200Ahバッテリー'. Keep 12V200Ah. "
    "'solar panel' → '太陽光パネル'. "
    "'Solar Inverter' → 'ソーラー電源'. "
    "'3 in 1 out PV combiner' → '3入力1出力のPV接続箱'. "
    "'Power Grid' → '電力系統'. "
    "'Breaker' → 'ブレーカー'. "
    "'Neutral Wire(N)' → '中性線（N）'. "
    "'Line Wire (L)' → '活線（L）'. "
    "'Earth Wire(GND)' → 'アース線（GND）'. "
    "'AC loads' → '交流負荷'. "
    "Keep wire colors and the white background. "
    + KEEP
)

DUOMI_MAP: dict[tuple[int, int], str] = {
    (0, 0): "This is a 4:3 crop of a green studio banner with four white inverters. " + HEAD_33,
    (0, 1): "This is a tall green studio banner with four white inverters. " + BEST_33,
    (0, 2): DIAG_HFP,
    (0, 3): DIAG_DUAL,
    (0, 4): DIAG_DUAL,
    (0, 5): DIAG_DUAL,
    (0, 6): "This is a green collage of hybrid-inverter installations. " + HYBRID_USE,
    (1, 0): "This is a 4:3 crop of three inverter cabinets in front of solar panels. " + LF_CROP,
    (1, 1): "This is a wide banner of three inverter cabinets in front of solar panels. " + LF_WIDE,
    (1, 2): DIAG_HDSX,
    (1, 3): DIAG_WD,
    (1, 4): DIAG_WF,
    (2, 0): "This is a 4:3 crop of a black inverter and an open battery rack. " + SPS,
    (2, 1): "This is a square banner of a black inverter and an open battery rack. " + SPS_3P,
    (3, 0): "This is a 4:3 crop of a greenhouse irrigation banner. " + IRR,
    (3, 1): "This is a square greenhouse irrigation banner. " + IRR,
    (3, 2): DIAG_IRR,
    (3, 3): DIAG_IRR,
    (3, 4): DIAG_IRR,
    (4, 0): "This is a 4:3 crop of a boat with solar panels. " + BOAT,
    (4, 1): "This is a wide photo of a boat with solar panels. " + BOAT,
    (4, 2): DIAG_DF,
    (4, 3): DIAG_ESS,
    (4, 4): DIAG_BOAT_WD,
}


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ja": alt, "title_ja": alt, "stem": alt}


IMAGE_SOURCES: list[list[dict]] = [
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2025/03/17/20250317134924a4YP5f.jpg",
            "最適な3.3kWインバーターの選び方",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/03/17/202503171200505916.jpg",
            "最適な3.3kWソーラーインバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2024/11/01/202411011553297878.jpg",
            "HFP 3.3kWハイブリッドインバーターの配線図",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/202502201527344688.jpg",
            "HFP-S 3.3kWインバーターの接続",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/202502201629492750.jpg",
            "HFP-C 3.3kWソーラーインバーターの配線",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/202502201531002662.png",
            "HFP-E 3.3kWインバーターの接続",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/03/17/202503171344466372.jpg",
            "3.3kWハイブリッドインバーターの用途",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/03/17/202503171345521368.jpg",
            "インバーター工場",
        ),
    ],
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2025/03/17/20250317142020aSFqKh.jpg",
            "最適な10kVA 96Vと15kVA 96Vのインバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/03/17/202503171406329737.jpg",
            "低周波の10kVA 96Vと15kVA 96Vインバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/03/17/202503171407583585.png",
            "HDSX 10kVA 96Vインバーターの配線",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/03/17/202503171409154714.png",
            "WD 15kVA 96Vインバーターの接続",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/03/17/202503171410401386.png",
            "WF 10kVAインバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/03/17/202503171415559538.jpg",
            "10kVA 96Vと15kVA 96Vインバーターの導入事例",
        ),
    ],
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2025/03/07/20250307160659PfWKTD.jpg",
            "50kWソーラーパネルシステムの価格",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/03/07/202503071607263911.jpg",
            "50kWソーラー電源システム",
        ),
    ],
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/15/20250215151912J2oQfT.jpg",
            "灌漑に適したソーラーシステム",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/15/202502151505543762.jpg",
            "灌漑用ソーラーシステム",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/15/202502151507402887.jpg",
            "灌漑用WDシリーズのオフグリッドソーラーシステム",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/15/202502151510308833.jpg",
            "灌漑用WFシリーズのソーラーシステム",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/15/202502151511409964.jpg",
            "灌漑用HDSXシリーズのオフグリッドソーラーシステム",
        ),
    ],
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/202502201420508Ry4iQ.jpg",
            "船舶用ソーラーパネルシステムキットの選び方",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/202502201421199136.jpg",
            "小型船のソーラーパネルキット",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/202502201739564872.jpg",
            "DF船舶用ソーラーキットの配線図",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/202502201746394219.jpg",
            "ESSシリーズ小型船ソーラーパネルキットの配線",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/202502201747339324.jpg",
            "WD船舶用ソーラーシステムキットの接続",
        ),
    ],
]

IMAGE_LOG: list[dict] = []


def prepare_one(article_idx: int, img_idx: int, im: dict, stem: str) -> dict:
    ext = Path(im["src"]).suffix.lower() or ".jpg"
    if ext not in {".jpg", ".jpeg", ".png", ".webp", ".bmp"}:
        ext = ".jpg"
    local = OUT / f"_src_ja_p{PAGE_NUM}_a{article_idx}_i{img_idx}{ext}"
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
        orig_ratio = orig_wh[0] / orig_wh[1] if orig_wh[1] else 1.0
        gap = abs(SIZE_RATIOS[size] - orig_ratio)
        runner = run_duomi_fit if gap > 0.105 else run_duomi
        print(
            f"[img] a{article_idx}_i{img_idx} size={size} gap={gap:.3f} runner={runner.__name__}",
            flush=True,
        )
        result = runner(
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

    stored_method = "duomi" if str(method).startswith("duomi") else "compress"
    marker.write_text(
        json.dumps(
            {"method": stored_method, "src": im["src"], "duomi_path": duomi_path},
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    entry = {
        "article": article_idx,
        "img": img_idx,
        "local": final,
        "alt_ja": im["alt_ja"],
        "title_ja": im["title_ja"],
        "src_orig": im["src"],
        "method": method,
        "duomi_path": duomi_path,
        "orig_wh": orig_wh,
    }
    print(
        f"[img] a{article_idx}_i{img_idx} method={method} -> {final.name} "
        f"{final.stat().st_size}b {orig_wh}",
        flush=True,
    )
    return entry


def prepare_all() -> list[list[dict]]:
    assert_ja_progress_current()
    jobs = []
    for article_idx, images in enumerate(IMAGE_SOURCES):
        for img_idx, im in enumerate(images):
            stem = unique_stem(im["stem"])
            jobs.append((article_idx, img_idx, im, stem))

    prepared_map: dict[tuple[int, int], dict] = {}
    with ThreadPoolExecutor(max_workers=3) as pool:
        futures = {
            pool.submit(prepare_one, article_idx, img_idx, im, stem): (article_idx, img_idx)
            for article_idx, img_idx, im, stem in jobs
        }
        for fut in as_completed(futures):
            entry = fut.result()
            prepared_map[(entry["article"], entry["img"])] = entry

    prepared_all: list[list[dict]] = []
    IMAGE_LOG.clear()
    for article_idx, images in enumerate(IMAGE_SOURCES):
        prepared = []
        for img_idx, _im in enumerate(images):
            entry = prepared_map[(article_idx, img_idx)]
            IMAGE_LOG.append(
                {
                    "article": article_idx,
                    "img": img_idx,
                    **{
                        k: (str(v) if k == "local" else list(v) if k == "orig_wh" else v)
                        for k, v in entry.items()
                        if k not in {"article", "img"}
                    },
                }
            )
            prepared.append(entry)
        prepared_all.append(prepared)
    Path(f"/tmp/page{PAGE_NUM}_ja_image_log.json").write_text(
        json.dumps(IMAGE_LOG, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return prepared_all


if __name__ == "__main__":
    prepare_all()
    print(json.dumps(IMAGE_LOG, ensure_ascii=False, indent=2))
