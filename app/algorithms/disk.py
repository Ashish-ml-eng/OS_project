def disk_schedule(requests,head,algorithm,disk_size=200):
    req=list(requests); cur=head; order=[]
    if algorithm=="FCFS": order=req
    elif algorithm=="SSTF":
        rem=req[:]
        while rem:
            x=min(rem,key=lambda v:abs(v-cur)); order.append(x); rem.remove(x); cur=x
    elif algorithm in ("SCAN","C-SCAN"):
        left=sorted([x for x in req if x<head]); right=sorted([x for x in req if x>=head])
        order=right+left[::-1] if algorithm=="SCAN" else right+left
    else: raise ValueError("Unknown disk algorithm")
    path=[head]; cur=head; movement=0
    for x in order: movement+=abs(x-cur); cur=x; path.append(x)
    if algorithm=="SCAN" and req and cur!=disk_size-1:
        movement+=abs(disk_size-1-cur); cur=disk_size-1; path.append(cur)
    if algorithm=="C-SCAN" and req:
        if cur!=disk_size-1: movement+=abs(disk_size-1-cur); cur=disk_size-1; path.append(cur)
        if left: movement+=disk_size-1; path.append(0); movement+=left[0]; path.append(left[0])
    return {"order":order,"path":path,"total_head_movement":movement}
