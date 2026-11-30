from fastapi import FastAPI,HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel,Field
from typing import List,Dict,Any
from pathlib import Path
from .database import init_db,save_simulation,recent_simulations
from .algorithms.cpu import simulate as cpu_simulate
from .algorithms.deadlock import bankers
from .algorithms.memory import page_replace
from .algorithms.disk import disk_schedule
from .algorithms.synchronization import producer_consumer
from .algorithms.filesystem import allocation,access_control

BASE=Path(__file__).resolve().parent
app=FastAPI(title="OSVerse API",version="1.0.0")
app.mount("/static",StaticFiles(directory=BASE/"static"),name="static")

@app.on_event("startup")
def startup(): init_db()

@app.get("/")
def home(): return FileResponse(BASE/"static"/"index.html")

class CPURequest(BaseModel):
    processes:List[Dict[str,Any]]
    algorithm:str="FCFS"
    quantum:int=Field(2,ge=1)

@app.post("/api/cpu")
def cpu(r:CPURequest):
    try:
        x=cpu_simulate(r.processes,r.algorithm,r.quantum); save_simulation("CPU Scheduling",r.algorithm,r.model_dump(),x); return x
    except Exception as e: raise HTTPException(400,str(e))

class BankersRequest(BaseModel):
    available:List[int]; allocation:List[List[int]]; maximum:List[List[int]]
@app.post("/api/deadlock")
def deadlock(r:BankersRequest):
    try:
        x=bankers(r.available,r.allocation,r.maximum); save_simulation("Deadlock","Banker's Algorithm",r.model_dump(),x); return x
    except Exception as e: raise HTTPException(400,str(e))

class MemoryRequest(BaseModel):
    pages:List[int]; frames:int=Field(3,ge=1); algorithm:str="FIFO"
@app.post("/api/memory")
def memory(r:MemoryRequest):
    try:
        x=page_replace(r.pages,r.frames,r.algorithm); save_simulation("Memory",r.algorithm,r.model_dump(),x); return x
    except Exception as e: raise HTTPException(400,str(e))

class DiskRequest(BaseModel):
    requests:List[int]; head:int=50; algorithm:str="FCFS"; disk_size:int=Field(200,ge=2)
@app.post("/api/disk")
def disk(r:DiskRequest):
    try:
        x=disk_schedule(r.requests,r.head,r.algorithm,r.disk_size); save_simulation("Disk Scheduling",r.algorithm,r.model_dump(),x); return x
    except Exception as e: raise HTTPException(400,str(e))

class SyncRequest(BaseModel):
    producers:int=Field(5,ge=0); consumers:int=Field(5,ge=0); buffer_size:int=Field(3,ge=1)
@app.post("/api/synchronization")
def synchronization(r:SyncRequest):
    x=producer_consumer(r.producers,r.consumers,r.buffer_size); save_simulation("Synchronization","Producer-Consumer",r.model_dump(),x); return x

class FSRequest(BaseModel):
    files:List[Dict[str,Any]]; blocks:int=Field(30,ge=1); strategy:str="contiguous"
@app.post("/api/filesystem")
def filesystem(r:FSRequest):
    try:
        x=allocation(r.files,r.blocks,r.strategy); save_simulation("File System",r.strategy,r.model_dump(),x); return x
    except Exception as e: raise HTTPException(400,str(e))

class AccessRequest(BaseModel):
    users:List[Dict[str,Any]]; owner:str; requested_user:str; permission:str
@app.post("/api/access")
def access(r:AccessRequest):
    x=access_control(r.users,r.owner,r.requested_user,r.permission); save_simulation("File System","Access Control",r.model_dump(),x); return x

@app.get("/api/history")
def history(): return recent_simulations()
