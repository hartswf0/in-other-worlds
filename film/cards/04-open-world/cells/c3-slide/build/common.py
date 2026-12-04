import os
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
CARD=os.path.dirname(os.path.dirname(CELL)); SRC=os.path.join(CARD,'sources','c3-slide')
CLIPS='/home/user/hartswf0/cineosis-lab/lab/clips'
BOY=os.path.join(CLIPS,'46874a7c-ade8-50d9-bc08-229951262a4b.mp4')
EL=os.path.join(CLIPS,'14c8b94b-5000-5c5d-af14-f107d31f34ef.mp4')
F0,F1=0,146          # source frames used (0-based); r1: hold extended from 125 to 146
BAND=(6,44)          # rows above the boy's head: the panel is tracked here, never on the boy
def src(i): return os.path.join(SRC,'src','f%04d.png'%(i+1))
