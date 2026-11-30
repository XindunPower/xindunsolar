#!/usr/bin/env python3
"""Prepare page 33 Russian images.

Listing heroes are index 0 and become featured_media only.
Duomi gpt-image-2 only for English marketing headlines and wiring-diagram labels.
Factory floors, installation photos, product shots and the customer collage
are compressed only. Product casing text, logos, port silkscreen, certificates
and wall company names stay unchanged.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import page21_ru_images as engine  # noqa: E402

PAGE_NUM = 33

_KEEP = (
    "Keep arrows, icons, colors, people, products and the background. "
    "Do not move products or people. Do not add objects or labels that are not already in the image. "
    "Do not redesign the poster. "
    "Do NOT change the xindun logo, Xindun GREEN POWER, GREENPOWER, "
    "product casing text, model numbers, display readings, port silkscreen, CE marks, "
    "Chinese characters, certificates, exhibition booth signs, or the URL "
    "www.xindun-power.com. "
    "Do not change words printed on the product such as ALL IN ONE SOLAR GENERATOR, "
    "SOLAR GENERATOR, HYBRID SOLAR INVERTER, PURE SINE WAVE INVERTER, SOLAR INVERTER, "
    "DC-AC, or SOLAR POWER INVERTER."
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ru": alt, "title_ru": alt}


U = {
    "pv_hero": "https://www.xindun-power.com/uploadfile/2023/05/27/202305271519376328.jpg",
    "pv_par": "https://www.xindun-power.com/uploadfile/2023/05/27/202305271521305669.jpg",
    "pv_mm": "https://www.xindun-power.com/uploadfile/2023/05/27/202305271523486664.jpg",
    "pv_fac": "https://www.xindun-power.com/uploadfile/2023/05/27/202305271529075400.jpg",
    "pv_rd": "https://www.xindun-power.com/uploadfile/2023/05/27/202305271531083988.jpg",
    "home_hero": "https://www.xindun-power.com/uploadfile/2023/05/24/202305241046099903.jpg",
    "home_hyb": "https://www.xindun-power.com/uploadfile/2023/05/24/202305241047387349.jpg",
    "home_ess": "https://www.xindun-power.com/uploadfile/2023/05/24/202305241050336708.jpg",
    "home_fac": "https://www.xindun-power.com/uploadfile/2023/05/24/202305241053103333.jpg",
    "og_hero": "https://www.xindun-power.com/uploadfile/2023/05/20/202305201726505216.jpg",
    "og_bat": "https://www.xindun-power.com/uploadfile/2023/05/20/202305201728437216.jpg",
    "og_app": "https://www.xindun-power.com/uploadfile/2023/05/20/202305201731419936.jpg",
    "og_fac": "https://www.xindun-power.com/uploadfile/2023/05/20/202305201733157043.jpg",
    "ch_hero": "https://www.xindun-power.com/uploadfile/2023/05/18/202305181659577692.jpg",
    "ch_work": "https://www.xindun-power.com/uploadfile/2023/05/18/202305181701484639.jpg",
    "ch_stack": "https://www.xindun-power.com/uploadfile/2023/05/18/202305181703313559.jpg",
    "ch_fac": "https://www.xindun-power.com/uploadfile/2023/05/18/202305181704528551.jpg",
    "ups_hero": "https://www.xindun-power.com/uploadfile/2023/05/17/202305170924135522.jpg",
    "ups_fac": "https://www.xindun-power.com/uploadfile/2023/05/17/202305170928211151.jpg",
    "ups_rd": "https://www.xindun-power.com/uploadfile/2023/05/17/202305170931441811.jpg",
    "ups_line": "https://www.xindun-power.com/uploadfile/2023/05/17/202305170933392115.jpg",
    "ups_cus": "https://www.xindun-power.com/uploadfile/2023/05/17/202305170936035565.jpg",
}

_PV_HERO = (
    "A marketing banner: green panel on the left, solar array under a blue sky on the right, "
    "white card with green text. Translate only the three green lines inside the white card. Keep three lines. "
    "Line 1 'What is the best' → 'Какой лучший'. "
    "Line 2 'Solar PV Inverter' → 'солнечный PV-инвертор'. "
    "Line 3 'from China?' → 'из Китая?'. "
    "Keep the question mark. Keep www.xindun-power.com and the logo. " + _KEEP
)

_PV_PAR = (
    "A product diagram of four white wall inverters on a brick wall, linked by red wires. "
    "Translate only the white caption pill and the large badge. "
    "'PS:Wiring diagram of four parallel machines' → 'Примечание: схема четырёх параллельных аппаратов'. "
    "'9max' → 'макс. 9'. "
    "Keep the four inverters, the red wires and the brick wall. "
    "Do NOT change the xindun logo printed on each inverter or the display readings. " + _KEEP
)

_HOME_HERO = (
    "A marketing banner: green panel and a white card on the left, a couple looking at rooftop solar panels. "
    "Translate only the three green lines inside the white card. Keep three lines and the capital style. "
    "Line 1 'WHICH IS THE BEST' → 'КАКОЙ ИНВЕРТОР'. "
    "Line 2 'INVERTER TO BUY' → 'ЛУЧШЕ КУПИТЬ'. "
    "Line 3 'FOR HOME' → 'ДЛЯ ДОМА'. "
    "Keep www.xindun-power.com and the logo. " + _KEEP
)

_HOME_HYB = (
    "A hybrid inverter wiring diagram on a white background. Translate only the English labels. "
    "'Sun' → 'Солнце'. "
    "'Solar Panels' → 'Солнечные панели'. "
    "'Optional Generator' → 'Дополнительный генератор'. "
    "'House' → 'Дом'. "
    "'Battery Bank' → 'Батарейный блок'. "
    "'Hybrid Inverter Wiring Diagram' → 'Схема подключения гибридного инвертора'. "
    "Do NOT change the logo or the display on the inverter. " + _KEEP
)

_HOME_ESS = (
    "A house outline diagram with an energy-storage cabinet, solar panels, batteries and appliances. "
    "Translate only the two overlay labels that are not printed on the product. "
    "The vertical label 'Energy Storage Inverter' → 'Инвертор накопления энергии'. "
    "'batteries' → 'аккумуляторы'. "
    "Do NOT change ALL IN ONE SOLAR GENERATOR or any other text printed on the cabinet, "
    "the display, the remote or the logo. " + _KEEP
)

_OG_HERO = (
    "A marketing banner of an energy cabinet, wind turbines and solar panels, with a green lower band. "
    "Translate only the two white lines on the green band. Keep two lines. "
    "Line 1 'Correct usage of' → 'Правильное использование'. "
    "Line 2 'off grid hybrid solar inverters' → 'автономных гибридных солнечных инверторов'. "
    "Keep www.xindun-power.com and the logo. "
    "Do NOT change text printed on the cabinets. " + _KEEP
)

_CH_HERO = (
    "A marketing banner: a house and a white wall inverter on the left, a green panel with white text on the right. "
    "Translate only the two white lines on the green panel. Keep two lines. "
    "Line 1 'Is a solar inverter charger' → 'Зарядный солнечный инвертор —'. "
    "Line 2 'the same as a converter?' → 'это то же, что преобразователь?'. "
    "Keep the question mark, www.xindun-power.com and the logo. "
    "Do NOT change text printed on the white inverter. " + _KEEP
)

_CH_WORK = (
    "A square wiring diagram of a white hybrid inverter. Translate only the English diagram labels and the headline. "
    "Headline 'How the hybrid inverter charger works?' → 'Как работает гибридный зарядный инвертор?'. "
    "'Power Grid' → 'Электросеть'. "
    "'OR' → 'ИЛИ'. "
    "'Generator' → 'Генератор'. "
    "'AC INPUT' → 'ВХОД AC'. "
    "'AC OUTPUT' → 'ВЫХОД AC'. "
    "'Solar Panels' → 'Солнечные панели'. "
    "'Battery' → 'Аккумулятор'. "
    "'Refrigerator' → 'Холодильник'. "
    "'Air conditioner' → 'Кондиционер'. "
    "'Washing machine' → 'Стиральная машина'. "
    "'TV' → 'ТВ'. "
    "'Rice cooker' → 'Рисоварка'. "
    "Do NOT change HYBRID SOLAR INVERTER printed on the unit, the display readings, CE marks or the logo. " + _KEEP
)

_UPS_HERO = (
    "A marketing banner: white panel on the left, five black UPS cabinets on the right. "
    "Translate only the green title and the three black lines under it. Keep the green title as one line "
    "and the question as three lines. "
    "'UPS inverter' → 'Инвертор ИБП'. "
    "Line 1 'How to choose' → 'Как выбрать'. "
    "Line 2 'a reliable' → 'надёжного'. "
    "Line 3 'UPS power supplier?' → 'поставщика ИБП?'. "
    "Keep the question mark and the green URL badge www.xindun-power.com. "
    "Do NOT change text on the cabinet displays or the logo. " + _KEEP
)

DUOMI_BY_URL = {
    U["pv_hero"]: _PV_HERO,
    U["pv_par"]: _PV_PAR,
    U["home_hero"]: _HOME_HERO,
    U["home_hyb"]: _HOME_HYB,
    U["home_ess"]: _HOME_ESS,
    U["og_hero"]: _OG_HERO,
    U["ch_hero"]: _CH_HERO,
    U["ch_work"]: _CH_WORK,
    U["ups_hero"]: _UPS_HERO,
}

IMAGE_SOURCES = [
    [
        _im(U["pv_hero"], "Какой лучший солнечный PV-инвертор из Китая"),
        _im(U["pv_par"], "Лучший солнечный PV-инвертор, параллельно до 9 аппаратов"),
        _im(U["pv_mm"], "Параллельные инверторы HP PLUS Xindun в Мьянме"),
        _im(U["pv_fac"], "Производитель Xindun Power, лучший солнечный PV-инвертор"),
        _im(U["pv_rd"], "Старший инженер Xindun, лучший PV-инвертор"),
    ],
    [
        _im(U["home_hero"], "Какой инвертор лучше купить для дома"),
        _im(U["home_hyb"], "Лучший инвертор для дома, гибридный инвертор"),
        _im(U["home_ess"], "Какой инвертор лучше купить для дома, инвертор накопления энергии"),
        _im(U["home_fac"], "Производитель Xindun, лучший инвертор для дома"),
    ],
    [
        _im(U["og_hero"], "Правильное использование автономных гибридных солнечных инверторов"),
        _im(U["og_bat"], "Автономный солнечный инвертор с аккумуляторами"),
        _im(U["og_app"], "Применение гибридного автономного инвертора"),
        _im(U["og_fac"], "Производитель автономных гибридных солнечных инверторов"),
    ],
    [
        _im(U["ch_hero"], "Зарядный солнечный инвертор это то же самое что преобразователь"),
        _im(U["ch_work"], "Как работает гибридный зарядный инвертор"),
        _im(U["ch_stack"], "Завод зарядных инверторов для аккумуляторов"),
        _im(U["ch_fac"], "Завод зарядных инверторов для аккумуляторов"),
    ],
    [
        _im(U["ups_hero"], "Как выбрать надёжного поставщика ИБП"),
        _im(U["ups_fac"], "Xindun Power, поставщик ИБП"),
        _im(U["ups_rd"], "Разработка Xindun Power, поставщик источника бесперебойного питания"),
        _im(U["ups_line"], "Производство Xindun Power, поставщик ИБП"),
        _im(U["ups_cus"], "Сотрудничество с Xindun Power, поставщик ИБП"),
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
