#!/usr/bin/env python3
"""Prepare page 22 Japanese images.

Duomi gpt-image-2 only for English marketing headlines and diagram labels.
Product studio shots, installation photos, factory floors, exhibition photos
and certificates are compressed only. Outputs stay in output/duomi/ja/.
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
PAGE_NUM = 22

NO_INV = (
    " Use Japanese characters for the translated overlay. Do not use Chinese characters. "
    "Do not write the katakana インバータ or インバーター. "
    "Do not leave the original English overlay. Do not add or remove objects, animals or people. "
    "Do not move products. Do not redesign."
)

KEEP = (
    " Do NOT change the xindun logo, Xindun GREEN POWER, product casing text, "
    "model numbers, CE marks, ISO marks, display readings, or button labels "
    "(FUNCTION, UP, DOWN, ESC, ENTER, ON, OFF). "
    "Do not change words printed on the product such as HYBRID SOLAR INVERTER, "
    "Low Frequency PV Inverter, Low Frequency Inverter, Pure Sine Wave, "
    "SOLAR POWER SYSTEM, ENERGY STORAGE SYSTEM, LiFePO4, "
    "ALL IN ONE SOLAR GENERATOR, SOLAR GENERATOR, STORAGE Power Inverter, "
    "or Pv Combiner. "
    "Keep N, L, PE, plus and minus signs, RS232 and RS485. "
    "Do not translate Chinese exhibition signs or wall company names."
    + NO_INV
)

HEAD5 = (
    "This green marketing banner has white hexagon icons of appliances on the left "
    "and solar products on the right. Translate only the white headline. "
    "'What Can A 5KW Inverter Run?' → '5kWの電源は何を動かせるか？'. "
    "Keep the same line breaks. Do not change icons, panels, or products."
    + KEEP
)

BANNER = (
    "This product lineup has one green headline badge. Translate only that headline. "
    "'Top Hybrid Solar Inverter Manufacturer In The World' → '世界有数のハイブリッド電源メーカー'. "
    "Keep the original line breaks of that headline. "
    "Keep the green '1~25KW' badge and its arrow exactly. "
    "Do NOT change 'STORAGE Power Inverter' or 'HYBRID SOLAR INVERTER' printed on the units."
    + KEEP
)

HFP = (
    "This is a wiring diagram titled 'On&Off Grid Hybrid Solar Inverter', with a white unit, "
    "panels and a battery on the left, and a meter, grid or generator, and two AC load groups on the right. "
    "Translate only overlay labels. "
    "Title 'On&Off Grid Hybrid Solar Inverter' → '系統連系・オフグリッド両用の電源'. "
    "'Solar Panels' → '太陽光パネル'. 'Battery' → 'バッテリー'. "
    "'Electric Meter' → '電力メーター'. 'Power Grid' → '電力系統'. "
    "The word 'or' → 'または'. 'Generator' → '発電機'. "
    "Both 'AC Loads' labels → '交流負荷'. "
    "Do NOT change 'HYBRID SOLAR INVERTER' on the unit."
    + KEEP
)

HFP_S = (
    "This wiring diagram has solar panels and a battery on the left, a white unit, "
    "and on the right a meter, grid or generator, one AC load group, plus two uninterrupted-supply labels. "
    "There is a generator. Translate only overlay labels. "
    "Title 'On&Off Grid Hybrid Solar Inverter' → '系統連系・オフグリッド両用の電源'. "
    "'Solar Panels' → '太陽光パネル'. 'Batteries' → 'バッテリー'. "
    "'Electric Meter' → '電力メーター'. 'Power Grid' → '電力系統'. "
    "The word 'or' → 'または'. 'Generator' → '発電機'. "
    "'AC Loads' → '交流負荷'. "
    "'Uninterrupted Power Supply(Main output)' → '無停電（主出力）'. "
    "'Uninterrupted Power Supply(Second output)' → '無停電（副出力）'. "
    "Do NOT change 'HYBRID SOLAR INVERTER' on the unit."
    + KEEP
)

HFP_C = (
    "This wiring diagram has a round black display with a green ring. "
    "Solar panels and batteries are on the left. A meter, grid or generator, and two AC load groups are on the right. "
    "Translate only overlay labels. "
    "Title 'On&Off Grid Hybrid Solar Inverter' → '系統連系・オフグリッド両用の電源'. "
    "'Solar Panels' → '太陽光パネル'. 'Batteries' → 'バッテリー'. "
    "'Electric Meter' → '電力メーター'. 'Power Grid' → '電力系統'. "
    "The word 'or' → 'または'. 'Generator' → '発電機'. "
    "Both 'AC Loads' labels → '交流負荷'. "
    "Do NOT change 'HYBRID SOLAR INVERTER' on the unit."
    + KEEP
)

HF_NOGEN = (
    "This wiring diagram has solar panels and one battery on the left, a white unit, "
    "and a meter, power grid, and two AC load groups on the right. "
    "There is NO generator. Do not add one. "
    "Translate only overlay labels. "
    "Title 'On&Off Grid Hybrid Solar Inverter' → '系統連系・オフグリッド両用の電源'. "
    "'Solar Panels' → '太陽光パネル'. 'Battery' → 'バッテリー'. "
    "'Electric Meter' → '電力メーター'. 'Power Grid' → '電力系統'. "
    "Both 'AC Loads' labels → '交流負荷'. "
    "Do NOT change 'HYBRID SOLAR INVERTER' on the unit."
    + KEEP
)

ES = (
    "This wiring diagram has a sun, four panels, four batteries, and a tall white cabinet. "
    "Translate only overlay labels. "
    "Title 'Solar On/Off Grid Inverter' → '系統連系・オフグリッド両用の電源'. "
    "'Solar Panels' → '太陽光パネル'. 'Batteries' → 'バッテリー'. "
    "'Electric Meter' → '電力メーター'. 'Power Grid' → '電力系統'. "
    "The word 'or' → 'または'. 'Generator' → '発電機'. "
    "'AC Loads' → '交流負荷'. "
    "'Uninterrupted Power Supply' → '無停電電源'. "
    "Do NOT change 'STORAGE Power Inverter' on the cabinet or the CAUTION label."
    + KEEP
)

DF_WF = (
    "This is a wiring diagram: four solar panels on top, a wall unit, utility or generator on the left, "
    "a battery, and loads on the right. Translate only the English overlay labels. "
    "'Solar Panels' → '太陽光パネル'. "
    "'AC Input' and 'or' → '交流入力' and 'または'. "
    "'Generator' → '発電機'. 'Battery' → 'バッテリー'. "
    "'AC Output' → '交流出力'. "
    "'Refrigerator' → '冷蔵庫'. 'Fan heater' → 'ファンヒーター'. "
    "'Air conditioner' → 'エアコン'. 'Heater' → '給湯器'. "
    "'Percussion drill' → 'ハンマードリル'. "
    "Do NOT change 'Low Frequency PV Inverter' or 'Pure Sine Wave' on the unit."
    + KEEP
)

LF_UTIL = (
    "This wiring diagram has solar panels, a utility grid or a generator, one battery under the unit, "
    "and five loads on the right. Translate only overlay labels. "
    "'Solar Panels' → '太陽光パネル'. 'Utility Grid' → '商用電源'. "
    "'OR' → 'または'. 'Generator' → '発電機'. 'Battery' → 'バッテリー'. "
    "'Laptop' → 'ノートパソコン'. 'Printer' → 'プリンター'. "
    "'TV' → 'テレビ'. 'Fans' → '扇風機'. 'Light' → '照明'. "
    "Do NOT change 'Low Frequency PV Inverter' or 'Pure Sine Wave' on the unit."
    + KEEP
)

WF_AC = (
    "This wiring diagram has four solar panels on top, a white floor unit, "
    "utility or generator on the left, one battery, and loads on the right. "
    "Translate only overlay labels. "
    "'Solar Panels' → '太陽光パネル'. "
    "'AC Input' and 'or' → '交流入力' and 'または'. "
    "'Generator' → '発電機'. 'Battery' → 'バッテリー'. "
    "'AC Output' → '交流出力'. "
    "'Laptop' → 'ノートパソコン'. 'Printer' → 'プリンター'. "
    "'TV' → 'テレビ'. 'Fans' → '扇風機'. 'Water pump' → '給水ポンプ'. "
    "Do NOT change 'Low Frequency Inverter' or 'Pure Sine Wave' on the unit."
    + KEEP
)

LS_BLUE = (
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
    "Do NOT change 'SOLAR POWER SYSTEM' on the blue panel or button labels."
    + KEEP
)

LS_TERM = (
    "This is a rear view of a blue wall unit with terminal blocks. Translate only overlay labels. "
    "'Solar Panels' → '太陽光パネル'. 'DC Loads' → '直流負荷'. "
    "'AC Input' → '交流入力'. 'AC Output' → '交流出力'. "
    "'Battery' → 'バッテリー'. 'Power Grid' → '電力系統'. "
    "The word 'or' → 'または'. 'Generator' → '発電機'. "
    "'AC Loads' → '交流負荷'. "
    "Keep N, L and PE next to the terminals. "
    "Do NOT change 'SOLAR POWER SYSTEM' or ON/OFF on the panel."
    + KEEP
)

WD = (
    "This wiring diagram has panels, a grid or generator, an orange solar controller, "
    "one battery, a white cabinet, and three groups of AC loads. "
    "Translate only overlay labels. "
    "'Solar Panels' → '太陽光パネル'. "
    "'Power Grid' → '電力系統'. The word 'or' → 'または'. 'Generator' → '発電機'. "
    "'Solar Controller' → 'ソーラー制御器'. 'Battery' → 'バッテリー'. "
    "'AC Loads' → '交流負荷'. "
    + KEEP
)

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
    "Do NOT change 'ENERGY STORAGE SYSTEM' or 'LiFePO4' on the unit."
    + KEEP
)

ESS_CART = (
    "This wiring diagram shows two tall black-and-white units, panels, a grid or generator, "
    "and AC and DC loads along the bottom. Translate only overlay labels. "
    "'SOLAR PANELS' → '太陽光パネル'. "
    "'POWER GRID' → '電力系統'. The word 'or' → 'または'. 'GENERATOR' → '発電機'. "
    "The label 'INVERTER' above the units → '電源'. "
    "'Fan' → '扇風機'. 'Notebook Computer' → 'ノートパソコン'. "
    "'Hair Drier' → 'ドライヤー'. 'Electric kettle' → '電気ケトル'. "
    "'AC LOADS' → '交流負荷'. 'DC LOADS' → '直流負荷'. "
    "Keep N and L on the wires. "
    "Do NOT change 'SOLAR GENERATOR' printed on the unit or the silkscreen on the switches."
    + KEEP
)

ESS_PORTS = (
    "This is a front-and-back callout of one white cabinet. Translate only the callout labels. "
    "'LED Indicator' → 'LED表示'. 'LCD Display' → 'LCD表示'. "
    "'12VDC Output' → '直流12V出力'. 'USB 5VDC Output' → 'USB直流5V出力'. "
    "'AC Output Socket' → '交流出力コンセント'. 'DC Output Switch' → '直流出力スイッチ'. "
    "'AC Input / Output Switch' → '交流入出力スイッチ'. "
    "'AC INPUT/OUTPUT SOLAR INPUT Terminal Block' → '交流入出力・太陽光入力の端子台'. "
    "'Battery Switch' → 'バッテリースイッチ'. 'Spare Battery' → '予備バッテリー'. "
    "'RS232 Communication Interface' → 'RS232通信インターフェース'. "
    "'RS485 Communication Interface' → 'RS485通信インターフェース'. "
    "Keep the numbers 12VDC and 5VDC meaning inside the Japanese labels. "
    "Do not change the xindun logo or the digits on the LCD."
    + KEEP
)

ESS_KEYS = (
    "This is a front callout of a white unit with a round display. Translate only the callout labels. "
    "'LCD Display' → 'LCD表示'. 'Function keys' → '機能キー'. "
    "'Up keys' → '上キー'. 'Down keys' → '下キー'. "
    "'Inverter Switch' → '電源スイッチ'. "
    "Do NOT change FUNCTION, UP or DOWN printed on the buttons, the display digits, "
    "or xindun GREENPOWER."
    + KEEP
)

ESS_SIDE = (
    "This shows the left and right sides of a black unit. Translate only these callouts: "
    "'Handle' → '取っ手'. 'Battery Switch' → 'バッテリースイッチ'. "
    "'DC Output Switch' → '直流出力スイッチ'. "
    "Keep the callouts 'WiFi/GPRS' and 'RS485' as WiFi/GPRS and RS485. "
    "Do NOT change any text printed on the black panel, including USB, 5V, 12V, "
    "ON, OFF, AC OUTPUT, AC INPUT, BATTERY ON and BATTERY OFF."
    + KEEP
)

WF_TROLLEY = (
    "This is a wiring diagram of a tall wheeled cabinet. Translate only overlay labels. "
    "'PV Input' → 'PV入力'. "
    "'AC Input' and 'or' → '交流入力' and 'または'. "
    "'Generator' → '発電機'. "
    "'Lead Acid/Lithium Batteries' → '鉛蓄電池／リチウムバッテリー'. "
    "'Computer/TV' → 'パソコン／テレビ'. "
    "'Pure sine wave' → '純正弦波'. "
    "'High-power Appliances' → '大電力の機器'. "
    "'Household Appliances' → '家庭用機器'. "
    "Do NOT change 'Low Frequency Inverter' printed on the unit."
    + KEEP
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ja": alt, "title_ja": alt, "stem": alt}


IMAGE_SOURCES: list[list[dict]] = [
    [
        _im("https://www.xindun-power.com/uploadfile/2024/12/16/20241216115007pZoEed.jpg", "5kWの電源は何を動かせるか"),
        _im("https://www.xindun-power.com/uploadfile/2024/12/16/202412161133047764.jpg", "5kWインバーターで動かせる家電"),
    ],
    [
        _im("https://www.xindun-power.com/uploadfile/2024/11/30/20241130114153OtgrQF.jpg", "移動式インバーター台車の製品例"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/30/202411301127445921.jpg", "2kWのインバーター台車"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/30/202411301129064894.jpg", "1kWインバーター台車の端子"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/30/202411301130267605.jpg", "3kWのインバーター台車"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/30/202411301131268998.jpg", "5kWインバーター台車の操作部"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/30/202411301132089938.jpg", "移動式インバーター台車の側面"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/30/202411301133127710.png", "5kW移動式インバーター台車"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/30/202411301134157727.jpg", "移動式インバーター台車の配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/30/202411301135533195.jpg", "移動式インバーター台車の用途"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/09/202411091713509183.jpg", "Xindun Powerのインバーター工場"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/30/202411301138492150.jpg", "太陽光の展示会と協力"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/30/202411301140514172.png", "移動式インバーター台車の認証"),
    ],
    [
        _im("https://www.xindun-power.com/uploadfile/2024/12/02/20241202155014XoHPwI.jpg", "1から25kWのハイブリッド電源"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/30/202411301340046968.jpg", "世界有数のハイブリッド電源"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/01/202411011553297878.jpg", "ハイブリッドソーラーインバーターの接続"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/30/202411301350466108.jpg", "二系統出力のハイブリッド配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/30/202411301352218756.jpg", "丸型パネルのハイブリッド配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/10/31/202410311042065073.jpg", "高周波ハイブリッドの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/30/202411301357213095.jpg", "低周波ハイブリッドの蓄電配線"),
    ],
    [
        _im("https://www.xindun-power.com/uploadfile/2024/11/09/202411091725472ZqaHI.jpg", "リチウムバッテリー付き2kW電源の製品例"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/09/202411091558044596.jpg", "LFの2kWソーラーインバーター"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/09/202411091600108703.jpg", "LF 2kWの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/09/202411091601354846.jpg", "DFの2kWリチウムバッテリーインバーター"),
        _im("https://www.xindun-power.com/uploadfile/2023/11/25/20231125171345fMB3JT.jpg", "DF 2kWの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/09/202411091605046325.jpg", "WFの2kW低周波インバーター"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/09/202411091606366102.jpg", "WF 2kWの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/09/202411091614325993.jpg", "LSの2kWリチウムバッテリーインバーター"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/09/202411091612538718.jpg", "LS 2kWの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/09/202411091616437825.jpg", "WDの2kWオフグリッドインバーター"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/09/202411091618106694.jpg", "WD 2kWの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/09/202411091620196540.jpg", "ESS-Liの2kWソーラー発電機"),
        _im("https://www.xindun-power.com/uploadfile/2024/10/15/202410151145295923.jpg", "ESS-Li 2kWの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/09/202411091625331922.jpg", "HFPの2kWハイブリッドインバーター"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/01/202411011553297878.jpg", "HFP 2kWの系統連系配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/09/202411091725298562.jpg", "2kWインバーターとバッテリーの用途"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/09/202411091713509183.jpg", "2kWインバーターの中国工場"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/09/202411091716289725.jpg", "2kWソーラーインバーターの供給"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/09/202411091718423810.jpg", "ソーラーインバーターの生産工場"),
    ],
    [
        _im("https://www.xindun-power.com/uploadfile/2024/11/07/20241107165056i5I3Fz.jpg", "1kVAソーラーハイブリッドの製品と設置"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/01/202411011519069489.jpg", "LFの1kVA低周波ソーラーインバーター"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/02/202411021801555154.jpg", "LF 1kVAの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/10/31/202410311707579406.jpg", "DFの1kVAソーラーインバーター"),
        _im("https://www.xindun-power.com/uploadfile/2023/11/25/20231125171345fMB3JT.jpg", "DF 1kVAの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/10/31/202410311701456285.jpg", "LSの1kVAソーラーインバーター"),
        _im("https://www.xindun-power.com/uploadfile/2024/10/31/202410310954245812.jpg", "LS 1kVAの端子配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/06/202411060933119523.jpg", "WDの1kVA低周波インバーター"),
        _im("https://www.xindun-power.com/uploadfile/2024/10/31/202410311716193727.jpg", "WD 1kVAの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/01/202411011540107215.jpg", "ESS-Liの1kVAソーラー発電機"),
        _im("https://www.xindun-power.com/uploadfile/2024/10/31/202410310956586221.jpg", "ESS-Li 1kVAの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/10/31/202410311724127549.jpg", "ESSの1kVA一体型ソーラー発電機"),
        _im("https://www.xindun-power.com/uploadfile/2024/10/31/202410311726521839.jpg", "ESS 1kVAの配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/10/31/202410311729041319.jpg", "HFPの1kVA高周波インバーター"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/01/202411011553297878.jpg", "HFP 1kVAのハイブリッド配線"),
        _im("https://www.xindun-power.com/uploadfile/2024/10/31/202410311732342833.jpg", "1kVAソーラーハイブリッドの設置場所"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/01/202411011601476811.jpg", "Xindunの太陽光展示会"),
        _im("https://www.xindun-power.com/uploadfile/2024/11/01/202411011607059009.jpg", "家庭用ソーラーインバーターの工場"),
    ],
]

DUOMI_MAP: dict[tuple[int, int], str] = {
    (0, 0): HEAD5,
    (0, 1): HEAD5,
    (1, 2): ESS_PORTS,
    (1, 4): ESS_KEYS,
    (1, 5): ESS_SIDE,
    (1, 7): WF_TROLLEY,
    (2, 1): BANNER,
    (2, 2): HFP,
    (2, 3): HFP_S,
    (2, 4): HFP_C,
    (2, 5): HF_NOGEN,
    (2, 6): ES,
    (3, 2): LF_UTIL,
    (3, 4): DF_WF,
    (3, 6): WF_AC,
    (3, 8): LS_BLUE,
    (3, 10): WD,
    (3, 12): ESSLI,
    (3, 14): HFP,
    (4, 2): LF_UTIL,
    (4, 4): DF_WF,
    (4, 6): LS_TERM,
    (4, 8): WD,
    (4, 10): ESSLI,
    (4, 12): ESS_CART,
    (4, 14): HFP,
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
    cache_stem = f"_cache_p22_{digest}"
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
