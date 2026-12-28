#!/usr/bin/env python3
"""Prepare page 4 Portuguese images.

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

PAGE_NUM = 4

DUOMI_MAP: dict[tuple[int, int], str] = {
    (0, 0): (
        "This is a daylight marketing diagram banner: solar panel at left, a tall white/black all-in-one unit "
        "in the center, household appliances at right, a battery pack, a transmission tower, and a generator. "
        "Translate only the English overlay text to Portuguese, keeping the two-line headline layout and the gold "
        "'All In One' emphasis: "
        "'What Is All In One Hybrid Solar Inverter?' → 'O que é o inversor solar híbrido tudo-em-um?'; "
        "'Inverter+Solar Controller+Battery in One System' → 'Inversor+controlador solar+bateria num só sistema'; "
        "'Grid' → 'Rede'; "
        "'Generator' → 'Gerador'. "
        "Keep the sun, light bulb, arrows, products, appliances, battery, tower, and generator. "
        "Do NOT change product casing text, the xindun logo, or model markings. Do not redesign the poster."
    ),
    (0, 2): (
        "This is a two-panel technical diagram of a white/black all-in-one unit with green callout lines. "
        "Translate only the English diagram labels to Portuguese, keeping the same callout positions: "
        "'LED Indicator' → 'Indicador LED'; "
        "'LCD Display' → 'Ecrã LCD'; "
        "'12VDC Output' → 'Saída 12 VCC'; "
        "'USB 5VDC Output' → 'Saída USB 5 VCC'; "
        "'AC Output Socket' → 'Tomada de saída CA'; "
        "'DC Output Switch' → 'Interruptor de saída CC'; "
        "'AC INPUT/OUTPUT SOLAR INPUT Terminal Block' → 'Bloco de terminais ENTRADA/SAÍDA CA ENTRADA SOLAR'; "
        "'AC Input / Output Switch' → 'Interruptor de entrada/saída CA'; "
        "'Battery Switch' → 'Interruptor da bateria'; "
        "'Spare Battery' → 'Bateria de reserva'; "
        "'RS232 Communication Interface' → 'Interface de comunicação RS232'; "
        "'RS485 Communication Interface' → 'Interface de comunicação RS485'. "
        "Keep RS232, RS485, USB, the product, green lines, and layout. "
        "Do NOT change product casing text, the xindun logo, or printed port labels on the unit. Do not redesign."
    ),
    (0, 3): (
        "This is a cutaway diagram of a white/black all-in-one unit with internal boards and a blue battery. "
        "Translate only the English overlay labels to Portuguese: "
        "'Solar Controller' → 'Controlador solar'; "
        "'Built-in MPPT' → 'MPPT integrado'; "
        "'Inverter' → 'Inversor'; "
        "'Pure Sine Wave' → 'Onda senoidal pura'; "
        "'LiFePO4 Battery' → 'Bateria LiFePO4'; "
        "'Longer Lifespan' → 'Maior vida útil'. "
        "Keep LiFePO4, MPPT, the product, internal parts, and callout lines. "
        "Do NOT change product casing text (ENERGY STORAGE SYSTEM, LiFePO4+MPPT+INVERTER), "
        "the xindun logo, or battery label text. Do not redesign."
    ),
    (0, 4): (
        "This is a two-panel technical diagram of a white/black all-in-one unit, front view on top and side views below, "
        "with green callout lines. Translate only the English diagram labels to Portuguese: "
        "'LCD Display' → 'Ecrã LCD'; "
        "'Function keys' → 'Teclas de função'; "
        "'Inverter Switch' → 'Interruptor do inversor'; "
        "'Up keys' → 'Teclas para cima'; "
        "'Down keys' → 'Teclas para baixo'; "
        "'Handle' → 'Pega'; "
        "'Battery Switch' → 'Interruptor da bateria'; "
        "'DC Output Switch' → 'Interruptor de saída CC'; "
        "'WiFi/GPRS' → 'WiFi/GPRS'; "
        "'RS485' → 'RS485'. "
        "Keep WiFi/GPRS, RS485, the product, and green frames. "
        "Do NOT change product casing text, the xindun logo, or printed labels on the unit. Do not redesign."
    ),
    (0, 5): (
        "This is a product diagram titled Multiple Output, showing a close-up of the rear panel, a full side view, "
        "and four icons at the bottom. Translate only the English overlay text to Portuguese: "
        "'Multiple Output' → 'Múltiplas saídas'; "
        "'4*DC 12V 、 4*USB 、 AC Output Socket and Terminal Strip' → "
        "'4*CC 12V 、 4*USB 、 tomada de saída CA e régua de terminais'; "
        "'DC OUTPUT' → 'SAÍDA CC'; "
        "'USB' → 'USB'; "
        "'AC Output Socket' → 'Tomada de saída CA'; "
        "'Terminal Strip' → 'Régua de terminais'. "
        "Keep USB, DC 12V numbers, the product photos, icons, and green outline. "
        "Do NOT change printed labels on the product casing (DC OUTPUT, USB, AC OUTPUT, BATTERY ON, CAUTION, AC INPUT). "
        "Do not redesign."
    ),
    (1, 0): (
        "This is a green infographic comparing a standalone hybrid inverter with a parallel system. "
        "Translate only the English overlay text to Portuguese, keeping every box, icon, and layout: "
        "'Can Parallel Hybrid Inverter Use Batteryless Operation Mode?' → "
        "'O inversor híbrido paralelo pode usar o modo sem bateria?'; "
        "'POWER SOURCES' → 'FONTES DE ENERGIA'; "
        "'Solar Power' → 'Energia solar'; "
        "'Mains Power' → 'Rede elétrica'; "
        "'NO BATTERY REQUIRED' → 'SEM BATERIA NECESSÁRIA'; "
        "'RUNS WITHOUT BATTERY' → 'FUNCIONA SEM BATERIA'; "
        "'PARALLEL SYSTEM' → 'SISTEMA PARALELO'; "
        "'BATTERY REQUIRED FOR PARALLEL OPERATION' → 'BATERIA NECESSÁRIA PARA OPERAÇÃO EM PARALELO'; "
        "'NO BATTERYLESS MODE' → 'SEM MODO SEM BATERIA'; "
        "'NO BACKUP POWER' → 'SEM ENERGIA DE BACKUP'; "
        "'NO ENERGY STORAGE' → 'SEM ARMAZENAMENTO DE ENERGIA'; "
        "'GRID FAILURE' → 'FALHA DA REDE'; "
        "'DIRECT POWER USE ONLY' → 'APENAS USO DIRETO DE ENERGIA'. "
        "Keep the solar panel, towers, inverters, check mark, house, meter, and background. "
        "Do NOT change product casing text, the xindun logo, or CE marks. Do not redesign."
    ),
    (2, 0): (
        "This is a green marketing infographic with a white hybrid inverter in the center and four colored cards. "
        "Translate only the English overlay text to Portuguese: "
        "'Parallel Hybrid Inverter' → 'Inversor híbrido paralelo'; "
        "'Fault Codes & Protection Functions' → 'Códigos de falha e funções de proteção'; "
        "'Battery Fault Codes' → 'Códigos de falha da bateria'; "
        "'Battery Undervoltage' → 'Subtensão da bateria'; "
        "'Overcurrent' → 'Sobrecorrente'; "
        "'Connection Error' → 'Erro de ligação'; "
        "'Solar Protection' → 'Proteção solar'; "
        "'Overvoltage Shield' → 'Proteção contra sobretensão'; "
        "'Current Limiting' → 'Limitação de corrente'; "
        "'Reverse Charging Protection' → 'Proteção contra carga inversa'; "
        "'Inverter Circuit Protection' → 'Proteção do circuito do inversor'; "
        "'Overload Safety' → 'Segurança contra sobrecarga'; "
        "'Short Circuit Protection' → 'Proteção contra curto-circuito'; "
        "'Overheat Defense' → 'Proteção contra sobreaquecimento'; "
        "'Output Protection' → 'Proteção de saída'; "
        "'Short Circuit Guard' → 'Proteção contra curto-circuito'; "
        "'Overload Control' → 'Controlo de sobrecarga'; "
        "'AC Reverse Protection' → 'Proteção contra inversão CA'; "
        "'FAULT ALARM' → 'ALARME DE FALHA'. "
        "Keep the inverter, solar panel, sun, siren, checklist, magnifying glass, and background. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER), the xindun logo, or CE marks. Do not redesign."
    ),
    (3, 0): (
        "This is an autumn marketing banner with maple leaves, solar panels, a house, two white inverter/battery units, "
        "and a transmission tower. Translate only the English overlay text to Portuguese, keeping the stacked headline "
        "and the gold 'Split Phase' emphasis: "
        "'Why the Best' → 'Por que o melhor'; "
        "'Split Phase' → 'fase dividida'; "
        "'Solar Inverter' → 'inversor solar'; "
        "'Matters for Solar System?' → 'importa para o sistema solar?'; "
        "'Day/Night Smart Scheduling' → 'Programação inteligente dia/noite'; "
        "'Up to 6x Parallel Connection' → 'Até 6x ligação em paralelo'. "
        "Keep 6x, maple leaves, house, panels, tower, products, and sunset. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER, LiFePO4 Lithium Battery), "
        "the xindun logo, or CE marks. Do not redesign."
    ),
    (4, 0): (
        "This is a three-column infographic comparing too many, proper, and too few solar panels on inverters. "
        "Translate only the English overlay text to Portuguese: "
        "'What Happens If You Connect Too Many Solar Panels to Inverter?' → "
        "'O que acontece se ligar demasiados painéis solares ao inversor?'; "
        "'Too Many' → 'Demasiados'; "
        "'Proper Ratio' → 'Proporção adequada'; "
        "'Too Few' → 'Poucos demais'; "
        "'Clipping' → 'Limitação de potência'; "
        "'Power Wasted' → 'Energia desperdiçada'; "
        "'Best Efficiency' → 'Melhor eficiência'; "
        "'Grid Support' → 'Apoio da rede'; "
        "'Battery Backup' → 'Backup da bateria'. "
        "Keep the check marks, X marks, warning icons, solar panels, inverters, tower, battery icon, and columns. "
        "Do NOT change product casing text, the xindun logo, or CE marks. Do not redesign."
    ),
}

IMAGE_SOURCES = [
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/16/202601161544446666.jpg",
            "alt_pt": "inversor híbrido tudo-em-um",
            "title_pt": "inversor híbrido tudo-em-um",
            "stem": "inversor-hibrido-tudo-em-um",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/16/202601161545443780.jpg",
            "alt_pt": "inversor tudo-em-um",
            "title_pt": "inversor tudo-em-um",
            "stem": "inversor-tudo-em-um",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/16/202601161546138528.jpg",
            "alt_pt": "inversor solar híbrido tudo-em-um",
            "title_pt": "inversor solar híbrido tudo-em-um",
            "stem": "inversor-solar-hibrido-tudo-em-um",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/16/202601161547032380.jpg",
            "alt_pt": "inversor solar tudo-em-um",
            "title_pt": "inversor solar tudo-em-um",
            "stem": "inversor-solar-tudo-em-um",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/16/202601161547371441.jpg",
            "alt_pt": "inversor híbrido",
            "title_pt": "inversor híbrido",
            "stem": "inversor-hibrido",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/16/202601161548072528.jpg",
            "alt_pt": "inversor tudo-em-um saidas",
            "title_pt": "inversor tudo-em-um saidas",
            "stem": "inversor-tudo-em-um-saidas",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/13/202601131758599588.jpg",
            "alt_pt": "inversor híbrido paralelo",
            "title_pt": "inversor híbrido paralelo",
            "stem": "inversor-hibrido-paralelo",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/06/21/202506211756314825.png",
            "alt_pt": "inversor híbrido hfp sem bateria",
            "title_pt": "inversor híbrido hfp sem bateria",
            "stem": "inversor-hibrido-hfp-sem-bateria",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/06/21/202506211757093016.png",
            "alt_pt": "inversor híbrido hfp-c sem bateria",
            "title_pt": "inversor híbrido hfp-c sem bateria",
            "stem": "inversor-hibrido-hfp-c-sem-bateria",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/14/202507141550028678.jpg",
            "alt_pt": "inversor híbrido hfp-s",
            "title_pt": "inversor híbrido hfp-s",
            "stem": "inversor-hibrido-hfp-s",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/07/14/202507141551587220.jpg",
            "alt_pt": "inversor hfp-e sem bateria",
            "title_pt": "inversor hfp-e sem bateria",
            "stem": "inversor-hfp-e-sem-bateria",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091124155414.jpg",
            "alt_pt": "inversor híbrido paralelo hu",
            "title_pt": "inversor híbrido paralelo hu",
            "stem": "inversor-hibrido-paralelo-hu",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091124506499.jpg",
            "alt_pt": "inversor híbrido hp plus paralelo",
            "title_pt": "inversor híbrido hp plus paralelo",
            "stem": "inversor-hibrido-hp-plus-paralelo",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2026/01/13/20260113173404LoDdKT.jpg",
            "alt_pt": "falha do inversor híbrido paralelo e proteção do inversor",
            "title_pt": "falha do inversor híbrido paralelo e proteção do inversor",
            "stem": "falha-do-inversor-hibrido-paralelo-e-protecao-do-inversor",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091124506499.jpg",
            "alt_pt": "falha do inversor",
            "title_pt": "falha do inversor",
            "stem": "falha-do-inversor",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091124155414.jpg",
            "alt_pt": "proteção do inversor",
            "title_pt": "proteção do inversor",
            "stem": "protecao-do-inversor",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/27/202512271351579370.jpg",
            "alt_pt": "melhor inversor de fase dividida",
            "title_pt": "melhor inversor de fase dividida",
            "stem": "melhor-inversor-de-fase-dividida",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/26/202512261546573452.jpg",
            "alt_pt": "painéis solares e inversor",
            "title_pt": "painéis solares e inversor",
            "stem": "paineis-solares-e-inversor",
        },
    ],
]

IMAGE_LOG: list[dict] = []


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
