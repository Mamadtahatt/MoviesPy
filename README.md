<div dir="rtl">

# MoviesPy 🎬

کتابخانه پایتون برای گرفتن اطلاعات فیلم و سریال، جستجو، ژانرها، کشورها، فصل و قسمت‌های سریال و لینک‌های دانلود/پخش با کیفیت‌های مختلف.

- بدون هیچ وابستگی خارجی؛ فقط کتابخانه استاندارد پایتون
- نسخه sync و async هر دو هستن
- اگه سرور اصلی جواب نده، خودکار سرورهای پشتیبان رو امتحان می‌کنه
- خروجی‌ها مدل‌های تمیز پایتونن، نه دیکشنری خام

## شروع سریع

```python
from moviespy import MoviesPyClient

client = MoviesPyClient()

movies = client.movies(genre_id=0, sort="created", page=1)
for movie in movies:
    print(movie.title, movie.year, movie.imdb)
    for source in movie.sources:
        print(" ", source.quality, source.type, source.url)
```

## نسخه Async

```python
import asyncio
from moviespy import AsyncMoviesPyClient

async def main():
    client = AsyncMoviesPyClient()
    movies, genres = await asyncio.gather(
        client.movies(sort="imdb", page=1),
        client.genres(),
    )
    print(len(movies), len(genres))

asyncio.run(main())
```

همه متدهای نسخه sync توی نسخه async هم هستن، فقط با `await` صدا زده می‌شن.

## متدها

### `movies(genre_id=0, sort="created", page=1)`
لیست فیلم‌ها. `genre_id=0` یعنی همه ژانرها. خروجی: `list[Movie]`

### `series(genre_id=0, sort="created", page=1)`
لیست سریال‌ها. خروجی: `list[Series]`

### `seasons(series_id)`
فصل‌ها و قسمت‌های یک سریال، همراه لینک‌های هر قسمت. خروجی: `list[Season]`

```python
seasons = client.seasons(series_id=123)
for season in seasons:
    for episode in season.episodes:
        print(season.title, episode.title)
        for source in episode.sources:
            print(" ", source.quality, source.url)
```

### `search(query)`
جستجو با اسم فیلم یا سریال. خروجی: `list[Movie]`

```python
results = client.search("inception")
```

### `genres()`
همه ژانرها. خروجی: `list[Genre]` با `id` و `title`. آی‌دی ژانر رو می‌تونی بدی به `movies()` و `series()`.

### `countries()`
همه کشورها. خروجی: `list[Country]` با `id`، `title` و `image`.

### `posters_by_country(country_id, sort="created", page=1)`
فیلم و سریال‌های یک کشور. خروجی: `list[Movie]`

## مرتب‌سازی

پارامتر `sort` یکی از این سه‌تاست:

| مقدار | معنی |
|---|---|
| `created` | جدیدترین‌ها |
| `year` | بر اساس سال ساخت |
| `imdb` | بر اساس امتیاز IMDb |

## مدل‌ها

### Movie
`id`، `type`، `title`، `description`، `year`، `imdb`، `rating`، `duration`، `image`، `cover`، `genres`، `sources`، `country`

### Series
مثل Movie، بدون `sources`؛ لینک قسمت‌ها از `seasons()` میان.

### Season / Episode
Season: `id`، `title`، `episodes`
Episode: `id`، `title`، `description`، `duration`، `image`، `sources`

### Source
لینک دانلود/پخش: `id`، `quality` (مثل «720 زیرنویس»)، `type` (مثل `mkv`)، `url`

### Genre / Country
Genre: `id`، `title` — Country: `id`، `title`، `image`

## خطاها

اگه همه سرورها جواب ندن، `MoviesPyError` پرتاب می‌شه:

```python
from moviespy import MoviesPyClient, MoviesPyError

client = MoviesPyClient()
try:
    movies = client.movies()
except MoviesPyError as e:
    print("سرور جواب نداد:", e)
```

اگه `sort` اشتباه بدی، `ValueError` می‌گیری.

## تنظیمات کلاینت

```python
client = MoviesPyClient(timeout=15)  # تایم‌اوت هر درخواست، ثانیه
```

## فایل تست

```bash
python test_moviespy.py
```

پنج فیلم اول رو با لینک‌های کیفیت‌هاشون چاپ می‌کنه.

## نیازمندی

پایتون 3.10 به بالا. هیچ پکیج اضافه‌ای لازم نیست.

ساخته‌شده با ❤️

</div>
