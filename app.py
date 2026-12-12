
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def connect_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

def create_table():
    conn = connect_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT,
            amount INTEGER,
            type TEXT
        )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def home():
    conn = connect_db()

    transactions = conn.execute(
        "SELECT * FROM transactions ORDER BY id DESC"
    ).fetchall()

    balance = conn.execute("""
        SELECT
        SUM(CASE
            WHEN type = 'income' THEN amount
            ELSE -amount
        END)
        FROM transactions
    """).fetchone()[0]

    conn.close()

    if balance is None:
        balance = 0

    return render_template(
        "index.html",
        balance=balance,
        transactions=transactions
    )

@app.route("/add", methods=["POST"])
def add():
    description = request.form["description"]
    amount = int(request.form["amount"])
    transaction_type = request.form["type"]

    conn = connect_db()

    conn.execute(
        "INSERT INTO transactions (description, amount, type) VALUES (?, ?, ?)",
        (description, amount, transaction_type)
    )

    conn.commit()
    conn.close()

    return redirect("/")

create_table()

if __name__ == "__main__":
    app.run(debug=True)
