import copy
from jobfeed.feed import load, search

SAMPLE_JOBS = [
    {
        "id": "1",
        "title": "Data Analyst",
        "company": "Acme",
        "city": "Pune",
        "experience": "0-2 yrs",
        "posted_on": "2026-11-10",
    },
    {
        "id": "2",
        "title": "Senior Data Analyst",
        "company": "Acme",
        "city": "Pune",
        "experience": "3-5 years",
        "posted_on": "2026-11-15",
    },
    {
        "id": "3",
        "title": "Backend Intern",
        "company": "Beta",
        "city": "bangalore",
        "experience": "Internship",
        "posted_on": "2026-11-20",
    },
    {
        "id": "4",
        "title": "DATA ANALYST",
        "company": "Acme",
        "city": "pune",
        "experience": "0-2 yrs",
        "posted_on": "2026-11-10",
        "url": "https://x/1?utm_source=feed",
    },
]


def test_search_default_fresher_and_newest_first():
    res = search(SAMPLE_JOBS)
    assert [j["id"] for j in res] == ["3", "1"]
    assert res[0]["city"] == "Bengaluru"


def test_search_city_filter_and_aliases():
    assert [j["id"] for j in search(SAMPLE_JOBS, city="pune")] == ["1"]
    assert [j["id"] for j in search(SAMPLE_JOBS, city="Bengaluru")] == ["3"]


def test_search_role_substring_and_combined_filters():
    assert [j["id"] for j in search(SAMPLE_JOBS, role_contains="ANALYST")] == ["1"]
    assert [j["id"] for j in search(SAMPLE_JOBS, city="Pune", role_contains="analyst")] == ["1"]


def test_search_fresher_only_false():
    res = search(SAMPLE_JOBS, city="Pune", role_contains="analyst", fresher_only=False)
    assert [j["id"] for j in res] == ["2", "1"]


def test_search_empty_and_no_matches_and_preserves_input():
    snapshot = copy.deepcopy(SAMPLE_JOBS)
    assert search([]) == []
    assert search(SAMPLE_JOBS, city="Mars") == []
    assert search(SAMPLE_JOBS, role_contains="astronaut") == []
    assert SAMPLE_JOBS == snapshot


def test_search_on_dataset():
    jobs = load()
    res = search(jobs, city="Pune", role_contains="analyst")
    assert len(res) == 1
    assert res[0]["id"] == "J156"
