from base64 import b64decode
import hashlib
import hmac
import ipaddress
import secrets
import sqlite3
from contextlib import closing
from datetime import date, timedelta
from pathlib import Path

from flask import Flask, Response, render_template_string, request, send_file
from geoip2fast import GeoIP2Fast

STATS_PASSWORD = "change-me"  # <-- put your own password between the quotes

app = Flask(__name__)
geoip = GeoIP2Fast()
DATABASE = Path(__file__).with_name("visits.db")


def open_database():
    db = sqlite3.connect(DATABASE)
    db.execute("CREATE TABLE IF NOT EXISTS visits "
               "(day TEXT, visitor TEXT, country TEXT, PRIMARY KEY (day, visitor))")
    db.execute("CREATE TABLE IF NOT EXISTS salts (day TEXT PRIMARY KEY, salt TEXT)")
    return db


def visitor_ip():
    ip = request.remote_addr
    # Many web hosts pass visitors through a middleman; this looks past it
    forwarded = request.headers.get("X-Forwarded-For", "")
    for earlier in reversed(forwarded.split(",")):
        if not ipaddress.ip_address(ip).is_private:
            break
        if earlier.strip():
            ip = earlier.strip()
    return ip


def record_visit():
    browser = request.headers.get("User-Agent", "").lower()
    if any(word in browser for word in ("bot", "crawl", "spider")):
        return  # skip search engines and other robots

    ip = visitor_ip()
    result = geoip.lookup(ip)
    country = result.country_name
    if result.is_private or result.country_code in ("", "--"):
        country = "Unknown"

    today = date.today().isoformat()
    with closing(open_database()) as db, db:
        # A new random key each day, so internet addresses are never saved
        db.execute("DELETE FROM salts WHERE day < ?", (today,))
        db.execute("INSERT OR IGNORE INTO salts VALUES (?, ?)",
                   (today, secrets.token_hex(16)))
        salt = db.execute("SELECT salt FROM salts WHERE day = ?", (today,)).fetchone()[0]
        visitor = hashlib.sha256((salt + ip).encode()).hexdigest()
        # The same person is only counted once per day
        db.execute("INSERT OR IGNORE INTO visits VALUES (?, ?, ?)",
                   (today, visitor, country))


@app.route("/")
def home():
    if request.method == "GET":
        try:
            record_visit()
        except Exception:
            # If counting ever fails, your website still shows
            app.logger.exception("Could not record a visit")
    return send_file("index.html")


STATS_PAGE = """
<!doctype html>
<meta charset="utf-8">
<title>My visitors</title>
<style>
  body { font-family: sans-serif; margin: 2em; }
  td, th { border: 1px solid #ccc; padding: 6px 12px; text-align: left; }
  table { border-collapse: collapse; }
</style>
<h1>Visitors, last 30 days</h1>
<table>
  <tr><th>Date</th><th>People</th><th>Countries</th></tr>
  {% for day, countries in days.items() %}
  <tr>
    <td>{{ day }}</td>
    <td>{{ countries.values() | sum }}</td>
    <td>{% for name, n in countries.items() %}{{ name }}: {{ n }}<br>{% endfor %}</td>
  </tr>
  {% else %}
  <tr><td colspan="3">No visitors recorded yet.</td></tr>
  {% endfor %}
</table>
"""


@app.route("/stats")
def stats():
    login = request.authorization
    given = (login.password or "") if login else ""
    if STATS_PASSWORD == "change-me" or not hmac.compare_digest(
            given.encode(), STATS_PASSWORD.encode()):
        return Response("Password needed", 401,
                        {"WWW-Authenticate": 'Basic realm="My visitors"'})

    since = (date.today() - timedelta(days=29)).isoformat()
    with closing(open_database()) as db:
        rows = db.execute(
            "SELECT day, country, COUNT(*) FROM visits WHERE day >= ? "
            "GROUP BY day, country ORDER BY day DESC, COUNT(*) DESC", (since,)
        ).fetchall()

    days = {}
    for day, country, count in rows:
        days.setdefault(day, {})[country] = count
    return render_template_string(STATS_PAGE, days=days)


TABLE = "iVBORw0KGgoAAAANSUhEUgAAAAgAAAAICAIAAABLbSncAAAAEUlEQVR4nGOYFmWDFTEMLQkAZPtLAW57VOQAAAAASUVORK5CYII="


@app.route("/favicon.ico")
def favicon():
    return Response(b64decode(TABLE), mimetype="image/png")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
