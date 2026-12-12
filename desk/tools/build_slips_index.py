#!/usr/bin/env python3
"""Build desk/slips-index.json from the public SLIPCASE page.

Input: the HTML of https://hartswf0.github.io/slipcase/ (saved to a file).
Output: a small index. The index holds identifiers, titles and source lines only.
The desk reads the text of each slip from the SLIPCASE site at the time of use.
This script does not change any SLIPCASE file.

Usage: python3 -I tools/build_slips_index.py <saved index.html> <output json> [<lines json>]
The third file holds the lens lines (question, research object, mechanism, tension) and the near slips.
"""
import json, os, re, sys, datetime

DAY = ''  # the day of the saved page: the day of retrieval

def short(name):
    parts = [p.strip() for p in name.split('—')]
    return (parts[1] if len(parts) > 1 else name).strip()[:60]

def main(src, out):
    global DAY
    DAY = datetime.date.fromtimestamp(os.path.getmtime(src)).isoformat()
    s = open(src, encoding='utf-8', errors='replace').read()
    i = s.index('const CASES_DATA = ') + len('const CASES_DATA = ')
    cases, _ = json.JSONDecoder().raw_decode(s, i)
    doc = {
        'format': 'iow-desk-slips-index/1',
        'source': 'https://hartswf0.github.io/slipcase/',
        'retrieved': DAY,
        'note': 'Index only. Each slip text stays at the source: slipcases/<folder>/<fn>.txt',
        'cases': [{'f': c['folder'], 'n': short(c['name']), 'a': c['accession'], 'm': c['meta_field'], 'c': len(c['cards'])} for c in cases],
        'slips': [[c['case_idx'], c['fn'], c['title'][:120], c['id'], re.sub(r'\s+', ' ', c['source'])[:110]] for k in cases for c in k['cards']],
    }
    json.dump(doc, open(out, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(len(doc['cases']), 'cases', len(doc['slips']), 'slips')
    return cases

LENSES = ['QUESTION', 'RESEARCH OBJECT', 'MECHANISM', 'TENSION']

def lines(cases, out):
    """Write the lens lines and the near slips. A lens line is the start of one block of a slip.
    Two slips are near when they share an address in LINKS, or when one names the identifier of the other."""
    cards = [c for k in cases for c in k['cards']]
    cut = lambda t: re.sub(r'\s+', ' ', t or '').strip()[:200]
    rows = [[cut((c.get('fields') or {}).get(n, '')) for n in LENSES] for c in cards]
    byid, group = {}, {}
    for i, c in enumerate(cards):
        byid.setdefault(c['id'], []).append(i)
    for i, c in enumerate(cards):
        for a in set(c.get('links') or []):
            group.setdefault(a, set()).add(i)
    near = []
    for i, c in enumerate(cards):
        sc = {}
        for a in set(c.get('links') or []):
            for j in byid.get(a, []):
                if j != i: sc[j] = sc.get(j, 0) + 2
            g = group[a]
            if 1 < len(g) <= 60:
                for j in g:
                    if j != i: sc[j] = sc.get(j, 0) + 1 / len(g)
        near.append([j for j, _ in sorted(sc.items(), key=lambda x: (-x[1], x[0]))[:8]])
    doc = {'format': 'iow-desk-slips-lines/1', 'source': 'https://hartswf0.github.io/slipcase/',
           'retrieved': DAY,
           'note': 'Each line is the first 200 characters of one block of a slip. The order is the order of slips-index.json. near: slips that share an address in LINKS.',
           'lenses': LENSES, 'lines': rows, 'near': near}
    json.dump(doc, open(out, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(sum(1 for r in rows if r[0]), 'questions', sum(len(n) for n in near), 'near pairs')

if __name__ == '__main__':
    cs = main(sys.argv[1], sys.argv[2])
    if len(sys.argv) > 3:
        lines(cs, sys.argv[3])
