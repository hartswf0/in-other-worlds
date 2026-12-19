"""python3 -m unittest discover -s tests   (from the leonidas folder)"""
import json, subprocess, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BRIEF, CARDS = ROOT / 'examples/checkout.brief.json', ROOT / 'examples/checkout.cards.json'


def run(*args, receipts=None):
    cmd = [sys.executable, '-I', str(ROOT / 'tools/muster.py'), *args, str(BRIEF), str(CARDS)]
    if receipts:
        cmd += ['--receipts', str(receipts)]
    return subprocess.run(cmd, capture_output=True, text=True)


def write(d, oid, **kw):
    (Path(d) / (oid + '.json')).write_text(json.dumps(dict(id=oid, **kw)))


OBS = dict(status='complete', worker='w1', locations='p2 §3', seen='x', inferred='y', hidden='z', uncertainty='u', rival='r')
BLD = dict(status='complete', worker='w2', variable='key', controls='trace', prediction='fewer charges', units='charges',
           falsifier='same count', seed='7', trace='t.json', takes='a.mp4 b.mp4')
CRT = dict(status='complete', worker='w3', blind_read='b', cause_removed='c', rival_tested='r', first_divergence='req 2',
           measured='1 vs 2 charges', verdict='pass')


class Muster(unittest.TestCase):
    def test_orders_shape(self):
        jobs = [json.loads(l) for l in run('orders').stdout.splitlines()]
        self.assertEqual(len(jobs), 18)
        self.assertEqual([j['role'] for j in jobs[:3]], ['Observer', 'Builder', 'Critic'])
        self.assertEqual(jobs[2]['depends'], ['L-002'])

    def test_prompt_fills_every_slot(self):
        self.assertNotIn('{{', run('prompt').stdout)

    def test_pilot_first_then_rotation(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertIn('L-001', run('next', receipts=d).stdout)
            self.assertNotIn('L-004', run('next', receipts=d).stdout)
            write(d, 'L-001', **OBS); write(d, 'L-002', **BLD); write(d, 'L-003', **CRT)
            out = run('check', receipts=d).stdout
            self.assertIn('3 complete', out)
            self.assertIn('L-004', run('next', receipts=d).stdout)

    def test_critic_must_differ_from_builder(self):
        with tempfile.TemporaryDirectory() as d:
            write(d, 'L-001', **OBS); write(d, 'L-002', **BLD); write(d, 'L-003', **dict(CRT, worker='W2'))
            r = run('check', receipts=d)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn('different worker', r.stderr)

    def test_dependency_order_and_blocked(self):
        with tempfile.TemporaryDirectory() as d:
            write(d, 'L-002', **BLD)
            self.assertIn('prerequisite', run('check', receipts=d).stderr)
        with tempfile.TemporaryDirectory() as d:
            write(d, 'L-001', status='blocked', worker='w1', reason='video removed')
            r = run('next', receipts=d)
            self.assertEqual(r.returncode, 0)
            self.assertNotIn('L-002', r.stdout)

    def test_inconclusive_observer_unlocks_builder(self):
        with tempfile.TemporaryDirectory() as d:
            write(d, 'L-001', status='inconclusive', worker='w1', evidence='abstract only', uncertainty='no body text')
            self.assertIn('L-002', run('next', receipts=d).stdout)

    def test_ledger_has_every_order(self):
        rows = run('ledger').stdout.strip().splitlines()
        self.assertEqual(len(rows), 19)


if __name__ == '__main__':
    unittest.main()
