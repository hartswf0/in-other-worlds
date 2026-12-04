import os
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
CARD=os.path.dirname(os.path.dirname(CELL)); SRC=os.path.join(CARD,'sources','c5-second-gap')
CLIPS='/home/user/hartswf0/cineosis-lab/lab/clips'
BOY=os.path.join(CLIPS,'46874a7c-ade8-50d9-bc08-229951262a4b.mp4')
EL=os.path.join(CLIPS,'14c8b94b-5000-5c5d-af14-f107d31f34ef.mp4')
F0,F1=150,252        # source frames of the second push used (0-based); the camera is static over f140-252
BAND=(6,44)          # rows above the boy's head: the panel edges are tracked here, never on the boy
def src(i): return os.path.join(SRC,'boy','f%04d.png'%(i+1))
def el(i): return os.path.join(SRC,'el','f%04d.png'%(i+1))
