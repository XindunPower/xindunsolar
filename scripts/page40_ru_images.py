#!/usr/bin/env python3
"""Prepare page 40 Russian images.

Listing heroes are index 0 and become featured_media only.
Articles 1 and 4: the listing hero is the second in-article image.
Articles 2 and 3: the listing hero is the first in-article image.
Article 5: the only image is the listing hero and is not repeated in the body.

Duomi gpt-image-2 only for the Malaysia headline, the off-grid wiring labels,
and the Pakistan hybrid headline.
Product studio shots and scene collages have only the logo and casing text:
compress only. Product casing text, port silkscreen and the company logo stay unchanged.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import page21_ru_images as engine  # noqa: E402

PAGE_NUM = 40

_KEEP = (
    "Keep arrows, icons, colors, people, products and the background. "
    "Do not move products or people. Do not add objects or labels that are not already in the image. "
    "Do not redesign the poster. "
    "Do NOT change the xindun logo, Xindun GREEN POWER, GREENPOWER, "
    "product casing text, model numbers, display readings, port silkscreen, CE marks, "
    "Chinese characters, certificates, wall company names, or the URL www.xindun-power.com. "
    "Do not change words printed on inverters such as ALL IN ONE SOLAR GENERATOR, "
    "SOLAR CHARGE CONTROLLER, PV COMBINER BOX, MPPT, HYBRID SOLAR INVERTER, "
    "or battery labels such as XD200-12."
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ru": alt, "title_ru": alt}


U = {
    "offgrid_home": "https://www.xindun-power.com/uploadfile/2023/01/10/202301101431423423.jpg",
    "offgrid_kit": "https://www.xindun-power.com/uploadfile/2023/01/10/202301101433144722.jpg",
    "lanka_globe": "https://www.xindun-power.com/uploadfile/2023/01/10/202301100937352857.jpg",
    "lanka_farm": "https://www.xindun-power.com/uploadfile/2023/01/10/202301100939478966.jpg",
    "my_banner": "https://www.xindun-power.com/uploadfile/2023/01/06/202301061553147920.jpg",
    "my_kit": "https://www.xindun-power.com/uploadfile/2023/01/06/202301061555396818.jpg",
    "wire": "https://www.xindun-power.com/uploadfile/2023/01/06/202301060934228932.jpg",
    "connect_kit": "https://www.xindun-power.com/uploadfile/2023/01/06/202301060931335dhGvb.jpg",
    "pk_banner": "https://www.xindun-power.com/uploadfile/2022/12/07/202212071751474730.jpg",
}

_MY = (
    "A green marketing banner. A large hand holds cardboard icons of a house, wind turbines "
    "and a sun on the left. Several inverters stand on the right. "
    "Translate only the three stacked white headline lines on the left. Keep three lines, white, in the same place. "
    "Line 1 'Power Inverter' → 'Поставщик'. "
    "Line 2 'Supplier' → 'инверторов'. "
    "Line 3 'in Malaysia' → 'в Малайзии'. "
    "Keep the xindun GREENPOWER logo. Do not change the inverters, the hand, the cardboard icons "
    "or text printed on the products. " + _KEEP
)

_WIRE = (
    "A light gray wiring diagram of an off-grid solar system. Blue arrows connect the parts. "
    "Translate only the English diagram labels. Keep each label under or beside the same icon. "
    "'solar panels' → 'солнечные панели'. "
    "'charge controller' → 'контроллер заряда'. "
    "'inverter' → 'инвертор'. "
    "'battery bank' → 'блок аккумуляторов'. "
    "'optional generator' → 'дополнительный генератор'. "
    "'house' → 'дом'. "
    "Keep the xindun GREENPOWER logo. "
    "Do NOT change the word MPPT if it is printed on the orange controller, and do not change "
    "the product photos, sun, panels, batteries, house or generator icons. " + _KEEP
)

_PK = (
    "A product lineup of hybrid inverters in front of a golden financial chart. "
    "An orange headline with a light outline runs across the top. "
    "Translate only that headline. Keep the orange color and the top position. "
    "It may use two lines if one line would cover the inverters. "
    "Line 1 'Hybrid solar inverter with' → 'Гибридный солнечный инвертор'. "
    "Line 2 'MPPT solar charge controller' → 'с контроллером заряда MPPT'. "
    "Keep the xindun logos on the products. "
    "Do NOT change text printed on the inverter casings, displays, or model markings. " + _KEEP
)

DUOMI_BY_URL = {
    U["my_banner"]: _MY,
    U["wire"]: _WIRE,
    U["pk_banner"]: _PK,
}

_OFF = "Как жить без электросети в городе"
_LANKA_POWER = "Цена силового инвертора на Шри-Ланке"
_LANKA_SOLAR = "Цена солнечного инвертора на Шри-Ланке"
_MY_ALT = "Поставщик силовых инверторов в Малайзии"
_CONNECT = "Как подключить солнечную панель к бытовым приборам"
_PK_ALT = "Цена китайского солнечного инвертора в Пакистане в 2022 году"

IMAGE_SOURCES = [
    [
        _im(U["offgrid_kit"], _OFF),
        _im(U["offgrid_home"], _OFF),
    ],
    [
        _im(U["lanka_globe"], _LANKA_POWER),
        _im(U["lanka_farm"], _LANKA_SOLAR),
    ],
    [
        _im(U["my_banner"], _MY_ALT),
        _im(U["my_kit"], _MY_ALT),
    ],
    [
        _im(U["connect_kit"], _CONNECT),
        _im(U["wire"], _CONNECT),
    ],
    [
        _im(U["pk_banner"], _PK_ALT),
    ],
]

IMAGE_LOG = engine.IMAGE_LOG


def prepare_all():
    engine.PAGE_NUM = PAGE_NUM
    engine.DUOMI_BY_URL = DUOMI_BY_URL
    engine.IMAGE_SOURCES = IMAGE_SOURCES
    engine.IMAGE_LOG.clear()
    return engine.prepare_all()


if __name__ == "__main__":
    import json

    prepare_all()
    print(json.dumps(IMAGE_LOG, ensure_ascii=False, indent=2))
