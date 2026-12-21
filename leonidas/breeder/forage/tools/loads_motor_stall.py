import math
def rpm(r): return r/60*2*math.pi
def m(name,V,tau_x,i_x,w_x,i_0,w_0,tau_0=0):
    Kt=(tau_x-tau_0)/(i_x-i_0); tau_s=Kt*i_0-tau_0
    RKe=Kt*(w_x-w_0)/(tau_0-tau_x); Ke=V/(w_0+RKe/Kt*(tau_0+tau_s)); R=RKe*Ke
    motor_stall=Kt*V/R; shaft_stall=motor_stall-tau_s
    print(f"{name:20s} V={V} Kt={Kt:.4f} R={R:.2f} friction={tau_s*100:.2f}Ncm stall(shaft)={shaft_stall*100:.1f}Ncm noload={w_0*60/2/math.pi:.0f}rpm I_stall={V/R:.2f}A")
g=9.81/100/1000
m("technic_m_angular",7.2,1018.64*g,0.51,4.6,0.09,16.6)
m("technic_l_angular",7.2,1018.64*g,0.53,12.7,0.1,16.6)
m("technic_s_angular",6,318.24*g,0.22,5.5,0.05,13.3)
m("technic_l(88013)",9,0.0881,0.52,rpm(198),0.12,rpm(315))
m("technic_xl(88014)",9,0.0881,0.47,rpm(198),0.06,rpm(330))
