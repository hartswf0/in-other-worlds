# Theory — the lifeboat that does not stay capsized (1927)

Language: STE-style controlled English. This text is not certified ASD-STE100.

## The artifact and its world
The source is a Polygoon newsreel item of 1927. It shows a public test in the harbour of Delfzijl. The catalog names Niestern as the designer.
A lifeboat crew works in breaking seas. A capsized boat that stays inverted kills its crew. The test shows a boat that does not stay inverted.

## Documented behaviour (OBSERVED)
1. A man goes into the hull. Other men lock the hatch from outside (00:00–00:10).
2. The boat heels over in stages for about one minute (00:50–01:55). The catalog says winches pull it.
3. The boat recovers in about 3 seconds (120.5 s–123.5 s). It rocks and settles (124 s–127 s).

## Proposed mechanism (INFERRED)
Weight acts down at the centre of gravity G. Buoyancy acts up at the centre B of the submerged section.
The horizontal distance between B and G is the righting arm GZ. A positive GZ turns the boat toward upright.
If G is low and a watertight superstructure adds buoyancy when the boat is inverted, GZ stays positive from 0° to 180°.
Then the inverted position is not stable. A small disturbance starts the recovery.

## Alternatives that the film does not exclude
- Water ballast that moves during the capsize.
- A pull from a line that is still attached.
- A hull form effect that a 2D section cannot show.

## What a practitioner must know to modify the model
- Inputs: section polygons, displacement, height of G, winch torque, damping.
- State: roll angle, roll rate, heave (solved from displacement).
- Transition: torque = −displacement × GZ(θ) + winch − damping × rate.
- Invariant: submerged area equals displacement at every angle.
- To change the behaviour, move G or remove the superstructure. Predict the GZ sign near 180° first.

## Testable statements (written before the build)
- P1: The default boat has one stable position, upright.
- P2: With a higher G, a stable inverted position appears or upright becomes unstable.
- P3: Without superstructure buoyancy, the boat stays capsized.

## Limits
The hull shape, the masses and the time scale are SYNTHESIZED. A passing test shows the behaviour of the model. It does not show how the 1927 boat worked.
