from __future__ import annotations

import asyncio

from .client import MoviesPyClient
from .models import Country, Genre, Movie, Season, Series


class AsyncMoviesPyClient:
    """Async version of MoviesPyClient with the same methods.

    Example:
        client = AsyncMoviesPyClient()
        movies = await client.movies(sort="imdb", page=1)
    """

    def __init__(self, *args, **kwargs) -> None:
        self._sync = MoviesPyClient(*args, **kwargs)

    async def movies(
        self, genre_id: int = 0, sort: str = "created", page: int = 1
    ) -> list[Movie]:
        return await asyncio.to_thread(
            self._sync.movies, genre_id, sort, page
        )

    async def series(
        self, genre_id: int = 0, sort: str = "created", page: int = 1
    ) -> list[Series]:
        return await asyncio.to_thread(
            self._sync.series, genre_id, sort, page
        )

    async def posters_by_country(
        self, country_id: int, sort: str = "created", page: int = 1
    ) -> list[Movie]:
        return await asyncio.to_thread(
            self._sync.posters_by_country, country_id, sort, page
        )

    async def seasons(self, series_id: int) -> list[Season]:
        return await asyncio.to_thread(self._sync.seasons, series_id)

    async def search(self, query: str) -> list[Movie]:
        return await asyncio.to_thread(self._sync.search, query)

    async def genres(self) -> list[Genre]:
        return await asyncio.to_thread(self._sync.genres)

    async def countries(self) -> list[Country]:
        return await asyncio.to_thread(self._sync.countries)
