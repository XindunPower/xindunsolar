#!/usr/bin/env python3
"""Prepare page 39 Russian images.

Listing heroes are index 0 and become featured_media only.
Articles 1–4: the listing hero is the first in-article image.
Article 5: the listing hero is the comparison diagram, the second in-article image.
The listing hero is not repeated in the body.

Duomi gpt-image-2 only for English marketing headlines and diagram labels.
The DC-AC product lineup and the factory floor have only the logo and a URL: compress only.
Product casing text, certificate documents, Chinese signs and the company logo stay unchanged.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import page21_ru_images as engine  # noqa: E402

PAGE_NUM = 39

_KEEP = (
    "Keep arrows, icons, colors, people, products and the background. "
    "Do not move products or people. Do not add objects or labels that are not already in the image. "
    "Do not redesign the poster. "
    "Do NOT change the xindun logo, Xindun GREEN POWER, GREENPOWER, "
    "product casing text, model numbers, display readings, port silkscreen, CE marks, "
    "Chinese characters, certificates, wall company names, or the URL www.xindun-power.com "
    "and xindun-power.com. "
    "Do not change words printed on inverters such as STORAGE, Power Inverter, "
    "MPPT, Solar Charge Controller, or MPPT Solar Charge Controller."
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ru": alt, "title_ru": alt}


U = {
    "adv": "https://www.xindun-power.com/uploadfile/2023/02/28/202302280948074717.jpg",
    "contact": "https://www.xindun-power.com/uploadfile/2023/02/28/202302280950221280.jpg",
    "mpptq": "https://www.xindun-power.com/uploadfile/2023/03/03/202303031454074515.jpg",
    "mpptfac": "https://www.xindun-power.com/uploadfile/2023/03/03/202303031456469473.jpg",
    "brand": "https://www.xindun-power.com/uploadfile/2023/03/04/202303041145068240.jpg",
    "maker": "https://www.xindun-power.com/uploadfile/2023/03/04/202303041146284813.jpg",
    "dcac": "https://www.xindun-power.com/uploadfile/upload/2022-01/08/HowtochooseDCtoACinvertermanufacturer.jpg",
    "dcacfac": "https://www.xindun-power.com/uploadfile/upload/2022-01/08/dctoacinvertermanufacturer.jpg",
    "standalone": "https://www.xindun-power.com/uploadfile/2023/02/04/202302041049248230.jpg",
    "compare": "https://www.xindun-power.com/uploadfile/2023/02/04/20230204104618T4hs78.jpg",
}

_ADV = (
    "A collage: factory photos on the left, an orange headline banner, and a five-slice pie "
    "around a solar-panel photo on the right. "
    "Translate only the orange headline and the five pie labels. Keep the same places and colors. "
    "Orange headline, two lines: "
    "'The advantages of XINDUN' → 'Преимущества завода'. "
    "'Power Solar Inverter Factory' → 'инверторов XINDUN Power'. "
    "Pie labels, one short line each: "
    "'Service and support' → 'Сервис и поддержка'. "
    "'Factory price' → 'Цена завода'. "
    "'Characteristics' → 'Характеристики'. "
    "'Durability' → 'Долговечность'. "
    "'Warranty' → 'Гарантия'. "
    "Keep the xindun GREENPOWER logo. Do not change the factory photos, workers, inverters "
    "or the solar panels in the pie. " + _KEEP
)

_CONTACT = (
    "An orange marketing banner. Solar panels sit along the bottom and a yellow sun is on the right. "
    "Translate only the three white headline lines. Keep three lines and the white color. "
    "Line 1 'Contact XINDUN Factory' → 'Свяжитесь с заводом XINDUN'. "
    "Line 2 'for high-quality' → 'за качественными'. "
    "Line 3 'solar solutions' → 'солнечными решениями'. "
    "Keep the xindun GREENPOWER logo. Do not change the panels, sun or orange background. " + _KEEP
)

_MPPTQ = (
    "A split banner: a light-bulb graphic and solar panels on the left, five inverter products on the right. "
    "Translate only the four stacked black headline words on the left. Keep four lines. "
    "Line 1 'WHAT IS' → 'ЧТО ТАКОЕ'. "
    "Line 2 'MPPT IN' → 'MPPT В'. "
    "Line 3 'SOLAR' → 'СОЛНЕЧНОМ'. "
    "Line 4 'INVERTER' → 'ИНВЕРТОРЕ'. "
    "Keep the xindun GREENPOWER logo. "
    "Do NOT change text printed on the products: MPPT, Solar Charge Controller, "
    "MPPT Solar Charge Controller, displays or ports. " + _KEEP
)

_MPPTFAC = (
    "A factory photo of a yellow-inverter production line, with a small inset photo at the lower right. "
    "A dark blue caption crosses the photo. "
    "Translate only that caption. Keep two lines, dark blue, in the same place. "
    "Line 1 'XINDUN Power-professional' → 'XINDUN Power — профессиональный'. "
    "Line 2 'manufacturer of MPPT solar inverter' → 'производитель инверторов MPPT'. "
    "Keep the xindun GREENPOWER logo. Do not change the workers, yellow inverters, "
    "the inset photo or Chinese signs. " + _KEEP
)

_BRAND = (
    "A green and white marketing banner. A white hexagon with a sun, arrow and panel icons is on the right. "
    "Translate only the three red headline lines. Keep three lines and the red color. "
    "Line 1 'Which brand' → 'Какая марка'. "
    "Line 2 'is best for' → 'лучше всего для'. "
    "Line 3 'solar inverter?' → 'солнечного инвертора?'. "
    "Keep the red URL www.xindun-power.com unchanged. Keep the xindun GREENPOWER logo. "
    "Do not change the hexagon, icons, green triangles or orange curves. " + _KEEP
)

_MAKER = (
    "A collage: factory and showroom photos, four inverters, and five gold certificate frames along the bottom. "
    "A white headline with a dark outline sits on the right factory photo. "
    "Five short captions sit under the five frames. "
    "Translate only that headline and those five captions. "
    "Do not change text inside the certificate documents, including Chinese characters, "
    "CE marks, stamps, 'Test Report' printed on a certificate, or 检验报告. "
    "Headline, three lines: "
    "'XINDUN Power' → 'XINDUN Power'. "
    "'solar inverter' → 'производитель'. "
    "'manufacturer' → 'солнечных инверторов'. "
    "Captions under the frames, one short line each: "
    "'Business license' → 'Бизнес-лицензия'. "
    "'ISO certificate' → 'Сертификат ISO'. "
    "'CE certificate' → 'Сертификат CE'. "
    "'TUV certificate' → 'Сертификат TUV'. "
    "'Test report' → 'Протокол испытаний'. "
    "Keep the logo badge, including the English slogan 'keep power on' and the Chinese characters "
    "in that badge. Do not change product casing text, people or the photos. " + _KEEP
)

_STAND = (
    "A white wiring diagram titled in green. Translate only the title and the diagram labels. "
    "Keep DC and AC as DC and AC. Keep the green icons, arrows and the inverter photo. "
    "Title 'Stand Alone Pv System' → 'Автономная ФЭ-система'. "
    "'Solar Irradiation' → 'Солнечное излучение'. "
    "'Solar PV Panels' → 'Солнечные ФЭ-панели'. "
    "'Battery Storage' → 'Аккумулятор'. "
    "'Solar off-grid Inverter' → 'Автономный инвертор'. "
    "'Distribution Box' → 'Распредщит'. "
    "'AC Load' → 'Нагрузка AC'. "
    "'Gross Energy Meter' → 'Счётчик энергии'. "
    "Keep the xindun GREENPOWER logo. Do not change text printed on the inverter. " + _KEEP
)

_COMPARE = (
    "A light blue comparison diagram. Left side is on-grid, right side is off-grid, VS in the center. "
    "Translate only the two titles and the component labels. Keep VS as VS. "
    "Keep the icons, wires, house, tower, batteries and the inverter photos. "
    "Left title 'ON-GRID SOLAR SYSTEM' → 'СЕТЕВАЯ СОЛНЕЧНАЯ СИСТЕМА'. "
    "Right title 'OFF-GRID SOLAR SYSTEM' → 'АВТОНОМНАЯ СОЛНЕЧНАЯ СИСТЕМА'. "
    "'Utility Grid' → 'Электросеть'. "
    "'Net Meter' → 'Нетто-счётчик'. "
    "Both 'Home' labels → 'Дом'. "
    "Both 'Inverter' labels → 'Инвертор'. "
    "'Solar Panel' → 'Солнечная панель'. "
    "'Battery Bank' → 'Батарея'. "
    "Keep the xindun GREENPOWER logo. Do not change text printed on the inverters. " + _KEEP
)

DUOMI_BY_URL = {
    U["adv"]: _ADV,
    U["contact"]: _CONTACT,
    U["mpptq"]: _MPPTQ,
    U["mpptfac"]: _MPPTFAC,
    U["brand"]: _BRAND,
    U["maker"]: _MAKER,
    U["standalone"]: _STAND,
    U["compare"]: _COMPARE,
}

_FACTORY_ALT = "Завод солнечных инверторов XINDUN"
_MPPT_ALT = "Что такое солнечный инвертор MPPT"
_BRAND_ALT = "Какая марка лучше всего подходит для солнечного инвертора"

IMAGE_SOURCES = [
    [
        _im(U["adv"], _FACTORY_ALT),
        _im(U["contact"], _FACTORY_ALT),
    ],
    [
        _im(U["mpptq"], _MPPT_ALT),
        _im(U["mpptfac"], _MPPT_ALT),
    ],
    [
        _im(U["brand"], _BRAND_ALT),
        _im(U["maker"], _BRAND_ALT),
    ],
    [
        _im(U["dcac"], "Как выбрать производителя инверторов DC-AC"),
        _im(U["dcacfac"], "Производитель инверторов DC-AC"),
    ],
    [
        _im(U["compare"], "Разница между автономной и сетевой фотоэлектрической системой"),
        _im(U["standalone"], "Автономная фотоэлектрическая система"),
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
