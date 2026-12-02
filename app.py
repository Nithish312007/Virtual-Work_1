from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

def connect_db():
    return sqlite3.connect("notes.db")

def init_db():
    con = connect_db()
    con.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL
        )
    """)
    con.commit()
    con.close()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/notes", methods=["GET"])
def get_notes():
    con = connect_db()
    rows = con.execute(
        "SELECT * FROM notes ORDER BY id DESC"
    ).fetchall()
    con.close()

    return jsonify([
        {"id": row[0], "content": row[1]}
        for row in rows
    ])

@app.route("/api/notes", methods=["POST"])
def save_note():
    data = request.get_json()
    content = data.get("content", "").strip()

    if not content:
        return jsonify({"error": "Note cannot be empty"}), 400

    con = connect_db()
    cur = con.execute(
        "INSERT INTO notes (content) VALUES (?)",
        (content,)
    )
    con.commit()
    note_id = cur.lastrowid
    con.close()

    return jsonify({
        "id": note_id,
        "content": content
    }), 201

if __name__ == "__main__":
    init_db()
    app.run(debug=True)