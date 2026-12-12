"""Fetch pinned original files for fit.py. Existing verified copies are reused."""
from pathlib import Path
from urllib.request import urlopen
from hashlib import sha256
import json, os
if __name__ == '__main__':
    os.chdir(Path(__file__).parent)
    for row in json.load(open('corpus.json')):
        path = Path('local', row['file'])
        path.parent.mkdir(exist_ok=True)
        data = path.read_bytes() if path.exists() else urlopen(row['url'],timeout=60).read()
        if sha256(data).hexdigest() != row['sha256']:
            raise ValueError(f'Content mismatch in {path}')
        path.write_bytes(data)
        print(row['split'], path)
