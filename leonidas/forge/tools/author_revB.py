#!/usr/bin/env python3
"""Authoring aid for model/revB.mpd: lipped 4-arm rotor, centred feed, no in-plane wall near the sweep.

LDraw units (LDU), -Y up, rotations multiples of 90 degrees.  Axle at x=0,y=0; rotor centre z=15;
channel z -10..40 between the near wall (z=-20 row) and far wall (z=50 row on jumpers), as rev A.
Rotor (rotor.ldr, origin = axle centre):
  core   : 2x 32064b hub, 2x8 plates above/below (x -80..80), 2x3 bricks (x 20..80 / -80..-20)
  lips   : each arm has a lip on its counter-clockwise face (the face that is the pocket floor
           when that arm is the right-hand arm at rest): right arm top tile, left arm bottom plate,
           up arm jumper T-head, down arm jumper T-head (jumper centre tube on a single stud).
  up arm : 1-stud wide (jumpers on the 2x8, then 1x2 bricks along z); down arm 1-stud wide on a
           jumper whose centre stud sits in the 2x8 plate's underside tube.
Feed tube centred over the axle, inner x -30..30, bottom y = -YB (just outside the sweep).
"""
import sys, json

I = (1, 0, 0, 0, 1, 0, 0, 0, 1)
RZ = (0, 0, 1, 0, 1, 0, -1, 0, 0)          # 90 deg about Y: long axis along Z

def line(color, pos, rot, part):
    x, y, z = pos
    return "1 %d %g %g %g %s %s" % (color, x, y, z, " ".join(str(v) for v in rot), part)

def rotor_lines(ROTOR=4, TECH=72, LIP=15):
    r = ["0 FILE rotor.ldr", "0 rotor: 4-arm dispensing wheel with lipped pockets, 40 LDU deep", "0 Name: rotor.ldr",
         "0 Author: FORGE Builder", "0 !LDRAW_ORG Unofficial_Model"]
    r.append(line(TECH, (0, -10, -10), I, "32064b.dat"))
    r.append(line(TECH, (0, -10, 10), I, "32064b.dat"))
    r.append(line(ROTOR, (-50, -10, 0), I, "3002.dat"))
    r.append(line(ROTOR, (50, -10, 0), I, "3002.dat"))
    r.append(line(ROTOR, (0, -18, 0), I, "3034.dat"))
    r.append(line(ROTOR, (0, 14, 0), I, "3034.dat"))
    r.append(line(LIP, (70, -26, 0), RZ, "3069b.dat"))           # right arm lip (top), x 60..80
    r.append(line(LIP, (-70, 22, 0), RZ, "3023.dat"))            # left arm lip (bottom), x -80..-60
    for z in (-10, 10):                                           # up arm base: jumpers, centre studs at x=0
        r.append(line(ROTOR, (0, -26, z), I, "3794b.dat"))
    r.append(line(ROTOR, (0, -50, 0), RZ, "3004.dat"))
    r.append(line(ROTOR, (0, -74, 0), RZ, "3004.dat"))
    for z in (-10, 10):                                           # up arm T-head, x -20..20
        r.append(line(LIP, (0, -82, z), I, "3794b.dat"))
    r.append(line(ROTOR, (0, 22, 0), RZ, "3794b.dat"))           # down arm root: jumper, centre stud in plate tube
    r.append(line(ROTOR, (0, 30, 0), RZ, "3004.dat"))
    r.append(line(ROTOR, (0, 54, 0), RZ, "3004.dat"))
    for z in (-10, 10):                                           # down arm T-head, x -20..20
        r.append(line(LIP, (0, 78, z), I, "3794b.dat"))
    r.append("0 NOFILE")
    return r

if __name__ == "__main__":
    print("\n".join(rotor_lines()))
