"""B22 performance gate + S005 switchboard logic. Pure functions on a count stream; no footage needed."""
HOLD=12   # consecutive film frames (0.5 s at 24 fps)
def threshold(n_voters):
    # strict majority; a tie (exactly half) stays shut
    return n_voters//2+1
def trigger(counts,T,hold=HOLD):
    """index of the frame on which the count has been >= T for `hold` consecutive frames; None if never.
    None entries (camera not on the row) break the run."""
    run=0
    for k,c in enumerate(counts):
        run = run+1 if (c is not None and c>=T) else 0
        if run>=hold: return k
    return None
def cut_lengths(counts,T,k_trig,total,end_frame):
    """cut length in px per frame. Zero before the trigger. After it, each frame adds gain*tally, and adds nothing on a
    frame whose tally is below T (the cut holds; it never retracts). gain is set so the panel is free by end_frame."""
    n=len(counts); L=[0.0]*n
    if k_trig is None: return L,0.0
    s=sum(c for c in counts[k_trig+1:end_frame+1] if c is not None and c>=T)
    gain=total/s if s else 0.0
    for k in range(k_trig+1,n):
        c=counts[k]; inc=gain*c if (c is not None and c>=T) else 0.0
        L[k]=min(total,L[k-1]+inc)
    return L,gain
