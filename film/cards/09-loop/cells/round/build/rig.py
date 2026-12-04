#!/usr/bin/env python3
"""B23 Spine Runtime, as a small Python runtime (no Spine engine, no mesh skinning, no atlas).
Skeleton: heel -> hand -> pencil. Slots: heel, fingers, pencil, thumb (pencil over fingers, under thumb/index).
Two-bone IK (hand, pencil) from the wrist to the pencil point, with joint limits -> a bounded workspace.
Clips: dot, draw, lift_replant, hesitate, drag, hold, withdraw; mixed through a transition table.
All geometry in sheet px; angles in radians, y down."""
import math, json, numpy as np
K = 4.27                                   # sheet px per source px
G_T_SRC = math.hypot(152 - 192, 127 - 112)
SKELETON = {
    "skeleton": {"name": "hand-1940", "units": "sheet px", "source": "Caught Mapping (1940) clip c3c494ef, frames 1-116", "scale_from_source_px": K},
    "bones": [
        {"name": "heel", "parent": None, "length": K * math.hypot(10, 58), "rest_rotation": math.atan2(-58, -10),
         "root_rotation_psi": "within +-50 degrees; set at each plant, and (r1) pivots about the planted heel at most 3 degrees per frame while drawing when the target is out of reach"},
        {"name": "hand", "parent": "heel", "length": K * 98.0, "rest_rotation": math.pi,
         "limit": [math.pi - math.radians(26), math.pi + math.radians(26)]},
        {"name": "pencil", "parent": "hand", "length": K * G_T_SRC, "rest_relative": math.atan2(15, -40) - math.pi,
         "limit_relative": [math.atan2(15, -40) - math.pi - math.radians(45), math.atan2(15, -40) - math.pi + math.radians(17)]}],
    "slots": [   # draw order, back to front
        {"name": "heel", "bone": "heel", "attachment": "seq:heel"},
        {"name": "fingers", "bone": "hand", "attachment": "seq:hand_below_pencil_axis"},
        {"name": "pencil", "bone": "pencil", "attachment": "seq:pencil"},
        {"name": "thumb", "bone": "hand", "attachment": "seq:hand_above_pencil_axis (index finger and thumb web in this footage)"}],
    "ik": [{"name": "point", "bones": ["hand", "pencil"], "target": "nib", "bend": +1}],
    "attachments": {"sequence": "source frames 1..116, ping-pong, one source frame per film frame",
                    "anchors": "heel: G_f+(108,58) -> heel origin; hand: G_f -> grip; pencil: T_f -> point, rotated by bone angle minus its own source angle"},
    "animations": {
        "dot": {"frames": 18, "r1": "8 down + 10 bearing down", "what": "point comes down on X and bears down"},
        "draw": {"frames": "until reach strain or phase 2pi", "what": "target driven by the ring oscillator's velocity; nib follows through the spring"},
        "lift_replant": {"frames": 14, "what": "point lifts (sin^3 rise, 120 sheet px), hand re-poses in joint space, heel glides to the new plant, point returns to the end of the line", "elided": "the two largest re-orientations run 6 frames up, hard cut, 6 frames down (12 film frames standing for 26); the pose is discontinuous across those cuts by design"},
        "hesitate": {"frames": 16, "what": "point lifts a little, leans toward the first dot, comes back down"},
        "drag": {"frames": "14+", "what": "point pulled across into the first dot, bearing down"},
        "hold": {"frames": 5, "what": "point rests in the dot"},
        "withdraw": {"frames": 18, "what": "lift and leave to the right"}},
    "transitions": {   # from -> to : mix frames (smootherstep weight on plant, point and lift)
        "dot>draw": 3, "draw>lift_replant": 3, "lift_replant>draw": 3, "draw>hesitate": 3,
        "hesitate>drag": 3, "drag>hold": 2, "hold>withdraw": 3, "hesitate>lift_replant": 3, "lift_replant>drag": 3}
}
B = {b["name"]: b for b in SKELETON["bones"]}
L0, L1, L2 = B["heel"]["length"], B["hand"]["length"], B["pencil"]["length"]
PHI0 = B["heel"]["rest_rotation"]
A1_LO, A1_HI = B["hand"]["limit"]
REL_LO, REL_HI = B["pencil"]["limit_relative"]
REL_REST = B["pencil"]["rest_relative"]

def smoother(u):
    u = min(1.0, max(0.0, u)); return u * u * u * (u * (6 * u - 15) + 10)

def wrist(P, psi=0.0):
    return (P[0] + L0 * math.cos(PHI0 + psi), P[1] + L0 * math.sin(PHI0 + psi))

def fk(P, a1, rel, psi=0.0):
    """a1 is the hand bone's world angle; psi is the root (heel) rotation set at each plant."""
    W = wrist(P, psi)
    G = (W[0] + L1 * math.cos(a1), W[1] + L1 * math.sin(a1))
    a2 = a1 + rel
    T = (G[0] + L2 * math.cos(a2), G[1] + L2 * math.sin(a2))
    return W, G, T, a2

def ik(P, N, psi=0.0):
    """two-bone analytic IK with joint limits. Returns (a1 world, rel, tip, clamped?)."""
    W = wrist(P, psi)
    dx, dy = N[0] - W[0], N[1] - W[1]
    d = math.hypot(dx, dy)
    dc = min(max(d, abs(L1 - L2) + 1.0), L1 + L2 - 1.0)
    ang = math.atan2(dy, dx)
    c = (L1 * L1 + dc * dc - L2 * L2) / (2 * L1 * dc)
    a1 = ang + math.acos(max(-1.0, min(1.0, c)))            # bend +1 (matches the rest pose)
    Gx, Gy = W[0] + L1 * math.cos(a1), W[1] + L1 * math.sin(a1)
    tx, ty = W[0] + dc * math.cos(ang), W[1] + dc * math.sin(ang)
    a2 = math.atan2(ty - Gy, tx - Gx)
    rel = (a2 - a1 + math.pi) % (2 * math.pi) - math.pi
    loc = (a1 - psi) % (2 * math.pi)                          # hand angle relative to the root
    locc = min(max(loc, A1_LO), A1_HI); relc = min(max(rel, REL_LO), REL_HI)
    _, _, T, _ = fk(P, locc + psi, relc, psi)
    clamped = (abs(locc - loc) > 1e-9) or (abs(relc - rel) > 1e-9) or abs(dc - d) > 1e-9
    return locc + psi, relc, T, clamped

def inside(P, N, tol=0.5, psi=0.0):
    _, _, T, _ = ik(P, N, psi)
    return math.hypot(T[0] - N[0], T[1] - N[1]) < tol

def tip_offset(a1, rel, psi=0.0):
    _, _, T, _ = fk((0.0, 0.0), a1 + psi, rel, psi); return T

def workspace_extent(n=60):
    pts = np.array([tip_offset(A1_LO + (A1_HI - A1_LO) * i / (n - 1), REL_LO + (REL_HI - REL_LO) * j / (n - 1))
                    for i in range(n) for j in range(n)])
    W = wrist((0.0, 0.0)); r = np.hypot(pts[:, 0] - W[0], pts[:, 1] - W[1])
    return dict(reach_min=float(r.min()), reach_max=float(r.max()),
                span_x=float(np.ptp(pts[:, 0])), span_y=float(np.ptp(pts[:, 1])),
                note="measured on the rig: distances wrist->point over the whole joint-limit grid, sheet px")

if __name__ == '__main__':
    print(json.dumps(workspace_extent(), indent=1)); print(L0, L1, L2)
