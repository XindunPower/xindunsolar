#!/usr/bin/env python3
"""Prepare page 46 Russian images.

Listing heroes are index 0 and become featured_media only.

Article 1: the 2021 booth crop is the listing hero. Five 2017 booth photos stay
in the body. All are exhibition photographs. Booth posters, Chinese wall names
and the Xindun logo stay as photographed.
Article 2: the leader's speech is the listing hero and the first in-article
photo, so it stays out of the body. Six later meeting photos stay in the body.
Banners, the screen and balloon numbers are part of the room, not overlays.
Article 3: the booth overview is the listing hero and is not in the article.
Six expo photos stay in the body. Event signs and product posters stay.
Article 4: the only image is the listing hero. It is a product banner with the
English line "China Inverter Factory", so Duomi translates that line. The body
has no image. xindun, GREENPOWER and SOLAR POWER SYSTEM stay.
Article 5: the indoor installation photo is the listing hero and stays out of
the body. The outdoor panel photo stays in the body. Both are photographs with
the xindun logo only.

Duomi gpt-image-2 only where English marketing copy is overlaid.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import page21_ru_images as engine  # noqa: E402

PAGE_NUM = 46

_KEEP = (
    "Keep the two inverters, the house, the roof panels, the white lower area "
    "and the logo in the same places. Do not add objects. Do not redesign the poster. "
    "Do NOT change the xindun logo, GREENPOWER, or SOLAR POWER SYSTEM printed on the black inverter. "
    "Do not change the display, buttons, vents or mounting bracket."
)

_FACTORY = (
    "A product banner: a tall blue inverter and a shorter black inverter in front of a house "
    "with solar panels on the roof. Translate only the English marketing line under the logo. "
    "'China Inverter Factory' → 'Китайская фабрика инверторов'. "
    "Keep that line in the same place and on one line. " + _KEEP
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ru": alt, "title_ru": alt}


U = {
    "a1_hero": "https://www.xindun-power.com/uploadfile/upload/2021-01/20/XINDUNSNECPVPOWEREXPO2017.jpg",
    "a1_01": "https://www.xindun-power.com/uploadfile/upload/2017-04/20/3.png",
    "a1_02": "https://www.xindun-power.com/uploadfile/upload/2017-04/20/2-210ef.png",
    "a1_03": "https://www.xindun-power.com/uploadfile/upload/2017-04/20/1-05d00.png",
    "a1_04": "https://www.xindun-power.com/uploadfile/upload/2017-04/20/5.png",
    "a1_05": "https://www.xindun-power.com/uploadfile/upload/2017-04/20/4.jpg",
    "a2_hero": "https://www.xindun-power.com/uploadfile/upload/2020-08/27/xindunpower-9b354.jpg",
    "a2_fun": "https://www.xindun-power.com/uploadfile/upload/2020-09/05/XindunPowerAnnualMeeting1.jpg",
    "a2_award": "https://www.xindun-power.com/uploadfile/upload/2020-09/05/XindunPowerAnnualMeeting3-52573.jpg",
    "a2_game": "https://www.xindun-power.com/uploadfile/upload/2020-09/05/XindunPowerAnnualMeeting4-093fe.jpg",
    "a2_draw": "https://www.xindun-power.com/uploadfile/upload/2020-09/05/XindunPowerAnnualMeeting5-febf1.jpg",
    "a2_prizes": "https://www.xindun-power.com/uploadfile/upload/2020-09/05/XindunPowerAnnualMeeting6-286df.jpg",
    "a2_game2": "https://www.xindun-power.com/uploadfile/upload/2020-09/05/XindunPowerAnnualMeeting7-f01c8.jpg",
    "a3_hero": "https://www.xindun-power.com/uploadfile/upload/2022-05/25/solarexpoinafricakenya.jpg",
    "a3_1": "https://www.xindun-power.com/uploadfile/upload/2022-05/25/solarafricakenyazamdonxindun1-fe991.jpg",
    "a3_4": "https://www.xindun-power.com/uploadfile/upload/2022-05/25/solarafricakenyazamdonxindun4-5d929.jpg",
    "a3_3": "https://www.xindun-power.com/uploadfile/upload/2022-05/25/solarafricakenyazamdonxindun3-ffd03.jpg",
    "a3_5": "https://www.xindun-power.com/uploadfile/upload/2022-05/25/solarafricakenyazamdonxindun5-b59d2.jpg",
    "a3_7": "https://www.xindun-power.com/uploadfile/upload/2022-05/25/solarafricakenyazamdonxindun7-02df5.jpg",
    "a3_2": "https://www.xindun-power.com/uploadfile/upload/2022-05/25/solarafricakenyazamdonxindun2.jpg",
    "a4": "https://www.xindun-power.com/uploadfile/upload/2022-03/08/functionofsolarinverter.jpg",
    "a5_out": "https://www.xindun-power.com/uploadfile/upload/2022-03/08/installsolarinverteroutdoor.jpg",
    "a5_in": "https://www.xindun-power.com/uploadfile/upload/2022-03/08/installsolarinverterindoor.jpg",
}

DUOMI_BY_URL = {
    U["a4"]: _FACTORY,
}

IMAGE_SOURCES = [
    [
        _im(U["a1_hero"], "Успех XINDUN POWER на выставке SNEC PV Power Expo 2017 в Шанхае"),
        _im(U["a1_01"], "Стенд XINDUN POWER на выставке SNEC, фото 01"),
        _im(U["a1_02"], "Стенд XINDUN POWER на выставке SNEC, фото 02"),
        _im(U["a1_03"], "Стенд XINDUN POWER на выставке SNEC, фото 03"),
        _im(U["a1_04"], "Стенд XINDUN POWER на выставке SNEC, фото 04"),
        _im(U["a1_05"], "Стенд XINDUN POWER на выставке SNEC, фото 05"),
    ],
    [
        _im(U["a2_hero"], "Ежегодное собрание Xindun 2020, речь руководителя"),
        _im(U["a2_fun"], "Ежегодное собрание Xindun 2020, развлечения"),
        _im(U["a2_award"], "Ежегодное собрание Xindun 2020, награждение"),
        _im(U["a2_game"], "Ежегодное собрание Xindun 2020, игры"),
        _im(U["a2_draw"], "Ежегодное собрание Xindun 2020, лотерея"),
        _im(U["a2_prizes"], "Ежегодное собрание Xindun 2020, призы"),
        _im(U["a2_game2"], "Ежегодное собрание Xindun 2020, игры на сцене"),
    ],
    [
        _im(U["a3_hero"], "Стенд Xindun на выставке солнечной энергии Кении 2022"),
        _im(U["a3_1"], "Выставка солнечной энергии 2022"),
        _im(U["a3_4"], "Выставка солнечной энергии в Кении, Xindun Zamdon"),
        _im(U["a3_3"], "Выставка солнечной энергии Кении 2022, Xindun Zamdon"),
        _im(U["a3_5"], "Солнечная выставка Африка Кения, Xindun Zamdon"),
        _im(U["a3_7"], "Кенийская выставка солнечной энергии 2022, Xindun Zamdon"),
        _im(U["a3_2"], "XINDUN и ZAMDON на солнечной выставке в Кении 2022"),
    ],
    [
        _im(U["a4"], "Функция автономного солнечного инвертора"),
    ],
    [
        _im(U["a5_in"], "Установка солнечного инвертора в помещении"),
        _im(U["a5_out"], "Установка солнечного инвертора на улице"),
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
