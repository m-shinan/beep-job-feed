from fastapi.testclient import TestClient

from app import app

client = TestClient(app)

def test_jobs_endpoint_filters_and_sorts():
    r = client.get("/jobs", params={"city": "Pune", "q": "analyst"})
    assert r.status_code == 200
    jobs = r.json()
    assert jobs, "expected some Pune analyst posts in data/jobs.json"
    assert all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in jobs)
    dates = [j["posted_on"] for j in jobs]
    assert dates == sorted(dates, reverse=True)
