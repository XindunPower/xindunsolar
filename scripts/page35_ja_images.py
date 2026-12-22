#!/usr/bin/env python3
"""Prepare page 35 Japanese images.

Marketing headlines and product-card labels go through Duomi gpt-image-2.
Factory floors, installation photos, the reception wall, the building photo,
and the house diagram with wiring lines only have no English marketing overlay,
so they are compressed only. Outputs stay in output/duomi/ja/.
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
PAGE_NUM = 35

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
    "PV COMBINER BOX, MPPT, or DC-AC. Keep every watt, volt, and ampere number exactly."
    + NO_INV
)


def _im(src: str, alt: str) -> dict:
    stem = re.sub(r'[\\/:*?"<>|？]', "", alt)
    return {"src": src, "alt_ja": alt, "title_ja": alt, "stem": stem}


A0 = [
    "https://www.xindun-power.com/uploadfile/2023/04/22/202304221427583530.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/27/202304271702469827.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/27/202304271703369150.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/27/202304271704205195.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/22/202304221436509669.jpg",
]
A1 = [
    "https://www.xindun-power.com/uploadfile/2023/04/25/202304251431178024.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/25/202304251435351472.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/25/202304251441051127.jpg",
]
A2 = [
    "https://www.xindun-power.com/uploadfile/2023/04/24/202304241336517964.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/24/202304241340383202.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/24/202304241342565024.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/24/202304241344015633.jpg",
]
A3 = [
    "https://www.xindun-power.com/uploadfile/2023/04/21/202304211745107166.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/21/202304211747118723.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/21/202304211749479739.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/21/202304211751432864.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/21/202304211754095122.jpg",
]
A4 = [
    "https://www.xindun-power.com/uploadfile/2023/04/11/202304111721465485.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/20/202304201507038722.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/20/202304201509386630.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/20/202304201510496312.jpg",
]

DUOMI_BY_URL = {
    A0[0]: (
        "Marketing banner of a solar panel, cables, a combiner box, and a yellow inverter on the right, "
        "with a white left panel and green diagonal stripes. "
        "Translate only the four-line headline on the left, keeping the line breaks and the green emphasis. "
        "'How much does' → '20kWソーラー'. "
        "'a 20kw solar' → 'システムの'. "
        "'system cost?' → '費用は？'. "
        "Keep www.xindun-power.com, the products, the solar panel, the green stripes, and the orange accent bar. "
        "Do not change the xindun logo or product casing text."
        + KEEP
    ),
    A0[1]: (
        "Four-quadrant product card on a pale green background. "
        "Translate only the four black overlay labels beside the products. "
        "'solar inverter' → 'ソーラー電源'. "
        "'Mono Solar Panel' → '単結晶ソーラーパネル'. "
        "'MPPT solar controller' → 'MPPTソーラー制御器'. "
        "'Poly Solar Panel' → '多結晶ソーラーパネル'. "
        "Keep the four products, the white divider lines, and the pale green background. "
        "Do not change the xindun logo or any text printed on the yellow casings or the MPPT display."
        + KEEP
    ),
    A0[2]: (
        "Four-quadrant battery card on a pale green background. "
        "Translate only the four black overlay labels beside the batteries. "
        "'Lithium battery wall mounted' → '壁掛けリチウム電池'. "
        "'Lithium battery rack mounted' → 'ラック型リチウム電池'. "
        "'Lead acid battery' → '鉛蓄電池'. "
        "'Gel battery' → 'ゲル電池'. "
        "Keep the four batteries, the white divider lines, and the pale green background. "
        "Do not change the xindun logo or text printed on the battery casings, including XD-500-48."
        + KEEP
    ),
    A0[3]: (
        "Four-quadrant accessory card on a pale green background. "
        "Translate only the black overlay labels beside the accessories. "
        "'Combiner box' → 'コンバイナボックス'. "
        "'PV cable' → 'PVケーブル'. "
        "'Solar panel bracket' → 'ソーラーパネル架台'. "
        "Keep 'MC4' unchanged. "
        "Keep the combiner box, cables, bracket, connectors, the white divider lines, and the pale green background. "
        "Do not change the xindun logo or the words PV COMBINER BOX printed on the gray box."
        + KEEP
    ),
    A1[0]: (
        "Marketing banner of a house with rooftop solar panels and a calculator, with a green curved overlay. "
        "Translate only the two white headline lines on the green panel, keeping the line break. "
        "'Is solar system investment' → 'ソーラーシステム投資に'. "
        "'a great future in 2023?' → '2023年の大きな将来はあるか？'. "
        "Keep www.xindun-power.com, the house, the panels, the calculator, the white frame, and the green curve. "
        "Do not change the xindun logo or the calculator digits."
        + KEEP
    ),
    A2[0]: (
        "Marketing banner of a solar panel, batteries, cables, and a yellow inverter on the right, "
        "with a white left panel and a green diagonal stripe. "
        "Translate only the three-line headline on the left, keeping the line breaks and the green 100kw emphasis. "
        "'How much power' → '100kWソーラー'. "
        "'a 100kw solar system' → 'システムはどれだけ'. "
        "'produce?' → '発電するか？'. "
        "Keep xindun-power.com, the products, the solar panel, and the green stripe. "
        "Do not change the xindun logo or product casing text."
        + KEEP
    ),
    A3[0]: (
        "Marketing banner of the Kuala Lumpur skyline at sunset, with a green panel on the right. "
        "Translate only the two white headline lines on the green panel, keeping the line break. "
        "'Solar Inverter Market' → 'ソーラー電源市場'. "
        "'Malaysia' → 'マレーシア'. "
        "Keep www.xindun-power.com, the skyline, the green curve, and the dotted pattern. "
        "Do not change the xindun logo."
        + KEEP
    ),
    A4[0]: (
        "Marketing banner of a desert solar farm at sunset, with a dark blue lower panel. "
        "Translate only the yellow headline on the blue panel. "
        "'Solar Energy System in Oman' → 'オマーンのソーラーエネルギーシステム'. "
        "Keep xindun-power.com, the solar farm photograph, the white frame, and the blue curve. "
        "Do not change the xindun logo."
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
            "20kWソーラーシステムの費用はいくらか",
            "20kWソーラーシステムの費用はいくらか",
            "20kWソーラーシステム-20kWソーラーインバーター、ソーラー制御器、ソーラーパネル",
            "20kWソーラーシステムのバッテリー",
            "20kWソーラーシステムの付属品",
            "Xindun Power-ソーラーシステムメーカー",
        ],
    ),
    _body(
        [A1[0], *A1],
        [
            "2023年ソーラーシステム投資に大きな将来はあるか",
            "2023年ソーラーシステム投資に大きな将来はあるか",
            "ソーラー投資",
            "中国Xindun Power-ソーラーシステムメーカー",
        ],
    ),
    _body(
        [A2[0], *A2],
        [
            "100kWソーラーシステムはどれだけ発電するか",
            "100kWソーラーシステムはどれだけ発電するか",
            "Xindun Power-100kWソーラーシステム",
            "Xindun Power-100kWソーラーシステム",
            "Xindun Power-100kWソーラーシステム",
        ],
    ),
    _body(
        [A3[0], *A3],
        [
            "マレーシアのソーラーインバーター小売業者との協力を望む",
            "マレーシアのソーラーインバーター市場",
            "Xindun Powerのマレーシア向けインバーターシステム",
            "Xindun Powerのマレーシア向けインバーターシステム",
            "マレーシアのインバーター小売業者を探すXindun Power",
            "マレーシアのインバーター小売業者を探すXindun Power",
        ],
    ),
    _body(
        [A4[1], *A4],
        [
            "オマーンのソーラーエネルギーシステム：可能性と進展",
            "オマーンの太陽光-可能性と進展",
            "Xindun Power-オマーンのソーラーシステム",
            "Xindun Powerソーラーシステム工場",
            "Xindun Powerソーラーシステム工場",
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
    cache_stem = f"_cache_p35_{digest}"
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
