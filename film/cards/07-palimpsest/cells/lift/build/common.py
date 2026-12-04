import os, cv2, numpy as np
CELL=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARD=os.path.dirname(os.path.dirname(CELL))
SRC=os.path.join(CARD,'sources','lift')
CLIP='/home/user/hartswf0/cineosis-lab/lab/clips/163bcd54-60f8-5249-82bc-90869592c7fe.mp4'
PAPER=(249,241,230); BLACK=(29,22,7)
def gray(k): return cv2.imread(os.path.join(SRC,'src',f'{k+1:04d}.png'),0)
