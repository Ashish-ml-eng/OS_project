def bankers(available,allocation,maximum):
    n=len(allocation); m=len(available)
    need=[[maximum[i][j]-allocation[i][j] for j in range(m)] for i in range(n)]
    work=available[:]; finish=[False]*n; sequence=[]
    changed=True
    while changed:
        changed=False
        for i in range(n):
            if not finish[i] and all(need[i][j]<=work[j] for j in range(m)):
                work=[work[j]+allocation[i][j] for j in range(m)]
                finish[i]=True; sequence.append(i); changed=True
    return {"safe":all(finish),"safe_sequence":sequence,"need":need,"work_after":work}
