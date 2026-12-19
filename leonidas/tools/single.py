#!/usr/bin/env python3
"""Write LEONIDAS.md: the one-paste prompt (prompts/single/LEONIDAS-head.md) plus a compact 100-card roster.

  python3 tools/single.py

The roster uses v3's videos and watch questions and v2's mechanism names for each trial.
Links start five seconds before the sampled cue. Standard library only.
"""
import csv, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'prompts'


def start(cue):
    m = re.match(r'(\d+):(\d\d)', cue or '')
    return max(0, int(m.group(1)) * 60 + int(m.group(2)) - 5) if m else 0


def main():
    cards = json.loads((P / 'v3-create-to-demolish/cards.json').read_text(encoding='utf8'))
    case = {r['trial']: r['case'] for r in csv.DictReader(open(P / 'v2-second-impact/Leonidas-YouTube.csv', encoding='utf-8-sig')) if r['side'] == 'A'}
    out = [(P / 'single/LEONIDAS-head.md').read_text(encoding='utf8').rstrip(), '']
    co = None
    for c in cards:
        if c['company'] != co:
            co = c['company']
            out += ['', '**%s · %s**' % (co, c['division']), '']
        s = start(c['cue'])
        link = 'https://youtu.be/%s%s' % (c['videoId'], '?t=%d' % s if s else '')
        out.append('- %s · %s · %s · %s' % (c['id'], case[c['id']], link, c['question']))
    (ROOT / 'LEONIDAS.md').write_text('\n'.join(out) + '\n', encoding='utf8')
    words = len(re.findall(r"[A-Za-z0-9’']+", '\n'.join(out)))
    print('LEONIDAS.md: %d words (~%d tokens)' % (words, int(words * 1.4)))


if __name__ == '__main__':
    main()
