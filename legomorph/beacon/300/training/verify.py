"""Evaluate the deployed JavaScript scorer on every saved held-out prefix."""
import json, subprocess, os
from pathlib import Path
os.chdir(Path(__file__).parent)
import fit
inputs = []
targets = []
for seq in fit.te:
    for i in range(1, len(seq)):
        inputs.append([p[0] for p in seq[:i]])
        targets.append(seq[i][0])
js = """const fs=require('fs');
const nextModel=JSON.parse(fs.readFileSync('build/next.json'));
const CAT=JSON.parse(fs.readFileSync('build/catalog.json'));
""" + Path('rank.js').read_text() + """
const prefixes=JSON.parse(fs.readFileSync(0));
console.log(JSON.stringify(prefixes.map(v=>nextRank(v).slice(0,3).map(x=>x.n))));
"""
keys = json.loads(subprocess.check_output(['node','-e',js], input=json.dumps(inputs).encode()))
matches = sum(a in b for a,b in zip(targets,keys))
counts = [len(keys),sum(a==b[0] for a,b in zip(targets,keys)),matches]
assert counts == [fit.meta['evaluation'][k] for k in ['predictions','rank1','rank3']],counts
print('Verified JS prefixes, top one and top three',counts)
