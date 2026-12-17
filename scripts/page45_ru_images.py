#!/usr/bin/env python3
"""Prepare page 45 Russian images.

Listing heroes are index 0 and become featured_media only.
Article 1: off-grid/on-grid diagram and the ZRS wiring diagram stay in the body.
Article 2: the full ES system diagram stays in the body. The listing crop does not.
Article 3: both wiring diagrams stay in the body. The factory floor is compress-only.
Article 4: the phase-arrow diagram stays in the body. The appliance collage and the
factory/crate collage are compress-only.
Article 5: the DC/AC diagram is the listing hero and stays out of the body.
The installation collage is compress-only and stays in the body.

Duomi gpt-image-2 only where English marketing copy or diagram labels are overlaid.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import page21_ru_images as engine  # noqa: E402

PAGE_NUM = 45

_KEEP = (
    "Keep arrows, icons, colors, products and the background. "
    "Do not move products. Do not add objects or labels that are not already in the image. "
    "Do not redesign the poster. "
    "Do NOT change the xindun logo, Xindun GREEN POWER, GREENPOWER, "
    "product casing text, model numbers, display readings, port silkscreen, CE marks, "
    "or the URL www.xindun-power.com. "
    "Do not change words printed on inverters or batteries such as SOLAR GENERATOR, "
    "STORAGE Power Inverter, XD200-12, or MPPT."
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ru": alt, "title_ru": alt}


U = {
    "a1_hero": "https://www.xindun-power.com/uploadfile/2022/11/21/20221121135826QTuJnI.jpg",
    "a1_diagram": "https://www.xindun-power.com/uploadfile/2022/11/21/202211211151536034.jpeg",
    "a1_zrs": "https://www.xindun-power.com/uploadfile/2022/11/21/202211211340499522.jpeg",
    "a2_hero": "https://www.xindun-power.com/uploadfile/2022/11/29/20221129105343P7DfNA.jpg",
    "a2_body": "https://www.xindun-power.com/uploadfile/2022/11/29/202211291046222643.jpg",
    "a3_hero": "https://www.xindun-power.com/uploadfile/2022/11/22/20221122172010xZvGP4.jpg",
    "a3_diagram": "https://www.xindun-power.com/uploadfile/2022/11/22/202211221653466282.jpg",
    "a3_wiring": "https://www.xindun-power.com/uploadfile/2022/11/22/202211221700002967.jpg",
    "a3_factory": "https://www.xindun-power.com/uploadfile/2022/11/22/202211221704031682.jpg",
    "a4_hero": "https://www.xindun-power.com/uploadfile/2022/11/24/20221124102228wDZ4Gc.jpg",
    "a4_diagram": "https://www.xindun-power.com/uploadfile/2022/11/24/202211241019482244.jpg",
    "a4_use": "https://www.xindun-power.com/uploadfile/2022/11/24/202211241020345338.jpg",
    "a4_factory": "https://www.xindun-power.com/uploadfile/2022/11/24/202211241021263019.jpg",
    "a5_hero": "https://www.xindun-power.com/uploadfile/2022/11/25/202211251026247907.jpg",
    "a5_case": "https://www.xindun-power.com/uploadfile/2022/11/25/202211251029173055.jpg",
}

_SPLIT = (
    "A split diagram: yellow off-grid on the left, green on-grid on the right, "
    "a blue house in each half. Translate only the English overlay labels. "
    "'Off-Grid' → 'Автономная'. 'On-Grid' → 'Сетевая'. "
    "'Solar Panel' → 'Солнечная панель'. 'Inverter' → 'Инвертор'. "
    "'Battery Bank' → 'Аккумуляторы'. 'Generator (Optional)' → 'Генератор (по желанию)'. "
    "'Utility Meter' → 'Счётчик'. 'Grid' → 'Сеть'. "
    "Keep each label under the same icon. Keep the yellow and green backgrounds, "
    "the houses, arrows and icons in the same places. "
    "If a word is cut off at the edge, leave that fragment and do not invent the missing word. "
    + _KEEP
)

_ZRS = (
    "A white wiring diagram with a floor inverter in the center and green icons around it. "
    "Translate only the overlay labels, not words printed on the inverter. "
    "The red headline 'ZRS Inverter' → 'Инвертор ZRS'. Keep ZRS in Latin. "
    "'Power Grid' → 'Электросеть'. 'AC Loads' → 'Нагрузки AC'. Keep AC in Latin. "
    "'Solar Panel' → 'Солнечная панель'. 'Battery' → 'Аккумулятор'. "
    "Do NOT change SOLAR GENERATOR on the inverter casing or the xindun logo. "
    "Do not move the inverter, tower, sun, panels, battery, house or the red dashed arrows. "
    + _KEEP
)

_ES = (
    "A solar-roof system diagram with a white inverter, blue batteries, a meter, "
    "a power tower, a generator and appliances. "
    "Translate only complete English overlay labels. "
    "'Solar Panels' → 'Солнечные панели'. "
    "'Solar On/Off Grid Inverter' → 'Инвертор для сети и автономии'. "
    "'Electric Meter' → 'Электросчётчик'. 'Power Grid' → 'Электросеть'. "
    "'or' → 'или'. 'Generator' → 'Генератор'. "
    "'Batteries' → 'Аккумуляторы'. "
    "'Uninterrupted Power Supply' → 'Бесперебойное питание'. "
    "If a word is cut off at the edge, leave that fragment and do not complete it. "
    "Do NOT change STORAGE Power Inverter on the white unit, XD200-12 on the batteries, "
    "the xindun logo, or GREENPOWER. "
    "Do not move the products, cables, roof or city background. " + _KEEP
)

_SYS = (
    "A system diagram: panels, a tower and a generator on top, an orange controller "
    "and a battery below, a black inverter cabinet on the right, and load photos at the lower right. "
    "Translate only the English overlay labels. Keep the circled numbers ① ② ③. "
    "'Input' → 'Вход', so the three captions become 'Вход ①', 'Вход ②' and 'Вход ③'. "
    "'Solar Panels' → 'Солнечные панели'. 'Solar Input' → 'Солнечный вход'. "
    "'Solar Controller' → 'Солнечный контроллер'. "
    "'Generator Input' → 'Вход генератора'. 'Power Grid Input' → 'Вход сети'. "
    "'Batteries' → 'Аккумуляторы'. 'AC Output' → 'Выход AC'. Keep AC in Latin. "
    "'1 Phase Loads' → 'Нагрузки 1 фазы'. '3 Phase Loads' → 'Нагрузки 3 фаз'. "
    "Do NOT change XD200-12, CE or the xindun mark on the battery, or the LCD graphic. "
    "Do not move the products, wires or photos. " + _KEEP
)

_WIRE = (
    "A rear view of a black inverter cabinet with colored wires, two panel photos, "
    "a battery, a meter, a generator and four motor photos. "
    "Translate only the callout sentences, not letters on the wires and not silkscreen on the terminals. "
    "'AC output switch' → 'Выключатель выхода AC'. Keep AC in Latin. "
    "'AC input switch' → 'Выключатель входа AC'. "
    "'Battery switch' → 'Выключатель аккумулятора'. "
    "'Solar panels1' → 'Солнечные панели 1'. 'Solar panels2' → 'Солнечные панели 2'. "
    "'Battery pack' → 'Блок аккумуляторов'. "
    "'Grid or generator' → 'Сеть или генератор'. "
    "'Single / Three-phase loads' → 'Одно- / трёхфазные нагрузки'. "
    "Keep A, B, C, N, plus and minus exactly as Latin letters and signs. "
    "Do NOT change terminal silkscreen such as BATTERY, AC INPUT, AC OUTPUT, NO or OFF. "
    "Do not move the cabinet, fans, wires or photos. " + _KEEP
)

_PHASE = (
    "A black inverter cabinet with four colored arrows on each side over a solar-panel background. "
    "Translate only the eight overlay labels. Keep each label the same color as its arrow. "
    "'A Phase' → 'Фаза A'. 'B Phase' → 'Фаза B'. 'C Phase' → 'Фаза C'. "
    "'Neutral Wir(N)' → 'Нейтраль (N)'. Keep N in Latin. "
    "There are two copies of each label, left and right. "
    "Do not change the LCD graphic, the cabinet, the wheels or the arrows. " + _KEEP
)

_DCAC = (
    "An isometric diagram: panels, a white inverter, a red generator, batteries, "
    "a power pole and a power strip. "
    "Translate only the yellow name labels. "
    "'Solar Panels' → 'Солнечные панели'. 'Inverter' → 'Инвертор'. "
    "'Generator' → 'Генератор'. 'Utility Grid' → 'Электросеть'. 'Battery' → 'Аккумулятор'. "
    "Keep every DC badge and every AC badge in Latin. "
    "Do NOT change the xindun logo on the inverter. "
    "Do not move the products, cables, sun or pole. " + _KEEP
)

DUOMI_BY_URL = {
    U["a1_hero"]: _SPLIT,
    U["a1_diagram"]: _SPLIT,
    U["a1_zrs"]: _ZRS,
    U["a2_hero"]: _ES,
    U["a2_body"]: _ES,
    U["a3_hero"]: _SYS,
    U["a3_diagram"]: _SYS,
    U["a3_wiring"]: _WIRE,
    U["a4_hero"]: _PHASE,
    U["a4_diagram"]: _PHASE,
    U["a5_hero"]: _DCAC,
}

IMAGE_SOURCES = [
    [
        _im(U["a1_hero"], "Можно ли использовать солнечную панель и инвертор без аккумулятора"),
        _im(U["a1_diagram"], "Автономная и сетевая солнечная система ZRS без аккумулятора"),
        _im(U["a1_zrs"], "Солнечная панель и инвертор ZRS без аккумулятора"),
    ],
    [
        _im(U["a2_hero"], "Как работает гибридный инвертор для сети и автономии"),
        _im(U["a2_body"], "Схема гибридного инвертора ES для сети и автономии"),
    ],
    [
        _im(U["a3_hero"], "Безопасная работа трёхфазного инвертора"),
        _im(U["a3_diagram"], "Схема работы трёхфазного инвертора"),
        _im(U["a3_wiring"], "Схема подключения трёхфазного инвертора"),
        _im(U["a3_factory"], "Завод трёхфазных инверторов"),
    ],
    [
        _im(U["a4_hero"], "Преобразование трёхфазного инвертора в однофазный"),
        _im(U["a4_diagram"], "Схема преобразования трёх фаз в одну"),
        _im(U["a4_use"], "Применение инвертора из трёх фаз в одну"),
        _im(U["a4_factory"], "Производитель инвертора из трёх фаз в одну"),
    ],
    [
        _im(U["a5_hero"], "Как солнечные панели преобразуют постоянный ток в переменный"),
        _im(U["a5_case"], "Пример установки солнечных панелей"),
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
