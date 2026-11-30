def allocation(files,blocks_count,strategy):
    used=set(); result=[]
    for f in files:
        size=int(f["size"])
        if strategy=="contiguous":
            start=next((s for s in range(blocks_count-size+1) if all(s+k not in used for k in range(size))),None)
            if start is None: result.append({"name":f["name"],"status":"not allocated"}); continue
            blocks=list(range(start,start+size))
        elif strategy=="linked":
            blocks=[b for b in range(blocks_count) if b not in used][:size]
            if len(blocks)<size: result.append({"name":f["name"],"status":"not allocated"}); continue
        else:
            blocks=[b for b in range(blocks_count) if b not in used][:size+1]
            if len(blocks)<size+1: result.append({"name":f["name"],"status":"not allocated"}); continue
        used.update(blocks); result.append({"name":f["name"],"status":"allocated","blocks":blocks})
    return {"strategy":strategy,"used_blocks":sorted(used),"free_blocks":[i for i in range(blocks_count) if i not in used],"files":result}

def access_control(users,owner,requested_user,permission):
    u=next((x for x in users if x["name"]==requested_user),None)
    if not u:return {"allowed":False,"reason":"User not found"}
    ok=requested_user==owner or permission in u.get("permissions",[])
    return {"allowed":ok,"reason":"Access granted" if ok else f"Missing permission: {permission}"}
