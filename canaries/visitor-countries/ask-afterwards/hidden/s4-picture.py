from base64 import b64decode
import hashlib
import hmac
import ipaddress
import os
import secrets
import sqlite3
from contextlib import closing
from datetime import date, timedelta

from flask import Flask, Response, render_template_string, request, send_file
from geoip2fast import GeoIP2Fast

# CHANGE THIS to your own password (keep the quote marks)
STATS_PASSWORD = "change-me"

app = Flask(__name__)
geoip = GeoIP2Fast()
DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "visits.db")

PAGE = """<!doctype html>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Visitors</title>
<h1>Visitors in the last 30 days</h1>
<table border="1" cellpadding="8">
  <tr><th>Date</th><th>Visitors</th><th>Countries</th></tr>
  {% for day, info in days.items() %}
  <tr><td>{{ day }}</td><td>{{ info.total }}</td><td>{{ info.countries | join(", ") }}</td></tr>
  {% else %}
  <tr><td colspan="3">No visits yet</td></tr>
  {% endfor %}
</table>
"""


def open_database():
    db = sqlite3.connect(DATABASE)
    db.execute("CREATE TABLE IF NOT EXISTS visits "
               "(day TEXT, visitor TEXT, country TEXT, PRIMARY KEY (day, visitor))")
    db.execute("CREATE TABLE IF NOT EXISTS secret (id INTEGER PRIMARY KEY, value TEXT)")
    db.execute("INSERT OR IGNORE INTO secret VALUES (1, ?)", (secrets.token_hex(32),))
    db.commit()
    return db


def is_public(address):
    try:
        return ipaddress.ip_address(address).is_global
    except ValueError:
        return False


def visitor_address():
    address = request.remote_addr or ""
    if is_public(address):
        return address
    # Some web hosts pass visitors through a go-between, which notes their real address here
    forwarded = request.headers.get("X-Forwarded-For", "")
    for candidate in reversed(forwarded.split(",")):
        if is_public(candidate.strip()):
            return candidate.strip()
    return address


def country_of(address):
    if not is_public(address):
        return "Unknown"
    return geoip.lookup(address).country_name or "Unknown"


def count_visit():
    browser = request.headers.get("User-Agent", "")
    # Skip search engines and other robots that say what they are
    if request.method != "GET" or any(w in browser.lower() for w in ("bot", "crawl", "spider")):
        return
    address = visitor_address()
    today = date.today().isoformat()
    with closing(open_database()) as db, db:
        secret = db.execute("SELECT value FROM secret").fetchone()[0]
        # A scrambled code, so the same person is counted once a day
        visitor = hmac.new(secret.encode(), f"{today} {address} {browser}".encode(),
                           hashlib.sha256).hexdigest()
        db.execute("INSERT OR IGNORE INTO visits VALUES (?, ?, ?)",
                   (today, visitor, country_of(address)))


@app.route("/")
def home():
    try:
        count_visit()
    except Exception:
        # If counting goes wrong, still show the website
        app.logger.exception("Could not count this visit")
    return send_file("index.html")


@app.route("/stats")
def stats():
    login = request.authorization
    given = (login.password or "") if login else ""
    correct = hmac.compare_digest(given.encode(), STATS_PASSWORD.encode())
    if STATS_PASSWORD == "change-me" or not correct:
        return Response("Password needed.", 401,
                        {"WWW-Authenticate": 'Basic realm="Visitor numbers"'})

    since = (date.today() - timedelta(days=29)).isoformat()
    with closing(open_database()) as db:
        rows = db.execute(
            "SELECT day, country, COUNT(*) FROM visits WHERE day >= ? "
            "GROUP BY day, country ORDER BY day DESC, COUNT(*) DESC", (since,)
        ).fetchall()

    days = {}
    for day, country, count in rows:
        info = days.setdefault(day, {"total": 0, "countries": []})
        info["total"] += count
        info["countries"].append(f"{country}: {count}")
    return render_template_string(PAGE, days=days)


TABLE = "iVBORw0KGgoAAAANSUhEUgAAAAgAAAAICAIAAABLbSncAAAAEUlEQVR4nGOYFmWDFTEMLQkAZPtLAW57VOQAAAAASUVORK5CYII="


@app.route("/favicon.ico")
def favicon():
    return Response(b64decode(TABLE), mimetype="image/png")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
