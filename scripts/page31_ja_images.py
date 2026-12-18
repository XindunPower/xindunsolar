#!/usr/bin/env python3
"""Prepare page 31 Japanese images.

Marketing headlines and wiring-diagram callouts go through Duomi gpt-image-2.
Product studio shots, factory floors, certificates, installation photos, and
the reception wall (Chinese company name) have no English marketing overlay,
so they are compressed only. Outputs stay in output/duomi/ja/.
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
PAGE_NUM = 31

NO_INV = (
    " Use Japanese characters for the translated overlay. Do not use Chinese characters "
    "for the new overlay. Do not write the katakana インバータ or インバーター. "
    "Do not leave the original English overlay. Do not add labels that are not already drawn. "
    "Do not add or remove objects, people, or animals. Do not move products. Do not redesign."
)

KEEP = (
    " Do NOT change the xindun logo, Xindun GREEN POWER, GREENPOWER, "
    "product casing text, model numbers, CE marks, displays, port silkscreen, "
    "or the URL www.xindun-power.com. "
    "Do not translate Chinese characters on the building or the reception wall. "
    "Do not change words printed on the product such as ALL IN ONE SOLAR GENERATOR, "
    "SOLAR GENERATOR, HYBRID SOLAR INVERTER, SOLAR POWER SYSTEM, SOLAR POWER INVERTER, "
    "or SOLAR INVERTER. Keep every watt, volt, and ampere number exactly."
    + NO_INV
)

WIRE = (
    "This is a wiring diagram. Translate only the English callout captions. "
    "Keep arrows, wire colors, icons, and the product photograph. "
    "Do not change letters printed on the terminal block such as N, L, PE, "
    "BATTERY, AC INPUT, AC OUTPUT, SOLAR, or ATTENTION."
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ja": alt, "title_ja": alt, "stem": alt}


# Article heroes are also the listing crop, so index 0 is the featured image
# and the same file is repeated as the first body image.
A0 = [
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031532427112.jpg",
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031534022028.jpg",
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031534523178.jpg",
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031535554192.jpg",
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031536142680.jpg",
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031537393320.jpg",
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031538105222.jpg",
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031538551338.jpg",
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031539161266.jpg",
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031540377111.jpg",
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031540555074.jpg",
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031542354449.jpg",
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031543071557.jpg",
]
A1 = [
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031151354439.jpg",
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031419001752.jpg",
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031419437480.jpg",
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031420069630.jpg",
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031421135640.jpg",
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031421343400.jpg",
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031422394439.jpg",
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031423013770.jpg",
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031424025429.jpg",
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031424241914.jpg",
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031424482442.jpg",
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031426332462.jpg",
    "https://www.xindun-power.com/uploadfile/2023/07/03/202307031427315479.jpg",
]
A2 = [
    "https://www.xindun-power.com/uploadfile/2023/06/21/202306210959554588.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/21/202306211000289899.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/21/202306211000581722.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/21/202306211002027249.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/21/202306211002228724.jpg",
]
A3 = [
    "https://www.xindun-power.com/uploadfile/2023/06/14/202306141533206457.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/14/202306141533546585.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/14/202306141534269715.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/14/202306141540032099.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/14/202306141625335263.jpg",
]
A4 = [
    "https://www.xindun-power.com/uploadfile/2023/06/13/202306131200132888.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/12/202306121131265267.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/12/202306121135072675.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/12/202306121133453834.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/13/202306131611256337.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/14/202306140857527851.jpg",
]

DUOMI_BY_URL = {
    A0[0]: (
        "Daylight marketing banner. A green panel on the left and four inverter units on the right. "
        "Translate only the white headline on the green panel: "
        "'Inverter with solar mppt & mains charger' → 'ソーラーMPPTと商用充電を備えた電源'. "
        "Keep www.xindun-power.com, the sky, flowers, and every product."
        + KEEP
    ),
    A0[1]: (
        "A white wall unit with a speech bubble over a circuit board and a crossed-out battery. "
        "Translate only the blue headline and the bubble caption. "
        "'Built-In MPPT Can Be Used Without Battery' → '内蔵MPPTはバッテリーなしでも使える'. "
        "'Built-in MPPT' → '内蔵MPPT'. "
        "Keep MPPT in Latin letters. Keep the crossed-out battery icon."
        + KEEP
    ),
    A0[2]: (
        "A white wall unit under a blue headline, with a pale 60A watermark. "
        "Translate only the headline and the three-line caption. Keep 60A and 30A. "
        "'Mains charging current' → '商用充電電流'. "
        "'The mains charging current is very large and can reach 60A,' → '商用の充電電流は非常に大きく、60Aに達します。'. "
        "'Far more than the 30A maximum current of the low frequency inverter' → '低周波電源の最大30Aを大きく上回ります'. "
        "Keep the pale 60A watermark."
        + KEEP
    ),
    A0[4]: (
        WIRE
        + " 'Power Grid' → '電力系統'. 'OR' → 'または'. 'Generator' → '発電機'. "
        "'AC INPUT' → '交流入力'. 'Solar Panels' → 'ソーラーパネル'. 'Battery' → 'バッテリー'. "
        "'AC OUTPUT' → '交流出力'. 'Refrigerator' → '冷蔵庫'. 'Air conditioner' → 'エアコン'. "
        "'Washing machine' → '洗濯機'. 'TV' → 'テレビ'. 'Rice cooker' → '炊飯器'."
        + KEEP
    ),
    A0[6]: (
        WIRE
        + " 'Batteries' → 'バッテリー'. 'AC Input' → '交流入力'. 'Solar Panels' → 'ソーラーパネル'. "
        "'AC Loads' → '交流負荷'. 'Power Grid' → '電力系統'. 'or' → 'または'. 'Generator' → '発電機'."
        + KEEP
    ),
    A0[8]: (
        WIRE
        + " 'Solar Panels' → 'ソーラーパネル'. 'DC Loads' → '直流負荷'. 'AC Input' → '交流入力'. "
        "'AC Output' → '交流出力'. 'Battery' → 'バッテリー'. 'Power Grid' → '電力系統'. "
        "'or' → 'または'. 'Generator' → '発電機'. 'AC Loads' → '交流負荷'."
        + KEEP
    ),
    A0[10]: (
        WIRE
        + " Keep 1KW. 'Batteries' → 'バッテリー'. The misspelled 'Soarl Panels' → 'ソーラーパネル'. "
        "'Neutral Wire' → '中性線'. 'Live Wire' → '活線'. 'Ground Wire' → '接地線'. "
        "'Loads for each AC output socket should not exceed 1KW' → '各交流出力コンセントの負荷は1KW以内'. "
        "'AC Loads' → '交流負荷'. 'DC Loads' → '直流負荷'. "
        "'Power Grid or Generator' → '電力系統または発電機'."
        + KEEP
    ),
    A1[0]: (
        "Green marketing banner with several portable units on the right. "
        "Translate only the white overlay. "
        "'Plug n Play' → 'プラグアンドプレイ'. "
        "'What is a plug and play inverter?' → 'プラグアンドプレイの電源とは？'. "
        "Keep www.xindun-power.com and every product."
        + KEEP
    ),
    A1[1]: (
        "Four portable units and a round close-up of a socket. "
        "Translate only the caption under the round photo. Keep 'AC 220V' in Latin, including inside the circle. "
        "'MULTI-FUNCTION SOCKET' → '多機能コンセント'."
        + KEEP
    ),
    A1[3]: (
        WIRE
        + " 'Solar Panels' → 'ソーラーパネル'. 'Solar Input' → 'ソーラー入力'. "
        "'Solar Controller' → 'ソーラー制御器'. 'AC Loads' → '交流負荷'. "
        "'AC Output' → '交流出力'. 'Battery' → 'バッテリー'."
        + KEEP
    ),
    A1[5]: (
        WIRE
        + " 'Solar Panels' → 'ソーラーパネル'. 'Power Grid' → '電力系統'. 'or' → 'または'. "
        "'Generator' → '発電機'. 'Solar Controller' → 'ソーラー制御器'. "
        "'Batteries' → 'バッテリー'. 'AC Loads' → '交流負荷'."
        + KEEP
    ),
    A1[7]: (
        WIRE
        + " 'Solar Panels' → 'ソーラーパネル'. 'Power Grid' → '電力系統'. 'or' → 'または'. "
        "'Generator' → '発電機'. 'Solar Controller' → 'ソーラー制御器'. "
        "'Batteries' → 'バッテリー'. 'AC Loads' → '交流負荷'."
        + KEEP
    ),
    A1[9]: (
        WIRE
        + " Keep every number: 4pcs, 330W, 3KW, 24V, 60A, MPPT, 2pcs, 12V, 200Ah, USB, 5V, DC. "
        "'4pcs 330W solar panel connect in parallel' → '330Wソーラーパネル4枚を並列接続'. "
        "'Solar Generrtor: Built-in 3KW 24V inverter' → 'ソーラー発電機：内蔵3KW 24V電源'. "
        "'+24V 60A MPPT+2pcs 12V 200Ah Gel battery' → '+24V 60A MPPT+12V 200Ahゲル電池2個'. "
        "'AC Loads' → '交流負荷'. 'USB 5V Loads (DC 5V Output)' → 'USB 5V負荷（直流5V出力）'. "
        "'DC Loads (DC 12V Output)' → '直流負荷（直流12V出力）'. 'Spare Battery' → '予備バッテリー'. "
        "'Power Grid' → '電力系統'. 'Diesel generators' → 'ディーゼル発電機'. 'Or' → 'または'. "
        "'Breaker' → 'ブレーカー'. 'Live Wire(L)' → '活線(L)'. 'Neutral Wire(N)' → '中性線(N)'. "
        "'Battery positive (connected to the red wire)' → 'バッテリー正極（赤線に接続）'. "
        "'Battery negative (connected to the black wire)' → 'バッテリー負極（黒線に接続）'. "
        "'12V200Ah Battery' → '12V200Ahバッテリー'."
        + KEEP
    ),
    A1[10]: (
        WIRE
        + " Keep every number: 2pcs, 160W, 1000W, 12V, 40A, PWM, 1pc, 100Ah, USB, 5V, DC. "
        "'2pcs 160W solar panel connect in parallel' → '160Wソーラーパネル2枚を並列接続'. "
        "'Solar Generrtor: Built-in 1000W 12V inverter' → 'ソーラー発電機：内蔵1000W 12V電源'. "
        "'+12V 40A PWM+1pc 12V 100Ah Gel battery' → '+12V 40A PWM+12V 100Ahゲル電池1個'. "
        "'USB 5V Loads (DC 5V Output)' → 'USB 5V負荷（直流5V出力）'. "
        "'DC Loads (DC 12V Output)' → '直流負荷（直流12V出力）'. 'AC Loads' → '交流負荷'. "
        "'Diesel generators' → 'ディーゼル発電機'. 'Power Grid' → '電力系統'. 'Or' → 'または'. "
        "'Breaker' → 'ブレーカー'. 'Live Wire(L)' → '活線(L)'. 'Neutral Wire(N)' → '中性線(N)'. "
        "'Battery negative (connected to the black wire)' → 'バッテリー負極（黒線に接続）'. "
        "'Battery positive (connected to the red wire)' → 'バッテリー正極（赤線に接続）'. "
        "'12V100Ah Battery' → '12V100Ahバッテリー'."
        + KEEP
    ),
    A1[11]: (
        "A photo collage with a green header and six labeled scenes. "
        "Translate only the header and the six white labels. "
        "'Application of plug n play inverters' → 'プラグアンドプレイ電源の用途'. "
        "'home' → '家庭'. 'camping' → 'キャンプ'. 'RV' → 'RV'. "
        "'ship' → '船舶'. 'car' → '自動車'. 'office' → 'オフィス'."
        + KEEP
    ),
    A2[0]: (
        "Marketing banner: solar panels behind four white units. "
        "Translate only the gold and white headline. "
        "'What Is The Most Efficient SOLAR POWER INVERTER' → '最も効率の高いソーラー電源とは'. "
        "Keep the products and the panel background."
        + KEEP
    ),
    A2[1]: (
        "Blue banner with a house, a sun, and one small wall unit. "
        "Translate only the white question. "
        "'How can I improve my inverter efficiency?' → '電源の効率を上げるには？'."
        + KEEP
    ),
    A2[2]: (
        "Garden scene with two cabinet units. Translate only the white question at the top. "
        "Keep the red '48V' badge and the white '24V' badge exactly. "
        "'Which is the most efficient solar inverter 24V or 48V ?' → '最も効率が高いのは24Vと48Vのどちらか'."
        + KEEP
    ),
    A3[0]: (
        "Green marketing banner over a factory exterior and workers in yellow vests. "
        "Translate only the white headline. "
        "'How do I find solar inverter Manufacturers in China?' → '中国のソーラー電源メーカーを見つけるには？'. "
        "Keep www.xindun-power.com, the building, and the workers."
        + KEEP
    ),
    A4[0]: (
        "Landscape banner with a red flag and a sun. Translate only the white headline on the red flag. "
        "'Solar energy photovoltaic system for vietnam power shortage' → 'ベトナムの電力不足に応える太陽光発電システム'. "
        "Keep www.xindun-power.com, the flag shape, and the landscape."
        + KEEP
    ),
    A4[1]: (
        "A house diagram with panels, a yellow cabinet, appliances, a battery rack, and power lines. "
        "Translate only the three captions. "
        "'Hybrid solar energy photovoltaic system' → 'ハイブリッド太陽光発電システム'. "
        "'off grid inverter' → 'オフグリッド電源'. 'battery bank' → 'バッテリー群'."
        + KEEP
    ),
    A4[4]: (
        "Two product cards. Translate only the captions under the photos. Keep the watt ranges. "
        "'ESS solar generator 1500-7000W' → 'ESSソーラー発電機 1500-7000W'. "
        "'ESS solar generator 300-1000W' → 'ESSソーラー発電機 300-1000W'."
        + KEEP
    ),
    A4[5]: (
        "Two product cards. Translate only the captions under the photos. Keep the kW ranges and model names. "
        "'HP PRO-T hybrid solar inverter 1KW-8KW' → 'HP PRO-Tハイブリッドソーラー電源 1KW-8KW'. "
        "'LS solar inverter 1KW-6KW' → 'LSソーラー電源 1KW-6KW'."
        + KEEP
    ),
}


def _body(urls: list[str], alts: list[str]) -> list[dict]:
    if len(urls) != len(alts):
        raise RuntimeError(f"alt count {len(alts)} != url count {len(urls)}")
    return [_im(src, alt) for src, alt in zip(urls, alts)]


IMAGE_SOURCES = [
    _body(
        [A0[0], *A0],
        [
            "ソーラーMPPTと商用充電を備えたインバーター",
            "ソーラーMPPTと商用充電を備えたインバーター",
            "ソーラーMPPTを備えたインバーター",
            "商用充電器を備えたインバーター",
            "HP PRO-TのソーラーMPPTと商用充電を備えたインバーター",
            "HP PRO-TのソーラーMPPTと商用充電を備えたインバーターの配線図",
            "HP PROのソーラーMPPTと商用充電を備えたインバーター",
            "HP PROのソーラーMPPTと商用充電を備えたインバーターの配線図",
            "LSのソーラーMPPTと商用充電を備えたインバーター",
            "LSのソーラーMPPTと商用充電を備えたインバーターの配線図",
            "DPのソーラーMPPTと商用充電を備えたインバーター",
            "DPのソーラーMPPTと商用充電を備えたインバーターの配線図",
            "ソーラーMPPTと商用充電を備えたインバーターのメーカー",
            "ソーラーMPPTと商用充電を備えたインバーターの用途",
        ],
    ),
    _body(
        [A1[0], *A1],
        [
            "プラグアンドプレイのソーラーインバーターが暮らしを変えた",
            "販売中のプラグアンドプレイインバーター",
            "販売中のGP-Cプラグアンドプレイインバーター",
            "GP-Cプラグアンドプレイインバーター",
            "GP-Cプラグアンドプレイインバーターの配線図",
            "DPプラグアンドプレイソーラーインバーター",
            "DPプラグアンドプレイソーラーインバーターの配線図",
            "販売中のDAプラグアンドプレイインバーター",
            "販売中のDAプラグアンドプレイインバーターの配線図",
            "電池付きESSプラグアンドプレイインバーター",
            "電池付きESSプラグアンドプレイインバーターの配線図",
            "電池付きESSプラグアンドプレイインバーターのもう一つの配線図",
            "プラグアンドプレイインバーターの用途",
            "プラグアンドプレイインバーターのメーカー",
        ],
    ),
    _body(
        [A2[0], *A2],
        [
            "最も効率の高いソーラーパワーインバーターとは",
            "最も効率の高いパワーインバーターとソーラーインバーター",
            "インバーターの効率を上げる方法",
            "最も効率が高いソーラーインバーターは24Vか48Vか",
            "最も効率の高いパワーインバーターとソーラーインバーターのメーカー",
            "Xindunインバーターの世界の顧客",
        ],
    ),
    _body(
        [A3[0], *A3],
        [
            "中国のソーラーインバーターメーカーの見つけ方",
            "中国のソーラーインバーターメーカーの見つけ方",
            "Xindun Power 中国のソーラーインバーターメーカー",
            "Xindun Power 中国のソーラーインバーターメーカーの工場",
            "Xindun Powerの認証 中国のソーラーインバーターメーカー",
            "Xindun Powerのソーラーインバーター",
        ],
    ),
    _body(
        [A4[0], *A4],
        [
            "ベトナムの電力不足に応える太陽光発電システム",
            "ベトナムの電力不足に応える太陽光発電システム",
            "ハイブリッド太陽光発電システム",
            "太陽光発電システムの用途",
            "太陽光発電システムのメーカーXindun",
            "Xindunの太陽光発電システム",
            "Xindunの太陽光発電エネルギーシステム",
        ],
    ),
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
    cache_stem = f"_cache_p31_{digest}"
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
