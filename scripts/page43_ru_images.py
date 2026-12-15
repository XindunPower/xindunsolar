#!/usr/bin/env python3
"""Prepare page 43 Russian images.

Listing heroes are index 0 and become featured_media only.
Article 1: listing hero is the living-room load diagram (first in-article image).
The installation collage stays in the body and is compress-only.
Article 2: listing hero is the product banner (second in-article image).
The roof collage stays in the body.
Articles 3–5: the only image is the listing hero.

Duomi gpt-image-2 only where English marketing copy is overlaid.
The article 1 installation collage, the ESS product shot and the inverter-and-battery
lineup are compress-only: logos and casing text stay unchanged.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import page21_ru_images as engine  # noqa: E402

PAGE_NUM = 43

_KEEP = (
    "Keep arrows, icons, colors, products and the background. "
    "Do not move products. Do not add objects or labels that are not already in the image. "
    "Do not redesign the poster. "
    "Do NOT change the xindun logo, Xindun GREEN POWER, GREENPOWER, "
    "product casing text, model numbers, display readings, port silkscreen, CE marks, "
    "or the URL www.xindun-power.com. "
    "Do not change words printed on inverters such as ALL IN ONE SOLAR GENERATOR, "
    "MPPT Solar Charge Controller, HYBRID SOLAR INVERTER, SOLAR GENERATOR, or XD200-12."
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ru": alt, "title_ru": alt}


U = {
    "a1_hero": "https://www.xindun-power.com/uploadfile/2022/12/06/202212061658085480.jpg",
    "a1_app": "https://www.xindun-power.com/uploadfile/2022/12/31/202212311804184376.jpg",
    "a2_roof": "https://www.xindun-power.com/uploadfile/2022/12/30/202212300958068249.jpg",
    "a2_hero": "https://www.xindun-power.com/uploadfile/2022/12/30/202212300853399469.jpg",
    "a3_hero": "https://www.xindun-power.com/uploadfile/2022/12/29/202212291439458484.jpg",
    "a4_hero": "https://www.xindun-power.com/uploadfile/2022/12/27/202212270934166574.png",
    "a5_hero": "https://www.xindun-power.com/uploadfile/2022/12/16/202212160848027025.jpg",
}

_LOADS = (
    "A living room with a white inverter on the left and four green labels on the right, "
    "joined by green lines. Translate only the white overlay words. "
    "The words on the floor 'HOME INVERTER >1000W' → 'ДОМАШНИЙ ИНВЕРТОР >1000 ВТ'. "
    "Keep the greater-than sign and the number 1000. "
    "The top green label 'ONE 100W REFRIGERATOR' → 'ОДИН ХОЛОДИЛЬНИК 100 ВТ'. "
    "The next green label 'FIVE 10W LAMPS' → 'ПЯТЬ ЛАМП ПО 10 ВТ'. "
    "The next green label 'A 50W NOTEBOOK' → 'НОУТБУК 50 ВТ'. "
    "The bottom green label '800W WATER PUMP' → 'НАСОС 800 ВТ'. "
    "Keep each Russian line inside the same green label, next to the same picture. "
    "If a line is long, make the type slightly smaller so it stays inside that label "
    "and does not cover the refrigerator, the lamps, the laptop or the pump. "
    "Keep the green labels green and the floor words white. "
    "Do not change the inverter, the room, the furniture or the xindun logo on the inverter. "
    + _KEEP
)

_ROOF = (
    "A five-photo collage under one black headline. "
    "Translate only that black headline above the photos. "
    "'Install Solar Power System For Home' → 'Установка солнечной энергосистемы для дома'. "
    "Keep the words black and centered. Two lines are allowed only if one line would run off the image. "
    "Do not change the five photos, the workers, the roofs, the house, the panels or the white inverter. "
    "Do not add a logo or a green band. " + _KEEP
)

_KIT = (
    "A product lineup standing on solar panels, with a green band across the bottom. "
    "Translate only the white words on that green band. "
    "'Solar Power System For Home' → 'Солнечная энергосистема для дома'. "
    "Keep the words white and on the same green band. "
    "Two lines on that band are allowed if one line would run off the band. "
    "Do NOT change the xindun logo or any words printed on the products, "
    "including MPPT Solar Charge Controller and ALL IN ONE SOLAR GENERATOR. "
    "Do not move the products, the panels or the cables. " + _KEEP
)

_TYPES = (
    "Inverters standing in a flower field in front of solar panels. "
    "Translate only the two green lines on the left, over the panels. "
    "Line 1 'HOME INVERTER' → 'ДОМАШНИЙ ИНВЕРТОР'. "
    "Line 2 'TYPES' → 'ТИПЫ'. "
    "Keep both lines green and in the same place. "
    "Two lines only, same stack. "
    "Do NOT change the xindun GREENPOWER logo or ALL IN ONE SOLAR GENERATOR on the white cabinet. "
    "Do not move the products, the panels or the field. " + _KEEP
)

DUOMI_BY_URL = {
    U["a1_hero"]: _LOADS,
    U["a2_roof"]: _ROOF,
    U["a2_hero"]: _KIT,
    U["a3_hero"]: _TYPES,
}

IMAGE_SOURCES = [
    [
        _im(U["a1_hero"], "Как выбрать инвертор для дома"),
        _im(U["a1_app"], "Применение инвертора для дома"),
    ],
    [
        _im(U["a2_hero"], "Солнечная энергосистема для дома"),
        _im(U["a2_roof"], "Установка солнечной энергосистемы для дома"),
    ],
    [
        _im(U["a3_hero"], "Типы домашних инверторов Xindun"),
    ],
    [
        _im(U["a4_hero"], "Солнечный генератор ESS, лучший инвертор на рынке"),
    ],
    [
        _im(U["a5_hero"], "Комплект инвертора и аккумулятора Xindun"),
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
