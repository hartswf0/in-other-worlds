import subprocess,os,sys
from common import *
n=sys.argv[1] if len(sys.argv)>1 else '24'
subprocess.check_call(['ffmpeg','-v','error','-y','-i',os.path.join(CELL,'clip.mp4'),'-vf',"select='not(mod(n\\,%d))',scale=320:320,tile=6x%d"%(231//int(n)+1, (int(n)+5)//6),'-frames:v','1','-q:v','4',os.path.join(CELL,'sheet.jpg')])
