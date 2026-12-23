#!/usr/bin/env python3
"""Prepare page 52 Russian images.

Listing heroes are index 0 and become featured_media only.

Article 1: the listing hero is the three-phase hybrid wiring diagram. Duomi
translates the English diagram labels. The second image is a 100KW marketing
banner and also uses Duomi. The logo stays.
Article 2: the listing hero is the MPPT wiring diagram. Duomi translates the
English labels. The open-inverter photo is compress-only; MPPT is a callout
abbreviation and the URL stays.
Article 3: the listing hero is a product photo with a waveform and no English
overlay. Compress-only. The home wiring diagram uses Duomi for the English labels.
Article 4: the listing hero is the 3 phase UPS banner. Duomi translates the
English overlay and keeps 3KW-160KW. The factory floor is compress-only.
Article 5: the listing hero is the reception photo. Compress-only; the Chinese
wall name stays. The Johannesburg aerial photo, factory floor and assembly
photo are compress-only. The manufacturer infographic uses Duomi.

Duomi gpt-image-2 only where English marketing copy or diagram labels are overlaid.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import page21_ru_images as engine  # noqa: E402

PAGE_NUM = 52

_KEEP = (
    "Keep arrows, wires, icons, products, colors and the background. "
    "Do not move products. Do not add objects or labels that are not already in the image. "
    "Do not redesign the poster. "
    "Do NOT change the xindun logo, GREENPOWER, product casing text, model numbers, "
    "display readings, port silkscreen, CE marks, certificates, "
    "or the URL https://www.xindun-power.com."
)

_A1_DIAGRAM = (
    "This is a white wiring diagram. A black three-phase inverter stands in the center, "
    "a transmission tower and generator on the left, solar panels and a battery at the bottom, "
    "and four load boxes on the right. Translate only these English overlay labels: "
    "'Power Grid' → 'Электросеть'; "
    "'Generator' → 'Генератор'; "
    "'or' → 'или'; "
    "'Three Phase Hybrid Solar Inverter' → 'Трёхфазный гибридный солнечный инвертор'; "
    "'Single Phase Loads' → 'Однофазные нагрузки'; "
    "'Household Device' → 'Бытовые приборы'; "
    "'Office Equipment' → 'Офисное оборудование'; "
    "'Industrial Equipment' → 'Промышленное оборудование'; "
    "'Three-phase loads' → 'Трёхфазные нагрузки'; "
    "'Solar Panels' → 'Солнечные панели'; "
    "'Batteries' → 'Аккумуляторы'. "
    "Keep the red arrows, sun, tower, generator, inverter, battery and appliance icons. "
    "Do NOT change the inverter display or the battery casing. Do not redesign the diagram. "
    + _KEEP
)

_A1_BANNER = (
    "This is a marketing banner: a black inverter cabinet on the right over a city rooftop "
    "and blue sky. Translate only the English overlay on the left, keeping the same place, "
    "color and bullet layout: "
    "'30000 hours of trouble-free operation inverter manufacturers' → "
    "'30000 часов бесперебойной работы производители инверторов'; "
    "'100KW hybrid solar inverter' → 'Гибридный солнечный инвертор 100KW'; "
    "'Pure sine wave output' → 'Выход чистой синусоиды'; "
    "'Built in PWM or MPPT charge controller' → 'Встроенный контроллер заряда PWM или MPPT'; "
    "'Three phase off grid solar inverter' → 'Трёхфазный автономный солнечный инвертор'. "
    "Keep 100KW, PWM and MPPT. Do NOT change the xindun GREENPOWER logo or the inverter "
    "cabinet, display or vents. Do not redesign the banner. " + _KEEP
)

_A2_DIAGRAM = (
    "This is a white wiring diagram of a white inverter seen from the back, two batteries "
    "on the left, two solar-panel groups on the right, a grid/generator below left and "
    "appliances below right. Translate only these English overlay labels: "
    "'Batteries' → 'Аккумуляторы'; "
    "'Power Grid' → 'Электросеть'; "
    "'or' → 'или'; "
    "'Generator' → 'Генератор'; "
    "'Solar Panels 2' → 'Солнечные панели 2'; "
    "'Solar Panels 1' → 'Солнечные панели 1'; "
    "'AC Input' → 'Вход AC'; "
    "'AC Output' → 'Выход AC'; "
    "'AC Loads' → 'Нагрузки AC'. "
    "Keep the label PE unchanged. Keep the red and blue wires, fans, suns and appliances. "
    "Do NOT change the xindun GREENPOWER logo, the battery casing text, or any text printed "
    "on the inverter rear panel. Do not redesign the diagram. " + _KEEP
)

_A3_DIAGRAM = (
    "This is a white home wiring diagram. A blue inverter stands in the center, appliances "
    "on the left, solar panels on the upper right, a battery bank below and a power tower "
    "on the lower right. Translate only these English overlay labels: "
    "'TV' → 'ТВ'; "
    "'Lighting' → 'Освещение'; "
    "'Washing machine' → 'Стиральная машина'; "
    "'Air conditioning' → 'Кондиционер'; "
    "'Laptop' → 'Ноутбук'; "
    "'Battery bank' → 'Блок аккумуляторов'; "
    "'Solar panels' → 'Солнечные панели'; "
    "'AC INPUT' → 'ВХОД AC'; "
    "'Power grid' → 'Электросеть'. "
    "Keep the black wires, arrows, appliance icons, inverter and battery. "
    "Do NOT change the inverter display or casing. Do not redesign the diagram. " + _KEEP
)

_A4_BANNER = (
    "This is a white marketing banner of stacked black UPS cabinets on the left and a "
    "refrigerator, washing machine and microwave on the right, joined by a black cable. "
    "Translate only these English overlay texts: "
    "'3 pahse ups' → 'Трёхфазный ИБП'; "
    "'3-Phase' → '3 фазы'; "
    "'Website:' → 'Сайт:'. "
    "Keep the green badge '3KW-160KW' unchanged. Keep the URL "
    "https://www.xindun-power.com unchanged. "
    "Do NOT change the xindun GREENPOWER logo, the UPS displays, or the appliance photos. "
    "Do not redesign the banner. " + _KEEP
)

_A5_INFO = (
    "This is a marketing infographic: solar panels and sky behind a lineup of inverters "
    "and controllers on the right. Translate only the English overlay on the left, keeping "
    "the same boxes, numbers and layout: "
    "'15+ YEARS MANUFACTURE EXPERIENCE' → '15+ ЛЕТ ОПЫТА ПРОИЗВОДСТВА'; "
    "'200W-200KW Off Grid Solar Inverter Manufacturer.' → "
    "'Производитель автономных солнечных инверторов 200W-200KW.'; "
    "'Our products have obtained CE, TUV, Test Report Quality Certificate.' → "
    "'Наши изделия получили CE, TUV, сертификат качества Test Report.'; "
    "'Production line' → 'Производственная линия'; "
    "'Senior R & D engineers' → 'Старшие инженеры НИОКР'; "
    "'Oversea warehouse' → 'Зарубежный склад'. "
    "Keep OEM, ODM, 15+, 7,000m², 20+, 6+, 200W-200KW, CE, TUV and Test Report. "
    "Do NOT change product casing text, displays, or model markings. "
    "Do not redesign the infographic. " + _KEEP
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ru": alt, "title_ru": alt}


U = {
    "a1_hero": "https://www.xindun-power.com/uploadfile/upload/2021-12/31/100kwsolarinverter-b9673.jpg",
    "a1_banner": "https://www.xindun-power.com/uploadfile/upload/2021-12/31/100kwhybridsolarinverterpriceinbangladesh-75562.jpg",
    "a2_hero": "https://www.xindun-power.com/uploadfile/upload/2021-12/31/Mpptsolarinverter-0d025.jpg",
    "a2_mppt": "https://www.xindun-power.com/uploadfile/upload/2021-12/31/Whatismpptsolarinverter.jpg",
    "a3_hero": "https://www.xindun-power.com/uploadfile/upload/2021-12/15/Whyneedpuresinewaveinverter.jpg",
    "a3_diagram": "https://www.xindun-power.com/uploadfile/upload/2021-12/15/Whydoineedapuresinewaveinverter.jpg",
    "a4_hero": "https://www.xindun-power.com/uploadfile/upload/2021-12/31/3phaseupsmanufacturers.jpg",
    "a4_factory": "https://www.xindun-power.com/uploadfile/upload/2021-12/31/Howtochoose3phaseupsmanufacturers.jpg",
    "a5_city": "https://www.xindun-power.com/uploadfile/upload/2021-12/25/invertersforsalejohannesburg.jpg",
    "a5_hero": "https://www.xindun-power.com/uploadfile/upload/2021-12/10/Lookingforcompaniesinjhbsouththatsellsinverters.jpg",
    "a5_info": "https://www.xindun-power.com/uploadfile/upload/2021-12/28/companiesinjhbsouththatsellsinverters.jpg",
    "a5_factory": "https://www.xindun-power.com/uploadfile/upload/2021-12/25/jhbsouthinverters.jpg",
    "a5_assembly": "https://www.xindun-power.com/uploadfile/upload/2021-12/25/inverters.jpg",
}

DUOMI_BY_URL = {
    U["a1_hero"]: _A1_DIAGRAM,
    U["a1_banner"]: _A1_BANNER,
    U["a2_hero"]: _A2_DIAGRAM,
    U["a3_diagram"]: _A3_DIAGRAM,
    U["a4_hero"]: _A4_BANNER,
    U["a5_info"]: _A5_INFO,
}

IMAGE_SOURCES = [
    [
        _im(U["a1_hero"], "Солнечный инвертор 100 кВт"),
        _im(U["a1_banner"], "Цена гибридного солнечного инвертора 100 кВт в Бангладеш"),
    ],
    [
        _im(U["a2_hero"], "Солнечный инвертор MPPT"),
        _im(U["a2_mppt"], "Что такое солнечный инвертор MPPT"),
    ],
    [
        _im(U["a3_hero"], "Зачем нужен инвертор чистой синусоиды"),
        _im(U["a3_diagram"], "Почему мне нужен инвертор чистой синусоиды"),
    ],
    [
        _im(U["a4_hero"], "Производители трёхфазных ИБП"),
        _im(U["a4_factory"], "Как выбрать производителей трёхфазных ИБП"),
    ],
    [
        _im(U["a5_hero"], "Ищем компании на юге Йоханнесбурга, которые продают инверторы"),
        _im(U["a5_city"], "Инверторы на продажу в Йоханнесбурге"),
        _im(U["a5_info"], "Компании на юге Йоханнесбурга, которые продают инверторы"),
        _im(U["a5_factory"], "Инверторы на юге Йоханнесбурга"),
        _im(U["a5_assembly"], "Инверторы"),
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
