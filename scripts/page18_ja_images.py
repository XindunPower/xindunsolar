#!/usr/bin/env python3
"""Prepare page 18 Japanese images.

Duomi gpt-image-2 only for English marketing headlines and diagram labels.
Listing crops are the WordPress featured images. Product photos and the
Nigeria scene (no English marketing overlay) are compressed only.
Product casing text, logos and model marks stay unchanged.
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
PAGE_NUM = 18

NO_INV = (
    " Use Japanese characters for the translated overlay. Do not use Chinese characters. "
    "Do not write the katakana インバータ or インバーター. "
    "Do not leave the original English overlay. Do not add or remove objects. Do not redesign."
)

KEEP = (
    " Do NOT change the xindun logo, Xindun GREEN POWER, product casing text, "
    "model numbers, CE marks, ISO marks, display readings, button labels, "
    "or words printed on the product such as HYBRID SOLAR INVERTER, "
    "Low Frequency PV Inverter, Low Frequency Inverter, Pure Sine Wave, "
    "MPPT Solar Charge Controller, ENERGY STORAGE SYSTEM, or SOLAR Charge Controller. "
    "Do not move products, arrows, wires or icons."
    + NO_INV
)

HF_LF_BARS = (
    "Translate only the two headline bars. Keep the golden VS emblem between the bars exactly as drawn. "
    "Green bar: 'HIGH FREQUENCY INVERTER' → '高周波の電源'. "
    "Gold bar: 'LOW FREQUENCY INVERTER' → '低周波の電源'. "
    "Keep every inverter and the grey studio background. "
    + KEEP
)

HF_HYBRID = (
    "Translate only the white headline above the products. Keep it one line, white, and centered. "
    "'High Frequency Hybrid Inverter' → '高周波ハイブリッド電源'. "
    "The gold line on both inverter bodies must stay exactly 'HYBRID SOLAR INVERTER' in Latin letters. "
    "Keep both white units, the stone pedestals and the green wall. "
    + KEEP
)

MPPT_HEAD = (
    "Translate only the three-line white headline. Keep three lines and the black VS badge on the first line. "
    "Line 1: 'HIGH FREQUENCY INVERTER' → '高周波の電源'. "
    "Line 2: 'LOW FREQUENCY INVERTER' → '低周波の電源'. "
    "Line 3: 'BUILT IN MPPT' → '内蔵MPPT'. "
    "Keep the four units and the round pedestals. "
    "Do not change 'Low Frequency PV Inverter', 'HYBRID SOLAR INVERTER', "
    "or 'MPPT Solar Charge Controller' printed on the units. "
    + KEEP
)

PWM_HEAD = (
    "Translate only the two white headlines. "
    "'MPPT Solar Regulator' → 'MPPTソーラー制御器'. "
    "'PWM Solar Regulator' → 'PWMソーラー制御器'. "
    "Keep the yellow slash and the black-and-gold VS badge exactly as drawn. "
    "Keep the xindun logo and the words GREEN POWER. "
    "Do not change text printed on the product casings. Do not move products. "
    + KEEP
)

VOLT_HEAD = (
    "Translate only the English headline and the two red badges. "
    "Line 1, large white: 'LOW FREQUENCY' → '低周波'. "
    "Line 2, large red: 'HYBRID INVERTER' → 'ハイブリッド電源'. "
    "Upper red badge: '24VDC TO 120VAC INVERTER' → '24V直流から120V交流'. "
    "Lower red badge: '24VDC TO 110VAC INVERTER' → '24V直流から110V交流'. "
    "Keep the two-line headline, both red pills, the red arc, and the black background. "
    "Keep the xindun logo and the words GREEN POWER exactly. "
    "Do not change text printed on the three product casings. Do not move the three inverters. "
    + KEEP
)

DIAG_LF = (
    "This is a wiring diagram of a white low-frequency unit. Translate only the English diagram labels. "
    "'Solar Panels' → '太陽光パネル'. "
    "'Utility Grid' → '電力系統'. "
    "'OR' → 'または'. "
    "'Generator' → '発電機'. "
    "'Battery' → 'バッテリー'. "
    "'Laptop' → 'ノートパソコン'. "
    "'Printer' → 'プリンター'. "
    "'TV' → 'テレビ'. "
    "'Fans' → '扇風機'. "
    "'Light' → '照明'. "
    "Write または only once, between the power towers and the generator. "
    "Do not change 'Low Frequency PV Inverter' printed on the white unit. "
    "Keep arrows, icons and the white background. "
    + KEEP
)

DIAG_DF = (
    "This is a wiring diagram of a white low-frequency unit. Translate only the English diagram labels. "
    "'Solar Panels' → '太陽光パネル'. "
    "'AC Output' → '交流出力'. "
    "'Refrigerator' → '冷蔵庫'. "
    "'Fan heater' → '温風ヒーター'. "
    "'Air conditioner' → 'エアコン'. "
    "'Heater' → 'ヒーター'. "
    "'Percussion drill' → 'ハンマードリル'. "
    "'AC Input' → '交流入力'. "
    "'or' → 'または'. "
    "'Generator' → '発電機'. "
    "'Battery' → 'バッテリー'. "
    "Write または only once, between the power towers and the generator. "
    "Do not change 'Low Frequency PV Inverter' printed on the white unit. "
    "Keep arrows, icons and the white background. "
    + KEEP
)

DIAG_WF = (
    "This is a wiring diagram of a white low-frequency unit. Translate only the English diagram labels. "
    "'Solar Panels' → '太陽光パネル'. "
    "'AC Output' → '交流出力'. "
    "'Laptop' → 'ノートパソコン'. "
    "'Printer' → 'プリンター'. "
    "'TV' → 'テレビ'. "
    "'Fans' → '扇風機'. "
    "'Water pump' → '揚水ポンプ'. "
    "'AC Input' → '交流入力'. "
    "'or' → 'または'. "
    "'Generator' → '発電機'. "
    "'Battery' → 'バッテリー'. "
    "Write または only once, between the power towers and the generator. "
    "Do not change 'Low Frequency Inverter' or 'Pure Sine Wave' printed on the white unit. "
    "Keep arrows, icons and the white background. "
    + KEEP
)

DIAG_LS = (
    "This is a wiring diagram of a blue LS inverter. Translate only the English diagram labels. "
    "'SOLAR PANELS' → '太陽光パネル'. "
    "'AC INPUT' → '交流入力'. "
    "'Generator' → '発電機'. "
    "'AC OUTPUT' → '交流出力'. "
    "'LAPTOP' → 'ノートパソコン'. "
    "'LAMP' → '照明'. "
    "'PRINTER' → 'プリンター'. "
    "'TV' → 'テレビ'. "
    "'FAN' → '扇風機'. "
    "'Battery' → 'バッテリー'. "
    "Keep arrows, icons and the white background. "
    + KEEP
)

DIAG_WD = (
    "This is a wiring diagram of a yellow WD inverter. Translate only the English diagram labels. "
    "'Solar Panels' → '太陽光パネル'. "
    "'AC Output' → '交流出力'. "
    "'Laptop' → 'ノートパソコン'. "
    "'Printer' → 'プリンター'. "
    "'TV' → 'テレビ'. "
    "'Fans' → '扇風機'. "
    "'Water pump' → '揚水ポンプ'. "
    "'AC Input' → '交流入力'. "
    "'or' → 'または'. "
    "'Generator' → '発電機'. "
    "'Battery' → 'バッテリー'. "
    "Write または only once, between the power towers and the generator. "
    "Keep arrows, icons and the white background. "
    + KEEP
)

DUOMI_MAP: dict[tuple[int, int], str] = {
    (0, 0): "This is a wide product banner. " + HF_LF_BARS,
    (0, 1): "This is a studio banner with two white hybrid inverters on stone pedestals. " + HF_HYBRID,
    (1, 0): "This is a 4:3 crop of a studio banner with four inverters. " + MPPT_HEAD,
    (1, 1): "This is a wide studio banner with four inverters on round pedestals. " + MPPT_HEAD,
    (3, 0): "This is a black marketing banner of orange and white solar regulators. " + PWM_HEAD,
    (4, 0): "This is a dark marketing banner with three inverters on the right. " + VOLT_HEAD,
    (4, 1): DIAG_LF,
    (4, 2): DIAG_DF,
    (4, 3): DIAG_WF,
    (4, 4): DIAG_LS,
    (4, 5): DIAG_WD,
}


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ja": alt, "title_ja": alt, "stem": alt}


IMAGE_SOURCES: list[list[dict]] = [
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/28/20250428104831zFosif.jpg",
            "高周波インバーターと低周波インバーターの違い",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/30/20250430190547Sig1Ko.jpg",
            "高周波ハイブリッドインバーター",
        ),
    ],
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/27/20250427160420IcgPOs.jpg",
            "高周波と低周波のインバーターではMPPTのPV電圧はどちらか",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/27/202504271604474704.jpg",
            "高周波と低周波のPVインバーターと内蔵MPPT",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/25/202504251609283224.jpg",
            "HFPのPVインバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/27/202504271556532553.jpg",
            "HFP-CのMPPT付きインバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/25/202504251608565115.jpg",
            "LFの低周波PVインバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/27/202504271557577862.jpg",
            "LSのMPPT付きPVインバーター",
        ),
    ],
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/25/202504251729403rzChg.jpg",
            "ナイジェリアで販売する最適なソーラーパワーインバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/25/202504251728474711.jpg",
            "ナイジェリア向けの最適なソーラーパワーインバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/25/202504251605475197.jpg",
            "ナイジェリア向けの三相ソーラーインバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/25/202504251606458128.jpg",
            "ナイジェリア向けのオールインワンソーラー電源",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/25/202504251607372220.jpg",
            "ナイジェリアで販売するインバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/25/202504251608565115.jpg",
            "ナイジェリア向けのソーラーパワーインバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/25/202504251609283224.jpg",
            "ナイジェリア向けのハイブリッドソーラーインバーター",
        ),
    ],
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/19/20250419092007PxYuaS.jpg",
            "PWMとMPPTのソーラーレギュレーターの違い",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/18/202504181719461485.jpg",
            "Wonder1のMPPTソーラーレギュレーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/18/202504181720014942.jpg",
            "Wonder2のソーラーレギュレーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/18/202504181720193337.jpg",
            "KY1のPWMソーラーレギュレーター",
        ),
    ],
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/19/202504191456263173.jpg",
            "24V直流から120Vまたは110V交流のインバーターの選び方",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/19/202504191503471831.png",
            "LFの24V直流から110V交流インバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/19/202504191512076247.jpg",
            "DFの24V直流インバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/19/202504191506054728.png",
            "WFの120V交流インバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/19/202504191507024517.jpg",
            "LSの110V交流インバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/19/202504191507527479.jpg",
            "WDの24V直流から110V交流インバーター",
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
