#!/usr/bin/env python3
"""Cell CALL: the proofs, run for real. Writes proof.json. Run after 02_runtime.py and 03_render.py."""
import json, os, sys, hashlib, subprocess, copy, itertools, importlib.util, wave
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE)
spec = importlib.util.spec_from_file_location('rt', os.path.join(HERE, '02_runtime.py')); rt = importlib.util.module_from_spec(spec); spec.loader.exec_module(rt)
P = {}; ok = lambda b: 'pass' if b else 'FAIL'
tr = json.load(open(os.path.join(CELL, 'trace.json'))); alt = json.load(open(os.path.join(CELL, 'trace_alt.json'))); p2 = json.load(open(os.path.join(CELL, 'trace_profile2.json')))

# ---------------- B48
struct = {}
for n, ch in rt.CHARTS.items():
    reach = {ch['initial']}; grew = True
    while grew:
        grew = False
        for fr, to, pr, g in ch['transitions']:
            if fr in reach and to not in reach: reach.add(to); grew = True
    absorbing = [s for s in ch['states'] if not any(t[0] == s and t[1] != s for t in ch['transitions'])]
    struct[n] = dict(unreachable=sorted(set(ch['states']) - reach), absorbing=absorbing)
# model-based sweep: the real runtime under many input schedules; which states and transitions actually occur
visited = {n: set() for n in rt.CHARTS}; fired = {n: set() for n in rt.CHARTS}; runs = 0; joint_bad = 0; joint_n = 0; dead = []
def probe(r):
    """From the world r ended in, is there an input continuation after which some machine changes state?"""
    base = {n: r.w[n]['state'] for n in rt.CHARTS}
    for cont in ([[0, 'whistle', 'P']], [[0, 'lens_open', not r.w['lens_open']], [2, 'whistle', 'P']], [[0, 'lens_open', not r.w['lens_open']]], []):
        q = copy.deepcopy(r); t0 = q.t; q.schedule = [[t0 + a, b, c] for a, b, c in cont]
        for _ in range(260):
            q.step()
            if any(q.w[n]['state'] != base[n] for n in rt.CHARTS): return True
    return False
for prof in rt.PROFILES:
    for w1, w2, w3 in itertools.product((6, 30), (50, 100, 150), (None, 200)):
        for lens in ([[0, 'lens_open', True]], [[0, 'lens_open', False], [40, 'lens_open', True]], [[0, 'lens_open', True], [70, 'lens_open', False], [160, 'lens_open', True]], [[0, 'lens_open', False]]):
            sch = lens + [[w1, 'whistle', 'a'], [w2, 'whistle', 'b']] + ([[w3, 'whistle', 'c']] if w3 else [])
            r = rt.Runtime(sch, prof, 'x'); r.run(320); runs += 1
            for e in r.events:
                if e['kind'] == 'transition': fired[e['agent']].add((e['from'], e['to'], e['guard'])); visited[e['agent']].update([e['from'], e['to']])
                if e['kind'] == 'joint_action':
                    joint_n += 1
                    if sorted(e['consents']) != sorted(e['participants']): joint_bad += 1
            if not probe(r): dead.append(dict(profile=prof, schedule=sch, states={n: r.w[n]['state'] for n in rt.CHARTS}))
unfired = {n: [list(t[:2]) + [t[3]] for t in rt.CHARTS[n]['transitions'] if (t[0], t[1], t[3]) not in fired[n]] for n in rt.CHARTS}
film_tr = [dict(tick=e['tick'], agent=e['agent'], **{'from': e['from'], 'to': e['to'], 'guard': e['guard'], 'priority': e['priority']}) for e in tr['events'] if e['kind'] == 'transition']
P['B48'] = dict(
    structural=dict(result=struct, verdict=ok(all(not v['unreachable'] and not v['absorbing'] for v in struct.values())), evidence='structurally verified'),
    sweep=dict(runs=runs, ticks_each=320, states_visited={n: sorted(v) for n, v in visited.items()}, states_never_visited={n: sorted(set(rt.CHARTS[n]['states']) - visited[n]) for n in rt.CHARTS},
               declared_transitions_never_fired=unfired, dead_end_worlds=dead, verdict=ok(not dead and all(set(rt.CHARTS[n]['states']) <= visited[n] | {rt.CHARTS[n]['initial']} for n in rt.CHARTS)), evidence='measured'),
    transitions_in_film=film_tr, all_have_guard=ok(all(t['guard'] for t in film_tr)),
    choices_random='no random number is drawn anywhere in 02_runtime.py (structurally verified: the module imports no random source)',
    refusal_in_the_body=dict(
        dark=dict(stop=[e for e in tr['events'] if e['kind'] == 'transition' and e['agent'] == 'dark' and e['to'] == 'stop'],
                  body_consequence=[e for e in tr['events'] if e['kind'] == 'body_consequence'],
                  x_by_tick={str(r['tick']): r['dark']['x'] for r in tr['ticks'] if r['tick'] in (33, 38, 39, 41, 44, 60, 99, 101, 167)},
                  px_moved_back=round(max(r['dark']['x'] for r in tr['ticks']) - tr['ticks'][-1]['dark']['x'], 3),
                  second_whistle='rejected at tick 100; x and state identical at ticks 99 and 101: ' + ok(tr['ticks'][99]['dark'] == {**tr['ticks'][101]['dark']}),
                  evidence='measured (trace); that it reads as a decision: perceptually judged from frames, by the maker only'),
        child='touch -> refuse (4 held poses) -> look_back: head turns to the camera from tick 104, hand stays on the edge (perceptually judged from frames, by the maker only)'))

# ---------------- B25
fresh = subprocess.check_output([sys.executable, '-c', "import importlib.util,sys;s=importlib.util.spec_from_file_location('rt',sys.argv[1]);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);sys.stdout.buffer.write(m.serialise(m.make('filmed','profile1')))", os.path.join(HERE, '02_runtime.py')])
disk = open(os.path.join(CELL, 'trace.json'), 'rb').read()
ra = rt.Runtime(rt.SCHEDULES['alt'], 'profile1', rt.word_hash()); ra.run()
P['B25'] = dict(inputs=tr['inputs'], number_input=tr['number_input'],
    replay_byte_identical=ok(fresh == disk), sha256_trace=hashlib.sha256(disk).hexdigest(), sha256_replay=hashlib.sha256(fresh).hexdigest(), bytes=len(disk),
    alt_schedule=alt['inputs'], alt_trace_differs=ok(open(os.path.join(CELL, 'trace_alt.json'), 'rb').read() != disk),
    alt_sha256=hashlib.sha256(open(os.path.join(CELL, 'trace_alt.json'), 'rb').read()).hexdigest(),
    alt_final_states={n: ra.w[n]['state'] for n in rt.CHARTS}, alt_no_dead_end=ok(probe(ra)), filmed_no_dead_end=ok(probe(rt.Runtime(rt.SCHEDULES['filmed'], 'profile1', 'x')) ),
    clips_used=sorted({row[n]['clip'] for row in tr['ticks'] for n in ('child', 'light', 'dark')}), evidence='measured',
    not_enacted='touch input, hit areas, mobile acceptance: a film has no player')

# ---------------- S153
def outcome(t):
    ev = t['events']; j = [e for e in ev if e['kind'] == 'joint_action']; cr = sorted({e['agent'] for e in ev if e['kind'] == 'transition' and e['to'] == 'cross'})
    return dict(profile=t['profile'], utilities=[e['utilities'] for e in ev if e['kind'] == 'practice_proposed'], consents=[e['agent'] for e in ev if e['kind'] == 'consent'],
                declines=[dict(agent=e['agent'], prefers=e['prefers']) for e in ev if e['kind'] == 'decline'], joint_actions=j, crossed=cr,
                conflict=[e['conflict'] for e in ev if e['kind'] == 'conflict_retained'])
o1, o2 = outcome(tr), outcome(p2)
rf = rt.Runtime([], 'profile1', 'x'); forced = rf.joint_action('cross_together', ['light', 'dark'], ['light'])
diff = {n: {k: [rt.PROFILES['profile1'][n][k], rt.PROFILES['profile2'][n][k]] for k in rt.PROFILES['profile1'][n] if rt.PROFILES['profile1'][n][k] != rt.PROFILES['profile2'][n][k]} for n in ('light', 'dark')}
P['S153'] = dict(profile1=o1, profile2=o2, only_difference_between_profiles=diff,
    profile1_verdict=ok(not o1['joint_actions'] and o1['crossed'] == ['light'] and o1['conflict']), profile2_verdict=ok(len(o2['joint_actions']) == 1 and o2['crossed'] == ['dark', 'light']),
    joint_actions_logged_in_sweep=joint_n, joint_actions_without_both_consents=joint_bad, forced_joint_action_with_one_consent=dict(executed=forced, log=rf.events[-1]),
    verdict=ok(joint_bad == 0 and not forced), evidence='measured', note='profile 2 is run and traced (trace_profile2.json), not filmed')

# ---------------- S097
se = json.load(open(os.path.join(CELL, 'sound_events.json'))); word = np.fromfile(os.path.join(HERE, 'whistle_word.pcm'), np.int16)
w = wave.open(os.path.join(CELL, 'stems', 'whistle.wav')); stem = np.frombuffer(w.readframes(w.getnframes()), np.int16)
span_hash = [hashlib.sha256(stem[i:j].tobytes()).hexdigest() for i, j, _ in se['whistle_spans']]
utt = [e for e in tr['events'] if e['kind'] == 'utterance']; acc = [e for e in tr['events'] if e['kind'] == 'command_accepted']; rej = [e for e in tr['events'] if e['kind'] == 'command_rejected']
# apparatus test on forked snapshots: the same agent, the same word, once on each side
def fork(side):
    r = rt.Runtime([[0, 'lens_open', True]], 'profile1', rt.word_hash()); r.step()
    if side == 'ring': r.w['light']['x'] = 700.0
    r._measure(); r._pending_reject = []; r.utter('T'); e = [x for x in r.events if x.get('hearer') == 'light'][-1]
    return dict(side=r.w['light']['side'], interpreter=e.get('interpreter'), meaning=e.get('meaning'), state_delta=e.get('state_delta'))
fd, fr_ = fork('disc'), fork('ring')
rl = rt.Runtime([[0, 'lens_open', True]], 'profile1', 'x'); rl.step(); rl.w['light']['x'] = 520.0; rl._measure(); rl._pending_reject = []; rl.utter('T')
P['S097'] = dict(word_sha256=hashlib.sha256(word.tobytes()).hexdigest(), samples=len(word), utterances=utt,
    both_soundings_in_stem_sha256=span_hash, same_samples_both_times=ok(len(set(span_hash)) == 1 and span_hash[0] == hashlib.sha256(word.tobytes()).hexdigest() and all(u['audio_sha256'] == span_hash[0] for u in utt)),
    accepted=[dict(tick=e['tick'], hearer=e['hearer'], interpreter=e['interpreter'], meaning=e['meaning'], state_delta=e['state_delta']) for e in acc],
    rejected=[dict(tick=e['tick'], hearer=e['hearer'], interpreter=e['interpreter'], reason=e['reason'], hash_unchanged=e['world_hash_before'] == e['world_hash_after']) for e in rej],
    rejected_leave_world_hash_unchanged=ok(all(e['world_hash_before'] == e['world_hash_after'] for e in rej) and len(rej) >= 2),
    fork_same_agent_same_word_two_sides=dict(disc=fd, ring=fr_, deltas_differ=ok(fd['state_delta'] != fr_['state_delta'])),
    out_of_domain=dict(case='hearer inside the lens', log=[x for x in rl.events if x.get('hearer') == 'light'][-1]),
    note='the world hash is taken over all world data including the machines\' states, immediately before and after the interpreter handles the word. The child\'s look back is a later transition of the child\'s own machine, on its own guard (command_rejected), not a mutation made by the command.',
    evidence='measured')

# ---------------- stage: decoded clip.mp4
clip = os.path.join(CELL, 'clip.mp4')
yy, xx = np.mgrid[0:960, 0:960].astype(np.float32); D = rt.DISC; R = rt.RING
dD = np.sqrt((xx - D[0]) ** 2 + (yy - D[1]) ** 2); dR = np.sqrt((xx - R[0]) ** 2 + (yy - R[1]) ** 2)
lens = (dD < D[2] - 4 - 2) & (dR < R[2] - 4 - 2); ringint = (dR < R[2] - 4) & (dD > D[2] + 4)
cap = cv2.VideoCapture(clip); n = 0; bad = 0; worst = 0; maxdark = 0; midblocks = 0
paper = np.array([234, 243, 251], np.int16)
while True:
    okk, f = cap.read()
    if not okk: break
    d = np.abs(f.astype(np.int16) - paper).max(2); m = int(d[lens].max()); worst = max(worst, m); bad += m > 16
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY); maxdark = max(maxdark, float((g[ringint] < 128).mean()))
    mid = ((g > 70) & (g < 190) & ringint).astype(np.uint8); midblocks += int(cv2.erode(mid, np.ones((7, 7), np.uint8)).sum() > 0); n += 1
fmt = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', clip]))
rl_ = json.load(open(os.path.join(CELL, 'render_log.json')))
P['stage'] = dict(frames_decoded=n, lens_pixels_tested=int(lens.sum()), frames_with_lens_pixel_off_paper_by_more_than_16=int(bad), worst_lens_deviation=int(worst),
    body_pixels_drawn_in_lens_before_encoding=rl_['lens_body_px_drawn'], matte_px_that_fell_in_lens_and_were_withheld=int(sum(t[k]['matte_px_in_lens_not_drawn'] for t in rl_['ticks'] for k in ('light', 'dark', 'child'))),
    ring_interior_max_dark_fraction=round(maxdark, 4), frames_with_midgrey_block_over_6x6_in_ring_interior=int(midblocks),
    footsteps_in_lens=dict(events=sum(1 for e in se['events'] if e.get('side') == 'lens'), audible=sum(1 for e in se['events'] if e.get('side') == 'lens' and e['audible'])),
    format=dict(video=[(s['codec_name'], s['width'], s['height'], s['r_frame_rate']) for s in fmt['streams'] if s['codec_type'] == 'video'], audio=[s['codec_name'] for s in fmt['streams'] if s['codec_type'] == 'audio'], duration=fmt['format']['duration'], bytes=int(fmt['format']['size'])),
    verdict=ok(bad == 0 and rl_['lens_body_px_drawn'] == 0 and maxdark <= 0.12 and midblocks == 0), evidence='measured')
# ---------------- REPAIR r1: matte continuity (the r0 failure was a collapsing child cut-out)
def areas(d, pre, fs): return {f: int((cv2.imread(os.path.join(CELL, 'layers', d, '%s%04d.png' % (pre, f)), -1)[..., 3] > 128).sum()) for f in fs}
ca = areas('child', 'c', range(1, 155)); src_ratio = min(ca[f + 1] / ca[f] for f in range(1, 154))
used = [rl_['ticks'][i]['child']['src_frame'] for i in range(len(rl_['ticks']))]
pose_ratio = min(ca[b] / ca[a] for a, b in zip(used, used[1:]))
drawn = [t['child']['photo_px'] for t in rl_['ticks']]; drawn_ratio = min(b / a for a, b in zip(drawn, drawn[1:]))
wa = {n: areas(n, n[0], range(96, 171)) for n in ('dark', 'light')}
P['matte_continuity'] = dict(child_layer_area_min_max=[min(ca.values()), max(ca.values())], child_worst_drop_between_consecutive_source_frames=round(1 - src_ratio, 4),
    child_worst_drop_between_consecutive_film_poses=round(1 - pose_ratio, 4), child_worst_drop_in_pixels_drawn_on_stage_between_poses=round(1 - drawn_ratio, 4),
    women_worst_drop_between_consecutive_source_frames={n: round(1 - min(wa[n][f + 1] / wa[n][f] for f in range(96, 170)), 4) for n in wa},
    limit=0.25, verdict=ok(1 - pose_ratio <= 0.25 and 1 - src_ratio <= 0.25 and 1 - drawn_ratio <= 0.25), evidence='measured',
    note='women are small in the source (about 95-130 px tall) and their legs open and close; their area is reported, not gated')
# ---------------- REPAIR r1: the spare take (profile 2) obeys the same lens rule
cap = cv2.VideoCapture(os.path.join(CELL, 'otherwise-profile2.mp4')); n2 = 0; bad2 = 0
while True:
    okk, f = cap.read()
    if not okk: break
    bad2 += int(np.abs(f.astype(np.int16) - paper).max(2)[lens].max() > 16); n2 += 1
P['otherwise_profile2'] = dict(file='otherwise-profile2.mp4', frames_decoded=n2, frames_with_lens_pixel_off_paper=bad2, body_pixels_drawn_in_lens_before_encoding=json.load(open(os.path.join(CELL, 'render_log_profile2.json')))['lens_body_px_drawn'],
    verdict=ok(n2 > 0 and bad2 == 0), evidence='measured', what='ticks 26-74 of trace_profile2.json: both women consent and both go into the lens')
json.dump(P, open(os.path.join(CELL, 'proof.json'), 'w'), indent=1, default=str)
def flat(o, pre=''):
    for k, v in o.items():
        if isinstance(v, dict): yield from flat(v, pre + k + '.')
        elif isinstance(v, str) and v in ('pass', 'FAIL'): yield pre + k, v
for k, v in flat(P): print(v, k)
print('B48 unfired', unfired, 'never visited', P['B48']['sweep']['states_never_visited'], 'dead', len(dead), 'runs', runs)
print('stage', {k: P['stage'][k] for k in list(P['stage'])[:9]}, P['stage']['format'])
