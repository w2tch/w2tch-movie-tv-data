# Where the data comes from

W2TCH is built on public, verifiable sources. What viewers write on W2TCH is shown beside the data and is not an input of Pulse.

| Source | What W2TCH takes | Used for |
|---|---|---|
| [TMDB](https://www.themoviedb.org/) | Titles, people, cast and crew, images, genres, release dates, seasons and episodes, daily popularity, trending lists | The catalog and the base of every title and person page; one input of Pulse |
| [Wikipedia](https://www.wikipedia.org/) (English) and [Wikidata](https://www.wikidata.org/) | Daily pageviews of film and TV articles; Wikidata links title to article and to IMDb and other IDs | Attention signal; cross-ID matching; family and award links |
| [YouTube](https://www.youtube.com/) | Public view counts of official trailers and teasers, recorded several times a day; the daily gain is used | Attention signal; trailer pages and the trailers chart |
| [JustWatch](https://www.justwatch.com/) | Streaming, free, rent and buy offers (US), streaming chart positions, provider list | "Where to watch", streaming charts, "new on streaming"; one input of Pulse |
| Viewers on W2TCH | Ratings, reviews, comments, lists, votes on similar titles | Community features; shown beside the data, not mixed into Pulse |

## How a title gets from a source into W2TCH

1. A title or person appears in TMDB (new, changed, trending or missing in our database) and is queued.
2. Workers drain the queue all day and write the title, cast, seasons, episodes, images, keywords and release dates.
3. JustWatch offers for the title are attached.
4. Wikipedia articles are matched to titles through Wikidata, so all articles about one title (for example a film and its franchise page) are counted for the right title.
5. Once a day the daily job collects the day's signals, recalculates Pulse and the charts, refreshes the search index, then exports the public CSVs.

## Pulse, in one paragraph

Pulse is W2TCH's own score of how much attention a title gets on a given day. It combines the four public signals above (TMDB popularity, Wikipedia pageviews, YouTube trailer views, JustWatch streaming chart positions) into one number. Most titles score 0 to 100; the biggest few can go higher, there is no hard cap. It measures attention, not quality: a bad film everyone is talking about ranks high. The weights are not published. Public summary: https://w2tch.com/pulse-methodology/.

## Identifiers

Every row in the public CSVs carries TMDB id, IMDb id and Wikidata id, so the data joins with most other movie datasets.
