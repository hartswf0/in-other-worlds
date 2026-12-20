# CLAIMS · first fight (rev A), highest rung per property

Rungs: R0 assumed · R1 proved over the model (`antt check src`, fresh cache, exit 0) · R2 file checked by Rattle · R3 simulated · R4 built.

| ID | Highest rung | What exactly holds | Open goals / limits |
|---|---|---|---|
| T1 one per coin | **R1** | `t1_out_le_coins`: for every event list from `fresh n`, out ≤ coins. `t1_exactly_one`: from rest (pawl down, pocket empty, hopper = h+1), coin then p detents (p ≥ 1) gives out + 1, hopper h, pawl down. Falsifier F1 rejected. | Only for the state machine in `Dispenser.antt`, which assumes pocket capacity 1, no ball path but the pocket, shake/tilt change nothing. Not tied to the .mpd (no R2). |
| T2 no free ball | **R1** | `t2_pawl_blocks`, `t2_back_no_ball` (any number of back turns from any state: out and hopper unchanged), `t2_no_coin_no_change` (from rest, any coin-free event list leaves the state unchanged). Falsifier F2 rejected. | Same model assumptions. Reach-in through the chute is not modelled. |
| T3 single file, one per pocket | **R1** (geometry box), **R3 contradicts the mechanism** | For every integer d in [35, 40] LDU with c = 8: pocket 60×48×50 fits one and not two; feed 60×50 is single file. Falsifier F3 rejected. Constants match the file (by `tools/interference.py`, informal). | Static only. R3: 11/200 jams, 7 of them the 2nd ball wedged between the trailing arm tip and the right wall. Missing statement: no wedge between sweep circle and wall. Real d between integers is covered by a monotonicity argument written in the file, not proved. |
| T4 no bridging | none (stub) | — | `spec/stubs`: hole. |
| T5 no interference | informal box check on the file | 0 box violations, 0 sweep violations, smallest margin 0.85 LDU (floor studs) | Not R1, not R2. |
| T6 connected | none (stub) | — | The right-wall column hangs from the tube cap; not checked. |
| T7 gear train | **R1** for (a); (b), (c) arithmetic on R0 | (a) no on-grid single spur stage from {8,16,24,40} gives t2 = 4·t1, so a 4-pocket wheel cannot get one pocket per crank turn that way; F7 rejected. (b) worm + 24t: 6 crank turns per pocket. | Worm pitch radius 10 LDU and the 40-LDU worm distance are **R0**. The worm is not in the .mpd yet. |
| T8 build order | none (stub) | — | — |
| T9 stable | none (stub) | — | — |
| T10 coin gate | none (stub) | — | No coin mechanism yet. |
| Dispense cycle | **R3** | 189 / 200 single cycles OK (94.5 %, 95 % CI [90.4, 96.9]); jam 11 (5.5 % [3.1, 9.6]); double 0, zero 0 ([0, 1.9] each). Seeds 1000–1199, MuJoCo 4.2.0, approximations in `sim/scene.py`. | Not R4. Jam threshold 0.05 N·m and μ = 0.40 are R0. |

R2 is **not reached**: no Rattle bootstrap on this machine (15 GiB, 4 cores). R4 is **not reached**: nothing was built.
