import sqlite3, json
from pathlib import Path
from datetime import datetime

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "osverse.db"
DB_PATH.parent.mkdir(parents=True, exist_ok=True)

def init_db():
    with sqlite3.connect(DB_PATH) as con:
        con.execute("""CREATE TABLE IF NOT EXISTS simulations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            module TEXT NOT NULL, algorithm TEXT NOT NULL,
            input_json TEXT NOT NULL, result_json TEXT NOT NULL,
            created_at TEXT NOT NULL)""")

def save_simulation(module, algorithm, inp, result):
    with sqlite3.connect(DB_PATH) as con:
        con.execute("INSERT INTO simulations(module,algorithm,input_json,result_json,created_at) VALUES(?,?,?,?,?)",
                    (module,algorithm,json.dumps(inp),json.dumps(result),datetime.now().isoformat(timespec="seconds")))

def recent_simulations(limit=20):
    with sqlite3.connect(DB_PATH) as con:
        con.row_factory=sqlite3.Row
        rows=con.execute("SELECT id,module,algorithm,created_at FROM simulations ORDER BY id DESC LIMIT ?",(limit,)).fetchall()
        return [dict(r) for r in rows]
