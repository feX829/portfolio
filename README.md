# Web Scraping & Data Engineering with Python

A collection of real scraping and data pipeline projects — all built on a phone
(Android), using Termux and CodeSnack IDE. Just a phone and a lot of curiosity.

## 📁 Project map

| File | What it does |
|---|---|
| `ml.py` | 🛒 Buscapé price scraper — all pages, CSV export (flagship) |
| `pipeline_completo.py` | 🌐 Live IBGE pipeline — any Brazilian city, interactive CLI |
| `ETL-ibge.py` | 🇧🇷 Offline ETL — recursive JSON cleaning + flattening |
| `project2(preview).py` | Municipality fetcher with local JSON cache (WIP) |
| `multi-json.py` | Paginated JSON API scraper + `explode()` on tags |
| `multi-url.py` | Link-following scraper with `urljoin` |
| `Pandas_preview.py` | First JSON API scraper (single page) |
| `Basic_scraper.py` | First HTML scraper with BeautifulSoup |

---

## 🛒 Buscapé Price Scraper — `ml.py`

Scrapes **all Samsung phone listings from Buscapé**, one of Brazil's biggest
price-comparison sites — no official API, no Selenium, pure `requests`.

How it works:
1. Loops through all 6 result pages (`?page=1..6`) with a 1.5s delay between
   requests (polite scraping)
2. Filters the `<script>` tags in the raw HTML to find the embedded Next.js
   JSON that contains the product data (`"hits"`)
3. Navigates the Redux state tree (`props → initialReduxState → hits → hits`)
   to reach the product list
4. Accumulates ~150 products with `.extend()`, builds a pandas DataFrame
5. Cleans and renames columns, prints the table and optionally exports to CSV

What I learned here:
- Reverse-engineering a Next.js/Redux page instead of parsing HTML cards
- Debugging real-world failures: redirect pages, a loose filter picking the
  wrong `<script>`, and `KeyError` chasing through nested dicts
- Pagination and rate-limit-friendly scraping with `time.sleep()`
- Persistence: a full day of debugging to go from "works on page 1" to
  "works on every page"

## 🌐 Live IBGE Pipeline — `pipeline_completo.py`

Interactive pipeline that hits the **live IBGE API** for any Brazilian
municipality:
1. Prompts for the IBGE code (7 digits) and an output filename
2. Fetches district data with proper headers and a 30s timeout
3. Recursively cleans malformed JSON (whitespace in keys at any depth)
4. Guards invalid codes: the API returns HTTP 200 with an empty list, so a
   clear `ValueError` is raised instead of a silent `KeyError`
5. Saves a raw JSON cache and returns a clean table (municipality, UF, district)

## 🇧🇷 IBGE Districts ETL — `ETL-ibge.py`

Offline ETL: loads a pre-downloaded district JSON (`mn_limpo.json`) from disk,
recursively cleans it with type dispatch (`isinstance`), flattens 5-level
nested dictionaries into columns (`.apply()` + chained `.get()` with
fallbacks) and exports an Excel-ready CSV (`utf-8-sig`). Runs fully offline.

## 🏘️ Municipality Fetcher — `project2(preview).py` (WIP)

Fetches districts for a municipality by IBGE code (currently Rio de Janeiro)
and caches the JSON locally, so the ETL can run offline afterwards. Proves
the cleaning pipeline is reusable: same structure, different city, zero
code changes.

## 📄 Paginated Quotes API — `multi-json.py`

Consumes the quotes.toscrape.com JSON API in a `while True` loop, following
the `has_next` flag until the last page. Flattens the nested author field,
drops the original column, uses `.explode()` to turn tag lists into rows
and exports everything to CSV.

## 🔗 Link-Following Scraper — `multi-url.py`

Navigates between pages like a crawler: fetches the homepage, extracts a tag
link, resolves it to an absolute URL with `urljoin`, follows it and scrapes
the quotes on the destination page into a DataFrame.

## 🧪 First steps — `Pandas_preview.py` & `Basic_scraper.py`

Where it all started:
- `Pandas_preview.py`: first contact with a JSON API — `response.json()`
  straight into a DataFrame, flattening the author name with a lambda
- `Basic_scraper.py`: first HTML scraper — `find_all("div", class_="quote")`
  with BeautifulSoup, building a list of dicts for pandas

## Environment

Developed 100% on Android (Termux + CodeSnack IDE, Python 3.12+) — proof that
you don't need a fancy machine to start learning data engineering.

## How to run

```bash
pip install requests pandas beautifulsoup4

# Buscapé scraper (all pages + optional CSV)
python ml.py

# live interactive IBGE pipeline
python pipeline_completo.py

# offline ETL (needs mn_limpo.json in the same folder)
python ETL-ibge.py
```

## Roadmap

- [x] Export results to CSV
- [x] Interactive input instead of hardcoded values
- [x] Guard against invalid IBGE codes
- [x] API pagination (`multi-json.py`)
- [x] Full-site pagination (`ml.py`)
- [ ] Read `nbPages` dynamically instead of hardcoded `range(1, 7)`
- [ ] Per-page error handling (`try/except`) in `ml.py`
- [ ] Finish the multi-city fetcher
- [ ] Unit tests for the recursive cleaner
