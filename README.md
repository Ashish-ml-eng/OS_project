# OSVerse – Interactive Operating System Resource Management and Simulation Platform

A FastAPI educational OS simulator covering CPU scheduling, synchronization, Banker's deadlock detection, memory/page replacement, disk scheduling, file allocation and access control.

## Run
```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000

Swagger API docs: http://127.0.0.1:8000/docs

## Modules
- CPU: FCFS, SJF, Priority, Round Robin
- Synchronization: Producer–Consumer bounded-buffer simulation
- Deadlock: Banker's Algorithm
- Memory: FIFO, LRU, Optimal
- Disk: FCFS, SSTF, SCAN, C-SCAN
- File System: Contiguous, Linked, Indexed allocation + access control
- SQLite simulation history
- Chart.js visualizations
