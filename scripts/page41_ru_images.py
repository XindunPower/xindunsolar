#!/usr/bin/env python3
"""Prepare page 41 Russian images.

Listing heroes are index 0 and become featured_media only.
Article 1: listing hero is the first in-article image.
Article 2: listing hero is the 15 kW system banner, not a table cell.
Article 3: listing hero is the battery-storage banner (second in-article image).
Article 4: listing hero is the controller lineup (second in-article image).
Article 5: the only image is the listing hero and is not repeated in the body.

Duomi gpt-image-2 only where English marketing copy or diagram labels are overlaid.
Product studio shots, panel photos, cables and connectors are compress-only.
Product casing text (PV COMBINER BOX, MPPT SOLAR CONTROLLER, XD200-12, HYBRID),
logos and the company name on the cardboard box stay unchanged.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import page21_ru_images as engine  # noqa: E402

PAGE_NUM = 41

_KEEP = (
    "Keep arrows, icons, colors, people, products and the background. "
    "Do not move products or people. Do not add objects or labels that are not already in the image. "
    "Do not redesign the poster. "
    "Do NOT change the xindun logo, Xindun GREEN POWER, GREENPOWER, "
    "product casing text, model numbers, display readings, port silkscreen, CE marks, "
    "Chinese characters, certificates, wall company names, or the URL www.xindun-power.com. "
    "Do not change words printed on inverters such as ALL IN ONE SOLAR GENERATOR, "
    "MPPT SOLAR CONTROLLER, MPPT Solar Charge Controller, PV COMBINER BOX, HYBRID, "
    "or battery labels such as XD200-12."
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ru": alt, "title_ru": alt}


U = {
    "office": "https://www.xindun-power.com/uploadfile/2023/01/05/202301050836061342.jpg",
    "small_office": "https://www.xindun-power.com/uploadfile/2023/01/05/202301051055572428.jpg",
    "sys15": "https://www.xindun-power.com/uploadfile/2022/12/30/202212301729451550.jpg",
    "wd_front": "https://www.xindun-power.com/uploadfile/2022/12/30/202212301132501912.png",
    "warranty3": "https://www.xindun-power.com/uploadfile/2022/12/30/202212301133498822.png",
    "wd_back": "https://www.xindun-power.com/uploadfile/2022/12/30/202212301134172875.png",
    "mppt": "https://www.xindun-power.com/uploadfile/2022/12/30/202212301135311761.png",
    "warranty10": "https://www.xindun-power.com/uploadfile/2022/12/30/202212301341128728.png",
    "panel": "https://www.xindun-power.com/uploadfile/2022/12/30/202212301341534972.png",
    "panel_field": "https://www.xindun-power.com/uploadfile/2022/12/30/202212301342144212.png",
    "combiner": "https://www.xindun-power.com/uploadfile/2022/12/30/202212301345105254.png",
    "vdc": "https://www.xindun-power.com/uploadfile/2022/12/30/202212301345401802.png",
    "battery": "https://www.xindun-power.com/uploadfile/2022/12/30/202212301346371018.png",
    "roofs": "https://www.xindun-power.com/uploadfile/2022/12/30/202212301348445706.png",
    "places": "https://www.xindun-power.com/uploadfile/2022/12/30/202212301349186532.png",
    "checklist": "https://www.xindun-power.com/uploadfile/2022/12/30/202212301349472439.png",
    "cables": "https://www.xindun-power.com/uploadfile/2022/12/30/202212301351521102.png",
    "optional": "https://www.xindun-power.com/uploadfile/2022/12/30/202212301352148183.png",
    "mc4": "https://www.xindun-power.com/uploadfile/2022/12/30/202212301352326063.png",
    "home": "https://www.xindun-power.com/uploadfile/2022/12/31/202212311440576348.jpg",
    "storage": "https://www.xindun-power.com/uploadfile/2022/12/31/202212311443396499.jpg",
    "factory": "https://www.xindun-power.com/uploadfile/2023/01/04/202301041755302290.jpg",
    "maker": "https://www.xindun-power.com/uploadfile/2023/01/03/202301031020069982.jpg",
    "hybrid": "https://www.xindun-power.com/uploadfile/2022/12/27/202212271339108785.png",
}

_OFFICE = (
    "A wide office interior with inverters in the foreground. "
    "Translate only the green headline across the middle. Keep it green and centered. "
    "One line if it fits: 'BEST INVERTER FOR OFFICE USE' → 'ЛУЧШИЙ ИНВЕРТОР ДЛЯ ОФИСА'. "
    "Two centered green lines are allowed only if one line would cover the desks. "
    "Keep the xindun GREENPOWER logo. Do not change the inverters, desks, chairs or ceiling. " + _KEEP
)

_SMALL = (
    "A small private office with a desk, chairs and four inverters in the lower left. "
    "Translate only the blue headline above the window. Keep it blue. "
    "'Best Inverter For Small Office' → 'Лучший инвертор для небольшого офиса'. "
    "Two blue lines in the same place are allowed if one line would cover the window or the desk. "
    "Keep the xindun GREENPOWER logo. Do not change the furniture or the inverters. " + _KEEP
)

_SYS15 = (
    "A product lineup on gravel in front of a solar field. "
    "Translate only the two white headline lines on the left. Keep two white lines in the same place. "
    "Line 1 'WD OFF-GRID 15KW' → 'WD АВТОНОМНАЯ 15 КВТ'. "
    "Line 2 'SOLAR SYSTEM' → 'СОЛНЕЧНАЯ СИСТЕМА'. "
    "Keep WD, the numeral 15 and the xindun logos. "
    "Do NOT change 'PV COMBINER BOX' printed on the white enclosure or text on the cardboard box. " + _KEEP
)

_ONLY = (
    "The reference is one flat graphic and nothing else. "
    "Fill the whole frame with that same graphic, edge to edge, same colors and shape. "
    "Do not add people, inverters, booths, buildings, scenery, logos, certificates, or any object "
    "that is not already in the reference. Do not redesign the graphic into a poster."
)

_W3 = (
    _ONLY + " A gold-and-black warranty badge. Keep the large numeral 3, the gold swoosh and the black bar. "
    "Translate only the words. 'YEARS' → 'года'. 'Warranty' → 'гарантия'."
)

_W10 = (
    _ONLY + " A red circular warranty seal with white stars. Keep the circle, the stars and the large white 10. "
    "The center reads '10 YEAR' → '10 ЛЕТ'. "
    "The word WARRANTY on the ring, top and bottom, → 'ГАРАНТИЯ'."
)

_VDC = (
    _ONLY + " A gold-and-blue shield badge. Keep the shield and the gold border. "
    "Keep the numeral 1000. '1000 VDC' → '1000 В DC'. 'Protection' → 'Защита'."
)

_ROOFS = (
    "A 2×2 photo collage of solar-panel mounts. Each photo has one small white label. "
    "Translate only those four labels and keep each label on the same photo. "
    "Top-left 'Iron roof' → 'Железная крыша'. "
    "Top-right 'Tile roof' → 'Черепичная крыша'. "
    "Bottom-left 'Flat roof' → 'Плоская крыша'. "
    "Bottom-right 'Ground' → 'Грунт'. "
    "Do not change the photos, the worker, the roofs or the panels. " + _KEEP
)

_PLACES = (
    _ONLY + " White background with exactly three centered lines of red text. "
    "Line 1 'Available for' → 'Подходит для'. "
    "Line 2 'Different' → 'разных мест'. "
    "Line 3 'Mounting Places' → 'монтажа'."
)

_CHECK = (
    _ONLY + " White background, four black lines, a red check after each line. "
    "Keep four lines and the red checks. "
    "'Iron Roof' → 'Железная крыша'. "
    "'Tile Roof' → 'Черепичная крыша'. "
    "'Flat Roof' → 'Плоская крыша'. "
    "'Ground' → 'Грунт'."
)

_OPT = (
    _ONLY + " A black circular seal with a red ribbon across the middle. "
    "OPTIONAL appears three times: top arc, red ribbon, and bottom arc. "
    "Translate each OPTIONAL to 'ОПЦИЯ'. Keep the red ribbon, the black circle and the white dots."
)

_HOME = (
    "A house with rooftop solar panels and a product lineup in front. "
    "Translate only the white words inside the green rounded label. Keep that green label. "
    "'Home Solar Power' → 'Домашняя солнечная энергия'. "
    "Two lines inside the same green label are allowed if one line would overflow the label. "
    "Keep the xindun GREENPOWER logo. Do not change the house, panels or inverters. " + _KEEP
)

_STORAGE = (
    "A collage of inverters, a battery icon, turbines and a small house. "
    "Translate only the white words inside the green rounded label at the upper right. "
    "Keep two lines inside that same green label. "
    "Line 1 'Solar Power Battery' → 'Система накопления'. "
    "Line 2 'Storage System' → 'солнечной энергии'. "
    "Keep the xindun GREENPOWER logo. "
    "Do NOT change text printed on inverter casings, displays or battery labels. " + _KEEP
)

_FACTORY = (
    "A factory collage: yellow controllers on shelves, a headline, six numbered lines, and four photographs. "
    "Translate only the green headline and the six numbered lines. Keep six numbers, 1 through 6, in the left column. "
    "Headline 'Chinese MPPT Solar Charge Controller Manufacturer' → "
    "'Китайский производитель контроллеров заряда MPPT'. "
    "1 'More than 7,000 square meters working plant' → 'Завод площадью более 7 000 квадратных метров'. "
    "2 'More than 14 years experiences' → 'Более 14 лет опыта'. "
    "3 'More than 30 standard production lines and test equipment' → "
    "'Более 30 стандартных линий и испытательного оборудования'. "
    "4 'More than 30 national patent technologies' → 'Более 30 национальных патентов'. "
    "5 '30000 hours of trouble-free operation' → '30 000 часов безотказной работы'. "
    "6 'More than 50 R&D technicians' → 'Более 50 инженеров НИОКР'. "
    "Keep the numerals 7000, 14, 30, 30, 30000 and 50. "
    "If a Russian line is long, make the type slightly smaller so it stays in the left column "
    "and does not cover the four photographs. Do not move the photos or the yellow controllers. " + _KEEP
)

_MAKER = (
    "White and orange charge controllers in front of a solar-panel background. "
    "Translate only the two orange headline lines on the left. Keep them orange and in the same place. "
    "Line 1 'SOLAR CHARGE CONTROLLER' → 'КОНТРОЛЛЕР ЗАРЯДА'. "
    "Line 2 'MANUFACTURER' → 'ПРОИЗВОДИТЕЛЬ'. "
    "Do NOT change 'MPPT' or 'Solar Charge Controller' printed on the product casings, "
    "the display reading 963, or the xindun logos. " + _KEEP
)

_HYBRID = (
    "A blue line diagram titled HYBRID SYSTEM. Translate only the English diagram labels. "
    "Keep each label next to the same icon. "
    "'HYBRID SYSTEM' → 'ГИБРИДНАЯ СИСТЕМА'. "
    "'Battery' → 'Аккумулятор'. "
    "'Solar Panel' → 'Солнечная панель'. "
    "'Utility Grid' → 'Электросеть'. "
    "'Net Meter' → 'Нетто-счётчик'. "
    "'Inverter' → 'Инвертор'. "
    "'Home' → 'Дом'. "
    "Do NOT change the word HYBRID if it is printed on the inverter casing. "
    "Keep the sun, panel, battery, pylon, meter, house and the blue wires. " + _KEEP
)

DUOMI_BY_URL = {
    U["office"]: _OFFICE,
    U["small_office"]: _SMALL,
    U["sys15"]: _SYS15,
    U["warranty3"]: _W3,
    U["warranty10"]: _W10,
    U["vdc"]: _VDC,
    U["roofs"]: _ROOFS,
    U["places"]: _PLACES,
    U["checklist"]: _CHECK,
    U["optional"]: _OPT,
    U["home"]: _HOME,
    U["storage"]: _STORAGE,
    U["factory"]: _FACTORY,
    U["maker"]: _MAKER,
    U["hybrid"]: _HYBRID,
}

_A1_OFFICE = "Лучший инвертор Xindun для офиса"
_A1_SMALL = "Лучший инвертор для небольшого офиса"
_A2_SYS = "Калькулятор автономной солнечной системы на 15 кВт"
_A2_WD = "Солнечный инвертор WD"
_A2_W3 = "Гарантия 3 года"
_A2_MPPT = "Контроллер заряда MPPT"
_A2_W10 = "Гарантия 10 лет"
_A2_PANEL = "Солнечная панель"
_A2_COMB = "Комбайнер PV"
_A2_VDC = "Защита 1000 В DC"
_A2_BAT = "Свинцово-кислотный аккумулятор"
_A2_RACK = "Монтажная стойка для солнечных панелей"
_A2_PLACES = "Подходит для разных мест монтажа"
_A2_ROOF = "Железная крыша, черепичная крыша, плоская крыша, грунт"
_A2_CABLE = "Кабели"
_A2_OPT = "Опция"
_A2_MC4 = "Разъём MC4"
_A3 = "Как работает домашняя солнечная энергия"
_A4_FACTORY = "Китайский производитель контроллеров заряда MPPT"
_A4_MAKER = "Производитель солнечных контроллеров заряда Xindun"
_A5 = "Гибридный инвертор ES для сети и автономии"

IMAGE_SOURCES = [
    [
        _im(U["office"], _A1_OFFICE),
        _im(U["small_office"], _A1_SMALL),
    ],
    [
        _im(U["sys15"], _A2_SYS),
        _im(U["wd_front"], _A2_WD),
        _im(U["warranty3"], _A2_W3),
        _im(U["wd_back"], _A2_WD),
        _im(U["mppt"], _A2_MPPT),
        _im(U["warranty10"], _A2_W10),
        _im(U["panel"], _A2_PANEL),
        _im(U["panel_field"], _A2_PANEL),
        _im(U["combiner"], _A2_COMB),
        _im(U["vdc"], _A2_VDC),
        _im(U["battery"], _A2_BAT),
        _im(U["roofs"], _A2_RACK),
        _im(U["places"], _A2_PLACES),
        _im(U["checklist"], _A2_ROOF),
        _im(U["cables"], _A2_CABLE),
        _im(U["optional"], _A2_OPT),
        _im(U["mc4"], _A2_MC4),
    ],
    [
        _im(U["storage"], _A3),
        _im(U["home"], _A3),
    ],
    [
        _im(U["maker"], _A4_MAKER),
        _im(U["factory"], _A4_FACTORY),
    ],
    [
        _im(U["hybrid"], _A5),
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
