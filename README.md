# Web Scraping & Data Analysis with Python

A collection of small projects where I practice web scraping and data
manipulation. Everything here was built on a phone (Android), using
Termux and CodeSnack IDE — just a phone and a lot of curiosity.

## Projects

### 🇧🇷 IBGE Districts ETL

File: `ETL-ibge.py`

A complete ETL pipeline using real data from the official Brazilian
statistics API (IBGE). It loads a **pre-downloaded district JSON from disk**,
recursively cleans malformed JSON (whitespace in keys at any nesting depth),
flattens 5-level nested dictionaries into clean columns, and exports an
Excel-ready CSV. Runs fully offline.

What I learned here:

- Writing a recursive function with type dispatch (`isinstance`)
- Safe navigation of nested dicts with chained `.get()` + fallbacks
- Flattening nested JSON into DataFrame columns with `.apply()` + `lambda`
- Debugging silent failures: a column full of `N/A` means a wrong key
  in the path, not missing data
- Building reusable pipelines: the same code works for any municipality

### 🌐 Live IBGE Pipeline (interactive)

File: `pipeline_completo.py`

The evolution of the ETL above. Instead of reading a static JSON, this one
**hits the live IBGE API**, asks which municipality you want at runtime,
and produces both a raw JSON cache and a clean CSV — fully reusable for
any Brazilian city with zero code changes.

How it works:

1. Prompts for the IBGE code (7 digits) and a base filename
2. Fetches live data from `servicodados.ibge.gov.br` with proper headers
3. Recursively cleans the JSON (reuses the same cleaning logic from the ETL)
4. Extracts the state (UF) **before** flattening the municipality name —
   order matters, or the nested dict gets overwritten and the UF is lost
5. Guards invalid codes: the API returns HTTP 200 with an empty list,
   so a clear error is raised instead of a silent `KeyError`
6. Saves `{name}.json` (raw cache) + `{name}-dados.csv` (clean table)

Validated municipalities:

| City | Code | Districts |
|------|------|-----------|
| São Paulo | 3550308 | 96 |
| Rio de Janeiro | 3304557 | 1 |
| Belo Horizonte | 3106200 | 3 |
| Salvador | 2927408 | *(fill in)* |

What I learned here:

- Consuming a real REST API with `requests` + custom headers
- Turning a hardcoded script into an interactive CLI with `input()`
- Reusing the recursive cleaner across two different projects
- Keeping the district field (`df['distrito'] = df['nome']`) instead of
  exporting 96 identical rows of the city name
- Independent AI audit: ran against 5 cities + an invalid code,
  core logic approved, edge cases fixed from the report

> This is the project that started as a hardcoded script and became a
> universal tool — the moment I understood what a reusable function really means.

### Municipality Fetcher (work in progress)

File: `project2(preview).py`

Fetches districts for any Brazilian municipality by its IBGE code and
caches the JSON locally, so the pipeline can run offline without
hitting the API again. Proves the cleaning pipeline is reusable:
same structure, different city, zero code changes.

### JSON Quote Scraper

File: `Pandas_preview.py`

A scraper that talks directly to a public JSON API
(quotes.toscrape.com) instead of parsing HTML. It fetches the raw data,
deserializes it into Python dictionaries and loads everything into a
pandas DataFrame, flattening nested fields like author names with
`.apply()` and `lambda`.

What I learned here:

- Consuming REST endpoints with `requests`
- Deserializing JSON into native Python structures
- Normalizing nested data into clean DataFrame columns

### Exploratory Analysis with Pandas

File: `Basic_scraper.py`

Takes the raw data collected by the scraper and turns it into something
actually analyzable: cleaning columns, creating derived fields and
running simple aggregations to explore the dataset.

What I learned here:

- Building DataFrames from lists of dictionaries
- Column transformation with `.apply()`
- Basic data cleaning and aggregation

## Environment

Developed 100% on Android (Termux + CodeSnack IDE, Python 3.12+),
which proves you don't need a fancy machine to start learning
data engineering.

## How to run

```
pip install requests pandas

# offline ETL (needs a local JSON)
python ETL-ibge.py

# live interactive pipeline
python pipeline_completo.py
```

## Roadmap

- [x] Export results to CSV
- [x] Reuse the pipeline with a different city (Rio de Janeiro)
- [x] Validate with 4 municipalities (SP, RJ, BH, Salvador)
- [x] Interactive input instead of hardcoded values
- [x] Guard against invalid IBGE codes
- [ ] Finish the multi-city fetcher
- [ ] Add pagination to the quote scraper
- [ ] Unit tests for the recursive cleaner
