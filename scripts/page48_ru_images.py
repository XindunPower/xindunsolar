#!/usr/bin/env python3
"""Prepare page 48 Russian images.

Listing heroes are index 0 and become featured_media only.

Article 1: the listing hero is the first in-article wiring diagram. English
labels are translated by Duomi. The xindun GREENPOWER logo stays. The second
diagram has only AC/DC badges and a site URL, so it is compress-only and stays
in the body.
Article 2: the listing hero is a product photo of three cabinets with only a
site URL. Compress-only, and it is not repeated in the body. The factory floor
stays in the body. The logo is not marketing copy. Compress-only.
Article 3: the listing hero is a factory floor with the logo. Compress-only.
The product lineup stays in the body. STORAGE Power Inverter is casing text.
The logo and the site URL stay. Compress-only.
Article 4: the only image is the listing hero. English switch and load labels
are translated by Duomi. The logo and the cabinet stay. The body has no image.
Article 5: the listing hero is the load infographic with English captions.
Duomi translates those captions. It is not repeated in the body. The hybrid
wiring diagram stays in the body; Duomi translates its English labels.

Duomi gpt-image-2 only where English marketing copy or diagram labels are overlaid.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import page21_ru_images as engine  # noqa: E402

PAGE_NUM = 48

_DIAGRAM_BEST = (
    "A wiring diagram on a white background: a solar panel on the left, a battery, "
    "a power pylon and a generator above, one white inverter in the center, and three "
    "load boxes on the right. Red dashed arrows stay where they are. "
    "Translate only these English labels, each in the same place: "
    "'Power Grid' → 'Электросеть'; "
    "'or' → 'или'; "
    "'Generator' → 'Генератор'; "
    "'Soar Panel 300W' → 'Солнечная панель 300 Вт'; "
    "'(10PCS)' → '(10 шт.)'; "
    "'Battery 100AH' → 'Аккумулятор 100 А·ч'; "
    "'(4PCS)' → '(4 шт.)'; "
    "'Solar inverter' → 'Солнечный инвертор'; "
    "'(1PCS)' → '(1 шт.)'; "
    "'AC Loads' → 'Нагрузки AC'; "
    "'Household Device' → 'Бытовые приборы'; "
    "'Office Equipment' → 'Офисная техника'; "
    "'Industrial Equipment' → 'Промышленное оборудование'. "
    "Keep each label on the same number of lines if it already wraps. "
    "Do NOT change the xindun logo or GREENPOWER, the inverter display, or the "
    "small appliance icons. Do not add objects. Do not redesign the diagram."
)

_DIAGRAM_3PHASE = (
    "A wiring diagram: an open black inverter cabinet at the top, two batteries "
    "at the lower left, a grid pylon and a generator in the lower center, and "
    "pumps and motors at the lower right. Colored wires stay where they are. "
    "Translate only these English labels, each in the same place: "
    "'AC output switch' → 'Выключатель выхода AC'; "
    "'AC input switch' → 'Выключатель входа AC'; "
    "'Battery switch' → 'Выключатель аккумулятора'; "
    "'Battery' → 'Аккумулятор'; "
    "'Grid or generator' → 'Сеть или генератор'; "
    "'Three phase loads' → 'Трёхфазные нагрузки'. "
    "Keep each label on the same number of lines if it already wraps. "
    "Do NOT change the xindun logo or GREENPOWER, the cabinet interior, the "
    "breakers, or the wires. Do not add objects. Do not redesign the diagram."
)

_LOADS_10KVA = (
    "A two-row infographic on a white background. The top row shows a bulb, a TV, "
    "a kettle, a rice cooker and an oven on the left, a blue arrow, and a black "
    "inverter cabinet on the right. The bottom row shows a washer, a refrigerator "
    "and an air conditioner on the left, a blue arrow, and the same black cabinet. "
    "Translate only these red English captions, each in the same place: "
    "'10KVA pure resistive loads' → 'Чисто резистивные нагрузки 10 кВА'; "
    "'10KVA power inverter' → 'Силовой инвертор 10 кВА'; "
    "'10KVA inductive load' → 'Индуктивная нагрузка 10 кВА'; "
    "'>25kva solar power inverter' → 'Солнечный силовой инвертор >25 кВА'. "
    "Keep the red color, the arrows, and every appliance and cabinet. "
    "Do not add objects. Do not redesign the infographic."
)

_DIAGRAM_HYBRID = (
    "A wiring diagram on a white background: a power pylon and a generator on the "
    "left, solar panels below them, a black inverter cabinet in the center, a "
    "battery under the cabinet, and four load boxes on the right. Red arrows stay "
    "where they are. Translate only these English labels, each in the same place: "
    "'Power Grid' → 'Электросеть'; "
    "'or' → 'или'; "
    "'Generator' → 'Генератор'; "
    "'Solar Panels' → 'Солнечные панели'; "
    "'Three Phase Hybrid Solar Inverter' → 'Трёхфазный гибридный солнечный инвертор'; "
    "'Batteries' → 'Аккумуляторы'; "
    "'Single Phase Loads' → 'Однофазные нагрузки'; "
    "'Household Device' → 'Бытовые приборы'; "
    "'Office Equipment' → 'Офисная техника'; "
    "'Industrial Equipment' → 'Промышленное оборудование'; "
    "'Three-phase loads' → 'Трёхфазные нагрузки'. "
    "Keep each label on the same number of lines if it already wraps. "
    "Do NOT change the inverter display, buttons, vents, wheels, or the appliance "
    "icons. Do not add objects. Do not redesign the diagram."
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ru": alt, "title_ru": alt}


U = {
    "a1_hero": "https://www.xindun-power.com/uploadfile/upload/2022-02/16/whatisthebestinverter.jpg",
    "a1_diagram": "https://www.xindun-power.com/uploadfile/upload/2022-02/16/whatisthebestinverterforsolarpanels.jpg",
    "a2_hero": "https://www.xindun-power.com/uploadfile/upload/2022-02/16/3phaseigbtinverter.jpg",
    "a2_factory": "https://www.xindun-power.com/uploadfile/upload/2022-02/16/igbtinvertertechnology.jpg",
    "a3_hero": "https://www.xindun-power.com/uploadfile/upload/2022-02/12/famousinvertercompany.jpg",
    "a3_lineup": "https://www.xindun-power.com/uploadfile/upload/2022-02/12/powerinvertercompany.jpg",
    "a4": "https://www.xindun-power.com/uploadfile/upload/2022-02/18/whichsolarinvertercanpower3phase-e30bc.jpg",
    "a5_hero": "https://www.xindun-power.com/uploadfile/upload/2022-02/17/10kvapowerinverter.jpg",
    "a5_diagram": "https://www.xindun-power.com/uploadfile/upload/2022-02/17/whatcan10kvainverterpower-51904.jpg",
}

DUOMI_BY_URL = {
    U["a1_hero"]: _DIAGRAM_BEST,
    U["a4"]: _DIAGRAM_3PHASE,
    U["a5_hero"]: _LOADS_10KVA,
    U["a5_diagram"]: _DIAGRAM_HYBRID,
}

IMAGE_SOURCES = [
    [
        _im(U["a1_hero"], "Какой инвертор лучше всего подходит для солнечных панелей"),
        _im(U["a1_diagram"], "Лучший инвертор для солнечных панелей"),
    ],
    [
        _im(U["a2_hero"], "Трёхфазный IGBT-инвертор"),
        _im(U["a2_factory"], "Технология IGBT-инвертора"),
    ],
    [
        _im(U["a3_hero"], "Известная компания инверторов"),
        _im(U["a3_lineup"], "Компания силовых инверторов"),
    ],
    [
        _im(U["a4"], "Какой солнечный инвертор может питать 3 фазы"),
    ],
    [
        _im(U["a5_hero"], "Силовой инвертор 10 кВА"),
        _im(U["a5_diagram"], "Что может питать инвертор 10 кВА"),
    ],
]

IMAGE_LOG = engine.IMAGE_LOG


def prepare_all():
    engine.PAGE_NUM = PAGE_NUM
    engine.DUOMI_BY_URL = DUOMI_BY_URL
    engine.IMAGE_SOURCES = IMAGE_SOURCES
    engine.IMAGE_LOG.clear()
    engine.USED_FILE_STEMS.clear()
    return engine.prepare_all()


if __name__ == "__main__":
    import json

    prepare_all()
    print(json.dumps(IMAGE_LOG, ensure_ascii=False, indent=2))
