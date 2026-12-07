# 🧭 Feng Shui SuanMing API

A RESTful API that turns your birth date, time and gender into a **BaZi (八字, Four Pillars of Destiny)** reading: your four pillars, Day Master personality, Five-Element balance, lucky Feng Shui colours/directions/numbers, and your 10-year luck cycles.

Built with **Python 3.12**, **FastAPI**, and **[lunar_python](https://github.com/6tail/lunar-python)** for accurate Chinese-calendar and solar-term calculations.

**🔴 Live demo:** https://fengshui-suanming-api.onrender.com/docs
*(free hosting: the first request after a quiet spell can take ~1 minute while the server wakes up)*

> For entertainment and cultural learning only.

## How to use it

No sign-up or API key needed. Base URL:

```
https://fengshui-suanming-api.onrender.com
```

### Option 1: In your browser (no code)

1. Open **https://fengshui-suanming-api.onrender.com/docs**
2. Click **POST /api/v1/readings** → **Try it out**
3. Edit the birth details and click **Execute**

### Option 2: Command line (curl)

```bash
curl -X POST https://fengshui-suanming-api.onrender.com/api/v1/readings \
  -H "Content-Type: application/json" \
  -d '{"name": "Alex", "birth_date": "1990-06-15", "birth_time": "08:30", "gender": "female"}'
```

Zodiac lookup:

```bash
curl https://fengshui-suanming-api.onrender.com/api/v1/zodiac/2026
```

### Option 3: Python

```python
import requests

response = requests.post(
    "https://fengshui-suanming-api.onrender.com/api/v1/readings",
    json={
        "name": "Alex",
        "birth_date": "1990-06-15",
        "birth_time": "08:30",
        "gender": "female",
    },
    timeout=90,
)
reading = response.json()
print(reading["summary"])
```

Output:

```text
Alex is a Yin Metal Day Master - a polished jewel. The chart is strongest in Water and lightest in Wood, so Feng Shui suggests welcoming more Wood: try green, teal tones and facing East or Southeast.
```

A fuller script that prints the request and a formatted reading is in [`examples/call_api.py`](examples/call_api.py). Running `python examples/call_api.py` gives:

```text
>>> POST https://fengshui-suanming-api.onrender.com/api/v1/readings
{
  "name": "Alex",
  "birth_date": "1990-06-15",
  "birth_time": "08:30",
  "gender": "female"
}

<<< 200 OK

Four Pillars
  year   庚午  Geng Wu    Horse
  month  壬午  Ren Wu     Horse
  day    辛亥  Xin Hai    Pig
  hour   壬辰  Ren Chen   Dragon

Day Master:   辛 Yin Metal - A polished jewel
Elements:     {'Wood': 0, 'Fire': 2, 'Earth': 1, 'Metal': 2, 'Water': 3}
Lucky colors: green, teal  |  facing East, Southeast

Alex is a Yin Metal Day Master - a polished jewel. The chart is strongest in Water and lightest in Wood, so Feng Shui suggests welcoming more Wood: try green, teal tones and facing East or Southeast.
```

### Option 4: JavaScript

```javascript
const response = await fetch(
  "https://fengshui-suanming-api.onrender.com/api/v1/readings",
  {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      name: "Alex",
      birth_date: "1990-06-15",
      birth_time: "08:30",
      gender: "female",
    }),
  }
);
const reading = await response.json();
console.log(reading.summary);
```

### Request fields

| Field | Required | Format | Notes |
|---|---|---|---|
| `birth_date` | ✅ | `YYYY-MM-DD` | 1900 or later, not in the future |
| `gender` | ✅ | `"male"` or `"female"` | Sets the direction of the 10-year luck pillars |
| `birth_time` | | `HH:MM` (24-hour, local time) | Leave out if unknown; the hour pillar is skipped |
| `name` | | text, max 50 characters | Used in the summary |

### Status codes

| Code | Meaning |
|---|---|
| `200` | Success: your reading is in the response body |
| `422` | Invalid input; the `detail` field says which field is wrong and why |

> ⏳ Hosted on a free plan: if nobody has used it for a while, the first request can take up to ~1 minute while the server wakes up. Later requests are fast.

## Example request & response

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
