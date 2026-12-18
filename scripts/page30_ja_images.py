#!/usr/bin/env python3
"""Prepare page 30 Japanese images.

Marketing headlines, product-card captions, and wiring-diagram labels go
through Duomi gpt-image-2. Factory floors, certificates, installation photos,
showrooms, and plain product shots have no English marketing overlay, so they
are compressed only. Outputs stay in output/duomi/ja/.
A marketing edit that changes layout, products, or aspect ratio is discarded
and retried from the original. It is never replaced by drawing text on the
original, and the untranslated original is not published.
Overlay copy avoids the katakana インバーター.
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
PAGE_NUM = 30

NO_INV = (
    " Use Japanese characters for the translated overlay. Do not use Chinese characters "
    "for the new overlay. Do not write the katakana インバータ or インバーター. "
    "Do not leave the original English overlay. Do not add labels that are not already drawn. "
    "Do not add or remove objects, people, or animals. Do not move products. Do not redesign."
)

KEEP = (
    " Do NOT change the xindun logo, Xindun GREEN POWER, GREENPOWER, "
    "product casing text, model numbers, CE marks, displays, port silkscreen, "
    "or the URL xindun-power.com. "
    "Do not translate Chinese characters printed inside photographs, on exhibition booths, "
    "or on the building. Do not translate wall company names. "
    "Do not change words printed on the product such as ALL IN ONE SOLAR GENERATOR, "
    "SOLAR GENERATOR, HYBRID SOLAR INVERTER, PURE SINE WAVE INVERTER, SOLAR POWER SYSTEM, "
    "SOLAR POWER INVERTER, or SOLAR INVERTER."
    + NO_INV
)

SPEC = (
    "Product sheet with a product photograph and a caption block. "
    "Do not change the photograph, the layout, the green title underline, or the bullet dots. "
    "Keep the power-range line of watts, kW, or kVA exactly as printed, including every digit. "
    "Translate only the product title and the bullet lines."
)


def _card(title_en: str, title_ja: str, extra_lines: list[tuple[str, str]], bullets: list[tuple[str, str]], extra: str = "") -> str:
    lines = [SPEC, f"Title '{title_en}' → '{title_ja}'."]
    for src, dst in extra_lines:
        lines.append(f"Line '{src}' → '{dst}'.")
    for src, dst in bullets:
        lines.append(f"Bullet '{src}' → '{dst}'.")
    if extra:
        lines.append(extra)
    lines.append(KEEP)
    return " ".join(lines)


VS = (
    "Three rounded comparison cards on a dark green background. Translate only the three white titles. "
    "'Power Inverter' → 'パワー電源'. "
    "'Solar Inverter' → 'ソーラー電源'. "
    "'UPS' → 'UPS'. "
    "Keep the red VS letters in Latin. "
    "Do NOT change any text printed on the three units."
    + KEEP
)

MOTOR = (
    "A black cabinet on the left and three callout photos on the right, joined by yellow lines. "
    "Translate only the three green labels. "
    "'Three Phase Motor' → '三相モーター'. "
    "'Blender' → 'ミキサー'. "
    "'Conveyor' → 'コンベア'. "
    "Keep three labels and the yellow lines."
    + KEEP
)

HPT = _card(
    "HP PRO-T SOLAR INVERTER",
    "HP PRO-Tソーラー電源",
    [("best inverter for home", "家庭に最適な電源")],
    [
        ("High frequency pure sine wave", "高周波の純正弦波"),
        ("Inverter built-in mppt solar charge", "MPPT太陽光充電を内蔵"),
        ("Compatible with lithium batteries", "リチウム電池に対応"),
        ("Can work without/with batteries", "電池なしでも電池ありでも動く"),
        ("RS485/WIFI remote monitoring", "RS485/WIFIで遠隔監視"),
    ],
    "Keep '1kw-8kw' unchanged. Keep MPPT, RS485 and WIFI in Latin letters. "
    "Do NOT change HYBRID SOLAR INVERTER printed on the unit.",
)

HP = _card(
    "HP PRO SOLAR INVERTER",
    "HP PROソーラー電源",
    [],
    [
        ("Combines solar energy and grid power", "太陽光と系統電力を組み合わせる"),
        ("Reduce your reliance on the grid", "系統への依存を減らす"),
        ("Battery storage for backup power", "電池に蓄えて予備電力にする"),
        ("Intelligent energy management,optimizing the utilization of solar power", "エネルギーを賢く管理し、太陽光の利用を高める"),
    ],
    "Keep '1kw-8kw' unchanged.",
)

DP = _card(
    "DP POWER INVERTER",
    "DPパワー電源",
    [],
    [
        ("Pure sine wave output", "純正弦波出力"),
        ("Toroidal transformer high efficiency", "トロイダルトランスで高効率"),
        ("One-button start with an external display screen", "外部画面でワンボタン起動"),
        ("Monitor the operation condition in real time", "稼働状態を即時に監視"),
        ("RS485 communication port/ APP", "RS485通信ポート/APP"),
    ],
    "Keep '1kw-7kw' unchanged. Keep RS485 and APP in Latin letters. "
    "Do NOT change text printed on the inverter or on the external display.",
)

DA = _card(
    "DA POWER INVERTER",
    "DAパワー電源",
    [],
    [
        ("Optimal power conversion and high efficiency", "最適な電力変換と高い効率"),
        ("Wide range of applications, from residential to RV", "住宅からRVまで幅広く使える"),
        ("Stable and uninterrupted power supply", "安定した途切れない電力"),
        ("Easy installation, operation, and monitoring", "設置、操作、監視が簡単"),
    ],
    "Keep '1kw-6kw' unchanged. Do NOT change SOLAR INVERTER printed on the blue panel.",
)

HDSX = _card(
    "HDSX UPS INVERTER",
    "HDSX UPS電源",
    [("DC to 3 Phase AC", "直流から三相交流へ")],
    [
        ("Off grid convert 3 phase to single phase/three phase.", "オフグリッドで三相を単相または三相へ"),
        ("Built-in pwm or mppt controller", "PWMまたはMPPT制御器を内蔵"),
        ("Battery charger,stable voltage, UPS backup power", "電池充電、安定電圧、UPS予備電力"),
        ("Solar charger/AC charger/ generator charger in one.", "太陽光充電、交流充電、発電機充電を一体化"),
    ],
    "Keep '4kva-200kva' unchanged. Keep PWM, MPPT, UPS and AC in Latin letters.",
)

WD = _card(
    "WD UPS INVERTER",
    "WD UPS電源",
    [],
    [
        ("Uninterrupted power supply during outages.", "停電中も途切れない電力。"),
        ("Suitable for various electronic devices.", "さまざまな電子機器に使える。"),
        ("High conversion efficiency for optimal power.", "変換効率が高く、電力を無駄にしない。"),
        ("Safeguards against voltage fluctuations and power surges.", "電圧の変動とサージから守る。"),
    ],
    "Keep '700w-40kw' unchanged.",
)

HOUSE = (
    "A house diagram with rooftop panels, a white cabinet and a power pole. "
    "Translate only the three callout labels. "
    "'Solar Panels' → 'ソーラーパネル'. "
    "'Solar Generator' → 'ソーラー発電機'. "
    "'Power grid' → '電力系統'. "
    "Do NOT change text printed on the white cabinet."
    + KEEP
)

ESS = (
    "Two all-in-one cabinets in front of an RV, with three icon captions along the bottom. "
    "Translate only the six bottom caption lines. Keep three columns and the plus signs. "
    "'Battery' → 'バッテリー'. "
    "'Lithium or Lead-acid Optional' → 'リチウムまたは鉛蓄電池を選べる'. "
    "'Solar controller' → 'ソーラー制御器'. "
    "'MPPT or PWM Optional' → 'MPPTまたはPWMを選べる'. "
    "'Inverter' → '変換装置'. "
    "'Convert DC to AC' → '直流を交流に変換'. "
    "Keep MPPT, PWM, DC and AC in Latin letters. "
    "Do NOT change ALL IN ONE SOLAR GENERATOR or SOLAR GENERATOR printed on the cabinets."
    + KEEP
)

WIRE_S = (
    "A compact wiring diagram of two black cabinets. Translate only the English diagram labels. "
    "'INVERTER' → '変換装置'. "
    "'SOLAR PANELS' → 'ソーラーパネル'. "
    "'POWER GRID' → '電力系統'. "
    "'GENERATOR' → '発電機'. "
    "'AC LOADS' → '交流負荷'. "
    "'DC LOADS' → '直流負荷'. "
    "'Fan' → '扇風機'. "
    "'Notebook Computer' → 'ノートPC'. "
    "'Hair Drier' → 'ドライヤー'. "
    "'Electric kettle' → '電気ケトル'. "
    "Keep N, L and the plus and minus signs. Keep AC and DC in Latin letters where they remain in other marks. "
    "Do NOT change SOLAR GENERATOR printed on the right cabinet."
    + KEEP
)

WIRE_L = (
    "A larger wiring diagram of one white-and-black cabinet. Translate only the English diagram labels. "
    "'DC LOADS' → '直流負荷'. "
    "'Refrigerator' → '冷蔵庫'. "
    "'Electromagnetic furnace' → '電磁調理器'. "
    "'Electric hammer' → '電動ハンマー'. "
    "'Air conditioner' → 'エアコン'. "
    "'AC LOADS' → '交流負荷'. "
    "'INVERTER' → '変換装置'. "
    "'SOLAR PANELS' → 'ソーラーパネル'. "
    "'POWER GRID' → '電力系統'. "
    "'GENERATOR' → '発電機'. "
    "'BATTERIES' → 'バッテリー'. "
    "Each '12V200Ah Battery' → '12V200Ahバッテリー'. "
    "The small word 'or' → 'または'. "
    "Keep N, L and the plus and minus signs. "
    "Do NOT change ALL IN ONE SOLAR GENERATOR printed on the cabinet."
    + KEEP
)

COMPANY = (
    "A factory photo with a green curved band and a white headline. "
    "Translate only the two-line headline. Keep two lines and the question mark. "
    "Line 1 'How To Find The World Best' → '世界で最良の'. "
    "Line 2 'Solar Inverter Company?' → 'ソーラー電源の会社は？'. "
    "Keep the logo and the URL www.xindun-power.com."
    + KEEP
)

CHARGER = (
    "A marketing banner: five inverter cabinets in front of a house with rooftop panels. "
    "Translate only the blue and black overlay lines. Keep XINDUN in Latin letters. "
    "'XINDUN Inverter plus battery charger' → 'XINDUN 電源と電池充電器'. "
    "'high frequency and low frequency' → '高周波と低周波'. "
    "'Solar/mains/generator charging' → '太陽光・商用・発電機で充電'. "
    "Keep the black URL badge www.xindun-power.com and the logo. "
    "Do NOT change text printed on the cabinets."
    + KEEP
)

DP_WIRE = (
    "A wiring diagram of a silver low-frequency inverter. Translate only the English diagram labels. "
    "The solar-panel label, including if it is misspelled 'SoarI Panels', → 'ソーラーパネル'. "
    "'Batteries' → 'バッテリー'. "
    "'DC Loads' → '直流負荷'. "
    "'Neutral Wire' → '中性線' in both places. "
    "'Live Wire' → '活線' in both places. "
    "'Ground Wire' → '接地線'. "
    "'Power Grid or Generator' → '電力系統または発電機'. "
    "'AC Loads' → '交流負荷'. "
    "'Loads for each AC output socket should not exceed 1KW' → '各交流コンセントの負荷は1KW以内'. "
    "Keep the 1KW numeral readable. "
    "Do NOT change PURE SINE WAVE INVERTER or other text printed on the unit."
    + KEEP
)

DA_WIRE = (
    "A block wiring diagram of a blue inverter. Translate only the English diagram labels. "
    "'Solar Panels' → 'ソーラーパネル'. "
    "'Power Grid' → '電力系統'. "
    "'Generator' → '発電機'. "
    "'or' → 'または'. "
    "'Solar Controller' → 'ソーラー制御器'. "
    "'Batteries' → 'バッテリー'. "
    "'AC Loads' → '交流負荷'. "
    "Do NOT change text printed on the blue inverter."
    + KEEP
)

LS_WIRE = (
    "A wiring diagram of a blue wall inverter. Translate only the English diagram labels. "
    "'Solar Panels' → 'ソーラーパネル'. "
    "'DC Loads' → '直流負荷'. "
    "'AC Input' → '交流入力'. "
    "'AC Output' → '交流出力'. "
    "'Battery' → 'バッテリー'. "
    "'Power Grid' → '電力系統'. "
    "'or' → 'または'. "
    "'Generator' → '発電機'. "
    "'AC Loads' → '交流負荷'. "
    "Keep N, L and PE. "
    "Do NOT change SOLAR POWER SYSTEM printed on the unit or the text printed on the battery."
    + KEEP
)

HP_WIRE = (
    "A wiring diagram of a white hybrid inverter. Translate only the English diagram labels. "
    "'Power Grid' → '電力系統'. "
    "'OR' → 'または'. "
    "'Generator' → '発電機'. "
    "'AC INPUT' → '交流入力'. "
    "'Solar Panels' → 'ソーラーパネル'. "
    "'Battery' → 'バッテリー'. "
    "'AC OUTPUT' → '交流出力'. "
    "'Refrigerator' → '冷蔵庫'. "
    "'Air conditioner' → 'エアコン'. "
    "'Washing machine' → '洗濯機'. "
    "'TV' → 'テレビ'. "
    "'Rice cooker' → '炊飯器'. "
    "Do NOT change HYBRID SOLAR INVERTER printed on the unit."
    + KEEP
)

WD_WIRE = (
    "A rear-view wiring diagram of a yellow-and-white cabinet. Translate only the English diagram labels. "
    "'DC Load' → '直流負荷'. "
    "'AC Loads' → '交流負荷'. "
    "'Solar Panels' → 'ソーラーパネル'. "
    "'Battery' → 'バッテリー'. "
    "'Utility Power' → '商用電源'. "
    "'Ground Line' → '接地線'. "
    "Keep N and L. "
    "Do NOT change the model text printed on the batteries."
    + KEEP
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ja": alt, "title_ja": alt, "stem": alt}


U = {
    "vs": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202102920l6AYm7.jpg",
    "room": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202103019nSosPC.jpg",
    "motor": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202103104p6IiG5.jpg",
    "family": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202103137NOGi6v.jpg",
    "hpt": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202103229IGhVMw.jpg",
    "hp": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202103228GUspD9.jpg",
    "dp": "https://www.xindun-power.com/uploadfile/2023/12/02/202312021032522gSNnj.jpg",
    "da": "https://www.xindun-power.com/uploadfile/2023/12/02/2023120210325272luFi.jpg",
    "hdsx": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202103316mp9bSU.jpg",
    "wd": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202103316jzAC34.jpg",
    "factory1": "https://www.xindun-power.com/uploadfile/2023/12/02/202312021034313aRLQZ.jpg",
    "factory2": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202103449JZPGKx.jpg",
    "pp_hero": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202094457UJs1xO.jpg",
    "pp1": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202094911bEUQ3K.jpg",
    "pp2": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202094937u8BkEU.jpg",
    "pp3": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202095152bvlTCI.jpg",
    "pp4": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202095153yYpTEO.jpg",
    "house": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202095254W4rR9C.jpg",
    "ess": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202095322C4rutY.jpg",
    "wire_s": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202095356J82W9O.jpg",
    "wire_l": "https://www.xindun-power.com/uploadfile/2023/12/02/202312020954086bjUxX.jpg",
    "office": "https://www.xindun-power.com/uploadfile/2023/12/02/202312020955204Tt2yl.jpg",
    "pp_fac1": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202095550rwHEbo.jpg",
    "pp_fac2": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202095603Bo7Mcl.jpg",
    "pump": "https://www.xindun-power.com/uploadfile/2023/07/01/202307011059343904.jpg",
    "ls": "https://www.xindun-power.com/uploadfile/2023/07/01/202307011122198647.jpg",
    "hpplus": "https://www.xindun-power.com/uploadfile/2023/07/01/202307011352406489.jpg",
    "wd_p": "https://www.xindun-power.com/uploadfile/2023/07/01/202307011135548953.jpg",
    "ess_p": "https://www.xindun-power.com/uploadfile/2023/07/01/202307011141166086.jpg",
    "pump_fac": "https://www.xindun-power.com/uploadfile/2023/07/01/202307011358212842.jpg",
    "field": "https://www.xindun-power.com/uploadfile/2023/07/01/202307011359446625.jpg",
    "install": "https://www.xindun-power.com/uploadfile/2023/07/10/202307101647443367.jpg",
    "best": "https://www.xindun-power.com/uploadfile/2023/06/17/202306171635328433.jpg",
    "showroom": "https://www.xindun-power.com/uploadfile/2023/06/17/202306171636144952.jpg",
    "best_fac": "https://www.xindun-power.com/uploadfile/2023/06/17/202306171637132852.jpg",
    "certs": "https://www.xindun-power.com/uploadfile/2023/06/17/202306171637469191.jpg",
    "lineup": "https://www.xindun-power.com/uploadfile/2023/06/20/202306200906244066.jpg",
    "team": "https://www.xindun-power.com/uploadfile/2023/06/17/202306171638563493.jpg",
    "chg": "https://www.xindun-power.com/uploadfile/2023/07/03/20230703163423MVhDTs.jpg",
    "dp_p": "https://www.xindun-power.com/uploadfile/2023/07/03/202307031540377111.jpg",
    "dp_w": "https://www.xindun-power.com/uploadfile/2023/07/03/202307031540555074.jpg",
    "da_p": "https://www.xindun-power.com/uploadfile/2023/07/03/202307031637472291.jpg",
    "da_w": "https://www.xindun-power.com/uploadfile/2023/07/03/202307031423013770.jpg",
    "ls_p": "https://www.xindun-power.com/uploadfile/2023/07/03/202307031538551338.jpg",
    "ls_w": "https://www.xindun-power.com/uploadfile/2023/07/03/202307031539161266.jpg",
    "hpt_p": "https://www.xindun-power.com/uploadfile/2023/07/03/202307031535554192.jpg",
    "hpt_w": "https://www.xindun-power.com/uploadfile/2023/07/03/202307031536142680.jpg",
    "wd_c": "https://www.xindun-power.com/uploadfile/2023/07/03/202307031641324405.jpg",
    "wd_w": "https://www.xindun-power.com/uploadfile/2023/07/03/202307031641501794.jpg",
    "chg_off": "https://www.xindun-power.com/uploadfile/2023/07/03/202307031542354449.jpg",
    "chg_fac": "https://www.xindun-power.com/uploadfile/2023/07/03/202307031651008641.jpg",
}

DUOMI_BY_URL = {
    U["vs"]: VS,
    U["motor"]: MOTOR,
    U["hpt"]: HPT,
    U["hp"]: HP,
    U["dp"]: DP,
    U["da"]: DA,
    U["hdsx"]: HDSX,
    U["wd"]: WD,
    U["house"]: HOUSE,
    U["ess"]: ESS,
    U["wire_s"]: WIRE_S,
    U["wire_l"]: WIRE_L,
    U["best"]: COMPANY,
    U["chg"]: CHARGER,
    U["dp_w"]: DP_WIRE,
    U["da_w"]: DA_WIRE,
    U["ls_w"]: LS_WIRE,
    U["hpt_w"]: HP_WIRE,
    U["wd_w"]: WD_WIRE,
}

IMAGE_SOURCES = [
    [
        _im(U["vs"], "パワーインバーターとソーラーインバーターとUPSと電動インバーター"),
        _im(U["vs"], "パワーインバーターとソーラーインバーターとUPS"),
        _im(U["room"], "ソーラーインバーターと電動インバーターの違い"),
        _im(U["motor"], "ソーラーインバーターとUPSの違い"),
        _im(U["family"], "パワーインバーターとUPSの違い"),
        _im(U["hpt"], "Xindunのソーラーインバーター HP PRO-T"),
        _im(U["hp"], "Xindunのソーラーインバーター HP PRO"),
        _im(U["dp"], "Xindunのパワーインバーター DP"),
        _im(U["da"], "Xindunのパワーインバーター DA"),
        _im(U["hdsx"], "XindunのUPS HDSX"),
        _im(U["wd"], "XindunのUPS WD"),
        _im(U["factory1"], "Xindunの電動インバーター工場"),
        _im(U["factory2"], "中国の電動インバーター Xindun Power"),
    ],
    [
        _im(U["pp_hero"], "ワンストップの解決策：プラグアンドプレイのオフグリッドソーラーシステム"),
        _im(U["pp1"], "プラグアンドプレイのソーラーシステム"),
        _im(U["pp2"], "プラグアンドプレイのソーラーキット"),
        _im(U["pp3"], "最良のプラグアンドプレイ・ソーラーパネルキット"),
        _im(U["pp4"], "プラグアンドプレイのソーラーシステム製品"),
        _im(U["house"], "プラグアンドプレイのソーラー電源システム"),
        _im(U["ess"], "プラグアンドプレイのソーラー発電機"),
        _im(U["wire_s"], "プラグアンドプレイのインバーターシステム"),
        _im(U["wire_l"], "プラグアンドプレイのPVシステム"),
        _im(U["office"], "プラグアンドプレイのオフグリッドソーラーシステム会社 Xindun Power"),
        _im(U["pp_fac1"], "プラグアンドプレイのソーラーシステム工場 Xindun"),
        _im(U["pp_fac2"], "プラグアンドプレイのソーラーシステム工場 Xindun Power"),
    ],
    [
        _im(U["pump"], "ソーラーポンプインバーターと揚水用ソーラーインバーターの違い"),
        _im(U["pump"], "ソーラーポンプインバーターと揚水用ソーラーインバーター"),
        _im(U["ls"], "LSソーラーポンプインバーター"),
        _im(U["hpplus"], "HP PLUSソーラーポンプインバーター"),
        _im(U["wd_p"], "揚水用WDソーラーインバーター"),
        _im(U["ess_p"], "揚水用ESSソーラーインバーター"),
        _im(U["pump_fac"], "ソーラーポンプインバーターのメーカー"),
        _im(U["field"], "揚水用ソーラーインバーターの事例"),
        _im(U["install"], "揚水用ソーラーインバーターの設置事例"),
    ],
    [
        _im(U["best"], "世界で最良のソーラーインバーター会社を見つけるには"),
        _im(U["best"], "世界で最良のソーラーインバーター会社をどう見つけるか"),
        _im(U["showroom"], "世界で最良のソーラーインバーター会社 Xindun"),
        _im(U["best_fac"], "世界で最良のインバーター会社 Xindun"),
        _im(U["certs"], "世界で最良のソーラーインバーターの技術認証"),
        _im(U["lineup"], "世界で最良のソーラーインバーター Xindun"),
        _im(U["team"], "世界で最良のソーラーインバーター会社 Xindunとの協力"),
    ],
    [
        _im(U["chg"], "インバーターと電池充電器"),
        _im(U["chg"], "Xindunのインバーターと電池充電器"),
        _im(U["dp_p"], "Xindun DPのインバーターと電池充電器"),
        _im(U["dp_w"], "Xindun DPのインバーターと電池充電器の配線図"),
        _im(U["da_p"], "Xindun DAのインバーターと電池充電器"),
        _im(U["da_w"], "Xindun DAのインバーターと電池充電器の配線図"),
        _im(U["ls_p"], "Xindun LSのインバーターと電池充電器"),
        _im(U["ls_w"], "Xindun LSのインバーターと電池充電器の配線図"),
        _im(U["hpt_p"], "Xindun HP PRO-Tのインバーターと電池充電器"),
        _im(U["hpt_w"], "Xindun HP PRO-Tのインバーターと電池充電器の配線図"),
        _im(U["wd_c"], "Xindun WDのインバーターと電池充電器"),
        _im(U["wd_w"], "Xindun WDのインバーターと電池充電器の配線図"),
        _im(U["chg_off"], "Xindunのインバーターと電池充電器のメーカー"),
        _im(U["chg_fac"], "Xindunのインバーターと電池充電器のメーカーと供給者"),
    ],
]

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
    cache_stem = f"_cache_p30_{digest}"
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
        duomi_path = None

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
