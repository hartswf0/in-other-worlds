import subprocess,os
from common import *
subprocess.check_call(['ffmpeg','-v','error','-y','-i',os.path.join(CELL,'clip.mp4'),'-vf',"select='not(mod(n\\,7))',scale=240:240,tile=8x4",'-frames:v','1','-q:v','5',os.path.join(CELL,'sheet.jpg')])
