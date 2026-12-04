"""ring.py -- the plan-view ring of card 04, rasterised from ref/geometry.json at any scale, as separate pieces.
Written by cell c5-second-gap (plan.json shared_handoffs.ring); editor and other cells import a copy.
HANDMADE in code; every number comes from ref/geometry.json (measured on ref/card.png).

  pieces(P, centre=(480,480), size=960, ss=2, dx_left=0, dx_right=0, focus=None)
      -> dict of float32 alpha masks (size x size, 0..1): 'upper', 'lower', 'left', 'right'
         P = screen px per card px. The ring's centre (card 180.5,153.5) is placed at `centre`,
         or, if focus=(card_x,card_y) is given, that card point is placed at `centre`.
         'upper' and 'lower' are the two arcs left when the equatorial band (card rows 144-166) is taken out;
         'left' and 'right' are the pieces of ring inside that band (the gap pieces), displaced by dx_left / dx_right screen px.
  gap_rect(P, side, centre, focus) -> (x0,y0,x1,y1) screen rectangle of a gap (the band crossed with the flank's x-extent)
  draw(bg_rgb, masks, tex=None, order=('upper','lower','left','right')) -> RGB uint8, green paper (wall.py fibre) through the masks
IDs are stable: 'left' is the left gap piece, 'right' the right one, whatever their displacement."""
import json,os,numpy as np,cv2
_here=os.path.dirname(os.path.abspath(__file__))
def _geom():
    for up in ('..','../..','../../..'):
        p=os.path.join(_here,up,'ref','geometry.json')
        if os.path.exists(p): return json.load(open(p))
    raise IOError('ref/geometry.json not found')
G=_geom(); O=G['outer_ellipse']; I=G['inner_ellipse']; ROWS=G['gap']['rows_empty']
OCX,OCY,OA,OB=O['cx'],O['cy'],O['w']/2.0,O['h']/2.0
ICX,ICY,IA,IB=(I['x0']+I['x1']+1)/2.0,(I['y0']+I['y1']+1)/2.0,I['w']/2.0,I['h']/2.0
BAND=(ROWS[0],ROWS[1]+1)            # card y: [144,167)
def _ring(cx,cy): return (((cx-OCX)/OA)**2+((cy-OCY)/OB)**2<=1)&(((cx-ICX)/IA)**2+((cy-ICY)/IB)**2>1)
def pieces(P,centre=(480,480),size=960,ss=2,dx_left=0.0,dx_right=0.0,focus=None):
    fx,fy=focus if focus else (OCX,OCY); n=size*ss
    ys,xs=np.mgrid[0:n,0:n].astype(np.float32); xs=(xs+0.5)/ss; ys=(ys+0.5)/ss
    def card(dx): return (xs-centre[0]-dx)/P+fx,(ys-centre[1])/P+fy
    cx,cy=card(0); ring=_ring(cx,cy); band=(cy>=BAND[0])&(cy<BAND[1])
    out={'upper':ring&(cy<BAND[0]),'lower':ring&(cy>=BAND[1])}
    cxl,cyl=card(dx_left); out['left']=_ring(cxl,cyl)&(cyl>=BAND[0])&(cyl<BAND[1])&(cxl<OCX)
    cxr,cyr=card(dx_right); out['right']=_ring(cxr,cyr)&(cyr>=BAND[0])&(cyr<BAND[1])&(cxr>=OCX)
    return {k:cv2.resize(v.astype(np.float32),(size,size),interpolation=cv2.INTER_AREA) for k,v in out.items()}
def gap_rect(P,side,centre=(480,480),focus=None):
    fx,fy=focus if focus else (OCX,OCY)
    y0=(BAND[0]-fy)*P+centre[1]; y1=(BAND[1]-fy)*P+centre[1]
    if side=='right': a,b=I['x1']+1,O['x1']+1
    else: a,b=O['x0'],I['x0']
    return ((a-fx)*P+centre[0],y0,(b-fx)*P+centre[0],y1)
def draw(bg,masks,tex=None,order=('upper','lower','left','right')):
    import wall as W
    if tex is None:
        t=W.wall_rgba(1.0)[70:860,60:850,:3]; tex=cv2.resize(t,(bg.shape[1],bg.shape[0]),interpolation=cv2.INTER_CUBIC)
    fr=bg.copy()
    for k in order:
        a=masks[k]
        if a.max()<=0: continue
        fr=W.over(fr,np.dstack([tex,a]).astype(np.float32))
    return fr
if __name__=='__main__':
    import sys, wall as W
    m=pieces(4.4); cv2.imwrite(sys.argv[1] if len(sys.argv)>1 else 'ring_test.png',draw(W.paper(),m)[...,::-1]); print({k:float(v.sum()) for k,v in m.items()},gap_rect(4.4,'right'))
