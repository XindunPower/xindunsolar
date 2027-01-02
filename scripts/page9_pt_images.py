#!/usr/bin/env python3
"""Prepare page 9 Portuguese images.

Duomi gpt-image-2 only for English marketing/diagram overlays.
Product photos are compressed and renamed only.
Outputs stay in output/duomi/pt/ so they do not collide with other language tasks.
Marketing edits that fail layout checks are discarded and retried.
They are not replaced by drawing text onto the original.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import requests
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))

from io import BytesIO

from page1_pt_images import (  # noqa: E402
    OUT,
    UA,
    assert_pt_progress_current,
    compress_only,
    encode_jpeg,
    image_mean_diff,
    run_duomi,
    size_for,
    slugify,
    unique_stem,
)

PAGE_NUM = 9

DIAGRAM_KEEP = (
    "Keep every inverter drawing, battery icon, house, tower, wire color, arrow, connector, "
    "P1/P2/P3 labels, L1/L2/L3/N labels, PV terminal labels (PV1+/PV1-/PV2+/PV2-), "
    "and white background unchanged. Do not redesign the wiring diagram."
)

PARALLEL_KEEP = (
    "Keep every inverter, battery, solar panel, tower, house, appliance, arrow, "
    "L1/L2/L3/N labels, 380V mark, sky, solar farm, and rounded panel unchanged. "
    "Do NOT change product casing text (HYBRID SOLAR INVERTER, LiFePO4 Lithium Battery), "
    "the xindun logo, CE/ISO marks, or LCD readings. Do not redesign."
)

DUOMI_MAP: dict[tuple[int, int], str] = {
    (0, 0): (
        "This is a marketing banner of a white battery and a white hybrid inverter in front of a large clock. "
        "Translate only the two-line English overlay headline to Portuguese, keeping the line break: "
        "'Does The Scheduled Charge And Discharge Function' → "
        "'A função de carga e descarga programadas'; "
        "'of Off Grid Hybrid Inverter Affect Battery Life?' → "
        "'do inversor híbrido off-grid afeta a vida útil da bateria?'. "
        "Keep the clock, alarm-clock icon, gear icon, battery, inverter, and blue background. "
        "Do NOT change product casing text (LiFePO4 Lithium Battery, HYBRID SOLAR INVERTER), "
        "the xindun logo, CE/ISO marks, or LCD readings. Do not redesign."
    ),
    (1, 0): (
        "This is a marketing banner of a white hybrid inverter, an orange alarm clock, and a white lithium battery. "
        "Translate only the two-line English overlay headline to Portuguese, keeping the orange highlight: "
        "'Can The Off Grid Hybrid Inverter Be Set To' → "
        "'O inversor híbrido off-grid pode ser configurado para'; "
        "'Timed Charging And Discharging?' → 'carga e descarga temporizadas?'. "
        "Keep both products, the clock, the two white arrows, and the black background. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER, LiFePO4 Lithium Battery), "
        "the xindun logo, CE/ISO marks, or LCD readings. Do not redesign."
    ),
    (2, 0): (
        "This is a marketing banner of a white hybrid inverter and a white lithium battery with BMS between them. "
        "Translate only the three-line English overlay headline to Portuguese, keeping the line breaks: "
        "'What Are The Function of The Communication' → "
        "'Quais são as funções da ligação de comunicação'; "
        "'Connection Between Inverter And' → 'entre o inversor e o'; "
        "'Lithium Battery BMS?' → 'BMS da bateria de lítio?'. "
        "Keep the large BMS letters, the dashed double arrow, both products, and the blue background. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER, LiFePO4 Lithium Battery), "
        "the xindun logo, CE/ISO marks, or LCD readings. Do not redesign."
    ),
    (3, 0): (
        "This is a marketing diagram of three hybrid inverters in three-phase parallel with solar panels, "
        "power grid, AC loads, and a battery. Translate only these English overlay labels to Portuguese: "
        "'Can Single Phase Hybrid Inverter' → 'O inversor híbrido monofásico pode'; "
        "'Output Three Phase AC Power?' → 'fornecer energia CA trifásica?'; "
        "'Three phase parallel operation' → 'Funcionamento em paralelo trifásico'; "
        "'Solar Panels' → 'Painéis solares'; "
        "'Power Grid' → 'Rede elétrica'; "
        "'Battery' → 'Bateria'; "
        "'AC Loads' → 'Cargas CA'. "
        + PARALLEL_KEEP
    ),
    (3, 1): (
        "This is a three-phase parallel wiring diagram of three inverters labeled P1 P2 P3. "
        "Translate only these English diagram labels to Portuguese: "
        "'Battery' → 'Bateria'; 'Utility Grid' → 'Rede elétrica'; "
        "'Loads' → 'Cargas'; 'PV array' → 'Conjunto FV'. "
        + DIAGRAM_KEEP
    ),
    (3, 2): (
        "This is a three-phase parallel wiring diagram of four inverters. "
        "Translate only these English diagram labels to Portuguese: "
        "'Battery' → 'Bateria'; 'Utility Grid' → 'Rede elétrica'; "
        "'Loads' → 'Cargas'; 'PV array' → 'Conjunto FV'. "
        + DIAGRAM_KEEP
    ),
    (3, 3): (
        "This is a three-phase parallel wiring diagram of five inverters in a 2+2+1 layout. "
        "Translate only these English diagram labels to Portuguese: "
        "'Battery' → 'Bateria'; 'Utility Grid' → 'Rede elétrica'; "
        "'Loads' → 'Cargas'; 'PV array' → 'Conjunto FV'. "
        + DIAGRAM_KEEP
    ),
    (3, 4): (
        "This is a three-phase parallel wiring diagram of five inverters in a 3+1+1 layout. "
        "Translate only these English diagram labels to Portuguese: "
        "'Battery' → 'Bateria'; 'Utility Grid' → 'Rede elétrica'; "
        "'Loads' → 'Cargas'; 'PV array' → 'Conjunto FV'. "
        + DIAGRAM_KEEP
    ),
    (3, 5): (
        "This is a three-phase parallel wiring diagram of six inverters in a 2+2+2 layout. "
        "Translate only these English diagram labels to Portuguese: "
        "'Battery' → 'Bateria'; 'Utility Grid' → 'Rede elétrica'; "
        "'Loads' → 'Cargas'; 'PV array' → 'Conjunto FV'. "
        + DIAGRAM_KEEP
    ),
    (3, 6): (
        "This is a three-phase parallel wiring diagram of six inverters in a 3+2+1 layout. "
        "Translate only these English diagram labels to Portuguese: "
        "'Battery' → 'Bateria'; 'Utility Grid' → 'Rede elétrica'; "
        "'Loads' → 'Cargas'; 'PV array' → 'Conjunto FV'. "
        + DIAGRAM_KEEP
    ),
    (3, 7): (
        "This is a three-phase parallel wiring diagram of six inverters in a 4+1+1 layout. "
        "Translate only these English diagram labels to Portuguese: "
        "'Battery' → 'Bateria'; 'Utility Grid' → 'Rede elétrica'; "
        "'Loads' → 'Cargas'; 'PV array' → 'Conjunto FV'. "
        + DIAGRAM_KEEP
    ),
    (4, 0): (
        "This is a marketing diagram of three hybrid inverters in parallel with solar panels, "
        "power grid, AC loads, and a battery. Translate only these English overlay labels to Portuguese: "
        "'Can Hybrid Inverter' → 'O inversor híbrido pode'; "
        "'Support Parallel Operation?' → 'funcionar em paralelo?'; "
        "'Inverter Parallel Operation' → 'Funcionamento em paralelo do inversor'; "
        "'Solar Panels' → 'Painéis solares'; "
        "'Power Grid' → 'Rede elétrica'; "
        "'Battery' → 'Bateria'; "
        "'AC Loads' → 'Cargas CA'. "
        + PARALLEL_KEEP
    ),
}

IMAGE_SOURCES = [
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/15/20251015141934Q1iFl3.jpg",
            "alt_pt": "vida útil da bateria do inversor",
            "title_pt": "vida útil da bateria do inversor",
            "stem": "vida-util-da-bateria-do-inversor",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/15/20251015135824gYTtGy.jpg",
            "alt_pt": "inversor híbrido off-grid",
            "title_pt": "inversor híbrido off-grid",
            "stem": "inversor-hibrido-off-grid",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/08/21/202508211412417185.jpg",
            "alt_pt": "inversor solar híbrido off-grid HP PLUS+",
            "title_pt": "inversor solar híbrido off-grid HP PLUS+",
            "stem": "inversor-solar-hibrido-off-grid-hp-plus",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/15/202510151404306156.jpg",
            "alt_pt": "inversor híbrido off-grid série HU",
            "title_pt": "inversor híbrido off-grid série HU",
            "stem": "inversor-hibrido-off-grid-serie-hu",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/15/202510151351572844.jpg",
            "alt_pt": "bms do inversor e da bateria de lítio",
            "title_pt": "bms do inversor e da bateria de lítio",
            "stem": "bms-do-inversor-e-da-bateria-de-litio",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/14/202510141455215992.jpg",
            "alt_pt": "saída do inversor híbrido monofásico",
            "title_pt": "saída do inversor híbrido monofásico",
            "stem": "saida-do-inversor-hibrido-monofasico",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/14/202510141439441653.jpg",
            "alt_pt": "inversor híbrido monofásico para inversor híbrido trifásico",
            "title_pt": "inversor híbrido monofásico para inversor híbrido trifásico",
            "stem": "inversor-hibrido-monofasico-para-inversor-hibrido-trifasico",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/14/202510141441107491.jpg",
            "alt_pt": "4 inversores com saída de inversor híbrido trifásico",
            "title_pt": "4 inversores com saída de inversor híbrido trifásico",
            "stem": "4-inversores-com-saida-de-inversor-hibrido-trifasico",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/14/202510141441527553.jpg",
            "alt_pt": "5 inversores com saída de inversor híbrido trifásico",
            "title_pt": "5 inversores com saída de inversor híbrido trifásico",
            "stem": "5-inversores-com-saida-de-inversor-hibrido-trifasico",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/14/202510141443026342.jpg",
            "alt_pt": "inversor híbrido trifásico",
            "title_pt": "inversor híbrido trifásico",
            "stem": "inversor-hibrido-trifasico",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/14/202510141447436781.jpg",
            "alt_pt": "6 inversores com saída de inversor híbrido trifásico",
            "title_pt": "6 inversores com saída de inversor híbrido trifásico",
            "stem": "6-inversores-com-saida-de-inversor-hibrido-trifasico",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/14/202510141448025033.jpg",
            "alt_pt": "inversor híbrido",
            "title_pt": "inversor híbrido",
            "stem": "inversor-hibrido",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/14/202510141448369932.jpg",
            "alt_pt": "o inversor híbrido monofásico pode fornecer energia CA trifásica",
            "title_pt": "o inversor híbrido monofásico pode fornecer energia CA trifásica",
            "stem": "o-inversor-hibrido-monofasico-pode-fornecer-energia-ca-trifasica",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/14/202510141520491752.jpg",
            "alt_pt": "inversor híbrido em paralelo",
            "title_pt": "inversor híbrido em paralelo",
            "stem": "inversor-hibrido-em-paralelo",
        },
    ],
]

IMAGE_LOG: list[dict] = []


def contain_jpeg(src: Path, dest: Path, tw: int, th: int, max_kb: int = 100) -> None:
    """Fit a Duomi result onto the original canvas without stretching."""
    with Image.open(src) as im:
        img = im.convert("RGB")
    scale = min(tw / img.width, th / img.height)
    nw = max(1, int(round(img.width * scale)))
    nh = max(1, int(round(img.height * scale)))
    img = img.resize((nw, nh), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (tw, th), (255, 255, 255))
    canvas.paste(img, ((tw - nw) // 2, (th - nh) // 2))
    for quality in [92, 88, 84, 80, 74, 68, 62, 56, 50, 44, 38, 32, 28, 24, 20, 16, 12, 10]:
        buf = BytesIO()
        canvas.save(buf, format="JPEG", quality=quality, optimize=True, progressive=True)
        data = buf.getvalue()
        if len(data) <= max_kb * 1024:
            dest.write_bytes(data)
            return
    raise RuntimeError(f"cannot keep {dest.name} <= {max_kb}KB without changing dimensions")


def recover_ratio_mismatch(stem: str, orig_path: Path, orig_wh: tuple[int, int]) -> Path | None:
    """If Duomi translated the diagram but snapped the canvas to a standard ratio, letterbox it."""
    tries = sorted(OUT.glob(f"{stem}-try*.png")) + sorted(OUT.glob(f"{stem}-try*.jpg"))
    if not tries:
        return None
    raw = tries[-1]
    try:
        with Image.open(raw) as chk:
            cw, ch = chk.size
        ratio_delta = abs((cw / ch) - (orig_wh[0] / orig_wh[1]))
        diff_score = image_mean_diff(orig_path, raw, orig_wh[0], orig_wh[1])
    except Exception as exc:  # noqa: BLE001
        print(f"[duomi] recover inspect failed: {exc}", flush=True)
        return None
    if diff_score > 55.0:
        print(f"[duomi] recover reject redesign diff={diff_score:.2f}", flush=True)
        return None
    print(
        f"[duomi] recover contain {cw}x{ch} -> {orig_wh} delta={ratio_delta:.3f} diff={diff_score:.2f}",
        flush=True,
    )
    final = OUT / f"{stem}.jpg"
    contain_jpeg(raw, final, orig_wh[0], orig_wh[1], 100)
    if final.exists() and final.stat().st_size > 0:
        return final
    return None


def prepare_all() -> list[list[dict]]:
    assert_pt_progress_current()
    prepared_all: list[list[dict]] = []
    for article_idx, images in enumerate(IMAGE_SOURCES):
        prepared: list[dict] = []
        for img_idx, im in enumerate(images):
            stem = unique_stem(slugify(im["stem"]))
            ext = Path(im["src"]).suffix.lower() or ".jpg"
            if ext not in {".jpg", ".jpeg", ".png", ".webp", ".bmp"}:
                ext = ".jpg"
            local = OUT / f"_src_pt_p{PAGE_NUM}_a{article_idx}_i{img_idx}{ext}"
            if not local.exists() or local.stat().st_size == 0:
                rr = requests.get(im["src"], timeout=60, headers={"User-Agent": UA})
                rr.raise_for_status()
                local.write_bytes(rr.content)
            with Image.open(local) as pil:
                orig_wh = pil.size

            need_duomi = (article_idx, img_idx) in DUOMI_MAP
            method = "duomi" if need_duomi else "compress"
            duomi_path = None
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
                result = run_duomi(
                    im["src"],
                    DUOMI_MAP[(article_idx, img_idx)],
                    stem,
                    size,
                    orig_wh,
                    local,
                )
                if result is None:
                    result = recover_ratio_mismatch(stem, local, orig_wh)
                if result is None:
                    raise RuntimeError(
                        f"Duomi failed layout checks for a{article_idx}_i{img_idx}; "
                        "refusing to publish an untranslated marketing image"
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

            stored_method = "duomi" if method.startswith("duomi") else "compress"
            marker.write_text(
                json.dumps(
                    {
                        "method": stored_method,
                        "src": im["src"],
                        "duomi_path": duomi_path,
                    },
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )

            entry = {
                "local": final,
                "alt_pt": im["alt_pt"],
                "title_pt": im["title_pt"],
                "src_orig": im["src"],
                "method": method,
                "duomi_path": duomi_path,
                "orig_wh": orig_wh,
            }
            IMAGE_LOG.append(
                {
                    "article": article_idx,
                    "img": img_idx,
                    **{k: (str(v) if k == "local" else v) for k, v in entry.items()},
                }
            )
            prepared.append(entry)
            print(
                f"[img] a{article_idx}_i{img_idx} method={method} -> {final.name} "
                f"{final.stat().st_size}b {orig_wh}",
                flush=True,
            )
        prepared_all.append(prepared)
    Path(f"/tmp/page{PAGE_NUM}_pt_image_log.json").write_text(
        json.dumps(IMAGE_LOG, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return prepared_all


if __name__ == "__main__":
    prepare_all()
    print(json.dumps(IMAGE_LOG, ensure_ascii=False, indent=2))
