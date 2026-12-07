# 🧭 Feng Shui SuanMing API

A RESTful API that turns your birth date, time and gender into a **BaZi (八字, Four Pillars of Destiny)** reading: your four pillars, Day Master personality, Five-Element balance, lucky Feng Shui colours/directions/numbers, and your 10-year luck cycles.

Built with **Python 3.12**, **FastAPI**, and **[lunar_python](https://github.com/6tail/lunar-python)** for accurate Chinese-calendar and solar-term calculations.

**🔴 Live demo:** https://fengshui-suanming-api.onrender.com/docs
*(free hosting: the first request after a quiet spell can take ~1 minute while the server wakes up)*

> For entertainment and cultural learning only.

## Example

```http
POST /api/v1/readings
Content-Type: application/json

{
  "name": "Alex",
  "birth_date": "1995-08-17",
  "birth_time": "14:30",
  "gender": "female"
}
```

Response (shortened):

```json
{
  "zodiac_animal": "Pig",
  "four_pillars": {
    "year":  { "chinese": "乙亥", "pinyin": "Yi Hai",   "stem_element": "Wood",  "branch_element": "Water" },
    "month": { "chinese": "甲申", "pinyin": "Jia Shen", "stem_element": "Wood",  "branch_element": "Metal" },
    "day":   { "chinese": "庚辰", "pinyin": "Geng Chen","stem_element": "Metal", "branch_element": "Earth" },
    "hour":  { "chinese": "癸未", "pinyin": "Gui Wei",  "stem_element": "Water", "branch_element": "Earth" }
  },
  "day_master": { "chinese": "庚", "element": "Metal", "polarity": "Yang", "image": "A sword of raw steel" },
  "five_elements": { "Wood": 2, "Fire": 0, "Earth": 2, "Metal": 2, "Water": 2 },
  "feng_shui": { "favorable_element": "Fire", "lucky_colors": ["red", "orange", "purple"], "lucky_directions": ["South"], "lucky_numbers": [2, 7] },
  "luck_pillars": [ { "start_age": 8, "start_year": 2002, "pillar": "乙酉", "element": "Wood" } ],
  "summary": "Alex is a Yang Metal Day Master - a sword of raw steel. ..."
}
```

## Endpoints

| Method | URL | What it does |
|---|---|---|
| `GET`  | `/` | Health check |
| `POST` | `/api/v1/readings` | Full BaZi reading from birth details |
| `GET`  | `/api/v1/zodiac/{year}` | Zodiac animal & element for a year |
| `GET`  | `/docs` | Interactive docs (try the API in your browser) |

`birth_time` is optional; if it's unknown, the hour pillar is left out.

## Run it locally

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open <http://127.0.0.1:8000/docs>.

## Run the tests

```powershell
pytest
```

## Project layout

```
app/
  main.py       # Web layer: URLs (endpoints)
  schemas.py    # Shape and validation of requests/responses
  bazi.py       # Business logic: the BaZi calculation
  knowledge.py  # Lookup tables: stems, branches, elements, Feng Shui
tests/
  test_api.py   # Automated tests
```

## How the reading works

1. The Western birth date/time is converted to the Chinese solar calendar (month pillars change on solar terms, not on the 1st).
2. The **Four Pillars** (year, month, day, hour) each have a Heavenly Stem and an Earthly Branch, giving 8 characters.
3. The **Day Master** (the day pillar's stem) represents the person.
4. The 8 characters are tallied by **Five Element** (Wood, Fire, Earth, Metal, Water). The least-present element is treated as favourable, and Feng Shui colours, directions and numbers come from it. (Real practitioners use a more involved strength analysis; this is a deliberate simplification.)
5. **Luck Pillars** run forward or backward depending on gender and year polarity, as in traditional BaZi.

## License

MIT
