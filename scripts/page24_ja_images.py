#!/usr/bin/env python3
"""Prepare page 24 Japanese images.

Duomi gpt-image-2 only for English marketing headlines and diagram labels.
Product photos, factory floors, labs, showrooms and exhibition photos are
compressed only. Outputs stay in output/duomi/ja/.
A marketing edit that changes layout, products or aspect ratio is discarded
and retried from the original. It is never replaced by drawing text on the
original, and the untranslated original is not published.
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
    encode_jpeg,
    image_mean_diff,
    run_duomi,
    size_for,
    unique_stem,
)
from page7_ja_images import SIZE_RATIOS, run_duomi_fit  # noqa: E402

UA = "Mozilla/5.0 (compatible; XindunJapaneseBot/1.0)"
PAGE_NUM = 24

NO_INV = (
    " Use Japanese characters for the translated overlay. Do not use Chinese characters. "
    "Do not write the katakana インバータ or インバーター. "
    "Do not leave the original English overlay. Do not add labels that are not already drawn. "
    "Do not add or remove objects, people or animals. Do not move products. Do not redesign."
)

KEEP = (
    " Do NOT change the xindun logo, Xindun GREEN POWER, GREENPOWER, product casing text, "
    "model numbers, CE marks, display readings, button labels, or terminal letters N L PE. "
    "Keep cable sizes such as 4mm² and 25mm², email addresses, and the URL www.xindun-power.com. "
    "Do not change words printed on the product such as HYBRID SOLAR INVERTER, "
    "SOLAR POWER SYSTEM, SOLAR GENERATOR, or PV COMBINER BOX. "
    "Do not translate Chinese exhibition signs or wall company names."
    + NO_INV
)

IRAN_HERO = (
    "Marketing banner: inverters and batteries in front of a solar farm, with the Iranian flag in the headline. "
    "Translate only the white headline. Keep the two-line layout and the flag between the lines. "
    "'SOLAR ENERGY SYSTEM' → 'ソーラーエネルギーシステム'. "
    "'IN IRAN' → 'イラン'. "
    "Do not change the flag, the products, the solar farm or the sky."
    + KEEP
)

SYS3 = (
    "Wiring diagram of a blue wall unit seen from the front. Translate only the English diagram labels. "
    "'Solar Panels' → '太陽光パネル'. 'Solar Inverter' → 'ソーラー電源'. "
    "'Breaker' → '遮断器' wherever it appears. "
    "'12V200Ah Battery' → '12V200Ahバッテリー' wherever it appears. "
    "'Batteries' → 'バッテリー'. 'Power Grid' → '電力系統'. "
    "'Neutral Wire(N)' and 'Neutral Wire (N)' → '中性線(N)'. "
    "'Line Wire ( L )' and 'Line Wire (L)' → '電圧線(L)'. "
    "'Earth Wire' → 'アース線'. 'AC Load' → '交流負荷'. "
    "Keep 4mm² and 25mm². Do not change the screen or the terminals."
    + KEEP
)

SYS5 = (
    "Wiring diagram of a white unit seen from the rear. Translate only the English diagram labels. "
    "'Solar Panels' → '太陽光パネル'. 'Solar Inverter' → 'ソーラー電源'. "
    "'Breaker' → '遮断器'. 'Power Grid' → '電力系統'. "
    "'Line Wire ( L )' and 'Line Wire (L)' → '電圧線(L)'. "
    "'Neutral Wire(N)' and 'Neutral Wire (N)' → '中性線(N)'. "
    "'12V200Ah Battery' → '12V200Ahバッテリー' wherever it appears. "
    "'Batteries' → 'バッテリー'. 'AC Loads' → '交流負荷'. "
    + KEEP
)

SYS10 = (
    "Wiring diagram of a black three-phase cabinet. Translate only the English diagram labels. "
    "'3 Phase Inverter' → '三相の電源'. 'Batteries' → 'バッテリー'. "
    "'12V200Ah Battery' → '12V200Ahバッテリー' wherever it appears. "
    "'3 Phase Load' → '三相負荷'. "
    "'A Phase' → 'A相'. 'B Phase' → 'B相'. 'C Phase' → 'C相'. "
    "'Neutral Wire(N)' and 'Neutral Wire (N)' → '中性線(N)'. "
    "'Earth Wire(PE)' → 'アース線(PE)'. 'Breaker' → '遮断器'. 'Power Grid' → '電力系統'. "
    "Keep the single letters on the colored wires."
    + KEEP
)

ID_BANNER = (
    "Marketing banner: Indonesian flag, solar panels, and a pale blue text panel. "
    "Translate only the black headline. "
    "'Indonesia solar exhibition 2023' → 'インドネシア太陽光発電展示会2023'. "
    "'-Xindun China' → '―Xindun中国'. "
    "Keep Xindun as the company name. Keep www.xindun-power.com exactly. "
    "Keep the flag, panels and logo."
    + KEEP
)

HP = (
    "Left side is a product photo of a white unit. Right side is a wiring diagram. "
    "Translate only the English diagram labels on the right. "
    "'Batteries' → 'バッテリー'. 'Solar Panels' → '太陽光パネル'. "
    "'AC Input' → '交流入力'. 'AC Loads' → '交流負荷'. "
    "'Power Grid or Generator' → '電力系統または発電機'. "
    "Keep the letters PE. Do not change HYBRID SOLAR INVERTER or the left product."
    + KEEP
)

WD = (
    "Left side is a row of yellow units. Right side is a wiring diagram. "
    "Translate only the English diagram labels on the right. "
    "'Solar Panels' → '太陽光パネル'. 'AC Output' → '交流出力'. "
    "'Refrigerator' → '冷蔵庫'. 'Washing Machine' → '洗濯機'. "
    "'Air conditioner' → 'エアコン'. 'Heater' → '給湯器'. 'Water pump' → '給水ポンプ'. "
    "'AC Input' → '交流入力'. 'Generator' → '発電機'. 'Battery' → 'バッテリー'. "
    "Do not change text printed on the yellow units."
    + KEEP
)

DF = (
    "Left side is a product photo. Right side is a wiring diagram of a white-and-black unit. "
    "Translate only the English diagram labels. "
    "'PV Input' → 'PV入力'. 'AC Input' → '交流入力'. 'or' → 'または'. "
    "'Generator' → '発電機'. "
    "'Lead acid/Gel/Lithium Batteries/Custom Battery' → '鉛蓄電池／ゲル／リチウム／指定バッテリー'. "
    "'Computer/TV' → 'パソコン／テレビ'. 'Pure sine wave' → '純正弦波'. "
    "'High-power Appliances' → '大電力の機器'. 'Household Appliances' → '家庭用機器'. "
    "Do not change text printed on the product."
    + KEEP
)

HDSX = (
    "Left side is three black cabinets. Right side is an open-cabinet wiring diagram. "
    "Translate only the English diagram labels, not silkscreen on the terminal block. "
    "'SOLAR PANELS' → '太陽光パネル'. 'PV COMBINER' → 'PV接続箱'. "
    "'SOLAR CONTROLLER' → 'ソーラー制御器'. 'BATTERIES' → 'バッテリー'. "
    "If a battery reads '12V200Ah Battery', translate it to '12V200Ahバッテリー'. "
    "'INVERTER' above the cabinet → '電源'. "
    "'3-PHASE LOADS' → '三相負荷'. '1-PHASE LOADS' → '単相負荷'. "
    "'POWER GRID' → '電力系統'. 'BREAKER' → '遮断器'. "
    "'Earth Wire (GND)' → 'アース線(GND)'. "
    "'A Phase' → 'A相'. 'B Phase' → 'B相'. 'C Phase' → 'C相'. "
    "Keep the single letter N."
    + KEEP
)

HPPLUS = (
    "Left side is a white hybrid unit. Right side is a wiring diagram. "
    "Translate only the English diagram labels. "
    "'PV Input' → 'PV入力'. 'AC Input' → '交流入力'. 'Generator' → '発電機'. "
    "'Lead Acid/Lithium Batteries' → '鉛蓄電池／リチウムバッテリー'. "
    "'Computer/TV' → 'パソコン／テレビ'. 'Pure sine wave' → '純正弦波'. "
    "'High-power Appliances' → '大電力の機器'. 'Household Appliances' → '家庭用機器'. "
    "The line on the unit must stay 'HYBRID SOLAR INVERTER'."
    + KEEP
)

ZW_POTENTIAL = (
    "Marketing banner: a white unit over a solar farm and a teal headline panel. "
    "Translate only the white headline. Keep the three-line layout. "
    "'Potential of' → 'ジンバブエ市場の'. "
    "'Inverters in' → '電源が持つ'. "
    "'Zimbabwe market' → '可能性'. "
    "Keep sales@gdxindun.com and www.xindun-power.com exactly. "
    "Do not change text on the unit."
    + KEEP
)

ZW_HARARE = (
    "Marketing banner: a blue unit beside solar panels, with a white caption bar. "
    "Translate only the caption. "
    "'SOLAR INVERTERS HARARE' → 'ハラレのソーラー電源'. "
    "'THE KEY TO GREEN ENERGY' → 'グリーンエネルギーの鍵'. "
    "Do not change 'SOLAR POWER SYSTEM' printed on the blue unit."
    + KEEP
)

U = {
    "iran_hero": "https://www.xindun-power.com/uploadfile/2024/09/23/20240923134000x2on8b.jpg",
    "sys3": "https://www.xindun-power.com/uploadfile/2024/09/20/20240920170854eDKuwL.jpg",
    "sys5": "https://www.xindun-power.com/uploadfile/2024/09/20/20240920170909Q1oBd4.jpg",
    "sys10": "https://www.xindun-power.com/uploadfile/2024/09/20/20240920170924akwYo8.jpg",
    "price_hero": "https://www.xindun-power.com/uploadfile/2024/08/29/20240829150413YXPBvc.jpg",
    "price_kit": "https://www.xindun-power.com/uploadfile/2024/08/29/20240829150639imZUzk.jpg",
    "id_banner": "https://www.xindun-power.com/uploadfile/2023/03/17/202303171715527122.jpg",
    "id_booth": "https://www.xindun-power.com/uploadfile/2023/04/10/202304100915559642.jpg",
    "id_collage": "https://www.xindun-power.com/uploadfile/2023/04/10/202304100917018926.jpg",
    "zm_hero": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202151316xiRTye.jpg",
    "zm_line": "https://www.xindun-power.com/uploadfile/2023/12/02/2023120215142430cgwq.jpg",
    "zm_hp": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202164937qnu2rI.jpg",
    "zm_wd": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202164938A4bCkT.jpg",
    "zm_df": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202164939pR4ML8.jpg",
    "zm_hdsx": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202164939AjhOGq.jpg",
    "zm_plus": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202164940s6iOYL.jpg",
    "zm_room": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202151510faU7Rm.jpg",
    "zm_lab": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202151542IABJlj.jpg",
    "zw_hero": "https://www.xindun-power.com/uploadfile/2023/12/02/202312021356579LSlRW.jpg",
    "zw_potential": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202135749TDstRf.jpg",
    "zw_line": "https://www.xindun-power.com/uploadfile/2023/12/02/202312021359352HBb84.jpg",
    "zw_harare": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202140115jbaTZ9.jpg",
    "zw_hp": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202142114rU9wHt.jpg",
    "zw_plus": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202142124lnKJGg.jpg",
    "zw_lf": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202142132OL5ku6.jpg",
    "zw_df": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202142141zJB1th.jpg",
    "zw_ess": "https://www.xindun-power.com/uploadfile/2023/12/02/2023120214215289H4eC.jpg",
    "zw_factory": "https://www.xindun-power.com/uploadfile/2023/12/02/20231202140340i1gVGs.jpg",
    "zw_show": "https://www.xindun-power.com/uploadfile/2023/12/02/202312021403545H3O6B.jpg",
}

DUOMI_BY_URL = {
    U["iran_hero"]: IRAN_HERO,
    U["sys3"]: SYS3,
    U["sys5"]: SYS5,
    U["sys10"]: SYS10,
    U["id_banner"]: ID_BANNER,
    U["zm_hp"]: HP,
    U["zm_wd"]: WD,
    U["zm_df"]: DF,
    U["zm_hdsx"]: HDSX,
    U["zm_plus"]: HPPLUS,
    U["zw_potential"]: ZW_POTENTIAL,
    U["zw_harare"]: ZW_HARARE,
}


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ja": alt, "title_ja": alt, "stem": alt}


IMAGE_SOURCES = [
    [
        _im(U["iran_hero"], "イランのソーラーエネルギーシステム"),
        _im(U["sys3"], "イランで人気の3kWソーラーエネルギーシステム"),
        _im(U["sys5"], "イランで人気の5kWソーラーエネルギーシステム"),
        _im(U["sys10"], "イランで人気の10kWソーラーエネルギーシステム"),
    ],
    [
        _im(U["price_hero"], "ソーラーパネルとインバーターとバッテリーの価格"),
        _im(U["price_kit"], "10kWソーラーシステムのソーラーパネルとインバーターとバッテリーの価格"),
    ],
    [
        _im(U["id_booth"], "インドネシア太陽光発電展示会2023―Xindun中国"),
        _im(U["id_banner"], "インドネシア太陽光発電展示会2023―Xindun中国"),
        _im(U["id_booth"], "インドネシア太陽光発電展示会2023―Xindun中国"),
        _im(U["id_collage"], "インドネシア太陽光発電展示会2023―Xindun中国"),
    ],
    [
        _im(U["zm_hero"], "ザンビアのソーラーインバーター"),
        _im(U["zm_line"], "ザンビアで販売するインバーター"),
        _im(U["zm_hp"], "ザンビアで販売するHP PRO-Tインバーター"),
        _im(U["zm_wd"], "ザンビアで販売するWDインバーター"),
        _im(U["zm_df"], "ザンビアで販売するDFインバーター"),
        _im(U["zm_hdsx"], "ザンビアで販売するHDSX三相ソーラーインバーター"),
        _im(U["zm_plus"], "ザンビアで販売するHP PLUS+ソーラーインバーター"),
        _im(U["zm_room"], "ザンビアのインバーター"),
        _im(U["zm_lab"], "ザンビアのソーラーインバーター"),
    ],
    [
        _im(U["zw_hero"], "ジンバブエで販売するソーラーインバーター"),
        _im(U["zw_potential"], "ジンバブエのソーラーインバーター"),
        _im(U["zw_line"], "ジンバブエのソーラーインバーター"),
        _im(U["zw_harare"], "ジンバブエのインバーター"),
        _im(U["zw_hp"], "ジンバブエの5kVAインバーター HP PRO-T"),
        _im(U["zw_plus"], "ジンバブエの5kVAインバーター HP PLUS"),
        _im(U["zw_lf"], "ジンバブエの5kVAインバーター LF"),
        _im(U["zw_df"], "ジンバブエの5kVAインバーター DF"),
        _im(U["zw_ess"], "ジンバブエの5kVAインバーター ESS"),
        _im(U["zw_factory"], "ハラレで販売するソーラーインバーター"),
        _im(U["zw_show"], "ハラレで販売するXindunインバーター"),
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


def _accept_wide_try(cache_stem: str, orig_wh: tuple[int, int], orig_path: Path) -> Path | None:
    candidates = list(OUT.glob(f"{cache_stem}-try*.png")) + list(OUT.glob(f"{cache_stem}-try*.jpg"))
    best: Path | None = None
    best_diff = 999.0
    for raw in candidates:
        diff = image_mean_diff(orig_path, raw, orig_wh[0], orig_wh[1])
        print(f"[duomi] wide try {raw.name} diff={diff:.2f}", flush=True)
        if diff < best_diff:
            best, best_diff = raw, diff
    if best is None or best_diff > 42.0:
        return None
    cache = OUT / f"{cache_stem}.jpg"
    encode_jpeg(best, cache, orig_wh[0], orig_wh[1], 100)
    print(f"[duomi] accept wide-ratio {best.name} diff={best_diff:.2f} -> {orig_wh[0]}x{orig_wh[1]}", flush=True)
    return cache


def _edit(image_url: str, prompt: str, stem: str, orig_wh: tuple[int, int], orig_path: Path) -> Path | None:
    digest = hashlib.sha1(image_url.encode()).hexdigest()[:16]
    cache_stem = f"_cache_p24_{digest}"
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
        if result is None and gap > 0.2:
            # Duomi has no ratio within 0.2 of this original (the WD diagram is 600x227).
            # Keep a try whose pixels still match, and write it back to the original size.
            result = _accept_wide_try(cache_stem, orig_wh, orig_path)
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
