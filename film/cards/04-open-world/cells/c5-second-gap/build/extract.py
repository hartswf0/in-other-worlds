"""Decode the two source clips to PNG frames under sources/c5-second-gap (git-ignored)."""
import os,subprocess
from common import *
for name,path,n in (('boy',BOY,None),('el',EL,120)):
    d=os.path.join(SRC,name); os.makedirs(d,exist_ok=True)
    if len(os.listdir(d))<50:
        subprocess.check_call(['ffmpeg','-v','error','-i',path]+(['-frames:v',str(n)] if n else [])+['-start_number','1',os.path.join(d,'f%04d.png')])
