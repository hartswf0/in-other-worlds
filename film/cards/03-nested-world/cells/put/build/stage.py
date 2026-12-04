"""Stage contract constants (from ../../plan.json and ../../ref/geometry.json) and the start objects."""
import json, os
CELL=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); CARD=os.path.dirname(os.path.dirname(CELL))
P=json.load(open(os.path.join(CARD,'plan.json')))['stage_contract']
W=H=960; FPS=24
PAPER=tuple(P['paper']); BLACK=tuple(P['black']); OCHRE=tuple(P['ochre'])
INNER=tuple(json.load(open(os.path.join(CARD,'ref','geometry.json')))['colours']['inner_paper'])
T=tuple(P['rest_figure']['tangent_point']); RR=P['rest_figure']['radii']
RB,RH,RO,RM=RR['black'],RR['hollow'],RR['ochre'],RR['middle']
CX=T[0]
CLOSE_K=1.7; CLOSE_C=(440.0,370.0)      # CLOSE station: 1.7x about this declared stage point
def start_objects(ochre_pos):
    return [
     {'id':'stage','kind':'stage','r':1e9,'colour':list(PAPER),'host':None,'owner':'stage','state':'fixed','pos':[CX,T[1]]},
     {'id':'black','kind':'disc','r':RB,'colour':list(BLACK),'host':None,'owner':'stage','state':'fixed','pos':[CX,T[1]-RB]},
     {'id':'hollow','kind':'hollow','r':RH,'colour':list(PAPER),'host':'black','owner':'black','state':'resting','pos':[CX,T[1]-RH]},
     {'id':'ochre','kind':'disc','r':RO,'colour':list(OCHRE),'host':None,'owner':'stage','state':'idle','pos':list(ochre_pos)},
     {'id':'middle','kind':'hollow','r':RM,'colour':list(INNER),'host':'ochre','owner':'ochre','state':'resting','pos':[ochre_pos[0],ochre_pos[1]+RO-RM]},
     {'id':'hand','kind':'hand','r':0.0,'colour':None,'host':None,'owner':'hand','state':'fixed','pos':[0.0,0.0]},
    ]
