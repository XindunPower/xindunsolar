#!/usr/bin/env python3
"""Prepare page 37 Japanese images.

Marketing headlines and wiring-diagram labels go through Duomi gpt-image-2.
Factory floors, the product collage, and the cooperation collage have no
English marketing overlay, so they are compressed only. Outputs stay in
output/duomi/ja/.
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
PAGE_NUM = 37

NO_INV = (
    " Use Japanese characters for the translated overlay. Do not use Chinese characters "
    "for the new overlay. Do not write the katakana インバータ or インバーター. "
    "Do not leave the original English overlay. Do not add labels that are not already drawn. "
    "Do not add or remove objects, people, or animals. Do not move products. Do not redesign."
)

KEEP = (
    " Do NOT change the xindun logo, Xindun GREEN POWER, GREENPOWER, "
    "product casing text, model numbers, CE marks, displays, port silkscreen, "
    "or the URLs www.xindun-power.com and xindun-power.com. "
    "Do not translate Chinese characters on the building, the reception wall, or exhibition signs. "
    "Do not change words printed on the product such as ALL IN ONE SOLAR GENERATOR, "
    "SOLAR GENERATOR, HYBRID SOLAR INVERTER, SOLAR INVERTER, PURE SINE WAVE INVERTER, "
    "PV COMBINER BOX, STORAGE Power Inverter, MPPT, BATTERY, OUTPUT, DC/AC, or DC-AC. "
    "Keep terminal marks N, L, PE, A, B, C and every watt, volt, and ampere number exactly."
    + NO_INV
)


def _im(src: str, alt: str) -> dict:
    stem = re.sub(r'[\\/:*?"<>|？]', "", alt)
    return {"src": src, "alt_ja": alt, "title_ja": alt, "stem": stem}


A0 = [
    "https://www.xindun-power.com/uploadfile/2023/04/10/202304101033539727.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/10/202304101035392656.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/10/202304101037462284.jpg",
]
A1 = [
    "https://www.xindun-power.com/uploadfile/2023/04/10/202304100902061506.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/10/202304100903238226.jpg",
]
A2 = [
    "https://www.xindun-power.com/uploadfile/2023/04/01/202304011027173374.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/08/202304081717256394.jpg",
]
A3 = [
    "https://www.xindun-power.com/uploadfile/2023/04/07/202304071131589594.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/07/202304071136148845.jpg",
]
A4 = [
    "https://www.xindun-power.com/uploadfile/2023/03/18/202303180903511350.jpg",
    "https://www.xindun-power.com/uploadfile/2023/03/18/202303180905472651.jpg",
]

DUOMI_BY_URL = {
    A1[0]: (
        "Marketing banner of a white house with rooftop solar panels, flowers, and a blue left panel. "
        "Translate only the five-line headline on the blue panel, keeping the line breaks and the "
        "cyan emphasis on the last three lines. "
        "'WORKING OF' → '働き'. "
        "'OFF-GRID' → 'オフグリッド'. "
        "'SOLAR' → 'ソーラー'. "
        "'POWER' → '電源'. "
        "'SYSTEM' → 'システム'. "
        "Keep the house, solar panels, flowers, sky, blue curve, and the xindun logo. "
        "Do not change the xindun logo."
        + KEEP
    ),
    A2[0]: (
        "Blue marketing banner with two circular icons: a log cabin and a fenced house with a power pole. "
        "Translate only the two-line white headline, keeping the line break. "
        "'THE DIFFERENCE BETWEEN OFF-' → 'オフグリッドと系統連系の'. "
        "'GRID & ON-GRID SOLAR ENERGY' → 'ソーラーエネルギーの違い'. "
        "Keep both circular icons, the blue background, and the xindun logo. "
        "Do not add extra labels under the icons."
        + KEEP
    ),
    A2[1]: (
        "Product banner of three portable power units standing in a wheat field. "
        "Translate only the black headline overlay. "
        "'Off-grid and hybrid inverters' → 'オフグリッドとハイブリッド電源'. "
        "Keep all three products, the field, trees, and sky. "
        "Do not change text printed on the casings, including STORAGE Power Inverter, "
        "SOLAR GENERATOR, displays, and model markings."
        + KEEP
    ),
    A3[0]: (
        "Orange line diagram of an off-grid solar system: sun, solar panels, inverter, "
        "optional generator, house, and battery bank. "
        "Translate only these English overlay labels. "
        "'Sun' → '太陽'. "
        "'Solar Panels' → 'ソーラーパネル'. "
        "'Optional Generator' → 'オプション発電機'. "
        "'House' → '住宅'. "
        "'Battery Bank' → 'バッテリーバンク'. "
        "'Off-Grid Solar System' → 'オフグリッドソーラーシステム'. "
        "Keep the orange lines, arrows, icons, the white inverter drawing, and the xindun logo. "
        "Do not change any text printed on the inverter casing."
        + KEEP
    ),
    A3[1]: (
        "Grid-connected solar diagram with PV panels, an inverter, a distribution board, "
        "a bi-directional meter, transmission towers, and household loads. "
        "Translate only these English overlay labels. "
        "'PV panels' → 'PVパネル'. "
        "'Inverter(s)' → '電源装置'. "
        "'Distribution board' → '分電盤'. "
        "'Bi-directional meter' → '双方向メーター'. "
        "'Transmission lines' → '送電線'. "
        "'Load' → '負荷'. "
        "Keep the arrows, icons, inverter drawing, meter, towers, appliances, and the xindun logo. "
        "Do not change any text printed on the inverter casing."
        + KEEP
    ),
    A4[0]: (
        "Split comparison banner: solar generators on a dark left side and solar inverters on a red right side. "
        "Translate only the two rounded headline pills. Keep the large VS letters unchanged. "
        "'Solar Generator' → 'ソーラー発電機'. "
        "'Solar Inverter' → 'ソーラー電源'. "
        "Keep all four products, the diagonal split, and the xindun logo. "
        "Do not change text printed on the product casings, including ALL IN ONE SOLAR GENERATOR, "
        "SOLAR GENERATOR, and HYBRID SOLAR INVERTER."
        + KEEP
    ),
    A4[1]: (
        "Product collage of an ESS solar generator: outdoor and indoor photos, batteries, "
        "the open cabinet, and an MPPT solar controller board. "
        "Translate only these English overlay labels. "
        "'BATTERY' → 'バッテリー'. "
        "'MPPT SOLAR CONTROLLER' → 'MPPTソーラー制御器'. "
        "Keep XD200-12, the green arrows, both photos, the products, and both xindun logos. "
        "Do not change text printed on the casings, including ALL IN ONE SOLAR GENERATOR "
        "and SOLAR GENERATOR."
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
            "太陽光発電インバーターのトップメーカーをお探しですか",
            "中国の太陽光発電インバーターメーカー",
            "Xindun中国のトップインバーターメーカー",
            "Xindun中国のトップインバーターメーカー",
        ],
    ),
    _body(
        [A1[0], *A1],
        [
            "系統バックアップ付きオフグリッドソーラーの使い方は",
            "ソーラーの使い方-系統バックアップ付きオフグリッドソーラー",
            "ソーラーの使い方-Xindun Powerとの協力",
        ],
    ),
    _body(
        [A2[0], *A2],
        [
            "系統連系ソーラーとオフグリッドソーラーとハイブリッドソーラーインバーター",
            "系統連系ソーラーとオフグリッドソーラー",
            "系統連系とオフグリッドとハイブリッドソーラーインバーター",
        ],
    ),
    _body(
        [A3[0], *A3],
        [
            "系統連系ソーラーインバーターとオフグリッドソーラーインバーターの役割",
            "オフグリッドソーラーインバーターシステム",
            "PV系統連系インバーターシステム",
        ],
    ),
    _body(
        [A4[0], *A4],
        [
            "ソーラー発電機とソーラーインバーター",
            "ソーラー発電機とソーラーインバーター",
            "ソーラー発電機とインバーター",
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
    cache_stem = f"_cache_p37_{digest}"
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
