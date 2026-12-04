"""Cell haul entry point. Needs cells/bank/feet and cells/proposal/layers/hand. Reruns: simulation -> lab -> picture -> sound -> proof."""
import subprocess, sys, os
H = os.path.dirname(os.path.abspath(__file__))
for s in ('sim.py', 'lab.py', 'render.py', 'sound.py', 'proof.py'): subprocess.run([sys.executable, os.path.join(H, s)], check=True)
