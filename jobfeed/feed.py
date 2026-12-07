"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip()
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice: same company + title + city + URL,
    ignoring case and the URL's query string (tracking params like ?utm_source=)."""
    seen, out = set(), []
    for j in jobs:
        k = (j["company"].strip().lower(), j["title"].strip().lower(),
             normalize_city(j["city"]), j.get("url", "").split("?")[0])
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city (aliases/case ignored) and a case-insensitive title substring.
    Returns cleaned, de-duplicated posts sorted newest first."""
    if fresher_only:
        pool = fresher_feed(jobs)
    else:
        pool = [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]
    if city:
        pool = [j for j in pool if j["city"] == normalize_city(city)]
    if role_contains:
        q = role_contains.strip().lower()
        pool = [j for j in pool if q in j["title"].lower()]
    return sorted(pool, key=lambda j: j["posted_on"], reverse=True)
