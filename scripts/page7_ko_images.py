#!/usr/bin/env python3
"""Prepare page 7 Korean images.

Duomi gpt-image-2 for marketing banners, wiring diagrams, and photo collages
that carry English overlay labels. Product studio shots, installation photos,
and factory photos without English marketing overlay are compressed only.
Outputs stay in output/duomi/ko/ so they do not collide with other language tasks.
Marketing edits that fail layout checks are discarded and retried.
They are not replaced by drawing text onto the original.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from page1_ko_images import (  # noqa: E402
    OUT,
    assert_ko_progress_current,
    compress_only,
    filename_from_alt,
    run_duomi,
    size_for,
    unique_stem,
)

PAGE_NUM = 7

WIRING_LABELS = (
    "Translate only the English diagram overlay labels to Korean: "
    "'Battery' → '배터리'; 'Power Grid' → '전력망'; 'Utility Grid' → '상용 전력망'; "
    "'AC Loads' → 'AC 부하'; 'Loads' → '부하'; 'PV Array' → 'PV 어레이'. "
    "Keep L, N, L1, L2, L3, P1, P2, P3, +, −, wire colors, arrows, icons and every inverter unchanged. "
    "Do NOT change product casing text (HYBRID SOLAR INVERTER), the xindun logo, or displays. Do not redesign."
)

DUOMI_MAP: dict[tuple[int, int], str] = {
    (0, 0): (
        "This is a 3:2 marketing banner of seven inverters on grass with mountains and solar panels. "
        "Translate only the headline overlay to Korean. Keep the red box highlight: "
        "'Pure Sine Wave' stays white, and the boxed words 'Off Grid Solar Inverter' → '오프그리드 태양광 인버터'. "
        "The full headline should read '순수 정현파 오프그리드 태양광 인버터'. "
        "Keep every product, landscape and background unchanged. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER, PURE SINE WAVE INVERTER), "
        "the xindun logo, CE marks or displays. Do not redesign."
    ),
    (1, 0): (
        "This is a 3:2 night banner with a clock, two white inverters on a podium, mountains and solar panels. "
        "Translate only the headline to Korean. Keep the red box: "
        "'Solar Inverter' stays white, and the boxed words 'Time Setting' → '시간 설정'. "
        "The full headline should read '태양광 인버터 시간 설정'. "
        "Keep both products, the clock, podium and background unchanged. "
        "Do NOT change casing text (HYBRID SOLAR INVERTER), the xindun logo or displays. Do not redesign."
    ),
    (1, 1): (
        "This is a single-phase parallel wiring diagram with three white hybrid inverters. "
        + WIRING_LABELS
    ),
    (1, 2): (
        "This is a split-phase parallel wiring diagram with three white hybrid inverters. "
        + WIRING_LABELS
        + " Keep L1 L2 N labels."
    ),
    (1, 3): (
        "This is a three-phase parallel wiring diagram with three white hybrid inverters. "
        + WIRING_LABELS
        + " Keep U V W and L1 L2 L3 N labels."
    ),
    (1, 4): (
        "This is a two-phase split-phase parallel wiring diagram with three white hybrid inverters and P1/P2 brackets. "
        + WIRING_LABELS
        + " Keep P1, P2, L1 and L2 labels."
    ),
    (1, 5): (
        "This is a parallel wiring diagram with three white hybrid inverters for expanding power. "
        "Translate only the English diagram overlay labels to Korean: "
        "'Battery' → '배터리'; 'Utility Grid' → '상용 전력망'; 'Loads' → '부하'; 'PV Array' → 'PV 어레이'. "
        "Keep L, N, +, −, wire colors, arrows and every inverter unchanged. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER), the xindun logo, CE marks or displays. Do not redesign."
    ),
    (1, 6): (
        "This is a three-phase parallel output wiring diagram with three white hybrid inverters. "
        "Translate only the English diagram overlay labels to Korean: "
        "'Battery' → '배터리'; 'Utility Grid' → '상용 전력망'; 'Loads' → '부하'; 'PV Array' → 'PV 어레이'. "
        "Keep L1 L2 L3 N, +, −, wire colors, arrows and every inverter unchanged. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER), the xindun logo, CE marks or displays. Do not redesign."
    ),
    (2, 0): (
        "This is a 3:2 marketing banner of five inverters on pale-blue podiums. "
        "Translate only the headline overlay to Korean. Keep the green box around the middle words: "
        "'Inverter' and 'Power Supply' stay white, and the boxed words 'Split Phase' → '스플릿 페이즈'. "
        "The full headline should read '인버터 스플릿 페이즈 전원 공급'. "
        "Keep every product and the podium unchanged. "
        "Do NOT change product casing text (SPLIT PHASE INVERTER, Low Frequency Inverter), "
        "the xindun logo or displays. Do not redesign."
    ),
    (2, 1): (
        "This is an LU split-phase wiring diagram: inverter, solar panels, battery, power grid, AC loads. "
        "Translate only the English diagram overlay labels to Korean: "
        "'Solar Panels' → '태양광 패널'; 'Battery' → '배터리'; 'Power Grid' → '전력망'; 'AC Loads' → 'AC 부하'. "
        "Keep L1, N, L2, 120V, 240V, wire colors and the inverter unchanged. "
        "Do NOT change product casing text (SPLIT PHASE INVERTER), the xindun logo or the display. Do not redesign."
    ),
    (2, 2): (
        "This is a split-phase parallel wiring diagram with three white hybrid inverters. "
        + WIRING_LABELS
        + " Keep L1 L2 N labels."
    ),
    (2, 3): (
        "This is an LS split-phase wiring diagram with a blue inverter, solar panels, utility grid, generator, battery and AC loads. "
        "Translate only the English diagram overlay labels to Korean: "
        "'Solar Panels' → '태양광 패널'; 'Utility Grid' → '상용 전력망'; 'OR' → '또는'; "
        "'Generator' → '발전기'; 'battery' → '배터리'; 'AC OUTPUT' → 'AC 출력'; 'AC Loads' → 'AC 부하'. "
        "Keep L1, N, L2, 120V, 240V, wire colors and both products unchanged. "
        "Do NOT change product casing text or logos. Do not redesign."
    ),
    (2, 4): (
        "This is a WF split-phase wiring diagram with a white inverter, solar panels, utility grid, generator, battery and AC loads. "
        "Translate only the English diagram overlay labels to Korean: "
        "'Solar Panels' → '태양광 패널'; 'Utility Grid' → '상용 전력망'; 'OR' → '또는'; "
        "'Generator' → '발전기'; 'Battery' → '배터리'; 'AC OUTPUT' → 'AC 출력'; 'AC Loads' → 'AC 부하'. "
        "Keep L1, N, L2, 120V, 240V, wire colors and both products unchanged. "
        "Do NOT change product casing text (Low Frequency Inverter), the xindun logo or the display. Do not redesign."
    ),
    (3, 0): (
        "This is a 3:2 daylight banner of six white hybrid inverters in front of a house with rooftop solar. "
        "Translate only the headline overlay to Korean: "
        "'Sun Hybrid Inverter' → '태양광 하이브리드 인버터'. "
        "Keep every product, the house, panels, trees and sky unchanged. "
        "Do NOT change product casing text, the xindun logo, INVERTER on the round display, or other displays. Do not redesign."
    ),
    (3, 1): (
        "This is an HFP-S system diagram with solar panels, utility grid, generator, battery, inverter and two load groups. "
        "Translate only the English diagram overlay labels to Korean: "
        "'Solar Panels' → '태양광 패널'; 'Utility Grid' → '상용 전력망'; 'OR' → '또는'; "
        "'Generator' → '발전기'; 'Battery' → '배터리'; "
        "'Uninterrupted Power Supply(Main output)' → '무정전 전원 공급(메인 출력)'; "
        "'Uninterrupted Power Supply(Second output)' → '무정전 전원 공급(보조 출력)'. "
        "Keep arrows, icons, laptop, fridge, computer, fan, the inverter and the battery unchanged. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER, LiFePO4 Lithium Battery), logos or displays. Do not redesign."
    ),
    (3, 2): (
        "This is an HFP-C system diagram with solar panels, utility grid, generator, battery, inverter and two load groups. "
        "Translate only the English diagram overlay labels to Korean: "
        "'Solar Panels' → '태양광 패널'; 'Utility Grid' → '상용 전력망'; 'OR' → '또는'; "
        "'Generator' → '발전기'; 'Battery' → '배터리'; "
        "'Uninterrupted Power Supply(Main output)' → '무정전 전원 공급(메인 출력)'; "
        "'Uninterrupted Power Supply(Second output)' → '무정전 전원 공급(보조 출력)'. "
        "Keep arrows, icons, laptop, fridge, computer, fan, the inverter and the battery unchanged. "
        "Do NOT change product casing text, the RGB ring, logos or displays. Do not redesign."
    ),
    (3, 3): (
        "This is an HFP-E system diagram with solar panels, utility grid, generator, battery, inverter, detachable panel and two load groups. "
        "Translate only the English diagram overlay labels to Korean: "
        "'Solar Panels' → '태양광 패널'; 'Utility Grid' → '상용 전력망'; 'OR' → '또는'; "
        "'Generator' → '발전기'; 'Battery' → '배터리'; "
        "'Uninterrupted Power Supply(Main output)' → '무정전 전원 공급(메인 출력)'; "
        "'Uninterrupted Power Supply(Second output)' → '무정전 전원 공급(보조 출력)'. "
        "Keep arrows, icons, laptop, fridge, computer, fan, the inverter, the remote panel and the battery unchanged. "
        "Do NOT change product casing text, the green INVERTER ring, logos or displays. Do not redesign."
    ),
    (3, 4): (
        "This is a single-phase parallel wiring diagram with three hybrid inverters labeled Unit 1, Unit 2, Unit 3. "
        "Translate only the English diagram overlay labels to Korean: "
        "'Unit 1' → '유닛 1'; 'Unit 2' → '유닛 2'; 'Unit 3' → '유닛 3'; "
        "'Battery' → '배터리'; 'Utility Grid' → '상용 전력망'; 'Loads' → '부하'. "
        "Keep N, L, wire colors and every inverter unchanged. "
        "Do NOT change product casing text or logos. Do not redesign."
    ),
    (3, 5): (
        "This is a three-phase parallel wiring diagram with nine hybrid inverters grouped as P1, P2, P3. "
        "Translate only the English diagram overlay labels to Korean: "
        "'Battery' → '배터리'; 'Utility Grid' → '상용 전력망'; 'Loads' → '부하'. "
        "Keep P1, P2, P3, R S T N, wire colors and every inverter unchanged. "
        "Do NOT change product casing text or logos. Do not redesign."
    ),
    (3, 6): (
        "This is a parallel wiring diagram with three white hybrid inverters for expanding power. "
        "Translate only the English diagram overlay labels to Korean: "
        "'Battery' → '배터리'; 'Utility Grid' → '상용 전력망'; 'Loads' → '부하'; 'PV Array' → 'PV 어레이'. "
        "Keep L, N, +, −, wire colors and every inverter unchanged. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER), the xindun logo or displays. Do not redesign."
    ),
    (3, 7): (
        "This is a split-phase parallel output wiring diagram with three white hybrid inverters. "
        "Translate only the English diagram overlay labels to Korean: "
        "'Battery' → '배터리'; 'Utility Grid' → '상용 전력망'; 'Loads' → '부하'; 'PV Array' → 'PV 어레이'. "
        "Keep L1, L2, N, +, −, wire colors and every inverter unchanged. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER), the xindun logo or displays. Do not redesign."
    ),
    (3, 8): (
        "This is a three-phase parallel output wiring diagram with three white hybrid inverters. "
        "Translate only the English diagram overlay labels to Korean: "
        "'Battery' → '배터리'; 'Utility Grid' → '상용 전력망'; 'Loads' → '부하'; 'PV Array' → 'PV 어레이'. "
        "Keep L1, L2, L3, N, +, −, wire colors and every inverter unchanged. "
        "Do NOT change product casing text (HYBRID SOLAR INVERTER), the xindun logo or displays. Do not redesign."
    ),
    (4, 0): (
        "This is a 3:2 factory-floor banner with three large inverters. "
        "Translate only the headline overlay to Korean. Keep 25KW in orange: "
        "'What Can a 25KW Inverter Run?' → '25KW 인버터는 무엇을 구동할 수 있을까요?'. "
        "Keep all three products, the factory background and lighting unchanged. "
        "Do NOT change product casing text (Low Frequency Inverter), the xindun logo or displays. Do not redesign."
    ),
    (4, 1): (
        "This is a WD inverter wiring diagram with power grid, generator, solar panels, solar controller, batteries and household loads. "
        "Translate only the English diagram overlay labels to Korean: "
        "'or' → '또는'; 'Power Grid' → '전력망'; 'Generator' → '발전기'; 'Solar Panels' → '태양광 패널'; "
        "'Solar Controller' → '태양광 컨트롤러'; 'Batteries' → '배터리'; "
        "'RS232 (Optional)' → 'RS232 (옵션)'; 'RS485 (Optional)' → 'RS485 (옵션)'; "
        "'Ground Line' → '접지선'; 'Rice cooker' → '전기밥솥'; 'Water dispenser' → '정수기'; "
        "'Electromagnetic furnace' → '인덕션'; 'Refrigerator' → '냉장고'; 'AIR CONDITIONER' → '에어컨'. "
        "Keep arrows, icons, the inverter rear panel and all products unchanged. "
        "Do NOT change product logos or printed model text. Do not redesign."
    ),
    (4, 2): (
        "This is a WF inverter wiring diagram with solar panels, AC input, generator, battery and household loads. "
        "Translate only the English diagram overlay labels to Korean: "
        "'Solar Panels' → '태양광 패널'; 'AC Input' → 'AC 입력'; 'or' → '또는'; 'Generator' → '발전기'; "
        "'Battery' → '배터리'; 'AC Output' → 'AC 출력'; 'Laptop' → '노트북'; 'Printer' → '프린터'; "
        "'TV' → 'TV'; 'Fans' → '선풍기'; 'Water pump' → '워터 펌프'. "
        "Keep arrows, icons, the inverter and the battery unchanged. "
        "Do NOT change product casing text (Low Frequency Inverter), the xindun logo or the display. Do not redesign."
    ),
    (4, 3): (
        "This is an HDSX rear-panel wiring diagram with solar panels, PV combiner, solar controller, batteries, loads, power grid and breaker. "
        "Translate only the English diagram overlay labels to Korean: "
        "'INVERTER' at the top of the cabinet → '인버터'; 'SOLAR PANELS' → '태양광 패널'; "
        "'PV COMBINER' → 'PV 컴바이너'; 'SOLAR CONTROLLER' → '태양광 컨트롤러'; "
        "'Battery' → '배터리'; 'BATTERIES' → '배터리'; '3-PHASE LOADS' → '삼상 부하'; "
        "'1-PHASE LOADS' → '단상 부하'; 'POWER GRID' → '전력망'; 'BREAKER' → '차단기'; "
        "'Earth Wire (GND)' → '접지선 (GND)'; 'A Phase' → 'A상'; 'B Phase' → 'B상'; 'C Phase' → 'C상'. "
        "Keep N, wire colors, terminal labels and every product unchanged. "
        "Do NOT change logos or printed terminal markings on the hardware. Do not redesign."
    ),
    (4, 5): (
        "This is a company photo collage: reception, office, laboratory and exhibition hall. "
        "Translate only the three green overlay labels to Korean: "
        "'Office' → '사무실'; 'Laboratory' → '실험실'; 'Exhibition hall' → '전시홀'. "
        "Keep every photo, people, furniture and the wall unchanged. "
        "Do NOT change the wall company names (xindun GREEN POWER, 广东欣顿电源科技有限公司, "
        "Guangdong Xindun Power Technology Co., LTD). Do not redesign."
    ),
}

IMAGE_SOURCES = [
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091120331497.jpg",
            "alt_ko": "순수 정현파 오프그리드 태양광 인버터",
            "title_ko": "순수 정현파 오프그리드 태양광 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/06/21/202506211756314825.png",
            "alt_ko": "순수 정현파 인버터",
            "title_ko": "순수 정현파 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/06/21/202506211757093016.png",
            "alt_ko": "오프그리드 태양광 인버터",
            "title_ko": "오프그리드 태양광 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091124155414.jpg",
            "alt_ko": "인버터 순수 정현파",
            "title_ko": "인버터 순수 정현파",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091124506499.jpg",
            "alt_ko": "인버터 오프그리드",
            "title_ko": "인버터 오프그리드",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091125237036.jpg",
            "alt_ko": "오프그리드 인버터",
            "title_ko": "오프그리드 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091125487765.jpg",
            "alt_ko": "순수 정현파 삼상 인버터",
            "title_ko": "순수 정현파 삼상 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/12/09/202512091126518485.jpg",
            "alt_ko": "오프그리드 태양광 발전기",
            "title_ko": "오프그리드 태양광 발전기",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/15/202511150928484456.jpg",
            "alt_ko": "태양광 인버터 시간 설정",
            "title_ko": "태양광 인버터 시간 설정",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141154031704.jpg",
            "alt_ko": "태양광 인버터 단상 병렬",
            "title_ko": "태양광 인버터 단상 병렬",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141155069284.jpg",
            "alt_ko": "인버터 스플릿 페이즈 병렬",
            "title_ko": "인버터 스플릿 페이즈 병렬",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141155496791.jpg",
            "alt_ko": "인버터 삼상 병렬",
            "title_ko": "인버터 삼상 병렬",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141157382346.jpg",
            "alt_ko": "인버터 2상 스플릿 페이즈 병렬",
            "title_ko": "인버터 2상 스플릿 페이즈 병렬",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141159513423.jpg",
            "alt_ko": "인버터 시간 설정",
            "title_ko": "인버터 시간 설정",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141200562922.jpg",
            "alt_ko": "태양광 인버터 병렬 3상 출력",
            "title_ko": "태양광 인버터 병렬 3상 출력",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/20251114142133mHRDbI.jpg",
            "alt_ko": "스플릿 페이즈 전원 공급",
            "title_ko": "스플릿 페이즈 전원 공급",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141426036849.jpg",
            "alt_ko": "인버터 스플릿 페이즈 전원 공급",
            "title_ko": "인버터 스플릿 페이즈 전원 공급",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141155069284.jpg",
            "alt_ko": "하이브리드 인버터 스플릿 페이즈 전원 공급",
            "title_ko": "하이브리드 인버터 스플릿 페이즈 전원 공급",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141427125780.jpg",
            "alt_ko": "LS 인버터 스플릿 페이즈 전원 공급",
            "title_ko": "LS 인버터 스플릿 페이즈 전원 공급",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141432533866.jpg",
            "alt_ko": "인버터 스플릿 페이즈 공급",
            "title_ko": "인버터 스플릿 페이즈 공급",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/11/14/202511141433559083.jpg",
            "alt_ko": "인버터 스플릿 페이즈 공급 사례",
            "title_ko": "인버터 스플릿 페이즈 공급 사례",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301436325219.jpg",
            "alt_ko": "태양광 하이브리드 인버터",
            "title_ko": "태양광 하이브리드 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301437478088.jpg",
            "alt_ko": "태양광 전력 인버터",
            "title_ko": "태양광 전력 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301438298106.jpg",
            "alt_ko": "태양광 인버터",
            "title_ko": "태양광 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301439085755.jpg",
            "alt_ko": "태양광 하이브리드 전력 인버터",
            "title_ko": "태양광 하이브리드 전력 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2024/10/15/202410151138082598.jpg",
            "alt_ko": "병렬 태양광 전력 인버터",
            "title_ko": "병렬 태양광 전력 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2024/10/15/202410151159558052.jpg",
            "alt_ko": "태양광 하이브리드 인버터 삼상 출력",
            "title_ko": "태양광 하이브리드 인버터 삼상 출력",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301453378424.jpg",
            "alt_ko": "병렬 태양광 인버터",
            "title_ko": "병렬 태양광 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301453241476.jpg",
            "alt_ko": "태양광 전력 인버터 스플릿 페이즈 출력",
            "title_ko": "태양광 전력 인버터 스플릿 페이즈 출력",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301452362924.jpg",
            "alt_ko": "HU 태양광 하이브리드 인버터 삼상 출력",
            "title_ko": "HU 태양광 하이브리드 인버터 삼상 출력",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301455232457.jpg",
            "alt_ko": "하이브리드 태양광 인버터 사례",
            "title_ko": "하이브리드 태양광 인버터 사례",
        },
    ],
    [
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301415354090.jpg",
            "alt_ko": "25kW 태양광 인버터",
            "title_ko": "25kW 태양광 인버터",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301418405169.jpg",
            "alt_ko": "25kW 인버터 WD 시리즈",
            "title_ko": "25kW 인버터 WD 시리즈",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2024/10/31/202410311109218818.jpg",
            "alt_ko": "태양광 인버터 25kW WF 시리즈",
            "title_ko": "태양광 인버터 25kW WF 시리즈",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301419552617.jpg",
            "alt_ko": "25kW 태양광 전력 인버터 HDSX 시리즈",
            "title_ko": "25kW 태양광 전력 인버터 HDSX 시리즈",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301420539336.jpg",
            "alt_ko": "25kW 인버터 적용 사례",
            "title_ko": "25kW 인버터 적용 사례",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301421321541.jpg",
            "alt_ko": "인버터 제조사",
            "title_ko": "인버터 제조사",
        },
        {
            "src": "https://www.xindun-power.com/uploadfile/2025/10/30/202510301422247905.jpg",
            "alt_ko": "인버터 충전기 작업장",
            "title_ko": "인버터 충전기 작업장",
        },
    ],
]

IMAGE_LOG: list[dict] = []


def prepare_all() -> list[list[dict]]:
    assert_ko_progress_current()
    prepared_all: list[list[dict]] = []
    for article_idx, images in enumerate(IMAGE_SOURCES):
        prepared: list[dict] = []
        for img_idx, im in enumerate(images):
            stem = unique_stem(filename_from_alt(im["alt_ko"]))
            ext = Path(im["src"]).suffix.lower() or ".jpg"
            if ext not in {".jpg", ".jpeg", ".png", ".webp", ".bmp"}:
                ext = ".jpg"
            local = OUT / f"_src_ko_p{PAGE_NUM}_a{article_idx}_i{img_idx}{ext}"
            if not local.exists() or local.stat().st_size == 0:
                import requests

                rr = requests.get(im["src"], timeout=60, headers={"User-Agent": "Mozilla/5.0 (compatible; XindunKoreanBot/1.0)"})
                rr.raise_for_status()
                local.write_bytes(rr.content)
            from PIL import Image

            with Image.open(local) as pil:
                orig_wh = pil.size

            need_duomi = (article_idx, img_idx) in DUOMI_MAP
            method = "duomi" if need_duomi else "compress"
            duomi_path = None
            final: Path
            tagged = OUT / f"{stem}.jpg"
            marker = OUT / f"{stem}.method.json"
            reused = False
            if tagged.exists() and tagged.stat().st_size > 0 and tagged.stat().st_size <= 100 * 1024 and marker.exists():
                meta = json.loads(marker.read_text(encoding="utf-8"))
                with Image.open(tagged) as chk:
                    size_ok = chk.size == orig_wh
                expected = "duomi" if need_duomi else "compress"
                if size_ok and meta.get("method") == expected and meta.get("src") == im["src"]:
                    final = tagged
                    method = "duomi-reuse" if need_duomi else "compress-reuse"
                    duomi_path = meta.get("duomi_path")
                    reused = True
                    print(f"[img] reuse {tagged.name} method={method}", flush=True)
            if reused:
                pass
            elif need_duomi:
                size = size_for(*orig_wh)
                # Duomi's nearest named ratio can miss originals such as 750x645.
                # Pixel sizes are accepted and keep the source aspect ratio.
                named = {
                    "1:1": 1.0,
                    "3:2": 1.5,
                    "2:3": 2 / 3,
                    "16:9": 16 / 9,
                    "9:16": 9 / 16,
                    "4:3": 4 / 3,
                    "3:4": 3 / 4,
                    "21:9": 21 / 9,
                    "2:1": 2.0,
                    "3:1": 3.0,
                }
                orig_ratio = orig_wh[0] / orig_wh[1] if orig_wh[1] else 1.0
                if abs(named.get(size, orig_ratio) - orig_ratio) > 0.15:
                    tw = 1024
                    th = max(1, round(1024 * orig_wh[1] / orig_wh[0]))
                    size = f"{tw}x{th}"
                result = run_duomi(
                    im["src"],
                    DUOMI_MAP[(article_idx, img_idx)],
                    stem,
                    size,
                    orig_wh,
                    local,
                    attempts=3,
                )
                if result is None:
                    raise RuntimeError(
                        f"Duomi edit failed layout checks for a{article_idx}_i{img_idx}; "
                        "not publishing the untranslated original"
                    )
                final = result
                duomi_path = str(result)
            else:
                final = compress_only(local, stem, orig_wh)

            if final.stat().st_size > 100 * 1024:
                raise RuntimeError(f"image exceeds 100KB: {final}")
            with Image.open(final) as chk:
                if chk.size != orig_wh:
                    raise RuntimeError(f"image dimensions changed for {final}: {chk.size} vs {orig_wh}")

            stored_method = "duomi" if method.startswith("duomi") else "compress"
            marker.write_text(
                json.dumps(
                    {"method": stored_method, "src": im["src"], "duomi_path": duomi_path},
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )
            entry = {
                "local": final,
                "alt_ko": im["alt_ko"],
                "title_ko": im["title_ko"],
                "src_orig": im["src"],
                "method": method,
                "duomi_path": duomi_path,
                "orig_wh": orig_wh,
            }
            IMAGE_LOG.append(
                {
                    "article": article_idx,
                    "img": img_idx,
                    **{k: (str(v) if k == "local" else v) for k, v in entry.items()},
                }
            )
            prepared.append(entry)
            print(
                f"[img] a{article_idx}_i{img_idx} method={method} -> {final.name} "
                f"{final.stat().st_size}b {orig_wh}",
                flush=True,
            )
        prepared_all.append(prepared)
    Path(f"/tmp/page{PAGE_NUM}_ko_image_log.json").write_text(
        json.dumps(IMAGE_LOG, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return prepared_all


if __name__ == "__main__":
    prepare_all()
    print(json.dumps(IMAGE_LOG, ensure_ascii=False, indent=2))
