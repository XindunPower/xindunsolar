#!/usr/bin/env python3
"""Prepare page 32 Russian images.

Listing heroes are index 0 and become featured_media only.
Duomi gpt-image-2 only for English marketing headlines, product-card captions
and wiring-diagram labels. Factory floors, certificates, exhibition photos
and plain product shots are compressed only. Product casing text, logos,
port silkscreen and wall company names stay unchanged.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import page21_ru_images as engine  # noqa: E402

PAGE_NUM = 32

_KEEP = (
    "Keep arrows, icons, colors, people, products and the background. "
    "Do not move products or people. Do not add objects or labels that are not already in the image. "
    "Do not redesign the poster. "
    "Do NOT change the xindun logo, Xindun GREEN POWER, GREENPOWER, "
    "product casing text, model numbers, display readings, port silkscreen, CE marks, "
    "Chinese characters, certificates, exhibition booth signs, or the URLs "
    "www.xindun-power.com and www.gdxindun.com. "
    "Do not change words printed on the product such as ALL IN ONE SOLAR GENERATOR, "
    "SOLAR GENERATOR, HYBRID SOLAR INVERTER, PURE SINE WAVE INVERTER, SOLAR INVERTER, "
    "DC-AC, or SOLAR POWER INVERTER."
)


def _im(src: str, alt: str) -> dict:
    return {"src": src, "alt_ru": alt, "title_ru": alt}


U = {
    "mfr_hero": "https://www.xindun-power.com/uploadfile/2023/06/10/202306101017184646.jpg",
    "mfr_proc": "https://www.xindun-power.com/uploadfile/2023/05/30/202305301725264643.jpg",
    "mfr_fac": "https://www.xindun-power.com/uploadfile/2023/05/30/202305301722507058.jpg",
    "mfr_line": "https://www.xindun-power.com/uploadfile/2023/06/10/202306101034153911.jpg",
    "mfr_cert": "https://www.xindun-power.com/uploadfile/2023/05/30/202305301722189490.jpg",
    "mfr_cus": "https://www.xindun-power.com/uploadfile/2023/05/30/202305301721303647.jpg",
    "buy_hero": "https://www.xindun-power.com/uploadfile/2023/05/26/202305261502055062.jpg",
    "buy_wave": "https://www.xindun-power.com/uploadfile/2023/05/26/202305261503458357.jpg",
    "buy_dp": "https://www.xindun-power.com/uploadfile/2023/06/10/202306100954249927.jpg",
    "buy_da": "https://www.xindun-power.com/uploadfile/2023/06/10/202306100954453727.jpg",
    "buy_gpc": "https://www.xindun-power.com/uploadfile/2023/06/10/202306100955088834.jpg",
    "buy_co": "https://www.xindun-power.com/uploadfile/2023/05/26/202305261507416528.jpg",
    "q_hero": "https://www.xindun-power.com/uploadfile/2023/06/10/202306100857492964.jpg",
    "q_hp": "https://www.xindun-power.com/uploadfile/2023/06/05/202306051426411942.jpg",
    "q_fac": "https://www.xindun-power.com/uploadfile/2023/06/05/202306051427087459.jpg",
    "q_line": "https://www.xindun-power.com/uploadfile/2023/06/05/202306051427427944.jpg",
    "q_cert": "https://www.xindun-power.com/uploadfile/2023/06/05/202306051428543839.jpg",
    "pv_hero": "https://www.xindun-power.com/uploadfile/2023/06/08/202306081007487254.jpg",
    "pv_hp": "https://www.xindun-power.com/uploadfile/2023/06/08/202306081008573530.jpg",
    "pv_hpw": "https://www.xindun-power.com/uploadfile/2023/06/08/202306081009234398.jpg",
    "pv_ess": "https://www.xindun-power.com/uploadfile/2023/06/08/202306081009465511.jpg",
    "pv_essw": "https://www.xindun-power.com/uploadfile/2023/06/08/202306081010039382.jpg",
    "pv_fac": "https://www.xindun-power.com/uploadfile/2023/06/08/202306081011193620.jpg",
    "pv_cus": "https://www.xindun-power.com/uploadfile/2023/06/08/202306081011592156.jpg",
    "bk_hero": "https://www.xindun-power.com/uploadfile/2023/06/03/202306031053572097.jpg",
    "bk_wire": "https://www.xindun-power.com/uploadfile/2023/06/03/202306031054387006.jpg",
    "bk_ess": "https://www.xindun-power.com/uploadfile/2023/06/03/202306031102186742.jpg",
    "bk_hdsx": "https://www.xindun-power.com/uploadfile/2023/06/03/202306031102363164.jpg",
    "bk_fac": "https://www.xindun-power.com/uploadfile/2023/06/03/202306031103317159.jpg",
}

_MFR_HERO = (
    "A marketing banner: factory photo on the right, white panel with green text on the left. "
    "Translate only the four green text lines. Keep four lines and the largest emphasis on line 2. "
    "Line 1 'Are you looking for' → 'Ищете'. "
    "Line 2 'solar inverters' → 'солнечные инверторы'. "
    "Line 3 'manufacturer?' → 'производителя?'. "
    "Line 4 'I am Here!' → 'Я здесь!'. "
    "Keep the question mark and the exclamation mark. Keep the logo and www.xindun-power.com. " + _KEEP
)

_BUY_HERO = (
    "A marketing banner of three inverters and a remote display on a white and green background. "
    "Translate only the left-side headline. Keep the green title, the rule and the question. "
    "'Power Inverter' → 'Силовой инвертор'. "
    "'where to buy' → 'где купить'. "
    "'power inverters' → 'силовые инверторы'. "
    "Keep the green URL badge www.xindun-power.com. "
    "Do NOT change DC-AC, SOLAR INVERTER or Pure Sine Wave text printed on the units and the display. " + _KEEP
)

_WAVE = (
    "A two-panel waveform diagram. Translate only the English labels. Keep both panels. "
    "Top title 'Modified Sine Wave' → 'Модифицированная синусоида'. "
    "Bottom title 'Pure Sine Wave' → 'Чистая синусоида'. "
    "Both vertical 'Current' labels → 'Ток'. "
    "Both 'Time' labels → 'Время'. "
    "Do not change the orange waveform shapes. " + _KEEP
)

_DP_CARD = (
    "A product card: two views of a silver inverter and a caption underneath. "
    "Translate only the caption. Keep the specification line in Latin letters and numerals exactly. "
    "Title 'DP Power Inverter' → 'Силовой инвертор DP'. "
    "Keep '1000W-7000W,12/24/48VDC,110/120/220/230/240VAC' unchanged. "
    "'External LCD display, real-time display of operating data;' → 'Внешний ЖК-дисплей, рабочие данные в реальном времени;'. "
    "'RS485 communication interface/APP/GPRS' → 'Интерфейс связи RS485/APP/GPRS'. "
    "Keep www.xindun-power.com and www.gdxindun.com. "
    "Do NOT change PURE SINE WAVE INVERTER printed on the unit or the display readings. " + _KEEP
)

_DA_CARD = (
    "A product card: two views of a blue inverter and a caption underneath. "
    "Translate only the caption. Keep the specification line in Latin letters and numerals exactly. "
    "Title 'DA Power Inverter' → 'Силовой инвертор DA'. "
    "Keep '1000W-6000W,12/24/48VDC,110/120/220/230/240VAC' unchanged. "
    "'EI low frequency transformer, super load capacity;' → 'Низкочастотный трансформатор EI, высокая нагрузочная способность;'. "
    "'perfect fault code query function' → 'удобный запрос кодов неисправностей'. "
    "Keep www.xindun-power.com and www.gdxindun.com. "
    "Do NOT change SOLAR INVERTER printed on the unit. " + _KEEP
)

_GPC_CARD = (
    "A product card: two views of a blue GP-C inverter and a caption underneath. "
    "Translate only the caption. Keep the specification line in Latin letters and numerals exactly. "
    "Title 'GP-C Power Inverter' → 'Силовой инвертор GP-C'. "
    "Keep '300W-3000W,12/24VDC,220VAC' unchanged. "
    "'Pure sine wave output, high efficiency, stable and safe;' → 'Выход чистой синусоиды, высокий КПД, стабильно и безопасно;'. "
    "'Small size, easy to carry out' → 'Небольшой размер, легко носить с собой'. "
    "Keep www.xindun-power.com and www.gdxindun.com. "
    "Do NOT change DC-AC, VOLTAGE OUTPUT, BATTERY VOLTAGE or other silkscreen on the inverter. " + _KEEP
)

_CO_LABELS = (
    "A five-photo collage of a reception, showroom, office and workshops. "
    "Translate only the five green caption bars. "
    "'Reception' → 'Приёмная'. "
    "'Sample Room' → 'Шоурум'. "
    "'Office' → 'Офис'. "
    "Both 'Workshop' captions → 'Цех'. "
    "Do NOT change the Chinese company name on the reception wall or the Xindun logo. " + _KEEP
)

_Q_HERO = (
    "A marketing banner: solar panels and a white inverter on grass, with a white text card on the left. "
    "Translate only the three lines inside the white card. Keep three lines. "
    "Line 1 'Best quality' → 'Лучшее качество'. "
    "Line 2 'solar inverter' → 'солнечного инвертора'. "
    "Line 3 'in 2023' → 'в 2023 году'. "
    "Keep www.xindun-power.com inside the card and the logo in the top-left corner. "
    "Do NOT change HYBRID SOLAR INVERTER or the logo printed on the white unit. " + _KEEP
)

_Q_HP = (
    "A product graphic of a white hybrid inverter with three callout captions on the right. "
    "Translate only those three captions. Keep each caption's line breaks. "
    "'Smooth metal fuselage' → 'Гладкий металлический корпус'. "
    "'can print your logo' → 'можно нанести ваш логотип'. "
    "'LCD integration display' → 'Встроенный ЖК-дисплей'. "
    "'Cooling fan in intelligent control' → 'Вентилятор с интеллектуальным управлением'. "
    "Do NOT change HYBRID SOLAR INVERTER, the logo, the display readings or the CE mark. " + _KEEP
)

_Q_CERT = (
    "A certificate wall with a headline overlay above the photo. "
    "Translate only the overlay headline 'QUALIFICATION CERTIFICATE' → 'СЕРТИФИКАТЫ КВАЛИФИКАЦИИ'. "
    "Keep it one line. "
    "Do NOT change the words Glory Wall, any certificate, Chinese characters, stamps or the logo. " + _KEEP
)

_PV_HERO = (
    "A marketing banner of several inverters in front of a solar array. "
    "Translate only the black headline. Keep two lines. "
    "Line 1 'Are you looking for' → 'Ищете'. "
    "Line 2 'pv system inverter manufacturer?' → 'производителя инверторов ФЭ-системы?'. "
    "Keep the question mark, the logo and www.xindun-power.com. "
    "Do NOT change ALL IN ONE SOLAR GENERATOR or other text printed on the cabinets. " + _KEEP
)

_PV_HP = (
    "A product card: two views of a white HP PRO-T inverter and a caption underneath. "
    "Translate only the caption. Keep the specification line in Latin letters and numerals exactly. "
    "Title 'HP PRO-T Solar Charge Inverter' → 'Солнечный зарядный инвертор HP PRO-T'. "
    "Keep '1KW-8KW,12/24/48VDC,220/230/240VAC' unchanged. "
    "'MPPT solar charge controller and inverter combo' → 'Контроллер заряда MPPT и инвертор в одном'. "
    "Keep MPPT, www.xindun-power.com and www.gdxindun.com. "
    "Do NOT change HYBRID SOLAR INVERTER printed on the unit. " + _KEEP
)

_PV_HPW = (
    "A rear-view wiring diagram of a white hybrid inverter. Translate only the callout labels beside the drawing. "
    "Do NOT change port silkscreen on the chassis: BATTERY, AC INPUT, AC OUTPUT, SOLAR, ATTENTION, PE, N or L. "
    "'Batteries' → 'Аккумуляторы'. "
    "'AC Input' → 'Вход AC'. "
    "'Solar Panels' → 'Солнечные панели'. "
    "Both 'AC Loads' labels → 'Нагрузка AC'. "
    "'Power Grid' → 'Электросеть'. "
    "The small word 'or' → 'или'. "
    "'Generator' → 'Генератор'. "
    "Keep N, L, PE and AC in Latin letters. "
    "Do NOT change HYBRID SOLAR INVERTER or the text printed on the two batteries. " + _KEEP
)

_PV_ESS = (
    "A product card: two views of an all-in-one solar generator cabinet and a caption underneath. "
    "Translate only the caption. Keep the specification line in Latin letters and numerals exactly. "
    "Title 'ESS Solar Power Generator' → 'Солнечный генератор ESS'. "
    "Keep '1500W-7000W,24/48VDC,110/120/220/230/240VAC' unchanged. "
    "'inverter/solar controller/battery/AC and DC output all in one' → "
    "'инвертор, солнечный контроллер, аккумулятор, выход AC и DC — всё в одном'. "
    "Keep AC, DC, www.xindun-power.com and www.gdxindun.com. "
    "Do NOT change ALL IN ONE SOLAR GENERATOR printed on the cabinet. " + _KEEP
)

_PV_ESSW = (
    "A wiring diagram of an all-in-one solar generator cabinet. Translate only the English diagram labels. "
    "'DC LOADS' → 'НАГРУЗКА DC'. "
    "'AC LOADS' → 'НАГРУЗКА AC'. "
    "'Refrigerator' → 'Холодильник'. "
    "'Electromagnetic furnace' → 'Индукционная плита'. "
    "'Electric hammer' → 'Электромолоток'. "
    "'Air conditioner' → 'Кондиционер'. "
    "'SOLAR PANELS' → 'СОЛНЕЧНЫЕ ПАНЕЛИ'. "
    "'POWER GRID' → 'ЭЛЕКТРОСЕТЬ'. "
    "'or' → 'или'. "
    "'GENERATOR' → 'ГЕНЕРАТОР'. "
    "'INVERTER' → 'ИНВЕРТОР'. "
    "'BATTERIES' → 'АККУМУЛЯТОРЫ'. "
    "Each '12V200Ah Battery' → 'Аккумулятор 12 В 200 А·ч'. "
    "Keep the letters L and N. "
    "Do NOT change ALL IN ONE SOLAR GENERATOR printed on the cabinet. " + _KEEP
)

_BK_HERO = (
    "A marketing banner of a battery room and an outdoor inverter, with a green band of white text. "
    "Translate only the two white lines. Keep two lines, the second line larger. "
    "Line 1 'Why do we need' → 'Зачем нужен'. "
    "Line 2 'best inverter for power backup?' → 'лучший инвертор для резерва?'. "
    "Keep the question mark, the logo and www.xindun-power.com. " + _KEEP
)

_BK_WIRE = (
    "A rear wiring diagram of a black tower inverter. Translate only the English callout labels. "
    "'AC output switch' → 'Выключатель выхода AC'. "
    "'AC input switch' → 'Выключатель входа AC'. "
    "'Battery switch' → 'Выключатель аккумулятора'. "
    "'Solar panels1' → 'Солнечные панели 1'. "
    "'Solar panels2' → 'Солнечные панели 2'. "
    "'Battery pack' → 'Батарея аккумуляторов'. "
    "'Grid or generator' → 'Сеть или генератор'. "
    "'Single / Three-phase loads' → 'Нагрузка 1 / 3 фазы'. "
    "Keep A, B, C, N and the plus and minus marks. "
    "Do NOT change BATTERY, AC INPUT, AC OUTPUT or other silkscreen on the terminal block, "
    "or the text printed on the batteries. " + _KEEP
)

_BK_ESS = (
    "Two views of an all-in-one solar generator with a caption underneath. "
    "Translate only the caption. "
    "'ESS 1500W~7000W' → 'ESS 1500–7000 Вт'. "
    "'Solar controller+battery+inverter in one.' → 'Солнечный контроллер, аккумулятор и инвертор в одном.'. "
    "'Multiple output interfaces: DC12V+USB5V+AC output socket' → 'Несколько выходов: DC 12 В, USB 5 В и розетка AC'. "
    "Keep DC, USB and AC in Latin letters. "
    "Do NOT change ALL IN ONE SOLAR GENERATOR printed on the cabinet or the logo. " + _KEEP
)

_BK_HDSX = (
    "Two views of a black three-phase cabinet with a caption underneath. "
    "Translate only the caption. Keep two body lines. "
    "'HDSX 3KW~160KW' → 'HDSX 3–160 кВт'. "
    "'Low frequency pure sine wave 3 Phase solar inverter,' → "
    "'Низкочастотный трёхфазный солнечный инвертор чистой синусоиды,'. "
    "'Can carry single-phase or three-phase AC load.' → 'Тянет однофазную или трёхфазную нагрузку AC.'. "
    "Keep AC in Latin letters. Do NOT change the logo. " + _KEEP
)

DUOMI_BY_URL = {
    U["mfr_hero"]: _MFR_HERO,
    U["buy_hero"]: _BUY_HERO,
    U["buy_wave"]: _WAVE,
    U["buy_dp"]: _DP_CARD,
    U["buy_da"]: _DA_CARD,
    U["buy_gpc"]: _GPC_CARD,
    U["buy_co"]: _CO_LABELS,
    U["q_hero"]: _Q_HERO,
    U["q_hp"]: _Q_HP,
    U["q_cert"]: _Q_CERT,
    U["pv_hero"]: _PV_HERO,
    U["pv_hp"]: _PV_HP,
    U["pv_hpw"]: _PV_HPW,
    U["pv_ess"]: _PV_ESS,
    U["pv_essw"]: _PV_ESSW,
    U["bk_hero"]: _BK_HERO,
    U["bk_wire"]: _BK_WIRE,
    U["bk_ess"]: _BK_ESS,
    U["bk_hdsx"]: _BK_HDSX,
}

IMAGE_SOURCES = [
    [
        _im(U["mfr_hero"], "Ищете производителя солнечных инверторов"),
        _im(U["mfr_proc"], "Производство солнечных инверторов Xindun"),
        _im(U["mfr_fac"], "Завод производителя солнечных инверторов"),
        _im(U["mfr_line"], "Солнечные инверторы Xindun"),
        _im(U["mfr_cert"], "Сертификаты производителя солнечных инверторов"),
        _im(U["mfr_cus"], "Сотрудничество Xindun с заказчиками по всему миру"),
    ],
    [
        _im(U["buy_hero"], "Где купить силовые инверторы"),
        _im(U["buy_wave"], "Инвертор модифицированной синусоиды и инвертор чистой синусоиды"),
        _im(U["buy_dp"], "Силовой инвертор DP, где купить силовые инверторы"),
        _im(U["buy_da"], "Силовой инвертор DA, где купить силовые инверторы"),
        _im(U["buy_gpc"], "Силовой инвертор GP-C, где купить инверторы"),
        _im(U["buy_co"], "Компания Xindun Power, где купить силовые инверторы"),
    ],
    [
        _im(U["q_hero"], "Солнечный инвертор лучшего качества в 2023 году"),
        _im(U["q_hp"], "Солнечный инвертор HP Pro-T лучшего качества в 2023 году"),
        _im(U["q_fac"], "Производитель солнечных инверторов лучшего качества"),
        _im(U["q_line"], "Солнечный инвертор Xindun лучшего качества"),
        _im(U["q_cert"], "Сертификат солнечного инвертора лучшего качества"),
    ],
    [
        _im(U["pv_hero"], "Ищете производителя инверторов фотоэлектрической системы"),
        _im(U["pv_hp"], "Инвертор фотоэлектрической системы HP PRO-T"),
        _im(U["pv_hpw"], "Схема подключения инвертора фотоэлектрической системы HP PRO-T"),
        _im(U["pv_ess"], "Инвертор фотоэлектрической системы ESS"),
        _im(U["pv_essw"], "Схема подключения инвертора фотоэлектрической системы ESS"),
        _im(U["pv_fac"], "Производитель фотоэлектрических инверторов Xindun"),
        _im(U["pv_cus"], "Сотрудничество с производителем фотоэлектрических инверторов Xindun"),
    ],
    [
        _im(U["bk_hero"], "Зачем нужен лучший инвертор для резервного питания"),
        _im(U["bk_wire"], "Схема подключения лучшего инвертора для резервного питания"),
        _im(U["bk_ess"], "Инвертор ESS, лучший для долгого резерва"),
        _im(U["bk_hdsx"], "Инвертор HDSX, лучший для резервного питания"),
        _im(U["bk_fac"], "Производитель лучшего инвертора для долгого резерва"),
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
