# Datasets

License: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit **W2TCH (w2tch.com)** with a link to https://w2tch.com/. Pulse measures attention, not quality.

## Files on the site (latest day, overwritten daily)

| File | Content |
|---|---|
| [w2tch-pulse-daily.csv](https://w2tch.com/data/w2tch-pulse-daily.csv) | Top 1,000 movies and top 1,000 TV shows by Pulse for one day |
| [w2tch-wikipedia-movies-tv-top250.csv](https://w2tch.com/data/w2tch-wikipedia-movies-tv-top250.csv) | 250 movies and shows with the most English Wikipedia pageviews that day |
| [w2tch-youtube-trailers-top250.csv](https://w2tch.com/data/w2tch-youtube-trailers-top250.csv) | 250 trailers with the most YouTube views gained that day |

### Columns of `w2tch-pulse-daily.csv`

`date, media_type, pulse_rank, pulse_score, title, year, tmdb_id, imdb_id, wikidata_id, url`

- `date`: the UTC day described (file downloaded at 09:00 on the 15th holds the 14th)
- `media_type`: `movie` or `tv`
- `pulse_rank`: 1 is highest, ranked separately for movies and shows
- `pulse_score`: attention score, can exceed 100
- `tmdb_id`, `imdb_id`, `wikidata_id`: for joining with other data
- `url`: the title page on w2tch.com

Wikipedia file: `date, rank, media_type, pageviews, title, year, tmdb_id, imdb_id, wikidata_id, url`.
YouTube file: `date, rank, views_day, views_total, video_title, video_type, published_date, youtube_id, youtube_url, media_type, title, year, tmdb_id, imdb_id, wikidata_id, url`. Their `date` can be a day earlier than the Pulse file's, because the sources publish with a delay.

## Full history

| Where | What |
|---|---|
| [Hugging Face: w2tch](https://huggingface.co/w2tch) | One file per day, so the whole history is there. Datasets: `daily-pulse`, `wikipedia-movies-tv-top250`, `youtube-trailers-top250` |
| [Kaggle: davidmorgan223](https://www.kaggle.com/davidmorgan223) | Daily Pulse, Wikipedia and YouTube sets, plus top 100 per streaming platform; a [quick-start notebook](https://www.kaggle.com/datasets/davidmorgan223/w2tch-daily-pulse) |
| [Zenodo](https://doi.org/10.5281/zenodo.24932289) | Citable archive, DOI 10.5281/zenodo.24932289 (always resolves to the latest archived version; updated by hand, not daily) |
| [GitHub: w2tch-movie-tv-data](https://github.com/w2tch/w2tch-movie-tv-data) | Daily snapshot of the top 100 movies and shows in `latest/`, with every earlier day in the git history |

Google Dataset Search lists the datasets through schema.org markup on [/pulse-methodology/](https://w2tch.com/pulse-methodology/), [/wikipedia/](https://w2tch.com/wikipedia/) and [/trailers/](https://w2tch.com/trailers/).

## In this repository

[`latest/`](../latest/) is a small snapshot of today's chart (top 100 movies and shows, plus [`top.md`](../latest/top.md) with the top 25), made by [`scripts/update_latest.py`](../scripts/update_latest.py) from the site CSV. Git history of that folder is a day-by-day record of the top of the chart.

## Citation

> W2TCH. Daily Pulse: top 1000 movies and TV shows by audience attention. https://w2tch.com/pulse-methodology/ (CC BY 4.0). https://doi.org/10.5281/zenodo.24932289
