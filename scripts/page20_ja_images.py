#!/usr/bin/env python3
"""Prepare page 20 Japanese images.

2026-12-03: Duomi returned 余额不足 after the sailboat banners, the 380V set,
and the overload listing crop. Those finals were accepted locally and are not
in git (output/ is ignored). Do not publish, and do not advance progress_ja.json,
until every remaining marketing image passes the layout check.

Duomi gpt-image-2 only for English marketing headlines and diagram labels.
Product studio shots whose English is casing, logo or model text are compressed
only. The red corner ribbon that says New is a marketing overlay and is translated.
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
PAGE_NUM = 20

NO_INV = (
    " Use Japanese characters for the translated overlay. Do not use Chinese characters. "
    "Do not write the katakana インバータ or インバーター. "
    "Do not leave the original English overlay. Do not add or remove objects. Do not redesign."
)

KEEP = (
    " Do NOT change the xindun logo, Xindun GREEN POWER, product casing text, "
    "model numbers, CE marks, ISO marks, display readings, button labels, "
    "or words printed on the product such as HYBRID SOLAR INVERTER, "
    "Low Frequency PV Inverter, Pure Sine Wave, MPPT Solar Charge Controller, "
    "MPPT SOLAR CONTROLLER, PWM Solar Controller, Solar Charge Controller, "
    "SOLAR GENERATOR, or ENERGY STORAGE SYSTEM. "
    "Do not change terminal silkscreen such as SOLAR, BATTERY, DC LOAD, PE, MENU, SET. "
    "Do not move products, arrows, wires or icons."
    + NO_INV
)

SAIL_CROP = (
    "This is a 4:3 marketing crop: a sailboat on the left and a white-and-black unit "
    "on a white curve, with a green panel. Translate only the two-line white headline. "
    "Line 1: 'Sailboat' → 'ヨット用'. "
    "Line 2: 'Inverter' → '電源'. "
    "Keep two lines, white type, and the green panel. "
    + KEEP
)

SAIL_SQ = (
    "This is a square marketing banner: a sailboat on the left and a unit on a white curve, "
    "with a green panel. Translate only the three-line white headline. "
    "Line 1: 'What is' → '何か'. "
    "Line 2: 'Sailboat' → 'ヨットの'. "
    "Line 3: 'Inverter?' → '電源か？'. "
    "Keep three lines and the green panel. "
    + KEEP
)

V380 = (
    "This is a marketing banner of three white units in front of solar panels and a blue sky. "
    "Translate only the yellow headline. Keep it one yellow line. "
    "'Can Single Phase Inverter Output 380V AC?' → '単相の電源は380V交流を出せるか？'. "
    "Keep the xindun logo and GREEN POWER. "
    "Do NOT change 'HYBRID SOLAR INVERTER' on the units. "
    + KEEP
)

DIAG_LOADS = (
    "This image has a product photo on the left and a wiring diagram on the right. "
    "Translate only the English diagram labels on the right. "
    "'solar panel' → '太陽光パネル'. "
    "'mains' → '商用電源'. "
    "'OR' → 'または'. "
    "'Diesel/gasoline generator' → 'ディーゼル／ガソリン発電機'. "
    "If a caption says 'battery', translate it to 'バッテリー'. Do not add a caption that is not already there. "
    "'fridge' → '冷蔵庫'. "
    "'washing machine' → '洗濯機'. "
    "'air conditioner' → 'エアコン'. "
    "'water heater' → '給湯器'. "
    "'water pump' → '給水ポンプ'. "
    "Write または only once. "
    "Do NOT change 'HYBRID SOLAR INVERTER' printed on either white unit. "
    + KEEP
)

DIAG_3P = (
    "This is a wiring diagram of three units with a three-phase parallel output. "
    "Translate only the English overlay labels. "
    "Headline: 'Single phase inverter with three phase output in parallel' → '単相を並列して三相出力'. "
    "'battery' → 'バッテリー'. 'mains' → '商用電源'. 'loads' → '負荷'. "
    "Keep N, L1, L2, L3, plus and minus signs. "
    "Do NOT change 'HYBRID SOLAR INVERTER' on the units. "
    + KEEP
)

DIAG_EXPAND = (
    "This is a wiring diagram of three units paralleled to expand power. "
    "Translate only the English overlay labels. "
    "Headline: 'Single phase inverter with power expansion in parallel' → '単相を並列して出力を増やす'. "
    "'battery' → 'バッテリー'. 'mains' → '商用電源'. 'loads' → '負荷'. "
    "Keep N and L. Do NOT change 'HYBRID SOLAR INVERTER' on the units. "
    + KEEP
)

OVER = (
    "This is a marketing banner of two white units in front of solar panels. "
    "Translate only the two-line yellow headline. "
    "Line 1: 'Can The Inverter Be' → '電源は'. "
    "Line 2: 'Operated With Overload?' → '過負荷で動くか？'. "
    "Keep the translucent bar and the yellow type. Keep the xindun logo and GREEN POWER. "
    "Do NOT change 'HYBRID SOLAR INVERTER' on the units. "
    + KEEP
)

NEW_RIBBON = (
    "This is a studio photo of one white unit. "
    "The only marketing overlay is the red corner ribbon that says 'New'. "
    "Translate that single word to '新製品' and keep the red ribbon in the same corner. "
    "Do NOT change 'HYBRID SOLAR INVERTER', the xindun logo, GREEN POWER, CE or ISO. "
    + KEEP
)

PWM_HEAD = (
    "This is a marketing banner of many orange and white solar charge controllers. "
    "Translate only the two-line headline above the products. "
    "Line 1, green: 'PWM & MPPT' → 'PWMとMPPT'. "
    "Line 2, black: 'Solar Charge Controller' → 'ソーラー充電制御器'. "
    "Do NOT change text printed on the product casings, including MPPT, "
    "Solar Charge Controller, Solar controller, and PWM. "
    + KEEP
)

DIAG_PWM = (
    "This is a wiring diagram of a black PWM solar controller. "
    "Translate only the three captions under the icons. "
    "'SOLAR PANEL' → '太陽光パネル'. "
    "'BATTERY' → 'バッテリー'. "
    "'DC LOAD' → '直流負荷'. "
    "Do NOT change 'PWM Solar Controller' printed on the device, the SET button, or the display. "
    + KEEP
)

DIAG_AC = (
    "This is a diagram of a blue unit feeding three load groups. "
    "Translate only the English labels. "
    "'INVERTER' → '電源'. "
    "'AC LOAD' → '交流負荷'. "
    "'Household Electric Appliances' → '家庭用電気製品'. "
    "'Office Equipment' → '事務機器'. "
    "'Industrial Equipment' → '産業機器'. "
    + KEEP
)

DIAG_MPPT_INV = (
    "This is a wiring diagram of an MPPT controller with a blue unit on the right. "
    "Translate only the captions outside the product. "
    "'Solar Panels' → '太陽光パネル'. "
    "'Batteries' → 'バッテリー'. "
    "'DC Load' → '直流負荷'. "
    "'Inverter' → '電源'. "
    "On each battery icon, '12V200Ah Battery' → '12V200Ahバッテリー'. Keep 12V200Ah. "
    "Do NOT change text printed on the controller: MPPT SOLAR CONTROLLER, "
    "MPPT Solar Charge Controller, SOLAR, BATTERY, DC LOAD, TEMP SENSOR, RS485, "
    "MENU, SET, PE, or the display. "
    + KEEP
)

DIFF = (
    "This is a marketing banner of five units on grass under solar panels. "
    "Translate only the white headline inside the green rounded banner. Keep two lines. "
    "Line 1: 'What's The Difference Between' → '違いは何か'. "
    "Line 2: 'Solar Charge Controller And Inverter?' → '充電制御器と電源は？'. "
    "Keep the green pill shape. Do NOT change text on the product casings. "
    + KEEP
)

DIAG_MPPT = (
    "This is a wiring diagram under a white MPPT controller. There is no separate inverter caption. "
    "Translate only the captions outside the product. "
    "'Solar Panels' → '太陽光パネル'. "
    "'Batteries' → 'バッテリー'. "
    "'DC Load' → '直流負荷'. "
    "On each battery icon, '12V200Ah Battery' → '12V200Ahバッテリー'. Keep 12V200Ah. "
    "Do NOT change 'MPPT Solar Charge Controller' or the terminal words SOLAR, BATTERY, DC LOAD, PE. "
    + KEEP
)

DIAG_HFP = (
    "This is a system diagram around a white hybrid unit. "
    "Translate only the English diagram labels. "
    "'On&Off Grid Hybrid Solar Inverter' → '系統連系・オフグリッド両用'. "
    "'Solar Panels' → '太陽光パネル'. "
    "'Battery' → 'バッテリー'. "
    "'Electric Meter' → '電力量計'. "
    "'Power Grid' → '電力系統'. "
    "'or' → 'または'. "
    "'Generator' → '発電機'. "
    "Both 'AC Loads' labels → '交流負荷'. "
    "Write または only once. Write 交流負荷 twice, once at each existing label. "
    "Do NOT change 'HYBRID SOLAR INVERTER' on the white unit or text on the small battery unit. "
    + KEEP
)

DIAG_P1 = (
    "This is a parallel-wiring diagram of three units. "
    "Translate only the English labels. "
    "Headline: 'Parallel operation support single phase output' → '並列で単相出力'. "
    "'Unit 1' → '1号機'. 'Unit 2' → '2号機'. 'Unit 3' → '3号機'. "
    "'Battery' → 'バッテリー'. 'Utility Grid' → '電力系統'. 'Loads' → '負荷'. "
    "Keep N and L. Do NOT change text on the casings. "
    + KEEP
)

DIAG_P3 = (
    "This is a parallel-wiring diagram of nine units in three phases. "
    "Translate only the English labels. "
    "Headline: 'Parallel operation support three phase output' → '並列で三相出力'. "
    "Keep P1, P2 and P3 as they are. "
    "'Battery' → 'バッテリー'. 'Utility Grid' → '電力系統'. 'Loads' → '負荷'. "
    "Keep N, L1, L2 and L3. Do NOT change text on the casings. "
    + KEEP
)

DIAG_LS = (
    "This is a wiring diagram of a blue unit. "
    "Translate only the English diagram labels. "
    "'SOLAR PANELS' → '太陽光パネル'. "
    "'AC INPUT' → '交流入力'. "
    "'Generator' → '発電機'. "
    "'AC OUTPUT' → '交流出力'. "
    "'LAPTOP' → 'ノートPC'. 'LAMP' → '照明'. 'PRINTER' → 'プリンタ'. "
    "'TV' → 'テレビ'. 'FAN' → '扇風機'. "
    "'BATTERIES' → 'バッテリー'. "
    "Do NOT change text printed on the blue unit. "
    + KEEP
)

DIAG_WF = (
    "This is a wiring diagram of a white low-frequency unit. "
    "Translate only the English diagram labels. "
    "'Solar Panels' → '太陽光パネル'. "
    "'AC Input' → '交流入力'. 'or' → 'または'. "
    "'Generator' → '発電機'. "
    "'AC Output' → '交流出力'. "
    "'Laptop' → 'ノートPC'. 'Printer' → 'プリンタ'. 'TV' → 'テレビ'. "
    "'Fans' → '扇風機'. 'Water pump' → '給水ポンプ'. "
    "'Battery' → 'バッテリー'. "
    "Write または only once. "
    "Do NOT change 'Low Frequency Inverter' or 'Pure Sine Wave' printed on the white unit. "
    + KEEP
)

DUOMI_MAP: dict[tuple[int, int], str] = {
    (0, 0): SAIL_CROP,
    (0, 1): SAIL_SQ,
    (1, 0): V380,
    (1, 1): V380,
    (1, 2): DIAG_LOADS,
    (1, 3): DIAG_3P,
    (1, 4): DIAG_EXPAND,
    (2, 0): OVER,
    (2, 1): OVER,
    (2, 2): NEW_RIBBON,
    (2, 3): NEW_RIBBON,
    (3, 0): PWM_HEAD,
    (3, 1): PWM_HEAD,
    (3, 2): DIAG_PWM,
    (3, 3): DIAG_AC,
    (3, 4): DIAG_MPPT_INV,
    (3, 5): DIAG_MPPT_INV,
    (4, 0): DIFF,
    (4, 1): DIFF,
    (4, 2): DIAG_MPPT,
    (4, 3): DIAG_HFP,
    (4, 4): DIAG_P1,
    (4, 5): DIAG_P3,
    (4, 6): DIAG_LS,
    (4, 7): DIAG_WF,
}


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ja": alt, "title_ja": alt, "stem": alt}


IMAGE_SOURCES: list[list[dict]] = [
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/20250220140645A2Kmfi.jpg",
            "ヨット用の電源",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/202502201407132217.jpg",
            "ヨットの電源とは何か",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/21/202502211406445760.jpg",
            "DFシリーズのヨット用ソーラーインバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/21/202502211400109163.jpg",
            "ESSシリーズのヨット用インバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/21/202502211355045562.jpg",
            "ESS-Liシリーズのヨット用インバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/21/202502211400321862.jpg",
            "GP-Cシリーズのヨット用インバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/21/202502211401448412.jpg",
            "WDシリーズのヨット用インバーター",
        ),
    ],
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/20250220145402Tr8AIi.jpg",
            "単相の電源は380V交流を出せるか",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/202502201441287335.jpg",
            "380Vのソーラーインバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/202502201442206592.jpg",
            "単相ソーラーインバーターの負荷配線",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/202502201703528517.png",
            "単相を並列して三相出力",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/202502201701056468.jpg",
            "単相を並列して出力を増やす",
        ),
    ],
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/20250220150231xStX8w.jpg",
            "電源は過負荷で動くか",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/202502201503382289.jpg",
            "インバーターの過負荷運転",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/202502201506263090.jpg",
            "HFPハイブリッドインバーターの新製品",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/202502201505107818.jpg",
            "HP PLUS+の新製品",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/202502201646229701.jpg",
            "LF低周波インバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/20/202502201646361956.jpg",
            "HDSX三相インバーター",
        ),
    ],
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/13/20250213171114Sz8upr.jpg",
            "PWMとMPPTのソーラー充電制御器",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/13/202502131711445211.jpg",
            "インバーター向けバッテリー充電制御器",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/13/202502131713281425.jpg",
            "KY1シリーズPWM制御器の配線",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/13/202502131714067401.jpg",
            "交流負荷への給電",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/13/202502131716331967.jpg",
            "Wonder1シリーズMPPT制御器の配線",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/02/13/202502131717295641.jpg",
            "Wonder2シリーズMPPT制御器の配線",
        ),
    ],
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2025/01/20/20250120144429omHfsk.jpg",
            "充電制御器と電源の違い",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/01/20/202501201445547101.jpg",
            "ソーラーパネル充電コントローラとインバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/01/20/202501201447162694.jpg",
            "Wonder2ソーラー充電コントローラの配線",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2024/11/01/202411011553297878.jpg",
            "HFPハイブリッドソーラーインバーターの系統図",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2024/09/29/202409291439493192.jpg",
            "並列で単相出力",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2024/09/29/202409291440508234.jpg",
            "並列で三相出力",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/01/20/202501201454429424.jpg",
            "LSオフグリッド純正弦波ソーラーインバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2024/10/31/202410311109218818.jpg",
            "WF純正弦波インバーターと充電コントローラ",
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
