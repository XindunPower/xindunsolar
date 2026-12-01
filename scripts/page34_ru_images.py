#!/usr/bin/env python3
"""Prepare page 34 Russian images.

Listing heroes are index 0 and become featured_media only.
Duomi gpt-image-2 only for English marketing headlines and the certificate captions.
Factory floors, night and landscape photos, product shots and unlabeled diagrams
are compressed only. Product casing text, logos, certificates inside their frames
and wall company names stay unchanged.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import page21_ru_images as engine  # noqa: E402

PAGE_NUM = 34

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
    "sa_kids": "https://www.xindun-power.com/uploadfile/2023/05/12/202305121510412933.jpg",
    "sa_sys": "https://www.xindun-power.com/uploadfile/2023/05/12/202305121513082297.jpg",
    "sa_fac1": "https://www.xindun-power.com/uploadfile/2023/05/12/202305121515227554.jpg",
    "sa_fac2": "https://www.xindun-power.com/uploadfile/2023/05/12/202305121516064297.jpg",
    "sa_cert": "https://www.xindun-power.com/uploadfile/2023/05/12/202305121518394113.jpg",
    "ua_night": "https://www.xindun-power.com/uploadfile/2023/05/11/202305111745503764.jpg",
    "ua_ups": "https://www.xindun-power.com/uploadfile/2023/05/11/202305111748062351.jpg",
    "ua_fac1": "https://www.xindun-power.com/uploadfile/2023/05/11/202305111749402081.jpg",
    "ua_fac2": "https://www.xindun-power.com/uploadfile/2023/05/11/202305111750357098.jpg",
    "ae_plant": "https://www.xindun-power.com/uploadfile/2023/05/09/202305091717464970.jpg",
    "ae_house": "https://www.xindun-power.com/uploadfile/2023/05/09/202305091719424919.jpg",
    "ae_fac1": "https://www.xindun-power.com/uploadfile/2023/05/09/202305091722334099.jpg",
    "ae_fac2": "https://www.xindun-power.com/uploadfile/2023/05/09/202305091726209620.jpg",
    "st_hero": "https://www.xindun-power.com/uploadfile/2023/05/08/202305081536317152.jpg",
    "st_ruin": "https://www.xindun-power.com/uploadfile/2023/05/08/202305081539148518.jpg",
    "st_day": "https://www.xindun-power.com/uploadfile/2023/05/08/202305081543158250.jpg",
    "st_fac": "https://www.xindun-power.com/uploadfile/2023/05/08/202305081548217768.jpg",
    "im_hero": "https://www.xindun-power.com/uploadfile/2023/05/05/202305051628073042.jpg",
    "im_fac": "https://www.xindun-power.com/uploadfile/2023/05/05/202305051631508669.jpg",
    "im_line": "https://www.xindun-power.com/uploadfile/2023/05/05/202305051635599260.jpg",
    "im_sup": "https://www.xindun-power.com/uploadfile/2023/05/05/202305051637338200.jpg",
}

_SA_CERT = (
    "A wide strip of five framed certificates with one English caption under each frame. "
    "Translate only those five captions under the frames. Keep five captions, one under each frame. "
    "'Business license' → 'Бизнес-лицензия'. "
    "'ISO certificate' → 'Сертификат ISO'. "
    "'CE certificate' → 'Сертификат CE'. "
    "'TUV certificate' → 'Сертификат TUV'. "
    "'Inspection Report' → 'Отчёт инспекции'. "
    "Do NOT change any text, stamps, seals or layout inside the five certificate frames, "
    "including Test Report, Certificate of Registration and Chinese characters. " + _KEEP
)

_UA_UPS = (
    "A marketing banner: a black UPS cabinet and battery rack on the left, a white panel with green text on the right, "
    "Ukrainian-flag colors in the background. Translate only the four green text lines. Keep four lines. "
    "Line 1 'UPS inverter' → 'ИБП-инвертор'. "
    "Line 2 'with battery' → 'с аккумулятором'. "
    "Line 3 'Solving Power' → 'Решение отключений'. "
    "Line 4 'Outages in Ukraine' → 'электричества в Украине'. "
    "Keep the thin divider between line 2 and line 3. "
    "Keep www.xindun-power.com and the logo. "
    "Do NOT change the display readings or text on the cabinet. " + _KEEP
)

_ST_HERO = (
    "A marketing banner: Kyiv church towers on the left inside a green curve, a dark green panel with white text on the right. "
    "Translate only the four white lines. Keep four lines and the same capital style is not required. "
    "Line 1 'Storage' → 'Накопление'. "
    "Line 2 'Solar' → 'солнечной'. "
    "Line 3 'energy' → 'энергии'. "
    "Line 4 'ukraine' → 'Украины'. "
    "Keep www.xindun-power.com and the logo. Do not change the photograph. " + _KEEP
)

_IM_HERO = (
    "A marketing banner: a green panel with white text on the left, a factory floor on the right. "
    "Translate only the four white lines. Keep four lines. Keep XINDUN China unchanged. "
    "Line 1 'Why are inverter' → 'Почему импортёры'. "
    "Line 2 'importers willing to' → 'инверторов готовы'. "
    "Line 3 'cooperate with' → 'сотрудничать с'. "
    "Line 4 'XINDUN China?' → 'XINDUN China?'. "
    "Keep the question mark. Keep the two emphasized words bold: 'импортёры' and 'инверторов'. "
    "Keep the logo. Do not change the factory photograph or people. " + _KEEP
)

DUOMI_BY_URL = {
    U["sa_cert"]: _SA_CERT,
    U["ua_ups"]: _UA_UPS,
    U["st_hero"]: _ST_HERO,
    U["im_hero"]: _IM_HERO,
}

IMAGE_SOURCES = [
    [
        _im(U["sa_sys"], "Лучший выбор производителей солнечных инверторов в Южной Африке"),
        _im(U["sa_kids"], "Нехватка электроэнергии в Южной Африке"),
        _im(U["sa_fac1"], "Производители солнечных инверторов в Южной Африке"),
        _im(U["sa_fac2"], "Производители инверторов в Южной Африке"),
        _im(U["sa_cert"], "Сертификация производителей инверторов в Южной Африке"),
    ],
    [
        _im(U["ua_ups"], "ИБП-инвертор с аккумулятором: решение отключений электричества в Украине"),
        _im(U["ua_night"], "Энергетический кризис — блэкаут в Украине"),
        _im(U["ua_fac1"], "Завод ИБП-инверторов с аккумулятором"),
        _im(U["ua_fac2"], "Завод ИБП-инверторов с аккумулятором, сборка"),
    ],
    [
        _im(U["ae_house"], "Может ли солнечная энергия ОАЭ помочь решить энергетический кризис"),
        _im(U["ae_plant"], "Солнечная энергетика в Объединённых Арабских Эмиратах"),
        _im(U["ae_fac1"], "Xindun Power, производитель солнечных изделий"),
        _im(U["ae_fac2"], "Xindun Power, производитель солнечных изделий, цех"),
    ],
    [
        _im(U["st_hero"], "Накопление солнечной энергии в Украине: от рассвета до заката"),
        _im(U["st_ruin"], "Разрушение энергообъектов — солнечная Украина не может ждать"),
        _im(U["st_day"], "Накопление солнечной энергии Украины днём и ночью"),
        _im(U["st_fac"], "Солнечная компания Xindun Power"),
    ],
    [
        _im(U["im_hero"], "Почему импортёры солнечных инверторов готовы сотрудничать с XINDUN China"),
        _im(U["im_fac"], "XINDUN China — производитель солнечных инверторов"),
        _im(U["im_line"], "Солнечный инвертор XINDUN China"),
        _im(U["im_sup"], "Поддержка клиентов по солнечным инверторам XINDUN China"),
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
