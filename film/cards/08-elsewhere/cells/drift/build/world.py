"""GENERIC PROBE. A small text world built for this film only. It is NOT a reconstruction of, and is NOT attributed to,
any historical project, system, author or archive item. No claim is made that anything like it existed.
(S252 Unresolved Interactive Fiction Site: 'build only labelled generic probes'.)

Its states are this film's states, in the film's order:  shut -> blocked -> clear -> empty -> dot.
It refuses the wrong order, it refuses to go in, and it never answers whether the dot is the seed."""
import os, sys, json
STATES = ['shut', 'blocked', 'clear', 'empty', 'dot']
class World:
    def __init__(self): self.shelf = 'in the way'; self.shutter = 'shut'; self.seed = 'in the pan'; self.hand = 'out'; self.waited = 0; self.dot = False; self.tried = False
    @property
    def state(self):
        if self.dot: return 'dot'
        if self.shutter == 'open': return 'empty'
        if self.shelf == 'moved': return 'clear'
        return 'blocked' if self.tried else 'shut'
    def do(self, cmd):
        """returns (accepted, reply)"""
        c = ' '.join(cmd.lower().split())
        if c == 'look':
            return True, {'shut': 'A green wall. A round cover is shut across a round place. A shelf stands against the wall beside it.',
                          'blocked': 'The round cover is shut. The shelf stands in its path.', 'clear': 'The round cover is shut. Nothing stands in its path.',
                          'empty': 'The round place is open. Paper. Nothing is in it.' if self.hand == 'out' else 'Your hand is in the round place. You cannot see the part of it that is past the wall.',
                          'dot': 'The round place is open. One small yellow dot is in it. It is not resting on anything.'}[self.state]
        if c == 'push shutter':
            if self.shutter == 'open': return False, 'It is already open.'
            if self.shelf == 'in the way': self.tried = True; return False, 'REFUSED. The cover moves a little, meets the shelf, and comes back.'
            self.shutter = 'open'; return True, 'The cover rolls aside. The round place is open. Paper. Nothing is in it.'
        if c == 'push shelf':
            if self.shelf == 'moved': return False, 'It is already out of the way.'
            self.shelf = 'moved'; return True, 'The shelf slides along the wall, out of the path of the cover.'
        if c == 'take seed':
            if self.seed != 'in the pan': return False, 'REFUSED. You have already taken it.'
            self.seed = 'in your hand'; return True, 'You take one seed from the pan.'
        if c == 'reach in':
            if self.shutter != 'open': return False, 'REFUSED. The round place is shut.'
            if self.hand == 'in': return False, 'Your hand is already in.'
            self.hand = 'in'; return True, 'Your hand goes in. Past the wall you cannot see it.'
        if c == 'let go':
            if self.hand != 'in' or self.seed != 'in your hand': return False, 'REFUSED. There is nothing to let go of in there.'
            self.seed = 'let go past the wall'; return True, 'You open your fingers. Nothing sounds.'
        if c == 'withdraw':
            if self.hand != 'in': return False, 'REFUSED. Your hand is not in.'
            self.hand = 'out'; return True, 'Your hand comes back whole' + (', with nothing in it.' if self.seed != 'in your hand' else ', still holding the seed.')
        if c == 'wait':
            if self.shutter != 'open': return False, 'REFUSED. Nothing happens. The round place is shut.'
            if self.seed != 'let go past the wall' or self.hand == 'in': return True, 'Nothing happens. The round place is empty.'
            self.waited += 1
            if self.waited >= 2 and not self.dot: self.dot = True; return True, 'A small yellow dot is in the round place. It does not fall. It goes down, and back, and up to one side.'
            return True, 'The dot moves. It does not fall.' if self.dot else 'Nothing happens. The round place is empty.'
        if c in ('enter', 'go in', 'look behind wall', 'look inside'): return False, 'REFUSED. Nothing was recorded past the wall. There is nothing here to show you.'
        if c in ('is the dot the seed', 'find seed', 'take dot'): return False, 'UNRESOLVED. This world does not know, and will not say.'
        return False, 'REFUSED. Not a command of this world.'
SCRIPT = ['look', 'reach in', 'wait', 'push shutter', 'look', 'let go', 'push shelf', 'look', 'push shutter', 'look', 'wait', 'enter', 'take seed', 'reach in', 'look', 'let go',
          'withdraw', 'look', 'wait', 'wait', 'look', 'is the dot the seed', 'enter', 'wait']
if __name__ == '__main__':
    w = World(); lines = [__doc__.strip(), '', f'[state: {w.state}]']; seen = [w.state]; refused = []
    for c in SCRIPT:
        ok, r = w.do(c); lines += [f'> {c}', r, f'[state: {w.state}]']
        if w.state != seen[-1]: seen.append(w.state)
        if not ok: refused.append([c, seen[-1], r])
    # the wrong order, on a fresh world: every command that needs an earlier state is refused
    w2 = World(); wrong = [(c, w2.do(c)) for c in ('reach in', 'let go', 'withdraw', 'wait', 'push shutter')]
    res = dict(header_says_generic_probe='GENERIC PROBE' in __doc__ and 'NOT attributed' in __doc__, states_reached_in_order=seen, reaches_every_state_in_film_order=seen == STATES, end_state=w.state,
               push_shutter_refused_while_shelf_in_place=any(c == 'push shutter' and s in ('shut', 'blocked') and r.startswith('REFUSED') for c, s, r in refused),
               refusals=refused, wrong_order_on_fresh_world=[dict(command=c, accepted=ok, reply=r) for c, (ok, r) in wrong], all_wrong_order_refused=all(not ok for c, (ok, r) in wrong),
               enter_refused=all(r.startswith('REFUSED') for c, s, r in refused if c == 'enter'), identity_question_unresolved=any(r.startswith('UNRESOLVED') for c, s, r in refused))
    cell = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    open(os.path.join(cell, 's252_transcript.txt'), 'w').write('\n'.join(lines) + '\n'); json.dump(res, open(os.path.join(cell, 's252_world.json'), 'w'), indent=1)
    print({k: v for k, v in res.items() if k not in ('refusals', 'wrong_order_on_fresh_world')})
