#!/usr/bin/env python3
"""Prepare page 36 Russian images.

Listing heroes are index 0 and become featured_media only.
Articles 1–4: the listing hero is the first in-article image.
Article 5: the listing hero is the factory headline banner, not the pagoda.
Duomi gpt-image-2 only for English marketing headlines and diagram labels.
Factory floors, installation photos, the pagoda, the exhibition collage,
the appliance-circle cabinet and the product collage are compressed only.
Product casing text, port silkscreen, logos, certificates and wall names stay unchanged.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import page21_ru_images as engine  # noqa: E402

PAGE_NUM = 36

_KEEP = (
    "Keep arrows, icons, colors, people, products and the background. "
    "Do not move products or people. Do not add objects or labels that are not already in the image. "
    "Do not redesign the poster. "
    "Do NOT change the xindun logo, Xindun GREEN POWER, GREENPOWER, "
    "product casing text, model numbers, display readings, port silkscreen, CE marks, "
    "Chinese characters, certificates, exhibition booth signs, or the URL "
    "www.xindun-power.com. "
    "Do not change words printed on the product such as HYBRID SOLAR INVERTER, "
    "POWER FREQUENCY SOLAR INVERTER, PV COMBINER BOX, MPPT, BATTERY, ATTENTION, "
    "or the letters N, L and PE printed on the terminal block."
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ru": alt, "title_ru": alt}


U = {
    "dxb_hero": "https://www.xindun-power.com/uploadfile/2023/04/10/202304101120225756.jpg",
    "dxb_line": "https://www.xindun-power.com/uploadfile/2023/04/20/202304201423298533.jpg",
    "dxb_stack": "https://www.xindun-power.com/uploadfile/2023/04/10/202304101128001561.jpg",
    "inv_hero": "https://www.xindun-power.com/uploadfile/2023/04/20/202304201102544534.jpg",
    "inv_ls": "https://www.xindun-power.com/uploadfile/2023/04/20/202304201105098200.jpg",
    "inv_sine": "https://www.xindun-power.com/uploadfile/2023/04/20/202304201107387735.jpg",
    "inv_cab": "https://www.xindun-power.com/uploadfile/2023/04/20/202304201111047030.jpg",
    "inv_fac": "https://www.xindun-power.com/uploadfile/2023/04/20/202304201113323554.jpg",
    "inv_car": "https://www.xindun-power.com/uploadfile/2023/04/20/202304201115358349.jpg",
    "inv_show": "https://www.xindun-power.com/uploadfile/2023/04/20/202304201118278086.jpg",
    "kw10_hero": "https://www.xindun-power.com/uploadfile/2023/04/15/202304151728561100.jpg",
    "kw10_fac": "https://www.xindun-power.com/uploadfile/2023/04/15/202304151730381978.jpg",
    "ph_hero": "https://www.xindun-power.com/uploadfile/2023/04/17/202304171525078583.jpg",
    "ph_1": "https://www.xindun-power.com/uploadfile/2023/04/17/202304171755104226.jpg",
    "ph_3": "https://www.xindun-power.com/uploadfile/2023/04/17/202304171755496804.jpg",
    "ph_fac1": "https://www.xindun-power.com/uploadfile/2023/04/17/202304171534354524.jpg",
    "ph_fac3": "https://www.xindun-power.com/uploadfile/2023/04/17/202304171537189773.jpg",
    "mm_pago": "https://www.xindun-power.com/uploadfile/2023/04/18/202304181104386392.jpg",
    "mm_inst1": "https://www.xindun-power.com/uploadfile/2023/04/18/202304181107101413.jpg",
    "mm_inst2": "https://www.xindun-power.com/uploadfile/2023/04/18/202304181110021819.jpg",
    "mm_hero": "https://www.xindun-power.com/uploadfile/2023/04/18/202304181113094395.jpg",
}

_DXB = (
    "A marketing banner. Left side shows men in white walking through a data-center aisle "
    "with a large black-and-cream ring. Right side is a white panel with a four-line headline. "
    "Translate only those four headline lines. Keep exactly four lines and the same colors. "
    "Line 1, orange, 'Largest solar' → 'Крупнейший солнечный'. "
    "Line 2, green, 'data center' → 'дата-центр'. "
    "Line 3, green, 'in the world' → 'в мире'. "
    "Line 4, orange, 'in Dubai' → 'в Дубае'. "
    "Keep www.xindun-power.com and the logo. Do not change the people or the data center. " + _KEEP
)

_INV = (
    "A marketing banner: two wall inverters and a solar field on the left, a dark green panel on the right. "
    "Translate only the four white headline lines on the green panel. Keep exactly four lines. "
    "Line 1 'Purpose' → 'Назначение'. "
    "Line 2 'and' → 'и'. "
    "Line 3 'Function' → 'функция'. "
    "Line 4 'of an Inverter' → 'инвертора'. "
    "Keep www.xindun-power.com and the logo. "
    "Do NOT change text printed on the blue or white inverter. " + _KEEP
)

_LS = (
    "A wiring diagram of a blue hybrid inverter in the center. Translate only the English diagram labels. "
    "'Power Grid' → 'Электросеть'. "
    "'or' → 'или'. "
    "'Generator' → 'Генератор'. "
    "The title above the blue unit, 'Hybrid Solar Inverter' → 'Гибридный солнечный инвертор'. "
    "'Solar Panels' → 'Солнечные панели'. "
    "'Batteries' → 'Аккумуляторы'. "
    "The top-right header 'AC Loads' → 'Нагрузка AC'. "
    "'Household Device' → 'Бытовые приборы'. "
    "'Office Equipment' → 'Офисная техника'. "
    "'Industrial Equipment' → 'Промышленное оборудование'. "
    "'DC Loads' → 'Нагрузка DC'. "
    "Do NOT change text printed on the blue inverter or on the battery. " + _KEEP
)

_SINE = (
    "A product banner: a white inverter on an orange background at the left, sine-wave graphics, "
    "and a blue panel at the lower right. Translate only the two white lines on the blue panel. Keep two lines. "
    "Line 1 'PURE SINE WAVE' → 'ЧИСТАЯ СИНУСОИДА'. "
    "Line 2 'INVERTER' → 'ИНВЕРТОР'. "
    "Keep both lines white and bold. "
    "Do NOT change 'POWER FREQUENCY SOLAR INVERTER' printed on the white unit, its display, or the logo. " + _KEEP
)

_PHASE = (
    "A simple wiring sketch of three colored phase wires and a ground symbol. "
    "Translate only the five black labels. Keep one label beside each wire. "
    "'A-phase live wire' → 'Фазный провод A'. "
    "'B-phase live wire' → 'Фазный провод B'. "
    "'neutral wire N' → 'Нейтраль N'. "
    "'ground wire PE' → 'Заземление PE'. "
    "'C-phase live wire' → 'Фазный провод C'. "
    "Keep the wire colors and the ground symbol. Keep the letters A, B, C, N and PE. " + _KEEP
)

_PH1 = (
    "A rear wiring diagram of a white wall inverter. Translate only the English captions under the pictures "
    "and beside the wires. "
    "'Batteries' → 'Аккумуляторы'. "
    "'AC Input' → 'Вход AC'. "
    "'Solar Panels' → 'Солнечные панели'. "
    "Both captions 'AC Loads' → 'Нагрузка AC'. "
    "'Power Grid' → 'Электросеть'. "
    "'or' → 'или'. "
    "'Generator' → 'Генератор'. "
    "Do NOT change N, L, PE, BATTERY or the ATTENTION warning printed on the inverter. "
    "Do NOT change 'HYBRID SOLAR INVERTER' on the case or the display. " + _KEEP
)

_PH3 = (
    "A wiring diagram of an open black inverter cabinet. Translate only the English diagram labels. "
    "'INVERTER' → 'ИНВЕРТОР'. "
    "'SOLAR PANELS' → 'СОЛНЕЧНЫЕ ПАНЕЛИ'. "
    "'PV COMBINER' → 'КОМБАЙНЕР PV'. "
    "'SOLAR CONTROLLER' → 'СОЛНЕЧНЫЙ КОНТРОЛЛЕР'. "
    "Each '12V/200Ah Battery' → 'Аккумулятор 12 В 200 А·ч'. "
    "'BATTERIES' → 'АККУМУЛЯТОРЫ'. "
    "'A Phase' → 'Фаза A'. 'B Phase' → 'Фаза B'. 'C Phase' → 'Фаза C'. "
    "Keep the letter N. "
    "'3-PHASE LOADS' → 'НАГРУЗКА 3 ФАЗЫ'. "
    "'1-PHASE LOADS' → 'НАГРУЗКА 1 ФАЗЫ'. "
    "'POWER GRID' → 'ЭЛЕКТРОСЕТЬ'. "
    "'Earth Wire (GND)' → 'Заземление (GND)'. "
    "'BREAKER' → 'АВТОМАТ'. "
    "Do NOT change 'PV COMBINER BOX' printed on the white box or 'MPPT' on the orange controller. " + _KEEP
)

_MM = (
    "A marketing banner: a factory floor on the right and a green panel on the left with a three-line headline "
    "and two statistics. Translate only lines 2 and 3 of the headline. Keep exactly three lines. "
    "Line 1 'Xindun Power' stays 'Xindun Power'. "
    "Line 2 'China inverter' → 'Китайский производитель'. "
    "Line 3 'manufacturer' → 'инверторов'. "
    "Keep '200+' and '10000+ m²' unchanged. Keep the two icons, the logo and the factory photo. " + _KEEP
)

DUOMI_BY_URL = {
    U["dxb_hero"]: _DXB,
    U["inv_hero"]: _INV,
    U["inv_ls"]: _LS,
    U["inv_sine"]: _SINE,
    U["ph_hero"]: _PHASE,
    U["ph_1"]: _PH1,
    U["ph_3"]: _PH3,
    U["mm_hero"]: _MM,
}

IMAGE_SOURCES = [
    [
        _im(U["dxb_hero"], "Солнечная энергетическая компания в Дубае"),
        _im(U["dxb_line"], "Китайская компания солнечной энергетики Xindun, сборочная линия"),
        _im(U["dxb_stack"], "Китайская компания солнечной энергетики Xindun, склад инверторов"),
    ],
    [
        _im(U["inv_hero"], "Каково назначение и функция инвертора"),
        _im(U["inv_ls"], "Солнечный инвертор LS"),
        _im(U["inv_sine"], "Солнечный инвертор чистой синусоиды HP PRO-T"),
        _im(U["inv_cab"], "Трёхфазный солнечный инвертор"),
        _im(U["inv_fac"], "Завод трёхфазных солнечных инверторов"),
        _im(U["inv_car"], "Солнечный инвертор GP-C"),
        _im(U["inv_show"], "Сотрудничество с Xindun Power, производителем солнечных инверторов"),
    ],
    [
        _im(U["kw10_hero"], "Что может питать солнечная система на 10 кВт"),
        _im(U["kw10_fac"], "Завод солнечных систем Xindun Power"),
    ],
    [
        _im(U["ph_hero"], "Трёхфазные провода A, B, C и N, PE"),
        _im(U["ph_1"], "Однофазный солнечный инвертор N, L и PE"),
        _im(U["ph_3"], "Трёхфазный солнечный инвертор A, B, C, N и PE"),
        _im(U["ph_fac1"], "Завод однофазных солнечных инверторов Xindun Power"),
        _im(U["ph_fac3"], "Завод трёхфазных солнечных инверторов Xindun Power"),
    ],
    [
        _im(U["mm_hero"], "Xindun Power, китайский производитель инверторов"),
        _im(U["mm_pago"], "Оптовый продавец инверторов в Мьянме"),
        _im(U["mm_inst1"], "Инверторная система China Xindun Power в Мьянме, навес"),
        _im(U["mm_inst2"], "Инверторная система China Xindun Power в Мьянме, помещение"),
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
