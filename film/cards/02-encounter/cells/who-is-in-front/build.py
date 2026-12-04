#!/usr/bin/env python3
"""build.py - rebuilds the scene from the archive cache: extract -> cut -> sim -> render -> sound -> verify.
Outputs clip.mp4 (= scene.mp4), trace.json, proof.json, coordination.json, layers/, sheet.jpg."""
import subprocess, sys, os, shutil
H=os.path.dirname(os.path.abspath(__file__)); B=os.path.join(H,'build')
subprocess.check_call(['sh',os.path.join(B,'extract.sh')])
for s in ('cut.py','sim.py','render.py','sound.py','verify.py','sheet.py'):
    subprocess.check_call([sys.executable,os.path.join(B,s)])
shutil.copyfile(os.path.join(H,'clip.mp4'),os.path.join(H,'scene.mp4'))
