"""B32 forward-kinematic hand. Joint graph in source px of Wallops frame 598 (layers/hand_rig.json):
root -> wrist (forearm bone) -> {knuckle -> finger_tip (finger group), thumb_base -> thumb_tip (thumb)}.
A pose is (root_pos, root_angle, wrist, pinch). Every part's global 3x3 matrix is the product of its
ancestors' local matrices; nothing is placed by hand in screen space."""
import json, math, os, numpy as np
CELL=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RIG=json.load(open(os.path.join(CELL,'layers','hand_rig.json')))
J={k:np.array(v,float) for k,v in RIG['joints_src_px'].items()}
SCALE=1.0                       # source px -> stage px
GRIP_BACK=14.0                   # grip anchor: this far back from the thumb tip along the thumb bone (src px)
def T(v): m=np.eye(3); m[0,2],m[1,2]=v[0],v[1]; return m
def R(a): c,s=math.cos(a),math.sin(a); m=np.eye(3); m[0,0],m[0,1],m[1,0],m[1,1]=c,-s,s,c; return m
def S(k): m=np.eye(3); m[0,0]=m[1,1]=k; return m
def about(p,a): return T(p)@R(a)@T(-p)
def _closed_angles():
    tb,tt,k,ft=J['thumb_base'],J['thumb_tip'],J['knuckle'],J['finger_tip']
    r1=np.linalg.norm(tt-tb); r2=np.linalg.norm(ft-k); d=np.linalg.norm(k-tb)
    a=(r1*r1-r2*r2+d*d)/(2*d); h=math.sqrt(r1*r1-a*a); e=(k-tb)/d; n=np.array([-e[1],e[0]])
    ang=lambda v: math.atan2(v[1],v[0])
    wrap=lambda x:(x+math.pi)%(2*math.pi)-math.pi
    sols=[(wrap(ang(X-tb)-ang(tt-tb)), wrap(ang(X-k)-ang(ft-k))) for X in (tb+a*e+h*n, tb+a*e-h*n)]
    return min(sols,key=lambda s_:abs(s_[0])+abs(s_[1]))
A_MEET,B_MEET=_closed_angles()   # pose where the two tips coincide (16, 48 deg): too deep a curl for this drawing
A_CLOSED,B_CLOSED=math.radians(-8.0),math.radians(45.0)  # authored grip: thumb pad in front of the disc edge, finger tip behind it
u=(J['thumb_tip']-J['thumb_base']); GRIP_SRC=J['thumb_tip']-GRIP_BACK*u/np.linalg.norm(u)
BONES=[('forearm','root','wrist','forearm'),('palm_k','wrist','knuckle','palm'),('palm_t','wrist','thumb_base','palm'),
       ('thumb','thumb_base','thumb_tip','thumb'),('fingers','knuckle','finger_tip','fingers')]
def matrices(root_pos, root_angle, wrist, pinch):
    """pinch: 0 closed (tips meet), 1 = the source pose, >1 wider. returns {part: 3x3 src->stage}."""
    Mf=T(root_pos)@R(root_angle)@S(SCALE)@T(-J['root'])
    Mp=Mf@about(J['wrist'],wrist)
    Mt=Mp@about(J['thumb_base'],A_CLOSED*(1-pinch))
    Mg=Mp@about(J['knuckle'],B_CLOSED*(1-pinch))
    return {'forearm':Mf,'palm':Mp,'thumb':Mt,'fingers':Mg}
def ap(M,p): v=M@np.array([p[0],p[1],1.0]); return v[:2]
def joints_world(M):
    return {'root':ap(M['forearm'],J['root']),'wrist':ap(M['forearm'],J['wrist']),'wrist_p':ap(M['palm'],J['wrist']),
            'knuckle':ap(M['palm'],J['knuckle']),'knuckle_g':ap(M['fingers'],J['knuckle']),
            'thumb_base':ap(M['palm'],J['thumb_base']),'thumb_base_t':ap(M['thumb'],J['thumb_base']),
            'thumb_tip':ap(M['thumb'],J['thumb_tip']),'finger_tip':ap(M['fingers'],J['finger_tip']),'grip':ap(M['thumb'],GRIP_SRC)}
def bone_lengths(M):
    w=joints_world(M); out={}
    for name,a,b,part in BONES: out[name]=float(np.linalg.norm(ap(M[part],J[b])-ap(M[part],J[a])))
    out['_wrist_gap']=float(np.linalg.norm(w['wrist']-w['wrist_p']))
    out['_knuckle_gap']=float(np.linalg.norm(w['knuckle']-w['knuckle_g']))
    out['_thumb_base_gap']=float(np.linalg.norm(w['thumb_base']-w['thumb_base_t']))
    return out
def root_for_grip(target, root_angle, wrist, pinch):
    """FK has no solver: the root translation is the one free vector, so set it to land the grip on target."""
    M=matrices((0,0),root_angle,wrist,pinch); g=ap(M['thumb'],GRIP_SRC); return (target[0]-g[0],target[1]-g[1])
