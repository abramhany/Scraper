# Scraper

## Target classification

- **Site:** [Books to Scrape](https://books.toscrape.com/)
- **Lane:** Lane 1 — HTTP/HTML scraping
- **Scope:** 60 books from the first 3 catalogue pages
- **Output:** `src/output/books.json` and `src/output/run-report.json`
- **Robots.txt result:** No `robots.txt` file found

## Lane and installation

This Lane 1 implementation uses `requests` and `BeautifulSoup` to fetch server HTML and parse it directly. Install the project dependencies from the repository root:

```powershell
uv sync
```

## Run

From the repository root, copy and paste:

```powershell
cd src; uv run python main.py
```

## Record schema

Every book record in `src/output/books.json` has this shape:

| Field | Type | Meaning |
|---|---|---|
| `title` | string | Book title |
| `product_url` | string or null | Link to the book detail page |
| `price_gbp` | number or null | Price in GBP |
| `availability_text` | string or null | Availability and stock text |
| `rating_text` | string or null | Rating as One through Five |
| `description` | string or null | Book description |
| `source_page` | string or null | Catalogue page URL |
| `fetched_at` | string or null | UTC fetch time in ISO 8601 |

The run report has `start time`, `pages fetched`, `valid records`, `invalid records`, `failed pages`, `duration`, and `cache hit` fields.

## Politeness rules

- **User-agent:** `FlyRankInternshipA9/1.0 (https://github.com/abramhany/Scraper)`
- **Delay:** requests retry with a 4-second pause after HTTP 5xx responses; a cache avoids repeat page downloads
- **Timeout:** 5 seconds for catalogue and detail requests
- **Cache:** successful catalogue HTML is stored under `src/cache/` and reused while that file exists

## Browser rationale

This assignment needed no browser: the data is already in the HTML the server sends, so a browser would only add cost.

## Honest limitation

The cache has no expiration or freshness check, so existing files in `src/cache/` can make a run stale until they are manually removed.

## Real run report

This is the final successful report from an actual run:

```json
{
  "start time": "2026-11-30T19:14:41Z",
  "pages fetched": 60,
  "valid records": 60,
  "invalid records": 0,
  "failed pages": 0,
  "duration": 51.85579409999991,
  "cache hit": 3
}
```

## Ethics

Use an official API when one exists. Never bypass logins, paywalls, or blocks, and collect only the fields and amount of data needed for the task.