"""
Lookup tables: the "dictionary" of Chinese metaphysics.

Nothing in this file *does* anything. It only stores facts so the rest of the
code can look them up. Keeping data apart from logic makes both easier to read.
"""

# The 10 Heavenly Stems (天干). Each one is an element with a Yin or Yang flavour.
HEAVENLY_STEMS = {
    "甲": {"pinyin": "Jia", "element": "Wood", "polarity": "Yang"},
    "乙": {"pinyin": "Yi", "element": "Wood", "polarity": "Yin"},
    "丙": {"pinyin": "Bing", "element": "Fire", "polarity": "Yang"},
    "丁": {"pinyin": "Ding", "element": "Fire", "polarity": "Yin"},
    "戊": {"pinyin": "Wu", "element": "Earth", "polarity": "Yang"},
    "己": {"pinyin": "Ji", "element": "Earth", "polarity": "Yin"},
    "庚": {"pinyin": "Geng", "element": "Metal", "polarity": "Yang"},
    "辛": {"pinyin": "Xin", "element": "Metal", "polarity": "Yin"},
    "壬": {"pinyin": "Ren", "element": "Water", "polarity": "Yang"},
    "癸": {"pinyin": "Gui", "element": "Water", "polarity": "Yin"},
}

# The 12 Earthly Branches (地支). Each one is also a zodiac animal.
EARTHLY_BRANCHES = {
    "子": {"pinyin": "Zi", "element": "Water", "animal": "Rat"},
    "丑": {"pinyin": "Chou", "element": "Earth", "animal": "Ox"},
    "寅": {"pinyin": "Yin", "element": "Wood", "animal": "Tiger"},
    "卯": {"pinyin": "Mao", "element": "Wood", "animal": "Rabbit"},
    "辰": {"pinyin": "Chen", "element": "Earth", "animal": "Dragon"},
    "巳": {"pinyin": "Si", "element": "Fire", "animal": "Snake"},
    "午": {"pinyin": "Wu", "element": "Fire", "animal": "Horse"},
    "未": {"pinyin": "Wei", "element": "Earth", "animal": "Goat"},
    "申": {"pinyin": "Shen", "element": "Metal", "animal": "Monkey"},
    "酉": {"pinyin": "You", "element": "Metal", "animal": "Rooster"},
    "戌": {"pinyin": "Xu", "element": "Earth", "animal": "Dog"},
    "亥": {"pinyin": "Hai", "element": "Water", "animal": "Pig"},
}

# The "Day Master" (日主) is the stem of your day pillar. In BaZi it represents *you*.
DAY_MASTER_PROFILES = {
    "甲": ("A tall tree", "Principled, upright and protective. You grow steadily and others lean on you."),
    "乙": ("A flowering vine", "Adaptable, gentle and resourceful. You find a way around any obstacle."),
    "丙": ("The sun", "Warm, generous and outgoing. You light up a room and love to be seen."),
    "丁": ("A candle flame", "Thoughtful, caring and perceptive. You bring light to people one at a time."),
    "戊": ("A mountain", "Stable, reliable and patient. People trust you to stay steady in a storm."),
    "己": ("Fertile garden soil", "Nurturing, practical and modest. You help ideas and people grow."),
    "庚": ("A sword of raw steel", "Decisive, loyal and direct. You value justice and get things done."),
    "辛": ("A polished jewel", "Refined, sensitive and detail-minded. You care about quality and beauty."),
    "壬": ("The open ocean", "Bold, clever and free-spirited. You think big and hate being boxed in."),
    "癸": ("Rain and mist", "Intuitive, quiet and imaginative. Your influence is subtle but far-reaching."),
}

# Feng Shui associations for each element (colours, compass directions, He Tu numbers).
ELEMENT_FENG_SHUI = {
    "Wood": {"colors": ["green", "teal"], "directions": ["East", "Southeast"], "numbers": [3, 8]},
    "Fire": {"colors": ["red", "orange", "purple"], "directions": ["South"], "numbers": [2, 7]},
    "Earth": {"colors": ["yellow", "beige", "brown"], "directions": ["Center", "Northeast", "Southwest"], "numbers": [5, 0]},
    "Metal": {"colors": ["white", "gold", "silver"], "directions": ["West", "Northwest"], "numbers": [4, 9]},
    "Water": {"colors": ["black", "dark blue"], "directions": ["North"], "numbers": [1, 6]},
}

ELEMENT_ORDER = ["Wood", "Fire", "Earth", "Metal", "Water"]
