#!/usr/bin/env python3
"""Prepare page 49 Russian images.

Listing heroes are index 0 and become featured_media only.

Article 1: the only image is the listing hero. Three red English selection
lines are translated by Duomi. The xindun logo, panels, cabinet and fridge stay.
Article 2: the only image is a product lineup with the logo and casing text.
Compress-only. The body has no image.
Article 3: the only image is a product lineup with the logo and casing text.
Compress-only. The HTML caption stays in the body; the photo does not.
Article 4: the listing hero is the configuration banner. English list text is
translated by Duomi. The house diagram stays in the body; Duomi translates its
English labels.
Article 5: the listing hero is a rooftop photo. SOLAR GENERATOR is casing text.
Compress-only, and it is not repeated in the body. The product kit stays in
the body. XD50-12 and SOLAR GENERATOR are casing text. Compress-only.

Duomi gpt-image-2 only where English marketing copy or diagram labels are overlaid.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import page21_ru_images as engine  # noqa: E402

PAGE_NUM = 49

_BANNER_150KW = (
    "A marketing banner on a blue sky: solar panels on the left, a black inverter "
    "cabinet in the center, a silver refrigerator on the right, and a black cable "
    "between the cabinet and the fridge. Three red numbered English lines sit at "
    "the bottom. Translate only those three lines, each in the same place and the "
    "same red color: "
    "'1.The total power of the solar panels in the system should not exceed 80% of the inverter power.' "
    "→ '1. Суммарная мощность солнечных панелей в системе не должна превышать 80% мощности инвертора.'; "
    "'2.The total power of the load connected to the inverter does not exceed 80% of power of the inverter.' "
    "→ '2. Суммарная мощность нагрузки, подключённой к инвертору, не превышает 80% мощности инвертора.'; "
    "'3.The inverter needs to be selected according to the type of load.' "
    "→ '3. Инвертор нужно выбирать по типу нагрузки.'. "
    "Keep each line on one line if it already fits. "
    "Do NOT change the xindun logo, the solar panels, the black cabinet, the "
    "refrigerator, the cable, or the blue background. Do not add objects. "
    "Do not redesign the banner."
)

_BANNER_100KVA = (
    "A marketing banner on a peach background. On the left is a black English "
    "configuration list. On the right are a black inverter cabinet, solar panels, "
    "batteries, yellow combiner boxes, and red and black cables. "
    "Translate only the left English list, in the same place and the same black "
    "type: "
    "'100KVA solar power system' → 'Солнечная энергосистема 100 кВА'; "
    "'configurations:' → 'конфигурации:'; "
    "'1.three phase solar inverter' → '1. трёхфазный солнечный инвертор'; "
    "'2. MONO solar panels' → '2. солнечные панели MONO'; "
    "'3.2 PCS 384V 100A MPPT' → '3. 2 шт. MPPT 384 В 100 А'; "
    "'4.96PCS 12V 200AH gel batteries' → '4. 96 шт. гелевых аккумуляторов 12 В 200 А·ч'; "
    "'5.4PCS PV combiner(2 in 1 out)' → '5. 4 шт. PV-комбайнер (2 входа 1 выход)'; "
    "'6.solar Panel Mounting Rack' → '6. монтажная стойка для солнечных панелей'. "
    "Keep MONO and MPPT. Keep the list left-aligned. "
    "Do NOT change the xindun logo or GREENPOWER, the cabinet, panels, batteries, "
    "combiner boxes, or cables. Do not add objects. Do not redesign the banner."
)

_DIAGRAM_HOUSE = (
    "A house wiring diagram: solar panels on the roof, a power pole on the right, "
    "a black inverter cabinet, two orange charge controllers, batteries, and a "
    "desk with a computer on the left. Colored wires stay where they are. "
    "Translate only these English labels inside the white boxes, each in the same place: "
    "'Solar Panels' → 'Солнечные панели'; "
    "'Solar Combiner Box' → 'Солнечный комбайнер'; "
    "'Power grid' → 'Электросеть'; "
    "'Solar Inverter' → 'Солнечный инвертор'; "
    "'Solar Charge Controller' → 'Солнечный контроллер заряда'; "
    "'Batteries' → 'Аккумуляторы'. "
    "Keep each label on the same number of lines if it already wraps. "
    "Do NOT change the inverter display, the controller screens, the computer, "
    "the sun, the house, or the wires. Do not add objects. Do not redesign the diagram."
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ru": alt, "title_ru": alt}


U = {
    "a1": "https://www.xindun-power.com/uploadfile/upload/2022-02/10/SuitableInverterfor150KWSolarPowerSystem-a093d.jpg",
    "a2": "https://www.xindun-power.com/uploadfile/upload/2022-01/17/InvertewholesaleinsouthAfrica.jpg",
    "a3": "https://www.xindun-power.com/uploadfile/upload/2022-01/15/whatisahybridsolarinverter.jpg",
    "a4_hero": "https://www.xindun-power.com/uploadfile/upload/2022-01/06/solarpowersystem.jpg",
    "a4_diagram": "https://www.xindun-power.com/uploadfile/upload/2022-01/06/Howmuchisacomplete100KVAsolarpowersystem.jpg",
    "a5_hero": "https://www.xindun-power.com/uploadfile/upload/2022-01/05/whatthingsdoineedtoinstallsolarsystemformyhouse.jpg",
    "a5_kit": "https://www.xindun-power.com/uploadfile/upload/2022-01/05/installsolarsystem.jpg",
}

DUOMI_BY_URL = {
    U["a1"]: _BANNER_150KW,
    U["a4_hero"]: _BANNER_100KVA,
    U["a4_diagram"]: _DIAGRAM_HOUSE,
}

IMAGE_SOURCES = [
    [
        _im(U["a1"], "Подходящий инвертор для солнечной энергосистемы 150 кВт"),
    ],
    [
        _im(U["a2"], "Оптовая продажа инверторов в Южной Африке"),
    ],
    [
        _im(U["a3"], "Что такое гибридный солнечный инвертор"),
    ],
    [
        _im(U["a4_hero"], "Комплектная солнечная система"),
        _im(U["a4_diagram"], "Сколько стоит комплектная солнечная энергосистема 100 кВА"),
    ],
    [
        _im(U["a5_hero"], "Что нужно чтобы установить солнечную систему для дома"),
        _im(U["a5_kit"], "Установка солнечной системы для дома"),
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
