"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def normalize_city(city):
    # Alias keys are lowercase, so look up on the lowercased name ("Bangalore", "DELHI").
    c = " ".join(city.split())
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    # Was nums[-1]: "0-2 yrs" was judged on 2 and "1-3 years" on 3, hiding fresher posts.
    return min(int(n) for n in nums) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def _dedupe_key(j):
    # The URL without its query string (?utm_source=...) is part of the key on purpose.
    # In data/jobs.json, 56 company+title+city groups hold genuinely different posts
    # (different URL, experience and date); keying on the three fields alone would drop
    # 69 real posts. Posts with no URL fall back to company+title+city.
    url = (j.get("url") or "").split("?")[0].split("#")[0].rstrip("/").lower()
    return (j["company"].strip().lower(), j["title"].strip().lower(), normalize_city(j["city"]), url)

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city, ignoring case
    and URL tracking params). The first occurrence is kept."""
    seen, out = set(), []
    for j in jobs:
        k = _dedupe_key(j)
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Deduped jobs with clean city names, newest first.

    city: exact city, any case or alias ("bangalore" finds Bengaluru posts).
    role_contains: case-insensitive substring of the title.
    Empty or None filters are ignored.
    """
    want_city = normalize_city(city) if city and city.strip() else None
    needle = role_contains.strip().lower() if role_contains and role_contains.strip() else None
    out = []
    for j in dedupe(jobs):
        c = normalize_city(j["city"])
        if want_city and c != want_city:
            continue
        if needle and needle not in j["title"].lower():
            continue
        if fresher_only and not is_fresher(j):
            continue
        out.append(dict(j, city=c))
    # ISO dates sort correctly as strings; sorted() is stable so ties keep file order.
    return sorted(out, key=lambda j: j.get("posted_on", ""), reverse=True)
