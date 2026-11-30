def metrics(processes,timeline):
    completion={}
    for x in timeline:
        if x["pid"]!="IDLE": completion[x["pid"]]=x["end"]
    rows=[]
    for p in processes:
        ct=completion.get(p["id"],0); tat=ct-p["arrival"]; wt=max(0,tat-p["burst"])
        first=next((x for x in timeline if x["pid"]==p["id"]),None)
        rows.append({"id":p["id"],"arrival":p["arrival"],"burst":p["burst"],
                     "priority":p.get("priority",0),"completion":ct,"turnaround":tat,
                     "waiting":wt,"response":(first["start"]-p["arrival"]) if first else 0})
    return rows, round(sum(x["waiting"] for x in rows)/len(rows),2), round(sum(x["turnaround"] for x in rows)/len(rows),2)

def simulate(processes,algorithm="FCFS",quantum=2):
    ps=[dict(p) for p in processes]; done=set(); t=0; timeline=[]
    def add(pid,a,b):
        if b<=a:return
        if timeline and timeline[-1]["pid"]==pid and timeline[-1]["end"]==a: timeline[-1]["end"]=b
        else: timeline.append({"pid":pid,"start":a,"end":b})
    alg=algorithm.upper()
    if alg in ("FCFS","SJF","PRIORITY"):
        while len(done)<len(ps):
            ready=[p for p in ps if p["arrival"]<=t and p["id"] not in done]
            if not ready:
                nxt=min(p["arrival"] for p in ps if p["id"] not in done); add("IDLE",t,nxt); t=nxt; continue
            if alg=="FCFS": p=min(ready,key=lambda x:(x["arrival"],x["id"]))
            elif alg=="SJF": p=min(ready,key=lambda x:(x["burst"],x["arrival"],x["id"]))
            else: p=min(ready,key=lambda x:(x.get("priority",0),x["arrival"],x["id"]))
            add(p["id"],t,t+p["burst"]); t+=p["burst"]; done.add(p["id"])
    elif alg=="RR":
        q=[]; remaining={p["id"]:p["burst"] for p in ps}; arrived=set()
        while len(done)<len(ps):
            for p in sorted(ps,key=lambda x:(x["arrival"],x["id"])):
                if p["arrival"]<=t and p["id"] not in arrived: q.append(p); arrived.add(p["id"])
            if not q:
                nxt=min(p["arrival"] for p in ps if p["id"] not in arrived); add("IDLE",t,nxt); t=nxt; continue
            p=q.pop(0); run=min(quantum,remaining[p["id"]]); add(p["id"],t,t+run); t+=run; remaining[p["id"]]-=run
            for x in sorted(ps,key=lambda x:(x["arrival"],x["id"])):
                if x["arrival"]<=t and x["id"] not in arrived: q.append(x); arrived.add(x["id"])
            if remaining[p["id"]]>0:q.append(p)
            else:done.add(p["id"])
    else: raise ValueError("Unknown CPU algorithm")
    rows,aw,at=metrics(ps,timeline)
    return {"timeline":timeline,"processes":rows,"average_waiting_time":aw,"average_turnaround_time":at,
            "throughput":round(len(ps)/timeline[-1]["end"],3) if timeline and timeline[-1]["end"] else 0}
