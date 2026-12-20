# Forage: sand3d CAD loci for a LEGO mechanism

Forager track: sand3d CAD. Date 2026-12-20. sand3d 1.8.0, bpy 5.2.6 LTS (versions printed by the venv). Installed package = `/home/user/Sandflow-ai/sand3d/src/sand3d` (`diff -rq` found no differences).

## Sources (all local files, all opened; no web page opened)

| Path | What I took from it |
|---|---|
| `Sandflow-ai/sand3d/docs/api.md` (whole, 535 lines) | verb signatures, frame rules (rule 5, 6), joint semantics, export notes |
| `Sandflow-ai/sand3d/docs/guidelines.md` (whole) | 8 program rules; "one frame per joint"; build at rest |
| `docs/guides/index.md` | no guide covers joints/gears/export. Only `resolution` is relevant; I did not open it |
| `programs/washing_machine.py`, `programs/weight_stack.py`, `docs/examples/gate.py` | continuous/prismatic/revolute patterns, `seat`, `attach`/assembly anchors |
| `src/sand3d/parts/gear.py` | `gear` = involute, pitch r = m·t/2, tip r + m, root r − 1.25m, round `bore` only, no backlash, no undercut |
| `src/sand3d/urdf.py` | URDF writes `<visual>` only, `effort="0" velocity="0"`, `<mimic>` for `follows`; GLB puts joints in node extras |
| `leonidas/forge/facts/units.md`, `parts.csv`, `colors.md`, `gears_output.txt` | LDU facts, part bboxes, gear tip radii, LDraw colours |
| LDraw `parts/3701.dat`, `3705.dat`, `3647.dat`, `p/peghole.dat`, `p/connhole.dat`, `p/axle.dat`; `head -1` of every `parts/*.dat` | hole/axle cross-sections; check for straight 4L beams |

**Could not see:** no web sources. I did not use WebSearch because the local docs and the source code were enough. Physical part masses and real tolerances are not in any file here.

## Guide: a LEGO-true mechanism in sand3d

**Units.** Program in mm (the default). `export` writes metres to URDF and, in GLB, writes mm meshes under a root node with scale 0.001, Y-up (read from the GLB JSON). Name the LDraw facts once and derive everything else from them:
`LDU=0.4; STUD=20*LDU (8); PLATE=8*LDU (3.2); BRICK=24*LDU (9.6); HOLE_D=12*LDU (4.8); CBORE=(16*LDU, 2*LDU) (6.4 x 0.8, from peghole.dat ring r 8, 2 deep); AXLE_D=12*LDU; AXLE_ARM=4*LDU (1.6, axle.dat arms at +/-2)`; stud Ø12 LDU, 4 LDU tall.

**Parts.**
- Brick or plate: `box(n*STUD, m*STUD, BRICK)`, then studs with `at(cylinder("stud", 4.8, 1.6), on=grid(n, m, STUD, STUD), z=BRICK)` and `join`.
- Technic brick holes go on the side face, **midway between studs** and 10 LDU below the top: `hole(b, HOLE_D, on=grid(n-1,1,STUD,on=b.face("-Y").move(y=BRICK-4)), cbore=CBORE)`. The cbore is cut on the entry side only, so cut the far one with `pocket(circle(6.4), 0.8, on=…face("+Y")…)`.
- Liftarm: `extrude(slot(...))` with `hole` on `grid`.
- Axle: `extrude(name, rect(4.8,1.6)+rect(1.6,4.8), N*STUD, both=True)`. Profiles support `+`/`-`.
- Gear: `gear(name, t, module=1.0, width=STUD)`. Module 1 mm matches the LDraw rule (pitch r = 1.25·t LDU = 0.5·t mm). Tip radii: sand3d gives 5.0 mm (8t) and 13.0 mm (24t); LDraw gives 12.45 LDU = 4.98 mm and 32.402 LDU = 12.96 mm. `bore` is round only, so make an axle hole with `pocket(gear, cross, on=gear.face("top"))`. Centre distance = (t1+t2)/16 studs.

**Joints (guideline 8).** Use one frame `f = local(parent, x, y, z, rx=-90)` for both `at(child, on=f)` and `joint(name, child, f, kind="continuous")`. With `rx=-90` the extrusion's +Z becomes world +Y. `axis="normal"` = f's Z.
- Motor wheel or auger: `continuous`.
- Driven gear: `continuous` with `follows="motor", ratio=-t1/t2`. External mesh reverses the direction.
- Trapdoor: `revolute`, `range=(0, deg)`.
- Pusher or rack: `prismatic`, `range` in mm. A rack driven by a pinion: `follows` with ratio = π·m·t/360 mm per degree.
- Screw/auger nut: a turn plus a prismatic joint that follows it with `ratio=pitch/360`.
- Build at rest and `pose` only to show a state. You cannot pose a follower ("it follows 'motor' … pose 'motor'"). Posing motor to 30° put mesh_24 at −10.0 (trace).

**Groups.** `group(axle, gear)` is one rigid link. `assembly(name, …, **anchors)` is the root. `attach` adds deletable details. `seat(host, part)` cuts the bay a part sits in.

**Names.** Put the LDraw ID first, e.g. `"3701_technic_brick_1x4"`, `"3647_gear_8t"`. Names that start with a digit were accepted by sand3d, URDF and MuJoCo. Duplicate names are suffixed silently (`3705_axle_4_2` in URDF, `3705_axle_4.001` in GLB), so give each copy a unique name or use `copy(..., name={...})`.

**Export.** `export(root, "x.urdf")` writes a link per jointed part and `x_meshes/*.obj`. `export(root, "x.glb", trace=True)` writes the current pose, joints in node extras (`s3d_joint`, including `mimic`), and a JSON trace with bboxes and volumes.

## Test run (actually executed)

Files are in `/home/user/in-other-worlds/leonidas/breeder/forage/sand3d/`:
- `beam_axle_gear.py`: Technic Brick 1x4 (3701), two Axle 4 (3705) in the outer holes, an 8t (3647) on continuous joint `motor`, and a 24t (3648b) on `mesh_24` that follows at −1/3 with a 7.5° phase so a gap faces the 8t.
- Outputs: `beam_axle_gear.urdf`, `beam_axle_gear.glb`, `beam_axle_gear.trace.json`, `beam_axle_gear_meshes/`.
- Checks: `check_mesh.py`, `add_physics.py`, `coacd_beam.py`.

Build and export took 1.7 s wall. The "ERROR Draco/MeshOptimizer not available" lines are harmless because the files were written.

**What worked**
- All four meshes are watertight. Volumes: brick 2076.0 mm³, 8t 273.0, 24t 3444.8, axle 409.6.
- The URDF has 3 links, `motor` continuous, and `mesh_24` continuous with `<mimic multiplier="-0.333333333">`. Joint origins are at (±0.008, 0, 0.0056) m with rpy (−π/2, 0, 0).
- Gear interference was checked over a 0–45° motor sweep: 16 poses, Monte Carlo with 20k points per pose, generalized winding number. Worst overlap was about 0.03 mm³ (angles 3–9° and 36–42°). That is near zero; it fits a profile with no backlash and no undercut (explanation ASSUMED).
- MuJoCo 4.2 loaded the post-processed URDF. It turned the mimic into a `mjEQ_JOINT` equality with polycoef [0, −0.3333]. With implicitfast, kv=1e-4, joint damping 1e-7, gear and beam contacts excluded, and a 1 rev/s command: after 2.00 s, motor = 719.1° (720° commanded), mesh_24 = −239.6°, ratio −0.3333.

**Pitfalls (each seen in a run)**
1. Raw URDF in MuJoCo fails with: `mass and inertia of moving bodies must be larger than mjMINVAL`, `Element name '3647_gear_8t_on_axle'`. No `<inertial>` or `<collision>` is written. `add_physics.py` adds both: trimesh mass properties at ABS density 1050 kg/m³ (ASSUMED) give 8t+axle 0.717 g, 24t+axle 4.047 g, brick 2.180 g.
2. Mesh path: the URDF filename already contains `beam_axle_gear_meshes/`. Adding `<compiler meshdir=…>` doubles the path and the load fails. Leave meshdir unset.
3. The root link is fused into the world (nbody 3 = world + 2 gears), so the brick is static. Add a floating joint if the frame must move.
4. Convex hulls fill the holes: brick hull 2767.5 mm³ against 2076.0 solid. The axles then collide with the brick. ncon was 4–8 and the run went unstable (motor 100434° in 2 s, or NaN).
   - Fix: exclude those body pairs.
   - Or use CoACD: at threshold 0.05 it gave 18 parts in 4.9 s, all 3 hole centres open, 2185 mm³; at 0.02 it gave 117 parts in 18.3 s.
5. Gear-to-gear hull contact makes two overlapping discs and the run explodes. Couple gears by mimic/equality, not by tooth contact. Tooth-level decomposition was not tested.
6. Gram-scale bodies are too stiff for explicit Euler at the default 2 ms step: NaN at t = 0.0020 to 0.0100 even without contacts. Implicitfast was stable.
7. Hole Ø4.8 = axle Ø4.8, so the clearance is zero. Fine for looks; for collision, exclude the pair or decompose.
8. The 24t tip (r 13 mm) is bigger than the hole height (5.6 mm), so the gear hangs 7.33 mm below the brick bottom (trace bbox). Mount 24t+ gears higher.
9. The URDF writes `effort=0 velocity=0` and has no actuators. The arena has to add motors and limits.
10. Joint extras in the GLB are not physics-ready. The axis is reported in sand3d's frame while the scene is Y-up and mm × 0.001.
11. 3701 is modelled with a solid underside (no anti-stud tubes), so mass is overestimated (ASSUMED direction). LDraw has no thick straight 4L beam (only odd lengths plus 2L 43857), so "1x4 Technic beam" here means 3701 (3 holes). The 4L thin liftarm is 32449.
12. trimesh `contains` needs `rtree`, which is not installed. I used a numpy winding-number test instead, which took 2 m 56 s.

## Species → sand3d verbs

| Species | Verbs |
|---|---|
| Rotary pocket wheel (coin-op style) | `cylinder`, `pocket`/`hole` on `ring`, `pocket` axle cross, `joint continuous`, `gear`+`follows`, `seat` in base |
| Auger/screw feeder | `helix`+`wire` or `sweep` flight on `cylinder` (or `thread`), `join`, `joint continuous`; tube housing `tube`/`shell` |
| Star/paddle wheel | `box` vane `at(on=ring(n,r))`, `join`, `joint continuous` |
| Servo trapdoor/gate | `box`/`extrude`, `bbox` hinge edge, `joint revolute range` (sign of axis!) |
| Rack-and-pinion pusher | `gear`, rack teeth as `extrude(poly)` on `grid` (no rack verb), `joint prismatic` + `follows` (π·m·t/360 mm/deg) |
| Bucket elevator/chain | no chain verb: buckets `at(on=along(path))`, approximated by `prismatic`; links by `grid` |
| Hopper/globe | `revolve`/`sphere`+`shell(open=)`, `fill` for capacity volume, `sphere` on `scatter` for gumballs |
| Chute/ramp | `extrude`/`wedge`/`sweep`+`shell(open="top")`, `bend` |
| LEGO frame | `box`+stud `grid`+`join`, Technic `hole(cbore=)`, `slot` liftarms, `assembly` anchors |
