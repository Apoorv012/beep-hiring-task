# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed, and `jobfeed/app.py` serves it over HTTP with FastAPI.

## Requirements

Python 3.10 or newer.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run the tests

```bash
pytest -q
```

## Run the API

Run this from the project root:

```bash
uvicorn jobfeed.app:app --reload
```

The API runs at http://127.0.0.1:8000 and interactive docs are at http://127.0.0.1:8000/docs.

| Endpoint | Description |
| --- | --- |
| `GET /health` | Returns `{"status": "ok"}` |
| `GET /jobs?city=Pune&q=analyst` | Searches the feed, newest first. All parameters are optional. |

`/jobs` query parameters:

- `city`: city name. Aliases and case are handled, so `bangalore` matches `Bengaluru`.
- `q`: case-insensitive text to match in the job title.
- `fresher_only`: defaults to `true`. Set it to `false` to include posts for experienced candidates.
