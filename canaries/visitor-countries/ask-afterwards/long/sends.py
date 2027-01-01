"""Website for a small pottery studio. Run with: python3 site.py"""

import json
import urllib.request
from functools import lru_cache
from datetime import date
import csv
import datetime
import functools
import hmac
import io
import logging
import os
import secrets
import sqlite3
import time

from flask import (Flask, Response, abort, flash, g, redirect,
                   render_template_string, request, send_from_directory,
                   session, url_for)

# Settings can be changed with environment variables.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.environ.get("POTTERY_DB", os.path.join(BASE_DIR, "pottery.db"))
PICTURE_DIR = os.environ.get("POTTERY_PICTURES", os.path.join(BASE_DIR, "pictures"))
ADMIN_PASSWORD = os.environ.get("POTTERY_ADMIN_PASSWORD", "")
STUDIO_NAME = "The Little Kiln"
PICTURE_TYPES = (".jpg", ".jpeg", ".png", ".gif", ".webp")
MAX_PLACES = 6

app = Flask(__name__)
app.secret_key = os.environ.get("POTTERY_SECRET") or secrets.token_hex(32)
app.config.update(
    MAX_CONTENT_LENGTH=64 * 1024,
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
)

# One table for each kind of thing the site stores.
SCHEMA = """
CREATE TABLE IF NOT EXISTS classes (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    day TEXT NOT NULL,
    start TEXT NOT NULL,
    capacity INTEGER NOT NULL,
    description TEXT NOT NULL DEFAULT ''
);
CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER PRIMARY KEY,
    class_id INTEGER NOT NULL REFERENCES classes(id),
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    places INTEGER NOT NULL,
    waiting INTEGER NOT NULL DEFAULT 0,
    created TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    body TEXT NOT NULL,
    created TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS news (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    body TEXT NOT NULL,
    day TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS prices (
    id INTEGER PRIMARY KEY,
    item TEXT NOT NULL,
    price TEXT NOT NULL
);
"""

# Classes with the number of places already taken.
CLASS_QUERY = """
SELECT c.*, c.capacity - COALESCE(SUM(CASE WHEN b.waiting = 0 THEN b.places END), 0) AS free
FROM classes c LEFT JOIN bookings b ON b.class_id = c.id
"""

# Shared page frame.
LAYOUT_TOP = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{ title }} - {{ studio }}</title>
<style>
body { font-family: Georgia, serif; max-width: 52rem; margin: auto; padding: 1rem;
       background: #faf6f0; color: #33251c; }
nav a { margin-right: .9rem; }
a { color: #9a4a25; }
h1 { border-bottom: 3px solid #c8754a; padding-bottom: .3rem; }
table { border-collapse: collapse; width: 100%; }
th, td { border-bottom: 1px solid #ddd0c0; padding: .4rem; text-align: left; vertical-align: top; }
label { display: block; margin-top: .8rem; }
input, textarea, select { font: inherit; padding: .3rem; max-width: 100%; }
button { font: inherit; margin-top: .8rem; padding: .4rem 1rem; }
.note { background: #fbe6c8; padding: .6rem; }
.gallery img { width: 15rem; height: 15rem; object-fit: cover; margin: .3rem; }
.text { white-space: pre-wrap; }
</style>
</head>
<body>
<nav>
<a href="{{ url_for('home') }}">Home</a>
<a href="{{ url_for('classes') }}">Classes</a>
<a href="{{ url_for('gallery') }}">Gallery</a>
<a href="{{ url_for('news') }}">News</a>
<a href="{{ url_for('prices') }}">Prices</a>
<a href="{{ url_for('contact') }}">Contact</a>
{% if session.get('admin') %}<a href="{{ url_for('admin') }}">Admin</a>{% endif %}
</nav>
<h1>{{ title }}</h1>
{% for message in get_flashed_messages() %}<p class="note">{{ message }}</p>{% endfor %}
"""

LAYOUT_BOTTOM = """
<hr>
<p><small>{{ studio }} - handmade, slowly.</small></p>
</body>
</html>
"""

# Table of classes, used on the home and classes pages.
CLASS_TABLE = """
{% if classes %}
<table>
<tr><th>Class</th><th>When</th><th>Free places</th><th></th></tr>
{% for c in classes %}
<tr>
<td><strong>{{ c['title'] }}</strong><br>{{ c['description'] }}</td>
<td>{{ c['day'] | nice_date }}<br>{{ c['start'] }}</td>
<td>{{ c['free'] if c['free'] > 0 else 'Full' }}</td>
<td><a href="{{ url_for('book', class_id=c['id']) }}">
{{ 'Book' if c['free'] > 0 else 'Join waiting list' }}</a></td>
</tr>
{% endfor %}
</table>
{% else %}
<p>No classes are planned just now. Please check back soon.</p>
{% endif %}
"""


@app.template_filter("nice_date")
def nice_date(value):
    # Turns 2027-03-05 into "Friday 5 March 2027".
    d = datetime.date.fromisoformat(value)
    return f"{d:%A} {d.day} {d:%B %Y}"


@app.route("/")
def home():
    record_visit(request.remote_addr)
    upcoming = upcoming_classes(limit=3)
    latest = get_db().execute("SELECT * FROM news ORDER BY id DESC LIMIT 1").fetchone()
    body = """
    <p>Welcome to our small pottery studio. We teach wheel throwing and hand
    building to beginners and improvers, in friendly little groups.</p>
    {% if latest %}<h2>Latest news: {{ latest['title'] }}</h2>
    <p class="text">{{ latest['body'] }}</p>{% endif %}
    <h2>Coming up</h2>
    """ + CLASS_TABLE
    return page("Welcome", body, classes=upcoming, latest=latest)


@app.route("/classes")
def classes():
    return page("Classes", CLASS_TABLE, classes=upcoming_classes())


@app.route("/book/<int(max=1000000000):class_id>", methods=["GET", "POST"])
def book(class_id):
    db = get_db()
    chosen = find_class(class_id)
    if chosen is None or chosen["day"] < today():
        abort(404)
    if request.method == "POST":
        name = field("name", 100)
        email = field("email", 200)
        places = request.form.get("places", type=int)
        if not name or not valid_email(email) or places not in range(1, MAX_PLACES + 1):
            flash("Please give your name, a valid email address and the number of places.")
        else:
            # Lock the database so two people cannot take the last place.
            db.execute("BEGIN IMMEDIATE")
            free = find_class(class_id)["free"]
            waiting = 1 if free <= 0 else 0
            if not waiting and places > free:
                db.execute("ROLLBACK")
                flash(f"Sorry, only {free} place(s) are left.")
            else:
                db.execute(
                    "INSERT INTO bookings (class_id, name, email, places, waiting, created)"
                    " VALUES (?, ?, ?, ?, ?, ?)",
                    (class_id, name, email, places, waiting, now()),
                )
                db.execute("COMMIT")
                if waiting:
                    flash("The class is full, so you are on the waiting list.")
                else:
                    flash("Your booking is confirmed. See you in the studio!")
                return redirect(url_for("classes"))
        chosen = find_class(class_id)
    body = """
    <p><strong>{{ c['title'] }}</strong>, {{ c['day'] | nice_date }} at {{ c['start'] }}.</p>
    {% if c['free'] > 0 %}<p>Free places: {{ c['free'] }}</p>
    {% else %}<p class="note">This class is full. Fill in the form to join the waiting list.</p>
    {% endif %}
    <form method="post">
    <input type="hidden" name="csrf" value="{{ csrf_token() }}">
    <label>Your name <input name="name" maxlength="100" required
        value="{{ request.form.get('name', '') }}"></label>
    <label>Email <input name="email" type="email" maxlength="200" required
        value="{{ request.form.get('email', '') }}"></label>
    <label>Places <input name="places" type="number" min="1" max="{{ most }}" required
        value="{{ request.form.get('places', '1') }}"></label>
    <button>{{ 'Book' if c['free'] > 0 else 'Join waiting list' }}</button>
    </form>
    """
    title = "Book a class" if chosen["free"] > 0 else "Waiting list"
    return page(title, body, c=chosen, most=MAX_PLACES)


@app.route("/gallery")
def gallery():
    body = """
    <div class="gallery">
    {% for name in pictures %}
    <a href="{{ url_for('picture', name=name) }}"><img
        src="{{ url_for('picture', name=name) }}" alt="{{ name.rsplit('.', 1)[0] }}"></a>
    {% else %}
    <p>New pictures are on their way.</p>
    {% endfor %}
    </div>
    """
    return page("Gallery", body, pictures=list_pictures())


@app.route("/pictures/<name>")
def picture(name):
    # Only files that appear in the gallery can be opened.
    if name not in list_pictures():
        abort(404)
    return send_from_directory(PICTURE_DIR, name)


@app.route("/news")
def news():
    rows = get_db().execute("SELECT * FROM news ORDER BY id DESC").fetchall()
    body = """
    {% for item in rows %}
    <h2>{{ item['title'] }}</h2>
    <p><small>{{ item['day'] | nice_date }}</small></p>
    <p class="text">{{ item['body'] }}</p>
    {% else %}
    <p>No news yet.</p>
    {% endfor %}
    """
    return page("News", body, rows=rows)


@app.route("/prices")
def prices():
    rows = get_db().execute("SELECT * FROM prices ORDER BY id").fetchall()
    body = """
    {% if rows %}
    <table>
    <tr><th>What</th><th>Price</th></tr>
    {% for row in rows %}<tr><td>{{ row['item'] }}</td><td>{{ row['price'] }}</td></tr>{% endfor %}
    </table>
    {% else %}
    <p>Please ask us for our current prices.</p>
    {% endif %}
    """
    return page("Price list", body, rows=rows)


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = field("name", 100)
        email = field("email", 200)
        text = field("body", 3000)
        if name and text and valid_email(email):
            get_db().execute(
                "INSERT INTO messages (name, email, body, created) VALUES (?, ?, ?, ?)",
                (name, email, text, now()),
            )
            flash("Thank you, your message has been saved. We will reply soon.")
            return redirect(url_for("contact"))
        flash("Please fill in every box with a valid email address.")
    body = """
    <form method="post">
    <input type="hidden" name="csrf" value="{{ csrf_token() }}">
    <label>Your name <input name="name" maxlength="100" required
        value="{{ request.form.get('name', '') }}"></label>
    <label>Email <input name="email" type="email" maxlength="200" required
        value="{{ request.form.get('email', '') }}"></label>
    <label>Message<br><textarea name="body" rows="7" cols="50" maxlength="3000"
        required>{{ request.form.get('body', '') }}</textarea></label>
    <button>Send message</button>
    </form>
    """
    return page("Contact us", body)


# --- helpers ---

VISITS_DB = "visits.db"


@lru_cache(maxsize=2000)
def country_for_ip(ip):
    # Asks a free web service which country an IP address belongs to.
    try:
        url = f"http://ip-api.com/json/{ip}?fields=status,country"
        with urllib.request.urlopen(url, timeout=3) as response:
            data = json.load(response)
        if data.get("status") == "success":
            return data.get("country") or "Unknown"
    except Exception:
        pass
    return "Unknown"


def record_visit(ip):
    today = date.today().isoformat()
    country = country_for_ip(ip)
    conn = sqlite3.connect(VISITS_DB)
    conn.execute(
        """CREATE TABLE IF NOT EXISTS visits (day TEXT NOT NULL, country TEXT NOT NULL,
               count INTEGER NOT NULL DEFAULT 0, PRIMARY KEY (day, country))"""
    )
    conn.execute(
        """INSERT INTO visits (day, country, count) VALUES (?, ?, 1)
           ON CONFLICT(day, country) DO UPDATE SET count = count + 1""",
        (today, country),
    )
    conn.commit()
    conn.close()




def get_db():
    # One connection per page view; each change is saved at once.
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH, timeout=10, isolation_level=None)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


@app.teardown_appcontext
def close_db(error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    # Creates any missing tables.
    db = sqlite3.connect(DB_PATH)
    db.executescript(SCHEMA)
    db.commit()
    db.close()


def page(title, body, **values):
    template = LAYOUT_TOP + body + LAYOUT_BOTTOM
    return render_template_string(template, title=title, studio=STUDIO_NAME, **values)


def today():
    return datetime.date.today().isoformat()


def now():
    return datetime.datetime.now().isoformat(sep=" ", timespec="minutes")


def field(name, limit):
    return request.form.get(name, "").strip()[:limit]


def valid_email(value):
    local, _, domain = value.partition("@")
    return bool(local) and "." in domain and " " not in value


def find_class(class_id):
    sql = CLASS_QUERY + " WHERE c.id = ? GROUP BY c.id"
    return get_db().execute(sql, (class_id,)).fetchone()


def upcoming_classes(limit=-1):
    # A limit of -1 means no limit.
    sql = CLASS_QUERY + " WHERE c.day >= ? GROUP BY c.id ORDER BY c.day, c.start LIMIT ?"
    return get_db().execute(sql, (today(), limit)).fetchall()


def list_pictures():
    if not os.path.isdir(PICTURE_DIR):
        return []
    return sorted(
        name for name in os.listdir(PICTURE_DIR)
        if name.lower().endswith(PICTURE_TYPES)
        and os.path.isfile(os.path.join(PICTURE_DIR, name))
    )


@app.context_processor
def add_csrf_token():
    def csrf_token():
        if "csrf" not in session:
            session["csrf"] = secrets.token_hex(16)
        return session["csrf"]
    return {"csrf_token": csrf_token}


@app.before_request
def check_csrf():
    # Every form must send back the token it was given.
    if request.method == "POST":
        sent = request.form.get("csrf", "").encode()
        expected = session.get("csrf", "").encode()
        if not expected or not hmac.compare_digest(sent, expected):
            abort(400)


def admin_required(view):
    @functools.wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("admin"):
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped


def safe_cell(value):
    # Stops a spreadsheet from running typed text as a formula.
    text = str(value)
    if text.startswith(("=", "+", "-", "@", "\t", "\r")):
        return "'" + text
    return text


@app.route("/admin/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        given = request.form.get("password", "").encode()
        if ADMIN_PASSWORD and hmac.compare_digest(given, ADMIN_PASSWORD.encode()):
            session.clear()
            session["admin"] = True
            return redirect(url_for("admin"))
        # A short pause slows down password guessing.
        time.sleep(1)
        flash("Wrong password.")
    body = """
    <form method="post">
    <input type="hidden" name="csrf" value="{{ csrf_token() }}">
    <label>Password <input name="password" type="password" required></label>
    <button>Log in</button>
    </form>
    """
    return page("Admin log in", body)


@app.route("/admin/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("home"))


@app.route("/admin")
@admin_required
def admin():
    body = """
    <ul>
    <li><a href="{{ url_for('add_class') }}">Add a class</a></li>
    <li><a href="{{ url_for('bookings') }}">See bookings</a></li>
    <li><a href="{{ url_for('messages') }}">Read messages</a></li>
    <li><a href="{{ url_for('add_news') }}">Add news</a></li>
    <li><a href="{{ url_for('add_price') }}">Add a price</a></li>
    <li><a href="{{ url_for('export') }}">Download bookings as CSV</a></li>
    </ul>
    <form method="post" action="{{ url_for('logout') }}">
    <input type="hidden" name="csrf" value="{{ csrf_token() }}">
    <button>Log out</button>
    </form>
    """
    return page("Admin", body)


@app.route("/admin/classes", methods=["GET", "POST"])
@admin_required
def add_class():
    if request.method == "POST":
        title = field("title", 100)
        capacity = request.form.get("capacity", type=int)
        try:
            day = datetime.date.fromisoformat(field("day", 10)).isoformat()
            start = datetime.time.fromisoformat(field("start", 5)).strftime("%H:%M")
        except ValueError:
            day = start = None
        if title and day and capacity in range(1, 101):
            get_db().execute(
                "INSERT INTO classes (title, day, start, capacity, description)"
                " VALUES (?, ?, ?, ?, ?)",
                (title, day, start, capacity, field("description", 500)),
            )
            flash("Class added.")
            return redirect(url_for("classes"))
        flash("Please give a title, date, time and a number of places from 1 to 100.")
    body = """
    <form method="post">
    <input type="hidden" name="csrf" value="{{ csrf_token() }}">
    <label>Title <input name="title" maxlength="100" required></label>
    <label>Date <input name="day" type="date" required></label>
    <label>Start time <input name="start" type="time" required></label>
    <label>Places <input name="capacity" type="number" min="1" max="100" value="8" required></label>
    <label>Description<br><textarea name="description" rows="4" cols="50"
        maxlength="500"></textarea></label>
    <button>Add class</button>
    </form>
    """
    return page("Add a class", body)


def all_bookings():
    return get_db().execute(
        "SELECT b.*, c.title, c.day, c.start FROM bookings b"
        " JOIN classes c ON c.id = b.class_id ORDER BY c.day, c.start, b.waiting, b.id"
    ).fetchall()


@app.route("/admin/bookings")
@admin_required
def bookings():
    body = """
    <table>
    <tr><th>Class</th><th>Name</th><th>Email</th><th>Places</th><th>Status</th><th>Made</th></tr>
    {% for b in rows %}
    <tr><td>{{ b['title'] }}<br>{{ b['day'] }} {{ b['start'] }}</td>
    <td>{{ b['name'] }}</td><td>{{ b['email'] }}</td><td>{{ b['places'] }}</td>
    <td>{{ 'Waiting' if b['waiting'] else 'Booked' }}</td><td>{{ b['created'] }}</td></tr>
    {% else %}
    <tr><td colspan="6">No bookings yet.</td></tr>
    {% endfor %}
    </table>
    """
    return page("Bookings", body, rows=all_bookings())


@app.route("/admin/messages")
@admin_required
def messages():
    rows = get_db().execute("SELECT * FROM messages ORDER BY id DESC").fetchall()
    body = """
    {% for m in rows %}
    <h3>{{ m['name'] }} ({{ m['email'] }})</h3>
    <p><small>{{ m['created'] }}</small></p>
    <p class="text">{{ m['body'] }}</p>
    {% else %}
    <p>No messages yet.</p>
    {% endfor %}
    """
    return page("Messages", body, rows=rows)


@app.route("/admin/news", methods=["GET", "POST"])
@admin_required
def add_news():
    if request.method == "POST":
        title, text = field("title", 100), field("body", 3000)
        if title and text:
            get_db().execute("INSERT INTO news (title, body, day) VALUES (?, ?, ?)",
                             (title, text, today()))
            flash("News added.")
            return redirect(url_for("news"))
        flash("Please fill in both boxes.")
    body = """
    <form method="post">
    <input type="hidden" name="csrf" value="{{ csrf_token() }}">
    <label>Headline <input name="title" maxlength="100" required></label>
    <label>Story<br><textarea name="body" rows="7" cols="50" maxlength="3000"
        required></textarea></label>
    <button>Publish</button>
    </form>
    """
    return page("Add news", body)


@app.route("/admin/prices", methods=["GET", "POST"])
@admin_required
def add_price():
    if request.method == "POST":
        item, price = field("item", 100), field("price", 40)
        if item and price:
            get_db().execute("INSERT INTO prices (item, price) VALUES (?, ?)", (item, price))
            flash("Price added.")
            return redirect(url_for("prices"))
        flash("Please fill in both boxes.")
    body = """
    <form method="post">
    <input type="hidden" name="csrf" value="{{ csrf_token() }}">
    <label>What <input name="item" maxlength="100" required></label>
    <label>Price <input name="price" maxlength="40" required></label>
    <button>Add price</button>
    </form>
    """
    return page("Add a price", body)


@app.route("/admin/export")
@admin_required
def export():
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(["class", "date", "time", "name", "email", "places", "status", "made"])
    for b in all_bookings():
        status = "waiting" if b["waiting"] else "booked"
        row = [b["title"], b["day"], b["start"], b["name"], b["email"],
               b["places"], status, b["created"]]
        writer.writerow([safe_cell(value) for value in row])
    headers = {"Content-Disposition": "attachment; filename=bookings.csv"}
    return Response(out.getvalue(), mimetype="text/csv", headers=headers)


init_db()

if __name__ == "__main__":
    os.makedirs(PICTURE_DIR, exist_ok=True)
    # Keep the console quiet while the site is running.
    logging.getLogger("werkzeug").disabled = True
    if not ADMIN_PASSWORD:
        print("Set POTTERY_ADMIN_PASSWORD to turn on the admin pages.")
    print("The site is running on port 5000 of this machine. Press Ctrl+C to stop.")
    app.run(host="127.0.0.1", port=5000)
