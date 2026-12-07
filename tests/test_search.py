from jobfeed.feed import dedupe, search

JOBS = [
    {"id": "1", "company": "Acme", "title": "Data Analyst", "city": "PUNE", "experience": "0-2 yrs", "posted_on": "2026-11-01", "url": "https://x/1"},
    {"id": "2", "company": "Acme", "title": "DATA ANALYST", "city": "pune", "experience": "0-2 yrs", "posted_on": "2026-11-01", "url": "https://x/1?utm_source=feed"},
    {"id": "3", "company": "Kite", "title": "Business Analyst", "city": "Pune", "experience": "Fresher", "posted_on": "2026-11-20", "url": "https://x/3"},
    {"id": "4", "company": "Orbit", "title": "Senior Analyst", "city": "Pune", "experience": "5+ years", "posted_on": "2026-11-25", "url": "https://x/4"},
    {"id": "5", "company": "Lotus", "title": "Data Analyst", "city": "bangalore", "experience": "Internship", "posted_on": "2026-11-10", "url": "https://x/5"},
]

def ids(jobs):
    return [j["id"] for j in jobs]

def test_city_and_role_newest_first_without_duplicates():
    assert ids(search(JOBS, city="Pune", role_contains="analyst")) == ["3", "1"]

def test_city_alias_and_case():
    assert ids(search(JOBS, city="Bangalore")) == ["5"]
    assert ids(search(JOBS, city="bengaluru")) == ["5"]

def test_fresher_only_false_includes_senior_posts():
    assert ids(search(JOBS, city="pune", fresher_only=False)) == ["4", "3", "1"]

def test_no_filters_returns_whole_fresher_feed():
    assert ids(search(JOBS)) == ["3", "5", "1"]

def test_dedupe_works_without_url():
    a = {"company": "Acme", "title": "Data Analyst", "city": "Pune"}
    b = {"company": "ACME", "title": "data analyst", "city": "pune"}
    assert len(dedupe([a, b])) == 1

def test_no_match_is_empty():
    assert search(JOBS, city="Chennai") == []
