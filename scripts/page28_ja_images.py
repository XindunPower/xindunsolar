#!/usr/bin/env python3
"""Prepare page 28 Japanese images.

Marketing headlines and diagram labels go through Duomi gpt-image-2.
Factory floors, installation photos, and product shots whose English is a
logo or casing text are compressed only.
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
    run_duomi,
    size_for,
    unique_stem,
)
from page7_ja_images import SIZE_RATIOS, run_duomi_fit  # noqa: E402

UA = "Mozilla/5.0 (compatible; XindunJapaneseBot/1.0)"
PAGE_NUM = 28

NO_INV = (
    " Use Japanese characters for the translated overlay. Do not use Chinese characters. "
    "Do not write the katakana インバータ or インバーター. "
    "Do not leave the original English overlay. Do not add labels that are not already drawn. "
    "Do not add or remove objects, people or animals. Do not move products. Do not redesign."
)

KEEP = (
    " Do NOT change the xindun logo, Xindun GREEN POWER, GREENPOWER, ZAMDON, "
    "product casing text, model numbers, CE marks, ISO marks, display readings, or button labels. "
    "Keep wattage badges such as 1500W-7000W and 300W-1000W exactly. "
    "Do not translate Chinese characters printed inside photographs or the logo. "
    "Do not change words printed on the product such as ALL IN ONE SOLAR GENERATOR, "
    "MPPT Solar Charge Controller, XD65-12, or 12V-150Ah. "
    "Do not translate wall company names."
    + NO_INV
)

UPS = (
    "Split graphic: a white cabinet on the black left, a black cabinet on the red right, "
    "and a large VS in the center. Translate only the two label boxes. Keep two boxes. "
    "'UPS single phase' → '単相UPS'. "
    "'UPS three phase' → '三相UPS'. "
    "Keep VS. Keep the cabinets, the wheels, the diagonal stripes and the logo. "
    "Do not change ALL IN ONE SOLAR GENERATOR printed on the white cabinet."
    + KEEP
)

BATTERY_DIAGRAM = (
    "Dark blue diagram with two batteries on the left and a numbered list on the right. "
    "Translate only the white headline, the six numbered lines, and the two labels under the batteries. "
    "Keep the headline on two lines. "
    "'Difference between lithium ion battery' → 'リチウムイオン電池と'. "
    "'and lead acid battery' → '鉛蓄電池の違い'. "
    "Keep six numbered lines. "
    "'1)Service life,cost and efficiency' → '1）寿命、費用、効率'. "
    "'2)Safety' → '2）安全'. "
    "'3)Different energy densities' → '3）エネルギー密度の違い'. "
    "'4)Cycle life' → '4）サイクル寿命'. "
    "'5)Battery capacity' → '5）電池容量'. "
    "'6)Environmental protection' → '6）環境保護'. "
    "'LEAD ACID' → '鉛蓄電池'. "
    "'LITHIUM ION' → 'リチウムイオン'. "
    "Keep both batteries, the logos, and the text printed on the batteries."
    + KEEP
)

ESS_HOME = (
    "Living room with a power cabinet on the right. "
    "Translate only the three-line white headline. Keep three lines. "
    "'ESS Portable' → 'ESSポータブル'. "
    "'solar generator' → 'ソーラー発電機'. "
    "'for off-grid living' → 'オフグリッドの暮らしに'. "
    "Keep the blue badge 1500W-7000W exactly. "
    "Keep the sofa, the plants, the cabinet and the logo. "
    "Do not change ALL IN ONE SOLAR GENERATOR on the cabinet."
    + KEEP
)

ESS_CAMP = (
    "Camping scene with a white cabinet on the right. "
    "Translate only the three-line white headline. Keep three lines. "
    "'ESS Portable' → 'ESSポータブル'. "
    "'solar generator' → 'ソーラー発電機'. "
    "'off-grid' → 'オフグリッド'. "
    "Keep the blue badge 300W-1000W exactly. "
    "Keep the people, the tent, the fire, the lights, the cabinet and the logo. "
    "Do not change text printed on the cabinet."
    + KEEP
)

LEBANON = (
    "Four-photo collage with a green band across the middle. "
    "Translate only the words on the green band. Keep one line. "
    "'Hybrid Solar Inverter' → 'ハイブリッド電源'. "
    "'Lebanon for Varied Uses' → 'レバノンのさまざまな用途'. "
    "Keep the first phrase lighter or white and the second phrase yellow, as drawn. "
    "Keep the living room, the towers, the yellow cabinets, the factory aisle and the logo. "
    "Do not change text printed on the yellow cabinets."
    + KEEP
)

U = {
    "ups": "https://www.xindun-power.com/uploadfile/2023/03/29/202303291724252716.jpg",
    "factory_ups": "https://www.xindun-power.com/uploadfile/2023/03/29/202303291726007719.jpg",
    "battery_diagram": "https://www.xindun-power.com/uploadfile/2023/02/16/202302161356386983.jpg",
    "battery_lineup": "https://www.xindun-power.com/uploadfile/2023/02/16/202302161358441154.jpg",
    "ess_home": "https://www.xindun-power.com/uploadfile/2023/02/11/202302111559127364.jpg",
    "ess_camp": "https://www.xindun-power.com/uploadfile/2023/02/11/202302111601173337.jpg",
    "lebanon": "https://www.xindun-power.com/uploadfile/2023/04/15/202304151024367704.jpg",
    "rooftop": "https://www.xindun-power.com/uploadfile/2023/04/15/202304151026002002.jpg",
    "install": "https://www.xindun-power.com/uploadfile/2023/04/15/202304151028414576.jpg",
    "yemen": "https://www.xindun-power.com/uploadfile/2023/04/06/202304061553474771.jpg",
    "lab": "https://www.xindun-power.com/uploadfile/2023/04/06/202304061557224540.jpg",
    "factory_yemen": "https://www.xindun-power.com/uploadfile/2023/04/06/202304061638362038.jpg",
}

DUOMI_BY_URL = {
    U["ups"]: UPS,
    U["battery_diagram"]: BATTERY_DIAGRAM,
    U["ess_home"]: ESS_HOME,
    U["ess_camp"]: ESS_CAMP,
    U["lebanon"]: LEBANON,
}


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ja": alt, "title_ja": alt, "stem": alt}


IMAGE_SOURCES = [
    [
        _im(U["ups"], "単相UPSと三相UPS"),
        _im(U["ups"], "単相と三相のUPS"),
        _im(U["factory_ups"], "Xindunの三相工場と単相三相UPS"),
    ],
    [
        _im(U["battery_lineup"], "ソーラー用リチウムイオン電池とソーラー用鉛蓄電池の違い"),
        _im(U["battery_diagram"], "リチウムイオン電池と鉛蓄電池の違い"),
        _im(U["battery_lineup"], "リチウムイオン電池と鉛蓄電池"),
    ],
    [
        _im(U["ess_camp"], "オフグリッドの暮らしに最良のソーラー発電機"),
        _im(U["ess_home"], "家庭向けESSポータブルソーラー発電機"),
        _im(U["ess_camp"], "オフグリッドのソーラー発電機"),
    ],
    [
        _im(U["lebanon"], "さまざまな用途に向くレバノンのハイブリッドソーラーインバーター"),
        _im(U["lebanon"], "レバノンのハイブリッド電源のさまざまな用途"),
        _im(U["rooftop"], "Xindun Powerのハイブリッドソーラーシステム事例"),
        _im(U["install"], "Xindun Powerのハイブリッドソーラーシステム設置事例"),
    ],
    [
        _im(U["yemen"], "イエメン市場向けの中国の家庭用ソーラーインバーター"),
        _im(U["yemen"], "イエメンの家庭用ソーラーインバーター市場"),
        _im(U["lab"], "中国製ソーラーインバーターの研究開発と設計"),
        _im(U["factory_yemen"], "中国製ソーラーインバーターと家庭用インバーターの工場"),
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
    cache_stem = f"_cache_p28_{digest}"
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
