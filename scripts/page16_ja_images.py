#!/usr/bin/env python3
"""Prepare page 16 Japanese images.

Duomi gpt-image-2 only for English marketing headlines and diagram labels.
Listing crops are the WordPress featured images. Product photos, installation
photos and the quality-inspection collage are compressed only.
Product casing text, logos and wall company names stay unchanged.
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
PAGE_NUM = 16

NO_INV = (
    " Use Japanese characters for the translated overlay. Do not use Chinese characters. "
    "Do not write the katakana インバータ or インバーター. "
    "Do not leave the original English overlay. Do not add or remove objects. Do not redesign."
)

KEEP = (
    " Do NOT change the xindun logo, Xindun GREEN POWER, product casing text, "
    "model numbers, CE marks, display readings, button labels FUNCTION UP DOWN ON OFF, "
    "terminal marks N L PE, plus and minus marks, or Chinese characters on walls. "
    "Do not move products, arrows, wires or icons."
    + NO_INV
)

HOME_HEAD = (
    "Translate only the two-line green outlined headline. Keep two lines. "
    "Line 1: 'How To Choose' → '家庭用ソーラー電源'. "
    "Line 2: 'Solar Inverter For Home?' → 'の選び方は？'. "
    "Keep the house, sunset, solar roof and the five products."
    + KEEP
)

PHASE_HEAD = (
    "Translate only the three-line headline and keep the green bar behind the middle line. "
    "Line 1: 'What Is A' → '三相の'. "
    "Line 2 on the green bar: 'Three Phase' → 'ソーラー電源'. "
    "Line 3: 'Solar Inverter ?' → 'とは何か？'. "
    "Keep the black cabinet, sky and solar panels."
    + KEEP
)

VOLT_HEAD = (
    "Translate only the three-line white headline on the left. Keep three lines. "
    "Line 1: 'How to prevent' → '電圧の上がりすぎ'. "
    "Line 2: 'battery voltage' → 'を防ぐには'. "
    "Line 3: 'from being too high?' → 'どうするか？'. "
    "Keep the wall battery, gel battery, rack and blue background. "
    "Do not change LiFePO4 text printed on the products."
    + KEEP
)

STOP_HEAD = (
    "Translate only the red headline and the four icon captions. "
    "'WHY INVERTER NOT WORKING?' → 'なぜ動かない？'. "
    "'Overload' → '過負荷'. "
    "'Dust' → 'ほこり'. "
    "'Insect' → '虫の侵入'. "
    "'Reverse connection' → '逆接続'. "
    "Keep the red panel, four icons, screwdriver, warning sign and the wall-mounted unit. "
    "Do not change Low Frequency PV Inverter printed on the casing."
    + KEEP
)

HFP_DIAG = (
    "This is a white-background wiring diagram of one white hybrid unit. "
    "Translate only the English diagram labels. "
    "'On&Off Grid Hybrid Solar Inverter' → '系統連系・オフグリッド両用'. "
    "'Solar Panels' → '太陽光パネル'. "
    "'Battery' → 'バッテリー'. "
    "'Power Grid' → '電力系統'. "
    "'Electric Meter' → '電力量計'. "
    "Both 'AC Loads' → '交流負荷'. "
    "'or' → 'または'. "
    "'Generator' → '発電機'. "
    "Do not change HYBRID SOLAR INVERTER or the xindun logo printed on the unit."
    + KEEP
)

HFPC_DIAG = (
    "This is a wiring diagram of a white unit with a green ring and two AC outputs. "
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
    "Write または only once, in the gap between the power tower and the generator. "
    "Write 発電機 only once, directly under the generator. Do not stack a second または. "
    "Do not change text printed on the product, including LiFePO4 Lithium Battery."
    + KEEP
)

LF_DIAG = (
    "This is a square wiring diagram of a white low-frequency unit. "
    "Translate only the English labels around the unit, not the gold text on the casing. "
    "'PV Input' → 'PV入力'. "
    "'AC Input' → '交流入力'. "
    "'or' → 'または'. "
    "'Generator' → '発電機'. "
    "'Lead Acid/Lithium Battery' → '鉛蓄電池／リチウム'. "
    "'Pure sine wave' → '純正弦波'. "
    "'Computer/TV' → 'パソコン／テレビ'. "
    "'High-power Appliances' → '大電力機器'. "
    "'Household Appliances' → '家庭用機器'. "
    "Do not change 'Low Frequency PV Inverter', FUNCTION, UP, DOWN, the display or the xindun logo."
    + KEEP
)

LS_DIAG = (
    "This is a near-square wiring diagram of a blue unit. Translate only the English diagram labels. "
    "'SOLAR PANELS' → '太陽光パネル'. "
    "'AC INPUT' → '交流入力'. "
    "'Generator' → '発電機'. "
    "'BATTERIES' → 'バッテリー'. "
    "'AC OUTPUT' → '交流出力'. "
    "'LAPTOP' → 'ノートPC'. "
    "'LAMP' → '照明'. "
    "'PRINTER' → 'プリンタ'. "
    "'TV' → 'テレビ'. "
    "'FAN' → '扇風機'. "
    "Do not change text on the blue product face or the battery cases."
    + KEEP
)

ESS_DIAG = (
    "This is a near-square wiring diagram of a white all-in-one unit. "
    "Translate only the English labels around the unit. "
    "'Solar Panel' → '太陽光パネル'. "
    "'AC Input' → '交流入力'. "
    "'or' → 'または'. "
    "'Generator' → '発電機'. "
    "'DC Output' → '直流出力'. "
    "'Lamp' → '照明'. "
    "'Mobile Phone' → '携帯電話'. "
    "'Wireless Earphone' → 'イヤホン'. "
    "'AC Output' → '交流出力'. "
    "'Laptop' → 'ノートPC'. "
    "'Refrigerator' → '冷蔵庫'. "
    "'Air-conditioning' → 'エアコン'. "
    "'Hair drier' → 'ドライヤー'. "
    "'Water dispenser' → 'ウォーターサーバ'. "
    "Do not change ENERGY STORAGE SYSTEM or LiFePO4 text on the casing."
    + KEEP
)

TERM_DIAG = (
    "This is a square wiring diagram of a blue unit seen from the terminal side. "
    "Translate only the English captions. "
    "'Solar Panels' → '太陽光パネル'. "
    "'DC Loads' → '直流負荷'. "
    "'AC Input' → '交流入力'. "
    "'AC Output' → '交流出力'. "
    "'Battery' → 'バッテリー'. "
    "'Power Grid' → '電力系統'. "
    "'or' → 'または'. "
    "'Generator' → '発電機'. "
    "'AC Loads' → '交流負荷'. "
    "Keep N, L, PE, plus and minus marks, and text on the product panel."
    + KEEP
)

CTRL_DIAG = (
    "This is a wiring diagram with panels, a tower, a generator, an orange controller, a battery and a white unit. "
    "Translate only the English captions. "
    "'Solar Panels' → '太陽光パネル'. "
    "'Power Grid' → '電力系統'. "
    "'or' → 'または'. "
    "'Generator' → '発電機'. "
    "'Solar Controller' → 'ソーラーコントローラ'. "
    "'Battery' → 'バッテリー'. "
    "'AC Loads' → '交流負荷'. "
    + KEEP
)

FOUR_DIAG = (
    "This is a wiring diagram of a white low-frequency unit with four solar panels and a battery. "
    "Translate only the English captions. "
    "'Solar Panels' → '太陽光パネル'. "
    "'AC Output' → '交流出力'. "
    "'Refrigerator' → '冷蔵庫'. "
    "'Fan heater' → 'ファンヒーター'. "
    "'Air conditioner' → 'エアコン'. "
    "'Heater' → '給湯器'. "
    "'Percussion drill' → 'ハンマードリル'. "
    "'AC Input' → '交流入力'. "
    "'or' → 'または'. "
    "'Generator' → '発電機'. "
    "'Battery' → 'バッテリー'. "
    "Do not change Low Frequency PV Inverter on the product."
    + KEEP
)

WHEEL_DIAG = (
    "This is a wiring diagram of a wheeled all-in-one solar generator. "
    "Translate only the surrounding captions. "
    "'DC LOADS' → '直流負荷'. "
    "'Refrigerator' → '冷蔵庫'. "
    "'Electromagnetic furnace' → '電磁調理器'. "
    "'Electric hammer' → '電動ハンマー'. "
    "'Air conditioner' → 'エアコン'. "
    "'AC LOADS' → '交流負荷'. "
    "'SOLAR PANELS' → '太陽光パネル'. "
    "'POWER GRID' → '電力系統'. "
    "'or' → 'または'. "
    "'GENERATOR' → '発電機'. "
    "Both '12V200Ah Battery' → '12V200Ahバッテリー'. Keep the numerals 12V200Ah. "
    "'BATTERIES' → 'バッテリー'. "
    "The caption 'INVERTER' under the cabinet → '変換装置'. "
    "Do not change ALL IN ONE SOLAR GENERATOR printed on the cabinet, or the letters N and L."
    + KEEP
)

FACTORY = (
    "This is a five-photo factory collage with green caption bars. "
    "Translate only those five English captions. "
    "'Reception' → '受付'. "
    "'Sample Room' → 'サンプル室'. "
    "'Office' → 'オフィス'. "
    "Both 'Workshop' captions → '作業場'. "
    "Do not change the Chinese company name on the reception wall or the xindun logo."
    + KEEP
)

DUOMI_MAP: dict[tuple[int, int], str] = {
    (0, 0): (
        "This is a 4:3 crop of a marketing photo: five inverters in front of a house "
        "with rooftop solar at sunset. " + HOME_HEAD
        + " The faint line on the tall white cabinet must remain ENERGY STORAGE SYSTEM. "
        "Do not replace that line with XINDUN POWER or any other words. "
        "Do not change digits on any display."
    ),
    (0, 1): (
        "This is a wide marketing photo: five inverters in front of a house "
        "with rooftop solar at sunset. " + HOME_HEAD
    ),
    (0, 2): HFP_DIAG,
    (0, 3): HFPC_DIAG,
    (0, 4): LF_DIAG,
    (0, 5): LS_DIAG,
    (0, 6): ESS_DIAG,
    (1, 0): (
        "This is a 3:2 crop of a banner: a black three-phase cabinet beside rooftop solar panels. "
        + PHASE_HEAD
    ),
    (1, 1): (
        "This is a wide banner: a black three-phase cabinet beside rooftop solar panels. " + PHASE_HEAD
    ),
    (2, 0): (
        "This is a 4:3 crop of a studio banner with a wall battery, a gel battery and a battery rack. "
        + VOLT_HEAD
    ),
    (2, 1): (
        "This is a wide studio banner with a wall battery, a gel battery and a battery rack. " + VOLT_HEAD
    ),
    (3, 0): (
        "This is a 4:3 crop of a banner split between a red headline panel and a wall-mounted inverter. "
        + STOP_HEAD
    ),
    (3, 1): (
        "This is a wide banner split between a red headline panel and a wall-mounted inverter. "
        + STOP_HEAD
    ),
    (4, 1): TERM_DIAG,
    (4, 3): CTRL_DIAG,
    (4, 5): LF_DIAG,
    (4, 7): FOUR_DIAG,
    (4, 9): ESS_DIAG,
    (4, 11): WHEEL_DIAG,
    (4, 13): HFP_DIAG,
    (4, 15): FACTORY,
}


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ja": alt, "title_ja": alt, "stem": alt}


IMAGE_SOURCES: list[list[dict]] = [
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2025/05/20/202505201727307178.jpg",
            "家庭用ソーラーインバーターの選び方",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/05/20/202505201727431491.jpg",
            "家庭用インバーターの選び方",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2024/12/16/202412161348304040.png",
            "家庭用ソーラーインバーターの選定",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/05/20/202505201734324427.png",
            "家庭用ハイブリッドソーラーインバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2024/12/16/202412161155415614.png",
            "家庭用ソーラーインバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2024/12/16/202412161201017261.png",
            "家庭用インバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2024/12/25/202412251102379323.png",
            "家庭向けインバーターの選び方",
        ),
    ],
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2025/05/27/20250527173056ZF40oi.jpg",
            "三相ソーラーインバーターとは",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/05/27/202505271728158953.jpg",
            "三相ソーラーインバーターとは何か",
        ),
    ],
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/27/20250427162617BbsmOZ.jpg",
            "バッテリー電圧が高くなりすぎないようにするには",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/27/202504271633315115.jpg",
            "インバーターとMPPTのバッテリー電圧",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/27/202504271628351642.jpg",
            "MPPTバッテリー",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/27/202504271641281907.jpg",
            "インバーターのバッテリー保護",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2025/04/27/202504271630584195.jpg",
            "ゲルバッテリーの電圧",
        ),
    ],
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2025/05/05/20250505141744p1y42N.jpg",
            "ソーラーパワーインバーターが動かない理由",
        ),
        _im(
            "https://www.xinduninverter.com/uploadfile/2025/04/30/202504301706025477.jpg",
            "ソーラーパワーインバーターが動かないのはなぜか",
        ),
    ],
    [
        _im(
            "https://www.xindun-power.com/uploadfile/2024/11/02/20241102141027YsBJvG.jpg",
            "最適なオフグリッド2kVAソーラーハイブリッドインバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2024/10/31/202410310954245812.jpg",
            "2kVA二出力ソーラーインバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2024/11/01/202411011622015367.jpg",
            "2kVAスプリットフェーズインバーターの設置",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2024/11/01/202411011624005684.png",
            "2kVAインバーターの安定給電",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2024/11/01/202411011728522856.jpg",
            "Xindunの2kVAソーラーハイブリッドインバーターの用途",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2024/08/28/202408281504199926.jpg",
            "2kVAインバーターが家庭の照明を守る",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2024/11/01/202411011631079516.jpg",
            "どの容量のソーラーインバーターを買うか",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2023/11/25/20231125171345fMB3JT.jpg",
            "移動車両向け2kVAインバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2024/11/01/202411011637587921.jpg",
            "家庭に設置した2kVAハイブリッドソーラーインバーター",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2024/10/31/202410310956586221.jpg",
            "2kVAインバーターへのバッテリーと負荷のつなぎ方",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2024/11/01/202411011646254552.jpg",
            "2kVAソーラーインバーターの設置場所",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2024/11/01/202411011658394281.jpg",
            "ソーラーインバーターの出力電圧は安定しているか",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2024/11/01/202411011700106747.jpg",
            "2kVAインバーターの機能",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2024/11/01/202411011553297878.jpg",
            "2kVAソーラーシステムの卸価格",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2024/11/01/202411011707482947.jpg",
            "ソーラーPVシステムの設計と設置",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2024/11/01/202411011715278472.jpg",
            "2kVAソーラーハイブリッドインバーターのブランドXindun Power",
        ),
        _im(
            "https://www.xindun-power.com/uploadfile/2024/11/04/202411040919122658.jpg",
            "ソーラーインバーターの品質検査",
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
