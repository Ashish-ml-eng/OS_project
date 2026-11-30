def page_replace(pages,frames_count,algorithm):
    frames=[]; faults=hits=0; steps=[]
    for i,page in enumerate(pages):
        hit=page in frames
        if hit: hits+=1
        else:
            faults+=1
            if len(frames)<frames_count: frames.append(page)
            elif algorithm=="FIFO": frames[(faults-1)%frames_count]=page
            elif algorithm=="LRU":
                recent={f:max([j for j in range(i) if pages[j]==f],default=-1) for f in frames}
                victim=min(frames,key=lambda f:recent[f]); frames[frames.index(victim)]=page
            elif algorithm=="Optimal":
                dist={}
                for f in frames:
                    try: dist[f]=pages[i+1:].index(f)
                    except ValueError: dist[f]=10**9
                victim=max(frames,key=lambda f:dist[f]); frames[frames.index(victim)]=page
            else: raise ValueError("Unknown memory algorithm")
        steps.append({"page":page,"frames":frames[:],"fault":not hit})
    total=len(pages)
    return {"steps":steps,"page_faults":faults,"hits":hits,
            "hit_ratio":round(hits/total,3) if total else 0,"fault_ratio":round(faults/total,3) if total else 0}
