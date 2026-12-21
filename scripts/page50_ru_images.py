#!/usr/bin/env python3
"""Prepare page 50 Russian images.

Listing heroes are index 0 and become featured_media only.

Article 1: the only image is the DC/AC diagram. Duomi translates the English
diagram labels. DC, AC, V, t and the product casing POWER INVERTER W9 stay.
Article 2: the listing hero is a dam landscape with the logo and the site URL.
Compress-only. The product lineup stays in the body. Compress-only.
Article 3: the only image is a product photo. ALL IN ONE SOLAR GENERATOR and
SOLAR POWER INVERTER are casing text. Compress-only. The body has no image.
Article 4: the listing hero is a showroom photo. Compress-only. The product
lineup stays in the body. Compress-only.
Article 5: the listing hero is a product lineup. Compress-only, and it is not
repeated in the body. The assembly photo and the factory floor stay in the
body. Compress-only.

Duomi gpt-image-2 only where English marketing copy or diagram labels are overlaid.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import page21_ru_images as engine  # noqa: E402

PAGE_NUM = 50

_DIAGRAM_DCAC = (
    "A technical diagram on a black background. At the top is a white inverter. "
    "Below it, a DC waveform is on the left, an orange arrow and the word Inverter "
    "are in the center, and an AC sine wave is on the right. Two orange caption "
    "lines sit at the bottom. "
    "Translate only these English overlay labels, each in the same place and the "
    "same color: "
    "'Inverter' → 'Инвертор'; "
    "'The current magnitude and direction are the same' → "
    "'Величина и направление тока одинаковы'; "
    "'The current magnitude and direction change periodically' → "
    "'Величина и направление тока периодически меняются'. "
    "Keep the Latin labels DC, AC, V and t unchanged. "
    "Keep each caption on one line if it already fits. "
    "Do NOT change the product casing text POWER INVERTER W9, the inverter "
    "display, the waveforms, the orange arrows, or the black background. "
    "Do not add objects. Do not redesign the diagram."
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ru": alt, "title_ru": alt}


U = {
    "a1": "https://www.xindun-power.com/uploadfile/upload/2020-11/17/1-e6067.jpg",
    "a2_hero": "https://www.xindun-power.com/uploadfile/upload/2022-01/21/solarinvertersforsaleinzimbabwe-b6c61.jpg",
    "a2_lineup": "https://www.xindun-power.com/uploadfile/upload/2022-01/21/invertersinzimbabwe.jpg",
    "a3": "https://www.xindun-power.com/uploadfile/upload/2022-01/18/buybatteryinverter.jpg",
    "a4_hero": "https://www.xindun-power.com/uploadfile/upload/2022-01/15/Invertorscompanies-f14a7.jpg",
    "a4_lineup": "https://www.xindun-power.com/uploadfile/upload/2022-01/15/Howtoselectsolarinvertorscompanies-fe3b9.jpg",
    "a5_hero": "https://www.xindun-power.com/uploadfile/upload/2022-01/10/inverter.jpg",
    "a5_assembly": "https://www.xindun-power.com/uploadfile/upload/2022-01/10/inverterdistributors.jpg",
    "a5_factory": "https://www.xindun-power.com/uploadfile/upload/2022-01/10/Xindunislookingforinverterdistributorsaroundthe.jpg",
}

DUOMI_BY_URL = {
    U["a1"]: _DIAGRAM_DCAC,
}

IMAGE_SOURCES = [
    [
        _im(U["a1"], "Применение силовых инверторов"),
    ],
    [
        _im(U["a2_hero"], "Солнечные инверторы на продажу в Зимбабве"),
        _im(U["a2_lineup"], "Инверторы в Зимбабве"),
    ],
    [
        _im(U["a3"], "Купить аккумуляторный инвертор"),
    ],
    [
        _im(U["a4_hero"], "Компании по производству инверторов"),
        _im(U["a4_lineup"], "Как выбрать компании по солнечным инверторам"),
    ],
    [
        _im(U["a5_hero"], "Инвертор"),
        _im(U["a5_assembly"], "Дистрибьюторы инверторов"),
        _im(U["a5_factory"], "Xindun ищет дистрибьюторов инверторов по всему миру"),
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
