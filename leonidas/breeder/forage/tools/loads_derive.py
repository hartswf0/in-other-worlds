import math
# Medium angular model (Pybricks motor_data.py points)
g=9.81/100/1000
tau_x=1018.64*g; i_x=0.51; w_x=4.6; i_0=0.09; w_0=16.6
Kt=tau_x/(i_x-i_0); ts=Kt*i_0; RKe=Kt*(w_x-w_0)/(-tau_x); Ke=7.2/(w_0+RKe/Kt*ts); R=RKe*Ke
for V in (7.2,7.5,9.0): print(f"M-angular V={V}: Kt*V/R={Kt*V/R*100:.1f} Ncm (motor side), shaft={(Kt*V/R-ts)*100:.1f} Ncm")
# Axle cross section from p/axle.dat: 12 LDU across, arm half-width 2 LDU; 1 LDU=0.4 mm
h=12*0.4; b=4*0.4
I=b*h**3/12+h*b**3/12-b**4/12; Z=I/(h/2)
sig=5000*6.894757e-3  # 5000 psi in MPa
M=sig*Z
print(f"axle I={I:.2f} mm^4 Z={Z:.2f} mm^3 sigma={sig:.1f} MPa M_yield={M:.0f} N.mm")
for L in (4,8,16): print(f"  cantilever overhang {L} mm: F_yield={M/L:.1f} N, F_SF2={M/2/L:.1f} N")
beta=0.249; J=2*beta*h*b**3; tau_y=sig/math.sqrt(3); T=tau_y*J/b
print(f"axle torsion approx J={J:.2f} mm^4 tau_y={tau_y:.1f} MPa T_yield={T:.0f} N.mm = {T/10:.1f} Ncm")
# gear tooth force, pitch radius 0.5*t mm (units.md rule)
for t in (8,12,16,24,40):
    r=0.5*t
    print(f"gear {t}t r={r} mm: F at 4 Ncm={40/r:.1f} N, at 9 Ncm={90/r:.1f} N, at 13.8 Ncm={138/r:.1f} N")
print("8t fail 12 Ncm -> F=",120/4,"N ; 20 Ncm ->",200/4,"N")
m=4/3*math.pi*0.8**3*1.2; print(f"ball 16 mm @1.2 g/cc: {m:.2f} g, {m*9.81/1000:.4f} N; 150 balls {150*m*9.81/1000:.2f} N")
