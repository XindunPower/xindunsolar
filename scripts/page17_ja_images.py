#!/usr/bin/env python3
"""Prepare page 17 Japanese images.

Duomi gpt-image-2 only for English marketing headlines and diagram labels.
Listing crops are the WordPress featured images. Product photos, lifestyle
photos and the installation collage are compressed only.
Product casing text, logos and terminal silkscreen stay unchanged.
Outputs stay in output/duomi/ja/.
"""

from __future__ import annotations

import json
import sys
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
PAGE_NUM = 17

NO_INV = (
    " Use Japanese characters for the translated overlay. Do not use Chinese characters. "
    "Do not write the katakana インバータ or インバーター. "
    "Do not leave the original English overlay. Do not add or remove objects. Do not redesign."
)

KEEP = (
    " Do NOT change the xindun logo, Xindun GREEN POWER, product casing text, "
    "model numbers, CE marks, ISO marks, display readings, button labels, "
    "terminal marks N L, plus and minus marks, or Chinese characters on walls. "
    "Do not move products, arrows, wires or icons."
    + NO_INV
)

DUAL_HEAD = (
    "Translate only the two-line green outlined headline. Keep two lines and the green outline. "
    "Line 1: 'Where Are Dual Output' → '二系統出力の電源は'. "
    "Line 2: 'Solar Inverters Suitable?' → 'どこに向くか？'. "
    "Keep the circular collage: living room, wheat field, server room, factory floor, "
    "and the white hybrid unit in front. Do not change HYBRID SOLAR INVERTER on the casing."
    + KEEP
)

HOT_HEAD = (
    "Translate only the three-line white headline on the left. Keep three lines. "
    "Line 1: 'Hot Sale' → '売れ筋'. "
    "Line 2: 'Hybrid Solar' → 'ハイブリッド'. "
    "Line 3: 'Inverter' → 'ソーラー電源'. "
    "Keep both white units, the marble stands, the green wall and the plant."
    + KEEP
)

LARGE_HEAD = (
    "Translate only the two-line white headline on the green translucent bar. Keep two lines. "
    "Line 1: 'Large Off Grid' → '大型オフグリッド'. "
    "Line 2: 'Solar Power System' → 'ソーラー電源システム'. "
    "Keep the factory, black cabinet, battery rack, solar panels, cables and the orange unit. "
    "Do not change MPPT Solar Charge Controller printed on the orange unit."
    + KEEP
)

UPS_HEAD = (
    "Translate only the single green outlined headline. "
    "'UPS vs Inverter' → 'UPSと変換装置'. "
    "Keep the four products and the stone platform. "
    "Do not change ENERGY STORAGE SYSTEM or Low Frequency PV Inverter printed on the casings."
    + KEEP
)

DIAG_S = (
    "This is a white-background wiring diagram of one white hybrid unit. "
    "Translate only the English diagram labels. "
    "'On&Off Grid Hybrid Solar Inverter' → '系統連系・オフグリッド両用'. "
    "'Solar Panels' → '太陽光パネル'. "
    "'Batteries' → 'バッテリー'. "
    "'Power Grid' → '電力系統'. "
    "'Electric Meter' → '電力量計'. "
    "'AC Loads' → '交流負荷'. "
    "'Or' → 'または'. "
    "'Generator' → '発電機'. "
    "'Uninterrupted Power Supply(Main output)' → '無停電（主出力）'. "
    "'Uninterrupted Power Supply(Second output)' → '無停電（副出力）'. "
    "Write または only once, between the power tower and the generator. "
    "Do not change HYBRID SOLAR INVERTER or the xindun logo printed on the unit."
    + KEEP
)

DIAG_C = (
    "This is a wiring diagram of a white unit with a green ring. "
    "Translate only the English diagram labels. "
    "'On&Off Grid Hybrid Solar Inverter' → '系統連系・オフグリッド両用'. "
    "'Solar Panels' → '太陽光パネル'. "
    "'Batteries' → 'バッテリー'. "
    "'Power Grid' → '電力系統'. "
    "'Electric Meter' → '電力量計'. "
    "'AC Loads' → '交流負荷'. "
    "'or' → 'または'. "
    "'Generator' → '発電機'. "
    "'Uninterrupted Power Supply(Main Output)' → '無停電（主出力）'. "
    "'Uninterrupted Power Supply(Second Output)' → '無停電（副出力）'. "
    "Write または only once, between the power tower and the generator. "
    "Do not change text printed on the product, including LiFePO4 Lithium Battery."
    + KEEP
)

DIAG_E = (
    "This is a wiring diagram of a white unit with a green ring and a black lower panel. "
    "Translate only the English diagram labels, not the word INVERTER inside the green ring. "
    "'On&Off Grid Hybrid Solar Inverter' → '系統連系・オフグリッド両用'. "
    "'Solar Panels' → '太陽光パネル'. "
    "'Batteries' → 'バッテリー'. "
    "'Power Grid' → '電力系統'. "
    "'Electric Meter' → '電力量計'. "
    "'AC Loads' → '交流負荷'. "
    "'or' → 'または'. "
    "'Generator' → '発電機'. "
    "'Uninterrupted Power Supply(Main Output)' → '無停電（主出力）'. "
    "'Uninterrupted Power Supply(Second Output)' → '無停電（副出力）'. "
    "Write または only once, between the power tower and the generator. "
    "Do not change INVERTER on the green ring, LiFePO4 Lithium Battery, or the lower display."
    + KEEP
)

DUOMI_MAP: dict[tuple[int, int], str] = {
    (0, 0): "This is a 4:3 crop of a marketing banner. " + DUAL_HEAD,
    (0, 1): "This is a square marketing banner. " + DUAL_HEAD,
    (0, 3): DIAG_S,
    (0, 4): DIAG_C,
    (0, 5): DIAG_E,
    (1, 0): "This is a 3:2 crop of a studio banner. " + HOT_HEAD,
    (1, 1): "This is a wide studio banner. " + HOT_HEAD,
    (3, 0): "This is a 4:3 crop of a factory banner. " + LARGE_HEAD,
    (3, 1): "This is a wide factory banner. " + LARGE_HEAD,
    (4, 0): "This is a 4:3 studio banner. " + UPS_HEAD,
    (4, 1): "This is the same 4:3 studio banner used inside the article. " + UPS_HEAD,
}


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ja": alt, "title_ja": alt, "stem": alt}


IMAGE_SOURCES: list[list[dict]] = [
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/20250220153225toDrdy.jpg",
            "二系統出力のソーラーインバーターはどこに向くか",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/202502201525268839.jpg",
            "二系統出力ソーラーインバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/21/202502211109144813.jpg",
            "二系統出力インバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/202502201527344688.jpg",
            "HFP-S二系統出力インバーターの配線図",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/202502201629492750.jpg",
            "HFP-Cハイブリッドソーラーインバーターの二系統出力",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/202502201531002662.png",
            "HFP-E二系統出力ソーラーインバーターの配線",
        ),
    ],
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2025/05/05/20250505135839cwYSPU.jpg",
            "売れ筋のハイブリッドソーラーインバーター",
        ),
        _im(
            "https://www.xinduninverter.com/uploadfile/2025/04/30/202504301645036608.jpg",
            "人気のハイブリッドソーラーインバーター",
        ),
    ],
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2025/05/17/20250517164246Oo2LIQ.jpg",
            "ポータブルソーラー発電機が家庭のエネルギー自立を実現する方法",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/05/17/202505171639152797.jpg",
            "家庭用ポータブルソーラー発電機",
        ),
    ],
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2025/05/17/20250517165703pKCfXV.jpg",
            "大型オフグリッドソーラー電源システムとは",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/05/17/202505171654575983.jpg",
            "大型オフグリッドソーラー電源システム",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/05/17/202505171655554450.jpg",
            "大型オフグリッドソーラーシステムの設置例",
        ),
    ],
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/29/20250429112627h64puG.jpg",
            "UPSとインバーターの比較",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/29/20250429112627h64puG.jpg",
            "UPSとインバーターの比較",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/25/202504251609283224.jpg",
            "HFPのUPSとインバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/28/202504281609489599.jpg",
            "LFのインバーターとUPS",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/28/202504281610369777.jpg",
            "HDSXのインバーターとUPS",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/25/202504251606458128.jpg",
            "ESS-LiのインバーターとUPS",
        ),
    ],
]

IMAGE_LOG: list[dict] = []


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

    need_duomi = (article_idx, img_idx) in DUOMI_MAP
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
        size = size_for(*orig_wh)
        orig_ratio = orig_wh[0] / orig_wh[1] if orig_wh[1] else 1.0
        gap = abs(SIZE_RATIOS[size] - orig_ratio)
        runner = run_duomi_fit if gap > 0.105 else run_duomi
        print(
            f"[img] a{article_idx}_i{img_idx} size={size} gap={gap:.3f} runner={runner.__name__}",
            flush=True,
        )
        result = runner(
            im["src"],
            DUOMI_MAP[(article_idx, img_idx)],
            stem,
            size,
            orig_wh,
            local,
            attempts=3,
        )
        if result is None:
            raise RuntimeError(
                f"Duomi edit failed layout checks for a{article_idx}_i{img_idx}; "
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
        json.dumps(
            {"method": stored_method, "src": im["src"], "duomi_path": duomi_path},
            ensure_ascii=False,
        ),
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
        f"[img] a{article_idx}_i{img_idx} method={method} -> {final.name} "
        f"{final.stat().st_size}b {orig_wh}",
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
        for img_idx, _im in enumerate(images):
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
