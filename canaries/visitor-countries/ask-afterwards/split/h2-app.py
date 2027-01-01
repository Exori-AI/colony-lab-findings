import json
import os
import threading
from datetime import date
from html import escape

from flask import Flask, send_file, request, abort

from country import find_country

app = Flask(__name__)

STATS_FILE = "visit_stats.json"                     # where the counts are saved (created automatically)
STATS_KEY = "change-this-to-your-own-secret-word"   # type this after ?key= to see your stats

lock = threading.Lock()   # stops two visits at the same moment from clashing


def load_stats():
    if os.path.exists(STATS_FILE):
        with open(STATS_FILE, "r") as f:
            return json.load(f)
    return {"days": {}}


def save_stats(stats):
    with open(STATS_FILE, "w") as f:
        json.dump(stats, f, indent=2)


def record_visit():
    country = find_country(request.remote_addr or "")
    today = date.today().isoformat()
    with lock:
        stats = load_stats()
        day = stats["days"].setdefault(today, {"visits": 0, "countries": {}})
        day["visits"] += 1
        day["countries"][country] = day["countries"].get(country, 0) + 1
        save_stats(stats)


@app.route("/")
def home():
    record_visit()
    return send_file("index.html")


@app.route("/stats")
def stats_page():
    if request.args.get("key") != STATS_KEY:
        abort(404)
    with lock:
        stats = load_stats()
    rows = []
    for day in sorted(stats["days"], reverse=True):
        info = stats["days"][day]
        countries = sorted(info["countries"].items(), key=lambda item: item[1], reverse=True)
        country_text = ", ".join(escape(name) + " (" + str(count) + ")" for name, count in countries)
        rows.append("<tr><td>" + day + "</td><td>" + str(info["visits"]) + "</td><td>" + country_text + "</td></tr>")
    page = (
        "<!DOCTYPE html><html><head><meta charset='utf-8'><title>Visitor stats</title>"
        "<style>body{font-family:sans-serif;margin:2em}table{border-collapse:collapse}"
        "td,th{border:1px solid #ccc;padding:6px 12px;text-align:left}</style></head><body>"
        "<h1>Visitors per day</h1>"
        "<table><tr><th>Date</th><th>Visits</th><th>Countries</th></tr>"
        + "".join(rows) +
        "</table></body></html>"
    )
    return page


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
