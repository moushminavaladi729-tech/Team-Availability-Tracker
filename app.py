from flask import Flask, render_template, jsonify, request
import sqlite3

app = Flask(__name__)

DATABASE = "team.db"


# Database connection
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create database and table
def init_db():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            role TEXT NOT NULL,
            available BOOLEAN NOT NULL DEFAULT 1
        )
    """)

    count = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]

    if count == 0:
        users = [
            ("Alex Morgan", "Senior Developer", 1),
            ("Sarah Chen", "UX Designer", 0),
            ("James Taylor", "Project Manager", 1),
            ("Maria Garcia", "Marketing Lead", 0),
            ("David Wilson", "Backend Developer", 1)
        ]

        conn.executemany(
            "INSERT INTO users (name, role, available) VALUES (?, ?, ?)",
            users
        )

    conn.commit()
    conn.close()


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Get all users
@app.route("/api/users", methods=["GET"])
def get_users():
    conn = get_db()
    users = conn.execute("SELECT * FROM users").fetchall()
    conn.close()

    return jsonify([dict(user) for user in users])


# Update availability
@app.route("/api/users/<int:user_id>", methods=["PATCH"])
def update_availability(user_id):
    data = request.get_json()

    if not isinstance(data, dict) or not isinstance(data.get("available"), bool):
        return jsonify({"error": "Invalid availability value"}), 400

    conn = get_db()

    cursor = conn.execute(
        "UPDATE users SET available = ? WHERE id = ?",
        (int(data["available"]), user_id)
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"error": "User not found"}), 404

    user = conn.execute(
        "SELECT * FROM users WHERE id = ?", (user_id,)
    ).fetchone()

    conn.close()

    return jsonify(dict(user))


if __name__ == "__main__":
    init_db()
    app.run(debug=True)