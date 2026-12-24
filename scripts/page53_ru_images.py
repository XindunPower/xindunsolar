#!/usr/bin/env python3
"""Prepare page 53 Russian images.

Listing heroes are index 0 and become featured_media only.

Article 1: the listing hero is a product photo of a white inverter. Compress-only.
The PWM controller diagram and the MPPT controller diagram use Duomi for the
English labels. SOLAR CHARGE CONTROLLER and MPPT Solar Charge Controller stay.
Article 2: the listing hero is a power-line photo. Compress-only. The rooftop
house photo is compress-only.
Article 3: the listing hero is a three-phase cabinet photo. Compress-only.
The three-phase waveform uses Duomi for Phase 1 / Phase 2 / Phase3. The A/B/C/N
current sketch has no English marketing overlay and is compress-only; the
xindun GREENPOWER logo stays. The factory collage is compress-only.
Article 4: the only image is the listing hero, a cabinet over a city. Compress-only.
Article 5: the only image is the listing hero, a battery product photo.
Compress-only; XD200-12 casing text stays.

Duomi gpt-image-2 only where English marketing copy or diagram labels are overlaid.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import page21_ru_images as engine  # noqa: E402

PAGE_NUM = 53

_KEEP = (
    "Keep arrows, wires, icons, products, colors and the background. "
    "Do not move products. Do not add objects or labels that are not already in the image. "
    "Do not redesign the poster. "
    "Do NOT change the xindun logo, GREENPOWER, product casing text, model numbers, "
    "display readings, port silkscreen, CE marks, certificates, "
    "or the URL https://www.xindun-power.com."
)

_A1_PWM = (
    "This is a white wiring diagram of solar controllers. Solar panels are on the left, "
    "a blue controller at the top center, batteries on the right, and two larger controllers "
    "in a box at the bottom. Translate only these English overlay labels: "
    "'Solar Panels' → 'Солнечные панели'; "
    "'Solar Controller' → 'Солнечный контроллер' (both occurrences); "
    "'Batteries' → 'Аккумуляторы' (both occurrences); "
    "'Small house usage (12V/24V/48V)' → 'Использование в небольшом доме (12V/24V/48V)'; "
    "'DC Loads' → 'Нагрузки DC'; "
    "'PWM controller' → 'Контроллер PWM'; "
    "'Villa usage (96V/192V/216V/)' → 'Использование на вилле (96V/192V/216V/)'; "
    "'Industrial generation usage (384V)' → 'Промышленное использование генерации (384V)'. "
    "Keep 12V/24V/48V, 96V/192V/216V/, 384V, DC and PWM. "
    "Do NOT change the product casing text SOLAR CHARGE CONTROLLER or the controller displays. "
    "Do not redesign the diagram. " + _KEEP
)

_A1_MPPT = (
    "This is a white wiring diagram of MPPT solar controllers. Each row has solar panels "
    "on the left, an orange controller in the center, and either a light bulb or a battery "
    "on the right. Translate only these English overlay labels: "
    "'Solar Controller' → 'Солнечный контроллер' (both occurrences); "
    "'Solar Panels' → 'Солнечные панели'; "
    "'DC Loads' → 'Нагрузки DC'; "
    "'Batteries' → 'Аккумуляторы'; "
    "'Mppt controller' → 'Контроллер Mppt'. "
    "Keep DC and Mppt. Do NOT change the product casing text MPPT Solar Charge Controller, "
    "the xindun logo, or the controller displays. Do not redesign the diagram. " + _KEEP
)

_A3_WAVE = (
    "This is a white three-phase waveform chart. Three sine waves cross a gray grid. "
    "Translate only these English overlay labels: "
    "'Phase 1' → 'Фаза 1'; "
    "'Phase 2' → 'Фаза 2'; "
    "'Phase3' → 'Фаза 3'. "
    "Keep the numbers 1.0, 0.5, 0, -0.5, -1.0, the degree marks 90°, 180°, 270°, 360°, "
    "and both 120° arrows. Do not change the wave shapes, grid or colors. "
    "Do not redesign the chart. " + _KEEP
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ru": alt, "title_ru": alt}


U = {
    "a1_hero": "https://www.xindun-power.com/uploadfile/upload/2021-12/13/Differentbetweensolarinverterandchargecontroller.jpg",
    "a1_pwm": "https://www.xindun-power.com/uploadfile/upload/2021-12/13/solarcontroller.jpg",
    "a1_mppt": "https://www.xindun-power.com/uploadfile/upload/2021-12/13/Differentbetweeninverterandcontroller.jpg",
    "a2_hero": "https://www.xindun-power.com/uploadfile/upload/2021-12/09/Howtochooseinvertercapacity.jpg",
    "a2_house": "https://www.xindun-power.com/uploadfile/upload/2021-12/09/invertercapacity.jpg",
    "a3_hero": "https://www.xindun-power.com/uploadfile/upload/2021-12/09/3PhaseFrequencyInverter-7927f.jpg",
    "a3_wave": "https://www.xindun-power.com/uploadfile/upload/2021-12/13/Wheretoget18.jpg",
    "a3_abc": "https://www.xindun-power.com/uploadfile/upload/2021-12/09/18.jpg",
    "a3_factory": "https://www.xindun-power.com/uploadfile/upload/2021-12/09/Wheretoget3phasefrequencyinverter.jpg",
    "a4_hero": "https://www.xindun-power.com/uploadfile/upload/2021-12/07/theproperinverterfora3phasemotor.jpg",
    "a5_hero": "https://www.xindun-power.com/uploadfile/upload/2021-12/06/Howtochoosebatteries.jpg",
}

DUOMI_BY_URL = {
    U["a1_pwm"]: _A1_PWM,
    U["a1_mppt"]: _A1_MPPT,
    U["a3_wave"]: _A3_WAVE,
}

IMAGE_SOURCES = [
    [
        _im(U["a1_hero"], "Разница между солнечным инвертором и контроллером заряда"),
        _im(U["a1_pwm"], "Солнечный контроллер"),
        _im(U["a1_mppt"], "Разница между инвертором и контроллером"),
    ],
    [
        _im(U["a2_hero"], "Как выбрать мощность инвертора"),
        _im(U["a2_house"], "Мощность инвертора"),
    ],
    [
        _im(U["a3_hero"], "Трёхфазный частотный инвертор"),
        _im(U["a3_wave"], "Где купить трёхфазный частотный инвертор 18,5 кВт"),
        _im(U["a3_abc"], "Трёхфазный частотный инвертор 18,5 кВт"),
        _im(U["a3_factory"], "Где купить трёхфазный частотный инвертор"),
    ],
    [
        _im(U["a4_hero"], "Подходящий инвертор для трёхфазного двигателя"),
    ],
    [
        _im(U["a5_hero"], "Как выбрать аккумуляторы для инвертора"),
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
