"""Declare each callable tool once. Its schema also validates incoming arguments."""

from dataclasses import dataclass
from typing import Callable

from pydantic import BaseModel, ConfigDict, Field

from tools.preparedness import check_go_bag, emergency_supplies, rainfall_warning, storm_signal
from tools.retrieval import search_knowledge


@dataclass(frozen=True)
class Tool:
    description: str
    inputs: type[BaseModel]
    run: Callable

    def declaration(self, name):
        return {
            "name": name,
            "description": self.description,
            "parameters": self.inputs.model_json_schema(),
        }


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Query(Strict):
    query: str = Field(min_length=2, description="English keywords")


class Household(Strict):
    people: int = Field(ge=1, le=100)
    days: int = Field(ge=1, le=14)


class Bag(Strict):
    items: list[str] = Field(description="Packed items, translated to English")


class Wind(Strict):
    wind_kph: float = Field(ge=0, le=400)


class Rain(Strict):
    mm_per_hour: float = Field(ge=0, le=500)


TOOLS: dict[str, Tool] = {
    "search_knowledge": Tool("Search the preparedness knowledge base.", Query, search_knowledge),
    "emergency_supplies": Tool("Estimate water and meals needed.", Household, emergency_supplies),
    "check_go_bag": Tool("Find items missing from a go-bag.", Bag, check_go_bag),
    "storm_signal": Tool("PAGASA wind signal for a wind speed.", Wind, storm_signal),
    "rainfall_warning": Tool("PAGASA rainfall warning colour.", Rain, rainfall_warning),
}
