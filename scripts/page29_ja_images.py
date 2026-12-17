#!/usr/bin/env python3
"""Prepare page 29 Japanese images.

Marketing headlines, call-to-action buttons, and product-card captions go
through Duomi gpt-image-2. Floating-solar photos, the factory building, the
factory collage, the product lineup, and the exhibition collage have no
English marketing overlay, so they are compressed only.
Outputs stay in output/duomi/ja/.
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
PAGE_NUM = 29

NO_INV = (
    " Use Japanese characters for the translated overlay. Do not use Chinese characters "
    "for the new overlay. Do not write the katakana インバータ or インバーター. "
    "Do not leave the original English overlay. Do not add labels that are not already drawn. "
    "Do not add or remove objects, people, or animals. Do not move products. Do not redesign."
)

KEEP = (
    " Do NOT change the xindun logo, Xindun GREEN POWER, GREENPOWER, "
    "product casing text, model numbers, CE marks, displays, button labels on the products, "
    "or the URL xindun-power.com. "
    "Do not translate Chinese characters printed inside photographs, on exhibition booths, "
    "or on the building. Do not translate wall company names. "
    "Do not change words printed on the product such as ALL IN ONE SOLAR GENERATOR, "
    "SOLAR GENERATOR, HYBRID SOLAR INVERTER, STORAGE Power Inverter, or ATTENTION."
    + NO_INV
)

SAUDI_RENEW = (
    "Photo of two men in white thobes beside solar panels, with a blue headline box and a blue APPLY button. "
    "Translate only the two-line headline and the button. Keep two lines in the blue box. "
    "'Renewable Energy' → '再生可能エネルギー'. "
    "'Solar Energy In Saudi Arabia' → 'サウジアラビアの太陽光'. "
    "'APPLY' → '申し込む'. "
    "Keep the people, panels, sky, mountains, cursor, logo, and the blue shapes."
    + KEEP
)

SAUDI_MAKER = (
    "Split banner: orange and green text on the left, a factory aisle on the right. "
    "Translate only the four-line headline. Keep four lines. "
    "'XINDUN power' → 'XINDUNパワー'. "
    "'manufacturer-' → 'メーカー'. "
    "'solar inverter' → 'ソーラー電源'. "
    "'in Saudi Arabia' → 'サウジアラビア'. "
    "Keep the orange and green colors, the orange URL pill, the people, the yellow machines, and the logo. "
    "Keep xindun-power.com exactly."
    + KEEP
)

UAE_NOW = (
    "Split banner: a solar plant with a tower on the left, a white panel on the right. "
    "Translate only the three-line green headline. Keep three lines. "
    "'Current situation' → '現状'. "
    "'of Solar Energy' → '太陽光エネルギーの'. "
    "'in UAE' → 'UAEにて'. "
    "Keep the plant, the tower, the tanks, the green triangles, the logo, and xindun-power.com."
    + KEEP
)

KSA_RICH = (
    "Aerial solar field with a central tower. "
    "Translate only the one-line white headline. Keep one line. "
    "'KSA with rich solar resources' → '豊富な太陽光資源のKSA'. "
    "Keep the mirrors, the tower, the fields, and the sky. Do not add a logo."
    + KEEP
)

KSA_PRICE = (
    "Three power cabinets in front of a sunset and solar field. "
    "Translate only the three-line white headline on the right. Keep three lines. "
    "'Get the best' → '最良の'. "
    "'KSA solar' → 'KSAソーラー'. "
    "'inverter price' → '電源の価格'. "
    "Keep the three cabinets, the sunset, the panels, and the logo. "
    "Do not change ALL IN ONE SOLAR GENERATOR or SOLAR GENERATOR printed on the cabinets."
    + KEEP
)

CUSTOMERS = (
    "Two exhibition photos side by side, with a white caption along the bottom. "
    "Translate only that bottom caption. Keep two lines. "
    "'Xindun looks forward to collaborating with customers' → 'Xindunは世界のお客様との'. "
    "'from around the world' → '協力を楽しみにしています'. "
    "Do not change any text inside the photographs, including Chinese booth signs, "
    "English company names on the booth, the logo, or product labels."
    + KEEP
)

EGYPT = (
    "Sunset solar panels above a dark blue panel with arrows, the Egypt flag, and a headline. "
    "Translate only the yellow English headline. Keep one line. "
    "'Egypt Solar PV Market' → 'エジプトの太陽光PV市場'. "
    "Do not change the Arabic line under the headline. Do not change the flag, the arrows, "
    "the logo, or xindun-power.com."
    + KEEP
)

VS_BANNER = (
    "Three green rounded cards with one inverter each and two red VS marks. "
    "Translate only the three white headings. "
    "'On Grid' → '系統連系'. "
    "'Off Grid' → 'オフグリッド'. "
    "'Hybrid Solar' → 'ハイブリッド'. "
    "Keep both VS marks. Keep the three inverters and the green cards. "
    "Do not change STORAGE Power Inverter printed on the left inverter."
    + KEEP
)

SPEC_KEEP = (
    " Two product photographs on a white card, a title under the left photo, "
    "a specification line under the title, and three green bullets on the right. "
    "Translate only the title and the three bullets. "
    "Keep the specification line under the title exactly, including every digit, letter, comma, and slash. "
    "Keep both photographs, the green bar, and the bullet dots. "
    "Do not change text printed on the products, terminals, or displays."
    + KEEP
)

LS_CARD = (
    "Product card for a blue inverter."
    + SPEC_KEEP
    + " 'LS Off Grid Inverter' → 'LSオフグリッド電源'. "
    "'Pure sine wave output, safe and stable' → '純正弦波出力、安全で安定'. "
    "'Compatible with various inductive loads' → '各種の誘導負荷に対応'. "
    "'Intelligent control data, real-time monitoring' → '制御データを把握し、即時に監視'."
)

ES_CARD = (
    "Product card for a white inverter."
    + SPEC_KEEP
    + " 'ES On Grid Inverter' → 'ES系統連系電源'. "
    "'A variety of intelligent modes can be set' → '複数の制御モードを設定できる'. "
    "'Reduce grid pressure and maximize profits' → '系統の負担を減らし、利益を大きく'. "
    "'Dual MPPT input, efficient use of PV energy' → 'デュアルMPPT入力でPVを有効に使う'. "
    "Do not change STORAGE Power Inverter on the casing."
)

HPT_CARD = (
    "Product card for a white wall inverter, front and rear."
    + SPEC_KEEP
    + " 'HP PRO-T Solar Inverter' → 'HP PRO-Tソーラー電源'. "
    "'High efficiency and low no-load loss' → '高効率で、無負荷の損失が小さい'. "
    "'Built-in MPPT controller' → 'MPPT制御器を内蔵'. "
    "'Solar charging and mains complement design' → '太陽光充電と商用電源の補完'."
)

HP_CARD = (
    "Product card for a white and black wall inverter, front and rear."
    + SPEC_KEEP
    + " 'HP PRO Hybrid Inverter' → 'HP PROハイブリッド電源'. "
    "'Pure sine wave output' → '純正弦波出力'. "
    "'AC first, battery first, PV first' → '交流優先、電池優先、PV優先'. "
    "'Extra wide voltage and frequency input range' → '電圧と周波数の入力範囲が特に広い'."
)

ESS_CARD = (
    "Product card for a wheeled cabinet, front and rear."
    + SPEC_KEEP
    + " 'ESS Hybrid Inverter' → 'ESSハイブリッド電源'. "
    "'3 times peak power' → 'ピーク電力は3倍'. "
    "'Combine inverter/solar controller/battery' → '電源・制御器・電池を一体化'. "
    "'Monitor real-time work situations' → '稼働状況を即時に監視'. "
    "Do not change ALL IN ONE SOLAR GENERATOR on the cabinet."
)

HDSX_CARD = (
    "Product card for a tall black cabinet, front and rear."
    + SPEC_KEEP
    + " 'HDSX Off Grid Inverter' → 'HDSXオフグリッド電源'. "
    "'100% imbalance loading,3 times peak power' → '不平衡負荷100%、ピーク電力は3倍'. "
    "'Built-in PWM or MPPT charge controller' → 'PWMまたはMPPT充電制御器を内蔵'. "
    "'Remote monitoring RS485/APP(WIFI/GPRS)' → '遠隔監視 RS485/APP（WIFI/GPRS）'."
)

U = {
    "saudi_renew": "https://www.xindun-power.com/uploadfile/2023/03/11/202303111620146497.jpg",
    "saudi_maker": "https://www.xindun-power.com/uploadfile/2023/03/11/202303111622092145.jpg",
    "uae_now": "https://www.xindun-power.com/uploadfile/2023/04/14/202304140907251715.jpg",
    "uae_float": "https://www.xindun-power.com/uploadfile/2023/04/14/202304140910299598.jpg",
    "uae_building": "https://www.xindun-power.com/uploadfile/2023/04/14/202304140914164208.jpg",
    "ksa_rich": "https://www.xindun-power.com/uploadfile/2023/04/04/202304041749452342.jpg",
    "ksa_price": "https://www.xindun-power.com/uploadfile/2023/04/07/202304071019361413.jpg",
    "customers": "https://www.xindun-power.com/uploadfile/2023/04/04/202304041752469726.jpg",
    "egypt": "https://www.xindun-power.com/uploadfile/2023/02/24/202302241051389894.jpg",
    "egypt_factory": "https://www.xindun-power.com/uploadfile/2023/07/10/202307101601316460.jpg",
    "vs": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202110703vsBcnl.jpg",
    "lineup": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202111151MhCjq9.jpg",
    "expo": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202111427xtByKV.jpg",
    "ls": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202111529VF1B4g.jpg",
    "es": "https://www.xindun-power.com/uploadfile/2023/12/02/202312021115297aV8Hg.jpg",
    "hpt": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202111607yxtwvU.jpg",
    "hp": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202111609gr4cQa.jpg",
    "ess": "https://www.xindun-power.com/uploadfile/2023/12/02/202312021116100XhVRK.jpg",
    "hdsx": "https://www.xindun-power.com/uploadfile/2023/12/02/2023120211161128Urhw.jpg",
}

DUOMI_BY_URL = {
    U["saudi_renew"]: SAUDI_RENEW,
    U["saudi_maker"]: SAUDI_MAKER,
    U["uae_now"]: UAE_NOW,
    U["ksa_rich"]: KSA_RICH,
    U["ksa_price"]: KSA_PRICE,
    U["customers"]: CUSTOMERS,
    U["egypt"]: EGYPT,
    U["vs"]: VS_BANNER,
    U["ls"]: LS_CARD,
    U["es"]: ES_CARD,
    U["hpt"]: HPT_CARD,
    U["hp"]: HP_CARD,
    U["ess"]: ESS_CARD,
    U["hdsx"]: HDSX_CARD,
}


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ja": alt, "title_ja": alt, "stem": alt}


IMAGE_SOURCES = [
    [
        _im(U["saudi_renew"], "サウジアラビアで最良のソーラーインバーター"),
        _im(U["saudi_renew"], "サウジアラビアの再生可能エネルギーと太陽光"),
        _im(U["saudi_maker"], "サウジアラビアのソーラーインバーター"),
    ],
    [
        _im(U["uae_now"], "UAEにおける太陽光エネルギーの現状と見通し"),
        _im(U["uae_now"], "UAEにおける太陽光エネルギーの現状"),
        _im(U["uae_float"], "UAEの水上ソーラーパネル"),
        _im(U["uae_building"], "有力な太陽光エネルギー企業である中国のXindun Power"),
    ],
    [
        _im(U["ksa_rich"], "KSAにおけるソーラーパワーインバーターの価格"),
        _im(U["ksa_rich"], "豊富な太陽光資源を持つKSA"),
        _im(U["ksa_price"], "KSAのソーラー電源の価格"),
        _im(U["customers"], "世界中のお客様と協力するXindun"),
    ],
    [
        _im(U["egypt"], "エジプトの太陽光PV市場分析"),
        _im(U["egypt"], "エジプトの太陽光PV市場"),
        _im(U["egypt_factory"], "エジプトPV市場に向かう中国Xindun Powerの工場"),
    ],
    [
        _im(U["vs"], "系統連系とオフグリッドとハイブリッドソーラーインバーター"),
        _im(U["vs"], "系統連系とオフグリッドとハイブリッドソーラー"),
        _im(U["lineup"], "オフグリッドとハイブリッドとソーラーと通常の電源"),
        _im(U["expo"], "Xindun Powerの工場と展示"),
        _im(U["ls"], "LSシリーズのオフグリッド電源"),
        _im(U["es"], "ESシリーズの系統連系電源"),
        _im(U["hpt"], "HP PRO-Tシリーズのソーラー電源"),
        _im(U["hp"], "HP PROシリーズのハイブリッド電源"),
        _im(U["ess"], "ESSシリーズのハイブリッド電源"),
        _im(U["hdsx"], "HDSXシリーズのオフグリッド電源"),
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
    cache_stem = f"_cache_p29_{digest}"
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
