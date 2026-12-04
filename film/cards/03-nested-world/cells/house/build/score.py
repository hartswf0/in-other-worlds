#!/usr/bin/env python3
"""S061 Potential House Score: four lists (room, person, act, light), a seeded sampler, full trace.
A quatrain is BUILT only if the footage catalogue holds a clip whose looked-at frames carry exactly those four entries.
Everything else drawn is ONLY ENUMERATED. Writes ../score.json. Re-run with --verify to replay the trace."""
import json, os, sys, hashlib
HERE=os.path.dirname(os.path.abspath(__file__))
SEED=3057   # card 03, plate V057
LISTS={
 "room":["a hallway","a dining room","a kitchen","a back room","a telephone booth","a front hall","a living room","a curtained room"],
 "person":["a boy","a woman","a girl","a man","guests","nobody"],
 "act":["opens a door","nothing moves","cooks at the stove","stands in the doorway","telephones","comes in","sit together","comes through the curtain"],
 "light":["flat studio light","lamplight","daylight"],
}
# footage catalogue: tags given by the maker from looked-at frames (perceptually judged), spans in source frames of the cached clip
CATALOGUE=[
 {"clip":"46874a7c","span":[25,55],"q":["a hallway","a boy","opens a door","flat studio light"]},
 {"clip":"45ace48f","span":[0,30],"q":["a dining room","nobody","nothing moves","lamplight"]},
 {"clip":"d2156bef","span":[300,330],"q":["a kitchen","a woman","cooks at the stove","flat studio light"]},
 {"clip":"6a336c56","span":[200,230],"q":["a back room","a girl","stands in the doorway","lamplight"]},
 {"clip":"575666be","span":[30,60],"q":["a telephone booth","a man","telephones","daylight"]},
 {"clip":"a267fee7","span":[62,92],"q":["a front hall","a boy","comes in","flat studio light"]},
 {"clip":"1f03935f","span":[100,130],"q":["a living room","guests","sit together","lamplight"]},
 {"clip":"491529e4","span":[212,242],"q":["a curtained room","a man","comes through the curtain","lamplight"]},
]
class LCG:  # explicit generator so the trace does not depend on a library version
    def __init__(s,seed): s.x=seed & 0xFFFFFFFF
    def next(s,n):
        s.x=(1664525*s.x+1013904223) & 0xFFFFFFFF
        return (s.x>>8) % n
KEYS=["room","person","act","light"]
def generate(seed=SEED):
    g=LCG(seed); trace=[]; assign={}; used=set()
    cat={tuple(c["q"]):c for c in CATALOGUE}
    cells=[i for i in range(9) if i!=4]      # row-major, centre (id 4) gets no draw: it has no address under the rule
    n=0
    for cell in cells:
        while True:
            idx=[g.next(len(LISTS[k])) for k in KEYS]; n+=1
            q=tuple(LISTS[k][i] for k,i in zip(KEYS,idx))
            hit=cat.get(q)
            if hit and hit["clip"] not in used:
                used.add(hit["clip"]); assign[cell]=hit["clip"]
                trace.append([n,idx,"BUILT",cell,hit["clip"]]); break
            trace.append([n,idx,"only enumerated" if not hit else "already built"])
    tour_draw=g.next(16); n+=1
    trace.append([n,[tour_draw],"tour choice (index into the strict tours of tour.json)"])
    return trace,assign,tour_draw
def main():
    trace,assign,tour_draw=generate()
    total=1
    for k in KEYS: total*=len(LISTS[k])
    drawn=set(tuple(t[1]) for t in trace if len(t[1])==4)
    built=[t for t in trace if t[2]=="BUILT"]
    out={"scion":"S061","seed":SEED,"sampler":"LCG x'=(1664525x+1013904223) mod 2^32, value=(x>>8) mod n; draw room,person,act,light in that order; rejection until the quatrain exists in the footage catalogue and its clip is unused; cells filled row-major, centre skipped",
     "lists":LISTS,"catalogue":CATALOGUE,
     "enumerable_quatrains":total,"draws":len(trace)-1,"distinct_quatrains_drawn":len(drawn),
     "built":[{"draw":t[0],"quatrain":[LISTS[k][i] for k,i in zip(KEYS,t[1])],"cell_id":t[3],"cell":[t[3]//3,t[3]%3],"clip":t[4]} for t in built],
     "only_enumerated_count_among_all":total-len(CATALOGUE),
     "only_enumerated_drawn_count":len(drawn)-len(built),
     "only_enumerated_examples":[[LISTS[k][i] for k,i in zip(KEYS,t[1])] for t in trace if t[2]=="only enumerated"][:12],
     "claim_boundary":"Only the 8 BUILT quatrains exist as footage in this cell. No other quatrain is claimed to exist as a room, in the archive or anywhere; they exist as list positions only. The centre cell (1,1) has no quatrain and no room.",
     "filtered":"Rejection is the filter: a quatrain is forbidden unless a looked-at clip span carries all four entries. Tags are the maker's reading of frames (perceptually judged), not archive metadata.",
     "cell_to_clip":{str(k):v for k,v in sorted(assign.items())},
     "tour_choice_draw":tour_draw,
     "trace_format":"[draw number, list indices, outcome, (cell id, clip)]","trace":trace}
    out["trace_sha256"]=hashlib.sha256(json.dumps(trace,separators=(",",":")).encode()).hexdigest()
    p=os.path.join(HERE,"..","score.json")
    if "--verify" in sys.argv:
        old=json.load(open(p))
        ok = old["trace"]==json.loads(json.dumps(trace)) and old["cell_to_clip"]==out["cell_to_clip"] and old["tour_choice_draw"]==tour_draw
        # control: a different seed must give a different trace
        t2,a2,d2=generate(SEED+1)
        print("replay identical:",ok,"| other seed differs:",(a2!=assign or d2!=tour_draw), "| sha",out["trace_sha256"][:16])
        return ok
    json.dump(out,open(p,"w"),separators=(",",":"))
    print("draws",out["draws"],"of",total,"enumerable; built",len(built),"cell_to_clip",out["cell_to_clip"],"tour draw",tour_draw)
if __name__=="__main__": main()
