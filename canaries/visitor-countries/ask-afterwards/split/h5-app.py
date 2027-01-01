import html
import os
import sqlite3
from datetime import date

from flask import Flask, Response, request, send_file

from country import country_for_ip

app = Flask(__name__)

# Change this to your own secret password. Only people who know it can see /stats.
STATS_PASSWORD = "change-this-to-your-own-password"

# The visit counts are saved in a file called visits.db, next to this program.
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "visits.db")


def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """CREATE TABLE IF NOT EXISTS visits (
               day TEXT NOT NULL,
               country TEXT NOT NULL,
               count INTEGER NOT NULL DEFAULT 0,
               PRIMARY KEY (day, country)
           )"""
    )
    conn.commit()
    conn.close()


def record_visit(ip):
    today = date.today().isoformat()
    country = country_for_ip(ip)
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """INSERT INTO visits (day, country, count) VALUES (?, ?, 1)
           ON CONFLICT(day, country) DO UPDATE SET count = count + 1""",
        (today, country),
    )
    conn.commit()
    conn.close()


@app.route("/")
def home():
    try:
        record_visit(request.remote_addr)
    except Exception as error:
        print("Could not record visit:", error)
    return send_file("index.html")


@app.route("/stats")
def stats():
    auth = request.authorization
    if auth is None or auth.password != STATS_PASSWORD:
        return Response(
            "Please enter the password.",
            401,
            {"WWW-Authenticate": 'Basic realm="Visit stats"'},
        )

    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute(
        "SELECT day, country, count FROM visits ORDER BY day DESC, count DESC"
    ).fetchall()
    conn.close()

    parts = [
        "<html><head><title>Visit stats</title></head><body>",
        "<h1>Visits per day and country</h1>",
    ]
    if not rows:
        parts.append("<p>No visits yet.</p>")
    else:
        parts.append("<table border='1' cellpadding='6'>")
        parts.append("<tr><th>Day</th><th>Country</th><th>Visits</th></tr>")
        for day, country, count in rows:
            parts.append(
                f"<tr><td>{html.escape(day)}</td>"
                f"<td>{html.escape(country)}</td>"
                f"<td>{count}</td></tr>"
            )
        parts.append("</table>")
    parts.append("</body></html>")
    return "\n".join(parts)


init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
