#!/usr/bin/env python3
"""Prepare page 26 Japanese images.

Every picture on this page carries an English marketing headline or diagram labels,
so each one goes through Duomi gpt-image-2. There is no compress-only photo.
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
    encode_jpeg,
    image_mean_diff,
    run_duomi,
    size_for,
    unique_stem,
)
from page7_ja_images import SIZE_RATIOS, run_duomi_fit  # noqa: E402

UA = "Mozilla/5.0 (compatible; XindunJapaneseBot/1.0)"
PAGE_NUM = 26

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
    "Do not change words printed on the product such as SOLAR INVERTER, PV COMBINER BOX, or DC-AC. "
    "Do not translate wall company names."
    + NO_INV
)

WHOLESALE = (
    "Marketing banner: six power units and folded solar panels in front of the earth. "
    "Translate only the green headline. Keep it on one line. "
    "'Solar inverter wholesale suppliers - Xindun China' → 'ソーラー電源の卸供給者 - Xindun中国'. "
    "Keep Xindun in Latin letters. Keep every product, the panels, the earth, the stars and the logo. "
    "Do not change text printed on the product casings."
    + KEEP
)

COOP = (
    "Photo collage with a dark blue headline panel on the left and customer photos on the right. "
    "Translate only the white headline and the smaller line under it. "
    "'Cooperation with global customers' → '世界のお客様との協力'. "
    "'-Solar inverter manufacturer' → '-ソーラー電源メーカー'. "
    "Keep the large words 'Xindun China' exactly. "
    "Do not change people, certificates, Chinese signs in the photos, or the logo."
    + KEEP
)

UPS_SYS = (
    "Server-room banner with five black UPS cabinets. "
    "Translate only the white headline. Keep it on one line. "
    "'XINDUN Power UPS system' → 'XINDUN PowerのUPSシステム'. "
    "Keep XINDUN Power in Latin letters. "
    "Keep the cabinets, the blue server racks, the ceiling and the logo. "
    "Do not change text on the cabinet screens or casings."
    + KEEP
)

UPS_BACKUP = (
    "Split banner: a control room on the left and a pale blue text panel on the right. "
    "Translate only the three-line black headline. Keep three lines. "
    "'UPS system' → 'UPSシステム'. "
    "'for backup' → '予備の'. "
    "'power' → '電源'. "
    "Keep the monitors, the person, the solar-house icon, the dotted pattern, "
    "xindun-power.com and the logo. Do not change text inside the monitor screens."
    + KEEP
)

STANDALONE_DIAGRAM = (
    "White educational diagram with a title, a left wiring sketch and a right cycle sketch. "
    "Translate only the title and the diagram labels. Do not move the drawings. "
    "Title 'What is Standalone Solar Electric System?' → '独立型ソーラー電源システムとは？'. "
    "Left labels: 'Charge Controller' → '充電制御', 'Solar Array' → '太陽光アレイ', "
    "'DC Current' → '直流', 'Battery' → '電池', 'Inverter' → '変換器', "
    "'AC loads in home' → '家庭の交流負荷'. "
    "Right labels: 'Solar Irradiance' → '日射', 'Module' → 'モジュール', "
    "'Inverter' → '変換器', 'Charge Controller' → '充電制御', 'Battery' → '電池', "
    "'AC Loads' → '交流負荷', 'DC Loads' → '直流負荷'. "
    "Keep the sun, panels, orange controller, black cabinet, house, battery, arrows and logo."
    + KEEP
)

HOW_TO = (
    "Marketing banner: an orange four-line headline on the left, a house with solar panels "
    "and a family on the right. Translate only the orange headline. Keep four lines and the question mark. "
    "'HOW TO USE' → 'どう使う'. "
    "'STAND ALONE' → '独立型'. "
    "'SOLAR PHOTOVOLTAIC' → '太陽光発電'. "
    "'SYSTEM?' → 'システム？'. "
    "Keep the family, the house, the panels, the green bars, the logo and xindun-power.com."
    + KEEP
)

HOME_WHAT = (
    "Split banner: a green question on the left, an illustrated battery, panels, a wind turbine "
    "and a car on the right. Translate only the green headline. Keep the question mark. "
    "'what is the home solar battery storage system?' → '家庭のソーラー蓄電池システムとは？'. "
    "Keep the battery, panels, wind turbine, trees, car, cable, green diagonal band, "
    "logo and xindun-power.com."
    + KEEP
)

HOME_PRODUCTS = (
    "Evening house photo with four power units in front and one gold headline. "
    "Translate only the gold headline. Keep it on one line. "
    "'Home solar battery storage system' → '家庭用ソーラー蓄電池システム'. "
    "Keep the house, the people indoors, the wall light, the four products and the logo. "
    "Do not change text printed on the product casings."
    + KEEP
)

OFFGRID_DIAGRAM = (
    "Wide diagram: a headline and three bullets on the left, a house cross-section on the right. "
    "Translate only the headline, the three bullets and the diagram labels. Do not move the house. "
    "'OFF-GRID' → 'オフグリッド'. "
    "'SOLAR SYSTEM' → 'ソーラーシステム'. "
    "'- No access to the utility grid' → '- 電力網につながらない'. "
    "'- Become energy self-sufficient' → '- エネルギーの自給'. "
    "'- Uninterrupted Power Supply' → '- 途切れない電力'. "
    "'Smart module' → 'スマートモジュール'. "
    "'Controller' → '制御器'. "
    "'Battery' → '電池'. "
    "'Inverter' → '変換器'. "
    "'Netmeter' → '電力計'. "
    "Keep 'EV' exactly. Keep the house, appliances, trees, orange lines, panels and the logo."
    + KEEP
)

PACKAGES = (
    "Product lineup on the left and a four-line headline on the right. "
    "The second line sits on a green highlight. Translate only that headline. "
    "Keep four lines and keep the green highlight behind the second line. "
    "'Off-grid' → 'オフグリッド'. "
    "'solar system' → 'ソーラーシステム'. "
    "'packages with' → 'バッテリー付き'. "
    "'Batteries' → '一式'. "
    "Keep the panels, combiner, batteries, cables, orange unit, black cabinet, windows, "
    "green footer, logo and xindun-power.com. "
    "Do not change 'PV COMBINER BOX' or other text printed on the products."
    + KEEP
)

U = {
    "wholesale": "https://www.xindun-power.com/uploadfile/2023/02/21/202302210857066018.jpg",
    "coop": "https://www.xindun-power.com/uploadfile/2023/02/21/202302210900061382.jpg",
    "ups_sys": "https://www.xindun-power.com/uploadfile/2023/03/01/202303010956132791.jpg",
    "ups_backup": "https://www.xindun-power.com/uploadfile/2023/03/01/202303010952503720.jpg",
    "standalone": "https://www.xindun-power.com/uploadfile/2023/02/06/202302061413004734.jpg",
    "howto": "https://www.xindun-power.com/uploadfile/2023/02/06/202302061416066189.jpg",
    "home_what": "https://www.xindun-power.com/uploadfile/2023/02/28/202302281418456709.jpg",
    "home_products": "https://www.xindun-power.com/uploadfile/2023/02/28/202302281421485337.jpg",
    "offgrid": "https://www.xindun-power.com/uploadfile/2023/02/07/202302071735314236.jpg",
    "packages": "https://www.xindun-power.com/uploadfile/2023/02/07/202302071729424YiI6s.jpg",
}

DUOMI_BY_URL = {
    U["wholesale"]: WHOLESALE,
    U["coop"]: COOP,
    U["ups_sys"]: UPS_SYS,
    U["ups_backup"]: UPS_BACKUP,
    U["standalone"]: STANDALONE_DIAGRAM,
    U["howto"]: HOW_TO,
    U["home_what"]: HOME_WHAT,
    U["home_products"]: HOME_PRODUCTS,
    U["offgrid"]: OFFGRID_DIAGRAM,
    U["packages"]: PACKAGES,
}


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ja": alt, "title_ja": alt, "stem": alt}


IMAGE_SOURCES = [
    [
        _im(U["coop"], "ソーラーインバーターの卸供給者-Xindun中国"),
        _im(U["wholesale"], "ソーラーインバーターの卸供給者"),
        _im(U["coop"], "Xindunのソーラーインバーター供給者"),
    ],
    [
        _im(U["ups_sys"], "UPSとインバーターとスタビライザーの違い"),
        _im(U["ups_sys"], "UPSとインバーターの違い"),
        _im(U["ups_backup"], "UPSとインバーターの違い-予備電源"),
    ],
    [
        _im(U["howto"], "独立型太陽光発電システムの使い方"),
        _im(U["standalone"], "独立型ソーラー電源システムとは"),
        _im(U["howto"], "独立型太陽光発電システムをどう使うか"),
    ],
    [
        _im(U["home_products"], "家庭用ソーラー蓄電池システム"),
        _im(U["home_what"], "家庭のソーラー蓄電池システムとは"),
        _im(U["home_products"], "家庭用ソーラー蓄電システム"),
    ],
    [
        _im(U["packages"], "バッテリー付きオフグリッドソーラーシステム一式"),
        _im(U["offgrid"], "バッテリー付きオフグリッドソーラーシステム"),
        _im(U["packages"], "オフグリッドソーラーシステム一式"),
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


def _accept_wide_try(cache_stem: str, orig_wh: tuple[int, int], orig_path: Path) -> Path | None:
    candidates = list(OUT.glob(f"{cache_stem}-try*.png")) + list(OUT.glob(f"{cache_stem}-try*.jpg"))
    best: Path | None = None
    best_diff = 999.0
    for raw in candidates:
        diff = image_mean_diff(orig_path, raw, orig_wh[0], orig_wh[1])
        print(f"[duomi] wide try {raw.name} diff={diff:.2f}", flush=True)
        if diff < best_diff:
            best, best_diff = raw, diff
    if best is None or best_diff > 42.0:
        return None
    cache = OUT / f"{cache_stem}.jpg"
    encode_jpeg(best, cache, orig_wh[0], orig_wh[1], 100)
    print(f"[duomi] accept wide-ratio {best.name} diff={best_diff:.2f} -> {orig_wh[0]}x{orig_wh[1]}", flush=True)
    return cache


def _edit(image_url: str, prompt: str, stem: str, orig_wh: tuple[int, int], orig_path: Path) -> Path | None:
    digest = hashlib.sha1(image_url.encode()).hexdigest()[:16]
    cache_stem = f"_cache_p26_{digest}"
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
        if result is None and gap > 0.2:
            result = _accept_wide_try(cache_stem, orig_wh, orig_path)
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
    if not need_duomi:
        raise RuntimeError(f"page 26 image missing a Duomi prompt: {im['src']}")
    method = "duomi"
    duomi_path = None
    final: Path
    tagged = OUT / f"{stem}.jpg"
    marker = OUT / f"{stem}.method.json"
    reused = False
    if tagged.exists() and tagged.stat().st_size > 0 and tagged.stat().st_size <= 100 * 1024 and marker.exists():
        meta = json.loads(marker.read_text(encoding="utf-8"))
        with Image.open(tagged) as chk:
            size_ok = chk.size == orig_wh
        if size_ok and meta.get("method") == "duomi" and meta.get("src") == im["src"]:
            final = tagged
            method = "duomi-reuse"
            duomi_path = meta.get("duomi_path")
            reused = True
            print(f"[img] reuse {tagged.name} method={method}", flush=True)
    if reused:
        pass
    else:
        result = _edit(im["src"], DUOMI_BY_URL[im["src"]], stem, orig_wh, local)
        if result is None:
            raise RuntimeError(
                f"Duomi edit failed for a{article_idx}_i{img_idx} {im['src']}; "
                "not publishing the untranslated original"
            )
        final = result
        duomi_path = str(result)

    if final.stat().st_size > 100 * 1024:
        raise RuntimeError(f"image exceeds 100KB: {final}")
    with Image.open(final) as chk:
        if chk.size != orig_wh:
            raise RuntimeError(f"image dimensions changed for {final}: {chk.size} vs {orig_wh}")

    marker.write_text(
        json.dumps({"method": "duomi", "src": im["src"], "duomi_path": duomi_path}, ensure_ascii=False),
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
