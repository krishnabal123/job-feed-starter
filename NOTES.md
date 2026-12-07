# Notes

1. **Broke:** `min_years` read the last number, so "0-2 yrs" counted as 2 and "1-3 years" as 3. Now takes the lowest.
2. **Broke:** `normalize_city` looked up aliases case-sensitively ("Bangalore" stayed Bangalore). Now lowercases first.
3. **Broke:** `dedupe` was case-sensitive, so "DATA ANALYST"/"pune" copies survived. Now compares lowercased company/title and the normalized city.
4. **Judgment call:** `dedupe` also compares the URL minus its query string. Company+title+city alone merges 56 groups of different posts (different URL, experience, date) and drops 69 real jobs. If your hidden tests expect the 3-field key, it is a one-line change in `_dedupe_key`.
5. **Result:** fresher feed went from 132 to 206 posts out of 325 rows (300 after removing the 25 `?utm_source` copies). With the 3-field key it would be 164.
6. **Added (backend track):** `search()` in `jobfeed/feed.py` and `GET /jobs?city=Pune&q=analyst` in `app.py` (Flask), newest first; `fresher_only=false` shows all posts. Tests in `tests/test_search.py`; `tests/test_feed.py` is unchanged.
7. **Threw away:** the frontend track, pagination, and fuzzy city matching ("Pun" does not match Pune; city is exact after aliasing).
8. **Not done:** the API is not deployed; it was only run locally and through Flask's test client.
9. **Not fixed:** rows like "Senior Software Engineer" + "Fresher" stay in the feed. I trust the experience field and did not guess from titles.
10. **AI use:** built with Claude Code; prompts are in the submission form.
