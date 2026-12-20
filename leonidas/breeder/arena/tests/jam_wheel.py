"""HARNESS TEST (not a design): ref_wheel with a rotor only one brick thick (9.6 mm).

A ball in a pocket then sticks out ~6 mm above the rotor and meets the shear guard's leading edge
ABOVE its centre, so it is pushed down and wedged: the arena should report jams and failure traces.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "seeds"))
import ref_wheel as R  # noqa: E402

R.ROTOR_H = 9.6
R.ROTOR_TOP = R.ROTOR_Z0 + R.ROTOR_H
META = dict(R.META, name="jam_wheel", notes="harness test: rotor 9.6 mm thick, expected to jam")


def build():
    return R.build()
