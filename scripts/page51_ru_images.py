#!/usr/bin/env python3
"""Prepare page 51 Russian images.

Listing heroes are index 0 and become featured_media only.

Article 1: the only image is a factory floor with the logo. Compress-only.
Article 2: the only image is an off-grid house diagram. Duomi translates
Solar Panels, Solar Generator and Power grid. The logo stays.
Article 3: the only image is a product lineup. HP, LS, WD, HDSX, DA and DP
are model labels. Compress-only.
Article 4: the listing hero is the 600x400 notice crop. Duomi translates the
English notice. The 600x846 poster stays in the body and also uses Duomi.
The logo, QR code and company name stay.
Article 5: the listing hero is the product-features banner. Duomi translates
the English feature list. The sine-wave photo uses Duomi for «Pure sine wave»
and keeps U and t. The installation photo is compress-only; SOLAR POWER SYSTEM
is casing text.

Duomi gpt-image-2 only where English marketing copy or diagram labels are overlaid.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import page21_ru_images as engine  # noqa: E402

PAGE_NUM = 51

_KEEP = (
    "Keep arrows, wires, icons, products, colors and the background. "
    "Do not move products. Do not add objects or labels that are not already in the image. "
    "Do not redesign the poster. "
    "Do NOT change the xindun logo, GREENPOWER, product casing text, model numbers, "
    "display readings, port silkscreen, CE marks, certificates, the QR code, "
    "or the URL https://www.xindun-power.com."
)

_DIAGRAM_OFFGRID = (
    "This is a house wiring diagram. Solar panels sit on a red roof, a white solar "
    "generator stands in the room, appliances are on the left, and a power pole is "
    "on the right. Translate only these English overlay labels, each in the same "
    "white callout box: "
    "'Solar Panels' → 'Солнечные панели'; "
    "'Solar Generator' → 'Солнечный генератор'; "
    "'Power grid' → 'Электросеть'. "
    "Keep the yellow sun rays, colored wires, appliances, house and sky unchanged. "
    "Do NOT change the xindun GREENPOWER logo. Do not redesign the diagram. " + _KEEP
)

_NOTICE_CROP = (
    "This is a beige Chinese New Year notice card with a faint tiger watermark. "
    "Translate every English sentence on the card into Russian, keeping the same "
    "layout, colors, line breaks and alignment: "
    "'CHINESE NEW YEAR' → 'КИТАЙСКИЙ НОВЫЙ ГОД'; "
    "'HOLIDAYS NOTICE' → 'УВЕДОМЛЕНИЕ О ПРАЗДНИКАХ'; "
    "'HAPPY NEW YEAR' → 'С НОВЫМ ГОДОМ'; "
    "'At the end of this year and the New Year is coming, we Xindun Power sincerely "
    "thank all new and old customers for their support and trust in our company! We "
    "will give back to our customers with better products and sincere service. Here, "
    "all employees of our company wish you all a happy new year, a happy family, good "
    "health and full wealth!' → "
    "'В конце этого года и с приближением Нового года мы, Xindun Power, искренне "
    "благодарим всех новых и старых клиентов за поддержку и доверие к нашей компании! "
    "Мы отблагодарим наших клиентов лучшими изделиями и искренним сервисом. Здесь все "
    "сотрудники нашей компании желают вам счастливого Нового года, счастливой семьи, "
    "крепкого здоровья и полного достатка!'; "
    "'In order to better cooperate with your company's work arrangements, combined "
    "with our company's production situation, the arrangements for the Spring Festival "
    "of 2022 are as follows:' → "
    "'Чтобы лучше согласовать рабочие планы вашей компании и с учётом производственной "
    "ситуации нашей компании, распоряжения на Праздник Весны 2022 года следующие:'; "
    "'Holiday time: January 23 to February 8, 2022' → "
    "'Время отпуска: с 23 января по 8 февраля 2022 года'; "
    "'Start time: February 9th formally go to work' → "
    "'Время начала работы: 9 февраля официально выходим на работу'. "
    "Keep the company name Xindun Power in Latin letters. Keep the beige background, "
    "the tiger watermark, the red rules and the decorative corners. Do not add a logo "
    "that is not already on this crop. Do not redesign the card."
)

_NOTICE_POSTER = (
    "This is a vertical Chinese New Year poster: red patterned background, orange "
    "tiled roof, clouds, trees, a hanging scroll, and the xindun GREENPOWER logo at "
    "the top left. Translate every English sentence on the scroll into Russian, "
    "keeping the same layout, colors, line breaks and alignment: "
    "'CHINESE NEW YEAR' → 'КИТАЙСКИЙ НОВЫЙ ГОД'; "
    "'HOLIDAYS NOTICE' → 'УВЕДОМЛЕНИЕ О ПРАЗДНИКАХ'; "
    "'HAPPY NEW YEAR' → 'С НОВЫМ ГОДОМ'; "
    "'At the end of this year and the New Year is coming, we Xindun Power sincerely "
    "thank all new and old customers for their support and trust in our company! We "
    "will give back to our customers with better products and sincere service. Here, "
    "all employees of our company wish you all a happy new year, a happy family, good "
    "health and full wealth!' → "
    "'В конце этого года и с приближением Нового года мы, Xindun Power, искренне "
    "благодарим всех новых и старых клиентов за поддержку и доверие к нашей компании! "
    "Мы отблагодарим наших клиентов лучшими изделиями и искренним сервисом. Здесь все "
    "сотрудники нашей компании желают вам счастливого Нового года, счастливой семьи, "
    "крепкого здоровья и полного достатка!'; "
    "'In order to better cooperate with your company's work arrangements, combined "
    "with our company's production situation, the arrangements for the Spring Festival "
    "of 2022 are as follows:' → "
    "'Чтобы лучше согласовать рабочие планы вашей компании и с учётом производственной "
    "ситуации нашей компании, распоряжения на Праздник Весны 2022 года следующие:'; "
    "'Holiday time: January 23 to February 8, 2022' → "
    "'Время отпуска: с 23 января по 8 февраля 2022 года'; "
    "'Start time: February 9th formally go to work' → "
    "'Время начала работы: 9 февраля официально выходим на работу'; "
    "'Please make an order plan in advance, and communicate and coordinate with "
    "relevant personnel of our company.' → "
    "'Пожалуйста, заранее составьте план заказов и согласуйте его с соответствующими "
    "сотрудниками нашей компании.'; "
    "'Thank you for your support and cooperation!' → "
    "'Спасибо за вашу поддержку и сотрудничество!'; "
    "'January 11, 2022' → '11 января 2022 года'. "
    "Keep 'Guangdong Xindun Power Technology Co., Ltd.' unchanged. "
    "Keep the QR code unchanged. Do NOT change the xindun GREENPOWER logo, the roof, "
    "clouds, trees or red background. Do not redesign the poster."
)

_FEATURES = (
    "This is a dark marketing banner. A white inverter and a small black remote "
    "display sit on the right, with blue cables. Translate only the English overlay "
    "on the left, keeping the numbered list, the same place and the same white color: "
    "'Product Features :' → 'Особенности изделия:'; "
    "'Pure sine wave output dc to ac' → 'Выход чистой синусоиды из DC в AC'; "
    "'Support RS485 communication port/APP' → 'Поддержка порта связи RS485/APP'; "
    "'AC first/DC first/energy saving mode' → 'Режим приоритета AC/приоритета DC/энергосбережения'; "
    "'Low frequency, high efficiency' → 'Низкая частота, высокий КПД'; "
    "'Integrated LCD display The display can be external' → "
    "'Встроенный ЖК-дисплей. Дисплей может быть внешним'; "
    "'Built in PWM or MPPT controller' → 'Встроенный контроллер PWM или MPPT'. "
    "Keep the circled numbers 1 to 6. Keep DC, AC, RS485, APP, PWM, MPPT and LCD "
    "as technical abbreviations where they already appear, except LCD may stay LCD. "
    "Keep the URL https://www.xindun-power.com unchanged. "
    "Do NOT change the xindun GREENPOWER logo, the inverter casing, the fan, the "
    "display, or the remote panel. Do not redesign the banner. " + _KEEP
)

_SINE = (
    "This is a white product photo. At the top is a sine-wave graph with axes labeled "
    "U and t. Below the graph is the caption 'Pure sine wave'. At the bottom are an "
    "oscilloscope and a white inverter. Translate only the caption: "
    "'Pure sine wave' → 'Чистая синусоида'. "
    "Keep the axis labels U and t unchanged. "
    "Do NOT change the xindun GREENPOWER logo, the oscilloscope, the inverter casing, "
    "the display, or the waveform. Do not redesign the photo. " + _KEEP
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ru": alt, "title_ru": alt}


U = {
    "a1": "https://www.xindun-power.com/uploadfile/upload/2022-01/13/WhichChinesesolarinverterbrandisthebest.jpg",
    "a2": "https://www.xindun-power.com/uploadfile/upload/2022-01/15/whatmeansoffgridsolarsystem-9ed28.jpg",
    "a3": "https://www.xindun-power.com/uploadfile/upload/2021-12/02/XindunPower.jpg",
    "a4_hero": "https://www.xindun-power.com/uploadfile/upload/2022-01/12/XindunPowerChineseNewYearHolidaysNotice.jpg",
    "a4_poster": "https://www.xindun-power.com/uploadfile/upload/2022-01/12/ChineseNewYearHolidaysNoticeXindunPower.jpg",
    "a5_hero": "https://www.xindun-power.com/uploadfile/upload/2022-01/07/ThebestInverterandBatteryCombinationforHome.jpg",
    "a5_sine": "https://www.xindun-power.com/uploadfile/upload/2022-01/07/inverterandbattery.jpg",
    "a5_install": "https://www.xindun-power.com/uploadfile/upload/2022-01/07/inverterandbatteryforhome.jpg",
}

DUOMI_BY_URL = {
    U["a2"]: _DIAGRAM_OFFGRID,
    U["a4_hero"]: _NOTICE_CROP,
    U["a4_poster"]: _NOTICE_POSTER,
    U["a5_hero"]: _FEATURES,
    U["a5_sine"]: _SINE,
}

IMAGE_SOURCES = [
    [
        _im(U["a1"], "Какой китайский бренд солнечных инверторов лучший"),
    ],
    [
        _im(U["a2"], "Что означает автономная солнечная система"),
    ],
    [
        _im(U["a3"], "Каталог инверторов Xindun Power"),
    ],
    [
        _im(U["a4_hero"], "Уведомление о праздниках китайского Нового года Xindun Power"),
        _im(U["a4_poster"], "Уведомление о праздниках китайского Нового года — Xindun Power"),
    ],
    [
        _im(U["a5_hero"], "Лучшая комбинация инвертора и аккумулятора для дома"),
        _im(U["a5_sine"], "Инвертор и аккумулятор"),
        _im(U["a5_install"], "Инвертор и аккумулятор для дома"),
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
