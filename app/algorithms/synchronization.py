def producer_consumer(producers,consumers,buffer_size):
    events=[]; buf=[]; p=c=0
    while p<producers or c<consumers:
        if p<producers and len(buf)<buffer_size:
            item=f"Item-{p+1}"; buf.append(item); p+=1
            events.append({"actor":"Producer","action":f"produced {item}","buffer":buf[:]})
        elif c<consumers and buf:
            item=buf.pop(0); c+=1
            events.append({"actor":"Consumer","action":f"consumed {item}","buffer":buf[:]})
        elif p<producers:
            item=buf.pop(0); c+=1 if c<consumers else 0
            if c<=consumers: events.append({"actor":"Consumer","action":f"consumed {item}","buffer":buf[:]})
        elif c<consumers:
            events.append({"actor":"Consumer","action":"blocked: buffer empty","buffer":buf[:]}); break
    return {"events":events}
