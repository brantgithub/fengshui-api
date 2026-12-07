"""Call the live Feng Shui SuanMing API from Python.

Run:  python examples/call_api.py
"""

import json

import requests

url = "https://fengshui-suanming-api.onrender.com/api/v1/readings"
birth_details = {
    "name": "Alex",
    "birth_date": "1990-06-15",
    "birth_time": "08:30",
    "gender": "female",
}

# ---- The API call ----
print(f">>> POST {url}")
print(json.dumps(birth_details, indent=2))

response = requests.post(url, json=birth_details, timeout=90)
response.raise_for_status()  # stop with an error if the status isn't 2xx
reading = response.json()

# ---- The results ----
print(f"\n<<< {response.status_code} OK\n")

print("Four Pillars")
for name, pillar in reading["four_pillars"].items():
    print(f"  {name:<6} {pillar['chinese']}  {pillar['pinyin']:<10} {pillar['animal']}")

dm = reading["day_master"]
print(f"\nDay Master:   {dm['chinese']} {dm['polarity']} {dm['element']} - {dm['image']}")
print(f"Elements:     {reading['five_elements']}")
fs = reading["feng_shui"]
print(f"Lucky colors: {', '.join(fs['lucky_colors'])}  |  facing {', '.join(fs['lucky_directions'])}")
print(f"\n{reading['summary']}")
