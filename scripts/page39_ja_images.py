#!/usr/bin/env python3
"""Prepare page 39 Japanese images.

Marketing headlines and diagram labels go through Duomi gpt-image-2.
The product lineup and the factory floor have no English marketing overlay,
so they are compressed only.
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
PAGE_NUM = 39

NO_INV = (
    " Use Japanese characters for the translated overlay. Do not use Chinese characters "
    "for the new overlay. Do not write the katakana インバータ or インバーター. "
    "Do not leave the original English overlay. Do not add labels that are not already drawn. "
    "Do not add or remove objects, people, or animals. Do not move products. Do not redesign."
)

KEEP = (
    " Do NOT change the xindun logo, Xindun GREEN POWER, GREENPOWER, "
    "product casing text, model numbers, CE marks, displays, port silkscreen, "
    "or the URLs www.xindun-power.com, https://www.xindun-power.com/, and xindun-power.com. "
    "Do not translate Chinese characters on the building, the reception wall, or exhibition signs. "
    "Do not change words printed on the product such as ALL IN ONE SOLAR GENERATOR, "
    "SOLAR GENERATOR, HYBRID SOLAR INVERTER, SOLAR INVERTER, PURE SINE WAVE INVERTER, "
    "PV COMBINER BOX, STORAGE Power Inverter, Low Frequency Inverter, Pure Sine Wave, "
    "MPPT Solar Charge Controller, MPPT, BATTERY, OUTPUT, DC/AC, DC, AC, or DC-AC. "
    "Keep VS, certificate document text, and every watt, volt, and ampere number exactly."
    + NO_INV
)


def _im(src: str, alt: str) -> dict:
    stem = re.sub(r'[\\/:*?"<>|？]', "", alt)
    return {"src": src, "alt_ja": alt, "title_ja": alt, "stem": stem}


A0 = [
    "https://www.xindun-power.com/uploadfile/2023/02/28/202302280948074717.jpg",
    "https://www.xindun-power.com/uploadfile/2023/02/28/202302280950221280.jpg",
]
A1 = [
    "https://www.xindun-power.com/uploadfile/2023/03/03/202303031454074515.jpg",
    "https://www.xindun-power.com/uploadfile/2023/03/03/202303031456469473.jpg",
]
A2 = [
    "https://www.xindun-power.com/uploadfile/2023/03/04/202303041145068240.jpg",
    "https://www.xindun-power.com/uploadfile/2023/03/04/202303041146284813.jpg",
]
A3 = [
    "https://www.xindun-power.com/uploadfile/upload/2022-01/08/HowtochooseDCtoACinvertermanufacturer.jpg",
    "https://www.xindun-power.com/uploadfile/upload/2022-01/08/dctoacinvertermanufacturer.jpg",
]
A4 = [
    "https://www.xindun-power.com/uploadfile/2023/02/04/202302041049248230.jpg",
    "https://www.xindun-power.com/uploadfile/2023/02/04/20230204104618T4hs78.jpg",
]

# Listing crops used as featured images.
F0 = A0[0]
F1 = A1[0]
F2 = A2[0]
F3 = A3[0]
F4 = A4[1]

DUOMI_BY_URL = {
    A0[0]: (
        "Factory collage on the left and a circular five-part advantage diagram on the right, "
        "with a solar-panel house icon in the center. "
        "Translate only the English overlay text. Keep XINDUN unchanged. "
        "'The advantages of XINDUN' → 'XINDUNの利点'. "
        "'Power Solar Inverter Factory' → 'ソーラー電源工場'. "
        "'Warranty' → '保証'. "
        "'Service and support' → 'サービスとサポート'. "
        "'Durability' → '耐久性'. "
        "'Characteristics' → '特性'. "
        "'Factory price' → '工場価格'. "
        "Keep the factory photos, workers, products, five colored segments, icons, solar-panel house, "
        "and the xindun logo. Do not change text printed on product casings."
        + KEEP
    ),
    A0[1]: (
        "Orange marketing banner with a yellow sunburst on the right and solar panels along the bottom. "
        "Translate only the three-line white headline, keeping the line breaks. Keep XINDUN unchanged. "
        "'Contact XINDUN Factory' → 'XINDUN工場へご連絡を'. "
        "'for high-quality' → '高品質な'. "
        "'solar solutions' → 'ソーラーソリューション'. "
        "Keep the sunburst, solar panels, orange background, and the xindun logo."
        + KEEP
    ),
    A1[0]: (
        "Marketing banner with solar panels and a light-bulb graphic on the left and MPPT products on the right. "
        "Translate only the four-line white headline, keeping the line breaks. Keep MPPT unchanged. "
        "'WHAT IS' → 'とは何か'. "
        "'MPPT IN' → 'MPPTの'. "
        "'SOLAR' → 'ソーラー'. "
        "'INVERTER' → '電源'. "
        "Keep the solar panels, light bulb, geometric shapes, all products, and the xindun logo. "
        "Do not change text printed on the casings, including MPPT Solar Charge Controller, "
        "displays, and model markings."
        + KEEP
    ),
    A1[1]: (
        "Factory photo of a production line with yellow MPPT units, workers, and a small inset photo "
        "of stacked products. Translate only the two-line dark-blue overlay headline. Keep XINDUN and MPPT unchanged. "
        "'XINDUN Power-professional' → 'XINDUN Power 専門'. "
        "'manufacturer of MPPT solar inverter' → 'MPPTソーラー電源メーカー'. "
        "Keep the workers, products, factory floor, inset photo, and the xindun logo. "
        "Do not change text printed on the casings."
        + KEEP
    ),
    A2[0]: (
        "Marketing banner with a green left panel and a white hexagon on the right containing a rising arrow, "
        "a sun, and solar panels. Translate only the four-line red headline, keeping the line breaks. "
        "'Which brand' → 'どのブランドが'. "
        "'is best for' → '最適か'. "
        "'solar inverter?' → 'ソーラー電源は？'. "
        "Keep the hexagon, arrow, sun, solar-panel icon, green shapes, the xindun logo, "
        "and the red URL www.xindun-power.com."
        + KEEP
    ),
    A2[1]: (
        "Collage of factory photos on top, five inverter products in the middle, and five framed certificates "
        "along the bottom. Translate only the English overlay headlines and the five caption labels. "
        "Keep XINDUN unchanged. "
        "'keep power on' → '電力を維持'. "
        "'XINDUN Power' → 'XINDUN Power'. "
        "'solar inverter' → 'ソーラー電源'. "
        "'manufacturer' → 'メーカー'. "
        "'Business license' → '営業許可証'. "
        "'ISO certificate' → 'ISO認証'. "
        "'CE certificate' → 'CE認証'. "
        "'TUV certificate' → 'TUV認証'. "
        "'Test report' → '試験報告書'. "
        "Keep the factory photos, workers, products, certificate frames, and the xindun logo. "
        "Do not change text printed on the casings or the text inside the certificate documents."
        + KEEP
    ),
    A4[0]: (
        "Stand-alone PV system diagram on a white background. Translate only these English overlay labels. "
        "Keep DC and AC unchanged. "
        "'Stand Alone Pv System' → '独立型PVシステム'. "
        "'Solar Irradiation' → '日射'. "
        "'Solar PV Panels' → '太陽光PVパネル'. "
        "'Battery Storage' → '蓄電池'. "
        "'Solar off-grid inverter' → '独立型ソーラー電源'. "
        "'Distribution Box' → '分電盤'. "
        "'Cross Energy Meter' → 'クロスエネルギーメーター'. "
        "'AC Load' → '交流負荷'. "
        "Keep the sun, panels, battery, inverter drawing, distribution box, meter, house, arrows, "
        "and the xindun logo. Do not change DC or AC marks, or text printed on the inverter drawing."
        + KEEP
    ),
    A4[1]: (
        "Comparison diagram of an on-grid solar system on the left and an off-grid solar system on the right. "
        "Translate only these English overlay labels. Keep VS unchanged. "
        "'ON-GRID SOLAR SYSTEM' → '系統連系ソーラーシステム'. "
        "'OFF-GRID SOLAR SYSTEM' → 'オフグリッドソーラーシステム'. "
        "'Utility Grid' → '電力系統'. "
        "'Net Meter' → 'ネットメーター'. "
        "'Home' → '住宅'. "
        "'Solar Panel' → 'ソーラーパネル'. "
        "'Inverter' → '電源装置'. "
        "'Battery Bank' → 'バッテリーバンク'. "
        "Keep both houses, the utility pole, meters, sun, solar panel, both inverter drawings, "
        "battery bank, arrows, blue header bars, and the xindun logo. "
        "Do not change VS or text printed on the inverter drawings."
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
            "なぜ多くの業者がこのソーラーインバーター工場を選ぶのか",
            "XINDUNソーラーインバーター工場",
            "XINDUNソーラーインバーター工場",
        ],
    ),
    _body(
        [F1, *A1],
        [
            "ソーラーインバーターにおけるMPPTの機能は何か",
            "MPPTソーラーインバーターとは",
            "ソーラーインバーターにおけるMPPTとは",
        ],
    ),
    _body(
        [F2, *A2],
        [
            "ソーラーインバーターに最適なブランドはどれか",
            "ソーラーインバーターに最適なブランド",
            "ソーラーインバーターに最適なブランド",
        ],
    ),
    _body(
        [F3, *A3],
        [
            "DC-ACインバーターメーカーの選び方",
            "DC-ACインバーターメーカーの選び方",
            "DC-ACインバーターメーカー",
        ],
    ),
    _body(
        [F4, *A4],
        [
            "独立型と系統連系PVシステムの違い",
            "独立型PVシステム",
            "独立型と系統連系PVシステムの違い",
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
    cache_stem = f"_cache_p39_{digest}"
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
