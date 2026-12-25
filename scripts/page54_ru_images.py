#!/usr/bin/env python3
"""Prepare page 54 Russian images.

Listing heroes are index 0 and become featured_media only.

Article 1: the listing hero is a product photo of a three-phase inverter,
batteries and cables on solar panels. Compress-only; XD200-12 casing stays.
The battery-count diagram uses Duomi for 48vdc / 4 pcs 12v and the matching
96vdc and 192vdc labels. The xindun GREENPOWER logo stays.
Article 2: the listing hero is a hybrid wiring diagram and uses Duomi for
the English labels. Product casing stays. The open-inverter photo with the
MPPT inset is compress-only; MPPT is a technical callout, not a marketing
headline.
Article 3: both images are product photos of charge controllers. Compress-only.
SOLAR and MPPT Solar Charge Controller casing text stays.
Article 4: the listing hero and the in-article image are the same lineup
banner with the English line «Pure sine wave inverter / Solar charge
controller». Both URLs use Duomi. The Chinese line, STORAGE casing and
displays stay. The listing URL is not the in-article URL, so the body keeps
the in-article image.
Article 5: the listing hero is a kitchen photo of a three-phase cabinet.
Compress-only. The rear wiring diagram uses Duomi for the English switch,
battery, grid and load labels.

Duomi gpt-image-2 only where English marketing copy or diagram labels are overlaid.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import page21_ru_images as engine  # noqa: E402

PAGE_NUM = 54

_KEEP = (
    "Keep arrows, wires, icons, products, colors and the background. "
    "Do not move products. Do not add objects or labels that are not already in the image. "
    "Do not redesign the poster. "
    "Do NOT change the xindun logo, GREENPOWER, product casing text, model numbers, "
    "display readings, port silkscreen, CE marks, certificates, "
    "or the URL https://www.xindun-power.com."
)

_A1_DIAGRAM = (
    "This is a gray brick-wall diagram of three black inverter cabinets above groups of "
    "light-blue batteries. Translate only these English overlay labels: "
    "'48vdc' → '48 В DC'; "
    "'96vdc' → '96 В DC'; "
    "'192vdc' → '192 В DC'; "
    "'4 pcs 12v' → '4 шт. 12 В'; "
    "'8 pcs 12v' → '8 шт. 12 В'; "
    "'16 pcs 12v' → '16 шт. 12 В'. "
    "Keep the green arrows, the three cabinets, the battery groups and the brick background. "
    "Do NOT change the battery casing text XD200-12 or the xindun GREENPOWER logo. "
    "Do not redesign the diagram. " + _KEEP
)

_A2_WIRING = (
    "This is a white wiring diagram of a hybrid solar inverter. A transmission tower and "
    "generator are on the left, solar panels at the lower left, a white inverter in the "
    "center, a black battery below it, and three load boxes on the right. Translate only "
    "these English overlay labels: "
    "'Power Grid' → 'Электросеть'; "
    "'or' → 'или'; "
    "'Generator' → 'Генератор'; "
    "'Hybrid Solar Inverter' → 'Гибридный солнечный инвертор'; "
    "'AC Loads' → 'Нагрузки AC'; "
    "'Household Device' → 'Бытовые приборы'; "
    "'Office Equipment' → 'Офисное оборудование'; "
    "'Industrial Equipment' → 'Промышленное оборудование'; "
    "'Solar Panels' → 'Солнечные панели'; "
    "'Batteries' → 'Аккумуляторы'. "
    "Keep AC. Do NOT change the inverter display, the battery casing, or any product labels "
    "printed on the hardware. Do not redesign the diagram. " + _KEEP
)

_A4_BANNER = (
    "This is a product-lineup banner of black, white, orange and blue inverters and "
    "controllers on a blue lower band. Translate only the white English overlay on the "
    "blue band: 'Pure sine wave inverter / Solar charge controller' → "
    "'Инвертор чистой синусоиды / Солнечный контроллер заряда'. "
    "Keep the Chinese overlay 逆变器 / 太阳能控制器 unchanged. "
    "Do NOT change product displays, STORAGE casing text, warning triangles, or logos. "
    "Do not redesign the banner. " + _KEEP
)

_A5_WIRING = (
    "This is a white rear-panel wiring diagram of a black three-phase inverter cabinet. "
    "Two batteries are at the lower left, a grid-or-generator box in the lower center, "
    "and a three-phase load box on the lower right. Translate only these English overlay "
    "labels: "
    "'AC output switch' → 'Выключатель выхода AC'; "
    "'AC input switch' → 'Выключатель входа AC'; "
    "'Battery switch' → 'Выключатель аккумулятора'; "
    "'Battery' → 'Аккумулятор'; "
    "'Grid or generator' → 'Сеть или генератор'; "
    "'Three-phase load' → 'Трёхфазная нагрузка'. "
    "Keep AC, the colored wires, fans, breakers and the cabinet. "
    "Do NOT change any text printed on the inverter or the batteries. "
    "Do not redesign the diagram. " + _KEEP
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ru": alt, "title_ru": alt}


U = {
    "a1_hero": "https://www.xindun-power.com/uploadfile/upload/2021-12/04/10KWsolarsystem3phase.jpg",
    "a1_diagram": "https://www.xindun-power.com/uploadfile/upload/2021-12/23/solarsystem3phase.jpg",
    "a2_hero": "https://www.xindun-power.com/uploadfile/upload/2021-12/01/hybridinverter.jpg",
    "a2_mppt": "https://www.xindun-power.com/uploadfile/upload/2021-12/01/differencebetweensolarinverterandhybridinverter.jpg",
    "a3_hero": "https://www.xindun-power.com/uploadfile/upload/2021-12/14/solarchargecontrollers.jpg",
    "a3_mppt": "https://www.xindun-power.com/uploadfile/upload/2021-12/14/Differenttypesofsolarchargecontrollers-24714.jpg",
    "a4_hero": "https://www.xindun-power.com/uploadfile/upload/2020-11/17/qiaonima-c5461.jpg",
    "a4_body": "https://www.xindun-power.com/uploadfile/upload/2020-11/17/qiaonima-ac03d.jpg",
    "a5_hero": "https://www.xindun-power.com/uploadfile/upload/2021-12/03/threephaseinverter-26509.jpg",
    "a5_wiring": "https://www.xindun-power.com/uploadfile/upload/2021-12/03/Howthreephaseinverterworks-b623c.jpg",
}

DUOMI_BY_URL = {
    U["a1_diagram"]: _A1_DIAGRAM,
    U["a2_hero"]: _A2_WIRING,
    U["a4_hero"]: _A4_BANNER,
    U["a4_body"]: _A4_BANNER,
    U["a5_wiring"]: _A5_WIRING,
}

IMAGE_SOURCES = [
    [
        _im(U["a1_hero"], "Трёхфазная солнечная система 10 кВт"),
        _im(U["a1_diagram"], "Трёхфазная солнечная система"),
    ],
    [
        _im(U["a2_hero"], "Гибридный солнечный инвертор"),
        _im(U["a2_mppt"], "Разница между солнечным инвертором и гибридным инвертором"),
    ],
    [
        _im(U["a3_hero"], "Солнечные контроллеры заряда"),
        _im(U["a3_mppt"], "Разные типы солнечных контроллеров заряда"),
    ],
    [
        _im(U["a4_hero"], "Технические характеристики силового инвертора (2)"),
        _im(U["a4_body"], "Технические характеристики силового инвертора (2)"),
    ],
    [
        _im(U["a5_hero"], "Трёхфазный инвертор"),
        _im(U["a5_wiring"], "Как работает трёхфазный инвертор"),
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
