# Notes

- **What broke:** `normalize_city` missed mixed-case aliases, `min_years` returned `nums[-1]` (highest year) instead of the lowest, `dedupe` was case-sensitive and ignored URL tracking params, and `load` relied on a relative path.
- **What changed:** Fixed `normalize_city`, `min_years`, and `dedupe` (stripping `utm_*` and common tracking params via `_clean_url`); made `load` use `Path(__file__)` with UTF-8; added `search()` sorted newest first in `jobfeed/feed.py`.
- **Backend & UI added:** Exposed `GET /jobs` and `GET /` in `app.py`, added `requirements.txt`, and built a plain HTML/CSS/JS mobile-first frontend in `static/`.
- **Avoided / thrown away:** Deliberately avoided databases, auth, Docker, Node/React build tools, and non-tracking URL stripping (`?id=`); kept `tests/test_feed.py` and `data/jobs.json` untouched.
- **Test results:** `.venv\Scripts\python.exe -m pytest -q` -> `9 passed in 0.05s` (3 original tests + 6 tests in `tests/test_search.py`); all `/`, `/static/*`, and `/jobs` endpoints returned HTTP `200`.
