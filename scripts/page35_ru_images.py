#!/usr/bin/env python3
"""Prepare page 35 Russian images.

Listing heroes are index 0 and become featured_media only.
Article 5 listing hero is the house diagram, not the first in-article banner.
Duomi gpt-image-2 only for English marketing headlines and product-card labels.
Factory floors, installation photos, the office, the building and the unlabeled
house diagram are compressed only. Product casing text, logos, certificates,
Chinese wall names and display readings stay unchanged.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import page21_ru_images as engine  # noqa: E402

PAGE_NUM = 35

_KEEP = (
    "Keep arrows, icons, colors, people, products and the background. "
    "Do not move products or people. Do not add objects or labels that are not already in the image. "
    "Do not redesign the poster. "
    "Do NOT change the xindun logo, Xindun GREEN POWER, GREENPOWER, "
    "product casing text, model numbers, display readings, port silkscreen, CE marks, "
    "Chinese characters, certificates, exhibition booth signs, or the URL "
    "www.xindun-power.com. "
    "Do not change words printed on the product such as MPPT SOLAR CHARGE CONTROLLER, "
    "PV COMBINER BOX, ALL IN ONE SOLAR GENERATOR, or SOLAR GENERATOR."
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ru": alt, "title_ru": alt}


U = {
    "kw20_hero": "https://www.xindun-power.com/uploadfile/2023/04/22/202304221427583530.jpg",
    "kw20_parts": "https://www.xindun-power.com/uploadfile/2023/04/27/202304271702469827.jpg",
    "kw20_batt": "https://www.xindun-power.com/uploadfile/2023/04/27/202304271703369150.jpg",
    "kw20_acc": "https://www.xindun-power.com/uploadfile/2023/04/27/202304271704205195.jpg",
    "kw20_fac": "https://www.xindun-power.com/uploadfile/2023/04/22/202304221436509669.jpg",
    "inv_hero": "https://www.xindun-power.com/uploadfile/2023/04/25/202304251431178024.jpg",
    "inv_roof": "https://www.xindun-power.com/uploadfile/2023/04/25/202304251435351472.jpg",
    "inv_fac": "https://www.xindun-power.com/uploadfile/2023/04/25/202304251441051127.jpg",
    "kw100_hero": "https://www.xindun-power.com/uploadfile/2023/04/24/202304241336517964.jpg",
    "kw100_car": "https://www.xindun-power.com/uploadfile/2023/04/24/202304241340383202.jpg",
    "kw100_room": "https://www.xindun-power.com/uploadfile/2023/04/24/202304241342565024.jpg",
    "kw100_close": "https://www.xindun-power.com/uploadfile/2023/04/24/202304241344015633.jpg",
    "my_hero": "https://www.xindun-power.com/uploadfile/2023/04/21/202304211745107166.jpg",
    "my_roof": "https://www.xindun-power.com/uploadfile/2023/04/21/202304211747118723.jpg",
    "my_gen": "https://www.xindun-power.com/uploadfile/2023/04/21/202304211749479739.jpg",
    "my_bldg": "https://www.xindun-power.com/uploadfile/2023/04/21/202304211751432864.jpg",
    "my_office": "https://www.xindun-power.com/uploadfile/2023/04/21/202304211754095122.jpg",
    "om_banner": "https://www.xindun-power.com/uploadfile/2023/04/11/202304111721465485.jpg",
    "om_house": "https://www.xindun-power.com/uploadfile/2023/04/20/202304201507038722.jpg",
    "om_fac": "https://www.xindun-power.com/uploadfile/2023/04/20/202304201509386630.jpg",
    "om_wh": "https://www.xindun-power.com/uploadfile/2023/04/20/202304201510496312.jpg",
}

_KW20_HERO = (
    "A marketing banner. Left side is a white panel with a three-line headline, orange and green stripes, "
    "and www.xindun-power.com at the bottom. Right side shows solar panels, an orange-and-white cabinet, "
    "an orange controller, cables and small boxes. "
    "Translate only the three headline lines. Keep exactly three lines. "
    "Line 1, orange, 'How much does' → 'Сколько стоит'. "
    "Line 2 'a 20kw solar' → 'солнечная система'. "
    "Line 3 'system cost?' → 'на 20 кВт?'. Keep the question mark. "
    "Keep '20 кВт' in the same green used for '20kw' and 'cost?'. "
    "Keep www.xindun-power.com and the logo. " + _KEEP
)

_KW20_PARTS = (
    "A four-quadrant product card on a pale green background. Translate only the four black overlay labels. "
    "Keep one label in each quadrant. "
    "Top left 'solar inverter' → 'солнечный инвертор'. "
    "Top right, two lines, 'Mono Solar Panel' → 'Моно солнечная панель'. "
    "Bottom left, two lines, 'MPPT solar controller' → 'Солнечный контроллер MPPT'. "
    "Bottom right, two lines, 'Poly Solar Panel' → 'Поли солнечная панель'. "
    "Do NOT change 'MPPT SOLAR CHARGE CONTROLLER' printed on the orange unit or its display. " + _KEEP
)

_KW20_BATT = (
    "A four-quadrant product card on a pale green background. Translate only the four black overlay labels. "
    "Keep one label in each quadrant. "
    "Top left, two lines, 'Lithium battery wall mounted' → 'Литиевый аккумулятор настенный'. "
    "Top right, two lines, 'Lithium battery rack mounted' → 'Литиевый аккумулятор стоечный'. "
    "Bottom left, two lines, 'Lead acid battery' → 'Свинцово-кислотный аккумулятор'. "
    "Bottom right 'Gel battery' → 'Гелевый аккумулятор'. "
    "Do NOT change brand names, model numbers or specification text printed on the four batteries. " + _KEEP
)

_KW20_ACC = (
    "A four-quadrant product card on a pale green background. Translate only the four black overlay labels "
    "beside the products. Keep one label in each quadrant. "
    "Top left 'Combiner box' → 'Комбайнер'. "
    "Top right 'PV cable' → 'Кабель PV'. "
    "Bottom left, two lines, 'Solar panel bracket' → 'Кронштейн панели'. "
    "Bottom right 'MC4' stays 'MC4'. "
    "Do NOT change 'PV COMBINER BOX' or the warning mark printed on the white box. " + _KEEP
)

_INV_HERO = (
    "A marketing banner: a house with rooftop panels and a large calculator, a green curve, "
    "and a white two-line headline on the lower green area. "
    "Translate only those two headline lines. Keep two lines. "
    "Line 1 bold 'Is solar system investment' → 'Инвестиции в солнечную систему'. "
    "Line 2 'a great future in 2023?' → 'большое будущее в 2023 году?'. "
    "Keep the question mark and the bold weight of line 1. "
    "Keep www.xindun-power.com and the logo. Do not change the house, calculator, pen or papers. " + _KEEP
)

_KW100_HERO = (
    "A marketing banner. Left side is a white panel with a three-line green headline. "
    "Right side shows a solar panel, an orange controller, a black cabinet, cables and boxes. "
    "Translate only the three headline lines. Keep exactly three lines. "
    "Line 1 'How much power' → 'Сколько энергии'. "
    "Line 2 'a 100kw solar system' → 'даёт система'. "
    "Line 3 'produce?' → 'на 100 кВт?'. "
    "Keep '100 кВт' in the darker green used for '100kw'. Keep the question mark. "
    "Keep xindun-power.com and the logo. " + _KEEP
)

_MY_HERO = (
    "A marketing banner: the Petronas Towers at sunset on the left and a green panel on the right. "
    "Translate only the two white lines on the green panel. Keep two lines. "
    "Line 1 'Solar Inverter Market' → 'Рынок солнечных инверторов'. "
    "Line 2 bold 'Malaysia' → 'Малайзия'. Keep line 2 bold. "
    "Keep www.xindun-power.com and the logo. Do not change the city photograph. " + _KEEP
)

_OM_BANNER = (
    "A marketing banner: a solar farm at sunset above a dark blue band, inside a white frame. "
    "Translate only the one yellow headline. Keep it one line and yellow. "
    "'Solar Energy System in Oman' → 'Солнечная энергосистема в Омане'. "
    "Keep the white frame, the logo and xindun-power.com. Do not change the solar-farm photograph. " + _KEEP
)

DUOMI_BY_URL = {
    U["kw20_hero"]: _KW20_HERO,
    U["kw20_parts"]: _KW20_PARTS,
    U["kw20_batt"]: _KW20_BATT,
    U["kw20_acc"]: _KW20_ACC,
    U["inv_hero"]: _INV_HERO,
    U["kw100_hero"]: _KW100_HERO,
    U["my_hero"]: _MY_HERO,
    U["om_banner"]: _OM_BANNER,
}

IMAGE_SOURCES = [
    [
        _im(U["kw20_hero"], "Сколько стоит солнечная система на 20 кВт"),
        _im(U["kw20_parts"], "Инвертор, контроллер и панели солнечной системы на 20 кВт"),
        _im(U["kw20_batt"], "Аккумуляторы солнечной системы на 20 кВт"),
        _im(U["kw20_acc"], "Комплектующие солнечной системы на 20 кВт"),
        _im(U["kw20_fac"], "Xindun Power, производитель солнечных систем"),
    ],
    [
        _im(U["inv_hero"], "Инвестиции в солнечную систему, большое будущее в 2023 году"),
        _im(U["inv_roof"], "Монтаж солнечных панелей, солнечные инвестиции"),
        _im(U["inv_fac"], "Китайская Xindun Power, производитель солнечных систем"),
    ],
    [
        _im(U["kw100_hero"], "Сколько энергии вырабатывает солнечная система на 100 кВт"),
        _im(U["kw100_car"], "Солнечный навес Xindun Power, система на 100 кВт"),
        _im(U["kw100_room"], "Оборудование Xindun Power, система на 100 кВт"),
        _im(U["kw100_close"], "Инверторы Xindun Power, система на 100 кВт"),
    ],
    [
        _im(U["my_hero"], "Рынок солнечных инверторов в Малайзии"),
        _im(U["my_roof"], "Монтаж панелей, инверторная система Малайзии от Xindun Power"),
        _im(U["my_gen"], "Солнечный генератор, инверторная система Малайзии от Xindun Power"),
        _im(U["my_bldg"], "Здание Xindun Power, поиск продавцов инверторов в Малайзии"),
        _im(U["my_office"], "Офис Xindun Power, поиск продавцов инверторов в Малайзии"),
    ],
    [
        _im(U["om_house"], "Xindun Power, солнечная система в Омане"),
        _im(U["om_banner"], "Солнечная энергосистема в Омане, потенциал и прогресс"),
        _im(U["om_fac"], "Завод солнечных систем Xindun Power"),
        _im(U["om_wh"], "Склад завода солнечных систем Xindun Power"),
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
