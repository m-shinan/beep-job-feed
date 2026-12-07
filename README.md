# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.

- Tests: `pip install -r requirements.txt pytest httpx && pytest -q`
- **Live API:** https://beep-job-feed.vercel.app/jobs?city=Pune&q=analyst
- API locally: `pip install "fastapi[standard]" && fastapi dev app.py`, then open `http://127.0.0.1:8000/jobs?city=Pune&q=analyst`
- What changed and why: see `NOTES.md`.
