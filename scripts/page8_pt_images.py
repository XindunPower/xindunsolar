#!/usr/bin/env python3
"""Prepare page 8 Portuguese images.

Duomi gpt-image-2 only for English marketing/diagram overlays.
Product photos, factory shots, and install photos are compressed and renamed only.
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

PAGE_NUM = 8

DIAGRAM_KEEP = (
    "Keep every inverter, battery, wire color, arrow, icon, product photo, and background unchanged. "
    "Keep MPPT, N, L, CE/ISO marks, voltage numbers, and product casing text "
    "(HYBRID SOLAR INVERTER, SPLIT PHASE INVERTER, Low Frequency PV Inverter, "
    "ENERGY STORAGE SYSTEM, LifePO4+MPPT+INVERTER, SOLAR GENERATOR, xindun logo). "
    "Do not redesign the diagram."
)

DUOMI_MAP: dict[tuple[int, int], str] = {
    (0, 0): (
        "This is a studio marketing banner of four inverter/charger units on white pedestals. "
        "Translate only the English overlay headline to Portuguese, keeping the two-line layout: "
        "'Pure Sine Wave' → 'Onda senoidal pura'; "
        "'Combined Inverter & Charger' → 'Inversor e carregador combinados'. "
        "Keep every product, pedestal, and grey background. "
        "Do NOT change product casing text (ENERGY STORAGE SYSTEM, LifePO4, SOLAR GENERATOR), "
        "the xindun logo, or LCD readings. Do not redesign."
    ),
    (0, 1): (
        "This is a wiring diagram of a DF inverter and charger with solar panels, AC input, generator, battery, and household loads. "
        "Translate only these English diagram labels to Portuguese: "
        "'Solar Panels' → 'Painéis solares'; 'AC Output' → 'Saída CA'; "
        "'Refrigerator' → 'Frigorífico'; 'Fan heater' → 'Aquecedor com ventoinha'; "
        "'Air conditioner' → 'Ar condicionado'; 'Heater' → 'Aquecedor'; "
        "'Percussion drill' → 'Berbequim de percussão'; 'AC Input' → 'Entrada CA'; "
        "'or' → 'ou'; 'Generator' → 'Gerador'; 'Battery' → 'Bateria'. "
        + DIAGRAM_KEEP
    ),
    (0, 2): (
        "This is a wiring diagram of a blue LS inverter and charger with solar panels, AC input, generator, batteries, and office loads. "
        "Translate only these English diagram labels to Portuguese: "
        "'SOLAR PANELS' → 'PAINÉIS SOLARES'; 'AC INPUT' → 'ENTRADA CA'; "
        "'Generator' → 'Gerador'; 'BATTERIES' → 'BATERIAS'; 'AC OUTPUT' → 'SAÍDA CA'; "
        "'LAPTOP' → 'PORTÁTIL'; 'LAMP' → 'CANDEEIRO'; 'PRINTER' → 'IMPRESSORA'; "
        "'TV' → 'TV'; 'FAN' → 'VENTOINHA'. "
        + DIAGRAM_KEEP
    ),
    (0, 3): (
        "This is a wiring diagram of an ESS-Li energy storage inverter with solar panel, AC input, generator, AC loads, and DC loads. "
        "Translate only these English diagram labels to Portuguese: "
        "'Solar Panel' → 'Painel solar'; 'AC Output' → 'Saída CA'; "
        "'Laptop' → 'Portátil'; 'Refrigerator' → 'Frigorífico'; "
        "'Air-conditioning' → 'Ar condicionado'; 'Hair drier' → 'Secador de cabelo'; "
        "'Water dispenser' → 'Dispensador de água'; 'AC Input' → 'Entrada CA'; "
        "'or' → 'ou'; 'Generator' → 'Gerador'; 'DC Output' → 'Saída CC'; "
        "'Lamp' → 'Candeeiro'; 'Mobile Phone' → 'Telemóvel'; "
        "'Wireless Earphone' → 'Auriculares sem fios'. "
        "Keep ENERGY STORAGE SYSTEM and LifePO4+MPPT+INVERTER on the product casing. "
        + DIAGRAM_KEEP
    ),
    (0, 4): (
        "This is a rear wiring diagram of an ESS inverter and charger with solar panels, power grid, generator, AC loads, and DC loads. "
        "Translate only these English diagram labels to Portuguese: "
        "'INVERTER' → 'INVERSOR'; 'SOLAR PANELS' → 'PAINÉIS SOLARES'; "
        "'or' → 'ou'; 'POWER GRID' → 'REDE ELÉTRICA'; 'GENERATOR' → 'GERADOR'; "
        "'Fan' → 'Ventoinha'; 'Notebook Computer' → 'Computador portátil'; "
        "'Hair Drier' → 'Secador de cabelo'; 'Electric kettle' → 'Chaleira elétrica'; "
        "'AC LOADS' → 'CARGAS CA'; 'DC LOADS' → 'CARGAS CC'. "
        "Keep N and L. Keep SOLAR GENERATOR on the product casing. "
        + DIAGRAM_KEEP
    ),
    (1, 0): (
        "This is a marketing banner of two solar panels connected by an arrow to a white inverter in front of a house. "
        "Translate only the English overlay headline to Portuguese: "
        "'Solar Panel Direct To Inverter' → 'Painel solar ligado diretamente ao inversor'. "
        "Keep the panels, arrow, inverter, house, and garden. "
        "Do NOT change product casing text (SPLIT PHASE INVERTER), the xindun logo, or LCD readings. Do not redesign."
    ),
    (2, 0): (
        "This is a studio marketing banner of a white inverter beside an open chassis showing the MPPT controller board. "
        "Translate only the English overlay headline to Portuguese, keeping the two-line layout: "
        "'Solar Charge Controller Inverter' → 'Controlador de carga solar e inversor'; "
        "'Combination' → 'Combinação'. "
        "Keep MPPT, both products, the podium, and the blue background. "
        "Do NOT change product casing text, the xindun logo, CE/ISO marks, or LCD readings. Do not redesign."
    ),
    (3, 0): (
        "This is a marketing diagram of solar panels, a solar controller, a battery, and a solar inverter. "
        "Translate only these English overlay labels to Portuguese: "
        "'How Does Solar Panel to Battery to Inverter Work?' → "
        "'Como funciona o sistema de painel solar para bateria e inversor?'; "
        "'Solar Controller' → 'Controlador solar'; 'Solar Panels' → 'Painéis solares'; "
        "'Battery' → 'Bateria'; 'Solar Inverter' → 'Inversor solar'. "
        "Keep every product, arrow, sky, and white panel. "
        "Do NOT change product casing text (LiFePO4 Lithium Battery, HYBRID SOLAR INVERTER), "
        "the xindun logo, or LCD readings. Do not redesign."
    ),
    (4, 0): (
        "This is a studio marketing banner of five hybrid inverters on grey podiums. "
        "Translate only the English overlay headline to Portuguese, keeping the green highlight box: "
        "'Inverter Solar To 220 Volts' → 'Inversor solar para 220 volts'; "
        "'Without Battery' → 'Sem bateria'. "
        "Keep every inverter, podium, sphere, cone, and grey background. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER), the xindun logo, "
        "CE/ISO marks, LCD readings, or the RGB ring. Do not redesign."
    ),
}

IMAGE_SOURCES = [
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/29/20251029110530nAzTrq.jpg",
            "alt_pt": "inversor e carregador combinados de onda senoidal pura",
            "title_pt": "inversor e carregador combinados de onda senoidal pura",
            "stem": "inversor-e-carregador-combinados-de-onda-senoidal-pura",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2023/11/25/20231125171345fMB3JT.jpg",
            "alt_pt": "inversor e carregador combinados de onda senoidal DF",
            "title_pt": "inversor e carregador combinados de onda senoidal DF",
            "stem": "inversor-e-carregador-combinados-de-onda-senoidal-df",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/01/20/202501201454429424.jpg",
            "alt_pt": "inversor e carregador LS",
            "title_pt": "inversor e carregador LS",
            "stem": "inversor-e-carregador-ls",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2024/03/19/20240319180514Fw1B02.jpg",
            "alt_pt": "inversor e carregador combinados de onda senoidal pura ESS-LI",
            "title_pt": "inversor e carregador combinados de onda senoidal pura ESS-LI",
            "stem": "inversor-e-carregador-combinados-de-onda-senoidal-pura-ess-li",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2024/10/31/202410311726521839.jpg",
            "alt_pt": "inversor e carregador ESS de onda senoidal pura",
            "title_pt": "inversor e carregador ESS de onda senoidal pura",
            "stem": "inversor-e-carregador-ess-de-onda-senoidal-pura",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/24/202510241506246986.jpg",
            "alt_pt": "painel solar ligado diretamente ao inversor",
            "title_pt": "painel solar ligado diretamente ao inversor",
            "stem": "painel-solar-ligado-diretamente-ao-inversor",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/24/202510241448493461.jpg",
            "alt_pt": "combinacao de controlador de carga solar e inversor",
            "title_pt": "combinação de controlador de carga solar e inversor",
            "stem": "combinacao-de-controlador-de-carga-solar-e-inversor",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/15/202510151404306156.jpg",
            "alt_pt": "combinacao de controlador de carga solar e inversor HU",
            "title_pt": "combinação de controlador de carga solar e inversor HU",
            "stem": "combinacao-de-controlador-de-carga-solar-e-inversor-hu",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/15/202507151500223519.jpg",
            "alt_pt": "controlador de carga solar e inversor HFP",
            "title_pt": "controlador de carga solar e inversor HFP",
            "stem": "controlador-de-carga-solar-e-inversor-hfp",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/24/202510241453376522.jpg",
            "alt_pt": "inversor HFP-S com controlador de carga solar",
            "title_pt": "inversor HFP-S com controlador de carga solar",
            "stem": "inversor-hfp-s-com-controlador-de-carga-solar",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/15/202507151501334463.jpg",
            "alt_pt": "combinacao de controlador solar e inversor HFP-C",
            "title_pt": "combinação de controlador solar e inversor HFP-C",
            "stem": "combinacao-de-controlador-solar-e-inversor-hfp-c",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/15/202507151502199748.jpg",
            "alt_pt": "controlador solar e inversor HFP-E",
            "title_pt": "controlador solar e inversor HFP-E",
            "stem": "controlador-solar-e-inversor-hfp-e",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/08/21/202508211412417185.jpg",
            "alt_pt": "combinacao de inversor solar HP PLUS+ e controlador de carga solar",
            "title_pt": "combinação de inversor solar HP PLUS+ e controlador de carga solar",
            "stem": "combinacao-de-inversor-solar-hp-plus-e-controlador-de-carga-solar",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/22/20251022162327Mp17mX.jpg",
            "alt_pt": "painel solar para bateria e inversor",
            "title_pt": "painel solar para bateria e inversor",
            "stem": "painel-solar-para-bateria-e-inversor",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/22/202510221626318952.jpg",
            "alt_pt": "painel solar para bateria e inversor HFP",
            "title_pt": "painel solar para bateria e inversor HFP",
            "stem": "painel-solar-para-bateria-e-inversor-hfp",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/22/202510221627174500.jpg",
            "alt_pt": "painel solar para bateria e inversor HDSX",
            "title_pt": "painel solar para bateria e inversor HDSX",
            "stem": "painel-solar-para-bateria-e-inversor-hdsx",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/22/202510221628024529.jpg",
            "alt_pt": "sistema de inversor solar WF",
            "title_pt": "sistema de inversor solar WF",
            "stem": "sistema-de-inversor-solar-wf",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/22/202510221628358086.jpg",
            "alt_pt": "sistema de gerador solar tudo em um ESS",
            "title_pt": "sistema de gerador solar tudo em um ESS",
            "stem": "sistema-de-gerador-solar-tudo-em-um-ess",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/22/202510221629169116.jpg",
            "alt_pt": "sistema de gerador solar ESS-Li",
            "title_pt": "sistema de gerador solar ESS-Li",
            "stem": "sistema-de-gerador-solar-ess-li",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/24/202510241514554488.jpg",
            "alt_pt": "solar para 220 volts sem bateria",
            "title_pt": "solar para 220 volts sem bateria",
            "stem": "solar-para-220-volts-sem-bateria",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/24/202510241516254008.jpg",
            "alt_pt": "aplicacao de solar para 220 volts",
            "title_pt": "aplicação de solar para 220 volts",
            "stem": "aplicacao-de-solar-para-220-volts",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/14/202507141552243253.jpg",
            "alt_pt": "inversor solar sem bateria",
            "title_pt": "inversor solar sem bateria",
            "stem": "inversor-solar-sem-bateria",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/06/21/202506211756314825.png",
            "alt_pt": "inversor sem bateria",
            "title_pt": "inversor sem bateria",
            "stem": "inversor-sem-bateria",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/14/202507141550028678.jpg",
            "alt_pt": "inversor hibrido sem bateria",
            "title_pt": "inversor híbrido sem bateria",
            "stem": "inversor-hibrido-sem-bateria",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/06/21/202506211757093016.png",
            "alt_pt": "inversor solar para 220 volts sem bateria",
            "title_pt": "inversor solar para 220 volts sem bateria",
            "stem": "inversor-solar-para-220-volts-sem-bateria",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/14/202507141551587220.jpg",
            "alt_pt": "inversor solar hibrido sem bateria",
            "title_pt": "inversor solar híbrido sem bateria",
            "stem": "inversor-solar-hibrido-sem-bateria",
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
