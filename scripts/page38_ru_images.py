#!/usr/bin/env python3
"""Prepare page 38 Russian images.

Listing heroes are index 0 and become featured_media only.
Articles 1, 3 and 4: the listing hero is the first in-article image.
Articles 2 and 5: the listing hero is the second in-article image.
The listing hero is not repeated in the body.

Duomi gpt-image-2 only for English marketing headlines.
The pure-sine-wave factory collage has only the xindun GREENPOWER logo and is compressed.
Product casing text, battery labels, model numbers and the company logo stay unchanged.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import page21_ru_images as engine  # noqa: E402

PAGE_NUM = 38

_KEEP = (
    "Keep arrows, icons, colors, people, products and the background. "
    "Do not move products or people. Do not add objects or labels that are not already in the image. "
    "Do not redesign the poster. "
    "Do NOT change the xindun logo, Xindun GREEN POWER, GREENPOWER, "
    "product casing text, model numbers, display readings, port silkscreen, CE marks, "
    "Chinese characters, certificates, wall company names, or the URL www.xindun-power.com "
    "and xindun-power.com. "
    "Do not change words printed on batteries or inverters such as ZAMDON, SMITER, "
    "Valve Regulated Sealed GEL Battery, 12V-150Ah, 24V 100Ah, XD45-12, "
    "PURE SINE WAVE, or HYBRID SOLAR INVERTER."
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ru": alt, "title_ru": alt}


U = {
    "psw": "https://www.xindun-power.com/uploadfile/2023/03/15/202303151457135502.jpg",
    "pswfac": "https://www.xindun-power.com/uploadfile/2023/03/15/202303151500062410.jpg",
    "brandq": "https://www.xindun-power.com/uploadfile/2023/02/11/202302111445501505.jpg",
    "brandline": "https://www.xindun-power.com/uploadfile/2023/02/11/202302111449057346.jpg",
    "oemq": "https://www.xindun-power.com/uploadfile/2023/02/16/202302161713257274.jpg",
    "oemfac": "https://www.xindun-power.com/uploadfile/2023/02/16/202302161716322207.jpg",
    "batq": "https://www.xindun-power.com/uploadfile/2023/02/21/202302210921152581.jpg",
    "battypes": "https://www.xindun-power.com/uploadfile/2023/02/21/202302210923235508.jpg",
    "lifepoq": "https://www.xindun-power.com/uploadfile/2023/02/21/202302210945191251.jpg",
    "lifepoline": "https://www.xindun-power.com/uploadfile/2023/02/21/202302210948179635.jpg",
}

_PSW = (
    "A marketing banner. Left side is white with a blue headline, two grey lines and a red URL pill. "
    "Right side shows three inverter products on a blue and purple shape. "
    "Translate only the headline and the two grey lines. Keep the same colors and the same line count. "
    "Headline 'Pure Sine Wave Inverter' → 'Инвертор чистой синусоиды'. Keep it one line. "
    "Grey line 'Great output waveform' → 'Отличная форма сигнала'. "
    "Grey line 'Higher quality than the grid' → 'Качество выше, чем у сети'. "
    "Keep the red pill www.xindun-power.com unchanged. Keep the xindun GREENPOWER logo. "
    "Do not change text printed on the three products. " + _KEEP
)

_BRANDQ = (
    "A split banner: grey text panel on the left, a field of solar panels on the right, "
    "a green diagonal stripe between them. "
    "Translate only the three brown headline lines. Keep three lines and the brown color. "
    "Line 1 'Which stand alone' → 'Какая марка'. "
    "Line 2 'solar inverter brand' → 'автономного солнечного'. "
    "Line 3 'is best?' → 'инвертора лучшая?'. "
    "Keep the orange xindun-power.com badge unchanged. Keep the xindun GREENPOWER logo. "
    "Do not change the solar panels, field or sky. " + _KEEP
)

_BRANDLINE = (
    "A product lineup in front of a blue house with rooftop solar panels. "
    "Translate only the three blue overlay lines above the products. Keep three lines. "
    "Line 1 'XINDUN stand alone solar inverter brand' → 'Марка автономных инверторов XINDUN'. "
    "Line 2 'Low Frequency & High Frequency Type' → 'Низкочастотный и высокочастотный тип'. "
    "Line 3 'Inverters 300W-160KW' → 'Инверторы 300 Вт–160 кВт'. "
    "Keep the black box xindun-power.com unchanged. Keep the xindun GREENPOWER logo. "
    "Do NOT change text printed on the inverter casings, displays, buttons or ports. " + _KEEP
)

_OEMQ = (
    "A green and yellow marketing banner. A circular factory photo sits on the right. "
    "Translate only the four stacked headline words on the left. Keep four lines. "
    "Keep 'How to choose' and 'OEM' white, and 'Solar Inverter' and 'manufacturer?' yellow. "
    "Line 1 white 'How to choose' → 'Как выбрать'. "
    "Line 2 yellow 'Solar Inverter' → 'солнечный инвертор'. "
    "Line 3 white 'OEM' → 'OEM'. "
    "Line 4 yellow 'manufacturer?' → 'производителя?'. "
    "Keep the green xindun-power.com pill unchanged. Keep the xindun GREENPOWER logo. "
    "Do not change the factory photo or the people. " + _KEEP
)

_OEMFAC = (
    "A factory collage: a large production line on top and two smaller factory photos below. "
    "A blue caption bar crosses the large photo. "
    "Translate only that one blue caption line: "
    "'Xindun solar inverter oem manufacturer' → 'OEM-производитель инверторов Xindun'. "
    "Keep it one line, blue with a white outline, in the same place. "
    "Keep the xindun GREENPOWER logo. Do not change the workers, machines or inverters. " + _KEEP
)

_BATQ = (
    "A dark blue marketing banner with batteries and a glowing blue battery icon. "
    "Translate only the white headline across the top. Keep it one line. "
    "Replace the English headline with exactly this Russian sentence, with a space between every word: "
    "'Лучший аккумулятор для солнечной системы?'. "
    "Do not join words. The words лучше and для must not be stuck together. "
    "Keep the xindun GREENPOWER logo. "
    "Do NOT change text printed on the batteries: ZAMDON, 12V-150Ah, SMITER, "
    "Valve Regulated Sealed GEL Battery, XD45-12, CE marks or Chinese characters. " + _KEEP
)

_BATTYPES = (
    "A blue marketing banner. Three black headline lines sit on a white circle, "
    "with a black 'Know More' button below them. The right side is a house with rooftop panels. "
    "Translate only the three headline lines and the button. Keep three lines and the button. "
    "Line 1 'Lead acid AGM battery' → 'Свинцово-кислотный AGM'. "
    "Line 2 'Gel battery' → 'Гелевый аккумулятор'. "
    "Line 3 'Lithium battery' → 'Литиевый аккумулятор'. "
    "Button 'Know More' → 'Подробнее'. "
    "Keep the xindun GREENPOWER logo. Do not change the house, panels or battery icon. " + _KEEP
)

_LIFEPOQ = (
    "A landscape banner: solar panel and two batteries on grass under a blue and yellow sky. "
    "Translate only the two white headline lines. Keep two lines. "
    "Line 1 'How to select solar LiFepo4' → 'Как выбрать производителя'. "
    "Line 2 'battery manufacturer?' → 'аккумуляторов LiFePO4?'. "
    "Keep the xindun GREENPOWER logo. "
    "Do NOT change text printed on the batteries, including ZAMDON, 24V 100Ah and Chinese characters. "
    "Do not change the solar panel or the grass. " + _KEEP
)

_LIFEPOLINE = (
    "A light blue banner. A round factory photo of battery rows is on the left. "
    "Three blue text lines are on the right, over a faint XD watermark. "
    "Translate only those three blue lines. Keep three lines and the blue color. "
    "Line 1 'XINDUN:' → 'XINDUN:'. "
    "Line 2 'liFepo4 battery' → 'аккумулятор LiFePO4'. "
    "Line 3 'for solar system' → 'для солнечной системы'. "
    "Keep the faint XD watermark. Keep the xindun GREENPOWER logo. "
    "Do not change the factory photo, batteries or workers. " + _KEEP
)

DUOMI_BY_URL = {
    U["psw"]: _PSW,
    U["brandq"]: _BRANDQ,
    U["brandline"]: _BRANDLINE,
    U["oemq"]: _OEMQ,
    U["oemfac"]: _OEMFAC,
    U["batq"]: _BATQ,
    U["battypes"]: _BATTYPES,
    U["lifepoq"]: _LIFEPOQ,
    U["lifepoline"]: _LIFEPOLINE,
}

_OEM_ALT = "Компания OEM хороших инверторов чистой синусоиды"
_BAT_ALT = "Лучший аккумулятор для системы солнечных панелей"

IMAGE_SOURCES = [
    [
        _im(U["psw"], _OEM_ALT),
        _im(U["pswfac"], _OEM_ALT),
    ],
    [
        _im(U["brandline"], "Марка автономного инвертора"),
        _im(U["brandq"], "Марка автономного солнечного инвертора"),
    ],
    [
        _im(U["oemq"], "OEM-производитель солнечных инверторов"),
        _im(U["oemfac"], "Производитель солнечных инверторов"),
    ],
    [
        _im(U["batq"], _BAT_ALT),
        _im(U["battypes"], _BAT_ALT),
    ],
    [
        _im(U["lifepoline"], "Производитель солнечных аккумуляторов LiFePO4"),
        _im(U["lifepoq"], "Производитель солнечных аккумуляторов"),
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
