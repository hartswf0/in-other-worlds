#!/usr/bin/env python3
"""Authoring aid that wrote model/first-fight.mpd (rev A) once.

The .mpd is the design and the source of truth; bom.py, interference.py and
sim/scene.py read the .mpd, never this script.  Kept so the layout reasoning
is reviewable.  All positions are LDU, LDraw axes (-Y up), every rotation a
multiple of 90 degrees.

Frame: axle centre at x=0, y=0.  Channel (the space the balls use) is
z in [-10, 40] (50 LDU wide) between two side walls; the far wall is moved
half a stud with jumper plates (3794b) so the width is 50, not 60.
Rotor ("rotor.ldr"): a 4-arm cross of bricks, 40 deep (z in [-5, 35]), on a
Technic axle through two Technic Brick 1 x 2 with Axlehole (32064b).
"""
import sys

I = (1, 0, 0, 0, 1, 0, 0, 0, 1)          # identity
RZ = (0, 0, 1, 0, 1, 0, -1, 0, 0)         # 90 deg about Y: local X -> world -Z (long axis along Z)

def line(color, pos, rot, part):
    x, y, z = pos
    return "1 %d %g %g %g %s %s" % (color, x, y, z, " ".join(str(v) for v in rot), part)

FRAME, ROTOR = 71, 4          # Light_Bluish_Grey, Red (R0: part-colour pairs assumed)
TECH, AXLE, BLACK = 72, 0, 0

main, rotor = [], []
def step(lst, title):
    lst.append("0 STEP")
    lst.append("0 // " + title)

# ---------------- main model ----------------
main += ["0 FILE first-fight.ldr", "0 first-fight: one dispensing cycle (wheel, single-file feed, chute) rev A",
         "0 Name: first-fight.ldr", "0 Author: FORGE Builder", "0 !LDRAW_ORG Unofficial_Model",
         "0 // units LDU, -Y up; axle centre (0,0); channel z -10..40"]
main.append("0 // step 1: base")
main.append(line(FRAME, (60, 94, 30), I, "3027.dat"))                 # Plate 6 x 16, x -100..220, z -30..90
step(main, "step 2: near wall foot plate, far wall jumpers (half-stud shift), floor")
main.append(line(FRAME, (0, 86, -20), I, "4477.dat"))                 # Plate 1 x 10 under near wall
for x in (-90, -50, -10, 30, 70):
    main.append(line(FRAME, (x, 86, 50), RZ, "3794b.dat"))            # jumpers along Z, centre stud at z=50
main.append(line(FRAME, (0, 70, 10), I, "3007.dat"))                  # Brick 2 x 8 floor, top y=70
step(main, "step 3: side walls up to the axle")
for z in (-20, 50):
    for y in (62, 38, 14):
        main.append(line(FRAME, (0, y, z), I, "6111.dat"))            # Brick 1 x 10
    main.append(line(TECH, (0, -10, z), I, "2730.dat"))              # Technic Brick 1 x 10, hole at y=0
step(main, "step 4: left wall")
for y in (70, 46, 22, -2, -26, -50, -74):
    main.append(line(FRAME, (-90, y, 10), RZ, "3004.dat"))            # Brick 1 x 2 along Z
step(main, "step 5: rotor and axle")
main.append(line(ROTOR, (0, 0, 15), I, "rotor.ldr"))
main.append(line(AXLE, (0, 0, 15), RZ, "3707.dat"))                   # Technic Axle 8, z -65..95
main.append(line(BLACK, (0, 0, -40), I, "3713.dat"))                  # Technic Bush, outside near wall
main.append(line(BLACK, (0, 0, 70), I, "3713.dat"))                   # Technic Bush, outside far wall
step(main, "step 6: side walls above the axle")
for z in (-20, 50):
    for y in (-34, -58, -82, -106, -130, -154, -178, -202, -226, -250):
        main.append(line(FRAME, (0, y, z), I, "6111.dat"))
step(main, "step 7: roof over the idle pockets, feed tube walls")
main.append(line(FRAME, (-40, -82, 10), I, "3795.dat"))               # Plate 2 x 6, x -100..20
for y in (-106, -130, -154, -178, -202, -226, -250):
    main.append(line(FRAME, (10, y, 10), RZ, "3004.dat"))             # feed tube left wall, x 0..20
for y in (-10, -34, -58, -82, -106, -130, -154, -178, -202, -226, -250):
    main.append(line(FRAME, (90, y, 10), RZ, "3004.dat"))             # right wall / feed tube right wall, x 80..100, bottom y=14
step(main, "step 8: feed tube cap")
main.append(line(FRAME, (40, -258, 10), I, "3795.dat"))               # Plate 2 x 6, x -20..100
main.append("0 STEP")
main.append("0 NOFILE")

# ---------------- rotor submodel (origin = axle centre, z centre of the rotor) ----------------
rotor += ["0 FILE rotor.ldr", "0 rotor: 4-arm dispensing wheel, 40 LDU deep", "0 Name: rotor.ldr",
          "0 Author: FORGE Builder", "0 !LDRAW_ORG Unofficial_Model"]
rotor.append(line(TECH, (0, -10, -10), I, "32064b.dat"))              # hub, axle hole at y=0
rotor.append(line(TECH, (0, -10, 10), I, "32064b.dat"))
rotor.append(line(ROTOR, (-40, -10, 0), I, "3003.dat"))               # Brick 2 x 2, left arm core
rotor.append(line(ROTOR, (40, -10, 0), I, "3003.dat"))                # right arm core
rotor.append(line(ROTOR, (0, -18, 0), I, "3795.dat"))                 # Plate 2 x 6 above, x -60..60
rotor.append(line(ROTOR, (0, 14, 0), I, "3795.dat"))                  # Plate 2 x 6 below
rotor.append(line(ROTOR, (0, -42, 0), I, "3003.dat"))                 # up arm
rotor.append(line(ROTOR, (0, -50, 0), I, "3022.dat"))
rotor.append(line(ROTOR, (0, -58, 0), I, "3022.dat"))
rotor.append(line(ROTOR, (0, 22, 0), I, "3003.dat"))                  # down arm
rotor.append(line(ROTOR, (0, 46, 0), I, "3022.dat"))
rotor.append(line(ROTOR, (0, 54, 0), I, "3022.dat"))
rotor.append("0 NOFILE")

out = sys.argv[1] if len(sys.argv) > 1 else "model/first-fight.mpd"
with open(out, "w") as f:
    f.write("\n".join(main + rotor) + "\n")
print("wrote", out, len([l for l in main + rotor if l.startswith("1 ")]), "type-1 lines")
