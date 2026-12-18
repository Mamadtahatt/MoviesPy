"""Python client for the MoviesPy movie/series API."""

from .async_client import AsyncMoviesPyClient
from .client import MoviesPyClient, MoviesPyError
from .models import Country, Episode, Genre, Movie, Season, Series, Source

__all__ = [
    "AsyncMoviesPyClient",
    "MoviesPyClient",
    "MoviesPyError",
    "Country",
    "Episode",
    "Genre",
    "Movie",
    "Season",
    "Series",
    "Source",
]

__version__ = "0.1.0"
