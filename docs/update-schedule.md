# How often everything updates

All times UTC. Last checked against the live schedule: 2026-12-15.

| What | How often |
|---|---|
| Pulse, daily charts, "top today" for movies, shows and people | Once a day, the daily job starts at 12:00 |
| Public CSVs (Pulse, Wikipedia, YouTube, per-platform) | Right after the daily job, usually within an hour; mirrored to SourceForge at 15:00 |
| Hugging Face dataset files | One file per day, added after the CSV export; missing days are back-filled |
| Catalog: new and changed movies and shows (TMDB queue) | Every 10 minutes, in small batches |
| TMDB trending lists | Every 6 hours |
| JustWatch streaming charts | Every 6 hours |
| JustWatch provider list | Daily, about 03:00 |
| Streaming offers on a title | Refreshed with the title; offers change in the daily and queue runs |
| YouTube trailer view counts | Hourly (a trailer under 3 days old is polled hourly, under 14 days every 3 hours, older every 6 hours) |
| YouTube trailer discovery | Every 6 hours |
| Wikipedia article matching to titles | Every 10 minutes (identity only); pageview counts are collected daily |
| TV episode air dates and release schedule | Hourly check, schedule rebuilt daily, about 03:16 |
| `latest/` snapshot in this repository | Daily, about 16:30 |

## Notes for readers of the data

- "Date" in the CSVs is the day the data describes (UTC), not the day of download. The file served at 09:00 UTC today holds yesterday.
- A day can be skipped if the daily job runs late. Hugging Face fills such gaps automatically from history; the plain CSV on the site is always the latest day.
- Streaming data is for the US only.
