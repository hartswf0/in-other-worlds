"""The one handmade law of the stage (plan.json stage_contract.law), as code.
Every nested circle hangs from its host's centre at distance L = R_host - r and is a damped pendulum
about it. The contact is one-sided, as it is for a disc lying inside a ring: the circle may be nearer
the host centre than L (slack: it falls freely) but never farther (taut: it is a pendulum on the wall).
Stepped at 24 ticks/s with SUB substeps (position Verlet + distance projection). Nothing else moves discs."""
import math
FPS=24; SUB=16; G=1500.0            # px/s^2, stage px
AIR=0.25; WALL=3.0                  # velocity damping rates (1/s): slack, and taut on the wall
def step_node(pos, prev, host_pos, L, h):
    """one substep for one hanging circle. returns (pos, prev, taut, impact_speed)."""
    dx=pos[0]-host_pos[0]; dy=pos[1]-host_pos[1]
    taut_before = math.hypot(dx,dy) >= L-1e-6
    c = (WALL if taut_before else AIR)*h
    nx = pos[0] + (pos[0]-prev[0])*(1-c)
    ny = pos[1] + (pos[1]-prev[1])*(1-c) + G*h*h
    dx=nx-host_pos[0]; dy=ny-host_pos[1]; d=math.hypot(dx,dy)
    taut=False; impact=0.0
    if d>L:
        ux,uy=dx/d,dy/d
        vr=((nx-pos[0])*ux+(ny-pos[1])*uy)/h      # outward radial speed about to be killed
        nx=host_pos[0]+ux*L; ny=host_pos[1]+uy*L
        taut=True; impact=max(0.0,vr)
    return (nx,ny),(pos[0],pos[1]),taut,impact
def rest_point(host_pos, L): return (host_pos[0], host_pos[1]+L)
