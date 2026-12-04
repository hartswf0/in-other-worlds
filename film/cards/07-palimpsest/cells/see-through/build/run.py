import json,os,sys,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import ops
CELL=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.dirname(CELL)),'sources/see-through/work')
t=time.time(); ops.run(json.load(open(os.path.join(CELL,'ledger.json'))),W,sys.argv[2].split(',') if len(sys.argv)>2 else None); print('done',W,round(time.time()-t,1),'s')
