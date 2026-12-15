#!/usr/bin/env python3
"""Prepare page 27 Japanese images.

Marketing headlines and caption bars go through Duomi gpt-image-2.
Exhibition photos, factory floors, and product lineups whose English is a
company name, a logo, or casing text are compressed only.
Outputs stay in output/duomi/ja/.
A marketing edit that changes layout, products or aspect ratio is discarded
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
    encode_jpeg,
    image_mean_diff,
    run_duomi,
    size_for,
    unique_stem,
)
from page7_ja_images import SIZE_RATIOS, run_duomi_fit  # noqa: E402

UA = "Mozilla/5.0 (compatible; XindunJapaneseBot/1.0)"
PAGE_NUM = 27

NO_INV = (
    " Use Japanese characters for the translated overlay. Do not use Chinese characters "
    "except the Chinese signs that are already inside the photographs. "
    "Do not write the katakana インバータ or インバーター. "
    "Do not leave the original English overlay. Do not add labels that are not already drawn. "
    "Do not add or remove objects, people or animals. Do not move products. Do not redesign."
)

KEEP = (
    " Do NOT change the xindun logo, Xindun GREEN POWER, GREENPOWER, product casing text, "
    "model numbers, CE marks, display readings, or button labels. "
    "Keep the URL www.xindun-power.com and xindun-power.com exactly. "
    "Do not translate Chinese characters printed inside photographs or the logo. "
    "Do not change words printed on the product such as SOLAR INVERTER, ALL IN ONE SOLAR GENERATOR, "
    "PV COMBINER BOX, or DC-AC. "
    "Do not translate wall company names."
    + NO_INV
)

CRISIS = (
    "Dark banner: two hands hold a glowing earth. "
    "Translate only the two-line white headline on the left. Keep two lines. "
    "'Energy Crisis' → 'エネルギー危機'. "
    "'is coming' → 'が迫る'. "
    "Keep the hands, the earth, the glow, the stars and the logo."
    + KEEP
)

SOLAR_FUTURE = (
    "Split banner: solar panels, a city skyline, and a dark blue headline bar. "
    "Translate only the overlay words. Keep the bar, the orange divider and the orange tag. "
    "'Solar Energy' → '太陽エネルギー'. "
    "'renewable energy' → '再生可能エネルギー'. "
    "'Bright future' → '明るい未来'. "
    "Keep the panels, the skyline, the river, the white corner and the logo."
    + KEEP
)

FIVE_REASONS = (
    "Pale banner with four lines of text on the left and a hexagon icon on the right. "
    "Translate only those four lines. Keep four lines, the orange first line and the green lines. "
    "'5 reasons why' → '選ぶ理由は5つ'. "
    "'choose Chinese' → '中国の'. "
    "'power inverter' → '電源'. "
    "'manufactory' → '工場を'. "
    "Keep the hexagon, the green arrow, the sun, the panel drawing, the triangles and the logo."
    + KEEP
)

ALL_IN_ONE = (
    "House with rooftop panels and two power units on the lawn. "
    "Translate only the three-line white headline on the blue panel. Keep three lines. "
    "'Best All In One' → '最良のオールインワン'. "
    "'Off Grid' → 'オフグリッド'. "
    "'Solar Power System' → 'ソーラー電源'. "
    "Keep the house, the grass, the sky, both products and the logo. "
    "Do not change text printed on the product casings or screens."
    + KEEP
)

CAMPING = (
    "Forest camping photo with a white headline across the top. "
    "Translate only that headline. Keep it on one line. "
    "'All In One Off Grid Solar System' → 'オールインワンのオフグリッドソーラー'. "
    "Keep the people, the tent, the guitar, the trees, the batteries, the cabinet, "
    "the green arrows and the logo. "
    "Do not change XD200-12, CE, IEC, or ALL IN ONE SOLAR GENERATOR printed on the products."
    + KEEP
)

IRAN = (
    "Solar farm photo with a green band and a white headline. "
    "Translate only the headline. Keep 'solar energy' heavier than the words before it. "
    "'Iran abundant' → 'イランの豊かな'. "
    "'solar energy' → '太陽エネルギー'. "
    "Keep www.xindun-power.com exactly. "
    "Keep the panel field, the clouds, the white frame, the green curve and the logo."
    + KEEP
)

BACKUP_BANNER = (
    "House with rooftop panels on the left and a dark blue panel on the right. "
    "Translate only the overlay sentences. Do not move the house or the panels. "
    "'Design' → '設計'. "
    "'Install' → '設置'. "
    "'Commissioning' → '試運転'. "
    "Keep those three words stacked. "
    "'Residential & Commercial' → '住宅と商業'. "
    "'Will an off grid solar system worthwhile investment for your home,business,and factories?' "
    "→ 'オフグリッドのソーラーは、家庭、事業、工場への投資に見合うか？'. "
    "'off grid solar backup' → 'オフグリッドのソーラー予備'. "
    "'Off grid solar system-solar inverter,solar panel,solar controller,battery,etc' "
    "→ 'オフグリッドソーラー-電源、パネル、制御器、電池など'. "
    "Keep the house, the car, the lawn, the blue curves and the logo."
    + KEEP
)

SIXTY_THREE = (
    "Two photos side by side with an orange caption bar along the bottom. "
    "Translate only the two-line caption. Keep two lines. "
    "'XINDUN power off grid solar backup system' → 'XINDUN powerのオフグリッド予備システム'. "
    "'for more than 63 countries' → '63を超える国へ'. "
    "Keep XINDUN in Latin letters. "
    "Keep the people, the panels, the orange controller, the batteries, the black cabinet and the logo. "
    "Do not change PV COMBINER BOX or other text printed on the equipment."
    + KEEP
)

U = {
    "crisis": "https://www.xindun-power.com/uploadfile/2023/03/09/202303091456432974.jpg",
    "solar_future": "https://www.xindun-power.com/uploadfile/2023/03/09/202303091457493080.jpg",
    "five": "https://www.xindun-power.com/uploadfile/2023/04/08/202304081521582714.jpg",
    "exhibition": "https://www.xindun-power.com/uploadfile/2023/04/08/202304081522575888.jpg",
    "factory_walk": "https://www.xindun-power.com/uploadfile/2023/04/08/202304081525386347.jpg",
    "all_in_one": "https://www.xindun-power.com/uploadfile/2023/03/15/202303151442212927.jpg",
    "camping": "https://www.xindun-power.com/uploadfile/2023/03/15/202303151444069978.jpg",
    "iran": "https://www.xindun-power.com/uploadfile/2023/04/14/202304141138506751.jpg",
    "lineup": "https://www.xindun-power.com/uploadfile/2023/04/14/202304141141479252.jpg",
    "factory_bench": "https://www.xindun-power.com/uploadfile/2023/04/14/202304141142282288.jpg",
    "backup": "https://www.xindun-power.com/uploadfile/2023/03/07/202303071604239993.jpg",
    "sixty_three": "https://www.xindun-power.com/uploadfile/2023/03/07/202303071605468886.jpg",
}

DUOMI_BY_URL = {
    U["crisis"]: CRISIS,
    U["solar_future"]: SOLAR_FUTURE,
    U["five"]: FIVE_REASONS,
    U["all_in_one"]: ALL_IN_ONE,
    U["camping"]: CAMPING,
    U["iran"]: IRAN,
    U["backup"]: BACKUP_BANNER,
    U["sixty_three"]: SIXTY_THREE,
}


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ja": alt, "title_ja": alt, "stem": alt}


IMAGE_SOURCES = [
    [
        _im(U["solar_future"], "2022年のエネルギー危機をどう解決するか"),
        _im(U["crisis"], "エネルギー危機が迫る"),
        _im(U["solar_future"], "太陽エネルギー-2022年のエネルギー危機の解決"),
    ],
    [
        _im(U["five"], "中国のパワーインバーター工場を選ぶ5つの理由"),
        _im(U["five"], "中国の電源工場を選ぶ5つの理由"),
        _im(U["exhibition"], "Xindun Powerの中国パワーインバーター展示会"),
        _im(U["factory_walk"], "中国のパワーインバーター工場"),
    ],
    [
        _im(U["all_in_one"], "最良のオールインワン・オフグリッドソーラー電源システム"),
        _im(U["all_in_one"], "最良のオールインワン電源システム"),
        _im(U["camping"], "オールインワンのオフグリッドソーラーシステム"),
    ],
    [
        _im(U["iran"], "イランはどうやって電力を得ているか"),
        _im(U["iran"], "電力の得方-イランの豊かな太陽エネルギー"),
        _im(U["lineup"], "電力の得方-Xindun Powerのソーラー製品"),
        _im(U["factory_bench"], "Xindun Powerの製造工場"),
    ],
    [
        _im(U["backup"], "バッテリーバックアップ付きオフグリッドソーラーシステム"),
        _im(U["backup"], "バッテリーバックアップ付きオフグリッドソーラー"),
        _im(U["sixty_three"], "オフグリッドソーラー予備-63を超える国"),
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
    cache_stem = f"_cache_p27_{digest}"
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
