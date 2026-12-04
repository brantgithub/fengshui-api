"""
The "brain" of the app: turns a birth date/time into a BaZi (八字, Four Pillars) reading.

This file knows nothing about the web. It takes plain Python values and returns
plain Python values. That makes it easy to test and easy to reuse later
(in a CLI, a Discord bot, a mobile app...).

The heavy astronomy (solar terms, the Chinese calendar) is done by the
`lunar_python` library so we don't have to reinvent it.
"""

from collections import Counter
from datetime import date, time

from lunar_python import Solar

from .knowledge import (
    DAY_MASTER_PROFILES,
    EARTHLY_BRANCHES,
    ELEMENT_FENG_SHUI,
    ELEMENT_ORDER,
    HEAVENLY_STEMS,
)

DISCLAIMER = (
    "For entertainment and cultural learning only. This is a simplified BaZi reading, "
    "not a substitute for a professional practitioner or for real-life advice."
)

HOW_MANY_LUCK_PILLARS = 8


def describe_pillar(ganzhi: str) -> dict:
    """Turn a two-character pillar like '庚辰' into an English-friendly dict."""
    stem, branch = ganzhi[0], ganzhi[1]
    return {
        "chinese": ganzhi,
        "pinyin": f"{HEAVENLY_STEMS[stem]['pinyin']} {EARTHLY_BRANCHES[branch]['pinyin']}",
        "stem_element": HEAVENLY_STEMS[stem]["element"],
        "branch_element": EARTHLY_BRANCHES[branch]["element"],
        "animal": EARTHLY_BRANCHES[branch]["animal"],
    }


def count_elements(pillars: list[dict]) -> dict[str, int]:
    """Count how many times each of the five elements shows up in the chart."""
    counts = Counter()
    for pillar in pillars:
        counts[pillar["stem_element"]] += 1
        counts[pillar["branch_element"]] += 1
    return {element: counts[element] for element in ELEMENT_ORDER}


def calculate_reading(
    birth_date: date,
    birth_time: time | None,
    gender: str,
    name: str | None = None,
) -> dict:
    # 1. Convert the Western (solar) date into the Chinese calendar.
    #    If the hour is unknown we use noon just so the library has a value,
    #    but we won't show or count the hour pillar.
    hour_known = birth_time is not None
    t = birth_time or time(12, 0)
    lunar = Solar.fromYmdHms(
        birth_date.year, birth_date.month, birth_date.day, t.hour, t.minute, 0
    ).getLunar()
    chart = lunar.getEightChar()

    # 2. Build the Four Pillars.
    year = describe_pillar(chart.getYear())
    month = describe_pillar(chart.getMonth())
    day = describe_pillar(chart.getDay())
    hour = describe_pillar(chart.getTime()) if hour_known else None
    pillars = [p for p in (year, month, day, hour) if p is not None]

    # 3. The Day Master: the stem of the day pillar represents the person.
    dm_char = chart.getDayGan()
    dm_info = HEAVENLY_STEMS[dm_char]
    image, personality = DAY_MASTER_PROFILES[dm_char]

    # 4. Five-element balance. In this simplified method, the element you have
    #    the LEAST of is the one you should bring more of into your life.
    #    Several elements can tie, so we keep lists.
    elements = count_elements(pillars)
    strongest = [e for e, n in elements.items() if n == max(elements.values())]
    weakest = [e for e, n in elements.items() if n == min(elements.values())]
    favorable = weakest[0]
    tips = ELEMENT_FENG_SHUI[favorable]

    # 5. 10-year Luck Pillars (大运). Gender changes their direction: 1 = male, 0 = female.
    yun = chart.getYun(1 if gender == "male" else 0)
    luck_pillars = [
        {
            "start_age": cycle.getStartAge(),
            "start_year": cycle.getStartYear(),
            "pillar": cycle.getGanZhi(),
            "element": HEAVENLY_STEMS[cycle.getGanZhi()[0]]["element"],
        }
        # Index 0 is the childhood period before luck pillars begin, so skip it.
        for cycle in yun.getDaYun(HOW_MANY_LUCK_PILLARS + 1)[1:]
    ]

    who = f"{name} is" if name else "You are"
    summary = (
        f"{who} a {dm_info['polarity']} {dm_info['element']} Day Master - {image.lower()}. "
        f"The chart is strongest in {' & '.join(strongest)} and lightest in {' & '.join(weakest)}, "
        f"so Feng Shui suggests welcoming more {favorable}: try {', '.join(tips['colors'])} tones "
        f"and facing {' or '.join(tips['directions'])}."
    )

    return {
        "name": name,
        "zodiac_animal": year["animal"],
        "lunar_birthday": lunar.toString(),
        "four_pillars": {"year": year, "month": month, "day": day, "hour": hour},
        "day_master": {
            "chinese": dm_char,
            "pinyin": dm_info["pinyin"],
            "element": dm_info["element"],
            "polarity": dm_info["polarity"],
            "image": image,
            "personality": personality,
        },
        "five_elements": elements,
        "strongest_elements": strongest,
        "weakest_elements": weakest,
        "feng_shui": {
            "favorable_element": favorable,
            "lucky_colors": tips["colors"],
            "lucky_directions": tips["directions"],
            "lucky_numbers": tips["numbers"],
        },
        "luck_pillars": luck_pillars,
        "summary": summary,
        "disclaimer": DISCLAIMER,
    }


def zodiac_for_year(year: int) -> dict:
    """Zodiac animal for a Chinese year. Uses mid-year (July 1) so we're safely
    past Chinese New Year, which moves around between late Jan and mid Feb."""
    ganzhi = Solar.fromYmd(year, 7, 1).getLunar().getYearInGanZhi()
    info = describe_pillar(ganzhi)
    return {
        "year": year,
        "animal": info["animal"],
        "element": info["stem_element"],
        "pillar": ganzhi,
    }
