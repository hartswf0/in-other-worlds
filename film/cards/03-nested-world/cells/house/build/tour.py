#!/usr/bin/env python3
"""S093 Constrained Building Narrator: 3x3 grid of room cells, knight traversal.
Typed records: room cell, traversal step, constraint list, exception. Writes ../tour.json.
Everything here is computed; nothing is asserted by hand."""
import json, itertools, hashlib, os
HERE=os.path.dirname(os.path.abspath(__file__))
CELLS=[(r,c) for r in range(3) for c in range(3)]            # address = (row, col); id = r*3+c
CENTRE=(1,1)
KN=[(1,2),(2,1),(-1,2),(-2,1),(1,-2),(2,-1),(-1,-2),(-2,-1)]
def cid(p): return p[0]*3+p[1]
def is_knight(a,b):
    d=(abs(a[0]-b[0]),abs(a[1]-b[1])); return d in ((1,2),(2,1))
def nbrs(p): return [q for q in CELLS if is_knight(p,q)]
# 1. exhaustive proof that the centre is unreachable: no cell has a knight move into it, and it has none out.
into_centre=[p for p in CELLS if is_knight(p,CENTRE)]
out_of_centre=nbrs(CENTRE)
# 2. exhaustive DFS over all simple knight paths from every start: longest paths, and whether any contains the centre
best=[]; n_paths=0; any_with_centre_len_gt1=False
def dfs(path):
    global n_paths,any_with_centre_len_gt1
    ext=[q for q in nbrs(path[-1]) if q not in path]
    if not ext:
        n_paths+=1
        if CENTRE in path and len(path)>1: any_with_centre_len_gt1=True
        best.append(tuple(path))
    for q in ext: dfs(path+[q])
for s in CELLS: dfs([s])
maxlen=max(len(p) for p in best)
strict_tours=sorted({p for p in best if len(p)==maxlen})
def validate(path, allow_exceptions=0):
    """Independent validator: returns (legal, exceptions[])"""
    ex=[]
    for i,(a,b) in enumerate(zip(path,path[1:])):
        if not is_knight(a,b):
            ex.append({"step":i+1,"from":list(a),"to":list(b),"delta":[b[0]-a[0],b[1]-a[1]],
                       "kind":"non-knight move","reason":"deliberate: the only way to give the centre a step"})
    legal = len(ex)<=allow_exceptions and len(set(path))==len(path)
    return legal, ex
def run(seed_choice):
    tour=strict_tours[seed_choice % len(strict_tours)]
    legal,ex=validate(tour,0)
    assert legal and not ex and len(tour)==8 and CENTRE not in tour
    # the ninth press: ask for a knight move from the last cell to an unvisited cell
    ninth=[q for q in nbrs(tour[-1]) if q not in tour]
    # exception branch: same tour, then one non-knight move into the centre
    exc=tuple(tour)+(CENTRE,)
    elegal,eex=validate(exc,1)
    assert elegal and len(eex)==1
    # control: a deliberately illegal strict path must be rejected by the validator
    bad=[(0,0),(0,1)]+list(tour[2:]); blegal,_=validate(bad,0)
    out={
     "scion":"S093","grid":"3x3, address (row,col), id=row*3+col","constraint_list":["knight move between consecutive cells","no cell twice"],
     "centre":list(CENTRE),
     "centre_unreachable_proof":{"cells_with_a_knight_move_into_centre":[list(p) for p in into_centre],
        "knight_moves_out_of_centre":[list(p) for p in out_of_centre],
        "maximal_simple_knight_paths_enumerated":n_paths,
        "any_path_longer_than_1_containing_centre":any_with_centre_len_gt1,
        "longest_path_cells":maxlen},
     "strict_tours_count":len(strict_tours),
     "strict_tours":[[list(p) for p in t] for t in strict_tours],
     "chosen_index":seed_choice % len(strict_tours),
     "strict":{"steps":[{"step":i+1,"cell":list(p),"cell_id":cid(p)} for i,p in enumerate(tour)],
               "all_pairs_knight":all(is_knight(a,b) for a,b in zip(tour,tour[1:])),
               "cells_visited":len(set(tour)),"centre_visited":CENTRE in tour,"exceptions":[],
               "ninth_press_legal_moves":[list(q) for q in ninth],
               "ninth_press_result":"no legal move: no address reached, the set has no room to show"},
     "exception_branch":{"steps":[{"step":i+1,"cell":list(p),"cell_id":cid(p)} for i,p in enumerate(exc)],
               "cells_visited":len(set(exc)),"centre_visited":True,"exception_ledger":eex,
               "ninth_press_result":"address (1,1) reached by breaking the rule once; it has no room assigned (see score.json)"},
     "comparison":{"strict_cells":8,"exception_cells":9,"strict_exceptions":0,"exception_exceptions":len(eex),
                   "difference":"strict: the rule cannot name the ninth address; exception: the address is named and found empty",
                   "film_uses":"strict"},
     "validator_control":{"illegal_path_rejected":(not blegal)},
     "open_question":"Which omissions are planned and which emerged? Here: the centre omission is forced by the rule (proved above), not chosen."}
    return out
if __name__=="__main__":
    sc=json.load(open(os.path.join(HERE,"..","score.json"))) if os.path.exists(os.path.join(HERE,"..","score.json")) else None
    idx=sc["tour_choice_draw"] if sc else 0
    out=run(idx)
    json.dump(out,open(os.path.join(HERE,"..","tour.json"),"w"),indent=1)
    print("strict tours:",out["strict_tours_count"],"chosen",out["chosen_index"],[s["cell"] for s in out["strict"]["steps"]])
    print("centre proof:",out["centre_unreachable_proof"])
    print("exception ledger:",out["exception_branch"]["exception_ledger"])
