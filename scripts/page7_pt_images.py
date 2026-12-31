#!/usr/bin/env python3
"""Prepare page 7 Portuguese images.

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

PAGE_NUM = 7

DIAGRAM_KEEP = (
    "Keep every inverter, battery, wire color, arrow, icon, product photo, and background unchanged. "
    "Keep L1, L2, L3, N, P1, P2, P3, RS232, RS485, voltage numbers, and product casing text "
    "(HYBRID SOLAR INVERTER, SPLIT PHASE INVERTER, LifePO4 Lithium Battery, xindun logo, CE/ISO). "
    "Do not redesign the diagram."
)

DUOMI_MAP: dict[tuple[int, int], str] = {
    (0, 0): (
        "This is a marketing banner of seven inverters on grass in front of mountains and solar panels. "
        "Translate only the English overlay headline to Portuguese, keeping the red highlight box: "
        "'Pure Sine Wave' → 'Onda senoidal pura'; "
        "'Off Grid Solar Inverter' → 'Inversor solar off-grid'. "
        "Keep every product, landscape, and sky. "
        "Do NOT change product casing text, the xindun logo, CE/ISO marks, or LCD readings. Do not redesign."
    ),
    (1, 0): (
        "This is a night marketing banner of two white inverters on a podium with a clock, moon, mountains, and solar panels. "
        "Translate only the English overlay headline to Portuguese, keeping the red highlight box: "
        "'Solar Inverter' → 'Inversor solar'; "
        "'Time Setting' → 'Definição de horário'. "
        "Keep both products, clock, moon, mountains, panels, and podium. "
        "Do NOT change product casing text, the xindun logo, or LCD readings. Do not redesign."
    ),
    (1, 1): (
        "This is a single-phase parallel wiring diagram of three hybrid inverters. "
        "Translate only these English diagram labels to Portuguese: "
        "'Battery' → 'Bateria'; 'Power Grid' → 'Rede elétrica'; "
        "'AC Loads' → 'Cargas CA'; 'PV Array' → 'Conjunto FV'. "
        + DIAGRAM_KEEP
    ),
    (1, 2): (
        "This is a split-phase parallel wiring diagram of three hybrid inverters. "
        "Translate only these English diagram labels to Portuguese: "
        "'Battery' → 'Bateria'; 'Power Grid' → 'Rede elétrica'; "
        "'AC Loads' → 'Cargas CA'; 'PV Array' → 'Conjunto FV'. "
        + DIAGRAM_KEEP
    ),
    (1, 3): (
        "This is a three-phase parallel wiring diagram of three hybrid inverters. "
        "Translate only these English diagram labels to Portuguese: "
        "'Battery' → 'Bateria'; 'Power Grid' → 'Rede elétrica'; "
        "'AC Loads' → 'Cargas CA'; 'PV Array' → 'Conjunto FV'. "
        + DIAGRAM_KEEP
    ),
    (1, 4): (
        "This is a two-phase split-phase parallel wiring diagram of three hybrid inverters labeled P1 and P2. "
        "Translate only these English diagram labels to Portuguese: "
        "'Battery' → 'Bateria'; 'Power Grid' → 'Rede elétrica'; "
        "'AC Loads' → 'Cargas CA'; 'PV Array' → 'Conjunto FV'. "
        "Keep P1 and P2. "
        + DIAGRAM_KEEP
    ),
    (1, 5): (
        "This is a parallel wiring diagram of three hybrid inverters for expanding power. "
        "Translate only these English diagram labels to Portuguese: "
        "'Battery' → 'Bateria'; 'Utility Grid' → 'Rede elétrica'; "
        "'Loads' → 'Cargas'; 'PV Array' → 'Conjunto FV'. "
        + DIAGRAM_KEEP
    ),
    (1, 6): (
        "This is a three-phase parallel output wiring diagram of three hybrid inverters. "
        "Translate only these English diagram labels to Portuguese: "
        "'Battery' → 'Bateria'; 'Utility Grid' → 'Rede elétrica'; "
        "'Loads' → 'Cargas'; 'PV Array' → 'Conjunto FV'. "
        + DIAGRAM_KEEP
    ),
    (2, 0): (
        "This is a studio marketing banner of four inverters on light-blue podiums. "
        "Translate only the English overlay headline to Portuguese, keeping the green highlight on Split Phase: "
        "'Inverter' → 'Inversor'; "
        "'Split Phase' → 'Fase dividida'; "
        "'Power Supply' → 'Alimentação'. "
        "Keep every product, podium, and blue background. "
        "Do NOT change product casing text (SPLIT PHASE INVERTER, Low Frequency Inverter), "
        "the xindun logo, or LCD readings. Do not redesign."
    ),
    (2, 1): (
        "This is a split-phase wiring diagram of one LU inverter with solar panels, battery, power grid, and AC loads. "
        "Translate only these English diagram labels to Portuguese: "
        "'Solar Panels' → 'Painéis solares'; 'Battery' → 'Bateria'; "
        "'Power Grid' → 'Rede elétrica'; 'AC Loads' → 'Cargas CA'. "
        "Keep 120V, 240V, L1, N, L2. "
        + DIAGRAM_KEEP
    ),
    (2, 2): (
        "This is a split-phase parallel wiring diagram of three hybrid inverters. "
        "Translate only these English diagram labels to Portuguese: "
        "'Battery' → 'Bateria'; 'Power Grid' → 'Rede elétrica'; "
        "'AC Loads' → 'Cargas CA'; 'PV Array' → 'Conjunto FV'. "
        + DIAGRAM_KEEP
    ),
    (2, 3): (
        "This is a split-phase wiring diagram of a blue LS inverter with solar panels, utility grid, generator, battery, and AC loads. "
        "Translate only these English diagram labels to Portuguese: "
        "'Solar Panels' → 'Painéis solares'; 'Utility Grid' → 'Rede elétrica'; "
        "'Generator' → 'Gerador'; 'OR' → 'OU'; 'Battery' → 'Bateria'; "
        "'AC OUTPUT' → 'SAÍDA CA'; 'AC Loads' → 'Cargas CA'. "
        "Keep 120V, 240V, L1, N, L2. "
        + DIAGRAM_KEEP
    ),
    (2, 4): (
        "This is a split-phase wiring diagram of a white WF inverter with solar panels, utility grid, generator, battery, and AC loads. "
        "Translate only these English diagram labels to Portuguese: "
        "'Solar Panels' → 'Painéis solares'; 'Utility Grid' → 'Rede elétrica'; "
        "'Generator' → 'Gerador'; 'OR' → 'OU'; 'Battery' → 'Bateria'; "
        "'AC OUTPUT' → 'SAÍDA CA'; 'AC Loads' → 'Cargas CA'. "
        "Keep 120V, 240V, L1, N, L2. "
        + DIAGRAM_KEEP
    ),
    (3, 0): (
        "This is a daylight marketing banner of six hybrid inverters in front of a house with rooftop solar panels. "
        "Translate only the English overlay headline to Portuguese: "
        "'Sun Hybrid Inverter' → 'Inversor híbrido solar'. "
        "Keep every inverter, house, panels, trees, and sky. "
        "Do NOT change product casing text, the xindun logo, CE/ISO marks, LCD readings, or the RGB ring. Do not redesign."
    ),
    (3, 1): (
        "This is a dual-output wiring diagram of an HFP-S hybrid inverter. "
        "Translate only these English diagram labels to Portuguese: "
        "'Solar Panels' → 'Painéis solares'; 'Utility Grid' → 'Rede elétrica'; "
        "'Generator' → 'Gerador'; 'OR' → 'OU'; 'Battery' → 'Bateria'; "
        "'Uninterrupted Power Supply(Main output)' → 'Alimentação ininterrupta (saída principal)'; "
        "'Uninterrupted Power Supply(Second output)' → 'Alimentação ininterrupta (segunda saída)'. "
        + DIAGRAM_KEEP
    ),
    (3, 2): (
        "This is a dual-output wiring diagram of an HFP-C hybrid inverter with a green RGB ring. "
        "Translate only these English diagram labels to Portuguese: "
        "'Solar Panels' → 'Painéis solares'; 'Utility Grid' → 'Rede elétrica'; "
        "'Generator' → 'Gerador'; 'OR' → 'OU'; 'Battery' → 'Bateria'; "
        "'Uninterrupted Power Supply(Main output)' → 'Alimentação ininterrupta (saída principal)'; "
        "'Uninterrupted Power Supply(Second output)' → 'Alimentação ininterrupta (segunda saída)'. "
        + DIAGRAM_KEEP
    ),
    (3, 3): (
        "This is a dual-output wiring diagram of an HFP-E hybrid inverter with a detachable display. "
        "Translate only these English diagram labels to Portuguese: "
        "'Solar Panels' → 'Painéis solares'; 'Utility Grid' → 'Rede elétrica'; "
        "'Generator' → 'Gerador'; 'OR' → 'OU'; 'Battery' → 'Bateria'; "
        "'Uninterrupted Power Supply(Main output)' → 'Alimentação ininterrupta (saída principal)'; "
        "'Uninterrupted Power Supply(Second output)' → 'Alimentação ininterrupta (segunda saída)'. "
        "Keep the word INVERTER on the product display if it is printed on the casing. "
        + DIAGRAM_KEEP
    ),
    (3, 4): (
        "This is a single-phase parallel wiring diagram of three inverters labeled Unit 1, Unit 2, and Unit 3. "
        "Translate only these English diagram labels to Portuguese: "
        "'Unit 1' → 'Unidade 1'; 'Unit 2' → 'Unidade 2'; 'Unit 3' → 'Unidade 3'; "
        "'Battery' → 'Bateria'; 'Utility Grid' → 'Rede elétrica'; 'Loads' → 'Cargas'. "
        + DIAGRAM_KEEP
    ),
    (3, 5): (
        "This is a three-phase parallel wiring diagram of nine inverters grouped as P1, P2, and P3. "
        "Translate only these English diagram labels to Portuguese: "
        "'Battery' → 'Bateria'; 'Utility Grid' → 'Rede elétrica'; 'Loads' → 'Cargas'. "
        "Keep P1, P2, P3. "
        + DIAGRAM_KEEP
    ),
    (3, 6): (
        "This is a parallel wiring diagram of three HU inverters for expanding power. "
        "Translate only these English diagram labels to Portuguese: "
        "'Battery' → 'Bateria'; 'Utility Grid' → 'Rede elétrica'; "
        "'Loads' → 'Cargas'; 'PV Array' → 'Conjunto FV'. "
        + DIAGRAM_KEEP
    ),
    (3, 7): (
        "This is a split-phase parallel output wiring diagram of three HU inverters. "
        "Translate only these English diagram labels to Portuguese: "
        "'Battery' → 'Bateria'; 'Utility Grid' → 'Rede elétrica'; "
        "'Loads' → 'Cargas'; 'PV Array' → 'Conjunto FV'. "
        + DIAGRAM_KEEP
    ),
    (3, 8): (
        "This is a three-phase parallel output wiring diagram of three HU inverters. "
        "Translate only these English diagram labels to Portuguese: "
        "'Battery' → 'Bateria'; 'Utility Grid' → 'Rede elétrica'; "
        "'Loads' → 'Cargas'; 'PV Array' → 'Conjunto FV'. "
        + DIAGRAM_KEEP
    ),
    (4, 0): (
        "This is a factory marketing banner of three 25kW inverters in a workshop. "
        "Translate only the English overlay headline to Portuguese, keeping the orange 25KW highlight: "
        "'What Can a 25KW Inverter Run?' → 'O que pode alimentar um inversor de 25KW?'. "
        "Keep 25KW, every inverter, factory interior, and lighting. "
        "Do NOT change product casing text (Low Frequency Inverter), the xindun logo, or LCD readings. Do not redesign."
    ),
    (4, 1): (
        "This is a rear wiring diagram of a WD inverter with grid, generator, solar, batteries, and household loads. "
        "Translate only these English diagram labels to Portuguese: "
        "'Power Grid' → 'Rede elétrica'; 'or' → 'ou'; 'Generator' → 'Gerador'; "
        "'Solar Panels' → 'Painéis solares'; 'Solar Controller' → 'Controlador solar'; "
        "'Batteries' → 'Baterias'; 'Ground Line' → 'Linha de terra'; "
        "'Rice cooker' → 'Panela de arroz'; 'Water dispenser' → 'Dispensador de água'; "
        "'Electromagnetic furnace' → 'Fogão de indução'; 'Refrigerator' → 'Frigorífico'; "
        "'AIR CONDITIONER' → 'AR CONDICIONADO'; '(Optional)' → '(Opcional)'. "
        "Keep RS232 and RS485. "
        + DIAGRAM_KEEP
    ),
    (4, 2): (
        "This is a wiring diagram of a WF inverter with solar panels, AC input, generator, battery, and office loads. "
        "Translate only these English diagram labels to Portuguese: "
        "'Solar Panels' → 'Painéis solares'; 'AC Input' → 'Entrada CA'; "
        "'or' → 'ou'; 'Generator' → 'Gerador'; 'Battery' → 'Bateria'; "
        "'AC Output' → 'Saída CA'; 'Laptop' → 'Portátil'; 'Printer' → 'Impressora'; "
        "'TV' → 'TV'; 'Fans' → 'Ventoinhas'; 'Water pump' → 'Bomba de água'. "
        + DIAGRAM_KEEP
    ),
    (4, 3): (
        "This is a rear wiring diagram of an HDSX three-phase inverter. "
        "Translate only these English diagram labels to Portuguese: "
        "'INVERTER' → 'INVERSOR'; 'SOLAR PANELS' → 'PAINÉIS SOLARES'; "
        "'PV COMBINER' → 'COMBINADOR FV'; 'SOLAR CONTROLLER' → 'CONTROLADOR SOLAR'; "
        "'Battery' → 'Bateria'; 'BATTERIES' → 'BATERIAS'; "
        "'3-PHASE LOADS' → 'CARGAS TRIFÁSICAS'; '1-PHASE LOADS' → 'CARGAS MONOFÁSICAS'; "
        "'POWER GRID' → 'REDE ELÉTRICA'; 'Earth Wire (GND)' → 'Fio de terra (GND)'; "
        "'BREAKER' → 'DISJUNTOR'; 'A Phase' → 'Fase A'; 'B Phase' → 'Fase B'; 'C Phase' → 'Fase C'. "
        "Keep 12V200Ah, N, and terminal labels. "
        + DIAGRAM_KEEP
    ),
    (4, 5): (
        "This is a company collage: reception with wall logo, office, laboratory, and exhibition hall. "
        "Translate only the three green English overlay labels to Portuguese: "
        "'Office' → 'Escritório'; 'Laboratory' → 'Laboratório'; 'Exhibition hall' → 'Sala de exposição'. "
        "Keep the wall company names xindun / XINDUN GREEN POWER / Guangdong Xindun Power Technology Co., LTD "
        "and the Chinese wall characters unchanged. Keep people, furniture, certificates, and photos unchanged. "
        "Do not redesign."
    ),
}

IMAGE_SOURCES = [
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091120331497.jpg",
            "alt_pt": "inversor solar off-grid de onda senoidal pura",
            "title_pt": "inversor solar off-grid de onda senoidal pura",
            "stem": "inversor-solar-off-grid-de-onda-senoidal-pura",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/06/21/202506211756314825.png",
            "alt_pt": "inversor de onda senoidal pura",
            "title_pt": "inversor de onda senoidal pura",
            "stem": "inversor-de-onda-senoidal-pura",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/06/21/202506211757093016.png",
            "alt_pt": "inversor solar off-grid",
            "title_pt": "inversor solar off-grid",
            "stem": "inversor-solar-off-grid",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091124155414.jpg",
            "alt_pt": "inversor de onda senoidal pura HU",
            "title_pt": "inversor de onda senoidal pura HU",
            "stem": "inversor-de-onda-senoidal-pura-hu",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091124506499.jpg",
            "alt_pt": "inversor off-grid",
            "title_pt": "inversor de onda senoidal pura",
            "stem": "inversor-off-grid",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091125237036.jpg",
            "alt_pt": "inversor off-grid LU",
            "title_pt": "inversor off-grid LU",
            "stem": "inversor-off-grid-lu",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091125487765.jpg",
            "alt_pt": "inversor trifásico de onda senoidal pura",
            "title_pt": "inversor trifásico de onda senoidal pura",
            "stem": "inversor-trifasico-de-onda-senoidal-pura",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091126518485.jpg",
            "alt_pt": "gerador solar off-grid",
            "title_pt": "gerador solar off-grid",
            "stem": "gerador-solar-off-grid",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/15/202511150928484456.jpg",
            "alt_pt": "definição de horário do inversor solar",
            "title_pt": "definição de horário do inversor solar",
            "stem": "definicao-de-horario-do-inversor-solar",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141154031704.jpg",
            "alt_pt": "inversor solar monofásico em paralelo",
            "title_pt": "inversor solar monofásico em paralelo",
            "stem": "inversor-solar-monofasico-em-paralelo",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141155069284.jpg",
            "alt_pt": "inversor de fase dividida em paralelo",
            "title_pt": "inversor de fase dividida em paralelo",
            "stem": "inversor-de-fase-dividida-em-paralelo",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141155496791.jpg",
            "alt_pt": "inversor trifásico em paralelo",
            "title_pt": "inversor trifásico em paralelo",
            "stem": "inversor-trifasico-em-paralelo",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141157382346.jpg",
            "alt_pt": "inversor bifásico de fase dividida em paralelo",
            "title_pt": "inversor bifásico de fase dividida em paralelo",
            "stem": "inversor-bifasico-de-fase-dividida-em-paralelo",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141159513423.jpg",
            "alt_pt": "definição de horário do inversor",
            "title_pt": "definição de horário do inversor",
            "stem": "definicao-de-horario-do-inversor",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141200562922.jpg",
            "alt_pt": "saída trifásica do inversor solar em paralelo",
            "title_pt": "saída trifásica do inversor solar em paralelo",
            "stem": "saida-trifasica-do-inversor-solar-em-paralelo",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/20251114142133mHRDbI.jpg",
            "alt_pt": "alimentação em fase dividida",
            "title_pt": "alimentação em fase dividida",
            "stem": "alimentacao-em-fase-dividida",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141426036849.jpg",
            "alt_pt": "inversor com alimentação em fase dividida",
            "title_pt": "inversor com alimentação em fase dividida",
            "stem": "inversor-com-alimentacao-em-fase-dividida",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141155069284.jpg",
            "alt_pt": "inversor híbrido com alimentação em fase dividida",
            "title_pt": "inversor híbrido com alimentação em fase dividida",
            "stem": "inversor-hibrido-com-alimentacao-em-fase-dividida",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141427125780.jpg",
            "alt_pt": "inversor LS com alimentação em fase dividida",
            "title_pt": "inversor LS com alimentação em fase dividida",
            "stem": "inversor-ls-com-alimentacao-em-fase-dividida",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141432533866.jpg",
            "alt_pt": "alimentação em fase dividida do inversor",
            "title_pt": "alimentação em fase dividida do inversor",
            "stem": "alimentacao-em-fase-dividida-do-inversor",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141433559083.jpg",
            "alt_pt": "caso de alimentação em fase dividida do inversor",
            "title_pt": "caso de alimentação em fase dividida do inversor",
            "stem": "caso-de-alimentacao-em-fase-dividida-do-inversor",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301436325219.jpg",
            "alt_pt": "inversor híbrido solar",
            "title_pt": "inversor híbrido solar",
            "stem": "inversor-hibrido-solar",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301437478088.jpg",
            "alt_pt": "inversor de energia solar",
            "title_pt": "inversor de energia solar",
            "stem": "inversor-de-energia-solar",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301438298106.jpg",
            "alt_pt": "inversor solar",
            "title_pt": "inversor solar",
            "stem": "inversor-solar",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301439085755.jpg",
            "alt_pt": "inversor híbrido de energia solar",
            "title_pt": "inversor híbrido de energia solar",
            "stem": "inversor-hibrido-de-energia-solar",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2024/10/15/202410151138082598.jpg",
            "alt_pt": "inversor de energia solar em paralelo",
            "title_pt": "inversor de energia solar em paralelo",
            "stem": "inversor-de-energia-solar-em-paralelo",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2024/10/15/202410151159558052.jpg",
            "alt_pt": "saída trifásica do inversor híbrido solar",
            "title_pt": "saída trifásica do inversor híbrido solar",
            "stem": "saida-trifasica-do-inversor-hibrido-solar",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301453378424.jpg",
            "alt_pt": "inversor solar em paralelo",
            "title_pt": "inversor solar em paralelo",
            "stem": "inversor-solar-em-paralelo",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301453241476.jpg",
            "alt_pt": "saída em fase dividida do inversor de energia solar",
            "title_pt": "saída em fase dividida do inversor de energia solar",
            "stem": "saida-em-fase-dividida-do-inversor-de-energia-solar",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301452362924.jpg",
            "alt_pt": "saída trifásica do inversor híbrido solar HU",
            "title_pt": "saída trifásica do inversor híbrido solar HU",
            "stem": "saida-trifasica-do-inversor-hibrido-solar-hu",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301455232457.jpg",
            "alt_pt": "casos de inversor híbrido solar",
            "title_pt": "casos de inversor híbrido solar",
            "stem": "casos-de-inversor-hibrido-solar",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301415354090.jpg",
            "alt_pt": "inversor solar de 25 kw",
            "title_pt": "inversor solar de 25 kw",
            "stem": "inversor-solar-de-25-kw",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301418405169.jpg",
            "alt_pt": "inversor de 25 kw da série WD",
            "title_pt": "inversor de 25 kw da série WD",
            "stem": "inversor-de-25-kw-da-serie-wd",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2024/10/31/202410311109218818.jpg",
            "alt_pt": "inversor solar de 25 kw da série WF",
            "title_pt": "inversor solar de 25 kw da série WF",
            "stem": "inversor-solar-de-25-kw-da-serie-wf",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301419552617.jpg",
            "alt_pt": "inversor solar de 25 kw da série HDSX",
            "title_pt": "inversor solar de 25 kw da série HDSX",
            "stem": "inversor-solar-de-25-kw-da-serie-hdsx",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301420539336.jpg",
            "alt_pt": "aplicações do inversor de 25 kw",
            "title_pt": "aplicações do inversor de 25 kw",
            "stem": "aplicacoes-do-inversor-de-25-kw",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301421321541.jpg",
            "alt_pt": "fabricante de inversores",
            "title_pt": "fabricante de inversores",
            "stem": "fabricante-de-inversores",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301422247905.jpg",
            "alt_pt": "oficina de inversores e carregadores",
            "title_pt": "oficina de inversores e carregadores",
            "stem": "oficina-de-inversores-e-carregadores",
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
