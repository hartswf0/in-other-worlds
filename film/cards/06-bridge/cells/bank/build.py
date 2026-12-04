"""Cell A entry point. Reruns the whole cell: frames -> cut-outs -> scene -> ledger -> proofs."""
import subprocess, sys, os
H=os.path.dirname(os.path.abspath(__file__)); S=os.path.join(H,'..','..','sources','bank'); C='/home/user/hartswf0/cineosis-lab/lab/clips/'
os.makedirs(S+'/shoes',exist_ok=True); os.makedirs(S+'/log',exist_ok=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',C+'f97abd9f-8945-512b-adb5-dbf462ac3a40.mp4','-fps_mode','passthrough',S+'/shoes/%04d.png'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',C+'0f8a091e-f966-5adb-831a-d3ad8f0eea94.mp4','-fps_mode','passthrough','-start_number','0',S+'/log/%04d.png'],check=True)
for s in ('cut_feet.py','build.py','copy_layers.py','make_ledger.py','proof.py'): subprocess.run([sys.executable,os.path.join(H,'build',s)],check=True)
