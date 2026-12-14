#!/usr/bin/env python3
"""Prepare page 42 Russian images.

Listing heroes are index 0 and become featured_media only.
Article 1: listing hero is the sunset product lineup (first in-article image).
Article 2: listing hero is the pure-sine collage (second in-article image).
Article 3: listing hero is the HDSX factory banner (second in-article image).
Article 4: listing hero is the PWM/MPPT lineup (second in-article image).
Article 5: listing hero is the price banner (first in-article image).

Duomi gpt-image-2 only where English marketing copy or diagram labels are overlaid.
The two product lineups in article 1 and the article 5 kit photo are compress-only:
logos, casing text (ALL IN ONE SOLAR GENERATOR) and hardware labels stay unchanged.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import page21_ru_images as engine  # noqa: E402

PAGE_NUM = 42

_KEEP = (
    "Keep arrows, icons, colors, products and the background. "
    "Do not move products. Do not add objects or labels that are not already in the image. "
    "Do not redesign the poster. "
    "Do NOT change the xindun logo, Xindun GREEN POWER, GREENPOWER, "
    "product casing text, model numbers, display readings, port silkscreen, CE marks, "
    "or the URL www.xindun-power.com. "
    "Do not change words printed on inverters such as ALL IN ONE SOLAR GENERATOR or MPPT."
)

_ONLY = (
    "The reference is one flat diagram and nothing else. "
    "Fill the whole frame with that same diagram, edge to edge, same colors and layout. "
    "Do not add people, inverters, booths, buildings, scenery, logos, certificates, or any object "
    "that is not already in the reference. Do not redesign the diagram into a poster."
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ru": alt, "title_ru": alt}


U = {
    "a1_hero": "https://www.xindun-power.com/uploadfile/2022/12/19/202212191631111166.png",
    "a1_line": "https://www.xindun-power.com/uploadfile/2022/12/19/202212191634104156.png",
    "a2_wave": "https://www.xindun-power.com/uploadfile/2022/12/16/202212161507164387.jpg",
    "a2_hero": "https://www.xindun-power.com/uploadfile/2022/12/16/202212161511043384.jpg",
    "a3_wire": "https://www.xindun-power.com/uploadfile/2022/12/15/202212151102525544.jpg",
    "a3_hero": "https://www.xindun-power.com/uploadfile/2022/12/15/202212151109332588.jpg",
    "a4_diag": "https://www.xindun-power.com/uploadfile/2022/12/13/202212130905502708.jpg",
    "a4_hero": "https://www.xindun-power.com/uploadfile/2022/12/13/202212130910393085.jpg",
    "a5_hero": "https://www.xindun-power.com/uploadfile/2023/01/04/202301040932459482.jpg",
    "a5_kit": "https://www.xindun-power.com/uploadfile/2023/01/04/202301041046096188.jpg",
}

_WAVE = (
    _ONLY + " A gray chart with a smooth sine wave above a stepped wave. "
    "Translate only the four English labels. Keep the curves, the arrows and the gray background. "
    "The vertical axis word 'CURRENT' → 'ТОК'. "
    "The upper red label 'PURE SINE WAVE' → 'ЧИСТАЯ СИНУСОИДА'. "
    "The lower red label 'MODIFIED SINE WAVE' → 'МОДИФИЦИРОВАННАЯ СИНУСОИДА'. "
    "The bottom axis word 'TIME' → 'ВРЕМЯ'. "
    "Keep the two wave names red and the axis words gray. "
    "If a Russian label is long, make the type slightly smaller so it stays on one line "
    "and does not cover the curves."
)

_PURE = (
    "A four-part collage: a blue inverter on orange, two green waveforms, and a blue panel "
    "with white words and a white sine drawing. "
    "Translate only the two white lines on the blue panel. Keep them white and centered in that panel. "
    "Line 1 'PURE SINE WAVE' → 'ЧИСТАЯ СИНУСОИДА'. "
    "Line 2 'INVERTER' → 'ИНВЕРТОР'. "
    "Two lines in the same blue panel, same places. "
    "Do not change the inverter, the green waveforms, the orange field or the white sine drawing. "
    "Do not change any text printed on the inverter. " + _KEEP
)

_WIRE = (
    _ONLY + " A wiring diagram: solar array, charger, battery rack, grid pylon, house, "
    "generator and a black inverter cabinet. "
    "Translate only the English labels. Keep each label next to the same icon. "
    "Keep the black cabinet photo and the red and black wires. "
    "Title 'HDSX series Three Phase inverter' → 'Трёхфазный инвертор серии HDSX'. "
    "Keep the line '30KW-64KW' unchanged, including the Latin letters. "
    "'Grid' → 'Сеть'. "
    "'AC Loads' → 'Нагрузки AC'. "
    "'AC Output' → 'Выход AC'. "
    "'Grid Input' → 'Вход сети'. "
    "'Solar Panel' → 'Солнечная панель'. "
    "'Solar Charger' → 'Солнечное ЗУ'. "
    "'Generator Input' → 'Вход генератора'. "
    "If a label is long, make the type slightly smaller so it does not cover the drawings."
)

_HDSX = (
    "Black inverter cabinets in a factory hall. "
    "Translate only the white headline above the cabinets. Keep it white and centered. "
    "'HDSX Three Phase Inverter' → 'Трёхфазный инвертор HDSX'. "
    "Two white lines are allowed only if one line would cover the cabinets. "
    "Keep the green badge '3KW-160KW' unchanged, including the Latin letters KW. "
    "Do not change the cabinets, the displays or the factory. " + _KEEP
)

_DIAG = (
    _ONLY + " A cartoon solar system: sun, blue panels, orange controller, white inverter, "
    "green meter, house, pylon and two batteries. "
    "Translate only the black labels. Keep each label next to the same object. "
    "'SOLAR PANELS' → 'СОЛНЕЧНЫЕ ПАНЕЛИ'. "
    "'CHARGE CONTROLLER' → 'КОНТРОЛЛЕР ЗАРЯДА'. "
    "'INVERTER' → 'ИНВЕРТОР'. "
    "'METER' → 'СЧЁТЧИК'. "
    "'UTILITY GRID' → 'ЭЛЕКТРОСЕТЬ'. "
    "'BATTERY BANK' → 'БЛОК АКБ'. "
    "Keep the wires. If a label is long, make the type slightly smaller so it stays "
    "above the same object and does not cover it."
)

_PWM = (
    "Charge controllers and inverters standing on solar panels under a blue sky. "
    "Translate only the overlay on the right. "
    "Keep 'PWM/MPPT' unchanged. "
    "'Solar controller' → 'Солнечный контроллер'. "
    "Keep the yellow badge '10A-200A' unchanged. "
    "White words stay white. The yellow badge stays yellow. "
    "Two lines for 'Солнечный контроллер' are allowed if one line would overflow the sky. "
    "Do NOT change MPPT or other words printed on the product casings, the displays, "
    "or the xindun GREENPOWER logo. Do not move the products or the panels. " + _KEEP
)

_PRICE = (
    "A house with rooftop solar panels and a product kit at the lower left. "
    "Translate only the dark headline on the beige band across the middle. "
    "Keep that beige band. "
    "'HOW MUCH IS A SOLAR POWER SYSTEM' → 'СКОЛЬКО СТОИТ СОЛНЕЧНАЯ ЭНЕРГОСИСТЕМА'. "
    "Two lines on the same beige band are allowed if one line would run off the band. "
    "Keep the words dark blue. "
    "Keep the xindun GREENPOWER logo. "
    "Do not change the house, the panels, the furniture or the product kit. "
    "Do not change words printed on the inverter or the gray box. " + _KEEP
)

DUOMI_BY_URL = {
    U["a2_wave"]: _WAVE,
    U["a2_hero"]: _PURE,
    U["a3_wire"]: _WIRE,
    U["a3_hero"]: _HDSX,
    U["a4_diag"]: _DIAG,
    U["a4_hero"]: _PWM,
    U["a5_hero"]: _PRICE,
}

_A1 = "Назначение силового инвертора"
_A1B = "Назначение силового инвертора"
_A2H = "Инвертор чистой синусоиды Xindun DA"
_A2B = "Инверторы чистой синусоиды эффективнее модифицированной синусоиды"
_A3H = "Трёхфазный инвертор HDSX, солнечный инвертор 50 кВт"
_A3B = "Как подключить инвертор на 50 кВт"
_A4H = "Назначение контроллера заряда MPPT/PWM 10A-200A в солнечной панели"
_A4B = "Назначение контроллера заряда в солнечной панели"
_A5H = "Сколько стоит солнечная энергосистема"
_A5B = "Сколько стоит солнечная система"

IMAGE_SOURCES = [
    [
        _im(U["a1_hero"], _A1),
        _im(U["a1_line"], _A1B),
    ],
    [
        _im(U["a2_hero"], _A2H),
        _im(U["a2_wave"], _A2B),
    ],
    [
        _im(U["a3_hero"], _A3H),
        _im(U["a3_wire"], _A3B),
    ],
    [
        _im(U["a4_hero"], _A4H),
        _im(U["a4_diag"], _A4B),
    ],
    [
        _im(U["a5_hero"], _A5H),
        _im(U["a5_kit"], _A5B),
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
