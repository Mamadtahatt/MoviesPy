# import sys
# from pathlib import Path

# sys.path.insert(0, str(Path(__file__).resolve().parent))

from moviespy import MoviesPyClient

client = MoviesPyClient()
movies = client.movies()

for movie in movies[:5]:
    print(movie.title, movie.year, movie.imdb)
    for source in movie.sources:
        print(" ", source.quality, source.url)
