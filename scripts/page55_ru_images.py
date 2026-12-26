#!/usr/bin/env python3
"""Prepare page 55 Russian images.

Listing heroes are index 0 and become featured_media only.

Article 1: the listing hero is the application banner with English labels.
Duomi. The HP callout photos, both wiring diagrams and the second application
banner also use Duomi. The ZRS product collage, office collage and factory
collage are compress-only. Product casing, logos and the Chinese wall name stay.
Article 2: both listing and body images are product lineups without English
marketing overlay. Compress-only. Casing text stays.
Article 3: listing hero and in-article poster are the same invitation artwork
on different URLs. Both use Duomi. Company name and QR stay.
Article 4: listing banner and portrait invitation poster use Duomi.
Article 5: listing banner and portrait invitation poster use Duomi.
Alibaba.com, QR code, MPPT SOLAR CONTROLLER and XD150-12 stay.

Duomi gpt-image-2 only where English marketing copy or diagram labels are overlaid.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import page21_ru_images as engine  # noqa: E402

PAGE_NUM = 55

_KEEP = (
    "Keep arrows, wires, icons, products, colors and the background. "
    "Do not move products. Do not add objects or labels that are not already in the image. "
    "Do not redesign the poster. "
    "Do NOT change the xindun logo, GREENPOWER, product casing text, model numbers, "
    "display readings, port silkscreen, CE marks, certificates, QR codes, "
    "Chinese wall company names, or the URL https://www.xindun-power.com."
)

_APP_LABELS = (
    "'Emergency Backup Power' → 'Аварийное резервное питание'; "
    "'Hilltop / Island / Boat' → 'Холм / остров / лодка'; "
    "'Photovoltaic RV' → 'Фотоэлектрический автодом'; "
    "'Daily Home Appliances' → 'Бытовые приборы'."
)

_A1_HERO = (
    "This is a marketing banner: a green left panel, two inverters on a white background, "
    "and four application photos along the bottom with green caption bars. Translate only "
    "these English overlay labels: "
    "'Batteryless Off Grid Solar Inverter' → 'Автономный солнечный инвертор без аккумулятора'; "
    + _APP_LABELS
    + " Keep the three-line headline layout, both inverters, the four photos and the arrows. "
    "Do NOT change product displays or casing. Do not redesign the banner. " + _KEEP
)

_A1_HP_FRONT = (
    "This is a product callout photo of a white-and-black wall inverter with three circular "
    "detail insets. Translate only these English overlay labels: "
    "'LCD integration display' → 'Встроенный LCD-дисплей'; "
    "'Smooth metal fuselage, can print your logo' → "
    "'Гладкий металлический корпус, можно нанести ваш логотип'; "
    "'Cooling fan in intelligent control' → 'Вентилятор охлаждения с интеллектуальным управлением'; "
    "'RS485 (Optional)' → 'RS485 (опция)'; "
    "'UPS / INV Dial switch' → 'Переключатель UPS / INV'. "
    "Keep RS232, LCD, the display readings 22.1 and 50.0, UP/DOWN/ESC/ENTER, and the fan. "
    "Do NOT change the xindun GREENPOWER logo or any text printed on the inverter. "
    "Do not redesign. " + _KEEP
)

_A1_HP_INSIDE = (
    "This is a photo of an open inverter chassis with three circular close-ups of the boards. "
    "Translate only these English overlay labels: "
    "'Industrial circuit motherboard' → 'Промышленная материнская плата'; "
    "'fine workmanship, full solder joints, stable' → "
    "'аккуратная сборка, полные паяные соединения, стабильность'; "
    "'Built-in solar controller' → 'Встроенный солнечный контроллер'; "
    "'Save space, reduce packing costs, make wiring more convenient' → "
    "'Экономия места, ниже стоимость упаковки, удобнее монтаж'; "
    "'High frequency copper wire transformer' → "
    "'Высокочастотный трансформатор с медной обмоткой'; "
    "'Light weight, large load current, good impact resistance, stable, high efficiency' → "
    "'Малый вес, большой ток нагрузки, хорошая устойчивость к ударам, стабильность, высокая эффективность'. "
    "Keep the circuit boards, copper coils, wires and callout lines. Do not redesign. " + _KEEP
)

_A1_HP_WIRE = (
    "This is a white wiring diagram of a white inverter seen from the rear. Two batteries "
    "are at the lower left, solar panels on the right, a grid box and generator at the lower "
    "left, and household loads at the lower right. Translate only these English overlay labels: "
    "'Solar Panels 2' → 'Солнечные панели 2'; "
    "'Solar Panels 1' → 'Солнечные панели 1'; "
    "'Batteries' → 'Аккумуляторы'; "
    "'Power Grid' → 'Электросеть'; "
    "'or' → 'или'; "
    "'Generator' → 'Генератор'; "
    "'AC Input' → 'Вход AC'; "
    "'AC Output' → 'Выход AC'; "
    "'AC Loads' → 'Нагрузки AC'. "
    "Keep PE, N, L, the plus and minus marks, the colored wires, fans and breakers. "
    "Do NOT change battery casing text XD65-12, CE, or the small rear-panel silkscreen "
    "AC INPUT / AC OUTPUT / BREAKER. Do not redesign the diagram. " + _KEEP
)

_A1_ZRS_WIRE = (
    "This is a white wiring diagram of a gray-and-black floor inverter. Solar panels are at "
    "the upper left, four batteries at the lower left, a generator and transmission tower at "
    "the upper right, and a computer plus two monitors at the lower right. Translate only "
    "these English overlay labels: "
    "'Solar Panels' → 'Солнечные панели'; "
    "'Batteries (Optional)' → 'Аккумуляторы (опция)'; "
    "'Off-Grid Hybrid Solar Inverter' → 'Автономный гибридный солнечный инвертор'; "
    "'(Can work without battery)' → '(Может работать без аккумулятора)'; "
    "'Generator' → 'Генератор'; "
    "'or' → 'или'; "
    "'Power Grid' → 'Электросеть'; "
    "'AC Loads' → 'Нагрузки AC'. "
    "Keep the dashed red arrows, plus and minus marks, and the products. "
    "Do NOT change the inverter display, SOLAR INVERTER casing text, or battery casing. "
    "Do not redesign the diagram. " + _KEEP
)

_A1_SCENE = (
    "This is a marketing banner: a green top bar, two inverters, and four application photos "
    "along the bottom with green caption bars. Translate only these English overlay labels: "
    "'Customizable - OEM - Factory Wholesale' → "
    "'Индивидуальный заказ - OEM - Оптовые поставки с завода'; "
    + _APP_LABELS
    + " Keep OEM, both inverters, the four photos and the arrows. "
    "Do NOT change SOLAR INVERTER casing text or the displays. Do not redesign the banner. "
    + _KEEP
)

_SNEC = (
    "This is a blue-and-white invitation poster for an expo. A product lineup sits at the "
    "lower right, a QR code at the lower left, and a Shanghai skyline behind. Translate only "
    "these English overlay lines: "
    "'2020 SNEC PV POWER EXPO' → '2020 SNEC PV POWER EXPO'; "
    "'Shanghai New International Expo Centre (SNIEC)' → "
    "'Шанхайский новый международный выставочный центр (SNIEC)'; "
    "'August 8~10, 2020' → '8–10 августа 2020'; "
    "'Booth E5 106-107' → 'Стенд E5 106-107'; "
    "'Sincerely invite you to come.' → 'Искренне приглашаем вас.'. "
    "Keep SNEC, SNIEC, E5 106-107, the xindun GREENPOWER logo, "
    "'Guangdong Xindun Power Technology Co.,Ltd.', the QR code, the skyline and every product. "
    "Do NOT change product displays or casing. Do not redesign the poster. " + _KEEP
)

_GZ_BANNER = (
    "This is a blue invitation banner over a Guangzhou skyline. Translate only these English "
    "overlay lines: "
    "'SOLAR PV WORLD EXPO 2020' → 'SOLAR PV WORLD EXPO 2020'; "
    "'(PV GUANGZHOU)' → '(PV ГУАНЧЖОУ)'; "
    "'Date: August 16-18, 2020' → 'Дата: 16–18 августа 2020'; "
    "'Venue: China Import & Export Fair Complex(Area A)' → "
    "'Место: Комплекс Китайской ярмарки импорта и экспорта (зона A)'; "
    "'Hall 2.1 B728' → 'Зал 2.1 B728'; "
    "'Sincerely invite you to come' → 'Искренне приглашаем вас'. "
    "Keep SOLAR PV WORLD EXPO 2020, Hall 2.1 B728, "
    "'Guangdong Xindun Power Technology Co., Ltd', the skyline and the white divider. "
    "Do not redesign the banner. " + _KEEP
)

_GZ_POSTER = (
    "This is a tall blue invitation poster with a Guangzhou tower and hall, a product lineup "
    "at the bottom, and a QR code at the lower left. Translate only these English overlay lines: "
    "'SOLAR PV WORLD EXPO 2020' → 'SOLAR PV WORLD EXPO 2020'; "
    "'(PV GUANGZHOU)' → '(PV ГУАНЧЖОУ)'; "
    "'Date: August 16-18, 2020' → 'Дата: 16–18 августа 2020'; "
    "'Venue: China Import & Export Fair Complex(Area A)' → "
    "'Место: Комплекс Китайской ярмарки импорта и экспорта (зона A)'; "
    "'Hall 2.1 B728' → 'Зал 2.1 B728'; "
    "'Sincerely invite you to come' → 'Искренне приглашаем вас'; "
    "'Official Website' → 'Официальный сайт'. "
    "Keep SOLAR PV WORLD EXPO 2020, Hall 2.1 B728, the xindun GREENPOWER logo, "
    "'Guangdong Xindun Power Technology Co., Ltd', the QR code, the buildings and every product. "
    "Do NOT change product displays or casing. Do not redesign the poster. " + _KEEP
)

_ONLINE_BANNER = (
    "This is a dark blue invitation banner with a gold A logo and faint Alibaba.com Online "
    "Trade Show watermark. Translate only these English overlay lines: "
    "'Alibaba.com Online Trade Show' → 'Онлайн-выставка Alibaba.com'; "
    "'WELCOME TO OUR LIVE SHOW' → 'ДОБРО ПОЖАЛОВАТЬ НА НАШУ ПРЯМУЮ ТРАНСЛЯЦИЮ'; "
    "'INVITATION LETTER' → 'ПРИГЛАСИТЕЛЬНОЕ ПИСЬМО'; "
    "'PRODUCT CATEGORY' → 'КАТЕГОРИЯ ПРОДУКЦИИ'; "
    "'POWER INVERTER / SOLAR CONTROLLER / SOLAR SYSTEM' → "
    "'СИЛОВОЙ ИНВЕРТОР / СОЛНЕЧНЫЙ КОНТРОЛЛЕР / СОЛНЕЧНАЯ СИСТЕМА'; "
    "'TIME' → 'ВРЕМЯ'; "
    "'(BEIJING TIME)' → '(ПЕКИНСКОЕ ВРЕМЯ)'. "
    "Keep Alibaba.com, the gold A logo, the dates 31ST JULY and 6TH AUGUST, and the clock times. "
    "Do not redesign the banner. " + _KEEP
)

_ONLINE_POSTER = (
    "This is a tall dark-blue invitation poster. A QR code is on the left, and a blue inverter, "
    "an orange MPPT controller, batteries and solar panels sit at the bottom. Translate only "
    "these English overlay lines: "
    "'Alibaba.com Online Trade Show' → 'Онлайн-выставка Alibaba.com'; "
    "'WELCOME TO OUR LIVE SHOW' → 'ДОБРО ПОЖАЛОВАТЬ НА НАШУ ПРЯМУЮ ТРАНСЛЯЦИЮ'; "
    "'INVITATION LETTER' → 'ПРИГЛАСИТЕЛЬНОЕ ПИСЬМО'; "
    "'PRODUCT CATEGORY' → 'КАТЕГОРИЯ ПРОДУКЦИИ'; "
    "'POWER INVERTER / SOLAR CONTROLLER / SOLAR SYSTEM' → "
    "'СИЛОВОЙ ИНВЕРТОР / СОЛНЕЧНЫЙ КОНТРОЛЛЕР / СОЛНЕЧНАЯ СИСТЕМА'; "
    "'TIME' → 'ВРЕМЯ'; "
    "'(BEIJING TIME)' → '(ПЕКИНСКОЕ ВРЕМЯ)'. "
    "Keep Alibaba.com, the gold A logo, the dates 31ST JULY and 6TH AUGUST, the clock times, "
    "the QR code, MPPT SOLAR CONTROLLER, XD150-12, CE, ISO and the xindun logo. "
    "Do NOT change product casing text or displays. Do not redesign the poster. " + _KEEP
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ru": alt, "title_ru": alt}


U = {
    "a1_hero": "https://www.xindun-power.com/uploadfile/upload/2021-12/23/batterylesssolarinverteroffgrid-87b9c.jpg",
    "a1_hp1": "https://www.xindun-power.com/uploadfile/upload/2021-07/06/HPinverterdetails_01.jpg",
    "a1_hp2": "https://www.xindun-power.com/uploadfile/upload/2021-07/07/HPsolarinverterdetails_02.jpg",
    "a1_hpw": "https://www.xindun-power.com/uploadfile/upload/2021-07/07/HPsolarinverterwiringdiagram.jpg",
    "a1_zrs": "https://www.xindun-power.com/uploadfile/upload/2021-12/23/batterylessinverterzrs.jpg",
    "a1_zrsw": "https://www.xindun-power.com/uploadfile/upload/2021-12/23/zrs5ksolarinverterwire.jpg",
    "a1_scene": "https://www.xindun-power.com/uploadfile/upload/2021-12/23/Whereisthebatterylesssolarinvertersuitablefor-38d48.jpg",
    "a1_office": "https://www.xindun-power.com/uploadfile/upload/2021-08/12/xindunoffice.jpg",
    "a1_factory": "https://www.xindun-power.com/uploadfile/upload/2020-09/05/gongchangtupian.jpg",
    "a2_hero": "https://www.xindun-power.com/uploadfile/upload/2021-12/22/Lowfrequencyinverter.jpg",
    "a2_lf": "https://www.xindun-power.com/uploadfile/upload/2020-08/06/Lowfrequencyinverter.jpg",
    "a2_hf": "https://www.xindun-power.com/uploadfile/upload/2020-08/06/Highfrequencyinverter.jpg",
    "a3_hero": "https://www.xindun-power.com/uploadfile/upload/2020-08/11/SNEC2020PVPOWEREXPOINVITATIONXINDUN.jpg",
    "a3_body": "https://www.xindun-power.com/uploadfile/upload/2020-07/29/XINDUN2020SNECPVPOWEREXPO.jpg",
    "a4_hero": "https://www.xindun-power.com/uploadfile/upload/2020-08/11/GuangzhouSolarPVWorldExpo2020.jpg",
    "a4_body": "https://www.xindun-power.com/uploadfile/upload/2020-08/11/guangzhouzhanyaoqinghanyingwen.jpg",
    "a5_hero": "https://www.xindun-power.com/uploadfile/upload/2020-08/11/PowerEquipmentIndustryOnlineExpoXINDUN.jpg",
    "a5_body": "https://www.xindun-power.com/uploadfile/upload/2020-07/29/XindunInvitationLetterforthePowerEquipmentIndustryOnlineExpo.jpg",
}

DUOMI_BY_URL = {
    U["a1_hero"]: _A1_HERO,
    U["a1_hp1"]: _A1_HP_FRONT,
    U["a1_hp2"]: _A1_HP_INSIDE,
    U["a1_hpw"]: _A1_HP_WIRE,
    U["a1_zrsw"]: _A1_ZRS_WIRE,
    U["a1_scene"]: _A1_SCENE,
    U["a3_hero"]: _SNEC,
    U["a3_body"]: _SNEC,
    U["a4_hero"]: _GZ_BANNER,
    U["a4_body"]: _GZ_POSTER,
    U["a5_hero"]: _ONLINE_BANNER,
    U["a5_body"]: _ONLINE_POSTER,
}

IMAGE_SOURCES = [
    [
        _im(U["a1_hero"], "Автономный солнечный инвертор без аккумулятора"),
        _im(U["a1_hp1"], "Солнечный инвертор HP без аккумулятора"),
        _im(U["a1_hp2"], "Детали солнечного инвертора HP без аккумулятора"),
        _im(U["a1_hpw"], "Как использовать инвертор HP без аккумулятора"),
        _im(U["a1_zrs"], "Автономный солнечный инвертор ZRS без аккумулятора"),
        _im(U["a1_zrsw"], "Как использовать инвертор ZRS без аккумулятора"),
        _im(U["a1_scene"], "Где подходит солнечный инвертор без аккумулятора"),
        _im(U["a1_office"], "Xindun — производитель инверторов без аккумулятора"),
        _im(U["a1_factory"], "Xindun — производитель солнечных инверторов без аккумулятора"),
    ],
    [
        _im(U["a2_hero"], "Разница между низкочастотным инвертором и высокочастотным инвертором"),
        _im(U["a2_lf"], "Низкочастотный инвертор"),
        _im(U["a2_hf"], "Высокочастотный инвертор"),
    ],
    [
        _im(U["a3_hero"], "Xindun приглашает на выставку SNEC 2020 PV POWER EXPO"),
        _im(U["a3_body"], "XINDUN 2020 SNEC PV POWER EXPO"),
    ],
    [
        _im(U["a4_hero"], "Xindun Power ждёт вас на Solar PV World Expo 2020 в Гуанчжоу"),
        _im(U["a4_body"], "Solar PV World Expo 2020 в Гуанчжоу — Xindun"),
    ],
    [
        _im(U["a5_hero"], "Пригласительное письмо Xindun на онлайн-выставку отрасли энергетического оборудования"),
        _im(U["a5_body"], "Приглашение Xindun на онлайн-выставку энергетического оборудования"),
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
