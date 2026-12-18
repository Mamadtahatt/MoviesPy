from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


def _sources(raw: Any) -> list["Source"]:
    if not isinstance(raw, list):
        return []
    return [Source.from_dict(item) for item in raw if isinstance(item, dict)]


@dataclass
class Source:
    """One download/stream link of a movie or episode."""

    id: int = 0
    quality: str = "Unknown"
    type: str = "Unknown"
    url: str = ""

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Source":
        return cls(
            id=int(data.get("id") or 0),
            quality=str(data.get("quality") or "Unknown"),
            type=str(data.get("type") or "Unknown"),
            url=str(data.get("url") or ""),
        )


@dataclass
class Genre:
    id: int = 0
    title: str = ""

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Genre":
        return cls(id=int(data.get("id") or 0), title=str(data.get("title") or ""))


@dataclass
class Country:
    id: int = 0
    title: str = ""
    image: str = ""

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Country":
        return cls(
            id=int(data.get("id") or 0),
            title=str(data.get("title") or ""),
            image=str(data.get("image") or ""),
        )


@dataclass
class Movie:
    id: int = 0
    type: str = "movie"
    title: str = ""
    description: str = ""
    year: int = 0
    imdb: float = 0.0
    rating: float = 0.0
    duration: str | None = None
    image: str = ""
    cover: str = ""
    genres: list[Genre] = field(default_factory=list)
    sources: list[Source] = field(default_factory=list)
    country: list[Country] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Movie":
        return cls(
            id=int(data.get("id") or 0),
            type=str(data.get("type") or "movie"),
            title=str(data.get("title") or ""),
            description=str(data.get("description") or ""),
            year=int(data.get("year") or 0),
            imdb=float(data.get("imdb") or 0),
            rating=float(data.get("rating") or 0),
            duration=data.get("duration"),
            image=str(data.get("image") or ""),
            cover=str(data.get("cover") or ""),
            genres=[Genre.from_dict(g) for g in data.get("genres") or []],
            sources=_sources(data.get("sources")),
            country=[Country.from_dict(c) for c in data.get("country") or []],
        )


@dataclass
class Series:
    id: int = 0
    type: str = "serie"
    title: str = ""
    description: str = ""
    year: int = 0
    imdb: float = 0.0
    rating: float = 0.0
    duration: str | None = None
    image: str = ""
    cover: str = ""
    genres: list[Genre] = field(default_factory=list)
    country: list[Country] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Series":
        return cls(
            id=int(data.get("id") or 0),
            type=str(data.get("type") or "serie"),
            title=str(data.get("title") or ""),
            description=str(data.get("description") or ""),
            year=int(data.get("year") or 0),
            imdb=float(data.get("imdb") or 0),
            rating=float(data.get("rating") or 0),
            duration=data.get("duration"),
            image=str(data.get("image") or ""),
            cover=str(data.get("cover") or ""),
            genres=[Genre.from_dict(g) for g in data.get("genres") or []],
            country=[Country.from_dict(c) for c in data.get("country") or []],
        )


@dataclass
class Episode:
    id: int = 0
    title: str = ""
    description: str = ""
    duration: str | None = None
    image: str = ""
    sources: list[Source] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Episode":
        return cls(
            id=int(data.get("id") or 0),
            title=str(data.get("title") or ""),
            description=str(data.get("description") or ""),
            duration=data.get("duration"),
            image=str(data.get("image") or ""),
            sources=_sources(data.get("sources")),
        )


@dataclass
class Season:
    id: int = 0
    title: str = ""
    episodes: list[Episode] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Season":
        return cls(
            id=int(data.get("id") or 0),
            title=str(data.get("title") or ""),
            episodes=[
                Episode.from_dict(e) for e in data.get("episodes") or []
            ],
        )
