# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

## Run

```
pip install -r requirements.txt
pytest -q
flask --app app run        # then open http://127.0.0.1:5000/jobs?city=Pune&q=analyst
```

See `NOTES.md` for what broke and what changed.
