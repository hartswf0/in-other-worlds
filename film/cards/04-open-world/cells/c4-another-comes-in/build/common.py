import os,json
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
CARD=os.path.dirname(os.path.dirname(CELL)); SRC=os.path.join(CARD,'sources','c4-another-comes-in')
CLIPS='/home/user/hartswf0/cineosis-lab/lab/clips'
def raw(key,i): return os.path.join(SRC,'raw',key,'f%04d.png'%(i+1))   # i = 0-based source frame
