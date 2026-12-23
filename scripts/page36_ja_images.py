#!/usr/bin/env python3
"""Prepare page 36 Japanese images.

Marketing headlines and wiring-diagram labels go through Duomi gpt-image-2.
Factory floors, installation photos, the pagoda photo, the product collage,
and the cooperation collage have no English marketing overlay, so they are
compressed only. Outputs stay in output/duomi/ja/.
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
PAGE_NUM = 36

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
    "PV COMBINER BOX, MPPT, BATTERY, OUTPUT, DC/AC, or DC-AC. "
    "Keep terminal marks N, L, PE, A, B, C and every watt, volt, and ampere number exactly."
    + NO_INV
)


def _im(src: str, alt: str) -> dict:
    stem = re.sub(r'[\\/:*?"<>|？]', "", alt)
    return {"src": src, "alt_ja": alt, "title_ja": alt, "stem": stem}


A0 = [
    "https://www.xindun-power.com/uploadfile/2023/04/10/202304101120225756.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/20/202304201423298533.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/10/202304101128001561.jpg",
]
A1 = [
    "https://www.xindun-power.com/uploadfile/2023/04/20/202304201102544534.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/20/202304201105098200.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/20/202304201107387735.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/20/202304201111047030.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/20/202304201113323554.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/20/202304201115358349.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/20/202304201118278086.jpg",
]
A2 = [
    "https://www.xindun-power.com/uploadfile/2023/04/15/202304151728561100.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/15/202304151730381978.jpg",
]
A3 = [
    "https://www.xindun-power.com/uploadfile/2023/04/17/202304171525078583.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/17/202304171755104226.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/17/202304171755496804.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/17/202304171534354524.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/17/202304171537189773.jpg",
]
A4 = [
    "https://www.xindun-power.com/uploadfile/2023/04/18/202304181104386392.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/18/202304181107101413.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/18/202304181110021819.jpg",
    "https://www.xindun-power.com/uploadfile/2023/04/18/202304181113094395.jpg",
]

DUOMI_BY_URL = {
    A0[0]: (
        "Marketing banner of men in white thobes beside a large green circular sculpture, "
        "with a white right panel. Translate only the four-line orange and green headline, "
        "keeping the line breaks and the green emphasis on the second line. "
        "'Largest solar' → '世界最大の'. "
        "'data center' → 'ソーラー'. "
        "'in the world' → 'データセンター'. "
        "'in Dubai' → 'ドバイ'. "
        "Keep www.xindun-power.com, the people, the green sculpture, the green bottom bar, "
        "and the dotted pattern. Do not change the xindun logo."
        + KEEP
    ),
    A1[0]: (
        "Marketing banner of a blue inverter and a white inverter in front of solar panels at sunset, "
        "with green curved overlays and a dark right panel. "
        "Translate only the five white headline lines on the right, keeping the line breaks. "
        "'Purpose' → '目的と'. "
        "'and' → '機能'. "
        "'Function' → 'ソーラー'. "
        "'of an' → '電源の'. "
        "'Inverter' → '働き'. "
        "Keep www.xindun-power.com, both products, the solar panels, the sunset, and the green curves. "
        "Do not change the xindun logo or product casing text."
        + KEEP
    ),
    A1[1]: (
        "Wiring diagram with a blue hybrid unit in the center, a transmission tower, a generator, "
        "solar panels, a battery, and four load boxes on the right. "
        "Translate only these English overlay labels. "
        "'Power Grid' → '電力網'. "
        "'Generator' → '発電機'. "
        "'or' → 'または'. "
        "'Hybrid Solar Inverter' → 'ハイブリッドソーラー電源'. "
        "'Solar Panels' → 'ソーラーパネル'. "
        "'Batteries' → 'バッテリー'. "
        "'AC Loads' → '交流負荷'. "
        "'Household Device' → '家電'. "
        "'Office Equipment' → 'オフィス機器'. "
        "'Industrial Equipment' → '産業機器'. "
        "'DC Loads' → '直流負荷'. "
        "Keep the products, arrows, icons, and the xindun logo. "
        "Do not change text printed on the blue casing or the battery."
        + KEEP
    ),
    A1[2]: (
        "Four-quadrant graphic with a white inverter on an orange background, green waveforms, "
        "and a blue lower-right panel. Translate only the two white overlay lines on the blue panel. "
        "'PURE SINE WAVE' → '純正弦波'. "
        "'INVERTER' → '電源'. "
        "Keep the white sine-wave drawing, the green waveforms, the orange panel, and the product. "
        "Do not change the xindun logo, the product display, or any text printed on the white casing."
        + KEEP
    ),
    A3[0]: (
        "Wiring diagram of three-phase waves on the left and five labeled wires on the right. "
        "Translate only these English overlay labels. "
        "'A-phase live wire' → 'A相の活線'. "
        "'B-phase live wire' → 'B相の活線'. "
        "'neutral wire N' → '中性線 N'. "
        "'ground wire PE' → '接地線 PE'. "
        "'C-phase live wire' → 'C相の活線'. "
        "Keep the letters N and PE, the colored wires, the wave drawings, the ground symbol, "
        "and the xindun logo."
        + KEEP
    ),
    A3[1]: (
        "Rear view of a white hybrid unit wired to batteries, solar panels, a power grid or generator, "
        "and AC loads. Translate only these English overlay labels. "
        "'Batteries' → 'バッテリー'. "
        "'Solar Panels' → 'ソーラーパネル'. "
        "'AC Input' → '交流入力'. "
        "'AC Loads' → '交流負荷'. "
        "'Power Grid' → '電力網'. "
        "'or' → 'または'. "
        "'Generator' → '発電機'. "
        "Keep N, L, PE, BATTERY, OUTPUT, the CE marks, the wiring colors, and both products. "
        "Do not change the xindun logo or text printed on the white casing, including HYBRID SOLAR INVERTER."
        + KEEP
    ),
    A3[2]: (
        "Tall wiring diagram of a black inverter cabinet connected to solar panels, a combiner, "
        "a controller, four batteries, a power grid, a breaker, and single-phase and three-phase loads. "
        "Translate only these English overlay labels. "
        "'INVERTER' → '電源装置'. "
        "'SOLAR PANELS' → 'ソーラーパネル'. "
        "'PV COMBINER' → 'PVコンバイナ'. "
        "'SOLAR CONTROLLER' → 'ソーラー制御器'. "
        "'BATTERIES' → 'バッテリー'. "
        "'POWER GRID' → '電力網'. "
        "'3-PHASE LOADS' → '三相負荷'. "
        "'1-PHASE LOADS' → '単相負荷'. "
        "'BREAKER' → 'ブレーカー'. "
        "'Earth Wire (GND)' → '接地線（GND）'. "
        "'A Phase' → 'A相'. "
        "'B Phase' → 'B相'. "
        "'C Phase' → 'C相'. "
        "Keep 12V200Ah, N, GND, the colored wires, and every product. "
        "Do not change the xindun logo or words printed on the combiner box, including PV COMBINER BOX."
        + KEEP
    ),
    A4[3]: (
        "Marketing banner of a factory aisle with workers and yellow units, with a green left panel. "
        "Keep the company name 'Xindun Power' unchanged. "
        "Translate only the two white lines under that name. "
        "'China inverter' → '中国の'. "
        "'manufacturer' → '電源メーカー'. "
        "Keep '200+' and '10000+m²' exactly, including the icons. "
        "Keep the factory photograph, the green curve, and the xindun logo. "
        "Do not change Chinese signs in the factory."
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
            "ドバイのソーラー電源会社",
            "ドバイのソーラー電源会社",
            "Xindun中国ソーラー電源会社",
            "Xindun中国ソーラー電源会社",
        ],
    ),
    _body(
        [A1[0], *A1],
        [
            "インバーターの目的と機能は何か",
            "インバーターの目的と機能は何か",
            "LSソーラーインバーター",
            "HP PRO-T純正弦波ソーラーインバーター",
            "三相ソーラー電源インバーター",
            "三相ソーラー電源インバーター工場",
            "GP-Cソーラー電源インバーター",
            "Xindun Powerとの協力-ソーラーインバーターメーカー",
        ],
    ),
    _body(
        [A2[0], *A2],
        [
            "10kWソーラーシステムは何を動かせるか",
            "10kWソーラーシステムは何を動かせるか",
            "Xindun Power-ソーラーシステム工場",
        ],
    ),
    _body(
        [A3[0], *A3],
        [
            "三相A/B/CとN、PE",
            "三相A/B/CとN、PE",
            "単相ソーラーインバーター N、L、PE",
            "三相ソーラーインバーター A、B、C、N、PE",
            "Xindun Power-単相ソーラーインバーター工場",
            "Xindun Power-三相ソーラーインバーター工場",
        ],
    ),
    _body(
        [A4[3], *A4],
        [
            "Xindun Power-中国インバーターメーカー",
            "ミャンマーのインバーター卸売業者",
            "ミャンマーの中国Xindun Powerインバーターシステム",
            "ミャンマーの中国Xindun Powerインバーターシステム",
            "Xindun Power-中国インバーターメーカー",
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
    cache_stem = f"_cache_p36_{digest}"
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
