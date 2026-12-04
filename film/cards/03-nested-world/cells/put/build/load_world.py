"""Loader for the persistent consequence of cell 'put'. Cells refuse and turn and the end card start from this.
usage: from load_world import load; world, sha = load()   # raises if the bytes differ from world.sha256"""
import hashlib, json, os
CELL=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(path=None):
    path=path or os.path.join(CELL,'world.json'); b=open(path,'rb').read(); h=hashlib.sha256(b).hexdigest()
    want=open(os.path.join(CELL,'world.sha256')).read().split()[0]
    if h!=want: raise ValueError('world.json bytes differ from world.sha256: %s != %s'%(h,want))
    return json.loads(b),h
