#!/usr/bin/env python3
"""Prepare page 32 Japanese images.

Marketing headlines, diagram callouts, and product-card captions go through
Duomi gpt-image-2. Factory floors, certificate documents without a marketing
headline, product studio shots, and exhibition photos have no English marketing
overlay, so they are compressed only. Outputs stay in output/duomi/ja/.
A marketing edit that changes layout, products, or aspect ratio is discarded
and retried from the original. It is never replaced by drawing text on the
original, and the untranslated original is not published.
Overlay copy avoids the katakana インバーター.
"""

from __future__ import annotations

import hashlib
import json
import re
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
PAGE_NUM = 32

NO_INV = (
    " Use Japanese characters for the translated overlay. Do not use Chinese characters "
    "for the new overlay. Do not write the katakana インバータ or インバーター. "
    "Do not leave the original English overlay. Do not add labels that are not already drawn. "
    "Do not add or remove objects, people, or animals. Do not move products. Do not redesign."
)

KEEP = (
    " Do NOT change the xindun logo, Xindun GREEN POWER, GREENPOWER, "
    "product casing text, model numbers, CE marks, displays, port silkscreen, "
    "or the URLs www.xindun-power.com and www.gdxindun.com. "
    "Do not translate Chinese characters on the building, the reception wall, or exhibition signs. "
    "Do not change words printed on the product such as ALL IN ONE SOLAR GENERATOR, "
    "SOLAR GENERATOR, HYBRID SOLAR INVERTER, SOLAR INVERTER, PURE SINE WAVE INVERTER, "
    "or DC-AC. Keep every watt, volt, and ampere number exactly."
    + NO_INV
)

WIRE = (
    "This is a wiring diagram. Translate only the English callout captions. "
    "Keep arrows, wire colors, icons, and the product photograph. "
    "Do not change letters printed on the terminal block such as N, L, PE, A, B, C, "
    "BATTERY, AC INPUT, AC OUTPUT, SOLAR, ATTENTION, OFF, or model numbers on the batteries."
)


def _im(src: str, alt: str) -> dict:
    stem = re.sub(r'[\\/:*?"<>|？]', "", alt)
    return {"src": src, "alt_ja": alt, "title_ja": alt, "stem": stem}


# Article heroes are also the listing crop, so index 0 is the featured image
# and the same file is repeated as the first body image.
A0 = [
    "https://www.xindun-power.com/uploadfile/2023/06/10/202306101017184646.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/30/202305301725264643.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/30/202305301722507058.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/10/202306101034153911.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/30/202305301722189490.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/30/202305301721303647.jpg",
]
A1 = [
    "https://www.xindun-power.com/uploadfile/2023/05/26/202305261502055062.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/26/202305261503458357.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/10/202306100954249927.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/10/202306100954453727.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/10/202306100955088834.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/26/202305261507416528.jpg",
]
A2 = [
    "https://www.xindun-power.com/uploadfile/2023/06/10/202306100857492964.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/05/202306051426411942.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/05/202306051427087459.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/05/202306051427427944.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/05/202306051428543839.jpg",
]
A3 = [
    "https://www.xindun-power.com/uploadfile/2023/06/08/202306081007487254.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/08/202306081008573530.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/08/202306081009234398.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/08/202306081009465511.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/08/202306081010039382.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/08/202306081011193620.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/08/202306081011592156.jpg",
]
A4 = [
    "https://www.xindun-power.com/uploadfile/2023/06/03/202306031053572097.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/03/202306031054387006.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/03/202306031102186742.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/03/202306031102363164.jpg",
    "https://www.xindun-power.com/uploadfile/2023/06/03/202306031103317159.jpg",
]

DUOMI_BY_URL = {
    A0[0]: (
        "Daylight marketing banner. A pale panel on the left and a factory line of black cabinets on the right. "
        "Translate only the green headline and the green line under it. "
        "'Are you looking for solar inverters manufacturer?' → 'ソーラー電源のメーカーをお探しですか？'. "
        "'I am Here!' → '私がここにいます！'. "
        "Keep www.xindun-power.com, the green diagonal stripe, the workers, and every cabinet."
        + KEEP
    ),
    A1[0]: (
        "Marketing banner with three inverter units and a small display. "
        "Translate only the green title and the grey line under it. "
        "'Power Inverter' → '電源装置'. "
        "'where to buy power inverters' → '電源はどこで買う'. "
        "Keep the words printed on the products, including SOLAR INVERTER and DC-AC. "
        "Keep www.xindun-power.com."
        + KEEP
    ),
    A1[1]: (
        "Two waveform diagrams stacked vertically. Translate only the titles and the axis words. "
        "'Modified Sine Wave' → '修正正弦波'. "
        "'Pure Sine Wave' → '純正弦波'. "
        "'Current' → '電流'. "
        "'Time' → '時間'. "
        "Keep both orange waveforms, the blue axis lines, and the arrows. Do not add a third chart."
        + KEEP
    ),
    A1[2]: (
        "A product card with two photos of a silver inverter and an external display. "
        "Translate only the caption under the photos. Keep every watt and volt number. "
        "'DP Power Inverter' → 'DP電源'. "
        "'External LCD display, real-time display of operating data;' → '外部LCD表示、動作データをリアルタイム表示。'. "
        "'RS485 communication interface/APP/GPRS' → 'RS485通信インターフェース／APP／GPRS'. "
        "Do not change text printed on the inverter or on the black display, including PURE SINE WAVE INVERTER. "
        "Keep www.xindun-power.com and www.gdxindun.com."
        + KEEP
    ),
    A1[3]: (
        "A product card with two photos of a blue and white inverter. "
        "Translate only the caption under the photos. Keep every watt and volt number. "
        "'DA Power Inverter' → 'DA電源'. "
        "'EI low frequency transformer, super load capacity;' → 'EI低周波変圧器、優れた負荷容量。'. "
        "'perfect fault code query function' → '充実した故障コード照会機能'. "
        "Do not change SOLAR INVERTER printed on the side of the unit. "
        "Keep www.xindun-power.com and www.gdxindun.com."
        + KEEP
    ),
    A1[4]: (
        "A product card with two photos of a blue GP-C inverter. "
        "Translate only the caption under the photos. Keep every watt and volt number. "
        "'GP-C Power Inverter' → 'GP-C電源'. "
        "'Pure sine wave output, high efficiency, stable and safe;' → '純正弦波出力、高効率、安定して安全。'. "
        "'Small size, easy to carry out' → '小型で、持ち運びやすい'. "
        "Do not change DC-AC, VOLTAGE OUTPUT, BATTERY VOLTAGE, AC 220V, USB, ON, or OFF printed on the panel. "
        "Keep www.xindun-power.com and www.gdxindun.com."
        + KEEP
    ),
    A1[5]: (
        "A five-photo factory collage. Translate only the green caption bars. "
        "'Reception' → '受付'. "
        "'Sample Room' → 'サンプル室'. "
        "'Office' → 'オフィス'. "
        "'Workshop' → '作業場'. "
        "Both bottom bars say Workshop; both become 作業場. "
        "Do not translate the Chinese company name on the reception wall. Keep the logo and the people."
        + KEEP
    ),
    A2[0]: (
        "A green marketing banner with solar panels, a white wall unit, and a white text card. "
        "Translate only the three lines inside the white card. "
        "'Best quality' → '高品質'. "
        "'solar inverter' → 'ソーラー電源'. "
        "'in 2023' → '2023年'. "
        "Keep www.xindun-power.com and HYBRID SOLAR INVERTER on the product."
        + KEEP
    ),
    A2[1]: (
        "A white wall unit with three callout photos on the right. Translate only the three captions. "
        "'Smooth metal fuselage can print your logo' → '滑らかな金属の筐体にロゴを印刷できます'. "
        "'LCD integration display' → 'LCD一体型表示'. "
        "'Cooling fan in intelligent control' → '冷却ファンは知能制御'. "
        "Keep HYBRID SOLAR INVERTER on the casing, the display numbers, and the logo in the top callout."
        + KEEP
    ),
    A2[4]: (
        "A certificate wall under a headline. Translate only the headline and the small label on the wall photo. "
        "'QUALIFICATION CERTIFICATE' → '資格認証'. "
        "'Glory Wall' → '栄誉の壁'. "
        "Do not change any certificate, seal, Chinese text, or framed document. Do not redraw the wall."
        + KEEP
    ),
    A3[0]: (
        "A lineup of inverters in front of solar panels. Translate only the headline. "
        "'Are you looking for pv system inverter manufacturer?' → '太陽光発電システム用電源のメーカーをお探しですか？'. "
        "Keep www.xindun-power.com and ALL IN ONE SOLAR GENERATOR on the cabinets."
        + KEEP
    ),
    A3[1]: (
        "A product card with two photos of a white HP PRO-T unit. "
        "Translate only the caption under the photos. Keep the power range. "
        "'HP PRO-T Solar Charge Inverter' → 'HP PRO-Tソーラー充電電源'. "
        "'MPPT solar charge controller and inverter combo' → 'MPPTソーラー充電制御器と電源の組合せ'. "
        "Do not change HYBRID SOLAR INVERTER on the casing. "
        "Keep www.xindun-power.com and www.gdxindun.com."
        + KEEP
    ),
    A3[2]: (
        "A rear-panel wiring diagram. Translate only the callouts around the icons. "
        "'Solar Panels' → 'ソーラーパネル'. "
        "'Batteries' → 'バッテリー'. "
        "'AC Input' → '交流入力'. "
        "'AC Loads' → '交流負荷'. "
        "'Power Grid' → '電力系統'. "
        "'or' → 'または'. "
        "'Generator' → '発電機'. "
        "AC Loads appears twice; translate both. "
        + WIRE
        + KEEP
    ),
    A3[3]: (
        "A product card with two photos of an ESS cabinet. "
        "Translate only the caption under the photos. Keep the power range. "
        "'ESS Solar Power Generator' → 'ESSソーラー発電機'. "
        "'inverter/solar controller/battery/AC and DC output all in one' → "
        "'電源・ソーラー制御器・バッテリー・交流と直流の出力を一つに'. "
        "Do not change ALL IN ONE SOLAR GENERATOR on the door. "
        "Keep www.xindun-power.com and www.gdxindun.com."
        + KEEP
    ),
    A3[4]: (
        "An ESS wiring diagram. Translate only the callout labels. Keep 12V200Ah. "
        "'DC LOADS' → '直流負荷'. "
        "'AC LOADS' → '交流負荷'. "
        "'Refrigerator' → '冷蔵庫'. "
        "'Electromagnetic furnace' → '電磁調理器'. "
        "'Electric hammer' → '電動ハンマー'. "
        "'Air conditioner' → 'エアコン'. "
        "'SOLAR PANELS' → 'ソーラーパネル'. "
        "'POWER GRID' → '電力系統'. "
        "'GENERATOR' → '発電機'. "
        "'or' → 'または'. "
        "'BATTERIES' → 'バッテリー'. "
        "'INVERTER' → '電源'. "
        "'Battery' on each 12V200Ah label → 'バッテリー', so each line reads '12V200Ah バッテリー'. "
        "Do not change N, L, plus, minus, or ALL IN ONE SOLAR GENERATOR on the cabinet."
        + KEEP
    ),
    A4[0]: (
        "An installation photo with a green overlay and a white headline. Translate only the two headline lines. "
        "'Why do we need' → 'なぜ必要なのか'. "
        "'best inverter for power backup?' → 'バックアップに最適な電源は？'. "
        "Keep www.xindun-power.com, the batteries, the wall unit, and the green frame."
        + KEEP
    ),
    A4[1]: (
        "A tall wiring diagram of a black cabinet. Translate only the callout captions. "
        "'AC output switch' → '交流出力スイッチ'. "
        "'AC input switch' → '交流入力スイッチ'. "
        "'Battery switch' → 'バッテリースイッチ'. "
        "'Solar panels1' → 'ソーラーパネル1'. "
        "'Solar panels2' → 'ソーラーパネル2'. "
        "'Battery pack' → 'バッテリー群'. "
        "'Grid or generator' → '系統または発電機'. "
        "'Single / Three-phase loads' → '単相／三相の負荷'. "
        "Keep the phase letters A, B, C, N and the terminal silkscreen."
        + WIRE
        + KEEP
    ),
    A4[2]: (
        "Two photos of an ESS cabinet with a caption underneath. Translate only the caption. Keep 1500W~7000W. "
        "'Solar controller+battery+inverter in one.' → 'ソーラー制御器・バッテリー・電源を一つに。'. "
        "'Multiple output interfaces: DC12V+USB5V+AC output socket' → "
        "'複数の出力端子：DC12V＋USB5V＋交流出力コンセント'. "
        "Do not change ALL IN ONE SOLAR GENERATOR on the door or the model line ESS 1500W~7000W except leaving the numbers."
        + KEEP
    ),
    A4[3]: (
        "Two photos of a black HDSX cabinet with a caption underneath. Translate only the caption. Keep 3KW~160KW. "
        "'Low frequency pure sine wave 3 Phase solar inverter,' → '低周波の純正弦波、三相ソーラー電源、'. "
        "'Can carry single-phase or three-phase AC load.' → '単相または三相の交流負荷を担えます。'. "
        "Do not change the cabinet, the open door, or the model line HDSX 3KW~160KW."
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
            "ソーラーインバーターのメーカーをお探しですか",
            "ソーラーインバーターのメーカーをお探しですか",
            "ソーラーインバーターを探す生産工程",
            "ソーラーインバーターのメーカーを探す",
            "ソーラーインバーターをお探しですか-Xindunのソーラーインバーター",
            "ソーラーインバーターを探す専門認証",
            "世界の顧客と協力するXindun",
        ],
    ),
    _body(
        [A1[0], *A1],
        [
            "パワーインバーターはどこで買う",
            "パワーインバーターはどこで買う",
            "修正正弦波インバーターと純正弦波インバーター",
            "パワーインバーターはどこで買う-DPパワーインバーター",
            "パワーインバーターはどこで買う-DAパワーインバーター",
            "インバーターはどこで買う-GP-Cパワーインバーター",
            "パワーインバーターはどこで買う-Xindun電源会社",
        ],
    ),
    _body(
        [A2[0], *A2],
        [
            "2023年の高品質ソーラーインバーター",
            "2023年の高品質ソーラーインバーター",
            "2023年の最高品質ソーラーインバーター",
            "最高品質ソーラーインバーターのメーカー",
            "Xindunの高品質ソーラーインバーター",
            "認証書-最高品質のソーラーインバーター",
        ],
    ),
    _body(
        [A3[0], *A3],
        [
            "太陽光発電システム用インバーターのメーカーをお探しですか",
            "太陽光発電システム用インバーターのメーカーをお探しですか",
            "HP PRO-Tの太陽光発電システム用インバーター",
            "HP PRO-Tの太陽光発電システム用インバーターの配線図",
            "ESSの太陽光発電システム用インバーター",
            "ESSの太陽光発電システム用インバーターの配線図",
            "Xindunの太陽光発電インバーターメーカー",
            "Xindunの太陽光発電インバーターメーカーと協力する",
        ],
    ),
    _body(
        [A4[0], *A4],
        [
            "なぜ電源バックアップに最適なインバーターが必要か",
            "なぜ電源バックアップに最適なインバーターが必要か",
            "電源バックアップに最適なインバーターの配線図",
            "長時間バックアップに最適なESSインバーター",
            "電源バックアップに最適なHDSXインバーター",
            "長時間バックアップに最適なインバーターのメーカー",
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
    cache_stem = f"_cache_p32_{digest}"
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
