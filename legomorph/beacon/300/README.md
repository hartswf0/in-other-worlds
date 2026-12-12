# Post Island · LegoMorph 300

[Open the island](https://hartswf0.github.io/in-other-worlds/legomorph/beacon/300/) · [See the earlier Beacon Island desk](https://hartswf0.github.io/in-other-worlds/legomorph/beacon/) · [See the count checks](proof.json)

**What can a town still do after you make a choice?** There is one inventory. Every street fits on the wharf. Watch who gets left off the route.

## Three experiments

1. [Send a letter](https://hartswf0.github.io/in-other-worlds/legomorph/beacon/300/#94089). Five addresses get mail. The other four districts have a perfectly good road around a closed loop. Tap **Mend route**. Four sites change. Send again. All nine get mail. [See the repaired town](https://hartswf0.github.io/in-other-worlds/legomorph/beacon/300/#20777).
2. [Pin the central Exchange](https://hartswf0.github.io/in-other-worlds/legomorph/beacon/300/#94089.4). The wharf still supports 9,216 layouts. Every one of them misses four stops. Try to mend the route. Release the pin. Try again.
3. [Give the Orchard two stops](https://hartswf0.github.io/in-other-worlds/legomorph/beacon/300/#94089~42). Move the deadline from one to two, then three. The counts are 9,216, 9,216 and 27,648. Both complete routes have a straight street at stop two. The Orchard needs a bend. Choose **Make this route** to satisfy the deadline and watch the letter arrive.

## The desk

Each stamp is a rendering of the district it moves. Tap to pin its site and rotation. Pull it toward the centre. The miniature grows and the lots display the count left by the proposed drop. Red lots leave no town with full service. In full delivery mode the number on the site counts only towns that reach all nine. The two numbers at the top always distinguish fit from service.

Hold any stamp or building for an express letter. You can also drag the envelope onto its destination. The deadline applies to one dispatch. The desk finds a full route for that letter if one exists. The current solution and any pins stay on the island. The envelope charts count cumulative options, so a flat interval has a specific cause.

Tap the numerical counter for the three maps, the full delivery rule, the inventory and the arithmetic. Drag the head of a paper to keep another part of the model in view. Drag water to orbit, scroll or pinch to zoom. Tap **Plan** to inspect the street. **Build** steps through all 300 pieces. The LDR button writes the current town with one placement per step. **Remix** samples another admissible town while keeping all pins. Undo reverses edits within the session.

The island address records a one-based town number. A dot introduces pinned site numbers in row-major order, zero through eight. An optional m requires all stops. A tilde adds a recipient ID from zero through eight followed by a deadline from one through nine. Copy the address to resume the same experiment.

## What the numbers count

The [LDraw 2026-11 library](https://library.ldraw.org/) reports 17,395 shapes or patterned parts. Counting unordered, uncoloured 300-piece bags with repetition gives C(17,694, 300), about 5.687 × 10⁶⁵⁸. That calculation assigns no positions or connections. An estimate for the number of feasible models cannot be inferred by dividing this inventory count by an assumed number of modules.

Here we choose exactly **one bag** with 32 distinct designs and 78 part-colour pairs. Its wharf uses 46 pieces. Nine distinct neighbourhoods use 254. The wharf fixes the orientation. Each 6 × 6 district has one of two street types, a bend or a straight. Each has two yellow 1 × 3 tiles that extend across a boundary. A matching street has space for them. A solid edge blocks them.

| Question | Calculation | Answer |
|---|---|---:|
| How many proposals assign the nine different districts and their four rotations? | 9! × 4⁹ | 95,126,814,720 |
| How many street patterns meet both gates with five bends and four straights? | Test all 2¹² internal seam masks | 3 |
| How many layouts fit one such pattern? | 5! × 4! × 2⁴ | 46,080 |
| How many layouts fit the wharf? | 3 × 46,080 | 138,240 |
| How many deliver to all nine stops? | 2 × 46,080 | 92,160 |
| How many still fit with the central bend pinned in town 94,089? | 4! × 4! × 2⁴ | 9,216 |
| How many of those serve all nine? | Both through routes require a straight there | 0 |

Rotating a straight by 180° preserves the street but changes the building. The front is fixed. Piece permutations within identical lots, build orders and camera views never multiply the total. For a deadline the solver fixes the recipient at each permitted route position and orientation, counts the completions consistent with existing pins, and sums those disjoint counts.

## SCION experiments

These are local implementations of four research instructions on one versioned construction. Each has an observable result.

| Instruction | Intervention | Check |
|---|---|---|
| S004 · Constraint drawing | Pin one district. Recompute allowed rotations across the seams. | 4,096 masks yield three patterns. Holding a central bend closes both full routes. |
| S143 · Physics sandbox | Move a whole district while retaining each instance, checking seats and the deck. | Support and occupied cells are checked on a stud grid. The completed wharf has one connected part graph. |
| S115 · Model world resistance | Give the courier an address and a deadline. | The courier can visit five or nine stops. Requiring the second stop adds no new deliveries for the Orchard. |
| S186 · Scene operations | Commit a checked placement, undo it, restore it by address and export it. | Every accepted town number round-trips. Five sample assemblies preserve the transforms of all 1,500 type 1 records. |

### Reproducibility

The standalone page contains Three.js, the model, the source DAT files and fonts. It works without a service or network once loaded. [Source archive](Post-Island-source.zip) contains the unbundled code, exact part subset and tests. Inside its mail directory run `node audit.cjs`, `node inquiry.cjs`, then `python3 pack.py`. The optional Playwright tests use Chromium, with CHROMIUM set to its executable path if needed. Run `python3 qa/play.py 390` and `python3 qa/play.py 1180`. Run `python3 bake.py` to regenerate the cached part and stamp renderings after changing a model.

The enumerator visits all 138,240 codes. Geometric checks use complete models covering 171 combinations of plan, site, district and turn. Only the street tongues can cross a district edge. The independent pavement walk counts 116 of 116 yellow cells reached in each through pattern and 68 of 116 in the loop pattern. A second pass compares deadline counts with an exhaustive tally for 15 pin selections and verifies the four-site minimum repair at the opening town.

This models upright stud contacts and occupied volumes. The order is bottom-up and each above-ground part has support when placed. The first foundation plates lie separately on the work surface. Clutch, tipping, finger clearance, assembly of the modules in one motion and retail colour availability have not been physically tested. These results apply only to this construction grammar.

### Sources

- [The Guest Rule](https://hartswf0.github.io/in-other-worlds/desk/?island=m88), [Taxonomizer](https://hartswf0.github.io/tractor-dce-gyo/taxonomizer.html) and Fovea Morph inform the scale changes and direct manipulation.
- [In Other Worlds](https://github.com/hartswf0/in-other-worlds/tree/8df2ee6b74b0688433a62095eb1ff9bee271bcb5) provides the SCION materials and Three.js distribution.
- [LDraw source files](https://github.com/hartswf0/tractor-dce-gyo/tree/cb3ce1285ad01ee4c738e433247374c484ab3041/ldraw) retain their authors and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) headers. The page derives meshes and stamps from those files. The title opens the guide and the credits. Three.js and font licenses are included.
- Original fan model. LEGO® is a trademark of the LEGO Group, which has no affiliation with this work.
