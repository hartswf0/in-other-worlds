#!/usr/bin/env python3
"""Review strips from the decoded branch film (frames-branch/, git-ignored). Run after film.py: python3 build/strips.py"""
import cv2, numpy as np, os
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(B, 'frames-branch', 'd%04d.png')
def g(f): return cv2.imread(D % (f + 1))
def strip(fs, crop, name, cols, sc=1.0):
    ims = []
    for f in fs:
        im = g(f)[crop[1]:crop[3], crop[0]:crop[2]]
        if sc != 1: im = cv2.resize(im, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
        ims.append(cv2.copyMakeBorder(im, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=(0, 0, 255)))
    while len(ims) % cols: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(os.path.join(B, 'frames-branch', name), np.vstack([np.hstack(ims[i:i + cols]) for i in range(0, len(ims), cols)]))
strip(list(range(56, 104, 2)), (0, 300, 420, 960), 'knock_set1.jpg', 8, 0.55)
strip(list(range(104, 284, 6)), (0, 300, 420, 960), 'knock_rest.jpg', 10, 0.45)
strip([624 + 2 * t for t in range(52, 76, 2)], (140, 150, 700, 460), 'woman.jpg', 4, 0.8)
strip(list(range(1198, 1366, 6)), (0, 250, 700, 960), 'coda.jpg', 7, 0.38)
strip(list(range(0, 1462, 24)), (0, 0, 960, 960), 'every1s.jpg', 10, 0.2)
strip(list(range(960 + 106, 960 + 146, 4)), (380, 100, 900, 640), 'ringturn.jpg', 5, 0.5)
