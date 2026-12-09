# Audit — NISV-1927-ONKANTELBARE-REDDINGSBOOT

Auditor role: A07. Language: STE-style controlled English (not certified ASD-STE100).

## Gates

| Gate | Status | Note |
|---|---|---|
| G1 | PASS | Licence label read from the API record. |
| G2 | PASS | MP4 signature, size and SHA-256 recorded. |
| G3 | PASS |  |
| G4 | PASS |  |
| G5 | PASS |  |
| G6 | PASS | An independent agent read only engine.js. 3 of 3 predictions correct; modification worked. Limit: the reviewer is an AI agent, not a person. |
| G7 | PASS |  |
| G8 | PASS |  |

## Tests (actual outputs)

| Test | Engine | Status | Actual |
|---|---|---|---|
| T-BASE-1 | lifeboat-section-hydrostatics/1.0.0 | PASS | `{"minGZ": 0.007209, "minGZAtDeg": 179, "maxGZ": {"thetaDeg": 44.5, "GZ": 0.23112}, "equilibria": [{"thetaDeg": 0, "stability": "stable", "dGZdTheta": …` |
| T-BASE-2 | lifeboat-section-hydrostatics/1.0.0 | PASS | `{"angleOfMaxGZDeg": 44.5, "maxHoldingTorque": 0.034668, "winchTorque": 0.045, "minHoldingTorquePastMax": 0.005372, "minHoldingTorqueAtDeg": 175, "rele…` |
| T-MUT-1 | lifeboat-section-hydrostatics/1.0.0 | PASS | `{"equilibria": [{"thetaDeg": 0, "stability": "unstable", "dGZdTheta": -0.0294}, {"thetaDeg": 180, "stability": "stable", "dGZdTheta": 0.06693}], "GM_u…` |
| T-ABL-1 | lifeboat-section-hydrostatics/1.0.0 | PASS | `{"equilibria": [{"thetaDeg": 0, "stability": "stable", "dGZdTheta": 0.4506}, {"thetaDeg": 115.67, "stability": "unstable", "dGZdTheta": -0.25123}, {"t…` |
| T-OBS-1 | lifeboat-section-hydrostatics/1.0.0 | PASS | `{"hashAngleTraceView": "ce524f18", "hashGZCurveView": "ce524f18", "hashNoObserver": "ce524f18", "finalStateIdentical": true, "angleTraceHead": [64.193…` |
| T-NEG-1 | lifeboat-section-hydrostatics/1.0.0 | PASS | `{"maxAreaError": 1.3877787807814457e-16, "maxAbsGZat0": 1.927470528863119e-18, "maxAbsGZat180": 7.392484045876023e-17, "maxOddSymmetryError": 2.775557…` |

## Independent reviewer (gate G6)

Status: PASS. An independent agent read only engine.js. 3 of 3 predictions correct; modification worked. Limit: the reviewer is an AI agent, not a person.

- B-a: correct
- B-b: correct
- B-c: correct
- Modification: Added exported rangeOfPositiveStability(config,{stepDeg,eps}): scans GZ on the same half-step-offset 0.5 degree grid that equilibria() uses, on the first positive-to-negative sign change refines by 50 bisections and returns the angle; returns 180 if no such crossing.

Reviewer difficulties: None blocking; the header conventions were enough to predict everything. Points that needed care: (1) one 'stable <=> dGZ/dtheta > 0' rule is used at every angle including 180, which is right but only after noticing that the torque is -displacement*GZ and theta is unwrapped; the header sentence 'GZ > 0 for theta in (0,180) is a torque toward upright' could lead a reader to think the sign convention flips past 180. (2) The equilibria() docstring says 'angles where GZ = 0' but 0 and 180 are inserted by symmetry without checking, and interior roots are found only via sign changes on a 0.5 degree grid, so tangential or closely paired roots would be missed. (3) The comment on SUPER_HALF 'deck -> top' with first point x=0.27 (narrower than the 0.5 deck) left it to the reader to infer that the superstructure is a separate polygon sitting on the deck; the two polygons share the segment on y=0.45, which is fine for area clipping. (4) maxRightingArm searches only 0..180 on a grid, so its angle is quantised to 0.5 degrees. (5) waterplane() comment says 'waterplane' for what is a waterline width in 2D (it does say so in parentheses).

## Findings and untested conditions

- A07 ran the test file again after the builder. Result: the same 6 of 6.
- T-MUT-1 is not a blind prediction. The builder chose cgHeight 0.62 after a scan of 0.3–0.7. At 0.40 the upright position stays stable and a rest angle near 154° appears.
- The builder raised the default damping from 0.012 to 0.03 after the first run. No expectation changed.
- Difference from the source: the model returns the way it went (peak 158.7°). The catalog says the boat turns on through. See zettel Z-NISV-27-01.
- Difference from the source: the film shows a dwell of about one minute far over. The default model has no rest angle there. See zettel Z-NISV-27-02.
- The hull shape, masses and time scale are synthetic. The page says so.
- Untested: real touch input; browsers other than Chromium; replay of an exported run.
