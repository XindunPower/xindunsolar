#!/usr/bin/env python3
"""Prepare page 21 Japanese images.

Duomi gpt-image-2 only for English marketing headlines and diagram labels.
Product studio shots, installation photos, factory floors and exhibition photos
are compressed only. Outputs stay in output/duomi/ja/.
A marketing edit that changes layout, products or aspect ratio is discarded and
retried from the original. It is never replaced by drawing text on the original,
and the untranslated original is not published.
"""

from __future__ import annotations

import hashlib
import json
import sys
import threading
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
PAGE_NUM = 21

NO_INV = (
    " Use Japanese characters for the translated overlay. Do not use Chinese characters. "
    "Do not write the katakana インバータ or インバーター. "
    "Do not leave the original English overlay. Do not add or remove objects, animals or people. "
    "Do not move products. Do not redesign."
)

KEEP = (
    " Do NOT change the xindun logo, Xindun GREEN POWER, product casing text, "
    "model numbers, CE marks, ISO marks, display readings, or button labels "
    "(FUNCTION, UP, DOWN, ESC, ENTER, MENU, SET). "
    "Do not change words printed on the product such as HYBRID SOLAR INVERTER, "
    "Low Frequency PV Inverter, Low Frequency Inverter, Pure Sine Wave, "
    "SOLAR POWER SYSTEM, ENERGY STORAGE SYSTEM, LiFePO4, "
    "ALL IN ONE SOLAR GENERATOR, or MPPT. "
    "Keep N, L, plus and minus signs, and numbers such as 12V200Ah, 3KW-160KW, RS232 and RS485. "
    "Do not translate Chinese exhibition signs or wall company names."
    + NO_INV
)

FARM_HEAD = (
    "This marketing banner shows one black floor cabinet on grass, a wooden barn behind it, "
    "and a green panel on the left. There is no cow in the foreground. "
    "Translate only the three-line white headline on the green panel. "
    "Line 1: 'What is' → '何か'. "
    "Line 2: 'Solar Farm' → 'ソーラーファームの'. "
    "Line 3: 'Inverter?' → '電源か？'. "
    "Keep three lines, white type, and the same green panel. "
    + KEEP
)

PSW_HEAD = (
    "This is a blue marketing banner: a row of inverter units in front of solar panels. "
    "Translate only the white headline along the top. Keep it one line. "
    "'Inverter PSW Low Frequency' → 'PSW低周波の電源'. "
    + KEEP
)

PHASE_HEAD = (
    "This marketing photo shows several black cabinets in a bright electrical room. "
    "Translate only the green headline and keep the green power badge. "
    "Headline: 'Off Grid 3 Phase Solar Inverter' → 'オフグリッド三相のソーラー電源'. "
    "The badge '3KW-160KW' stays '3KW-160KW'. "
    + KEEP
)

FARM_DIAG = (
    "This is a wiring diagram of an open black cabinet. Translate only the English labels. "
    "'INVERTER' above the cabinet → '電源'. "
    "'SOLAR PANELS' → '太陽光パネル'. "
    "'PV COMBINER' → 'PV接続箱'. "
    "'SOLAR CONTROLLER' → 'ソーラー制御器'. "
    "Keep '12V200Ah'. The word 'Battery' on each battery icon → 'バッテリー'. "
    "'BATTERIES' → 'バッテリー'. "
    "Keep N. 'A Phase' → 'A相'. 'B Phase' → 'B相'. 'C Phase' → 'C相'. "
    "'3-PHASE LOADS' → '三相負荷'. '1-PHASE LOADS' → '単相負荷'. "
    "'POWER GRID' → '電力系統'. "
    "'Earth Wire (GND)' → 'アース線（GND）'. "
    "'BREAKER' → 'ブレーカー'. "
    "Write each label only where it already appears. "
    + KEEP
)

HPPRO = (
    "This is a wiring diagram with a white wall unit in the center and the title 'Solar Inverter'. "
    "Translate only the English overlay labels. "
    "Title 'Solar Inverter' → 'ソーラー電源'. "
    "'Solar Panels' → '太陽光パネル'. "
    "'Generator' and the word 'or' → '発電機' and 'または'. "
    "'Power Grid' → '電力系統'. "
    "'Batteries' → 'バッテリー'. "
    "'AC Loads' → '交流負荷'. "
    "'Household Device' → '家庭用機器'. "
    "'Office Equipment' → '事務機器'. "
    "'Industrial Equipment' → '産業用機器'. "
    "Do NOT change 'HYBRID SOLAR INVERTER' on the unit. "
    + KEEP
)

LF_DIAG = (
    "This is a wiring diagram of a white wall unit. Translate only the English overlay labels. "
    "'PV Input' → 'PV入力'. "
    "'AC Input' and 'or' → '交流入力' and 'または'. "
    "'Generator' → '発電機'. "
    "'Lead Acid/Lithium Battery' → '鉛蓄電池／リチウムバッテリー'. "
    "'Computer/TV' → 'パソコン／テレビ'. "
    "'Pure sine wave' → '純正弦波'. "
    "'High-power Appliances' → '大電力の機器'. "
    "'Household Appliances' → '家庭用機器'. "
    "Do NOT change 'Low Frequency PV Inverter' printed on the unit. "
    + KEEP
)

DF_WF = (
    "This is a wiring diagram: solar panels on top, a wall unit, utility or generator on the left, "
    "a battery, and loads on the right. Translate only the English overlay labels. "
    "'Solar Panels' → '太陽光パネル'. "
    "'AC Input' and 'or' → '交流入力' and 'または'. "
    "'Generator' → '発電機'. "
    "'Battery' → 'バッテリー'. "
    "'AC Output' → '交流出力'. "
    "'Refrigerator' → '冷蔵庫'. "
    "'Fan heater' → 'ファンヒーター'. "
    "'Air conditioner' → 'エアコン'. "
    "'Heater' → '給湯器'. "
    "'Percussion drill' → 'ハンマードリル'. "
    "Do NOT change 'Low Frequency PV Inverter' or 'Pure Sine Wave' on the unit. "
    + KEEP
)

LS_DIAG = (
    "This is a wiring diagram of a blue wall unit. Translate only the English overlay labels. "
    "'SOLAR PANELS' → '太陽光パネル'. "
    "'AC INPUT' → '交流入力'. "
    "'Generator' → '発電機'. "
    "'BATTERIES' → 'バッテリー'. "
    "'AC OUTPUT' → '交流出力'. "
    "'LAPTOP' → 'ノートパソコン'. "
    "'LAMP' → '照明'. "
    "'PRINTER' → 'プリンター'. "
    "'TV' → 'テレビ'. "
    "'FAN' → '扇風機'. "
    "Do NOT change 'SOLAR POWER SYSTEM' on the blue panel or button labels. "
    + KEEP
)

WD_RICE = (
    "This is a wiring diagram of a tall white unit seen from the back. Translate only overlay labels. "
    "Keep 'RS232' and 'RS485'. '(Optional)' → '（オプション）'. "
    "'Power Grid' → '電力系統'. The word 'or' → 'または'. 'Generator' → '発電機'. "
    "'Solar Panels' → '太陽光パネル'. 'Solar Controller' → 'ソーラー制御器'. "
    "'Batteries' → 'バッテリー'. 'Ground Line' → 'アース線'. "
    "'Rice cooker' → '炊飯器'. 'Water dispenser' → 'ウォーターサーバー'. "
    "'Electromagnetic furnace' → '電磁調理器'. 'Refrigerator' → '冷蔵庫'. "
    "'AIR CONDITIONER' → 'エアコン'. "
    + KEEP
)

WD_HAMMER = (
    "This is a wiring diagram of a tall white unit seen from the back. Translate only overlay labels. "
    "Keep 'RS232' and 'RS485'. '(Optional)' → '（オプション）'. "
    "'Power Grid' → '電力系統'. The word 'or' → 'または'. 'Generator' → '発電機'. "
    "'Solar Panels' → '太陽光パネル'. 'Solar Controller' → 'ソーラー制御器'. "
    "'Batteries' → 'バッテリー'. 'Ground Line' → 'アース線'. "
    "'Water dispenser' → 'ウォーターサーバー'. 'Refrigerator' → '冷蔵庫'. "
    "'Electric hammer' → '電動ハンマー'. 'Electromagnetic furnace' → '電磁調理器'. "
    "'Air conditioner' → 'エアコン'. "
    + KEEP
)

HDSX_SAME = FARM_DIAG

ESSLI = (
    "This is a wiring diagram of a white energy-storage unit. Translate only overlay labels. "
    "'Solar Panel' → '太陽光パネル'. "
    "'AC Input' and 'or' → '交流入力' and 'または'. "
    "'Generator' → '発電機'. "
    "'DC Output' → '直流出力'. "
    "'Lamp' → '照明'. 'Mobile Phone' → '携帯電話'. 'Wireless Earphone' → 'ワイヤレスイヤホン'. "
    "'AC Output' → '交流出力'. "
    "'Laptop' → 'ノートパソコン'. 'Refrigerator' → '冷蔵庫'. "
    "'Air-conditioning' → 'エアコン'. 'Hair drier' → 'ドライヤー'. "
    "'Water dispenser' → 'ウォーターサーバー'. "
    "Do NOT change 'ENERGY STORAGE SYSTEM' or 'LiFePO4' on the unit. "
    + KEEP
)

ESS_GEN = (
    "This is a wiring diagram of a wheeled all-in-one cabinet. Translate only overlay labels. "
    "'DC LOADS' → '直流負荷'. "
    "'AC LOADS' → '交流負荷'. "
    "'Refrigerator' → '冷蔵庫'. 'Electromagnetic furnace' → '電磁調理器'. "
    "'Electric hammer' → '電動ハンマー'. 'Air conditioner' → 'エアコン'. "
    "'SOLAR PANELS' → '太陽光パネル'. "
    "'POWER GRID' → '電力系統'. The word 'or' → 'または'. 'GENERATOR' → '発電機'. "
    "Keep '12V200Ah'. The word 'Battery' on the battery icons → 'バッテリー'. "
    "'BATTERIES' → 'バッテリー'. "
    "'INVERTER' under the cabinet → '電源'. "
    "Keep N and L. Do NOT change 'ALL IN ONE SOLAR GENERATOR' on the cabinet. "
    + KEEP
)

HFP_GEN = (
    "This is a wiring diagram titled 'On&Off Grid Hybrid Solar Inverter', with a white unit, "
    "panels and a battery on the left, and a meter, grid or generator, and two AC load groups on the right. "
    "Translate only overlay labels. "
    "Title 'On&Off Grid Hybrid Solar Inverter' → '系統連系・オフグリッド両用の電源'. "
    "'Solar Panels' → '太陽光パネル'. 'Battery' → 'バッテリー'. "
    "'Electric Meter' → '電力メーター'. 'Power Grid' → '電力系統'. "
    "The word 'or' → 'または'. 'Generator' → '発電機'. "
    "Both 'AC Loads' labels → '交流負荷'. "
    "Do NOT change 'HYBRID SOLAR INVERTER' on the unit. "
    + KEEP
)

HFP_NOGEN = (
    "This is a wide wiring diagram titled 'On&Off Grid Hybrid Solar Inverter'. "
    "There is no generator in this picture. Do not add one. "
    "Translate only overlay labels. "
    "Title 'On&Off Grid Hybrid Solar Inverter' → '系統連系・オフグリッド両用の電源'. "
    "'Solar Panels' → '太陽光パネル'. 'Battery' → 'バッテリー'. "
    "'Electric Meter' → '電力メーター'. 'Power Grid' → '電力系統'. "
    "Both 'AC Loads' labels → '交流負荷'. "
    "Do NOT change 'HYBRID SOLAR INVERTER' on the unit. "
    + KEEP
)

WF48 = (
    "This is a wiring diagram: four solar panels on top, a white wall unit, "
    "utility or generator on the left, one battery below, and loads on the right. "
    "Translate only overlay labels. "
    "'Solar Panels' → '太陽光パネル'. "
    "'AC Input' and 'or' → '交流入力' and 'または'. "
    "'Generator' → '発電機'. 'Battery' → 'バッテリー'. "
    "'AC Output' → '交流出力'. "
    "'Laptop' → 'ノートパソコン'. 'Printer' → 'プリンター'. "
    "'TV' → 'テレビ'. 'Fans' → '扇風機'. 'Water pump' → '給水ポンプ'. "
    "Do NOT change 'Low Frequency Inverter' or 'Pure Sine Wave' on the unit. "
    + KEEP
)

PAR_1 = (
    "This is a parallel-wiring diagram of three white units. Translate only overlay labels. "
    "Headline: 'Parallel operation support single phase output' → '並列運転で単相出力'. "
    "'Unit 1' → '1号機'. 'Unit 2' → '2号機'. 'Unit 3' → '3号機'. "
    "'Battery' → 'バッテリー'. 'Utility Grid' → '商用電源'. 'Loads' → '負荷'. "
    "Keep N and L. "
    + KEEP
)

PAR_3 = (
    "This is a parallel-wiring diagram of nine white units in three groups. "
    "Translate only overlay labels. Keep P1, P2 and P3. "
    "Headline: 'Parallel operation support three phase output' → '並列運転で三相出力'. "
    "'Battery' → 'バッテリー'. 'Utility Grid' → '商用電源'. 'Loads' → '負荷'. "
    "Keep N and L. "
    + KEEP
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ja": alt, "title_ja": alt, "stem": alt}


IMAGE_SOURCES: list[list[dict]] = [
    [
        _im("https://www.xindun-power.com/uploadfile/2025/01/20/202501201346338EVQLh.jpg", "100kWソーラーファームの電源とは"),
        _im("https://www.xindun-power.com/uploadfile/2025/01/20/202501201346573960.jpg", "ソーラーファーム用インバーターとは"),
        _im("https://www.xindun-power.com/uploadfile/2025/01/20/202501201349589278.jpg", "農場向け100kW三相インバーター"),
        _im("https://www.xindun-power.com/uploadfile/2025/01/20/202501201350187271.jpg", "100kWソーラーファームの系統図"),
    ],
    [
        _im("https://www.xindun-power.com/uploadfile/2024/12/25/20241225134840hj0yxN.jpg", "PSW低周波インバーター"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/25/202412251201224105.jpg", "低周波PSWインバーターとは"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/28/202412281456587560.jpg", "LSシリーズ低周波インバーター"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/28/202412281457159132.jpg", "LFシリーズ低周波インバーター"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/28/202412281457335013.jpg", "DFシリーズ低周波インバーター"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/28/202412281457537249.jpg", "WDシリーズ低周波インバーター"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/28/202412281458114315.jpg", "HDSXシリーズ低周波インバーター"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/28/202412281458365283.jpg", "WFシリーズ低周波インバーター"),
    ],
    [
        _im("https://www.xindun-power.com/uploadfile/2024/12/24/20241224171614bhHyBt.jpg", "3kW MPPTインバーターの設置例"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/16/202412161152117945.png", "HP PRO-T 3kW MPPTインバーターの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/24/202412241731067479.png", "3kW MPPTインバーターの用途"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/16/202412161155415614.png", "LF 3kWソーラーインバーターの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/24/202412241734159173.png", "Xindunの3kW MPPTインバーター"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/16/202412161157491917.png", "DF 3kW MPPTインバーターの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/24/202412241736544787.png", "3kW MPPTインバーターの導入例"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/24/202412241739404082.png", "WF 3kW MPPTインバーターの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/25/202412251048449693.png", "中国工場の3kW MPPTインバーター"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/16/202412161201017261.png", "LS 3kWソーラーインバーターの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/25/202412251053191763.png", "家庭用3kW MPPTインバーター"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/25/202412251054422376.png", "WD 3kW MPPTインバーターの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/25/202412251056291316.png", "3kW MPPTインバーターの卸売"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/25/202412251058171415.png", "HDSX三相3kW MPPTインバーターの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/25/202412251059472676.png", "導入された3kWソーラーインバーター"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/25/202412251102379323.png", "ESS-Li 3kW MPPTインバーターの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/25/202412251104122085.png", "3kW MPPTインバーターの選び方"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/16/202412161342456267.png", "ESS 3kWソーラー発電機の配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/25/202412251106454825.png", "3kW一体型ソーラー発電機"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/16/202412161348304040.png", "Xindun 3kW MPPTハイブリッドの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/25/202412251111063938.png", "3kWソーラーインバーターMPPTとは"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/25/202412251118174421.jpg", "3kW MPPTインバーターの中国メーカー"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/25/202412251120367207.png", "MPPTソーラーインバーター工場"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/25/202412251122291487.jpg", "Xindun Powerの協力"),
    ],
    [
        _im("https://www.xindun-power.com/uploadfile/2024/12/25/20241225115242pTCPhj.jpg", "オフグリッド三相ソーラーインバーター"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/25/202412251156069539.jpg", "三相ソーラーインバーターとは"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/25/202412251151388118.jpg", "オフグリッド三相ソーラーインバーターの設置"),
    ],
    [
        _im("https://www.xindun-power.com/uploadfile/2024/12/16/20241216113030ktQw2s.jpg", "48V純正弦波インバーター充電器の設置例"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/16/202412161152117945.png", "HP PRO-T 48Vインバーター充電器の配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/16/202412161153535797.png", "HP PLUS+の単相並列出力"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/16/202412161154299998.png", "HP PLUS+の三相並列出力"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/16/202412161155415614.png", "LF 48V純正弦波インバーターの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/16/202412161157491917.png", "DF 48V正弦波インバーターの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/16/202412161159218612.png", "WF 48Vインバーター充電器の配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/16/202412161201017261.png", "LS 48Vインバーター充電器の配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/16/202412161337527724.jpg", "WD 48V純正弦波インバーターの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/16/202412161340176595.png", "HDSX三相48Vインバーター充電器の配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/16/202412161342456267.png", "ESS 48V正弦波インバーターの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/16/202412161344261233.png", "HF 48V純正弦波インバーターの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/16/202412161348304040.png", "HFP 48Vハイブリッドソーラーインバーターの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/16/202412161349448460.png", "48V純正弦波インバーター充電器の用途"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/16/202412161351503972.png", "48Vインバーター充電器のメーカー"),
    ],
]

DUOMI_MAP: dict[tuple[int, int], str] = {
    (0, 0): FARM_HEAD,
    (0, 1): FARM_HEAD,
    (0, 3): FARM_DIAG,
    (1, 0): PSW_HEAD,
    (1, 1): PSW_HEAD,
    (2, 1): HPPRO,
    (2, 3): LF_DIAG,
    (2, 5): DF_WF,
    (2, 7): DF_WF,
    (2, 9): LS_DIAG,
    (2, 11): WD_RICE,
    (2, 13): FARM_DIAG,
    (2, 15): ESSLI,
    (2, 17): ESS_GEN,
    (2, 19): HFP_GEN,
    (3, 0): PHASE_HEAD,
    (3, 1): PHASE_HEAD,
    (4, 1): HPPRO,
    (4, 2): PAR_1,
    (4, 3): PAR_3,
    (4, 4): LF_DIAG,
    (4, 5): DF_WF,
    (4, 6): WF48,
    (4, 7): LS_DIAG,
    (4, 8): WD_HAMMER,
    (4, 9): FARM_DIAG,
    (4, 10): ESS_GEN,
    (4, 11): HFP_NOGEN,
    (4, 12): HFP_GEN,
}

IMAGE_LOG: list[dict] = []
_URL_LOCKS: dict[str, threading.Lock] = {}
_URL_GUARD = threading.Lock()


def _url_lock(url: str) -> threading.Lock:
    with _URL_GUARD:
        lock = _URL_LOCKS.get(url)
        if lock is None:
            lock = threading.Lock()
            _URL_LOCKS[url] = lock
        return lock


def _edit(image_url: str, prompt: str, stem: str, orig_wh: tuple[int, int], orig_path: Path) -> Path | None:
    digest = hashlib.sha1(image_url.encode()).hexdigest()[:16]
    cache_stem = f"_cache_p21_{digest}"
    cache = OUT / f"{cache_stem}.jpg"
    with _url_lock(image_url):
        if cache.exists() and 0 < cache.stat().st_size <= 100 * 1024:
            with Image.open(cache) as chk:
                if chk.size == orig_wh:
                    final = OUT / f"{stem}.jpg"
                    if final.resolve() != cache.resolve():
                        final.write_bytes(cache.read_bytes())
                    print(f"[duomi] reuse cache {cache.name} -> {final.name}", flush=True)
                    return final
        size = size_for(*orig_wh)
        orig_ratio = orig_wh[0] / orig_wh[1] if orig_wh[1] else 1.0
        gap = abs(SIZE_RATIOS[size] - orig_ratio)
        runner = run_duomi_fit if gap > 0.105 else run_duomi
        print(
            f"[img] {stem[:24]} size={size} gap={gap:.3f} runner={runner.__name__}",
            flush=True,
        )
        result = runner(image_url, prompt, cache_stem, size, orig_wh, orig_path, attempts=3)
        if result is None:
            return None
        final = OUT / f"{stem}.jpg"
        if result.resolve() != final.resolve():
            final.write_bytes(result.read_bytes())
        return final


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
        result = _edit(im["src"], DUOMI_MAP[(article_idx, img_idx)], stem, orig_wh, local)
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
        json.dumps({"method": stored_method, "src": im["src"], "duomi_path": duomi_path}, ensure_ascii=False),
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
        f"[img] a{article_idx}_i{img_idx} method={method} -> {final.name} {final.stat().st_size}b {orig_wh}",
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
        for img_idx, _item in enumerate(images):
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
