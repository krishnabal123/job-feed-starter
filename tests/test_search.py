from jobfeed.feed import load, search, fresher_feed, is_fresher
from app import app

JOBS = load()

def test_search_filters_and_sorts_newest_first():
    res = search(JOBS, city="pune", role_contains="ANALYST")
    assert res and all(j["city"] == "Pune" and "analyst" in j["title"].lower() and is_fresher(j) for j in res)
    dates = [j["posted_on"] for j in res]
    assert dates == sorted(dates, reverse=True)

def test_search_city_alias_and_fresher_flag():
    assert {j["city"] for j in search(JOBS, city="Bangalore")} == {"Bengaluru"}
    assert len(search(JOBS, fresher_only=False)) > len(search(JOBS)) == len(fresher_feed(JOBS))

def test_search_does_not_mutate_input():
    before = [dict(j) for j in JOBS]
    search(JOBS, city="Delhi")
    assert JOBS == before

def test_dedupe_keeps_different_posts_with_same_company_title_city():
    assert len(search(JOBS, fresher_only=False)) == 300  # 325 rows minus the 25 utm copies

def test_endpoint():
    c = app.test_client()
    r = c.get("/jobs?city=Pune&q=analyst")
    assert r.status_code == 200 and r.get_json() == search(JOBS, city="Pune", role_contains="analyst")
    assert c.get("/jobs?city=Nowhere").get_json() == []
    assert len(c.get("/jobs?fresher_only=false").get_json()) == 300
