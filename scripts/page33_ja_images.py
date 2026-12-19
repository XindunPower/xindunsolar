#!/usr/bin/env python3
"""Prepare page 33 Japanese images.

Marketing headlines and diagram labels go through Duomi gpt-image-2.
Factory floors, installation photos, product shots without a marketing overlay,
R&D benches, and collaboration collages have no English marketing overlay, so
they are compressed only. Outputs stay in output/duomi/ja/.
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
PAGE_NUM = 33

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


A0 = [
    "https://www.xindun-power.com/uploadfile/2023/05/27/202305271519376328.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/27/202305271521305669.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/27/202305271523486664.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/27/202305271529075400.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/27/202305271531083988.jpg",
]
A1 = [
    "https://www.xindun-power.com/uploadfile/2023/05/24/202305241046099903.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/24/202305241047387349.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/24/202305241050336708.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/24/202305241053103333.jpg",
]
A2 = [
    "https://www.xindun-power.com/uploadfile/2023/05/20/202305201726505216.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/20/202305201728437216.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/20/202305201731419936.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/20/202305201733157043.jpg",
]
A3 = [
    "https://www.xindun-power.com/uploadfile/2023/05/18/202305181659577692.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/18/202305181701484639.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/18/202305181703313559.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/18/202305181704528551.jpg",
]
A4 = [
    "https://www.xindun-power.com/uploadfile/2023/05/17/202305170924135522.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/17/202305170928211151.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/17/202305170931441811.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/17/202305170933392115.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/17/202305170936035565.jpg",
]

DUOMI_BY_URL = {
    A0[0]: (
        "Daylight marketing banner. A green panel on the left, solar panels on the right, "
        "and a white text card. Translate only the three headline lines inside the white card. "
        "'What is the best' → '中国で最高の'. "
        "'Solar PV Inverter' → '太陽光発電電源'. "
        "'from China?' → 'とは？'. "
        "Keep www.xindun-power.com, the white frame, the waveform line, the panels, and the grass."
        + KEEP
    ),
    A0[1]: (
        "Four white wall inverters on a dark brick wall with red parallel wiring. "
        "Translate only the caption in the rounded box and the 9max mark. "
        "'PS Wiring diagram of four parallel machines' → '4台並列の配線図'. "
        "'9max' → '最大9台'. "
        "Keep the four inverters, the red wiring, the brick wall, and the floor. "
        "Do not change the small logos on the inverter casings."
        + KEEP
    ),
    A1[0]: (
        "Marketing banner of a family looking at a house with rooftop solar panels. "
        "Translate only the three green headline lines inside the white card. "
        "'WHICH IS THE BEST' → '家庭に最適な'. "
        "'INVERTER TO BUY' → '電源の選び方'. "
        "'FOR HOME' → 'はどれか'. "
        "Keep www.xindun-power.com, the people, the house, the panels, and the green panel."
        + KEEP
    ),
    A1[1]: (
        "A hybrid wiring diagram on a white background. Translate only the English labels. "
        "'Sun' → '太陽'. "
        "'Solar Panels' → 'ソーラーパネル'. "
        "'Optional Generator' → '任意の発電機'. "
        "'House' → '住宅'. "
        "'Battery Bank' → 'バッテリー群'. "
        "'Hybrid Inverter Wiring Diagram' → 'ハイブリッド電源の配線図'. "
        "Keep the sun, panels, generator, inverter, house, batteries, and orange arrows."
        + WIRE
        + KEEP
    ),
    A1[2]: (
        "A house-outline diagram with an energy storage cabinet, appliances, and power towers. "
        "Translate only the overlay labels. "
        "'Energy Storage Inverter' → '蓄電電源'. "
        "'batteries' → 'バッテリー'. "
        "Keep ALL IN ONE SOLAR GENERATOR, XD200-12, DC12V, USB, the appliances, the sun, "
        "the battery rack, the towers, and the colored arrows."
        + KEEP
    ),
    A2[0]: (
        "A marketing banner with a white energy cabinet, wind turbines, and solar panels. "
        "Translate only the two white headline lines. "
        "'Correct usage of' → '正しい使い方'. "
        "'off grid hybrid solar inverters' → 'オフグリッドハイブリッドソーラー電源'. "
        "Keep www.xindun-power.com, the cabinet, the turbines, the panels, and the green overlay."
        + KEEP
    ),
    A3[0]: (
        "A marketing banner of a house and a white wall unit beside a green panel. "
        "Translate only the two white headline lines. "
        "'Is a solar inverter charger' → 'ソーラー充電電源は'. "
        "'the same as a converter?' → 'コンバーターと同じか？'. "
        "Keep www.xindun-power.com, the house, the product, and the green panel. "
        "Do not change the display or the xindun logo on the product."
        + KEEP
    ),
    A3[1]: (
        "A square diagram of a white hybrid unit with callouts. Translate only the English labels. "
        "'How the hybrid inverter charger works?' → 'ハイブリッド充電電源の仕組みは？'. "
        "'Power Grid' → '電力系統'. "
        "'OR' → 'または'. "
        "'Generator' → '発電機'. "
        "'AC INPUT' → '交流入力'. "
        "'AC OUTPUT' → '交流出力'. "
        "'Solar Panels' → 'ソーラーパネル'. "
        "'Battery' → 'バッテリー'. "
        "'Refrigerator' → '冷蔵庫'. "
        "'Air conditioner' → 'エアコン'. "
        "'Washing machine' → '洗濯機'. "
        "'TV' → 'テレビ'. "
        "'Rice cooker' → '炊飯器'. "
        "Keep AC 220V on the product, the display, the dashed lines, and every appliance icon."
        + KEEP
    ),
    A4[0]: (
        "A marketing banner of black UPS cabinets on a green and white background. "
        "Translate only the headline text. "
        "'UPS inverter' → 'UPS電源'. "
        "'How to choose' → '信頼できる'. "
        "'a reliable' → 'UPS電源'. "
        "'UPS power supplier?' → '供給元の選び方？'. "
        "Keep www.xindun-power.com, every cabinet, the displays, and the green curves."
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
            "中国で最高の太陽光発電インバーターとは",
            "中国で最高の太陽光発電インバーターとは",
            "最高の太陽光発電インバーター-9台並列",
            "Xindun HP PLUS ミャンマーでの並列設置",
            "Xindun Powerメーカー-最高の太陽光発電インバーター",
            "Xindunの上級エンジニア-最高の太陽光発電インバーター",
        ],
    ),
    _body(
        [A1[0], *A1],
        [
            "家庭用に買うなら最適なインバーターはどれか",
            "家庭用に買うなら最適なインバーターはどれか",
            "家庭用に買うなら最適なインバーター-ハイブリッドインバーター",
            "家庭用に買うなら最適なインバーター-蓄電インバーター",
            "Xindunメーカー-家庭用に買うなら最適なインバーター",
        ],
    ),
    _body(
        [A2[0], *A2],
        [
            "オフグリッドハイブリッドソーラーインバーターの正しい使い方",
            "オフグリッドハイブリッドソーラーインバーターの正しい使い方",
            "バッテリー付きオフグリッドソーラーインバーター",
            "ハイブリッドオフグリッドインバーターの用途",
            "オフグリッドハイブリッドソーラーインバーターのメーカー",
        ],
    ),
    _body(
        [A3[0], *A3],
        [
            "ソーラーインバーター充電器はコンバーターと同じか",
            "ソーラーインバーター充電器はコンバーターと同じか",
            "ハイブリッドインバーター充電器はどう動くか",
            "インバーターバッテリー充電器の工場",
            "インバーターバッテリー充電器の工場",
        ],
    ),
    _body(
        [A4[0], *A4],
        [
            "信頼できるUPS電源供給元の選び方は",
            "信頼できるUPS電源供給元の選び方は",
            "Xindun Power-UPS供給元",
            "Xindun Powerの研究開発-無停電電源供給元",
            "Xindun Powerの生産-UPS電源供給元",
            "Xindun Powerとの協力-UPS供給元",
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
    cache_stem = f"_cache_p33_{digest}"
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
