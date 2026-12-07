"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}
DEFAULT_DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"

def load(path=None):
    target = Path(path) if path is not None else DEFAULT_DATA_PATH
    with open(target, encoding="utf-8") as f:
        return json.load(f)

def normalize_city(city):
    c = (city or "").strip()
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = (experience or "").lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience"))
    return y is not None and y <= 1

def _clean_url(url):
    if not url:
        return None
    parts = urlsplit(url.strip())
    query = [
        (k, v)
        for k, v in parse_qsl(parts.query, keep_blank_values=True)
        if not k.lower().startswith("utm_") and k.lower() not in {"ref", "source", "fbclid", "gclid"}
    ]
    return urlunsplit((parts.scheme.lower(), parts.netloc.lower(), parts.path.rstrip("/"), urlencode(query), ""))

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, seen_urls, out = set(), set(), []
    for j in jobs:
        k = (
            " ".join((j.get("company") or "").split()).lower(),
            " ".join((j.get("title") or "").split()).lower(),
            normalize_city(j.get("city") or "").lower(),
        )
        u = _clean_url(j.get("url"))
        if k not in seen and (u is None or u not in seen_urls):
            seen.add(k)
            if u is not None:
                seen_urls.add(u)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter deduplicated jobs by fresher eligibility, city, and role substring, sorted newest first."""
    target_city = normalize_city(city).lower() if city and city.strip() else None
    needle = role_contains.strip().lower() if role_contains and role_contains.strip() else None

    results = []
    for j in dedupe(jobs):
        if fresher_only and not is_fresher(j):
            continue
        cleaned_city = normalize_city(j["city"]) if "city" in j else ""
        if target_city and cleaned_city.lower() != target_city:
            continue
        if needle and needle not in (j.get("title") or "").lower():
            continue
        results.append(dict(j, city=cleaned_city) if "city" in j else dict(j))

    results.sort(key=lambda j: j.get("posted_on") or "", reverse=True)
    return results
