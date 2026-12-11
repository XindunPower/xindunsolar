#!/usr/bin/env python3
"""Prepare page 23 Japanese images.

Duomi gpt-image-2 only for English or German marketing headlines and diagram labels.
Product studio shots, installation photos, factory floors and offices without
overlay copy are compressed only. Outputs stay in output/duomi/ja/.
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
PAGE_NUM = 23
HOST = "https://www.xindun-power.com"

NO_INV = (
    " Use Japanese characters for the translated overlay. Do not use Chinese or German characters. "
    "Do not write the katakana インバータ or インバーター. "
    "Do not leave the original English or German overlay. Do not add labels that are not already drawn. "
    "Do not add or remove objects, animals or people. Do not move products. Do not redesign."
)

KEEP = (
    " Do NOT change the xindun logo, Xindun GREEN POWER, product casing text, "
    "model numbers, CE marks, ISO marks, display readings, or button labels "
    "(FUNCTION, UP, DOWN, ESC, ENTER, ON, OFF). "
    "Do not change words printed on the product such as HYBRID SOLAR INVERTER, "
    "Low Frequency PV Inverter, Low Frequency Inverter, Pure Sine Wave, "
    "SOLAR POWER SYSTEM, ENERGY STORAGE SYSTEM, LiFePO4, ALL IN ONE SOLAR GENERATOR, "
    "SOLAR GENERATOR, or STORAGE Power Inverter. "
    "Keep N, L, PE, plus and minus signs, 12V200Ah, RS232 and RS485. "
    "Do not translate Chinese exhibition signs or wall company names."
    + NO_INV
)

WECHSEL = (
    "This product lineup has one white headline, 'Solar Wechselrichter'. "
    "Translate only that headline to 'ソーラー電源'. "
    "Keep every panel, every unit, the floor and the sky. "
    "Do NOT change the xindun GREENPOWER logo or text printed on the units."
    + KEEP
)

FACTORY_DE = (
    "This photo collage has one green numbered banner and four small caption bars. "
    "Translate only those overlays. Keep the digit 1. "
    "'CHINA SOLARFABRIK SEIT 2007' → '中国のソーラー工場 2007年創業'. "
    "'Reception' → '受付'. 'Sample Room' → 'サンプル室'. "
    "'Office' → 'オフィス'. 'Workshop' → '作業場'. "
    "Do not change the photographs or the Chinese company name on the reception wall."
    + KEEP
)

QC_DE = (
    "This factory collage has one green headline. Translate only that headline. Keep the digit 2. "
    "'STRENGE QUALITÄTSKONTROLLE UND PROZESSKONTROLLE' → '厳しい品質管理と工程管理'. "
    "Do not change the photographs."
    + KEEP
)

CUSTOMERS_DE = (
    "This customer collage has one green headline. Translate only that headline. Keep the digit 3. "
    "'MIT UNSEREN RESPEKTIERTEN KUNDEN' → '信頼するお客様とともに'. "
    "Do not change the photographs or any clothing."
    + KEEP
)

CERT_DE = (
    "This certificate collage has one green headline. Translate only that headline. Keep the digit 4. "
    "'DAS DRITTANBIETER-ZERTIFIKAT BEWEIST ZUVERLÄSSIGKEIT' → '第三者認証が信頼性を示す'. "
    "Do NOT change certificate pages, seals, signatures, CE, FC or ISO marks."
    + KEEP
)

LF_SIDE = (
    "This wiring diagram has a white wall unit, panels on the left, a grid or generator, "
    "two batteries, and three load groups on the right. Translate only overlay labels. "
    "'PV Input' → 'PV入力'. 'AC Input' → '交流入力'. 'or' → 'または'. 'Generator' → '発電機'. "
    "'Lead Acid/Lithium Battery' → '鉛蓄電池／リチウムバッテリー'. "
    "'Computer/TV' → 'パソコン／テレビ'. 'Pure sine wave' → '純正弦波'. "
    "'High-power Appliances' → '大電力の機器'. 'Household Appliances' → '家庭用機器'. "
    "Do NOT change 'Low Frequency PV Inverter' on the unit, FUNCTION, UP, DOWN, or the display."
    + KEEP
)

DF_WF = (
    "This wiring diagram has four solar panels on top, a wall or floor unit, "
    "utility or a generator on the left, a battery, and loads on the right. "
    "Translate only the English overlay labels. "
    "'Solar Panels' → '太陽光パネル'. 'AC Input' → '交流入力'. 'or' → 'または'. "
    "'Generator' → '発電機'. 'Battery' → 'バッテリー'. 'AC Output' → '交流出力'. "
    "'Refrigerator' → '冷蔵庫'. 'Fan heater' → 'ファンヒーター'. "
    "'Air conditioner' → 'エアコン'. 'Heater' → '給湯器'. 'Percussion drill' → 'ハンマードリル'. "
    "'Laptop' → 'ノートパソコン'. 'Printer' → 'プリンター'. 'TV' → 'テレビ'. "
    "'Fans' → '扇風機'. 'Water pump' → '給水ポンプ'. "
    "Do NOT change 'Low Frequency PV Inverter', 'Low Frequency Inverter' or 'Pure Sine Wave' on the unit."
    + KEEP
)

LS_BLUE = (
    "This is a wiring diagram of a blue wall unit. Translate only the English overlay labels. "
    "'SOLAR PANELS' → '太陽光パネル'. 'Solar Panels' → '太陽光パネル'. "
    "'AC INPUT' → '交流入力'. 'AC Input' → '交流入力'. "
    "'Generator' → '発電機'. 'BATTERIES' → 'バッテリー'. 'Battery' → 'バッテリー'. "
    "'AC OUTPUT' → '交流出力'. 'AC Output' → '交流出力'. "
    "'Power Grid' → '電力系統'. 'or' → 'または'. 'DC Loads' → '直流負荷'. 'AC Loads' → '交流負荷'. "
    "'LAPTOP' → 'ノートパソコン'. 'LAMP' → '照明'. 'PRINTER' → 'プリンター'. "
    "'TV' → 'テレビ'. 'FAN' → '扇風機'. "
    "Keep N, L and PE. Do NOT change 'SOLAR POWER SYSTEM' or ON/OFF."
    + KEEP
)

HDSX_STACK = (
    "This wiring diagram has a tall black cabinet. Translate only overlay labels. "
    "'SOLAR PANELS' → '太陽光パネル'. 'PV COMBINER' → 'PV接続箱'. "
    "'SOLAR CONTROLLER' → 'ソーラー制御器'. 'BATTERIES' → 'バッテリー'. "
    "'INVERTER' → '電源'. '3 PHASE LOADS' → '三相負荷'. '1 PHASE LOADS' → '単相負荷'. "
    "Do not add a generator or a utility pole if none is drawn."
    + KEEP
)

HFP = (
    "This wiring diagram has solar panels and a battery on the left, a white unit, "
    "and a meter, grid or generator, and AC loads on the right. "
    "Translate only overlay labels. "
    "'On&Off Grid Hybrid Solar Inverter' → '系統連系・オフグリッド両用の電源'. "
    "'On-Off Grid Hybrid Solar Inverter' → '系統連系・オフグリッド両用の電源'. "
    "'Solar Panels' → '太陽光パネル'. 'Battery' → 'バッテリー'. 'Batteries' → 'バッテリー'. "
    "'Electric Meter' → '電力メーター'. 'Power Grid' → '電力系統'. "
    "'or' → 'または'. 'Generator' → '発電機'. 'AC Loads' → '交流負荷'. "
    "'Uninterrupted Power Supply(Main output)' → '無停電（主出力）'. "
    "'Uninterrupted Power Supply(Second output)' → '無停電（副出力）'. "
    "Do NOT change 'HYBRID SOLAR INVERTER' on the unit."
    + KEEP
)

HYBRID_OPT = (
    "This wiring diagram shows panels, a grid or generator, a floor or wall unit, "
    "optional batteries, and AC loads. Translate only overlay labels. "
    "'On&Off Grid Hybrid Solar Inverter' → '系統連系・オフグリッド両用の電源'. "
    "'(Can work without battery)' → '（バッテリーなしでも可）'. "
    "'3 Phase Solar Inverter' → '三相の電源'. "
    "'Solar Panels' → '太陽光パネル'. 'Power Grid' → '電力系統'. 'or' → 'または'. "
    "'Generator' → '発電機'. 'AC Loads' → '交流負荷'. "
    "'Batteries (Optional)' → 'バッテリー（任意）'. 'Batteries' → 'バッテリー'. "
    "Do NOT change casing text on the unit."
    + KEEP
)

WD_APP = (
    "This wiring diagram has panels, a grid or generator, one cabinet, batteries, and appliance icons. "
    "Translate only overlay labels. "
    "'Solar Panels' → '太陽光パネル'. 'Power Grid' → '電力系統'. 'or' → 'または'. "
    "'Generator' → '発電機'. 'Inverter' → '電源'. 'Batteries' → 'バッテリー'. "
    "'AC Loads' → '交流負荷'. 'Solar Controller' → 'ソーラー制御器'. "
    "'Refrigerator' → '冷蔵庫'. 'Fan heater' → 'ファンヒーター'. "
    "'Air conditioner' → 'エアコン'. 'Water pump' → '給水ポンプ'. "
    "'Laptop' → 'ノートパソコン'. 'Printer' → 'プリンター'. 'TV' → 'テレビ'. 'Fans' → '扇風機'."
    + KEEP
)

ESS_BOX = (
    "This is a wheeled cabinet diagram. Translate only overlay labels. "
    "'DC LOADS' → '直流負荷'. 'AC LOADS' → '交流負荷'. 'SOLAR PANELS' → '太陽光パネル'. "
    "'POWER GRID' → '電力系統'. 'or' → 'または'. 'GENERATOR' → '発電機'. "
    "'BATTERIES' → 'バッテリー'. 'INVERTER' → '電源'. "
    "'Refrigerator' → '冷蔵庫'. 'Electromagnetic furnace' → '電磁調理器'. "
    "'Electric hammer' → '電動ハンマー'. 'Air conditioner' → 'エアコン'. "
    "Keep 12V200Ah, N, L, plus and minus. "
    "Do NOT change 'ALL IN ONE SOLAR GENERATOR' on the cabinet."
    + KEEP
)

ESSLI = (
    "This wiring diagram of a white storage unit has panels, a generator, DC and AC outputs, "
    "and appliance icons. Translate only overlay labels. "
    "'Solar Panel' → '太陽光パネル'. 'AC Input' → '交流入力'. 'or' → 'または'. "
    "'Generator' → '発電機'. 'DC Output' → '直流出力'. 'AC Output' → '交流出力'. "
    "'Lamp' → '照明'. 'Mobile Phone' → '携帯電話'. 'Wireless Earphone' → 'ワイヤレスイヤホン'. "
    "'Laptop' → 'ノートパソコン'. 'Refrigerator' → '冷蔵庫'. "
    "'Air-conditioning' → 'エアコン'. 'Hair drier' → 'ドライヤー'. "
    "'Water dispenser' → 'ウォーターサーバー'. "
    "Do NOT change 'ENERGY STORAGE SYSTEM' or 'LiFePO4' on the unit."
    + KEEP
)

ESS_USE = (
    "This wiring diagram shows a black cabinet, panels, grid or generator, batteries, "
    "and AC plus DC loads. Translate only overlay labels. "
    "'SOLAR PANELS' → '太陽光パネル'. 'POWER GRID' → '電力系統'. 'or' → 'または'. "
    "'GENERATOR' → '発電機'. 'INVERTER' → '電源'. "
    "'Fan' → '扇風機'. 'Notebook Computer' → 'ノートパソコン'. "
    "'Hair Drier' → 'ドライヤー'. 'Electric kettle' → '電気ケトル'. "
    "'AC LOADS' → '交流負荷'. 'DC LOADS' → '直流負荷'. "
    "The phrase about a battery pack connected in series or parallel → 'バッテリーは直列または並列'. "
    "Keep N and L. Do NOT change 'SOLAR GENERATOR' on the unit."
    + KEEP
)

HP_HOME = (
    "One wall unit in the center, three sources on the left, a battery below, "
    "a house on the right, and WiFi above. Translate only overlay labels. "
    "'Solar Panel' → '太陽光パネル'. 'Power Grid' → '電力系統'. 'Generator' → '発電機'. "
    "'Inverter' → '電源'. 'Battery' → 'バッテリー'. "
    "'Supply Power to Home/Office/School' → '住宅・オフィス・学校へ給電'. "
    "Keep 'WiFi / GPRS' and 'Internet' unchanged."
    + KEEP
)

HP_REAR = (
    "This is the rear of a long inverter. Translate only overlay labels. "
    "'Solar Panels 2' → '太陽光パネル2'. 'Solar Panels 1' → '太陽光パネル1'. "
    "'Batteries' → 'バッテリー'. 'AC Input' → '交流入力'. 'AC Output' → '交流出力'. "
    "'Power Grid' → '電力系統'. 'or' → 'または'. 'Generator' → '発電機'. "
    "'AC Loads' → '交流負荷'. Keep N, L and PE."
    + KEEP
)

PARALLEL3 = (
    "Three wall units. Translate only these labels: "
    "'Unit 1' → '1号機'. 'Unit 2' → '2号機'. 'Unit 3' → '3号機'. "
    "'Battery' → 'バッテリー'. 'Utility Grid' → '商用電源'. 'Loads' → '負荷'. "
    "Keep N and L. Do not change rear-panel silkscreen if it is shown."
    + KEEP
)

P123 = (
    "Nine wall units in groups P1, P2 and P3. Translate only: "
    "'Battery' → 'バッテリー'. 'Utility Grid' → '商用電源'. 'Loads' → '負荷'. "
    "Keep P1, P2, P3, N and L."
    + KEEP
)

SOLAR_TITLE = (
    "A white wall unit with a large title and three load boxes. Translate only overlay text. "
    "'Solar Inverter' → 'ソーラー電源'. 'Solar Panels' → '太陽光パネル'. "
    "'Generator' → '発電機'. 'or' → 'または'. 'Power Grid' → '電力系統'. "
    "'Batteries' → 'バッテリー'. 'AC Loads' → '交流負荷'. "
    "'Household Device' → '家庭用機器'. 'Office Equipment' → '事務機器'. "
    "'Industrial Equipment' → '産業用機器'. "
    "Do NOT change 'HYBRID SOLAR INVERTER' on the casing."
    + KEEP
)

CT_USE = (
    "A small white inverter with USB and DC ports, panels, a battery, and AC loads. "
    "Translate only overlay labels. "
    "'Solar Panels' → '太陽光パネル'. 'Battery' → 'バッテリー'. "
    "'DC Loads' → '直流負荷'. Keep 'USB 5V' and 'DC 12V' as USB 5V and 直流12V. "
    "'AC Loads' → '交流負荷'. 'AC Input' → '交流入力'. 'AC Output' → '交流出力'. "
    "'Power Grid' → '電力系統'. 'or' → 'または'. 'Generator' → '発電機'. "
    "'Refrigerator' → '冷蔵庫'. 'Fan heater' → 'ファンヒーター'. "
    "'Air conditioner' → 'エアコン'. 'House' → '住宅'. 'Percussion drill' → 'ハンマードリル'."
    + KEEP
)


def u(path: str) -> str:
    if path.startswith("http"):
        return path
    return HOST + path


def _im(src: str, alt: str) -> dict:
    return {"src": u(src), "alt_ja": alt, "title_ja": alt, "stem": alt}


IMAGE_SOURCES: list[list[dict]] = [
    [
        _im("/uploadfile/2024/10/31/20241031101056dLbA4u.jpg", "4キロワットのソーラーインバーターの設置例"),
        _im("/uploadfile/2024/08/28/202408281504199926.jpg", "LFの4キロワット配線"),
        _im("/uploadfile/2023/11/25/20231125171345fMB3JT.jpg", "DFの4キロワット配線"),
        _im("/uploadfile/2024/10/31/202410310953097995.jpg", "WFの4キロワット配線"),
        _im("/uploadfile/2024/10/31/202410310954245812.jpg", "LSの4キロワット配線"),
        _im("/uploadfile/2024/10/31/202410310955287320.jpg", "HDSXの4キロワット配線"),
        _im("/uploadfile/2024/10/31/202410310956586221.jpg", "ESS-Liの4キロワット配線"),
        _im("/uploadfile/2024/10/31/202410310959575831.jpg", "HFPの4キロワット配線"),
        _im("/uploadfile/2024/10/31/202410311002144914.jpg", "4キロワット機の用途"),
        _im("/uploadfile/2024/10/31/202410311005334006.jpg", "Xindun Powerの事務所"),
        _im("/uploadfile/2024/10/31/202410311006334774.jpg", "中国のインバーター工場"),
    ],
    [
        _im("/uploadfile/2024/10/31/202410311120003Jxgu6.jpg", "15キロワットのソーラーインバーターの設置例"),
        _im("/uploadfile/2024/10/31/202410311059275619.jpg", "WDの15キロワットインバーター"),
        _im("/uploadfile/2024/10/31/202410311101142137.jpg", "WD 15キロワットの配線"),
        _im("/uploadfile/2024/10/31/202410311102497132.jpg", "三相15キロワットの製品"),
        _im("/uploadfile/2024/10/31/202410311106275402.jpg", "三相15キロワットの接続"),
        _im("/uploadfile/2024/10/31/202410311107565138.jpg", "15キロワット低周波機の表示"),
        _im("/uploadfile/2024/10/31/202410311109218818.jpg", "15キロワットの配線"),
        _im("/uploadfile/2024/11/02/202411021750389111.jpg", "ZRSの15キロワットインバーター"),
        _im("/uploadfile/2024/10/31/202410311112463795.jpg", "ZRS 15キロワットの接続図"),
        _im("/uploadfile/2024/10/31/202410311114264978.jpg", "15キロワット機の設置場所"),
        _im("/uploadfile/2024/10/31/202410311005334006.jpg", "ソーラーインバーターの中国事務所"),
        _im("/uploadfile/2024/10/31/202410311006334774.jpg", "インバーターメーカーの工場"),
    ],
    [
        _im("/uploadfile/2024/10/31/20241031105124mIOct9.jpg", "6キロワットのソーラーインバーターの設置例"),
        _im("/uploadfile/2024/08/28/202408281504199926.jpg", "中国製LFの6キロワット配線"),
        _im("/uploadfile/2023/11/25/20231125171345fMB3JT.jpg", "DFの6キロワット低周波配線"),
        _im("/uploadfile/2024/10/31/202410310953097995.jpg", "WFの6キロワット配線"),
        _im("/uploadfile/2024/10/31/202410310954245812.jpg", "LSの6キロワット配線"),
        _im("/uploadfile/2024/10/31/202410311033015214.jpg", "WDの6キロワットソーラーインバーター"),
        _im("/uploadfile/2024/10/31/202410310956586221.jpg", "ESS-Liの6キロワット配線"),
        _im("/uploadfile/2024/11/04/202411040850296527.jpg", "ESS一体型ソーラー発電機の配線"),
        _im("/uploadfile/2024/10/31/202410311042065073.jpg", "HFハイブリッドの配線"),
        _im("/uploadfile/2024/10/31/202410310959575831.jpg", "HFPハイブリッドの配線"),
        _im("/uploadfile/2024/10/31/202410311045037511.jpg", "6キロワット機の設置"),
        _im("/uploadfile/2024/10/31/202410311005334006.jpg", "Xindun Power中国事務所"),
        _im("/uploadfile/2024/10/31/202410311006334774.jpg", "6キロワット機の生産工場"),
    ],
    [
        _im("/uploadfile/2024/11/06/20241106085141a2m58P.jpg", "20キロワットのソーラーインバーターの設置例"),
        _im("/uploadfile/2024/10/31/202410311109218818.jpg", "20キロワット機の配線"),
        _im("/uploadfile/2024/10/31/202410311141272327.jpg", "20キロワット機の設置"),
        _im("/uploadfile/2024/10/31/202410311101142137.jpg", "ソーラーインバーターの運転"),
        _im("/uploadfile/2024/10/31/202410311146594129.jpg", "20キロワット機が向く場所"),
        _im("/uploadfile/2024/10/31/202410311106275402.jpg", "20キロワット機の働き"),
        _im("/uploadfile/2024/10/31/202410311408582533.jpg", "三相20キロワット機の設置"),
        _im("/uploadfile/2024/10/31/202410311153216355.jpg", "20キロワットの直流交流変換"),
        _im("/uploadfile/2024/10/31/202410311154556121.jpg", "Xindun 20キロワット機の用途"),
        _im("/uploadfile/2024/10/31/202410311156589541.png", "仏山のXindun本社"),
        _im("/uploadfile/2024/10/31/202410311159546513.png", "インバーターのOEM工場"),
    ],
    [
        _im("/uploadfile/upload/2022-08/04/OffGridPVWechselrichterSolar.jpg", "オフグリッドのソーラー電源"),
        _im("/uploadfile/upload/2022-08/05/OffGridSolarPVWechselrichter.jpg", "オフグリッドPVのソーラー電源"),
        _im("/uploadfile/upload/2022-08/04/HPPLUSSolarWechselrichter.jpg", "HP PLUSのオフグリッド電源"),
        _im("/uploadfile/upload/2022-08/04/HPPLUSSolarWechselrichterohneparallel.jpg", "バッテリーなしのHP PLUS配線"),
        _im("/uploadfile/upload/2022-08/04/HPPLUSSolarWechselrichterParallel.jpg", "HP PLUSの並列配線"),
        _im("/uploadfile/2024/08/27/202408271436547689.jpg", "HP PLUS+のオフグリッド電源"),
        _im("/uploadfile/2024/10/15/202410151138082598.jpg", "単相出力の並列配線"),
        _im("/uploadfile/2024/10/15/202410151159558052.jpg", "三相出力の並列配線"),
        _im("/uploadfile/2024/10/15/202410151151307876.jpg", "HFPのオフグリッド電源"),
        _im("/uploadfile/2024/09/29/202409291438062189.jpg", "HFPの使い方"),
        _im("/uploadfile/2024/10/15/202410151203438188.jpg", "HP PRO-Tのオフグリッド電源"),
        _im("/uploadfile/2024/08/27/202408271420161484.jpg", "ソーラー電源の接続"),
        _im("/uploadfile/upload/2022-08/04/HPSolarWechselrichter.jpg", "HPのオフグリッド電源"),
        _im("/uploadfile/upload/2022-08/04/WieManSolarWechselrichterVerwendetHP.jpg", "HP背面の配線"),
        _im("/uploadfile/upload/2022-08/04/LSSolarWechselrichter.jpg", "LSのオフグリッド電源"),
        _im("/uploadfile/upload/2022-08/05/WieManSolarWechselrichterVerwendetLS.jpg", "LSの使い方"),
        _im("/uploadfile/upload/2022-08/04/CTSolarWechselrichter.jpg", "CTのオフグリッド電源"),
        _im("/uploadfile/upload/2022-08/05/WieManSolarWechselrichterVerwendetCT.jpg", "CTの使い方"),
        _im("/uploadfile/upload/2022-08/04/WDSolarWechselrichter.jpg", "WDのオフグリッド電源"),
        _im("/uploadfile/upload/2022-08/05/WieManSolarWechselrichterVerwendetWD.jpg", "WDの使い方"),
        _im("/uploadfile/2024/03/04/20240304162327ASPtyF.jpg", "DFのオフグリッド電源"),
        _im("/uploadfile/2023/11/25/20231125171345fMB3JT.jpg", "DFの使い方"),
        _im("/uploadfile/2024/08/28/202408281503204754.jpg", "LFのオフグリッド電源"),
        _im("/uploadfile/2024/08/28/202408281504199926.jpg", "LFの使い方"),
        _im("/uploadfile/2024/08/28/202408281528217092.jpg", "WFのオフグリッド電源"),
        _im("/uploadfile/2024/08/28/202408281730337751.jpg", "WFの使い方"),
        _im("/uploadfile/upload/2022-08/04/ESSSolarWechselrichter.jpg", "ESSのオフグリッド電源"),
        _im("/uploadfile/upload/2022-08/05/WieManSolarWechselrichterVerwendetESS.jpg", "ESSの使い方"),
        _im("/uploadfile/2024/10/15/202410151150396319.jpg", "ESS-Liのオフグリッド電源"),
        _im("/uploadfile/2024/10/15/202410151145295923.jpg", "ESS-Liの使い方"),
        _im("/uploadfile/upload/2022-08/04/ZRSSolarWechselrichter-00a7a.jpg", "ZRSのオフグリッド電源"),
        _im("/uploadfile/upload/2022-08/05/WieManSolarWechselrichterVerwendetZRS-9939e.jpg", "ZRSの使い方"),
        _im("/uploadfile/upload/2022-08/04/HDSXSolarWechselrichter.jpg", "HDSXのオフグリッド電源"),
        _im("/uploadfile/upload/2022-08/05/WieManSolarWechselrichterVerwendetHDSX.jpg", "三相PV電源の使い方"),
        _im("/uploadfile/upload/2022-08/05/xindunoffgridsolarwechselrichter_01.jpg", "中国のソーラー工場"),
        _im("/uploadfile/upload/2022-08/05/xindunoffgridsolarwechselrichter_02.jpg", "品質管理と工程管理"),
        _im("/uploadfile/upload/2022-08/05/xindunoffgridsolarwechselrichter_03.jpg", "信頼するお客様"),
        _im("/uploadfile/upload/2022-08/05/xindunoffgridsolarwechselrichter_04.jpg", "第三者認証"),
    ],
]

DUOMI_BY_URL: dict[str, str] = {
    u("/uploadfile/2024/08/28/202408281504199926.jpg"): LF_SIDE,
    u("/uploadfile/2023/11/25/20231125171345fMB3JT.jpg"): DF_WF,
    u("/uploadfile/2024/10/31/202410310953097995.jpg"): DF_WF,
    u("/uploadfile/2024/10/31/202410310954245812.jpg"): LS_BLUE,
    u("/uploadfile/2024/10/31/202410310955287320.jpg"): HDSX_STACK,
    u("/uploadfile/2024/10/31/202410310956586221.jpg"): ESSLI,
    u("/uploadfile/2024/10/31/202410310959575831.jpg"): HFP,
    u("/uploadfile/2024/10/31/202410311101142137.jpg"): WD_APP,
    u("/uploadfile/2024/10/31/202410311106275402.jpg"): HDSX_STACK,
    u("/uploadfile/2024/10/31/202410311109218818.jpg"): DF_WF,
    u("/uploadfile/2024/10/31/202410311112463795.jpg"): HYBRID_OPT,
    u("/uploadfile/2024/11/04/202411040850296527.jpg"): ESS_BOX,
    u("/uploadfile/2024/10/31/202410311042065073.jpg"): HFP,
    u("/uploadfile/2024/10/31/202410311153216355.jpg"): HYBRID_OPT,
    u("/uploadfile/upload/2022-08/04/OffGridPVWechselrichterSolar.jpg"): WECHSEL,
    u("/uploadfile/upload/2022-08/05/OffGridSolarPVWechselrichter.jpg"): WECHSEL,
    u("/uploadfile/upload/2022-08/04/HPPLUSSolarWechselrichterohneparallel.jpg"): HP_HOME,
    u("/uploadfile/upload/2022-08/04/HPPLUSSolarWechselrichterParallel.jpg"): PARALLEL3,
    u("/uploadfile/2024/10/15/202410151138082598.jpg"): PARALLEL3,
    u("/uploadfile/2024/10/15/202410151159558052.jpg"): P123,
    u("/uploadfile/2024/09/29/202409291438062189.jpg"): HFP,
    u("/uploadfile/2024/08/27/202408271420161484.jpg"): SOLAR_TITLE,
    u("/uploadfile/upload/2022-08/04/WieManSolarWechselrichterVerwendetHP.jpg"): HP_REAR,
    u("/uploadfile/upload/2022-08/05/WieManSolarWechselrichterVerwendetLS.jpg"): LS_BLUE,
    u("/uploadfile/upload/2022-08/05/WieManSolarWechselrichterVerwendetCT.jpg"): CT_USE,
    u("/uploadfile/upload/2022-08/05/WieManSolarWechselrichterVerwendetWD.jpg"): WD_APP,
    u("/uploadfile/2024/08/28/202408281730337751.jpg"): DF_WF,
    u("/uploadfile/upload/2022-08/05/WieManSolarWechselrichterVerwendetESS.jpg"): ESS_USE,
    u("/uploadfile/2024/10/15/202410151145295923.jpg"): ESSLI,
    u("/uploadfile/upload/2022-08/05/WieManSolarWechselrichterVerwendetZRS-9939e.jpg"): HYBRID_OPT,
    u("/uploadfile/upload/2022-08/05/WieManSolarWechselrichterVerwendetHDSX.jpg"): HYBRID_OPT,
    u("/uploadfile/upload/2022-08/05/xindunoffgridsolarwechselrichter_01.jpg"): FACTORY_DE,
    u("/uploadfile/upload/2022-08/05/xindunoffgridsolarwechselrichter_02.jpg"): QC_DE,
    u("/uploadfile/upload/2022-08/05/xindunoffgridsolarwechselrichter_03.jpg"): CUSTOMERS_DE,
    u("/uploadfile/upload/2022-08/05/xindunoffgridsolarwechselrichter_04.jpg"): CERT_DE,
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
    cache_stem = f"_cache_p23_{digest}"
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
        print(f"[img] {stem[:24]} size={size} gap={gap:.3f} runner={runner.__name__}", flush=True)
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

    need_duomi = im["src"] in DUOMI_BY_URL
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
        result = _edit(im["src"], DUOMI_BY_URL[im["src"]], stem, orig_wh, local)
        if result is None:
            raise RuntimeError(
                f"Duomi edit failed for a{article_idx}_i{img_idx} {im['src']}; "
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
