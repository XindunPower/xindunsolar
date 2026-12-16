#!/usr/bin/env python3
"""Prepare page 44 Russian images.

Listing heroes are index 0 and become featured_media only.
Article 1: the only image is the 5 kW system banner.
Article 2: listing hero is the PWM/MPPT product banner (second in-article image).
The numbered wiring diagram stays in the body.
Article 3: the only image is the DC-to-AC diagram.
Article 4: listing hero is the standby-generator banner. The ESS product photo
stays in the body and is compress-only (casing text, no marketing sentence).
Article 5: listing hero is the 600x400 three-system diagram and is not in the
article HTML. The 700x525 diagram stays in the body.

Duomi gpt-image-2 only where English marketing copy or diagram labels are overlaid.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import page21_ru_images as engine  # noqa: E402

PAGE_NUM = 44

_KEEP = (
    "Keep arrows, icons, colors, products and the background. "
    "Do not move products. Do not add objects or labels that are not already in the image. "
    "Do not redesign the poster. "
    "Do NOT change the xindun logo, Xindun GREEN POWER, GREENPOWER, "
    "product casing text, model numbers, display readings, port silkscreen, CE marks, "
    "or the URL www.xindun-power.com. "
    "Do not change words printed on inverters such as ALL IN ONE SOLAR GENERATOR, "
    "MPPT Solar Charge Controller, Solar Charge Controller, XD200-12, or MPPT."
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ru": alt, "title_ru": alt}


U = {
    "a1": "https://www.xindun-power.com/uploadfile/2022/12/14/202212141756002664.jpg",
    "a2_diagram": "https://www.xindun-power.com/uploadfile/2022/12/13/202212130847176205.jpg",
    "a2_hero": "https://www.xindun-power.com/uploadfile/2022/12/13/202212130851504030.jpg",
    "a3": "https://www.xindun-power.com/uploadfile/2022/12/09/202212090937248864.jpg",
    "a4_hero": "https://www.xindun-power.com/uploadfile/2022/12/05/202212051743328776.jpg",
    "a4_ess": "https://www.xindun-power.com/uploadfile/2022/11/26/202211261453016316.jpg",
    "a5_hero": "https://www.xindun-power.com/uploadfile/2022/12/01/20221201174542Tv8cKV.jpg",
    "a5_body": "https://www.xindun-power.com/uploadfile/2022/12/01/202212011737082271.png",
}

_A1 = (
    "A house with rooftop panels on the left and a product lineup on the right. "
    "Translate only the blue headline over the roof. "
    "'5KW Solar Power System' → 'Солнечная энергосистема 5 кВт'. "
    "Keep it one line, blue, and in the same place. Keep 5 and кВт. "
    "Do NOT change the xindun GREENPOWER logo, ALL IN ONE SOLAR GENERATOR on the white cabinet, "
    "or XD200-12 on the batteries. Do not move the house, panels, cables or inverter. " + _KEEP
)

_A2_DIAGRAM = (
    "A light-blue wiring diagram with seven numbered red badges. "
    "Translate only the black labels next to those badges. Keep every red number. "
    "'1 Solar Panels' → '1 Солнечные панели'. "
    "'2 Charge Controller' → '2 Контроллер заряда'. "
    "'3 Battery Bank' → '3 Аккумуляторы'. "
    "'4 Inverter' → '4 Инвертор'. "
    "'5 House' → '5 Дом'. "
    "'6 Utility Meter' → '6 Счётчик'. "
    "'7 Utility Grid' → '7 Электросеть'. "
    "Keep each label beside the same icon. "
    "Do NOT change MPPT printed on the orange controller. "
    "Do not move the sun, panels, batteries, house, meter, power lines or arrows. " + _KEEP
)

_A2_HERO = (
    "Controllers and inverters standing on solar panels under a sunset. "
    "Translate only the white headline at the upper left. Two lines, same place. "
    "Line 1 'PWM/MPPT solar controller' → 'Солнечный контроллер PWM/MPPT'. "
    "Line 2 '10A–200A' stays '10A–200A'. Keep PWM, MPPT, 10A and 200A in Latin. "
    "Do NOT change words printed on the products, including MPPT Solar Charge Controller "
    "and Solar Charge Controller, or the xindun GREENPOWER logo. "
    "Do not move the products or the panels. " + _KEEP
)

_A3 = (
    "A white diagram: panels and a battery on the left, a blue inverter in the center, "
    "appliances on the right, and a red 12V-to-240V arrow. "
    "Translate only the overlay labels, not words printed on the products. "
    "The red headline 'DC To AC Inverter' → 'Инвертор DC в AC'. Keep DC and AC in Latin. "
    "'Solar Panel' → 'Солнечная панель'. "
    "The caption beside the orange unit 'Solar Charge Controller' → 'Контроллер заряда'. "
    "'Battery' → 'Аккумулятор'. "
    "'DC & AC Appliances' → 'Приборы DC и AC'. Keep DC and AC in Latin. "
    "'12V' → '12 В'. '240V' → '240 В'. Keep 12 and 240. "
    "Do NOT change MPPT or other words printed on the orange controller or the blue inverter. "
    "Do not move the products, icons or the red arrow. " + _KEEP
)

_A4 = (
    "A day-and-night product banner. "
    "Translate only two overlays. "
    "The white headline 'Standby Solar Generator' → 'Резервный солнечный генератор'. "
    "Keep it white and centered. Two lines are allowed only if one line would run off the image. "
    "The small black label 'AC Grid' → 'Сеть AC'. Keep AC in Latin and keep the label on the pole. "
    "Do NOT change ALL IN ONE SOLAR GENERATOR on the cabinets or the xindun logo. "
    "Do not move the products, panels, house, moon or power lines. " + _KEEP
)

_DIAGRAM_LABELS = (
    "'Off-Grid Solar System' → 'Автономная солнечная система'. "
    "'On-Grid Solar System' → 'Сетевая солнечная система'. "
    "'Hybrid Solar System' → 'Гибридная солнечная система'. "
    "'Solar Panel' → 'Солнечная панель'. "
    "'Inverter' → 'Инвертор'. "
    "'Battery Bank' → 'Аккумуляторы'. "
    "'Home/Office/School' → 'Дом/офис/школа'. "
    "'Power Grid' → 'Электросеть'. "
    "'Utility Meter' → 'Счётчик'. "
)

_A5_HERO = (
    "A three-band diagram: yellow off-grid on the top left, green on-grid on the top right, "
    "orange hybrid across the bottom. "
    "Translate only English labels that are already visible. Do not add a label that is not in the image. "
    + _DIAGRAM_LABELS
    + "Keep the yellow, green and orange bands, the cartoon houses, arrows and icons in the same places. "
    + _KEEP
)

_A5_BODY = (
    "A wider three-band diagram: yellow off-grid, green on-grid, orange hybrid. "
    "The hybrid band shows a battery bank and a house label. "
    "Translate only the English labels that are already printed. "
    + _DIAGRAM_LABELS
    + "Keep the yellow, green and orange bands, the cartoon houses, arrows and icons in the same places. "
    "Do not add objects. " + _KEEP
)

DUOMI_BY_URL = {
    U["a1"]: _A1,
    U["a2_diagram"]: _A2_DIAGRAM,
    U["a2_hero"]: _A2_HERO,
    U["a3"]: _A3,
    U["a4_hero"]: _A4,
    U["a5_hero"]: _A5_HERO,
    U["a5_body"]: _A5_BODY,
}

IMAGE_SOURCES = [
    [
        _im(U["a1"], "Сколько энергии вырабатывает солнечная система на 5 кВт"),
    ],
    [
        _im(U["a2_hero"], "Солнечный контроллер заряда MPPT/PWM 10 А–200 А"),
        _im(U["a2_diagram"], "Принцип работы контроллера заряда MPPT"),
    ],
    [
        _im(U["a3"], "Как преобразовать 12 В постоянного тока в 240 В переменного"),
    ],
    [
        _im(U["a4_hero"], "Резервный солнечный генератор Xindun"),
        _im(U["a4_ess"], "Домашний резервный солнечный генератор ESS"),
    ],
    [
        _im(U["a5_hero"], "Различия между автономным, сетевым и гибридным инвертором"),
        _im(U["a5_body"], "Разница между автономным, сетевым и гибридным инвертором"),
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
