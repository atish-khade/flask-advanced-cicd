from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)
DB="messages.db"

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS messages(id INTEGER PRIMARY KEY, msg TEXT)")
    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    rows = c.execute("SELECT msg FROM messages").fetchall()
    conn.close()
    return {"messages":[r[0] for r in rows]}

@app.route("/add", methods=["POST"])
def add():
    msg=request.json.get("msg")
    conn=sqlite3.connect(DB)
    c=conn.cursor()
    c.execute("INSERT INTO messages(msg) VALUES(?)",(msg,))
    conn.commit()
    conn.close()
    return {"status":"added"}

@app.route("/health")
def health():
    return {"status":"ok"}

app.run(host="0.0.0.0",port=5000)
