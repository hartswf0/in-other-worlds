#!/usr/bin/env python3
"""Rebuild everything derived in this folder from the prompt sources. Standard library only.

  python3 tools/build.py

Reads   prompts/v1-up-back/*, prompts/v2-second-impact/*, prompts/v3-create-to-demolish/{directive,register}.md,
        prompts/universal/SPARTAN-300.md
Writes  prompts/v3-create-to-demolish/{cards.json,jobs.jsonl}
        compare/{data.json,data.js,card-matrix.csv,metrics.md}
        audio/script.json (the text of every audio clip; tools/speak.py voices it)
"""
import csv, json, re, statistics, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
from mdblocks import sections, plain  # noqa: E402

P = ROOT / 'prompts'
ROMAN = 'I II III IV V VI VII VIII IX X'.split()

GENS = [
    {'key': 'v1', 'name': 'Up Back', 'subtitle': 'Who gets the last wheel?', 'kit': 'Leonidas-Dispatch.zip',
     'file': 'v1-up-back/Leonidas-Up-Back.md', 'target': 'breakaway-v2.html?scans',
     'roles': ['Observe', 'Build', 'Challenge']},
    {'key': 'v2', 'name': 'Second Impact', 'subtitle': 'SCION system instruction', 'kit': 'Leonidas-Swarm.zip',
     'file': 'v2-second-impact/Leonidas-Second-Impact.md', 'target': 'breakaway-v2.html?practice + mountain-build.html',
     'roles': ['Observer', 'Builder', 'Critic']},
    {'key': 'v3', 'name': 'Create to Demolish', 'subtitle': 'One yard. One hundred trials. Three hundred assignments.',
     'kit': 'pasted directive (2026-12-19)', 'file': 'v3-create-to-demolish/directive.md',
     'target': 'mountain-build.html?animal=Raccoon&studs&parts', 'roles': ['Observer', 'Builder', 'Critic']},
    {'key': 'u', 'name': 'Spartan 300', 'subtitle': 'A swarm prompt for anything', 'kit': 'this repo',
     'file': 'universal/SPARTAN-300.md', 'target': '{{TARGET}}', 'roles': ['Observer', 'Builder', 'Critic']},
]

FACETS = [
    ('mission', 'Mission and target', 'Who the conductor is, what it works on, what it must protect.'),
    ('first-move', 'First playable minute', 'The one small scene that must work before anything expands.'),
    ('first-trial', 'First experiment', 'The matched comparison that runs before more content.'),
    ('sources', 'Reading the sources', 'How cards, samples and substitutions are to be treated.'),
    ('roles', 'Conductor and roles', 'Concurrency, ownership and the three roles per card.'),
    ('loop', 'Return pass', 'What is asked at each handoff and when to stop retrying.'),
    ('interface', 'Hands and view', 'Hand Butter, Head Butter, Cerebro: how the work is touched.'),
    ('contract', 'Shared contract', 'Invariants every worker keeps: identity, mass, contact, provenance.'),
    ('guard', 'Guarding the bypass', 'Who watches for a way to pass the tests without the mechanism.'),
    ('scenarios', 'Four contracts', 'Deadweight, Drop Zone, Jawbreaker, Siege Architect (or their general form).'),
    ('governance', 'Review and stop rules', 'S1–S5, gates, performance budgets, seeds, quarantine.'),
    ('delivery', 'Delivery and ledger', 'What is returned and what each ledger row holds.'),
    ('extra', 'Only in this one', 'Sections with no counterpart in the others.'),
]

# (heading, block indices or None for all). Headings are matched exactly.
MAP = {
    'v1': {
        'mission': [('Who gets the last wheel?', None)],
        'first-move': [('Run the first minute before expanding the world', None)],
        'first-trial': [('Pair the references', [0])],
        'sources': [('How to read the source cards', None), ('Pair the references', [1])],
        'roles': [('Conduct the swarm', [0, 1, 2, 3, 4])],
        'loop': [('Conduct the swarm', [5])],
        'interface': [('Build through the body', None)],
        'contract': [('One physical contract', None)],
        'scenarios': [('Four contracts, one yard', None)],
        'governance': [('Acceptance', [0, 1])],
        'delivery': [('Acceptance', [2])],
    },
    'v2': {
        'mission': [('SCION system instruction · Up Back · East Tennessee', None)],
        'first-move': [('First order · prove one minute in one place', [0, 1, 2, 3, 4])],
        'first-trial': [('First order · prove one minute in one place', [5])],
        'sources': [('Reference ledger', None)],
        'roles': [('Launch order', [0, 1, 2, 3, 4])],
        'loop': [('Launch order', [5])],
        'interface': [('Performance and operation', [0])],
        'contract': [('Shared collision and salvage contract', None), ('Physics companies share one set of bodies', None)],
        'scenarios': [('Four contracts for the same yard', None)],
        'governance': [('Launch order', [6]), ('Performance and operation', [1])],
        'delivery': [('Delivery', None)],
        'extra': [('Secondary orders · copy one into a fresh worker', None), ('Technical desk', None)],
    },
    'v3': {
        'mission': [('One yard. One hundred trials. Three hundred assignments.', None)],
        'first-move': [('First playable minute', None)],
        'first-trial': [('First experiment', None)],
        'sources': [('Source register', [0])],
        'roles': [('Orders for the conductor', None)],
        'loop': [('Three nested prompts for each return pass', None)],
        'interface': [('Shared physical contract', [0, 1, 2])],
        'contract': [('Shared physical contract', [3, 4, 5, 6])],
        'scenarios': [('Four contracts sharing the same yard', None)],
        'governance': [('VSM review and stop rules', [0, 1, 2, 3])],
        'delivery': [('VSM review and stop rules', [4])],
    },
    'u': {
        'mission': [('A swarm prompt for anything: hold one narrow place, rotate the line, keep every name', None)],
        'first-move': [('The pass · prove one narrow thing first', None)],
        'first-trial': [('The first trial · one matched comparison before more content', None)],
        'sources': [('The muster · how to read the cards', None)],
        'roles': [('The line · three roles per card, fought in rotation', None)],
        'loop': [('Each return pass · three nested questions', None)],
        'interface': [('The hands · one way to touch the work', None)],
        'contract': [('The wall · the shared contract', None)],
        'guard': [('The path · guard the way around', None)],
        'scenarios': [('Four contracts on the same ground', None)],
        'governance': [('Council, warnings, release and stop', None)],
        'delivery': [('The ledger · every name, both versions', None)],
        'extra': [('Where each rule comes from', None)],
    },
}

CORE_STOP = {'v1': r'^## I / ', 'v2': r'^## Company I ', 'v3': r'^\s*The 100 cards are in', 'u': r'^\{\{CARDS\}\}'}


def core(g):
    text = (P / g['file']).read_text(encoding='utf8')
    lines = text.splitlines()
    for i, l in enumerate(lines):
        if re.match(CORE_STOP[g['key']], l):
            return '\n'.join(lines[:i])
    return text


def facets_for(g, secs):
    by = {s['heading']: s for s in secs}
    used = set()
    out = {}
    for fk, picks in MAP[g['key']].items():
        blocks = []
        for head, idx in picks:
            if head not in by:
                raise SystemExit('%s: heading not found: %s' % (g['key'], head))
            b = by[head]['blocks']
            for i in (range(len(b)) if idx is None else idx):
                blocks.append(b[i])
                used.add((head, i))
        out[fk] = blocks
    missing = [(s['heading'], i) for s in secs for i in range(len(s['blocks'])) if (s['heading'], i) not in used]
    if missing:
        raise SystemExit('%s: unmapped blocks %s' % (g['key'], missing))
    return out


def words(t):
    return len(re.findall(r"[A-Za-z0-9’']+", t))


def sentences(t):
    return [s for s in re.split(r'(?<=[.!?])\s+', plain(t)) if words(s) > 1]


# ---------- v3 register → cards and jobs ----------
def parse_register():
    text = (P / 'v3-create-to-demolish/register.md').read_text(encoding='utf8')
    cards, company, division, mission = [], None, None, {}
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        l = lines[i]
        m = re.match(r'^## ([IVX]+) / (.*)', l)
        if m:
            company, division = m.group(1), m.group(2)
            mission[company] = (division, lines[i + 1].strip())
        m = re.match(r'^### (\d{3}) / (.*)', l)
        if m:
            by = lines[i + 1].split(' · ')
            url = lines[i + 2].strip()
            rec = {'id': m.group(1), 'company': company, 'division': division, 'title': m.group(2).strip(),
                   'by': by[0], 'roles': [x for x in by if x.startswith('L-')],
                   'cue': ' · '.join(x for x in by[1:] if not x.startswith('L-')), 'url': url,
                   'videoId': url.split('v=')[-1]}
            for j in range(3, 6):
                k, _, v = lines[i + j].partition(' · ')
                rec[{'Sample': 'sample', 'Watch': 'question', 'Test': 'test'}[k]] = v.strip()
            cards.append(rec)
            i += 6
            continue
        i += 1
    assert len(cards) == 100 and [c['id'] for c in cards] == ['%03d' % n for n in range(1, 101)], 'register parse'
    for n, c in enumerate(cards, 1):
        assert c['roles'] == ['L-%03d' % (3 * n - 2 + k) for k in range(3)], c['id']
    return cards, mission


def v3_jobs(cards):
    secs = {s['heading']: s for s in sections((P / 'v3-create-to-demolish/directive.md').read_text(encoding='utf8'))}
    roles = secs['Orders for the conductor']['blocks'][1:4]
    loop = '\n'.join(secs['Three nested prompts for each return pass']['blocks'])
    out = []
    for n, c in enumerate(cards, 1):
        for k, (role, text) in enumerate(zip(['Observer', 'Builder', 'Critic'], roles)):
            oid = c['roles'][k]
            body = re.sub(r'^\d+\.\s+\*\*[^*]+\*\*\s*', '', text)
            prompt = '\n\n'.join([
                '# %s · %s · Company %s / %s' % (oid, role, c['company'], c['division']),
                'Create to Demolish. Build directive for Mountain Build in Up Back · Cerebro. Ship a playable change with replayable evidence.',
                '### %s / %s\n%s · %s\n%s\nSample · %s\nWatch · %s\nTest · %s' % (
                    c['id'], c['title'], c['by'], c['cue'] or 'untimed', c['url'], c['sample'], c['question'], c['test']),
                body, loop])
            out.append({'id': oid, 'trial': c['id'], 'company': c['company'], 'role': role,
                        'depends': [] if k == 0 else [c['roles'][k - 1]], 'url': c['url'], 'state': 'queued',
                        'prompt': prompt})
    return out


# ---------- card matrix across generations ----------
def matrix(v3cards):
    v1 = {r['card']: r for r in csv.DictReader(open(P / 'v1-up-back/Leonidas-Up-Back.csv', encoding='utf-8-sig')) if r['tier'] == 'Main'}
    v2a, v2b = {}, {}
    for r in csv.DictReader(open(P / 'v2-second-impact/Leonidas-YouTube.csv', encoding='utf-8-sig')):
        if r['side'] == 'A':
            v2a[r['trial']] = r
        elif r['side'] == 'B':
            v2b[r['trial']] = r
    rows = []
    for c in v3cards:
        t = c['id']
        a, b, o = v2a.get(t, {}), v2b.get(t, {}), v1.get(t, {})
        ids = {'v1': o.get('videoId', ''), 'v2A': a.get('id', ''), 'v2B': b.get('id', ''), 'v3': c['videoId']}
        rows.append({
            'trial': t, 'company': c['company'], 'division': c['division'],
            'v1_id': ids['v1'], 'v1_title': o.get('title', ''), 'v1_source': o.get('source', ''),
            'v1_try': o.get('proposal', ''), 'v1_test': o.get('test', ''),
            'v2_case': a.get('case', ''), 'v2A_id': ids['v2A'], 'v2A_title': a.get('title', ''),
            'v2B_id': ids['v2B'], 'v2B_title': b.get('title', ''), 'v2_test': a.get('test', ''),
            'v3_id': ids['v3'], 'v3_title': c['title'], 'v3_test': c['test'],
            'v3_sample_from_v1_earlier_note': 'yes' if o.get('earlierNote', '').strip() and o['earlierNote'].strip() == c['sample'] else 'no',
            'v3_test_from_v2': 'yes' if a.get('test', '').strip() == c['test'] else 'no',
            'v3_test_from_v1': 'yes' if o.get('test', '').strip() == c['test'] else 'no',
            'same_video_v1_v3': 'yes' if ids['v1'] == ids['v3'] else 'no',
            'same_video_v2A_v3': 'yes' if ids['v2A'] == ids['v3'] else 'no',
        })
    return rows


def metrics(g, text, jobs):
    t = plain(text)
    body = '\n'.join(re.sub(r'^#+\s*(.*?)[.:]?$', r'\1.', l) if l.startswith('#') else l
                     for l in text.splitlines() if not l.lstrip().startswith('|'))
    sents = sentences(re.sub(r'\{\{[A-Z_]+\}\}', 'X.', body))
    lens = [words(s) for s in sents]
    m = {
        'core_words': words(t), 'sentences': len(sents),
        'mean_sentence_words': round(statistics.mean(lens), 1), 'longest_sentence_words': max(lens),
        'never_count': len(re.findall(r'\bNever\b|\bnever\b', t)),
        'must_count': len(re.findall(r'\bmust\b', t, re.I)),
        'measurement_terms': len(re.findall(r'\b(measure|record|log|compare|count|report)\w*', t, re.I)),
        'speech_minutes': round(words(t) / 150, 1),
    }
    if jobs:
        pw = [words(j['prompt']) for j in jobs]
        m.update(orders=len(jobs), order_words_median=int(statistics.median(pw)), order_words_max=max(pw))
    return m


def main():
    v3cards, mission = parse_register()
    (P / 'v3-create-to-demolish/cards.json').write_text(json.dumps(v3cards, indent=1, ensure_ascii=False) + '\n', encoding='utf8')
    v3j = v3_jobs(v3cards)
    (P / 'v3-create-to-demolish/jobs.jsonl').write_text(''.join(json.dumps(j, ensure_ascii=False) + '\n' for j in v3j), encoding='utf8')

    jobs = {
        'v1': [json.loads(l) for l in (P / 'v1-up-back/jobs.jsonl').read_text(encoding='utf8').splitlines()],
        'v2': [json.loads(l) for l in (P / 'v2-second-impact/queue.jsonl').read_text(encoding='utf8').splitlines()],
        'v3': v3j, 'u': None,
    }
    data = {'generations': [], 'facets': [{'key': k, 'name': n, 'about': a} for k, n, a in FACETS], 'cells': {}, 'orders': {}}
    script = []
    for g in GENS:
        text = core(g)
        secs = sections(text)
        f = facets_for(g, secs)
        gm = dict(g, title=secs[0].get('title', ''), metrics=metrics(g, text, jobs[g['key']]))
        data['generations'].append(gm)
        for fk, blocks in f.items():
            md = '\n\n'.join(blocks)
            data['cells']['%s/%s' % (g['key'], fk)] = {'md': md, 'words': words(plain(md))}
            say = plain(re.sub(r'\{\{([A-Z_]+)\}\}', lambda m: ' blank: %s. ' % m.group(1).replace('_', ' ').lower(), md))
            script.append({'clip': '%s-%s' % (g['key'], fk), 'gen': g['key'], 'facet': fk, 'text': say})
        if jobs[g['key']]:
            # a sample of orders for the page: first observer, builder, critic of trial 065 and of the first card
            pick = [j for j in jobs[g['key']] if j.get('trial') in ('001', '065')]
            data['orders'][g['key']] = [{'id': j['id'], 'role': j['role'], 'trial': j['trial'], 'prompt': j['prompt']} for j in pick]
    rows = matrix(v3cards)
    data['matrix'] = rows
    data['companies'] = {k: {'division': v[0], 'mission': v[1]} for k, v in mission.items()}

    (ROOT / 'compare').mkdir(exist_ok=True)
    (ROOT / 'compare/data.json').write_text(json.dumps(data, ensure_ascii=False) + '\n', encoding='utf8')
    (ROOT / 'compare/data.js').write_text('window.LEONIDAS=' + json.dumps(data, ensure_ascii=False) + ';\n', encoding='utf8')
    with open(ROOT / 'compare/card-matrix.csv', 'w', newline='', encoding='utf8') as fh:
        w = csv.DictWriter(fh, list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    (ROOT / 'audio').mkdir(exist_ok=True)
    (ROOT / 'audio/script.json').write_text(json.dumps(script, indent=1, ensure_ascii=False) + '\n', encoding='utf8')

    # metrics.md
    keys = list(data['generations'][0]['metrics'].keys()) + ['orders', 'order_words_median', 'order_words_max']
    keys = list(dict.fromkeys(keys))
    L = ['# Measured differences', '', 'Generated by `tools/build.py`. "Core" means the conductor text before the card register.', '',
         '| metric | ' + ' | '.join('%s %s' % (g['key'], g['name']) for g in GENS) + ' |', '|---|' + '---|' * len(GENS)]
    for k in keys:
        L.append('| %s | %s |' % (k, ' | '.join(str(g['metrics'].get(k, '—')) for g in data['generations'])))
    L += ['', '## Words per facet', '', '| facet | ' + ' | '.join(g['key'] for g in GENS) + ' |', '|---|' + '---|' * len(GENS)]
    for fk, fn, _ in FACETS:
        L.append('| %s | %s |' % (fn, ' | '.join(str(data['cells'].get('%s/%s' % (g['key'], fk), {}).get('words', '—')) for g in GENS)))
    c = Counter()
    for r in rows:
        for k in ('same_video_v1_v3', 'same_video_v2A_v3', 'v3_test_from_v2', 'v3_test_from_v1', 'v3_sample_from_v1_earlier_note'):
            c[k] += r[k] == 'yes'
    L += ['', '## Where the 100 cards of v3 came from', '',
          '| check over 100 trials | count |', '|---|---|'] + ['| %s | %d |' % (k, v) for k, v in c.items()]
    diff = [r['trial'] for r in rows if r['same_video_v1_v3'] == 'no']
    L += ['', 'Trials whose v3 video differs from v1: ' + (', '.join(diff) or 'none') + '.']
    diff2 = [r['trial'] for r in rows if r['same_video_v2A_v3'] == 'no']
    L += ['', 'Trials whose v3 video differs from the v2 A-side: ' + (', '.join(diff2) or 'none') + '.', '']
    (ROOT / 'compare/metrics.md').write_text('\n'.join(L), encoding='utf8')
    print('built: %d cards, %d v3 orders, %d clips' % (len(v3cards), len(v3j), len(script)))


if __name__ == '__main__':
    main()
