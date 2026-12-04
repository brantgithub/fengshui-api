"""
Schemas = the *shape* of data going in and out of the API.

FastAPI reads these classes and automatically:
  1. rejects bad input with a clear error (e.g. "gender must be male or female"),
  2. converts JSON into Python objects for you,
  3. draws the interactive docs page at /docs.
"""

from datetime import date, time
from typing import Literal

from pydantic import BaseModel, Field, field_validator


# ---------- What the user SENDS us (the request body) ----------

class ReadingRequest(BaseModel):
    name: str | None = Field(default=None, max_length=50, examples=["Alex"])
    birth_date: date = Field(examples=["1995-08-17"], description="YYYY-MM-DD")
    birth_time: time | None = Field(
        default=None,
        examples=["14:30"],
        description="Local 24-hour time HH:MM. Leave out if unknown (the hour pillar is skipped).",
    )
    gender: Literal["male", "female"] = Field(
        examples=["female"],
        description="Traditional BaZi uses this to decide which direction your 10-year luck cycles run.",
    )

    @field_validator("birth_date")
    @classmethod
    def date_in_supported_range(cls, value: date) -> date:
        if value > date.today():
            raise ValueError("birth_date cannot be in the future")
        if value.year < 1900:
            raise ValueError("birth_date must be in 1900 or later")
        return value


# ---------- What we SEND BACK (the response body) ----------

class Pillar(BaseModel):
    chinese: str
    pinyin: str
    stem_element: str
    branch_element: str
    animal: str


class FourPillars(BaseModel):
    year: Pillar
    month: Pillar
    day: Pillar
    hour: Pillar | None


class DayMaster(BaseModel):
    chinese: str
    pinyin: str
    element: str
    polarity: str
    image: str
    personality: str


class FengShuiTips(BaseModel):
    favorable_element: str
    lucky_colors: list[str]
    lucky_directions: list[str]
    lucky_numbers: list[int]


class LuckPillar(BaseModel):
    start_age: int
    start_year: int
    pillar: str
    element: str


class ReadingResponse(BaseModel):
    name: str | None
    zodiac_animal: str
    lunar_birthday: str
    four_pillars: FourPillars
    day_master: DayMaster
    five_elements: dict[str, int]
    strongest_elements: list[str]
    weakest_elements: list[str]
    feng_shui: FengShuiTips
    luck_pillars: list[LuckPillar]
    summary: str
    disclaimer: str


class ZodiacResponse(BaseModel):
    year: int
    animal: str
    element: str
    pillar: str
