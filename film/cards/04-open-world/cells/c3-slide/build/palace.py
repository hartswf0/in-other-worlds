"""S203 Reconfigurable Activity Palace, run on this film's one wall.
Typed records: module, connection, activity request, occupancy, spatial constraint, configuration.
The model is independent of the renderer: render.py asks it for permission for every frame it draws."""
from dataclasses import dataclass, field
MODULES={'flat':{'kind':'standing wall','moves':False},
         'panel_R':{'kind':'door-wide panel, right flank','moves':True,'width_wall_px':280},
         'panel_L':{'kind':'door-wide panel, left flank','moves':True,'width_wall_px':280},
         'track_R':{'kind':'track','axis':'x'},'track_L':{'kind':'track','axis':'x'},
         'stop_R':{'kind':'stop','at_travel':1.0},'stop_L':{'kind':'stop','at_travel':1.0}}
CONNECTIONS=[('panel_R','flat','uncut paper until cut free'),('panel_R','track_R','rides'),('track_R','stop_R','ends at'),
             ('panel_L','flat','uncut paper until cut free'),('panel_L','track_L','rides'),('track_L','stop_L','ends at')]
CONSTRAINTS={'C1':'a panel moves only along its track (no vertical travel, no rotation)',
             'C2':'a panel cannot pass its stop (0 <= travel <= 1, with 3% tolerance for the measured rebound)',
             'C3':'a panel cannot leave the flat before it is cut free',
             'C4':'it is cut free only by the activity request: a knock was heard AND the show of hands passed',
             'C5':'the flat itself never moves',
             'C6':'the left flank is not opened before the right (nobody has asked there; it is opened second, unasked)',
             'C7':'an opening is occupied only by bodies passing; nothing is stored in it'}
@dataclass
class Request: knock:bool=False; vote_passed:bool=False
@dataclass
class State:
    request:Request=field(default_factory=Request)
    cut_free:dict=field(default_factory=lambda:{'panel_R':False,'panel_L':False})
    travel:dict=field(default_factory=lambda:{'panel_R':0.0,'panel_L':0.0})   # fraction of track
    dy:dict=field(default_factory=lambda:{'panel_R':0.0,'panel_L':0.0})
    flat_offset:float=0.0
    stored_in_opening:int=0
class Forbidden(Exception): pass
def cut_free(s,panel):
    if not (s.request.knock and s.request.vote_passed): raise Forbidden('C4: no knock+vote, the panel may not be cut free')
    s.cut_free[panel]=True
def slide(s,panel,travel,dy=0.0):
    if not s.cut_free[panel]: raise Forbidden('C3: %s slid before being cut free'%panel)
    if abs(dy)>1e-6: raise Forbidden('C1: %s left its track'%panel)
    if travel<-0.03 or travel>1.03: raise Forbidden('C2: %s passed its stop (travel %.3f)'%(panel,travel))
    if panel=='panel_L' and s.travel['panel_R']<0.97: raise Forbidden('C6: left flank before right')
    s.travel[panel]=travel
def configuration(s):
    r=s.travel['panel_R']; l=s.travel['panel_L']
    if s.flat_offset!=0: return 'flat moved'
    if s.stored_in_opening: return 'opening used as storage'
    if r<=0.005 and l<=0.005: return 'shut'
    if l<=0.005: return 'right flank open' if r>=0.97 else 'right flank opening'
    if r>=0.97: return 'both flanks open' if l>=0.97 else 'left flank opening, right open'
    return 'left open, right not'
PERMITTED={'shut','right flank opening','right flank open','left flank opening, right open','both flanks open'}
def enumerate_configurations():
    """every combination of (request, cut state, panel positions shut/mid/open, flat moved or not): which are permitted"""
    out=[]
    for knock in (0,1):
     for vote in (0,1):
      for cr in (0,1):
       for cl in (0,1):
        for r in (0.0,0.5,1.0):
         for l in (0.0,0.5,1.0):
          for flat in (0.0,5.0):
            why=[]
            if (cr or cl) and not (knock and vote): why.append('C4')
            if r>0 and not cr: why.append('C3')
            if l>0 and not cl: why.append('C3')
            if l>0 and r<0.97: why.append('C6')
            if flat: why.append('C5')
            s=State(); s.travel={'panel_R':r,'panel_L':l}; s.flat_offset=flat
            out.append({'knock':knock,'vote':vote,'cut_R':cr,'cut_L':cl,'R':r,'L':l,'flat_moved':bool(flat),'name':configuration(s),'permitted':not why,'violates':sorted(set(why))})
    return out
