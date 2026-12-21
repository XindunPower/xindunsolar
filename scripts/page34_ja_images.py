#!/usr/bin/env python3
"""Prepare page 34 Japanese images.

Marketing headlines and certificate captions go through Duomi gpt-image-2.
Factory floors, installation photos, product lineups, customer training,
and diagrams with arrows or numbers only have no English marketing overlay,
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
PAGE_NUM = 34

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


def _im(src: str, alt: str) -> dict:
    stem = re.sub(r'[\\/:*?"<>|？]', "", alt)
    return {"src": src, "alt_ja": alt, "title_ja": alt, "stem": stem}


A0 = [
    "https://www.xindun-power.com/uploadfile/2023/05/12/202305121510412933.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/12/202305121513082297.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/12/202305121515227554.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/12/202305121516064297.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/12/202305121518394113.jpg",
]
A1 = [
    "https://www.xindun-power.com/uploadfile/2023/05/11/202305111745503764.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/11/202305111748062351.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/11/202305111749402081.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/11/202305111750357098.jpg",
]
A2 = [
    "https://www.xindun-power.com/uploadfile/2023/05/09/202305091717464970.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/09/202305091719424919.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/09/202305091722334099.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/09/202305091726209620.jpg",
]
A3 = [
    "https://www.xindun-power.com/uploadfile/2023/05/08/202305081536317152.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/08/202305081539148518.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/08/202305081543158250.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/08/202305081548217768.jpg",
]
A4 = [
    "https://www.xindun-power.com/uploadfile/2023/05/05/202305051628073042.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/05/202305051631508669.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/05/202305051635599260.jpg",
    "https://www.xindun-power.com/uploadfile/2023/05/05/202305051637338200.jpg",
]

DUOMI_BY_URL = {
    A0[4]: (
        "This is a wide strip of five framed certificates on a white background. "
        "Translate only the five English captions under the frames, keeping one caption per certificate. "
        "'Business license' → '営業許可証'. "
        "'ISO certificate' → 'ISO認証'. "
        "'CE certificate' → 'CE認証'. "
        "'TUV certificate' → 'TUV認証'. "
        "'Inspection Report' → '検査報告書'. "
        "Do not change any text, seals, photos, or layout inside the certificate documents themselves. "
        "Keep the five gold frames, the white background, and the original spacing. "
        "The original is a short wide strip; keep that wide composition."
        + KEEP
    ),
    A1[1]: (
        "Marketing banner of a black UPS cabinet in front of a Ukrainian flag, with a green and white curved panel. "
        "Translate only the three green headline lines on the white panel. "
        "'UPS inverter' → 'UPS電源'. "
        "'with battery' → 'バッテリー付き'. "
        "'Solving Power Outages in Ukraine' → 'ウクライナの停電を解決'. "
        "Keep www.xindun-power.com, the UPS cabinet, the flag, the green curves, and the small display. "
        "Do not change the xindun logo on the cabinet."
        + KEEP
    ),
    A3[0]: (
        "Marketing banner of a Kyiv cathedral cityscape inside a green circular frame, with a dark green grid panel. "
        "Translate only the four white headline lines on the right. "
        "'Storage' → '蓄電'. "
        "'Solar' → '太陽光'. "
        "'energy' → 'エネルギー'. "
        "'ukraine' → 'ウクライナ'. "
        "Keep www.xindun-power.com, the city photograph, the green curves, and the grid. "
        "Do not change the xindun logo."
        + KEEP
    ),
    A4[0]: (
        "Marketing banner of a factory floor with a green overlay on the left. "
        "Translate only the four white headline lines on the green overlay. "
        "'Why are inverter' → 'なぜ電源の'. "
        "'importers willing to' → '輸入業者は'. "
        "'cooperate with' → '協力を望むのか'. "
        "'XINDUN China?' → 'XINDUN China？'. "
        "Keep the factory workers, cabinets, windows, and the green curves. "
        "Do not change the xindun logo. Keep the company name XINDUN China."
        + KEEP
    ),
}


def _body(urls: list[str], alts: list[str]) -> list[dict]:
    if len(urls) != len(alts):
        raise RuntimeError(f"alt count {len(alts)} != url count {len(urls)}")
    return [_im(src, alt) for src, alt in zip(urls, alts)]


IMAGE_SOURCES = [
    _body(
        [A0[1], *A0],
        [
            "南アフリカのソーラーインバーターメーカーの最良の選択",
            "南アフリカの電力不足",
            "ソーラーインバーターシステム",
            "南アフリカのソーラーインバーターメーカー",
            "南アフリカのインバーターメーカー",
            "認証-南アフリカのインバーターメーカー",
        ],
    ),
    _body(
        [A1[1], *A1],
        [
            "バッテリー付きUPSインバーター-ウクライナの停電を解決",
            "エネルギー危機-ウクライナの停電",
            "バッテリー付きUPSインバーター",
            "バッテリー付きUPSインバーターの工場",
            "バッテリー付きUPSインバーターの生産工場",
        ],
    ),
    _body(
        [A2[1], *A2],
        [
            "アラブ首長国連邦の太陽光エネルギーはエネルギー危機の解決に役立つか",
            "アラブ首長国連邦の太陽光発電",
            "アラブ首長国連邦の太陽光エネルギー蓄電",
            "Xindun Power-ソーラー製品メーカー",
            "Xindun Power-ソーラー製品の生産",
        ],
    ),
    _body(
        [A3[0], *A3],
        [
            "ウクライナの太陽光エネルギー蓄電-夜明けから夕暮れまで",
            "ウクライナの太陽光エネルギー蓄電",
            "電力施設の破壊-ウクライナの太陽光は待てない",
            "ウクライナの太陽光蓄電-昼と夜",
            "Xindun Powerソーラーエネルギー会社",
        ],
    ),
    _body(
        [A4[0], *A4],
        [
            "なぜソーラーインバーター輸入業者はXINDUN Chinaとの協力を望むのか",
            "なぜソーラーインバーター輸入業者はXINDUN Chinaとの協力を望むのか",
            "XINDUN China-ソーラーインバーターメーカー",
            "XINDUN Chinaソーラーインバーター",
            "XINDUN Chinaソーラーインバーターの顧客サポート",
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
    cache_stem = f"_cache_p34_{digest}"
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
