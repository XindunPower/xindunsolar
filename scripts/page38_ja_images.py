#!/usr/bin/env python3
"""Prepare page 38 Japanese images.

Marketing headlines go through Duomi gpt-image-2.
The factory collage has no English marketing overlay, so it is compressed only.
Outputs stay in output/duomi/ja/.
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
PAGE_NUM = 38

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
    "PV COMBINER BOX, STORAGE Power Inverter, Low Frequency Inverter, Pure Sine Wave, "
    "MPPT, BATTERY, OUTPUT, DC/AC, or DC-AC. "
    "Keep ZAMDON, XD4-12, 12V-150Ah, 24V 100Ah, and every watt, volt, and ampere number exactly."
    + NO_INV
)


def _im(src: str, alt: str) -> dict:
    stem = re.sub(r'[\\/:*?"<>|？]', "", alt)
    return {"src": src, "alt_ja": alt, "title_ja": alt, "stem": stem}


A0 = [
    "https://www.xindun-power.com/uploadfile/2023/03/15/202303151457135502.jpg",
    "https://www.xindun-power.com/uploadfile/2023/03/15/202303151500062410.jpg",
]
A1 = [
    "https://www.xindun-power.com/uploadfile/2023/02/11/202302111445501505.jpg",
    "https://www.xindun-power.com/uploadfile/2023/02/11/202302111449057346.jpg",
]
A2 = [
    "https://www.xindun-power.com/uploadfile/2023/02/16/202302161713257274.jpg",
    "https://www.xindun-power.com/uploadfile/2023/02/16/202302161716322207.jpg",
]
A3 = [
    "https://www.xindun-power.com/uploadfile/2023/02/21/202302210921152581.jpg",
    "https://www.xindun-power.com/uploadfile/2023/02/21/202302210923235508.jpg",
]
A4 = [
    "https://www.xindun-power.com/uploadfile/2023/02/21/202302210945191251.jpg",
    "https://www.xindun-power.com/uploadfile/2023/02/21/202302210948179635.jpg",
]

# Listing crops used as featured images.
F0 = A0[0]
F1 = A1[1]
F2 = A2[0]
F3 = A3[0]
F4 = A4[1]

DUOMI_BY_URL = {
    A0[0]: (
        "Marketing banner with a white left panel, blue right background, and three inverter products. "
        "Translate only the three English overlay lines on the left, keeping the line breaks and the "
        "underline under the first line. "
        "'Pure Sine Wave Inverter' → '純正弦波電源'. "
        "'Great output waveform' → '優れた出力波形'. "
        "'Higher quality than the grid' → '系統より高い品質'. "
        "Keep the three products, blue waves, white panel, the xindun logo, and the red pill "
        "www.xindun-power.com. Do not change text printed on the casings, displays, or the remote."
        + KEEP
    ),
    A1[0]: (
        "Marketing banner with a pale left panel and solar panels in a field on the right. "
        "Translate only the three-line brown headline, keeping the line breaks. "
        "'Which stand alone' → 'どの独立型'. "
        "'solar inverter brand' → 'ソーラー電源ブランドが'. "
        "'is best?' → '最適か？'. "
        "Keep the solar array, field, sky, green diagonal stripe, the xindun logo, and the orange "
        "pill xindun-power.com."
        + KEEP
    ),
    A1[1]: (
        "Product banner of five inverters in front of a house with rooftop solar panels and a solar farm. "
        "Translate only the three headline lines. Keep XINDUN unchanged. "
        "'XINDUN stand alone solar inverter brand' → 'XINDUN 独立型ソーラー電源ブランド'. "
        "'Low Frequency & High Frequency Type' → '低周波・高周波タイプ'. "
        "'Inverters 300W-160KW' → '電源装置 300W-160KW'. "
        "Keep all five products, the house, panels, sky, the xindun logo, and the black pill "
        "xindun-power.com. Do not change text printed on the casings, including HYBRID SOLAR INVERTER, "
        "Low Frequency Inverter, Pure Sine Wave, displays, and model markings."
        + KEEP
    ),
    A2[0]: (
        "Green and yellow marketing banner with a circular factory photo on the right. "
        "Translate only the four-line headline, keeping the line breaks and the yellow emphasis on "
        "the middle two lines. "
        "'How to choose' → '選び方は'. "
        "'Solar Inverter' → 'ソーラー電源'. "
        "'OEM' → 'OEM'. "
        "'manufacturer?' → 'メーカー？'. "
        "Keep the factory photo, green and yellow shapes, the xindun logo, and xindun-power.com."
        + KEEP
    ),
    A2[1]: (
        "Factory collage: a large assembly-line photo on top and two smaller factory photos below. "
        "Translate only the blue overlay headline across the top photo. Keep Xindun unchanged. "
        "'Xindun solar inverter oem manufacturer' → 'Xindun ソーラー電源OEMメーカー'. "
        "Keep the workers, products, factory floors, and the xindun logo. Do not add extra captions."
        + KEEP
    ),
    A3[0]: (
        "Marketing banner of four batteries, a glowing battery icon, and lightning on a dark blue background. "
        "Translate only the white headline across the top. "
        "'What is the best battery for solar panel system?' → 'ソーラーパネルシステムに最適なバッテリーは？'. "
        "Keep all four batteries, the glowing icon, lightning, dark background, and the xindun logo. "
        "Do not change text printed on the casings, including ZAMDON, 12V-150Ah, XINDUN, XD4-12, "
        "CE marks, and specification labels."
        + KEEP
    ),
    A3[1]: (
        "Marketing banner with a white circle on the left and a house with rooftop solar panels on the right. "
        "Translate only the three battery names in the white circle and the button label. "
        "'Lead acid AGM battery' → '鉛酸AGMバッテリー'. "
        "'Gel battery' → 'ゲルバッテリー'. "
        "'Lithium battery' → 'リチウムバッテリー'. "
        "'Know More' → '詳しく見る'. "
        "Keep the house, solar panels, wiring, battery icon, blue curves, and the xindun logo."
        + KEEP
    ),
    A4[0]: (
        "Marketing banner of a solar panel on a pole, two batteries, grass, and a bright sky. "
        "Translate only the two-line yellow headline, keeping the line break. "
        "'How to select solar LiFepo4' → 'ソーラーLiFePO4の選び方'. "
        "'battery manufacturer?' → 'バッテリーメーカーは？'. "
        "Keep both batteries, the solar panel, grass, sky, light flares, and the xindun logo. "
        "Do not change text printed on the casings, including ZAMDON and 24V 100Ah."
        + KEEP
    ),
    A4[1]: (
        "Marketing banner with a circular factory photo of battery racks on the left and a pale world-map background. "
        "Translate only the three headline lines. Keep XINDUN unchanged. "
        "'XINDUN:' → 'XINDUN:'. "
        "'liFepo4 battery' → 'LiFePO4バッテリー'. "
        "'for solar system' → 'ソーラーシステム用'. "
        "Keep the factory photo, blue rings, world map, and the xindun logo. Do not add extra labels."
        + KEEP
    ),
}


def _body(urls: list[str], alts: list[str]) -> list[dict]:
    if len(urls) != len(alts):
        raise RuntimeError(f"alt count {len(alts)} != url count {len(urls)}")
    return [_im(src, alt) for src, alt in zip(urls, alts)]


IMAGE_SOURCES = [
    _body(
        [F0, *A0],
        [
            "OEM向けに優れた純正弦波インバーター会社を選ぶ",
            "OEM向けの優れた純正弦波インバーター会社",
            "OEM向けの優れた純正弦波インバーター会社",
        ],
    ),
    _body(
        [F1, *A1],
        [
            "どの独立型ソーラーインバーターブランドが最適か",
            "独立型ソーラーインバーターブランド",
            "独立型インバーターブランド",
        ],
    ),
    _body(
        [F2, *A2],
        [
            "ソーラーインバーターOEMメーカーの選び方は",
            "ソーラーインバーターOEMメーカー",
            "ソーラーインバーターメーカー",
        ],
    ),
    _body(
        [F3, *A3],
        [
            "ソーラーパネルシステムに最適なバッテリーは何か",
            "ソーラーパネルシステムに最適なバッテリー",
            "ソーラーパネルシステムに最適なバッテリー",
        ],
    ),
    _body(
        [F4, *A4],
        [
            "ソーラーLiFepo4バッテリーメーカーの選び方は",
            "ソーラーバッテリーメーカー",
            "ソーラーlifepo4バッテリーメーカー",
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
    cache_stem = f"_cache_p38_{digest}"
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
