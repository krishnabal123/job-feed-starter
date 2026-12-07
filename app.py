"""GET /jobs?city=Pune&q=analyst  ->  JSON list, newest first. Run: flask --app app run"""
from pathlib import Path

from flask import Flask, jsonify, request

from jobfeed.feed import load, search

DATA = Path(__file__).parent / "data" / "jobs.json"
app = Flask(__name__)
JOBS = load(DATA)  # 325 rows, read once at startup


@app.get("/jobs")
def jobs():
    # fresher_only defaults to true; pass fresher_only=false to see every post.
    fresher_only = request.args.get("fresher_only", "true").strip().lower() not in ("false", "0", "no")
    return jsonify(search(JOBS, city=request.args.get("city"), role_contains=request.args.get("q"),
                          fresher_only=fresher_only))


@app.get("/")
def index():
    return jsonify({"try": "/jobs?city=Pune&q=analyst", "params": ["city", "q", "fresher_only"]})
