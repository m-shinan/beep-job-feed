# Notes
1. **Broke:** `min_years` took the last number ("0-2 yrs" -> 2), so 0-2 and 1-3 posts were dropped. Now takes the smallest.
2. **Broke:** `normalize_city` looked up aliases case-sensitively ("bangalore" ok, "Bangalore" not). Now lowercases the lookup key.
3. **Broke:** `dedupe` was case-sensitive and ignored URLs. Key is now company + title + normalized city + URL without query string, all case-insensitive (posts with no `url` fall back to company + title + city).
4. **Judgment call:** company+title+city alone merges 56 groups that are clearly different posts (different URL, experience, date) and, since dedupe runs before the fresher filter, hid 12 freshers behind senior posts (164 vs 206). The 25 real duplicates all share a URL (+ `?utm_source=feed`), so I added the URL to the key.
5. **Added:** `search(jobs, city=None, role_contains=None, fresher_only=True)`: city aliases/case ignored, title substring case-insensitive, deduped, newest first.
6. **Added:** `app.py` (FastAPI) serving `GET /jobs?city=Pune&q=analyst` (optional `fresher_only=false`); tests in `tests/test_search.py`, `tests/test_api.py`.
7. **Added:** `pytest.ini` (`pythonpath = .`): plain `pytest -q` could not import `jobfeed` from a fresh clone.
8. **Threw away / not done:** no pagination, no caching beyond loading JSON once at startup, no handling of malformed rows (data has none). Ties on `posted_on` keep file order.
9. **Unsure:** "Navi Mumbai" -> "Mumbai" alias kept as given, though they are different cities for a commuter.
