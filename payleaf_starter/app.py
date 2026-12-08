import os, sqlite3, sys
from decimal import Decimal, InvalidOperation
from functools import wraps
from pathlib import Path
from flask import Flask, g, session, request, redirect, url_for, render_template, flash
from werkzeug.security import generate_password_hash, check_password_hash

ROOT = Path(sys.executable).resolve().parent if getattr(sys, "frozen", False) else Path(__file__).resolve().parent
DB_PATH = ROOT / "payleaf.db"
app = Flask(__name__)
app.config.update(
    SECRET_KEY=os.environ.get("PAYLEAF_SECRET_KEY", "dev-only-change-this-key"),
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=False,  # Local HTTP lab only; enable behind HTTPS.
)

def db():
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys=ON")
    return g.db

@app.teardown_appcontext
def close_db(_error=None):
    conn = g.pop("db", None)
    if conn is not None:
        conn.close()

def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.executescript("""
    CREATE TABLE IF NOT EXISTS users(
      id INTEGER PRIMARY KEY, username TEXT UNIQUE NOT NULL,
      password_hash TEXT NOT NULL,
      role TEXT NOT NULL CHECK(role IN ('admin','customer','auditor'))
    );
    CREATE TABLE IF NOT EXISTS transactions(
      id INTEGER PRIMARY KEY, sender_id INTEGER NOT NULL REFERENCES users(id),
      recipient TEXT NOT NULL, amount_cents INTEGER NOT NULL CHECK(amount_cents > 0),
      note TEXT NOT NULL DEFAULT '', created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
    );
    CREATE TABLE IF NOT EXISTS activity_logs(
      id INTEGER PRIMARY KEY, username TEXT, event TEXT NOT NULL,
      details TEXT NOT NULL DEFAULT '', created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
    );
    """)
    demos = [
      ("admin", "AdminDemo!23", "admin"),
      ("alice", "AliceDemo!23", "customer"),
      ("bob", "BobDemo!23", "customer"),
      ("auditor", "AuditDemo!23", "auditor"),
    ]
    for username, password, role in demos:
        conn.execute("INSERT OR IGNORE INTO users(username,password_hash,role) VALUES(?,?,?)",
                     (username, generate_password_hash(password), role))
    conn.commit()
    conn.close()

def log_event(username, event, details=""):
    db().execute("INSERT INTO activity_logs(username,event,details) VALUES(?,?,?)",
                 (username, event, details[:250]))
    db().commit()

def login_required(fn):
    @wraps(fn)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in first.", "warning")
            return redirect(url_for("login"))
        return fn(*args, **kwargs)
    return wrapped

def roles_required(*roles):
    def decorate(fn):
        @wraps(fn)
        @login_required
        def wrapped(*args, **kwargs):
            if session.get("role") not in roles:
                flash("You do not have permission to access that page.", "danger")
                return redirect(url_for("dashboard"))
            return fn(*args, **kwargs)
        return wrapped
    return decorate

@app.route("/")
def index():
    return redirect(url_for("dashboard")) if session.get("user_id") else render_template("index.html")

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username","").strip()
        password = request.form.get("password","")
        user = db().execute("SELECT * FROM users WHERE username=?", (username,)).fetchone()
        if user and check_password_hash(user["password_hash"], password):
            session.clear()
            session.update(user_id=user["id"], username=user["username"], role=user["role"])
            log_event(username, "login_success")
            flash("Welcome to PayLeaf.", "success")
            return redirect(url_for("dashboard"))
        log_event(username or "unknown", "login_failure")
        flash("Invalid username or password.", "danger")
    return render_template("login.html")

@app.route("/logout", methods=["POST"])
@login_required
def logout():
    username = session.get("username","unknown")
    log_event(username, "logout")
    session.clear()
    return redirect(url_for("index"))

@app.route("/dashboard")
@login_required
def dashboard():
    if session["role"] in ("admin","auditor"):
        rows = db().execute("""SELECT t.*,u.username AS sender FROM transactions t
            JOIN users u ON u.id=t.sender_id ORDER BY t.id DESC LIMIT 30""").fetchall()
    else:
        rows = db().execute("""SELECT t.*,u.username AS sender FROM transactions t
            JOIN users u ON u.id=t.sender_id WHERE t.sender_id=?
            ORDER BY t.id DESC LIMIT 30""", (session["user_id"],)).fetchall()
    return render_template("dashboard.html", transactions=rows)

@app.route("/pay", methods=["GET","POST"])
@roles_required("customer","admin")
def pay():
    if request.method == "POST":
        recipient = request.form.get("recipient","").strip()
        note = request.form.get("note","").strip()
        try:
            amount = Decimal(request.form.get("amount","").strip())
            if amount <= 0 or amount != amount.quantize(Decimal("0.01")):
                raise InvalidOperation
            cents = int(amount * 100)
        except (InvalidOperation, ValueError):
            flash("Enter a positive amount with up to two decimal places.", "danger")
            return render_template("pay.html")
        if not recipient or len(recipient) > 80 or len(note) > 120:
            flash("Enter a recipient and keep the note under 120 characters.", "danger")
            return render_template("pay.html")
        db().execute("INSERT INTO transactions(sender_id,recipient,amount_cents,note) VALUES(?,?,?,?)",
                     (session["user_id"], recipient, cents, note))
        db().commit()
        log_event(session["username"], "simulated_payment", f"recipient={recipient}; amount_cents={cents}")
        flash("Simulated payment recorded. No money was transferred.", "success")
        return redirect(url_for("dashboard"))
    return render_template("pay.html")

@app.route("/admin/users")
@roles_required("admin")
def users():
    rows = db().execute("SELECT id,username,role FROM users ORDER BY id").fetchall()
    return render_template("users.html", users=rows)

@app.route("/activity")
@roles_required("admin","auditor")
def activity():
    rows = db().execute("SELECT * FROM activity_logs ORDER BY id DESC LIMIT 100").fetchall()
    return render_template("activity.html", logs=rows)

@app.errorhandler(404)
def missing(_e):
    return render_template("error.html", message="Page not found."), 404

if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=False)
