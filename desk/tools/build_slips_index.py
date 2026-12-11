#!/usr/bin/env python3
"""Build desk/slips-index.json from the public SLIPCASE page.

Input: the HTML of https://hartswf0.github.io/slipcase/ (saved to a file).
Output: a small index. The index holds identifiers, titles and source lines only.
The desk reads the text of each slip from the SLIPCASE site at the time of use.
This script does not change any SLIPCASE file.

Usage: python3 -I tools/build_slips_index.py <saved index.html> <output json>
"""
import json, re, sys, datetime

def short(name):
    parts = [p.strip() for p in name.split('—')]
    return (parts[1] if len(parts) > 1 else name).strip()[:60]

def main(src, out):
    s = open(src, encoding='utf-8', errors='replace').read()
    i = s.index('const CASES_DATA = ') + len('const CASES_DATA = ')
    cases, _ = json.JSONDecoder().raw_decode(s, i)
    doc = {
        'format': 'iow-desk-slips-index/1',
        'source': 'https://hartswf0.github.io/slipcase/',
        'retrieved': datetime.date.today().isoformat(),
        'note': 'Index only. Each slip text stays at the source: slipcases/<folder>/<fn>.txt',
        'cases': [{'f': c['folder'], 'n': short(c['name']), 'a': c['accession'], 'm': c['meta_field'], 'c': len(c['cards'])} for c in cases],
        'slips': [[c['case_idx'], c['fn'], c['title'][:120], c['id'], re.sub(r'\s+', ' ', c['source'])[:110]] for k in cases for c in k['cards']],
    }
    json.dump(doc, open(out, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(len(doc['cases']), 'cases', len(doc['slips']), 'slips')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
