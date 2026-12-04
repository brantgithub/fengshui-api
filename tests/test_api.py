"""
Automated tests. Run with:   pytest

TestClient pretends to be a web browser, so we can call our API
without starting a real server.
"""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_home_says_hello():
    response = client.get("/")
    assert response.status_code == 200
    assert "Welcome" in response.json()["message"]


def test_reading_returns_correct_four_pillars():
    response = client.post(
        "/api/v1/readings",
        json={"birth_date": "1995-08-17", "birth_time": "14:30", "gender": "male"},
    )
    assert response.status_code == 200
    data = response.json()
    pillars = data["four_pillars"]
    assert [pillars[p]["chinese"] for p in ("year", "month", "day", "hour")] == [
        "乙亥", "甲申", "庚辰", "癸未"
    ]
    assert data["zodiac_animal"] == "Pig"
    assert data["day_master"]["element"] == "Metal"
    assert sum(data["five_elements"].values()) == 8
    assert len(data["luck_pillars"]) == 8
    # Wood, Earth, Metal and Water each appear twice; Fire is missing.
    assert data["strongest_elements"] == ["Wood", "Earth", "Metal", "Water"]
    assert data["weakest_elements"] == ["Fire"]
    assert data["feng_shui"]["favorable_element"] == "Fire"


def test_unknown_birth_time_skips_hour_pillar():
    response = client.post(
        "/api/v1/readings", json={"birth_date": "1995-08-17", "gender": "female"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["four_pillars"]["hour"] is None
    assert sum(data["five_elements"].values()) == 6


def test_gender_changes_luck_pillar_direction():
    body = {"birth_date": "1995-08-17", "birth_time": "14:30"}
    male = client.post("/api/v1/readings", json={**body, "gender": "male"}).json()
    female = client.post("/api/v1/readings", json={**body, "gender": "female"}).json()
    assert male["luck_pillars"][0]["pillar"] != female["luck_pillars"][0]["pillar"]


def test_bad_gender_is_rejected():
    response = client.post(
        "/api/v1/readings", json={"birth_date": "1995-08-17", "gender": "robot"}
    )
    assert response.status_code == 422  # 422 = "Unprocessable Content": your input is wrong


def test_future_birth_date_is_rejected():
    response = client.post(
        "/api/v1/readings", json={"birth_date": "2999-01-01", "gender": "male"}
    )
    assert response.status_code == 422


def test_zodiac_lookup():
    response = client.get("/api/v1/zodiac/2026")
    assert response.status_code == 200
    assert response.json()["animal"] == "Horse"
