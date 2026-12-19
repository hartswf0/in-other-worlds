#!/usr/bin/env python3
"""SPARTAN 300 muster: turn any brief + card list into a swarm prompt, 3 orders per card, waves and a checked ledger.

Standard library only. It prints and checks files. It never calls a model, the network or a paid API.

  python3 tools/muster.py prompt  BRIEF CARDS            > prompt.md       full conductor prompt
  python3 tools/muster.py orders  BRIEF CARDS            > orders.jsonl    one JSON order per line
  python3 tools/muster.py next    BRIEF CARDS --receipts DIR --wave 6      the next ready wave
  python3 tools/muster.py check   BRIEF CARDS --receipts DIR               validate receipts
  python3 tools/muster.py ledger  BRIEF CARDS --receipts DIR > ledger.csv   one row per assignment

BRIEF is a JSON object of slot values for prompts/universal/SPARTAN-300.md (see examples/*.brief.json).
CARDS is a JSON list. Each card: id, company, title, url; optional: by, cue, sample, question, test.
Optional brief keys: companies {id: "name · one-line mission"}, priority [card ids], pilot [card ids].
A receipt is DIR/L-###.json with id, worker, status and the role's fields (all strings).
"""
import argparse, csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / 'prompts' / 'universal' / 'SPARTAN-300.md'
ROLES = ['Observer', 'Builder', 'Critic']
FIELDS = {
    'Observer': ['locations', 'seen', 'inferred', 'hidden', 'uncertainty', 'rival'],
    'Builder': ['variable', 'controls', 'prediction', 'units', 'falsifier', 'seed', 'trace', 'takes'],
    'Critic': ['blind_read', 'cause_removed', 'rival_tested', 'first_divergence', 'measured', 'verdict'],
}
STATUSES = {'complete', 'inconclusive', 'blocked', 'released'}
LEDGER = ['card', 'order', 'role', 'worker', 'status', 'source', 'locations', 'evidence_level', 'hypothesis',
          'fixed_inputs', 'intervention', 'seed', 'predicted', 'measured', 'first_divergence', 'verdict',
          'next_decision', 'unresolved_risk', 'reason']


def load(brief, cards):
    b = json.loads(Path(brief).read_text(encoding='utf8'))
    c = json.loads(Path(cards).read_text(encoding='utf8'))
    ids = [x['id'] for x in c]
    if len(set(ids)) != len(ids):
        sys.exit('Duplicate card id')
    return b, c


def orders(b, cards):
    out = []
    for n, card in enumerate(cards, 1):
        for k, role in enumerate(ROLES):
            oid = 'L-%03d' % (3 * n - 2 + k)
            out.append({'id': oid, 'card': card['id'], 'company': card.get('company', ''), 'role': role,
                        'depends': [] if k == 0 else ['L-%03d' % (3 * n - 3 + k)],
                        'write_root': 'runs/%s/%s/' % (card['id'], oid), 'state': 'queued',
                        'prompt': order_prompt(b, card, role, oid)})
    return out


def card_md(card, ids=None):
    head = '### %s · %s' % (card['id'], card['title'])
    if ids:
        head += ' · ' + ' · '.join(ids)
    lines = [head, ' · '.join(x for x in [card.get('by', ''), card.get('cue', '')] if x), card.get('url', '')]
    for label, key in [('Sample', 'sample'), ('Question', 'question'), ('Test', 'test')]:
        if card.get(key):
            lines.append('%s · %s' % (label, card[key]))
    return '\n'.join(l for l in lines if l)


ROLE_TEXT = {
    'Observer': 'Open the exact source. Establish setup, first change and consequence with exact locations. Return separate fields: locations, seen, inferred, hidden (what you could not see), uncertainty, rival. If evidence is thin, return status inconclusive with evidence and uncertainty. Do not invent a finding.',
    'Builder': 'Read the accepted observer record. Before running, name variable, controls, prediction (sign), units and falsifier. Build the smallest original fixture that could contradict the prediction. Run control and variant with the same input. Return variable, controls, prediction, units, falsifier, seed, trace and takes. Do not approve your own result.',
    'Critic': 'Use a fresh context: frozen brief, source, unlabeled randomized takes and trace reader only. Judge once blind. Then remove the claimed cause, replay the same input and test one rival explanation. Return blind_read, cause_removed, rival_tested, first_divergence, measured (with units) and verdict (pass, fail or inconclusive). You must not be the builder.',
}


def order_prompt(b, card, role, oid):
    return '\n\n'.join([
        '# %s · %s · company %s' % (oid, role, card.get('company', '')),
        '%s. Objective: %s Done when: %s' % (b.get('NAME', ''), b.get('OBJECTIVE', ''), b.get('DONE_WHEN', '')),
        card_md(card),
        ROLE_TEXT[role],
        'Keep writes inside runs/%s/%s/. Save receipt receipts/%s.json (all values strings: id, worker, status, fields). Report input revision, evidence and unresolved issues. Path guard order for everyone: %s' % (card['id'], oid, oid, b.get('BYPASS', '')),
    ])


def bullets(v):
    if isinstance(v, list):
        return '\n'.join(x if re.match(r'^\s*([-*]|\d+\.|\*\*)', x) else '- ' + x for x in v)
    return v


def prompt(b, cards):
    t = TEMPLATE.read_text(encoding='utf8')
    comps = b.get('companies') or {}
    reg = ['## Card register', '']
    last = None
    for n, card in enumerate(cards, 1):
        co = card.get('company', '')
        if co != last:
            reg += ['## %s%s' % (co, (' / ' + comps[co]) if co in comps else ''), '']
            last = co
        reg += [card_md(card, ['L-%03d' % (3 * n - 2 + k) for k in range(3)]), '']
    slots = dict(b)
    slots.update(CARD_COUNT=str(len(cards)), ORDER_COUNT=str(3 * len(cards)),
                 COMPANY_COUNT=str(len({c.get('company', '') for c in cards})), CARDS='\n'.join(reg))
    def sub(m):
        k = m.group(1)
        if k not in slots:
            return '[[%s: not set]]' % k
        return bullets(slots[k])
    return re.sub(r'\{\{([A-Z_]+)\}\}', sub, t)


def receipts(path, by_id):
    done = {}
    if not path or not Path(path).exists():
        return done
    for f in sorted(Path(path).glob('L-*.json')):
        x = json.loads(f.read_text(encoding='utf8'))
        k = f.stem
        if k not in by_id or x.get('id') != k:
            raise ValueError('Unknown receipt ' + f.name)
        o = by_id[k]
        st = x.get('status')
        if st not in STATUSES:
            raise ValueError('%s: status must be one of %s' % (k, sorted(STATUSES)))
        need = ['worker']
        if st == 'complete':
            need += FIELDS[o['role']]
        elif st == 'inconclusive':
            if o['role'] == 'Builder':
                raise ValueError(k + ': a builder either completes or reports blocked')
            need += ['evidence', 'uncertainty']
        else:
            need += ['reason']
        for key in need:
            if not isinstance(x.get(key), str) or not x[key].strip():
                raise ValueError('%s needs text for %s' % (k, key))
        if o['role'] == 'Critic' and st == 'complete' and x['verdict'].strip().lower() not in ('pass', 'fail', 'inconclusive'):
            raise ValueError(k + ': verdict must be pass, fail or inconclusive')
        for dep in o['depends']:
            if dep not in done or done[dep]['status'] in ('blocked', 'released'):
                raise ValueError('%s: prerequisite %s is missing, blocked or released' % (k, dep))
        if o['role'] == 'Critic':
            builder = by_id[o['depends'][0]]['id']
            if done[builder]['worker'].strip().casefold() == x['worker'].strip().casefold():
                raise ValueError(k + ': the critic must be a different worker from the builder')
        done[k] = x
    return done


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('command', choices=['prompt', 'orders', 'next', 'check', 'ledger'])
    p.add_argument('brief')
    p.add_argument('cards')
    p.add_argument('--receipts', type=Path)
    p.add_argument('--wave', type=int, default=6, help='width of the pass: the most orders handed out at once')
    p.add_argument('--company')
    a = p.parse_args()
    b, cards = load(a.brief, a.cards)
    if a.command == 'prompt':
        print(prompt(b, cards))
        return
    jobs = orders(b, cards)
    by_id = {j['id']: j for j in jobs}
    if a.command == 'orders':
        for j in jobs:
            print(json.dumps(j, ensure_ascii=False))
        return
    done = receipts(a.receipts, by_id)
    ready = [j for j in jobs if j['id'] not in done and all(d in done and done[d]['status'] not in ('blocked', 'released') for d in j['depends'])]
    pilot = set(b.get('pilot') or [])
    if pilot and any(j['card'] in pilot and j['id'] not in done for j in jobs):
        ready = [j for j in ready if j['card'] in pilot]  # expansion waits until the pilot has been run
    pri = b.get('priority') or []
    ready.sort(key=lambda j: (pri.index(j['card']) if j['card'] in pri else len(pri), ROLES.index(j['role']) * -1, j['id']))
    if a.company:
        ready = [j for j in ready if j['company'] == a.company]
    if a.command == 'check':
        counts = {s: sum(x['status'] == s for x in done.values()) for s in sorted(STATUSES)}
        print('%d orders / %d cards / %d companies' % (len(jobs), len(cards), len({c.get('company') for c in cards})))
        print('   '.join('%d %s' % (v, k) for k, v in counts.items()))
        print('%d ready, %d waiting%s' % (len(ready), len(jobs) - len(ready) - len(done), ' (pilot first)' if pilot else ''))
        return
    if a.command == 'next':
        for j in ready[:a.wave]:
            print('%s  %-8s  card %s  company %s' % (j['id'], j['role'], j['card'], j['company']))
        if len(ready) > a.wave:
            print('... %d more ready; the pass holds %d at a time' % (len(ready) - a.wave, a.wave))
        return
    if a.command == 'ledger':
        w = csv.DictWriter(sys.stdout, LEDGER)
        w.writeheader()
        cmap = {c['id']: c for c in cards}
        for j in jobs:
            x = done.get(j['id'], {})
            row = {k: x.get(k, '') for k in LEDGER}
            row.update(card=j['card'], order=j['id'], role=j['role'], status=x.get('status', 'queued'),
                       source=cmap[j['card']].get('url', ''))
            w.writerow(row)


if __name__ == '__main__':
    main()
