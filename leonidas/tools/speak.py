#!/usr/bin/env python3
"""Voice every clip in audio/script.json with Piper (offline, no API) and write MP3s plus audio/manifest.json.

  pip install piper-tts                     # in a venv
  curl -LO https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/ryan/high/en_US-ryan-high.onnx
  curl -LO https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/ryan/high/en_US-ryan-high.onnx.json
  python3 tools/speak.py --piper venv/bin/piper --voice en_US-ryan-high.onnx

The same voice reads all four prompts so that only the wording differs. Clips whose text is unchanged are skipped.
Also writes one full-length MP3 per prompt (audio/<gen>-full.mp3) in facet order. Needs ffmpeg.
"""
import argparse, hashlib, json, subprocess, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / 'audio'


def dur(p):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)],
                         capture_output=True, text=True).stdout.strip()
    return round(float(out), 2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--piper', required=True)
    ap.add_argument('--voice', required=True)
    ap.add_argument('--rate', default='40k', help='MP3 bitrate')
    a = ap.parse_args()
    script = json.loads((A / 'script.json').read_text(encoding='utf8'))
    mpath = A / 'manifest.json'
    man = json.loads(mpath.read_text()) if mpath.exists() else {}
    man.setdefault('clips', {})
    man['voice'] = Path(a.voice).name
    man['engine'] = 'Piper (offline neural TTS)'
    for c in script:
        h = hashlib.sha1((c['text'] + man['voice']).encode()).hexdigest()[:12]
        out = A / (c['clip'] + '.mp3')
        if man['clips'].get(c['clip'], {}).get('hash') == h and out.exists():
            continue
        with tempfile.TemporaryDirectory() as d:
            wav = Path(d) / 'c.wav'
            subprocess.run([a.piper, '-m', a.voice, '-f', str(wav), '--sentence_silence', '0.25'],
                           input=c['text'], text=True, check=True, capture_output=True)
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(wav), '-ac', '1', '-ar', '22050',
                            '-b:a', a.rate, str(out)], check=True)
        man['clips'][c['clip']] = {'hash': h, 'seconds': dur(out), 'gen': c['gen'], 'facet': c['facet']}
        print('voiced', c['clip'], man['clips'][c['clip']]['seconds'], 's')
    live = {c['clip'] for c in script}
    man['clips'] = {k: v for k, v in man['clips'].items() if k in live}
    for g in sorted({c['gen'] for c in script}):
        parts = [A / (c['clip'] + '.mp3') for c in script if c['gen'] == g]
        with tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False) as lst:
            lst.write(''.join("file '%s'\n" % p for p in parts))
        full = A / ('%s-full.mp3' % g)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst.name,
                        '-c', 'copy', str(full)], check=True)
        man.setdefault('full', {})[g] = dur(full)
    mpath.write_text(json.dumps(man, indent=1) + '\n')
    (A / 'manifest.js').write_text('window.LEONIDAS_AUDIO=' + json.dumps(man) + ';\n')


if __name__ == '__main__':
    main()
