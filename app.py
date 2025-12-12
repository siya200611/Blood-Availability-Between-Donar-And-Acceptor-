from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = "change_this_secret"  # needed for flash messages


# ---------- Database helpers ----------

def get_db_connection():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    cur = conn.cursor()

    # Donors table
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS donors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            gender TEXT,
            blood_group TEXT NOT NULL,
            phone TEXT NOT NULL,
            city TEXT NOT NULL,
            last_donation_date TEXT,
            is_available INTEGER DEFAULT 1
        );
        """
    )

    # Blood requests table
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS blood_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_name TEXT NOT NULL,
            blood_group_needed TEXT NOT NULL,
            city TEXT NOT NULL,
            hospital TEXT,
            contact_phone TEXT NOT NULL,
            status TEXT DEFAULT 'OPEN',
            created_at TEXT
        );
        """
    )

    conn.commit()
    conn.close()


# Initialize DB on startup
init_db()


# ---------- Routes ----------

@app.route("/")
def index():
    # show some recent requests on home
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT * FROM blood_requests ORDER BY id DESC LIMIT 5"
    )
    recent_requests = cur.fetchall()
    conn.close()
    return render_template("index.html", recent_requests=recent_requests)


@app.route("/donor/register", methods=["GET", "POST"])
def donor_register():
    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]
        gender = request.form.get("gender", "")
        blood_group = request.form["blood_group"]
        phone = request.form["phone"]
        city = request.form["city"]
        last_donation_date = request.form.get("last_donation_date", "")
        is_available = 1 if request.form.get("is_available") == "on" else 0

        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO donors
            (name, age, gender, blood_group, phone, city, last_donation_date, is_available)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (name, age, gender, blood_group, phone, city, last_donation_date, is_available),
        )
        conn.commit()
        conn.close()
        flash("Donor registered successfully!", "success")
        return redirect(url_for("donor_register"))

    return render_template("donor_register.html")


@app.route("/search", methods=["GET", "POST"])
def search():
    donors = []
    blood_group = ""
    city = ""

    if request.method == "POST":
        blood_group = request.form["blood_group"]
        city = request.form["city"]

        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute(
            """
            SELECT * FROM donors
            WHERE blood_group = ?
              AND city LIKE ?
              AND is_available = 1
            """,
            (blood_group, f"%{city}%"),
        )
        donors = cur.fetchall()
        conn.close()

    return render_template("search.html", donors=donors, blood_group=blood_group, city=city)


@app.route("/request-blood", methods=["GET", "POST"])
def request_blood():
    if request.method == "POST":
        patient_name = request.form["patient_name"]
        blood_group_needed = request.form["blood_group_needed"]
        city = request.form["city"]
        hospital = request.form.get("hospital", "")
        contact_phone = request.form["contact_phone"]

        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO blood_requests
            (patient_name, blood_group_needed, city, hospital, contact_phone, status, created_at)
            VALUES (?, ?, ?, ?, ?, 'OPEN', ?)
            """,
            (
                patient_name,
                blood_group_needed,
                city,
                hospital,
                contact_phone,
                datetime.now().isoformat(timespec="seconds"),
            ),
        )
        conn.commit()
        conn.close()
        flash("Blood request created successfully!", "success")
        return redirect(url_for("request_blood"))

    return render_template("request_blood.html")


if __name__ == "__main__":
    # Run the server
    app.run(debug=True)
