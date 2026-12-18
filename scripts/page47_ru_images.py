#!/usr/bin/env python3
"""Prepare page 47 Russian images.

Listing heroes are index 0 and become featured_media only.

Article 1: the listing hero is a product photo with SOLAR INVERTER on the
casing and a prohibition symbol, no English marketing sentence. Compress-only.
The first in-article photo is the same scene as a different file and stays in
the body, also compress-only. The second in-article image is a wiring diagram
with English labels, so Duomi translates those labels. SOLAR INVERTER on the
face, the display and the Chinese characters on the refrigerator stay.
Article 2: the lineup is the listing hero and the first in-article image.
Product casing and the wall name xindun GREENPOWER stay. Compress-only, and
it is not repeated in the body. The factory floor stays in the body.
The xindun GREENPOWER logo is not marketing copy. Compress-only.
Article 3: the only image is the listing hero. The green line "Work without
battery" is marketing copy, so Duomi translates it. The logo, SOLAR INVERTER
on the casing and the prohibition symbol stay. The body has no image.
Article 4: the only image is the listing hero. The green badge "3-Phase" is
marketing copy, so Duomi translates it. 3KW-160KW stays as the power range.
The logo and the cabinets stay. The body has no image.
Article 5: the only image is a product lineup. STORAGE Power Inverter is
casing text. The logo stays. Compress-only. The body has no image.

Duomi gpt-image-2 only where English marketing copy or diagram labels are overlaid.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import page21_ru_images as engine  # noqa: E402

PAGE_NUM = 47

_DIAGRAM = (
    "A wiring diagram on a white background: roof panels on the left, one tall inverter "
    "in the center, a generator and a power pylon on the right, and a laptop, a refrigerator "
    "and a television along the bottom. Red dotted lines stay where they are. "
    "Translate only these English labels, each in the same place: "
    "'Solar Panels' → 'Солнечные панели'; "
    "'PV and the mains complementary storage inverter' → 'Накопительный инвертор, дополняющий ФЭ и сеть'; "
    "'Generator' → 'Генератор'; "
    "'or' → 'или'; "
    "'Power Grid' → 'Электросеть'; "
    "'AC Loads' → 'Нагрузки AC'. "
    "Keep each label on the same number of lines if it already wraps. "
    "Do NOT change SOLAR INVERTER printed on the inverter face, the blue display, the buttons, "
    "the vents, the wheels, or the Chinese characters on the refrigerator. "
    "Do not add objects. Do not redesign the diagram."
)

_NO_BATTERY = (
    "A product photo: solar panels on the left and one tall inverter on the right, "
    "with a red prohibition sign over a small battery. "
    "Translate only the green overlay words. They are two lines: "
    "'Work without' → 'Работает без' and 'battery' → 'аккумулятора'. "
    "Keep the green color and the same place. "
    "Do NOT change the xindun logo, GREENPOWER, or SOLAR INVERTER printed on the inverter. "
    "Do not change the display, buttons, vents, wheels, panels or the prohibition sign. "
    "Do not add objects. Do not redesign the photo."
)

_THREE_PHASE = (
    "A product photo: five black inverter cabinets in front of solar panels. "
    "Translate only the upper green badge: '3-Phase' → '3 фазы'. "
    "Keep that badge green, short, and in the same place. "
    "Do NOT change the lower green badge '3KW-160KW'. "
    "Do NOT change the xindun logo or GREENPOWER. "
    "Do not move the cabinets, the panels, the sky or the wheels. "
    "Do not add objects. Do not redesign the photo."
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ru": alt, "title_ru": alt}


U = {
    "a1_hero": "https://www.xindun-power.com/uploadfile/upload/2021-11/29/solarinverterwithoutbattery.jpg",
    "a1_photo": "https://www.xindun-power.com/uploadfile/upload/2021-11/29/solarinverterwithoutbattery-d8cb6.jpg",
    "a1_diagram": "https://www.xindun-power.com/uploadfile/upload/2021-11/29/Howtousesolarinverterwithoutbattery.jpg",
    "a2_hero": "https://www.xindun-power.com/uploadfile/upload/2022-03/01/top10solarinvertermanufacturersintheworld.jpg",
    "a2_factory": "https://www.xindun-power.com/uploadfile/upload/2022-03/01/top10solarinvertermanufacturersintheworld2021.jpg",
    "a3": "https://www.xindun-power.com/uploadfile/upload/2022-02/25/nobatterysolarpowersystem.jpg",
    "a4": "https://www.xindun-power.com/uploadfile/upload/2022-02/23/whatistheuseofinvertertriphaseoffgrid.jpg",
    "a5": "https://www.xindun-power.com/uploadfile/upload/2022-02/19/Whatisasplitphasesolarinverter-b6a49.jpg",
}

DUOMI_BY_URL = {
    U["a1_diagram"]: _DIAGRAM,
    U["a3"]: _NO_BATTERY,
    U["a4"]: _THREE_PHASE,
}

IMAGE_SOURCES = [
    [
        _im(U["a1_hero"], "Как использовать солнечный инвертор без аккумулятора"),
        _im(U["a1_photo"], "Солнечный инвертор без аккумулятора"),
        _im(U["a1_diagram"], "Схема солнечного инвертора без аккумулятора"),
    ],
    [
        _im(U["a2_hero"], "Топ-10 производителей солнечных инверторов в мире"),
        _im(U["a2_factory"], "Топ-10 производителей солнечных инверторов в мире в 2021 году"),
    ],
    [
        _im(U["a3"], "Солнечная энергосистема без аккумулятора и автономный солнечный инвертор без аккумулятора"),
    ],
    [
        _im(U["a4"], "Для чего нужен трёхфазный автономный инвертор"),
    ],
    [
        _im(U["a5"], "Что такое зарядный инвертор с расщеплённой фазой"),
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
