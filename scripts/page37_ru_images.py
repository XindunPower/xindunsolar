#!/usr/bin/env python3
"""Prepare page 37 Russian images.

Listing heroes are index 0 and become featured_media only.
They are the first in-article image on every article and are not repeated in the body.

Duomi gpt-image-2 only for English marketing headlines and diagram labels.
Product lineups, factory floors and the office collage are compressed only.
Product casing text, the xindun / GREENPOWER logo, model numbers, certificates,
Chinese wall names and exhibition signs stay unchanged.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import page21_ru_images as engine  # noqa: E402

PAGE_NUM = 37

_KEEP = (
    "Keep arrows, icons, colors, people, products and the background. "
    "Do not move products or people. Do not add objects or labels that are not already in the image. "
    "Do not redesign the poster. "
    "Do NOT change the xindun logo, Xindun GREEN POWER, GREENPOWER, "
    "product casing text, model numbers, display readings, port silkscreen, CE marks, "
    "Chinese characters, certificates, wall company names, or the URL www.xindun-power.com. "
    "Do not change words printed on the product such as HYBRID SOLAR INVERTER, "
    "SOLAR GENERATOR, ALL IN ONE SOLAR GENERATOR, STORAGE Power Inverter, "
    "or battery model XD200-12."
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ru": alt, "title_ru": alt}


U = {
    "makers": "https://www.xindun-power.com/uploadfile/2023/04/10/202304101033539727.jpg",
    "fac1": "https://www.xindun-power.com/uploadfile/2023/04/10/202304101035392656.jpg",
    "fac2": "https://www.xindun-power.com/uploadfile/2023/04/10/202304101037462284.jpg",
    "offgrid": "https://www.xindun-power.com/uploadfile/2023/04/10/202304100902061506.jpg",
    "office": "https://www.xindun-power.com/uploadfile/2023/04/10/202304100903238226.jpg",
    "diff": "https://www.xindun-power.com/uploadfile/2023/04/01/202304011027173374.jpg",
    "hybrid": "https://www.xindun-power.com/uploadfile/2023/04/08/202304081717256394.jpg",
    "offdiag": "https://www.xindun-power.com/uploadfile/2023/04/07/202304071131589594.jpg",
    "griddiag": "https://www.xindun-power.com/uploadfile/2023/04/07/202304071136148845.jpg",
    "vs": "https://www.xindun-power.com/uploadfile/2023/03/18/202303180903511350.jpg",
    "ess": "https://www.xindun-power.com/uploadfile/2023/03/18/202303180905472651.jpg",
}

_OFFGRID = (
    "A marketing banner. Left side is a blue panel with five stacked headline lines. "
    "Right side is a photo of a white house with rooftop solar panels and a flower garden. "
    "Translate only the five headline lines. Keep five lines, the same colors and the same order. "
    "Line 1 white 'WORKING OF' → 'РАБОТА'. "
    "Line 2 white 'OFF-GRID' → 'АВТОНОМНОЙ'. "
    "Line 3 cyan 'SOLAR' → 'СОЛНЕЧНОЙ'. "
    "Line 4 cyan 'POWER' → 'ЭНЕРГО'. "
    "Line 5 cyan 'SYSTEM' → 'СИСТЕМЫ'. "
    "Keep the xindun GREENPOWER logo. Do not change the house, panels or flowers. " + _KEEP
)

_DIFF = (
    "A blue marketing banner. Two lines of white headline sit above two circular icons: "
    "a black cabin circle and a yellow house-with-power-lines circle. "
    "Translate only the two headline lines. Keep two lines and the white color. "
    "Line 1 'THE DIFFERENCE BETWEEN OFF-' → 'РАЗНИЦА МЕЖДУ АВТОНОМНОЙ'. "
    "Line 2 'GRID & ON-GRID SOLAR ENERGY' → 'И СЕТЕВОЙ СОЛНЕЧНОЙ ЭНЕРГИЕЙ'. "
    "Keep both circular icons, the blue background and the xindun GREENPOWER logo. " + _KEEP
)

_HYBRID = (
    "A product banner: three inverters stand in tall grass under a headline. "
    "Translate only the black headline above the products: "
    "'Off-grid and hybrid inverters' → 'Автономные и гибридные инверторы'. "
    "Keep it one line. "
    "Do NOT change text printed on the products: STORAGE Power Inverter, "
    "SOLAR GENERATOR, HYBRID SOLAR INVERTER, display readings, buttons or logos. " + _KEEP
)

_OFFDIAG = (
    "An orange wiring diagram of an off-grid solar system. Translate only the English labels. "
    "'Sun' → 'Солнце'. "
    "'Solar Panels' → 'Солнечные панели'. "
    "'Optional Generator' → 'Дополнительный генератор'. "
    "'House' → 'Дом'. "
    "'Battery Bank' → 'Батарейный блок'. "
    "The orange title 'Off-Grid Solar System' → 'Автономная солнечная система'. "
    "Keep each label next to the same icon. Keep the orange lines and icons. "
    "Do NOT change text printed on the inverter. Keep the xindun GREENPOWER logo. " + _KEEP
)

_GRIDDIAG = (
    "A purple on-grid wiring diagram. Translate only the English labels. "
    "'PV panels' → 'Панели PV'. "
    "'Inverter(s)' → 'Инвертор(ы)'. "
    "'Distribution board' → 'Распределительный щит'. "
    "'Bi-directional meter' → 'Двунаправленный счётчик'. "
    "'Transmission lines' → 'Линии передачи'. "
    "'Load' → 'Нагрузка'. "
    "Keep each label next to the same icon. Keep the arrows. "
    "Do NOT change STORAGE Power Inverter printed on the white inverter. "
    "Keep the xindun GREENPOWER logo. " + _KEEP
)

_VS = (
    "A split black-and-red comparison banner. Translate only the two pill labels. "
    "The red pill 'Solar Generator' → 'Солнечный генератор'. "
    "The black pill 'Solar Inverter' → 'Солнечный инвертор'. "
    "Keep the large white letters VS unchanged. "
    "Do NOT change product casing text: ALL IN ONE SOLAR GENERATOR, SOLAR GENERATOR, "
    "HYBRID SOLAR INVERTER, displays, buttons or the xindun GREENPOWER logo. " + _KEEP
)

_ESS = (
    "A four-part product collage. Translate only the two green overlay labels. "
    "The green word 'BATTERY' above the two grey batteries → 'АККУМУЛЯТОР'. Keep it one line. "
    "The three-line green label 'MPPT / SOLAR / CONTROLLER' stays three lines: "
    "'MPPT' / 'СОЛНЕЧНЫЙ' / 'КОНТРОЛЛЕР'. "
    "Keep the green arrows. "
    "Do NOT change ALL IN ONE SOLAR GENERATOR on the cabinets, battery model XD200-12, "
    "CE marks, the xindun logo on the batteries, or the xindun GREENPOWER logo. "
    "Do not change the house, the living room or the circuit board. " + _KEEP
)

DUOMI_BY_URL = {
    U["offgrid"]: _OFFGRID,
    U["diff"]: _DIFF,
    U["hybrid"]: _HYBRID,
    U["offdiag"]: _OFFDIAG,
    U["griddiag"]: _GRIDDIAG,
    U["vs"]: _VS,
    U["ess"]: _ESS,
}

IMAGE_SOURCES = [
    [
        _im(U["makers"], "Китайские производители фотоэлектрических инверторов"),
        _im(U["fac1"], "Ведущий китайский производитель инверторов Xindun"),
        _im(U["fac2"], "Ведущий китайский производитель инверторов Xindun"),
    ],
    [
        _im(U["offgrid"], "Как пользоваться солнечной энергией: автономная солнечная система с резервом от сети"),
        _im(U["office"], "Как пользоваться солнечной энергией: сотрудничество с Xindun Power"),
    ],
    [
        _im(U["diff"], "Сетевая солнечная энергия и автономная солнечная энергия"),
        _im(U["hybrid"], "Сетевой, автономный и гибридный солнечный инвертор"),
    ],
    [
        _im(U["offdiag"], "Система автономного солнечного инвертора"),
        _im(U["griddiag"], "Система сетевого фотоэлектрического инвертора"),
    ],
    [
        _im(U["vs"], "Солнечный генератор против солнечного инвертора"),
        _im(U["ess"], "Солнечный генератор против инвертора"),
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
