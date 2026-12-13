#!/usr/bin/env python3
"""Prepare page 25 Japanese images.

Duomi gpt-image-2 only for English marketing headlines and diagram captions.
Product studio shots with casing text are compressed only.
Outputs stay in output/duomi/ja/.
A marketing edit that changes layout, products or aspect ratio is discarded
and retried from the original. It is never replaced by drawing text on the
original, and the untranslated original is not published.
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
PAGE_NUM = 25

NO_INV = (
    " Use Japanese characters for the translated overlay. Do not use Chinese characters. "
    "Do not write the katakana インバータ or インバーター. "
    "Do not leave the original English overlay. Do not add labels that are not already drawn. "
    "Do not add or remove objects, people or animals. Do not move products. Do not redesign."
)

KEEP = (
    " Do NOT change the xindun logo, Xindun GREEN POWER, GREENPOWER, product casing text, "
    "model numbers, CE marks, display readings, or button labels. "
    "Keep the URL www.xindun-power.com and xindun-power.com exactly. "
    "Do not translate Chinese characters printed inside the logo. "
    "Do not change words printed on the product such as SOLAR INVERTER or DC-AC. "
    "Do not translate wall company names."
    + NO_INV
)

TOROIDAL = (
    "Product photo on a blue background: a toroidal transformer in a round callout, "
    "and the same transformer inside an open chassis, with one white caption. "
    "Translate only that caption. "
    "'Inverter toroidal transformer' → '電源のトロイダルトランス'. "
    "Keep the arrow, the callout circle, the blue background, the windings and the chassis."
    + KEEP
)

UZ_CRISIS = (
    "Marketing banner: a tiled mosque on the left and a pale blue text panel on the right. "
    "Translate only the three-line black headline. Keep the three-line layout. "
    "'uzbekistan' → 'ウズベキスタン'. "
    "'energy crisis' → 'エネルギー危機'. "
    "'analyse 2022' → '分析2022'. "
    "Keep the mosque, the sky, the logo and www.xindun-power.com."
    + KEEP
)

UZ_MAKER = (
    "Marketing banner: solar panels on the left, a white text panel, and two flags over a map. "
    "Translate only the black headline. Keep the red company line exactly '-XinDun Power'. "
    "'LEADING CHINESE SOLAR ENERGY MANUFACTURER' → '中国を代表する太陽光エネルギーメーカー'. "
    "Keep the panels, clouds, orange shapes, flags, map and logo."
    + KEEP
)

OUTLOOK_WIND = (
    "Green illustrated banner with turbines, panels, a light bulb and three inverter units. "
    "Translate only the yellow two-line headline. "
    "'Xindun Power's solar inverters can be used for' → 'Xindun Powerの電源は'. "
    "'wind or solar power system' → '風力にも太陽光にも使えます'. "
    "Keep Xindun Power as the company name. Keep the illustration, products and logo."
    + KEEP
)

OUTLOOK_2022 = (
    "Sunset banner: two solar trackers above a dark blue caption bar. "
    "Translate only the yellow headline. Keep it on one line. "
    "'Solar Energy Industry Outlook 2022' → '太陽光エネルギー産業の展望2022'. "
    "Keep the sunset, the trackers, the logo and xindun-power.com."
    + KEEP
)

CHOOSE = (
    "Marketing banner: an orange three-line headline on the left and solar panels on the right. "
    "Translate only the orange headline. Keep the three-line layout and the question mark. "
    "'HOW TO CHOOSE' → 'どう選ぶ'. "
    "'SOLAR POWER' → 'ソーラー電源'. "
    "'SYSTEM COMPANY?' → 'システム会社？'. "
    "Keep the panels, the green bars, the logo and xindun-power.com."
    + KEEP
)

FACTORY = (
    "Factory photo collage with workers and inverter lines, and one white caption across the middle. "
    "Translate only that caption. "
    "'XINDUN China solar power system company' → 'XINDUN 中国のソーラー電源システム会社'. "
    "Keep XINDUN in Latin letters. Do not change the people, the factory, the products or the logo."
    + KEEP
)

U = {
    "hf_hero": "https://www.xindun-power.com/uploadfile/upload/2020-10/27/whatishighfrequencyinverter.jpg",
    "hf_hp": "https://www.xindun-power.com/uploadfile/upload/2021-09/08/Highfrequencyinverter.jpg",
    "hf_ct_a": "https://www.xindun-power.com/uploadfile/upload/2021-03/06/GPCTSolarInverter300600W3.jpg",
    "hf_ct_b": "https://www.xindun-power.com/uploadfile/upload/2021-03/06/GPCTSolarInverter1KW2KW3.jpg",
    "hf_gpc": "https://www.xindun-power.com/uploadfile/upload/2021-09/08/Highfrequencyinverter2.jpg",
    "toroidal": "https://www.xindun-power.com/uploadfile/upload/2021-06/02/Theadvantagesofusingtoroidaltransformerforinverters.jpg",
    "uz_crisis": "https://www.xindun-power.com/uploadfile/2023/03/02/202303020925178373.jpg",
    "uz_maker": "https://www.xindun-power.com/uploadfile/2023/03/02/202303020927037984.jpg",
    "outlook_wind": "https://www.xindun-power.com/uploadfile/2023/02/08/202302081512535165.jpg",
    "outlook_2022": "https://www.xindun-power.com/uploadfile/2023/02/08/20230208150949nWENK0.jpg",
    "choose": "https://www.xindun-power.com/uploadfile/2023/02/16/202302161550153129.jpg",
    "factory": "https://www.xindun-power.com/uploadfile/2023/02/16/202302161552166221.jpg",
}

DUOMI_BY_URL = {
    U["toroidal"]: TOROIDAL,
    U["uz_crisis"]: UZ_CRISIS,
    U["uz_maker"]: UZ_MAKER,
    U["outlook_wind"]: OUTLOOK_WIND,
    U["outlook_2022"]: OUTLOOK_2022,
    U["choose"]: CHOOSE,
    U["factory"]: FACTORY,
}


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ja": alt, "title_ja": alt, "stem": alt}


IMAGE_SOURCES = [
    [
        _im(U["hf_hero"], "高周波ソーラーパワーインバーターとは"),
        _im(U["hf_hero"], "高周波ソーラーパワーインバーターとは"),
        _im(U["hf_hp"], "HPの高周波ソーラーパワーインバーター"),
        _im(U["hf_ct_a"], "CTの高周波ソーラーパワーインバーター"),
        _im(U["hf_ct_b"], "CTの高周波ソーラーパワーインバーター"),
        _im(U["hf_gpc"], "GP-Cの高周波ソーラーパワーインバーター"),
    ],
    [
        _im(U["toroidal"], "インバーターにトロイダルトランスを使う利点"),
        _im(U["toroidal"], "インバーターにトロイダルトランスを使う利点"),
    ],
    [
        _im(U["uz_crisis"], "ウズベキスタンのエネルギー危機をどう解決するか"),
        _im(U["uz_crisis"], "ウズベキスタンのエネルギー危機と太陽光"),
        _im(U["uz_maker"], "中国とともに進めるウズベキスタンの太陽光"),
    ],
    [
        _im(U["outlook_2022"], "太陽光エネルギー産業の展望2022"),
        _im(U["outlook_wind"], "太陽光エネルギー産業の展望"),
        _im(U["outlook_2022"], "太陽光産業の展望2022"),
    ],
    [
        _im(U["choose"], "ソーラーパワーシステム会社をどう選ぶか"),
        _im(U["choose"], "ソーラーシステム会社―ソーラーシステムの選び方"),
        _im(U["factory"], "ソーラーパワーシステム会社―ソーラーシステムの選び方"),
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
    cache_stem = f"_cache_p25_{digest}"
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
