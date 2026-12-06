#!/usr/bin/env python3
"""Prepare page 36 Russian images.

Listing heroes are index 0 and become featured_media only.
Article 5 listing hero is the factory headline banner, not the pagoda.
Duomi gpt-image-2 only for English marketing headlines and diagram labels.
Factory floors, the pagoda, installation photos, the product collage, the
exhibition collage and the unlabeled cabinet photo are compressed only.
Product casing text, the PV COMBINER BOX print, logos, certificates,
Chinese wall names and exhibition signs stay unchanged.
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
    "PV COMBINER BOX, BATTERY, ATTENTION, or SOLAR GENERATOR. "
    "Keep the letters N, L and PE where they mark terminals."
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ru": alt, "title_ru": alt}


U = {
    "dxb": "https://www.xindun-power.com/uploadfile/2023/04/10/202304101120225756.jpg",
    "dxb_line": "https://www.xindun-power.com/uploadfile/2023/04/20/202304201423298533.jpg",
    "dxb_stack": "https://www.xindun-power.com/uploadfile/2023/04/10/202304101128001561.jpg",
    "purpose": "https://www.xindun-power.com/uploadfile/2023/04/20/202304201102544534.jpg",
    "ls": "https://www.xindun-power.com/uploadfile/2023/04/20/202304201105098200.jpg",
    "sine": "https://www.xindun-power.com/uploadfile/2023/04/20/202304201107387735.jpg",
    "cab_photo": "https://www.xindun-power.com/uploadfile/2023/04/20/202304201111047030.jpg",
    "cab_fac": "https://www.xindun-power.com/uploadfile/2023/04/20/202304201113323554.jpg",
    "gpc": "https://www.xindun-power.com/uploadfile/2023/04/20/202304201115358349.jpg",
    "expo": "https://www.xindun-power.com/uploadfile/2023/04/20/202304201118278086.jpg",
    "kw10": "https://www.xindun-power.com/uploadfile/2023/04/15/202304151728561100.jpg",
    "kw10_fac": "https://www.xindun-power.com/uploadfile/2023/04/15/202304151730381978.jpg",
    "phase": "https://www.xindun-power.com/uploadfile/2023/04/17/202304171525078583.jpg",
    "single": "https://www.xindun-power.com/uploadfile/2023/04/17/202304171755104226.jpg",
    "three": "https://www.xindun-power.com/uploadfile/2023/04/17/202304171755496804.jpg",
    "fac1": "https://www.xindun-power.com/uploadfile/2023/04/17/202304171534354524.jpg",
    "fac3": "https://www.xindun-power.com/uploadfile/2023/04/17/202304171537189773.jpg",
    "mm_banner": "https://www.xindun-power.com/uploadfile/2023/04/18/202304181113094395.jpg",
    "pagoda": "https://www.xindun-power.com/uploadfile/2023/04/18/202304181104386392.jpg",
    "mm1": "https://www.xindun-power.com/uploadfile/2023/04/18/202304181107101413.jpg",
    "mm2": "https://www.xindun-power.com/uploadfile/2023/04/18/202304181110021819.jpg",
}

_DXB = (
    "A marketing banner. Left side shows men in white walking through a data-center aisle "
    "with a large glowing ring. Right side is a white panel with a four-line headline in orange and green. "
    "Translate only those four headline lines. Keep four lines. "
    "Line 1 orange 'Largest solar' → 'Крупнейший'. "
    "Line 2 green 'data center' → 'солнечный дата-центр'. "
    "Line 3 orange 'in the world' → 'в мире'. "
    "Line 4 green 'in Dubai' → 'в Дубае'. "
    "Keep www.xindun-power.com and the logo. Do not change the people or the data center. " + _KEEP
)

_PURPOSE = (
    "A marketing banner: two inverters and a solar field on the left, a dark green panel on the right "
    "with a white stacked headline. Translate only that headline. Keep it white and stacked. "
    "'Purpose and Function of an Inverter' → 'Назначение и функции инвертора'. "
    "Use three lines: 'Назначение' / 'и функции' / 'инвертора'. "
    "Keep www.xindun-power.com and the logo. "
    "Do NOT change text printed on the blue or white inverter. " + _KEEP
)

_LS = (
    "A wiring diagram of a blue hybrid inverter. Translate only the English overlay labels. "
    "'Power Grid' → 'Электросеть'. 'or' → 'или'. 'Generator' → 'Генератор'. "
    "The title above the blue unit, 'Hybrid Solar Inverter' → 'Гибридный солнечный инвертор'. "
    "'Solar Panels' → 'Солнечные панели'. 'Batteries' → 'Аккумуляторы'. "
    "Both 'AC Loads' labels → 'Нагрузка AC'. "
    "'Household Device' → 'Бытовые приборы'. "
    "'Office Equipment' → 'Офисная техника'. "
    "'Industrial Equipment' → 'Промышленное оборудование'. "
    "'DC Loads' → 'Нагрузка DC'. "
    "Do NOT change text printed on the blue inverter or on the battery. " + _KEEP
)

_SINE = (
    "A product banner: a white inverter on the left and a blue panel on the right with a sine-wave graphic. "
    "Translate only the two white lines on the blue panel. Keep two lines and the white color. "
    "Line 1 'PURE SINE WAVE' → 'ЧИСТАЯ СИНУСОИДА'. "
    "Line 2 'INVERTER' → 'ИНВЕРТОР'. "
    "Do NOT change text printed on the white inverter, including HYBRID SOLAR INVERTER. " + _KEEP
)

_PHASE = (
    "A wiring sketch of colored phase lines. Translate only the five English labels. "
    "Keep one label beside each line. "
    "'A-phase live wire' → 'Фазный провод A'. "
    "'B-phase live wire' → 'Фазный провод B'. "
    "'neutral wire N' → 'Нейтраль N'. "
    "'ground wire PE' → 'Заземление PE'. "
    "'C-phase live wire' → 'Фазный провод C'. "
    "Keep the letters A, B, C, N and PE. Keep the wire colors. " + _KEEP
)

_SINGLE = (
    "A rear wiring diagram of a white inverter. Translate only the English caption labels under the pictures. "
    "'Batteries' → 'Аккумуляторы'. "
    "'AC Input' → 'Вход AC'. "
    "Both 'AC Loads' labels → 'Нагрузка AC'. "
    "'Solar Panels' → 'Солнечные панели'. "
    "'Power Grid' → 'Электросеть'. 'or' → 'или'. 'Generator' → 'Генератор'. "
    "Keep N, L and PE as terminal marks. "
    "Do NOT change HYBRID SOLAR INVERTER, BATTERY or ATTENTION printed on the white unit. " + _KEEP
)

_THREE = (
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
    "Do NOT change 'PV COMBINER BOX' printed on the white box. " + _KEEP
)

_MM = (
    "A marketing banner: a factory floor on the right and a green panel on the left. "
    "Translate only the headline under the company name. Keep 'Xindun Power' unchanged on its own line. "
    "'China inverter manufacturer' → 'Китайский производитель инверторов'. "
    "Keep it on two lines under Xindun Power. "
    "Keep the figures '200+' and '10000+ m²' unchanged. "
    "Keep the logo. Do not change the factory photograph or the people. " + _KEEP
)

DUOMI_BY_URL = {
    U["dxb"]: _DXB,
    U["purpose"]: _PURPOSE,
    U["ls"]: _LS,
    U["sine"]: _SINE,
    U["phase"]: _PHASE,
    U["single"]: _SINGLE,
    U["three"]: _THREE,
    U["mm_banner"]: _MM,
}

IMAGE_SOURCES = [
    [
        _im(U["dxb"], "Крупнейший в мире солнечный дата-центр в Дубае"),
        _im(U["dxb_line"], "Завод китайской компании по солнечной энергии Xindun"),
        _im(U["dxb_stack"], "Инверторы китайской компании по солнечной энергии Xindun"),
    ],
    [
        _im(U["purpose"], "Назначение и функции инвертора"),
        _im(U["ls"], "Гибридный солнечный инвертор LS"),
        _im(U["sine"], "Инвертор чистой синусоиды HP PRO-T"),
        _im(U["cab_photo"], "Трёхфазный солнечный силовой инвертор"),
        _im(U["cab_fac"], "Завод трёхфазных солнечных инверторов"),
        _im(U["gpc"], "Солнечный инвертор GP-C"),
        _im(U["expo"], "Сотрудничество с производителем солнечных инверторов Xindun Power"),
    ],
    [
        _im(U["kw10"], "Что может питать солнечная система на 10 кВт"),
        _im(U["kw10_fac"], "Завод солнечных систем Xindun Power"),
    ],
    [
        _im(U["phase"], "Фазы A, B, C, нейтраль N и заземление PE"),
        _im(U["single"], "Однофазный солнечный инвертор, выводы N, L и PE"),
        _im(U["three"], "Трёхфазный солнечный инвертор, выводы A, B, C, N и PE"),
        _im(U["fac1"], "Завод однофазных солнечных инверторов Xindun Power"),
        _im(U["fac3"], "Завод трёхфазных солнечных инверторов Xindun Power"),
    ],
    [
        _im(U["mm_banner"], "Китайский производитель инверторов Xindun Power"),
        _im(U["pagoda"], "Оптовый продавец инверторов в Мьянме"),
        _im(U["mm1"], "Солнечная система Xindun Power в Мьянме, панели и аккумуляторы"),
        _im(U["mm2"], "Солнечная система Xindun Power в Мьянме, шкаф и крыша"),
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
