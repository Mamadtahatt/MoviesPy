from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

from .models import Country, Genre, Movie, Season, Series

DEFAULT_SERVERS = (
    "https://server-hi-speed-iran.info",
    "https://hostinnegar.com",
    "https://windowsdiba.info",
)
DEFAULT_API_KEY = "4F5A9C3D9A86FA54EACEDDD635185"

FILTERS = ("created", "year", "imdb")


class MoviesPyError(Exception):
    """Raised when every server fails or the response is not valid JSON."""


class MoviesPyClient:
    """Client for the MoviesPy movie/series API.

    Example:
        client = MoviesPyClient()
        movies = client.movies(genre_id=0, sort="created", page=1)
        for source in movies[0].sources:
            print(source.quality, source.url)
    """

    def __init__(
        self,
        api_key: str = DEFAULT_API_KEY,
        servers: tuple[str, ...] = DEFAULT_SERVERS,
        timeout: float = 30.0,
    ) -> None:
        self.api_key = api_key
        self.servers = tuple(s.rstrip("/") for s in servers)
        self.timeout = timeout

    # -- low level -----------------------------------------------------
    def _get(self, path: str) -> Any:
        last_error: Exception | None = None
        for server in self.servers:
            url = f"{server}{path}"
            request = urllib.request.Request(
                url, headers={"User-Agent": "moviespy/0.1.0"}
            )
            try:
                with urllib.request.urlopen(request, timeout=self.timeout) as resp:
                    body = resp.read().decode("utf-8", errors="replace")
                return json.loads(body)
            except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
                last_error = exc
                continue
        raise MoviesPyError(f"all servers failed for {path}: {last_error}")

    @staticmethod
    def _check_sort(sort: str) -> str:
        if sort not in FILTERS:
            raise ValueError(f"sort must be one of {FILTERS}, got {sort!r}")
        return sort

    # -- endpoints -----------------------------------------------------
    def movies(
        self, genre_id: int = 0, sort: str = "created", page: int = 1
    ) -> list[Movie]:
        sort = self._check_sort(sort)
        data = self._get(
            f"/api/movie/by/filtres/{genre_id}/{sort}/{page}/{self.api_key}"
        )
        return [Movie.from_dict(item) for item in data or []]

    def series(
        self, genre_id: int = 0, sort: str = "created", page: int = 1
    ) -> list[Series]:
        sort = self._check_sort(sort)
        data = self._get(
            f"/api/serie/by/filtres/{genre_id}/{sort}/{page}/{self.api_key}"
        )
        return [Series.from_dict(item) for item in data or []]

    def posters_by_country(
        self, country_id: int, sort: str = "created", page: int = 1
    ) -> list[Movie]:
        sort = self._check_sort(sort)
        data = self._get(
            f"/api/poster/by/filtres/0/{country_id}/{sort}/{page}/{self.api_key}"
        )
        return [Movie.from_dict(item) for item in data or []]

    def seasons(self, series_id: int) -> list[Season]:
        data = self._get(f"/api/season/by/serie/{series_id}/{self.api_key}/")
        return [Season.from_dict(item) for item in data or []]

    def search(self, query: str) -> list[Movie]:
        encoded = urllib.parse.quote(query, safe="")
        data = self._get(f"/api/search/{encoded}/{self.api_key}/")
        if isinstance(data, dict):
            data = data.get("posters") or []
        return [Movie.from_dict(item) for item in data or []]

    def genres(self) -> list[Genre]:
        data = self._get(f"/api/genre/all/{self.api_key}")
        return [Genre.from_dict(item) for item in data or []]

    def countries(self) -> list[Country]:
        data = self._get(f"/api/country/all/{self.api_key}/")
        return [Country.from_dict(item) for item in data or []]
