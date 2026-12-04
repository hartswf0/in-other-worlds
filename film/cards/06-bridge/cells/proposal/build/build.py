"""Rebuild cell B (proposal) from the source clip: python3 build/build.py
Needs sources/proposal/cm/NNNN.png, cm.wav and sources/proposal/fundo/NNNN.png (ffmpeg -i <clips>/3a48bbc4-5fc6-51e8-9958-22c51ab9e758.mp4 fundo/%04d.png) (ffmpeg -i <clips>/c3c494ef-dcb3-5ef5-8705-a1dd1b3bce5b.mp4 cm/%04d.png ; -ac 1 -ar 48000 cm.wav)."""
import subprocess, sys, os
H = os.path.dirname(os.path.abspath(__file__))
for s in ('cut_hand.py', 'morph.py', 'render.py', 'atlas.py'): subprocess.run([sys.executable, os.path.join(H, s)], check=True)
