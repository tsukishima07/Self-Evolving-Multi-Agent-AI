import json, threading
from functools import partial
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import db
from main import experiment

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"],
                   allow_methods=["*"], allow_headers=["*"])
busy = threading.Lock()

def work(run_id):
    emit = partial(db.log, run_id)
    try:
        experiment(emit)
        db.finish(run_id, "done")
    except Exception as e:
        emit("error", {"message": str(e)})
        db.finish(run_id, "failed")
    finally:
        busy.release()

@app.post("/runs")
def start():
    if not busy.acquire(blocking=False):
        raise HTTPException(409, "A run is already in progress")
    run_id = db.new_run()
    threading.Thread(target=work, args=(run_id,), daemon=True).start()
    return {"run_id": run_id}

@app.get("/runs")
def runs():
    return db.query("SELECT * FROM runs ORDER BY id DESC") or []

@app.get("/runs/{run_id}/events")
def events(run_id: int, after: int = 0):
    rows = db.query("SELECT * FROM events WHERE run_id=? AND id>? ORDER BY id", (run_id, after))
    return [{**r, "data": json.loads(r["data"])} for r in (rows if isinstance(rows, list) else [])]
