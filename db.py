"""SQLite for now (no setup). Can be swapped for MySQL later."""
import json, sqlite3
from pathlib import Path

PATH = Path(__file__).with_name("evo.db")

def query(sql, args=()):
    con = sqlite3.connect(PATH, timeout=10)
    con.row_factory = sqlite3.Row
    with con:
        cur = con.execute(sql, args)
        rows = [dict(r) for r in cur.fetchall()]
    con.close()
    return rows or cur.lastrowid

query("CREATE TABLE IF NOT EXISTS runs(id INTEGER PRIMARY KEY, status TEXT)")
query("CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY, run_id INT, kind TEXT, data TEXT)")

def new_run():
    return query("INSERT INTO runs(status) VALUES('running')")

def finish(run_id, status):
    query("UPDATE runs SET status=? WHERE id=?", (status, run_id))

def log(run_id, kind, data):
    query("INSERT INTO events(run_id,kind,data) VALUES(?,?,?)", (run_id, kind, json.dumps(data)))
