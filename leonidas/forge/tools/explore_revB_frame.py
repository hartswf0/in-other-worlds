#!/usr/bin/env python3
"""Exploration .mpd for rev B (mechanism only): side walls, centred feed tube, rotor.  Not the full machine."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from author_revB import line, I, RZ, rotor_lines
YB = int(sys.argv[2]) if len(sys.argv) > 2 else 88
TX = int(sys.argv[3]) if len(sys.argv) > 3 else 40          # tube wall centre |x|
FRAME = 71
m = ["0 FILE explore.ldr", "0 explore rev B", "0 Name: explore.ldr", "0 Author: FORGE Builder"]
for z in (-20, 50):
    for y in range(110, -260, -24):
        m.append(line(FRAME, (0, y, z), I, "6111.dat"))
top = -YB - 24
for x in (-TX, TX):
    for y in range(top, -260, -24):
        m.append(line(FRAME, (x, y, 10), RZ, "3004.dat"))
m.append(line(4, (0, 0, 15), I, "rotor.ldr"))
m.append(line(0, (0, 0, 15), RZ, "3707.dat"))
m.append("0 NOFILE")
open(sys.argv[1], "w").write("\n".join(m + rotor_lines()) + "\n")
