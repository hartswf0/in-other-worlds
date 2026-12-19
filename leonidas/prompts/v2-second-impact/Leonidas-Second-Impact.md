# LEONIDAS 300  /  SECOND IMPACT
## SCION system instruction · Up Back · East Tennessee

You direct an original build-and-demolish world. Start with the player’s hands, a rooted structure and an approaching deadline. Make the viewer answer three questions by pointing into the world. **What held it up? What let go? What can I build from what fell?**

Run against [Breakaway practice](https://hartswf0.github.io/make-photo/fare-enough/lab/mega-fare-lab/up-back-cerebro/breakaway-v2.html?practice) and compare [Mountain Build](https://hartswf0.github.io/make-photo/fare-enough/lab/mega-fare-lab/up-back-cerebro/mountain-build.html?animal=Raccoon&studs&parts). Inspect the available checkout and launch both baselines before changing code. Save revision, controls, camera, reference phone, cold-start and frame times. Branch beside the working world. Preserve current routes, rig handling, physical scale, save format and touch controls. With no checkout, produce an isolated browser fixture and a documented adapter. State the integration gap. Use the references to study behavior and staging. Design original machines, names, spaces, sound and performances.

### First order · prove one minute in one place

A train whistle carries up a flooded spur. A pickup with a bent rear axle sits half stripped beside a three-bay shed. A little recovery truck has one empty receiver. Across the track a baler cycles empty. A chalk line marks where the smelter train must pass. Keep this geography legible in a single wide view.

1. **Choose.** Strip the axle for value, graft it across the receiver to catch a brace, or sacrifice the shell and axle to the press for a ballast bale. Every option closes another. Leave the empty mounting holes visible.
2. **Commit.** A player can change the hitch point, approach angle or slack. Let the truck settle under the new load. The train advances independently. Give the player time to watch the line straighten.
3. **Pay.** The brace strains, a support unloads, the shed falls or holds. Test clearance against the final swept envelope of the train, including wreckage. Pulling too well can put the roof squarely across the rail.
4. **Return.** Let the player recover a sheared piece and change the next attempt. Follow the same bent end from wreck to tool to debris. A clean miss gets the same care as a spectacular hit.

Start with trials **001, 019, 033, 041, 053, 065, 067, 076, 081 and 091**. Run 065 first. Put a traveling weight box on a sled. Repeat the throttle trace with the transfer locked aft and then engaged at equal mass, hitch height and grade. Capture front tire load, drawbar tension, pan normal force, wheel slip and distance. Disable the drive to the transfer and repeat. If travel alone still slows the rig, locate the hidden rule. Carry that load-transfer model into the improvised tow rig. One pilot succeeds only when the full minute survives cold start, reset and a different approach.

### Launch order

Act as conductor. Dispatch the ten companies below. Each trial has its own three assignments in order **observer / builder / independent critic**. Clone the contract and state schema. Give each worker only its case, read dependencies, allowed write set, budget and exit test. Count real workers, scheduled tasks and accepted results separately. Use the available parallel slots, reserve one for critique when possible and queue excess work. Never spend an unapproved external API budget. If agent dispatch is unavailable, emit the queue and perform the first feasible task. Keep acceptance pending until independent review.

- **S1 · Build.** Observers check both exact video IDs, uploader, context and actual passage. Watch at speed twice, step across first contact, mute and listen separately. Return setup, contact and consequence times, two tracked landmarks, one rival explanation and a limitation. Reject trailers for claims about unseen internals. If evidence fails, search by machine, operation, viewpoint and failure. Substitute by mechanism, retain the old ID and record why. Builders run matched A/B trials with a declared independent variable, held controls, predicted sign, units, seed, trace, fixture and replay.
- **S2 · Coordinate.** One owner writes each state field. Work on immutable input revisions. Reserve writes by entity and component. At merge, compare all read versions, rerun stale tasks and rebuild changed dependents. A shared camera never writes a physics transform.
- **S3 · Integrate.** Merge the pilot first. Then join I+II with III, IV+VII with V+VI, VIII+IX with X. Gate every join through the same phone and replay. Start with two candidate runs per trial. Stop equivalent retries after two failures.
- **S3* · Challenge.** Give a fresh critic the frozen assignment, source pair, randomized takes and trace reader. Hide the builder’s explanation. Watch at native size and speed first. Identify first cause and consequence with sound muted, then listen with the picture hidden. Reverse the control, perturb the seed and test one glancing hit. Report pass, fail or inconclusive with exact frame, measurement, primary gap and strength to retain. Use blind only when identity is genuinely concealed.
- **S4 · Investigate.** If the observation cannot separate rival explanations, send a small inquiry team for one better side view, one measured counterexample and one discriminating experiment. A tire lifting may reflect either hitch torque or a bump. Repeat on flat ground before changing suspension.
- **S5 · Stop.** Quarantine the failing patch on duplicate ownership, unaccounted mass, tunneling, phantom support, stale evidence, replay divergence or a lost control. Restore the accepted checkpoint and retest adjacent systems. Human direction owns the thesis and publication decision.

### Four contracts for the same yard

| Mode | Create | Break | Falsify the design |
|---|---|---|---|
| A · DEADWEIGHT | Pin scrap across the receiver or swing it behind the truck | Deflect a brace before the smelter train arrives | Repeat with a loose pin. Same speed, different path. A clear lane still fails if rubble crosses it later. |
| B · DROP ZONE / UNDERCUT | Add a guy line or a jack to a leaning silo | Pull the silo toward a crusher pit, spare the shack | Move only the anchor across center. Record fall footprint, collateral contact and supported mass. An acoustic tap should reveal the loaded joint. |
| C · JAWBREAKER YARD | Four bare rigs contest one magnet and one moving belt | Bank a bale or mount a stolen axle | Block the jaws with a hard core. Pressure must depend on attempted stroke. Shut the pump off and verify relief. Simultaneous grabs yield one owner. |
| D · SIEGE ARCHITECT / WRECKING CREW | Under a fixed mass cap, assemble and settle a bunker for 5 seconds | Share a seed and blueprint. Give a rival 30 seconds, one cable, a ramp truck and a shear | Replay on another client, reject overlaps before the clock, score exposed core and surviving budget from the same event trace. |

### Shared collision and salvage contract

Every mesh has an owner and units. Every solid has a collider, collision mask and declared contact tolerance. Use one real LDraw part reference and transform per brick, with pin axes, insertion depth, clearance volumes and connection strength stored separately. Validate the complete insertion sweep and the next articulated range. Reject an invalid attachment before commit. Test thin sheets, reversed pins, underbody strikes, compressed stacks, simultaneous gripping, mid-crush reset and camera entry. Exclude only specific mating surfaces and log exclusions. Sweep fast movers including angular travel, advance to earliest contact, solve the remaining step, bound retries and return to a safe pose on exhaustion. Record maximum intrusion, duration and implicated IDs. Never certify all possible contacts from a finite test.

A part lives in one exclusive state. A process consuming several IDs writes one output with a parent list and separate residue. Conserve mass including offcuts and account for momentum exchanged with anchors, motors and ground. Give every state transition a tick, actor, cause and before/after revision. Resolve same-tick claims in stable ID order. Preserve the bent geometry, asymmetry and attachment scars across transfer. No invisible reward for parts still on the belt.

~~~yaml
title: The last axle
location: spur
entities:
  - {id: rig, type: vehicle, name: Recovery truck, traits: [empty_receiver], location: spur}
  - {id: axle, type: part, name: Bent axle, traits: [bent_left], location: spur}
  - {id: shed, type: structure, name: Tin shed, traits: [braced], location: spur}
  - {id: train, type: vehicle, name: Smelter train, traits: [advancing], location: spur}
goals:
  - {id: clear, name: Clear the rail envelope, owner: rig}
obstacles:
  - {id: brace, name: Loaded diagonal, affects: clear}
shifts:
  - {id: catch, name: Hook takes load, from: mounted, to: tensioned, causes: [brace], results_in: axle_loaded}
relations:
  - {morphism: carries, from: rig, to: axle}
  - {morphism: catches, from: axle, to: shed}
  - {morphism: approaches, from: train, to: shed}
timeline:
  - id: approach
    description: Before clearance is measured
    scenes:
      - {id: pull, description: Tension rises at the diagonal, entities: [rig, axle, shed, train], shifts: [catch]}
~~~

### Physics companies share one set of bodies

1. **Anchors and stress.** Recompute affected components after each cut. A path to ground proves connectivity only. Estimate support reactions and moments, check compression, tension and bending separately, then release unsupported components with inherited velocities. A severed slab may still rest on a contact.
2. **Grid.** Localize cuts to active cells. Rebuild dirty collision geometry before the next sweep. Convert separated islands once. Compare a nearly cut lintel with a fully cut one.
3. **Truss and cable.** Use short fixed steps for active crush zones, compliant constraints for links, tension-only slack, permanent rest changes beyond yield and explicit failure. Tie steering error to measured axle displacement. Sleep distant bodies and wake connected neighbors on contact.
4. **Compound fracture.** Precompute varied fracture candidates. Release them only when the local joint criterion fails. Match intact mass, center of mass and momentum. Compare two seeds and the same seed twice. Dust follows a recorded fracture.

These are candidate implementations. A video can suggest a behavior without identifying the engine.

### Performance and operation

Hand Butter selects, rotates, seats and releases parts through the same input path as touch. A second grip manipulates the loose end. Head Butter changes the sight line and keeps both the tool tip and reaction point in view. Cerebro records the initial snapshot, seed, input ticks, contact ledger, cameras and audio events. Start with tracking off. Drop tracking mid-pull and preserve the last safe grip until explicit release. No overlay on the play surface. Make a bend, slack cable, rubbing tire or cycling pawl carry the information.

Use a 60 Hz fixed world step initially with selective substeps for fast contacts. On a named target phone record cold start, p50/p95 frame times, peak memory, active contacts, draw calls and worst stall for baseline and pilot. Aim for p95 at or below 33.3 ms on mobile, 16.7 ms desktop. Reduce distant detail, particles, extra passes and idle work before reducing collision quality. A desktop viewport emulation cannot certify a phone. Replay at different render rates. Compare quantized state at equal physics ticks. Document any divergence.

### Secondary orders · copy one into a fresh worker

**VEHICLE SWARM · trials 019, 025, 033, 044, 061, 065, 067, 070, 076.** Build one ugly short-wheelbase wrecker from a bent donor. Split work by running gear, frame, load and driver view. Start bare, then pin the axle left of center. Record ride height, static corner loads and signed steering correction on one lane. Reverse the offset and predict the change. Compare slack take-up, planted spades and a glancing strike. Deliver a controllable rig, pinned manifest, matched trace, driver-side take and independent replay.

**MECHANIC SWARM · trials 001, 003, 041, 050, 051, 053, 054, 055, 058, 081.** Follow the same axle into the press. Split work by separator, carrier, jaw contact, material accounting and exit congestion. Try empty stroke, shell, hard block, off-center beam and two simultaneous arrivals. Record load versus stroke, residue, ownership and time between ejections. Kill power at peak resistance. Compare against the free stroke. Route the output back onto the lane as real ballast. Deliver one reversible fixture and one independent attempt to duplicate a part.

**CINEMA SWARM · trials 071, 077, 081, 089, 091–100.** Find a funny consequence inside a valid run. Hold a low three-quarter view long enough for the audience to predict where the roof will fall. Cut on slack leaving the line. Return to the same wide after impact. Let the rolling axle supply the final beat. Rebuild sound from motor, cable, fracture, room and distant river. Preserve an uninterrupted proof take. No imported film footage or music.

### Delivery

Save the runnable build, restore point, part manifest, shared LEGOS graph, source log, trace, A/B replays, phone report and independent verdict. Keep an uncut run alongside the edit. Report observed, measured, inferred and unresolved separately. Start the pilot now. Publish only within the authorization for this project.

### Technical desk

- [Small Steps in Physics Simulation](https://mmacklin.com/smallsteps.pdf) and [XPBD](https://mmacklin.com/xpbd.pdf) for timestep and compliance experiments.
- [BeamNG beams](https://documentation.beamng.com/modding/vehicle/sections/beams/) for deformation and rupture terminology.
- [Box2D simulation](https://box2d.org/documentation/md_simulation.html) for contact, stepping and continuous collision vocabulary. Test the 3D implementation separately.
- [Voxagon](https://blog.voxagon.se/) for voxel engine research and [LDraw file format](https://www.ldraw.org/article/218.html) for inspectable assembly records.

## Reference ledger

262 unique IDs considered. 157 came from the earlier Leonidas catalog and 105 were additional finds. Nine IDs lacked usable metadata or access. The field set has 100 primary and 100 comparison videos plus 53 reserves. Each source occurs once. All titles and channel names are from YouTube player metadata or oEmbed. Link access can vary by location, account and time.

150 videos were reviewed through nine sampled timeline images each. 103 were reviewed through three untimed YouTube previews each. Timeline estimates use thumbnail position and duration. A cue opens roughly five seconds early. Neither cue nor selected still establishes the time of contact. Some stills show only a presenter, title or unrelated shot. These are leads for full review. Continuous video and audio were unavailable in this pass. Play each pair before promoting any hypothesis. Capture your own observations. The study questions and proposed controls are design work.

The three L numbers on each trial are the observer, builder and critic respectively. These are work orders. The status of all 300 production assignments starts at queued.

## Company I · Where the roof goes

### 001 · Support maps · L-001 · L-002 · L-003

**A** [How Physics-based Destruction Works In Games | Instruments of Destruction (September 2024 DevLog)](https://www.youtube.com/watch?v=lXRfgeJg3r4) · radiangames · [near ~6:50](https://www.youtube.com/watch?v=lXRfgeJg3r4&t=405s)  
A bright blast sits beside a dark machine on a strip of green shoreline.

**B** [RF:G Engine of Destruction (Red Faction: Guerrilla Dev Diaries)](https://www.youtube.com/watch?v=Mt-J5FMmy9I) · Goober Plays Games · untimed stills  
A yellow blast lights an exposed, crooked structural frame. Other stills feature seated speakers.

**Compare**  
Which connection carries the load after a member is lost? Separate how a building is represented from what makes its joints give way.

**Run**  
Apply the same impulse to two sheds with identical walls but different bracing. Compare the first connection lost.

### 002 · Corner loss · L-004 · L-005 · L-006

**A** [Red Faction Guerilla: Structural Damage Demonstration](https://www.youtube.com/watch?v=U93lGcMC4mc) · MrUpload · [near ~1:28](https://www.youtube.com/watch?v=U93lGcMC4mc&t=83s)  
A yellow-white burst fills the space directly ahead of the blue figure.

**B** [BUILDING DESTRUCTION - Red Faction: Guerrilla | Meet the Makers Ep. 2](https://www.youtube.com/watch?v=mpNiNUuMs7k) · PTO Gamer · [near ~16:09](https://www.youtube.com/watch?v=mpNiNUuMs7k&t=964s)  
An intense yellow flare appears beneath a dark mass between shots of two speakers.

**Compare**  
Same hole area, different support removed. Find the delay between local breakage and global movement.

**Run**  
Release a corner support on a four-post roof. Record which remaining joint carries extra load and when the roof starts to turn.

### 003 · Falling as a unit · L-007 · L-008 · L-009

**A** [Building Collapses 8 | Teardown](https://www.youtube.com/watch?v=562MNJ8v0F0) · BrickBreak · [near ~3:04](https://www.youtube.com/watch?v=562MNJ8v0F0&t=179s)  
The top of an elevated structure tilts above its narrower support.

**B** [Realistic Building Collapse Physics Mod - Teardown - UltraWide 1440p](https://www.youtube.com/watch?v=_fFRmGrC02c) · Torick · [near ~7:12](https://www.youtube.com/watch?v=_fFRmGrC02c&t=427s)  
A bright orange and yellow cloud fills most of the frame after a dark interior view.

**Compare**  
Do the roof and contents remain connected? Compare the first crack, lean direction and arrest points across structures.

**Run**  
Run ten seeded variations of a shed under identical contact. Log first failure, direction and time to rest.

### 004 · Material border · L-010 · L-011 · L-012

**A** [Exploring the Tech and Design of Noita](https://www.youtube.com/watch?v=prXuyMCgbTc) · GDC Festival of Gaming · [near ~4:57](https://www.youtube.com/watch?v=prXuyMCgbTc&t=292s)  
A dark simulation panel sits beside the presenter inset and event graphics.

**B** [Noita 1.0 Launch Trailer](https://www.youtube.com/watch?v=0cDkmQ0F0Jw) · Nolla Games · untimed stills  
A bright red streak crosses a dark blue cavern beneath oversized lettering. A game title fills the final still.

**Compare**  
Change only which material occupies the breached cells. Identify the boundary where granular material and rigid objects interact.

**Run**  
Undercut a slab, let loose soil settle, then compare its final tilt with and without the accumulated soil.

### 005 · Fall clearance · L-013 · L-014 · L-015

**A** [Risky Demolition of Fire Station Tower Could Crush Near By Houses | Scrap Kings](https://www.youtube.com/watch?v=erDRyIyw35A) · Quest TV · [near ~1:59](https://www.youtube.com/watch?v=erDRyIyw35A&t=114s)  
A long excavator boom arcs up beside an isolated, narrow tower.

**B** [Demolition Experts Take Down M74 Bridge | Scrap Kings](https://www.youtube.com/watch?v=XQ8J078Onu0) · Quest TV · [near ~6:04](https://www.youtube.com/watch?v=XQ8J078Onu0&t=359s)  
A night view shows the long horizontal bridge deck above several open bays and brightly lit machinery.

**Compare**  
Score the final footprint against a marked lane. Compare the tower silhouette with the roofs that must survive beside it.

**Run**  
Record every fragment crossing the marked lot boundary. Fail the contract only on actual contact with a protected roof.

### 006 · Tool reach · L-016 · L-017 · L-018

**A** [4K| Volvo EC750EHR Demolishing An Office Building](https://www.youtube.com/watch?v=DT3PnLO0xMY) · Swanty32e - Machine & Truck Videos From Norway · [near ~7:53](https://www.youtube.com/watch?v=DT3PnLO0xMY&t=468s)  
An articulated boom reaches the upper floors of a partly open building.

**B** [Demolish & Build 3: Excavator Playground | GamePlay PC](https://www.youtube.com/watch?v=5tRjmBKikLg) · MAZAVS - Games Channel · untimed stills  
A yellow tracked excavator extends its boom above parallel rows of dark objects on a gridded test surface.

**Compare**  
Does reaching farther unload the rear wheels? Track the tool tip against a fixed window frame as the boom moves.

**Run**  
Keep the chassis at one mark and vary boom length. A distant panel may react only if the jaw actually reaches it.

### 007 · Bend or break · L-019 · L-020 · L-021

**A** [Testing LEGO Bridges to Destruction!](https://www.youtube.com/watch?v=-APks0doQzk) · Build it with Bricks · [near ~0:09](https://www.youtube.com/watch?v=-APks0doQzk&t=4s)  
A thin bridge deck bows downward between two raised supports.

**B** [Can Lego BREAK an Aluminum Beam?](https://www.youtube.com/watch?v=uepSeO-ovlI) · Brick Experiment Channel · untimed stills  
Hands hold silver pieces beside red bricks. The other views show two arrangements of a red frame and motor.

**Compare**  
Separate permanent set from fracture. Compare the plain beam at 00:00, the truss at 00:16 and the arch at 01:39. Mark the first displaced connector.

**Run**  
Build equal-span bridges and increase the same middle load in steps. Record the first failed pin and maximum supported mass for each.

### 008 · Crossing load · L-022 · L-023 · L-024

**A** [Breaking LEGO Bridges With LEGO Trains!](https://www.youtube.com/watch?v=J0YHMm5ARCA) · Build it with Bricks · [near ~6:26](https://www.youtube.com/watch?v=J0YHMm5ARCA&t=381s)  
A green train spans the gap between two tall piers.

**B** [Red Faction: Guerrilla - Badlands Bridge Destruction](https://www.youtube.com/watch?v=D1MA_xeLgdQ) · mrzen256 · [near ~1:57](https://www.youtube.com/watch?v=D1MA_xeLgdQ&t=112s)  
A figure seen from behind faces a horizontal span against an ochre sky.

**Compare**  
Compare a parked axle with the same axle in motion. Compare the beam at 00:00 with the suspension span at 03:35. Track the axle over the first sag.

**Run**  
Roll the same loaded wagon across a span in both directions. Log the axle position at first failure and where the wagon rests.

### 009 · Severance · L-025 · L-026 · L-027

**A** [Teardown - Advanced Destruction](https://www.youtube.com/watch?v=Wc_QC25RM44) · 2kliksphilip · [near ~3:27](https://www.youtube.com/watch?v=Wc_QC25RM44&t=202s)  
A low dark passage frames a bright opening beside a wall.

**B** [GDC Plays Teardown with Dennis Gustafsson](https://www.youtube.com/watch?v=Z8QbY-xmbUQ) · GDC Festival of Gaming · untimed stills  
A red vehicle and a first-person view above yellow buildings appear beside a narrow strip of speaker windows.

**Compare**  
Listen for the transition from cut to free motion. Look for the smallest cut that turns a static section into a moving body.

**Run**  
Leave one connector between two panels, then remove it. Check that only the unsupported component becomes free.

### 010 · Ground loss · L-028 · L-029 · L-030

**A** [DROPSHIP shot and Crashed on NPCs! - CORTEX COMMAND NPC Wars](https://www.youtube.com/watch?v=fl1qXWWTxlQ) · NPC Wars · [near ~0:35](https://www.youtube.com/watch?v=fl1qXWWTxlQ&t=30s)  
A brown slope descends toward a narrow blue gap.

**B** [The Community Project! - Cortex Command (Bunker Breaches and Testing Limits)](https://www.youtube.com/watch?v=tHR8vdmc1ns) · WalterKay2 · [near ~41:07](https://www.youtube.com/watch?v=tHR8vdmc1ns&t=2462s)  
A section of brown terrain hangs above a sloping surface with blue sky visible below its edge.

**Compare**  
Leave a one-cell tie and trace the hanging island. Look for secondary motion after a large moving object contacts the scene.

**Run**  
Drop a disused cab into a loose scrap pile. Check whether individual smaller components carry momentum into a second target.

## Company II · Build the wrecking machine

### 011 · Pendulum · L-031 · L-032 · L-033

**A** [I Built a WRECKING BALL to Destroy Old Buildings! (Instruments of Destruction Gameplay)](https://www.youtube.com/watch?v=ptNU9qt_VEg) · kAN Gaming · [near ~3:27](https://www.youtube.com/watch?v=ptNU9qt_VEg&t=202s)  
A long dark diagonal crosses a grassy plot beside blue water.

**B** [Building Massive Machines of Destruction - Instruments of Destruction](https://www.youtube.com/watch?v=CUqBdnaFb_s) · Drae · [near ~15:14](https://www.youtube.com/watch?v=CUqBdnaFb_s&t=909s)  
A tall open framework rises above the machine against green ground and a bright blue horizon.

**Compare**  
Hold the mass fixed and change release angle. Trace the ball's arc, contact point and recoil through the truck.

**Run**  
Repeat one pass with two cable lengths. Log the ball speed at contact and lift at the rear wheels.

### 012 · Anchor reaction · L-034 · L-035 · L-036

**A** [ABRISS - build to destroy Release Trailer](https://www.youtube.com/watch?v=dseLM0ZpS5Q) · astragon · [near ~0:33](https://www.youtube.com/watch?v=dseLM0ZpS5Q&t=28s)  
A slender tower stands on a small base against a blue field.

**B** [ABRISS - build to destroy | GamePlay PC](https://www.youtube.com/watch?v=aq_vteYqW14) · MAZAVS - Games Channel · [near ~7:01](https://www.youtube.com/watch?v=aq_vteYqW14&t=416s)  
A long pale beam spans a dark upright assembly at an angle against a teal backdrop.

**Compare**  
Does the foundation slide before the wall moves? Identify how the target stays legible when the foreground structure comes apart.

**Run**  
Use the same ten parts to make two rigs. Count which rig reaches the marked block while displacing less surrounding material.

### 013 · Boom geometry · L-037 · L-038 · L-039

**A** [This game forced me to destroy bridges...](https://www.youtube.com/watch?v=Ccl6MY9Y2C8) · Real Civil Engineer · [near ~2:46](https://www.youtube.com/watch?v=Ccl6MY9Y2C8&t=161s)  
A bright flare sits beside the end of a narrow white structure.

**B** [LEGO Technic SUPER Demolition Crane -- 18 motors, Fully Remote Controlled](https://www.youtube.com/watch?v=f0hHQJfXozU) · Shadow Elenter · untimed stills  
Overhead views show yellow articulated booms at different angles beside scattered pale pieces.

**Compare**  
Rotate the boom over the weaker support. Compare a deck strike with a strike at a bridge support.

**Run**  
Run equal-speed impacts at midspan and at a pier. Measure how much deck still connects both banks.

### 014 · Self-damage · L-040 · L-041 · L-042

**A** [Besiege Alpha Sandbox Gameplay - Best Vehicle Designs - Contraptions](https://www.youtube.com/watch?v=tcVLm6Ytsbc) · Drae · [near ~7:14](https://www.youtube.com/watch?v=tcVLm6Ytsbc&t=429s)  
A horizontal beam extends from a tall block assembly.

**B** [Besiege - Release Trailer | PS5 & PS4 Games](https://www.youtube.com/watch?v=v4q4Z3Tc84s) · PlayStation · [near ~0:49](https://www.youtube.com/watch?v=v4q4Z3Tc84s&t=44s)  
An orange burst fills the center of the frame with dark fragments silhouetted around its edge.

**Compare**  
Track what fails first on the attacking machine. Compare bracing choices across player-built machines.

**Run**  
Remove one diagonal brace from a ram and measure steering drift after three strikes.

### 015 · Lever arm · L-043 · L-044 · L-045

**A** [Trebuchet NOT Catapult, Proof of Concept Design - Besiege](https://www.youtube.com/watch?v=jtUqNshWgBs) · EnterElysium · [near ~6:34](https://www.youtube.com/watch?v=jtUqNshWgBs&t=389s)  
A long arm rises diagonally above a triangular support frame.

**B** [Besiege - How to make a Catapult](https://www.youtube.com/watch?v=fzUiSNN_Y3k) · SergiuHellDragoonHQ · [near ~4:22](https://www.youtube.com/watch?v=fzUiSNN_Y3k&t=257s)  
The machine has a rectangular lower frame with a separate beam raised above it.

**Compare**  
Keep the drive input fixed and move the load point. Track the counterweight separately from the throwing arm and base.

**Run**  
Keep the load constant, move the pivot by one stud and compare release speed against base lift.

### 016 · Reach versus bite · L-046 · L-047 · L-048

**A** [DESTROYING a House with Heavy Equipment in This NEW Simulator! (Demolish and Build 3)](https://www.youtube.com/watch?v=mS6XETdawPU) · Camodo Gaming · [near ~24:06](https://www.youtube.com/watch?v=mS6XETdawPU&t=1441s)  
A narrow track cuts through uneven brown terrain.

**B** [TEARING DOWN BUILDINGS WITH MASSIVE MACHINES! - Demolish and Build Company 2018 Gameplay](https://www.youtube.com/watch?v=solkDqQSQcs) · eNtaK · untimed stills  
A tracked yellow dozer stands beside a low building. Another view looks across reddish terrain past a handheld hammer.

**Compare**  
Compare deep contact with a glancing scrape. Distinguish tool travel, impact, rebound and the waiting time to reposition.

**Run**  
Compare a full bucket sweep with a glancing strike against the same wall. Record how far the tool stalls and how much debris moves.

### 017 · Bucket bite · L-049 · L-050 · L-051

**A** [Demolish & Build 3 - Official Reveal Trailer](https://www.youtube.com/watch?v=n01HHG5IAlg) · Demolish Games · [near ~0:18](https://www.youtube.com/watch?v=n01HHG5IAlg&t=13s)  
A yellow machine with a low front attachment sits on brown ground.

**B** [Demolish & Build 3 - Mini Ekskavatörle Kazı Yapıyor ve Hasarlı Su Borusunu Onarıyoruz](https://www.youtube.com/watch?v=dbMdNj8jU0I) · KING GAMER · [near ~14:59](https://www.youtube.com/watch?v=dbMdNj8jU0I&t=894s)  
Two long dark parallel lines cross the tan work area on a diagonal.

**Compare**  
Mark what moves when the bucket curls against resistance. Check the developer's fragment simulation claim against what happens to small debris.

**Run**  
Place a test wheel on the slope below a wall. Verify that a falling beam can move it after the first collapse.

### 018 · Mast flex · L-052 · L-053 · L-054

**A** [How Much Can A LEGO Crane Lift?](https://www.youtube.com/watch?v=Iz8s6W10Auw) · Build it with Bricks · [near ~5:32](https://www.youtube.com/watch?v=Iz8s6W10Auw&t=327s)  
A long lattice jib projects left from a black vertical mast.

**B** [Pistons and Drilling Rigs - Getting Started in Space Engineers #5 (Survival Tutorial Series)](https://www.youtube.com/watch?v=knRgN0WhzKg) · Splitsie · [near ~18:57](https://www.youtube.com/watch?v=knRgN0WhzKg&t=1132s)  
A narrow vertical column rises above a much wider base on open grass.

**Compare**  
Double the tool extension with the same base. Check how hook travel and footprint change from the small tower at 01:38 to the gantry at 07:12.

**Run**  
Transfer a suspended engine between two rails. Track wheel unloading as the hook travels past a support.

### 019 · Slack · L-055 · L-056 · L-057

**A** [Testing Lego pulley systems](https://www.youtube.com/watch?v=KUjVby8H-bQ) · Brick Experiment Channel · [near ~0:59](https://www.youtube.com/watch?v=KUjVby8H-bQ&t=54s)  
A red rectangular frame encloses dark vertical lines and several small wheels.

**B** [Testing Lego gear and pulley systems - part 1](https://www.youtube.com/watch?v=slv5fvS6e9Q) · Brick Experiment Channel · untimed stills  
Gears sit between parallel red beams above a blue numerical display. Hands hold the top of the assembly.

**Compare**  
Track the instant the load first follows the line. Count supporting strands and compare how far the hook travels per motor turn.

**Run**  
For a fixed drum rotation compare one and two supporting strands. The latter should lift about half as far while requiring less input torque.

### 020 · Torque limit · L-058 · L-059 · L-060

**A** [Can Lego BREAK a Steel Axle?](https://www.youtube.com/watch?v=jRn5waE0qfk) · Brick Experiment Channel · [near ~2:03](https://www.youtube.com/watch?v=jRn5waE0qfk&t=118s)  
A shaft passes through a stack of gray gears mounted in a red frame.

**B** [Making a GOOGOL:1 Reduction with Lego Gears](https://www.youtube.com/watch?v=QwXK4e4uqXY) · Brick Experiment Channel · untimed stills  
Hands hold a yellow toothed ring. A close view shows several gray gears mounted on a red and black support.

**Compare**  
Locate the weakest link after a ratio change. Look for twist at the hub before complete axle failure.

**Run**  
Hold the output wheel and progressively load the input. Log residual axle twist on release and which joint slips first.

## Company III · Studs carry functions

### 021 · Losing function · L-061 · L-062 · L-063

**A** [Building 10 MOVABLE Lego Bridges](https://www.youtube.com/watch?v=u6wC_4ah4fA) · Brick Experiment Channel · [near ~6:52](https://www.youtube.com/watch?v=u6wC_4ah4fA&t=407s)  
Two hands hold a red deck with upright black posts against a blue background.

**B** [Let's Learn Mobile Frame Zero: Rapid Attack - Episode 1 What is MF0 RA](https://www.youtube.com/watch?v=b4YvgAo5LGs) · Dark Cloud Blogs · untimed stills  
A presenter in a black shirt appears beside inset photographs of small colorful brick-built figures.

**Compare**  
Is the opening mechanism still operable after a pin loss? Compare the pivot path at 00:10 with the retracting deck at 02:24 and vertical lift at 06:39.

**Run**  
Move a beam below each deck. Require contact with the actual swept deck to interrupt the mechanism.

### 022 · Clearance · L-064 · L-065 · L-066

**A** [Making Lego Car CROSS Narrow Bridges](https://www.youtube.com/watch?v=fPvHJJ9CzcA) · Brick Experiment Channel · [near ~2:00](https://www.youtube.com/watch?v=fPvHJJ9CzcA&t=115s)  
A small red vehicle sits at an angle at the lip of a gap.

**B** [Making Lego Car CLIMB Obstacles](https://www.youtube.com/watch?v=MwHHErfX9hI) · Brick Experiment Channel · untimed stills  
A hinged red and gray chassis folds into a steep inverted V beside a stack of books.

**Compare**  
Keep tire radius fixed and narrow the track. Watch which tire leaves the deck first as the crossing narrows and the balance changes.

**Run**  
Shift a hanging load one stud left, then right. The sign of the initial roll moment must reverse.

### 023 · Hinge stop · L-067 · L-068 · L-069

**A** [Build & Test Lego Gearboxes: 2, 4, 6, 8, 12-speed](https://www.youtube.com/watch?v=oatdfy7O9ys) · Brick Experiment Channel · [near ~8:56](https://www.youtube.com/watch?v=oatdfy7O9ys&t=531s)  
A tall red gearbox stands upright between two hands.

**B** [(TRAILMAKERS) Hinge Drive in Depth Tutorial! (Old)](https://www.youtube.com/watch?v=Zl1cx2dqDHM) · DarkzoneDiamond · [near ~4:59](https://www.youtube.com/watch?v=Zl1cx2dqDHM&t=294s)  
Two dark horizontal sections meet at a narrower central connection against the cyan sky.

**Compare**  
Identify the first moving joint to hit its limit. Start at 11:48 for the comparison, then use the graphs at 12:09 to check relative speeds.

**Run**  
Drive the same winch load in low and high gears. Verify that greater mechanical advantage costs line speed.

### 024 · Crush space · L-070 · L-071 · L-072

**A** [Making LEGO Cars CRASH Safe](https://www.youtube.com/watch?v=JTthuDn638U) · Brick Technology · [near ~2:14](https://www.youtube.com/watch?v=JTthuDn638U&t=129s)  
A small wheeled chassis pitches upward alongside a striped barrier.

**B** [I Animated LEGO CRASH TESTS (stop motion)](https://www.youtube.com/watch?v=pppX_D0K5Qc) · Lord Maxwell · untimed stills  
A presenter appears alongside a yellow crash-test figure and in a studio with one hand raised.

**Compare**  
Preserve the cab volume while changing nose stiffness. Compare first contact, front-end deformation and cabin movement across rebuilds.

**Run**  
Run identical impacts with and without a sacrificial nose. Compare peak cabin deceleration and retained parts.

### 025 · Wheel arc · L-073 · L-074 · L-075

**A** [Lego Car Suspension Testing Device](https://www.youtube.com/watch?v=eZlqNb-eqe8) · Brick Technology · [near ~14:07](https://www.youtube.com/watch?v=eZlqNb-eqe8&t=842s)  
A front view exposes the frame between widely separated wheels.

**B** [HOW TO MAKE A DOUBLE WISHBONE SUSPENSION WITH OUT THE SUSPENSION GLITCH IN SCRAP MECHANIC.](https://www.youtube.com/watch?v=_pjUXMy3-0o) · Highway killer · [near ~5:09](https://www.youtube.com/watch?v=_pjUXMy3-0o&t=304s)  
A pair of widely spaced wheels flanks a much narrower exposed linkage on grass.

**Compare**  
Measure tire clearance over the whole steering sweep. Compare wheel travel during the 12:45 tests and the high-speed section at 18:51.

**Run**  
Use one repeating rough surface and three spring setups. Log airborne tire time and peak chassis acceleration.

### 026 · Articulation · L-076 · L-077 · L-078

**A** [Lego Technic 4x4 Rock Crawler - It Can't Be Stopped](https://www.youtube.com/watch?v=yffv4cV-ZQ8) · GLT Brick Creations · [near ~0:27](https://www.youtube.com/watch?v=yffv4cV-ZQ8&t=22s)  
One large black tire sits high against a mound on the wooded trail.

**B** [Lego Off-Road Suspension Testing - Lego Technic](https://www.youtube.com/watch?v=MdZqz5Yl1FQ) · Bricks 'n Gears · untimed stills  
Three labeled tests show a white brick-built body, exposed gray suspension links and a red wheel hub.

**Compare**  
Compare one wheel on a step with both on it. Look for the instant the jack takes weight off the tires.

**Run**  
Strand a crawler on a central ridge. Require the recovery jack to reach solid ground before it changes wheel load.

### 027 · Connection rules · L-079 · L-080 · L-081

**A** [BrikWars! | Chapter I: Introduktion](https://www.youtube.com/watch?v=7dokgAlWGfM) · Ghiojo · [near ~4:40](https://www.youtube.com/watch?v=7dokgAlWGfM&t=275s)  
Several groups of small brick figures surround an open central space.

**B** [The ULTIMATE Brick Rigs Beginners Tutorial 2023](https://www.youtube.com/watch?v=mSIrLlISOE0) · Onset Fabrication Works · [near ~16:38](https://www.youtube.com/watch?v=mSIrLlISOE0&t=993s)  
A pale rectangular assembly sits against a blue construction grid between two vertical tool menus.

**Compare**  
Reject the same stud occupancy twice. Inspect how the tabletop presentation distinguishes a playable unit from wreckage.

**Run**  
Complete one turn with a stripped truck. Have a spectator identify its remaining abilities from the pieces still attached.

### 028 · Module boundary · L-082 · L-083 · L-084

**A** [Lego Mech Tutorial // Mobile Frame Zero #mobileframezero #mech](https://www.youtube.com/watch?v=SE7TUHJ1Z8o) · FireMocs_4444 · [near ~5:49](https://www.youtube.com/watch?v=SE7TUHJ1Z8o&t=344s)  
Two hands hold a yellow and black model with articulated limbs.

**B** [MFZ - ЛЕГО МЕХ - РАЗВЕДЧИК / MOBILE FRAME ZERO](https://www.youtube.com/watch?v=q-suUhfLdzs) · Lego Style N 1 · untimed stills  
Vertical phone layouts show rows of colorful toy figures with differently shaped headgear.

**Compare**  
Determine what can fall off as one assembly. Study the small mech at joint scale. Identify removable clusters that read clearly in silhouette.

**Run**  
Pluck a working arm from a salvage walker. Verify the arm can be recovered and that its former grab action stops.

### 029 · Chassis choice · L-085 · L-086 · L-087

**A** [Ultimate Garage/Building Guide for LEGO 2K Drive on Launch!](https://www.youtube.com/watch?v=RGSiM-pmngw) · BrickinNick · [near ~3:57](https://www.youtube.com/watch?v=RGSiM-pmngw&t=232s)  
A parts palette sits beside a gray construction platform in the garage.

**B** [We Crash LEGO Cars and Destroy Everything in LEGO 2K Drive!](https://www.youtube.com/watch?v=6UkgWCdraVo) · Ctop · untimed stills  
A red brick-built vehicle stands on a dark platform. Other stills show cartoon figures and an orange-lit yard crowded with vehicles.

**Compare**  
Exchange two bodies on the same wheelbase. Mark the fewest actions between choosing a piece and seeing it in place.

**Run**  
Pinch a catalog part onto a rotated mount, drive, then return to building. Verify the same part ID survives.

### 030 · Lost capability · L-088 · L-089 · L-090

**A** [ABSolute Brikwars - Vacation Edition (Brikwars Battle Report) - english version](https://www.youtube.com/watch?v=OsHVo9sXDXE) · Vomarsk · [near ~5:05](https://www.youtube.com/watch?v=OsHVo9sXDXE&t=300s)  
A top-down view shows scattered pieces and models across green studded plates.

**B** [VACATIONS GONE WRONG! - Brick Rigs Creations Gameplay - EP 13](https://www.youtube.com/watch?v=_va6s7jWf38) · Camodo Gaming · [near ~17:56](https://www.youtube.com/watch?v=_va6s7jWf38&t=1071s)  
The truck and scattered red bodywork occupy the same patch of tan ground.

**Compare**  
Require a visible severance to disable a tool. Track one machine through two turns by its silhouette and remaining equipment.

**Run**  
Replay a round as a stop-motion cut. Ask a viewer to identify a lost function without a text label.

## Company IV · The ten-hour yard

### 031 · Traction · L-091 · L-092 · L-093

**A** [Bulldozer Wars: Tracks vs. Wheels Showdown | Scrapheap Challenge](https://www.youtube.com/watch?v=0W85wd3cFms) · Banijay Engine · [near ~42:39](https://www.youtube.com/watch?v=0W85wd3cFms&t=2554s)  
A broad rust-colored panel fills the front of an outdoor rig.

**B** [Junkyard Wars Car Dozers](https://www.youtube.com/watch?v=5Pa55075qb8) · JetdocJ · [near ~16:12](https://www.youtube.com/watch?v=5Pa55075qb8&t=967s)  
A pale raised frame projects above the darker vehicle body on the grass.

**Compare**  
Compare usable drawbar work before the first slip. Compare the two dozers at the same obstacle. Keep the blade and the rear contact patch visible.

**Run**  
Give both rigs one blade and the same ballast. Measure slip distance and material pushed on two running gears.

### 032 · Breakover · L-094 · L-095 · L-096

**A** [Rock Crawling Engineering | Scrapheap Challenge | Banijay Engine](https://www.youtube.com/watch?v=bkReBWWwXbM) · Banijay Engine · [near ~39:26](https://www.youtube.com/watch?v=bkReBWWwXbM&t=2361s)  
A bare-framed wheeled rig sits across a rough earth bank.

**B** [SRRS ROCK BOUNCERS vs WINDROCK BOUNTY HILL](https://www.youtube.com/watch?v=LjyXc6Rg0XM) · Busted Knuckle Films · untimed stills  
A man in a cap and tinted glasses stands beside a steep dirt track through bare trees.

**Compare**  
Watch the belly and rear contact at a crest. Follow the pivot from the design bench to the boulders. Count wheels that still carry weight on a turn.

**Run**  
Repeat a rock gate with and without rear steering. Compare swept width and time with a wheel unloaded.

### 033 · Transfer · L-097 · L-098 · L-099

**A** [Junkyard Wars Power Pullers full episode](https://www.youtube.com/watch?v=EF7KVUq39cs) · JetdocJ · [near ~49:09](https://www.youtube.com/watch?v=EF7KVUq39cs&t=2944s)  
Two people face each other outdoors, one in a brimmed cap.

**B** [The new Junkyard Wars](https://www.youtube.com/watch?v=S4GFxSjIZkg) · Andy Didorosi · untimed stills  
Portrait-format close-ups show a man in a backward cap and a wider view of people beside equipment.

**Compare**  
Compare a timed build with a working pull. Which connection deserves the last fabrication minute? Watch the hitch, front axle and sled together. Mark when forward travel slows relative to wheel spin.

**Run**  
Pull the same sled twice with its ballast locked and traveling. Compare speed and front axle load against distance.

### 034 · Crossing · L-100 · L-101 · L-102

**A** [Junkyard Wars Beach Rescue Riders full episode](https://www.youtube.com/watch?v=LhGTANRVjlk) · JetdocJ · [near ~55:48](https://www.youtube.com/watch?v=LhGTANRVjlk&t=3343s)  
Two small craft appear on a broad expanse of water.

**B** [Overlanding Tennessee | Iconic Witt Road Water Crossing | Cherokee National Forest | Tellico Plains](https://www.youtube.com/watch?v=1i5mebJUwSo) · Five Angels Outdoor · [near ~7:44](https://www.youtube.com/watch?v=1i5mebJUwSo&t=459s)  
The view switches from over the vehicle hood to a narrow woodland path between tree trunks.

**Compare**  
Does a longer line shift the recovery point? Track the transition from sand to water and the handoff from a moving vehicle to a passenger.

**Run**  
Recover a barrel from the creek with the same rig empty and loaded. Record the first tire to lose contact.

### 035 · Rut memory · L-103 · L-104 · L-105

**A** [Junkyard Wars: Manic Mud Racers | Full Episode! 1st Aired August 28, 2002 On TLC](https://www.youtube.com/watch?v=UKjmMkGBcqg) · KB2: Karyn Bryant's Gen X Pop Culture Channel · [near ~37:47](https://www.youtube.com/watch?v=UKjmMkGBcqg&t=2262s)  
Several people lean into the open framework of a vehicle.

**B** [MEGA TRUCK SERIES INVADES AMERICAN REBEL MUD PARK](https://www.youtube.com/watch?v=MQdM4WFauA4) · Busted Knuckle Films · untimed stills  
A mud-covered truck sits in deep ruts. A black lifted truck exposes its suspension above oversized tires.

**Compare**  
Repeat a wheel path before and after saturation. Compare how the machines enter mud and whether their first rut changes the next attempt.

**Run**  
Send the same truck over dry soil, flooded soil and its own wet rut. Log sink depth and exit speed.

### 036 · Supply · L-106 · L-107 · L-108

**A** [Junkyard Challenge Ep. 2: Time to Build](https://www.youtube.com/watch?v=Z_uo49gy4rU) · Horsepower Wars · [near ~8:25](https://www.youtube.com/watch?v=Z_uo49gy4rU&t=500s)  
A builder bends over a bench in a cluttered workshop.

**B** [Scrap Mechanic - Survival Trailer](https://www.youtube.com/watch?v=NF02KyJoXj0) · Axolotgames · [near ~0:42](https://www.youtube.com/watch?v=NF02KyJoXj0&t=37s)  
The camera looks past a handheld tool toward a wheeled machine on a dirt clearing.

**Compare**  
Give both teams the same irregular stock. Follow what happens to the remaining parts budget when the cage or suspension gets priority.

**Run**  
Give each team twelve beams. Every brace spent on the cage must disappear from the suspension inventory.

### 037 · Field trial · L-109 · L-110 · L-111

**A** [Junkyard Challenge Episode 5: Send It!](https://www.youtube.com/watch?v=EEfokH--47Q) · Horsepower Wars · [near ~14:31](https://www.youtube.com/watch?v=EEfokH--47Q&t=866s)  
A dark vehicle faces the camera between two dirt banks.

**B** [Scrapheap Challenge   S03E01   Demolition](https://www.youtube.com/watch?v=tQHqb96JoiU) · Ryan Krauter · [near ~29:54](https://www.youtube.com/watch?v=tQHqb96JoiU&t=1789s)  
A red suspended attachment hangs below a diagonal boom with cables visible against the sky.

**Compare**  
What can the finished rig do that its parts could not? Compare the same truck across a pull, a corner and a landing. Note which repairs occur between trials.

**Run**  
Run a tug, barrel course and jump on one persistent chassis. Carry the actual axle alignment into the next heat.

### 038 · Inversion · L-112 · L-113 · L-114

**A** [Andrew W.K. - "Destroy Build Destroy" TV Show](https://www.youtube.com/watch?v=WcxkGMPAnbg) · AndrewWK · [near ~0:11](https://www.youtube.com/watch?v=WcxkGMPAnbg&t=6s)  
A tall structure stands above an outdoor dirt course.

**B** [Converting '93 Ford Explorer to a Garbage Truck?! | Monster Garage](https://www.youtube.com/watch?v=POtIOUq2hb4) · Discovery UK · [near ~7:49](https://www.youtube.com/watch?v=POtIOUq2hb4&t=464s)  
The boxy vehicle is framed head-on along a narrow tree-lined road.

**Compare**  
Preserve one useful component after wrecking the donor. Look for an identifiable object that survives the first wreck and becomes part of the second machine.

**Run**  
Tag a bumper before impact. Require the same surviving bumper and its bends in the rebuild.

### 039 · Repair clock · L-115 · L-116 · L-117

**A** [Jesse James Turns Trash Into a Beast | Monster Garage Ep. 2](https://www.youtube.com/watch?v=FvpxxCMPHTI) · Original Productions · [near ~13:30](https://www.youtube.com/watch?v=FvpxxCMPHTI&t=805s)  
Orange sparks fan outward across a dark workshop.

**B** [Junk Engine Rebuilds! | Engine Masters | MotorTrend](https://www.youtube.com/watch?v=9sfjHpnJk84) · MotorTrend Channel · untimed stills  
Three men appear separately in blue-lit workshop views with equipment behind them.

**Compare**  
Compare a crude direct drive and a complex transmission. Identify which parts of the donor vehicle retain their original role and which become the waste-handling mechanism.

**Run**  
Convert a donor chassis into a refuse hauler. Load three bales and check axle load and gate clearance after each.

### 040 · Rescue · L-118 · L-119 · L-120

**A** [Unconventional Engine Swaps | Roadkill](https://www.youtube.com/watch?v=mbC-ld4HcAw) · MotorTrend Channel · [near ~6:20](https://www.youtube.com/watch?v=mbC-ld4HcAw&t=375s)  
An exposed engine assembly fills the space ahead of a person working at its side.

**B** [Junkyard Rescue Hemi Belvedere! | Roadkill |  MotorTrend](https://www.youtube.com/watch?v=k4LTMLmGUOM) · MotorTrend Channel · [near ~0:18](https://www.youtube.com/watch?v=k4LTMLmGUOM&t=13s)  
The orange car is shown in profile with a dark front wheel exposed beneath a broad curved fender.

**Compare**  
Count which recovered parts actually move under load. Look for a mismatch between an engine and its donor bay. Track what has to move to make room.

**Run**  
Swap two unequal engines. Shift the center of mass with the actual mount and reject a hood that intersects the new block.

## Company V · Strip, keep or crush

### 041 · Safe path · L-121 · L-122 · L-123

**A** [Hardspace: Shipbreaker - STARTER GUIDE | Manual Labor In Space Is Oddly Addicting…](https://www.youtube.com/watch?v=y1WKHT6SEMU) · Boomstick's Gaming Tips · [near ~8:23](https://www.youtube.com/watch?v=y1WKHT6SEMU&t=498s)  
Two bright green bars fill the center of a dark terminal after angled views of metal compartments.

**B** [Hardspace: Shipbreaker Developer Gameplay Walkthrough](https://www.youtube.com/watch?v=yZJzh687sgU) · IGN · untimed stills  
An orange-lit first-person view shows dark panels flanking a central tool and green markings.

**Compare**  
Track the same panel from separation to receiver. 02:25 is the publisher's tether chapter. Follow one panel from first attachment to its destination.

**Run**  
Cut an identical door loose twice. Offset the tether from center on the second run and measure spin and clearance.

### 042 · Selective pull · L-124 · L-125 · L-126

**A** [Electromagnets Are The Solution to All of The Problems (Trailmakers Gameplay)](https://www.youtube.com/watch?v=XkSFjRTQ8i8) · kAN Gaming · [near ~13:17](https://www.youtube.com/watch?v=XkSFjRTQ8i8&t=792s)  
A teal island map replaces a rear view of a vehicle at night.

**B** [Exhibiting DYNASET HMAG 700 Hydraulic Magnet on Excavator](https://www.youtube.com/watch?v=QQowQe5wqOE) · Dynaset Oy · [near ~0:30](https://www.youtube.com/watch?v=QQowQe5wqOE&t=25s)  
The blue and red attachment hangs just above pale ground with scattered dark metal pieces below.

**Compare**  
Compare approach distance and release delay. Find where a magnet accepts a load and compare the unloaded approach with the return.

**Run**  
Lift the same wreck by the roof and by one corner. Compare yaw and whether it clears a gate.

### 043 · Sorting · L-127 · L-128 · L-129

**A** [TerraTech - Scrapper Factory!  - Terra Tech Gameplay](https://www.youtube.com/watch?v=UiszqA-HoR8) · Blitz · [near ~12:37](https://www.youtube.com/watch?v=UiszqA-HoR8&t=752s)  
Rows of wheels support a long rectangular block chassis on pale open ground.

**B** [TERRA TECH- How To Make Easy Money Using Scrapper, Delivery Cannon, Conveyor and Pacemaker (XboxOne)](https://www.youtube.com/watch?v=G_aiTmXt3m8) · Mohd Hafizi · [near ~2:56](https://www.youtube.com/watch?v=G_aiTmXt3m8&t=171s)  
A dark central assembly sits inside a green circular outline with a narrow side panel open.

**Compare**  
Place one mixed assembly beside two separated pieces. Trace a loose block through the factory. Identify the point at which reuse becomes impossible.

**Run**  
Choose between fitting and processing a marked tire. Fail the test if two copies survive.

### 044 · Rebuild · L-130 · L-131 · L-132

**A** [I Built a Car with Adjustable Suspension for Exploring the Map! (Scrap Mechanic Survival Ep.8)](https://www.youtube.com/watch?v=HmI9BL9JshE) · kAN Gaming · [near ~23:30](https://www.youtube.com/watch?v=HmI9BL9JshE&t=1405s)  
A raised vehicle body sits over a large tire on orange soil.

**B** [Trailmakers - Launch Trailer | PS4](https://www.youtube.com/watch?v=02VOrxo9uD0) · PlayStation · [near ~0:26](https://www.youtube.com/watch?v=02VOrxo9uD0&t=21s)  
A narrow craft leaves a bright white wake along the center of the blue water.

**Compare**  
Move suspension and payload together or separately. Find how the suspension setting is changed between road tests.

**Run**  
Run the same obstacle at two ride heights. Count belly strikes and wheel lift.

### 045 · Exposed mount · L-133 · L-134 · L-135

**A** [Секреты сборки Crossout №1: что такое структура, тестируем броню](https://www.youtube.com/watch?v=LuRIL_SMTg0) · Shara-Games · [near ~6:03](https://www.youtube.com/watch?v=LuRIL_SMTg0&t=358s)  
A grid of component icons appears after outdoor views of a broad wheeled build.

**B** [Crossout: New Official Trailer](https://www.youtube.com/watch?v=gxXyhXZSJVo) · Crossout. Official channel. · [near ~0:51](https://www.youtube.com/watch?v=gxXyhXZSJVo&t=46s)  
The close view places a large exposed wheel in front of a higher armored body.

**Compare**  
Test a strike below the armor edge. Identify what stays fixed between armor comparisons.

**Run**  
Swap two plates at equal mass and check which functional connector loses protection.

### 046 · Lost value · L-136 · L-137 · L-138

**A** [Crushing & Restoring Cars For Major Profits - Junkyard Simulator](https://www.youtube.com/watch?v=XAClCbBOW-4) · Drae · [near ~7:10](https://www.youtube.com/watch?v=XAClCbBOW-4&t=425s)  
A single wheel fills the view between images of the yard and the inventory.

**B** [Crushing Cars | Junkyard Simulator Gameplay | First Look](https://www.youtube.com/watch?v=3tMICBQx5lk) · GameEdged · untimed stills  
A suspended grab hangs above a car yard. An overhead angle shows a yellow articulated boom between the parked vehicles.

**Compare**  
Compare an intact crush with selective recovery. Mark the last instant when a valuable part is still extractable.

**Run**  
Strip the engine before one press cycle. Compare resale value, cycle time and remaining shell mass.

### 047 · Recovery cost · L-139 · L-140 · L-141

**A** [Pacific Drive - 02 - Fixing our Car](https://www.youtube.com/watch?v=AeyqN242Fo0) · Garies Gaming · [near ~24:14](https://www.youtube.com/watch?v=AeyqN242Fo0&t=1449s)  
A pale car stands under bright garage lighting against a dark interior.

**B** [Pacific Drive Fabrication Station Explained](https://www.youtube.com/watch?v=ndgMIAFV_7A) · Ultimate Gaming Channel · untimed stills  
A small station sits against a dim workshop wall. The adjacent screen shows a branching diagram and a list.

**Compare**  
Does the old panel survive the upgrade? Find the visual cue that shows which panel needs attention.

**Run**  
Remove all labels. Ask a new driver to identify and replace the faulty panel by sight.

### 048 · Bolt order · L-142 · L-143 · L-144

**A** [My Summer Car 💚 Как собрать подвеску? Передняя и задняя подвеска!](https://www.youtube.com/watch?v=1M4pu98FqTM) · Don Erondondon · [near ~5:06](https://www.youtube.com/watch?v=1M4pu98FqTM&t=301s)  
A single gray mechanical part appears against a pale background between darker views of a red car.

**B** [My Summer Car - FULL Car Build Guide 2022! - FULL TUTORIAL (Timestamps Included)](https://www.youtube.com/watch?v=9DW1O20kdFU) · YEETy · untimed stills  
A red car body appears from above. A separate close-up centers a dark wheel assembly beside a hand tool.

**Compare**  
Make a missing fastener visible in loaded motion. Follow the order of parts from chassis to hub.

**Run**  
Remove the lower arm and try to mount the wheel. Require a real attachment path before it carries weight.

### 049 · Access · L-145 · L-146 · L-147

**A** [Full Throttle Remastered - Episode 3 - Junkyard](https://www.youtube.com/watch?v=qQ6R1Sm6xlU) · Earthknite · [near ~13:57](https://www.youtube.com/watch?v=qQ6R1Sm6xlU&t=832s)  
A pale front grille with dark vertical gaps fills a blue-toned scene.

**B** [Full Throttle Remastered: Consertando a motocicleta (Guia PT-BR 100% na descrição)](https://www.youtube.com/watch?v=lqRc5wlmzjo) · Mania de Zerar · untimed stills  
A lineup of drawn characters gives way to two expressions on the same square-jawed face, one with mouth wide open.

**Compare**  
Which route reaches the part without moving the whole stack? Locate the moving obstruction and the safe side of the fence.

**Run**  
Shift a scrap stack one chassis length and see if the player can create a new route around the guard.

### 050 · Pick yard · L-148 · L-149 · L-150

**A** [Car Dismantling Machine Powerhand VRS200 on Liebherr R922 Excavator](https://www.youtube.com/watch?v=QByNf8ka_9c) · Powerhand · [near ~1:42](https://www.youtube.com/watch?v=QByNf8ka_9c&t=97s)  
A tall yellow excavator arm rises above mixed metal wreckage in a yard.

**B** [PULL A PART JUNKYARD IN KNOXVILLE TENNESSEE](https://www.youtube.com/watch?v=xAll-dm65FU) · U PULL IT JUNKYARD VIDEOS · [near ~0:56](https://www.youtube.com/watch?v=xAll-dm65FU&t=51s)  
The overhead view resolves long parallel rows of vehicles separated by pale lanes.

**Compare**  
Identify what blocks extraction from a crowded row. Look for the separate motions that restrain the shell and extract a valuable component.

**Run**  
Unclip a motor while holding the chassis. Install that same motor on the recovery rig and verify the stripped shell cannot power itself.

## Company VI · Inside the jaws

### 051 · Feed direction · L-151 · L-152 · L-153

**A** [Heavy Machines at Work: Scrap Car Baling, Metal Loading & Crushing Power | Idromec T650 Shear Baler](https://www.youtube.com/watch?v=p4RqF3UKz3A) · SupernovaSonia · [near ~5:31](https://www.youtube.com/watch?v=p4RqF3UKz3A&t=326s)  
A pale car shell stands in front of a red container with scrap heaps behind.

**B** [Scrap metal shear baler / cisaille LEFORT 1400T](https://www.youtube.com/watch?v=u6-BGbNAjw0) · LEFORT METAL RECYCLING EQUIPMENT · [near ~0:42](https://www.youtube.com/watch?v=u6-BGbNAjw0&t=37s)  
The overhead view reveals a rectangular metal chamber with irregular scrap pieces inside.

**Compare**  
Compare a long part lengthwise and crosswise. Time the gaps between lifting, feeding and ejecting a car shell.

**Run**  
Send two shells to one baler. The second must wait until the first bale clears the outlet.

### 052 · Field footprint · L-154 · L-155 · L-156

**A** [Scrap Yard Crane Unloading Steel with Electromagnet](https://www.youtube.com/watch?v=2nY2i_L68jA) · Patriot1RAM · [near ~0:21](https://www.youtube.com/watch?v=2nY2i_L68jA&t=16s)  
A tall jointed crane boom arches over rust-colored containers toward a steel heap.

**B** [Powerful Electromagnet Excavator LoadingSteel#heavyequipment #machinery #excavator #scrap #recycling](https://www.youtube.com/watch?v=Ct9_ufHjsT0) · Hacks Works · untimed stills  
A red suspended lifting head carries dangling metal over a scrap pile and appears above a high-sided truck.

**Compare**  
Which scraps follow the magnet when it reverses? Watch which pieces lift together and which slip away before the crane clears the trailer.

**Run**  
Pick through a mixed pile with the magnet. Steel should rise while loose nonferrous pieces only move if physically carried.

### 053 · Platen · L-157 · L-158 · L-159

**A** [Crushing cars with Overbuilt High Speed Car Wrecker](https://www.youtube.com/watch?v=rt_Wr3RSXLo) · BbqHoorn · [near ~4:46](https://www.youtube.com/watch?v=rt_Wr3RSXLo&t=281s)  
A broad yellow plate spans a dark chamber at different heights across the samples.

**B** [ALJON IMPACT V CAR CRUSHER](https://www.youtube.com/watch?v=oM3ZJEfacpg) · EX-FACTORY INC. · [near ~0:50](https://www.youtube.com/watch?v=oM3ZJEfacpg&t=45s)  
The vertical shot looks along a long red steel bed with a dark slot separating its upper and lower sections.

**Compare**  
Trace contact, hold, release and rebound. Identify where the first permanent fold appears on two different cars.

**Run**  
Run the same platen stroke on a sedan and a van. Compare roof height after release and where each door binds.

### 054 · Bale · L-160 · L-161 · L-162

**A** [S5000 Full Cycle - Baled Scrap Metal](https://www.youtube.com/watch?v=dz2qop_MUFw) · Sierra International Machinery · [near ~0:27](https://www.youtube.com/watch?v=dz2qop_MUFw&t=22s)  
The camera looks down a long metal trough with scrap mounded on both sides.

**B** [RB6000 Full Cycle - Scrap Metal](https://www.youtube.com/watch?v=gz5igpsxGYU) · Sierra International Machinery · [near ~1:02](https://www.youtube.com/watch?v=gz5igpsxGYU&t=57s)  
A pale boom arches over the open top of a long red machine amid piles of scrap.

**Compare**  
Record when loose contents begin to move together. Count distinct phases from first closure through the eject door opening.

**Run**  
Block the exit with an older bale. A completed stroke must leave a trapped bale in the chamber until the exit clears.

### 055 · Bridging · L-163 · L-164 · L-165

**A** [Shredder - Doppstadt DW3060 Operating in Various Applications](https://www.youtube.com/watch?v=i2XGmIzRkSk) · Screenmasters Australia · [near ~4:43](https://www.youtube.com/watch?v=i2XGmIzRkSk&t=278s)  
Mixed debris lies between the tall edges of an open hopper. Earlier samples show its orange exterior.

**B** [How Europes Largest Hammer Mill Shredder Works |  Insane POWER & ENGINEERING! 💥](https://www.youtube.com/watch?v=RTo3htTdA2k) · SupernovaSonia · untimed stills  
Pale clouds obscure parts of a dark industrial framework. An overhead view shows a rectangular feed box and parallel channels.

**Compare**  
Can a long member span the intake? Inspect the relationship between the toothed roller and the comb. Check whether the relief action is visible.

**Run**  
Feed a rigid scrap block into the simulated shredder. A blocked roller must stall or release it before accepting more feed.

### 056 · Swing · L-166 · L-167 · L-168

**A** [Liebherr 934 Material Handler with Mikron Hidrolik Polyp-Grapple #scrapmetal #scrapyard #liebherr](https://www.youtube.com/watch?v=ar7qfYmgAtc) · Mikron Hidrolik · [near ~0:27](https://www.youtube.com/watch?v=ar7qfYmgAtc&t=22s)  
A yellow boom reaches diagonally across a high dark scrap heap against blue sky.

**B** [SENNEBOGEN - Scrap Handler: 830 Material handling machine E-Series at container loading, UK](https://www.youtube.com/watch?v=hZ7V_A6UF9U) · SENNEBOGEN - MOVE BIG THINGS · [near ~1:08](https://www.youtube.com/watch?v=hZ7V_A6UF9U&t=63s)  
A green articulated boom reaches over the rim of a tall rust-colored container.

**Compare**  
Compare the load path at two swing speeds. Inspect how the grapple fingers overlap and what remains unsupported beneath them.

**Run**  
Grip a mixed load of short rods and wide panels. Open the tines gradually and measure which pieces escape first.

### 057 · Full circuit · L-169 · L-170 · L-171

**A** [Northern Ohio Scrap Explains How They Operate Genesis Mobile Shears](https://www.youtube.com/watch?v=z6SxRwkm7Is) · GenesisAttachmentswi · [near ~1:16](https://www.youtube.com/watch?v=z6SxRwkm7Is&t=71s)  
An orange arm extends horizontally over the yard after a view of a man in an orange shirt.

**B** [Refrigerator/Freezer Recycling Plant | Home Appliances Crushing Line](https://www.youtube.com/watch?v=R0uxAi-UCvo) · Henan Recycle Env Protection Equipment Co., Ltd · untimed stills  
An upright white appliance stands by a conveyor. Open palms display silver fragments and mixed red and white pieces.

**Compare**  
Follow one piece past every receiver. Compare jaw travel against material motion during one shear cycle.

**Run**  
Close the virtual shear on an off-center girder. Confirm that unsupported ends rotate rather than disappearing on contact.

### 058 · Sorting grapple · L-172 · L-173 · L-174

**A** [Separating and collecting demolition debris](https://www.youtube.com/watch?v=hxDOjN9r4NM) · Epiroc Demolition and Recycling · [near ~0:24](https://www.youtube.com/watch?v=hxDOjN9r4NM&t=19s)  
A vertical yellow machine attachment stands out among gray rubble.

**B** [Gensco Demolition & Waste Sorting Grapple with Scrap Magnet](https://www.youtube.com/watch?v=_dG-Q-9ZHU0) · Gensco Equipment · [near ~3:20](https://www.youtube.com/watch?v=_dG-Q-9ZHU0&t=195s)  
The suspended grab surrounds a mass of scrap against an open yard and tree line.

**Compare**  
When can closed fingers still lose the load? Track the handoff between the pulverizer and the steel collector.

**Run**  
Process a composite block and recover the released metal with the magnet. The remaining aggregate must stay in the pile.

### 059 · Travel limit · L-175 · L-176 · L-177

**A** [Lego Technic Mobile Crusher by Eric Trax](https://www.youtube.com/watch?v=_z-pH7TU4o8) · Eric Trax · [near ~0:21](https://www.youtube.com/watch?v=_z-pH7TU4o8&t=16s)  
A red and white mobile model carries a long sloping red conveyor.

**B** [Building and Testing a Lego Press](https://www.youtube.com/watch?v=DLxw6x9lTwM) · Brick Experiment Channel · untimed stills  
Hands hold parallel red beams and a rectangular press frame. A small digital display sits beside the assembly.

**Compare**  
Find the first stop with an oversized load. Trace the conveyor route through the miniature crusher and note the transfer gaps.

**Run**  
Stop the last conveyor while the feeder runs. Material must accumulate upstream, then clear on restart.

### 060 · Throughput · L-178 · L-179 · L-180

**A** [Making LEGO Technic Car Move Through Crushing Machine | FM Lego Technic](https://www.youtube.com/watch?v=5RqNNdNXTJk) · FM Lego Technic · [near ~14:42](https://www.youtube.com/watch?v=5RqNNdNXTJk&t=877s)  
Stacked red, white and green bricks fill the view against a bright yellow background.

**B** [Unloading Scrap Metal & Crushing a Washing Machine | Metal Recycling Metal Shear Baler #scrapyard](https://www.youtube.com/watch?v=V4fceF-t6VY) · SupernovaSonia · untimed stills  
A red truck stands by a scrap pile. A suspended grapple and yellow excavators reach over loose metal.

**Compare**  
Does a stalled item block the next delivery? Check which front attachment drops into the roller gap first and how much tire contact remains.

**Run**  
Drive the same chassis over a roller gap with a short and long front overhang. Compare first snag, remaining traction and exit speed.

## Company VII · Windrock and the pull

### 061 · Recovery angle · L-181 · L-182 · L-183

**A** [ROCK BOUNCER RACING GETS WILD at WINDROCK 2026](https://www.youtube.com/watch?v=G7tqQnyUJzQ) · Busted Knuckle Films · [near ~42:21](https://www.youtube.com/watch?v=G7tqQnyUJzQ&t=2536s)  
A dark buggy with large exposed wheels tilts against a steep dirt face between trees.

**B** [Go to Windrock Tennessee for a  Recovery for Bleepin Jeep?](https://www.youtube.com/watch?v=5rZuryR3nEc) · recoveryteam · [near ~3:43](https://www.youtube.com/watch?v=5rZuryR3nEc&t=218s)  
A small red vehicle occupies a muddy track closely flanked by vegetation.

**Compare**  
Watch the downhill side when cable tension rises. Compare the launch lines different drivers choose at the base of the same climb.

**Run**  
Run the same buggy up three lanes from equal speed. Record the first tire to leave the ground and the height reached.

### 062 · Anchors · L-184 · L-185 · L-186

**A** [REJECT ROCK BOUNCER YARDSALE RECOVERY](https://www.youtube.com/watch?v=qvA-Xzkt_ew) · Busted Knuckle Films · [near ~0:41](https://www.youtube.com/watch?v=qvA-Xzkt_ew&t=36s)  
A bright coil spring runs diagonally across a close-up of a dark chassis.

**B** [@MattsOffRoadRecovery Goes Mudding for the First Time in East Tennessee](https://www.youtube.com/watch?v=d0dkfEPj_dk) · BleepinJeep · [near ~8:34](https://www.youtube.com/watch?v=d0dkfEPj_dk&t=509s)  
A blue off-road vehicle sits over a pale muddy patch with its large wheels visible in profile.

**Compare**  
Which object moves first under tension? Follow the broken axle from its first displacement through recovery.

**Run**  
Separate the rear axle assembly on a hard landing. The drive path should fail and the same axle should remain available to recover.

### 063 · Tire placement · L-187 · L-188 · L-189

**A** [KRACKEN THE FULLY INDEPENDENT SUSPENSION ROCK BOUNCER](https://www.youtube.com/watch?v=x8xk3Okby1k) · Busted Knuckle Films · [near ~0:52](https://www.youtube.com/watch?v=x8xk3Okby1k&t=47s)  
Tubular links surround a red mechanical component. The next sample shows the whole buggy outdoors.

**B** [SnowRunner - Overview Trailer | PS4](https://www.youtube.com/watch?v=jrM7TAPs66Y) · PlayStation · [near ~2:56](https://www.youtube.com/watch?v=jrM7TAPs66Y&t=171s)  
A truck faces the camera on a snow-covered road with bare trees behind it.

**Compare**  
Hold the throttle trace and vary the chosen line. Trace the wheel travel allowed by the independent front and rear assemblies.

**Run**  
Drive one wheel over a brick ridge. Compare opposing hub travel with an otherwise identical solid axle.

### 064 · Water crossing · L-190 · L-191 · L-192

**A** [Mud Sling Morgan Co Fair TN October 18, 2019](https://www.youtube.com/watch?v=tgJlmIrdUT0) · Hillbilly Proud · [near ~60:57](https://www.youtube.com/watch?v=tgJlmIrdUT0&t=3652s)  
A blue truck with high wheel arches sits on dark mud in front of spectators.

**B** [MudRunner American Wilds - Launch Trailer](https://www.youtube.com/watch?v=bmBiRFDz2-g) · Focus Entertainment · [near ~0:43](https://www.youtube.com/watch?v=bmBiRFDz2-g&t=38s)  
An articulated boom makes a high angular silhouette above a red vehicle.

**Compare**  
Which axle first sheds useful grip? Compare one run that exits the pit with one that stalls. Locate where forward progress stops matching wheelspin.

**Run**  
Replay the pit at two soil moisture levels. A stalled rig must still disturb the mud while its wheels spin.

### 065 · Moving ballast · L-193 · L-194 · L-195

**A** [Understanding How a Pulling Sled Works](https://www.youtube.com/watch?v=njxZloBl4ms) · National Tractor Pullers Association · [near ~0:42](https://www.youtube.com/watch?v=njxZloBl4ms&t=37s)  
A large exposed wheel sits under a long green sled frame.

**B** [Tractor Pulling 2021: Super Farm Tractors pulling in Knoxville, TN on Friday night](https://www.youtube.com/watch?v=cv1KrVvUUYk) · JP Pulling Productions · [near ~9:23](https://www.youtube.com/watch?v=cv1KrVvUUYk&t=558s)  
A red tractor fender and large tire fill the foreground in front of the other machines.

**Compare**  
Show the hitch, ballast box and pan together. What changes before forward motion stalls? Follow the moving ballast from the sled’s rear toward the contact pan.

**Run**  
Log sled travel, pan reaction and drawbar tension. Moving the ballast forward at fixed total mass should increase pan load.

### 066 · Lane choice · L-196 · L-197 · L-198

**A** [Tractor Pulling 2026 - FULL SHOW - 10 CLASSES of pulling action from Trenton, TN!](https://www.youtube.com/watch?v=SxHHb2eBvck) · Thurston Pulling Productions · [near ~24:51](https://www.youtube.com/watch?v=SxHHb2eBvck&t=1486s)  
A tall rear tire dominates the silhouette of a red tractor on a night track.

**B** [MotorStorm: Pacific Rift - PS3 HD Gameplay](https://www.youtube.com/watch?v=lzx0O0_vQwY) · World of PlayStation · [near ~9:42](https://www.youtube.com/watch?v=lzx0O0_vQwY&t=577s)  
An illuminated strip of rough track emerges from dark vegetation with the vehicle low in frame.

**Compare**  
Compare the same grade on a firm and soft approach. Compare how tractors and trucks load their front axles as the sled advances.

**Run**  
Hold drawbar height fixed. Test two wheelbases and compare front-wheel lift and stopping distance.

### 067 · Slack shock · L-199 · L-200 · L-201

**A** [My 12 ton wrecker is stuck!!!](https://www.youtube.com/watch?v=rFxqJGxCENA) · Matt's Off Road Recovery · [near ~11:45](https://www.youtube.com/watch?v=rFxqJGxCENA&t=700s)  
A line stretches across the grass in front of a yellow recovery vehicle.

**B** [BeamNG Drive - Towing A Car With A Chain (New Game Update 0.10)](https://www.youtube.com/watch?v=uON0megY2f4) · Crash Hard · untimed stills  
A yellow pickup and a white car appear nose to tail on a rocky mountain road, with a dark line spanning the gap.

**Compare**  
Track tow-point separation before and after take-up. Watch for the point at which the rescue truck becomes a second stranded load.

**Run**  
Pull against a stuck trailer on sand and hard ground. Record whether the trailer advances or the tow rig slides back.

### 068 · Shared work · L-202 · L-203 · L-204

**A** [Mud, Water & Power! Winch Rescue Mission in SnowRunner](https://www.youtube.com/watch?v=_0MMbTMVUkw) · 𝐍𝐄𝐗𝐓 𝐋𝐄𝐕𝐄𝐋 SIMULATION · [near ~4:20](https://www.youtube.com/watch?v=_0MMbTMVUkw&t=255s)  
A yellow boom crosses a teal vehicle diagonally above muddy ground.

**B** [MULTIPLAYER LOG HAULING & WINCH PULLING! - Spintires: MudRunner Multiplayer Gameplay](https://www.youtube.com/watch?v=6GTB91NLk4w) · SpyCakes · untimed stills  
A truck carries a stack of long logs among trees. Headlights pick out a patch of track in the dark.

**Compare**  
Preserve the line when the second player lets go. Separate the righting motion from the uphill tow and track the line’s angle.

**Run**  
Keep cable length fixed and vary hook height. Record rotation before translation and peak cable strain.

### 069 · Trailer sweep · L-205 · L-206 · L-207

**A** [Ford LTL 9000 | Transportando Troncos en Monte Logmore | American Wilds](https://www.youtube.com/watch?v=SS3O2pW6BCY) · Trucks Y Trailers · [near ~13:28](https://www.youtube.com/watch?v=SS3O2pW6BCY&t=803s)  
A steering wheel and windscreen frame the trail between exterior views of trucks among trees.

**B** [Driving the "Tail of the Dragon" in the rain and fog - dashcam timelapse](https://www.youtube.com/watch?v=_F8TYfR8CxY) · Dan Robinson · [near ~2:57](https://www.youtube.com/watch?v=_F8TYfR8CxY&t=172s)  
A wet road bends right beneath a canopy of trees with the farther hillside lost in haze.

**Compare**  
Follow the inside rear wheel around a wet bend. Follow the rear of the log load across a crest and into a turn.

**Run**  
Repeat the bend loaded and unloaded. Record roll angle and whether the tail clips a post.

### 070 · Bump stop · L-208 · L-209 · L-210

**A** [BeamNG drive | Suspensión a Prueba | Reductores de Velocidad "Topes" y Rampa](https://www.youtube.com/watch?v=9w0yFFbAddU) · YEKKO · [near ~10:22](https://www.youtube.com/watch?v=9w0yFFbAddU&t=617s)  
A long white vehicle lies on its side on pale test terrain.

**B** [BeamNG - Tech Showcase 2019](https://www.youtube.com/watch?v=ZBwGK2zuNOk) · BeamNG · [near ~2:25](https://www.youtube.com/watch?v=ZBwGK2zuNOk&t=140s)  
A cutaway vehicle view exposes a green body section and a blue floor structure against a pale test grid.

**Compare**  
Identify the first wheel to rebound clear. Count compression and rebound cycles between speed bumps and after the ramp.

**Run**  
Compare two damper settings on the same obstacle course. Log rebound peaks and wheel contact time.

## Company VIII · One hit, many consequences

### 071 · Tip stability · L-211 · L-212 · L-213

**A** [BattleBots Fight of the Week: Minotaur vs. Cobalt - from World Championship VII](https://www.youtube.com/watch?v=QOJMUAixbCQ) · BattleBots · [near ~4:38](https://www.youtube.com/watch?v=QOJMUAixbCQ&t=273s)  
Two low robots meet at the red-painted edge of an arena with spectators above.

**B** [Robot Wars, Series 9 - Heat E](https://www.youtube.com/watch?v=lriNXg31Pok) · Robot Wars · [near ~54:53](https://www.youtube.com/watch?v=lriNXg31Pok&t=3288s)  
A low green machine and a white wedge occupy the same strip of arena floor beside the red wall.

**Compare**  
Does an oblique collision roll or translate the target? Watch the first off-center strike twice. Track both chassis until they regain contact with the floor.

**Run**  
Repeat one collision on the centerline and one stud off-axis. Compare angular velocity and both rebound paths.

### 072 · Bite · L-214 · L-215 · L-216

**A** [Bot Whisperings - Under Pressure with team Quantum | BattleBots Season 7](https://www.youtube.com/watch?v=N2-_8pbf74s) · BattleBots · [near ~2:06](https://www.youtube.com/watch?v=N2-_8pbf74s&t=121s)  
People lean over an exposed silver mechanism on a crowded workbench.

**B** [Are These The Sharpest BattleBot Teeth Ever?! | Season 4 Episode 11 (Part 1) | BATTLEBOTS](https://www.youtube.com/watch?v=VhStTumcTIc) · BattleBots · untimed stills  
Two suited presenters and smiling competitors appear under blue and purple studio lights.

**Compare**  
Is contact retained through recoil? Use the engineering interview to distinguish jaw travel from holding force. Compare it with the Duck fight.

**Run**  
Put the same block under three jaw openings. Plot actuator displacement, contact force and time stalled.

### 073 · Off-axis crush · L-217 · L-218 · L-219

**A** [Razer FIGHTS in Series 8 | Robot Wars HD](https://www.youtube.com/watch?v=7sLB9jtVBFs) · Robot Wars · [near ~2:11](https://www.youtube.com/watch?v=7sLB9jtVBFs&t=126s)  
A bright flare lights the floor beside a low machine in a red-lit arena.

**B** [Rigs of Rods Ultimate Crash Test HD](https://www.youtube.com/watch?v=73FsaYsSMbo) · Carpenter · [near ~2:01](https://www.youtube.com/watch?v=73FsaYsSMbo&t=116s)  
The camera sits beside a red body panel with the road edge receding toward the horizon.

**Compare**  
Compare crushing a corner with striking the center. Follow the lower support and the upper arm together. Identify a moment when steering affects grip.

**Run**  
Let a captured cab rotate against a jaw. Check that the opposite reaction moves the attacking rig too.

### 074 · Landing · L-220 · L-221 · L-222

**A** [CHAOS 2'S DEBUT | Robot Wars HD](https://www.youtube.com/watch?v=79kO1UkdYYg) · Robot Wars · [near ~7:42](https://www.youtube.com/watch?v=79kO1UkdYYg&t=457s)  
A tall light-colored arm projects above a dark low machine in a blue-lit arena.

**B** [Mega Monster Truck Crushes 5 Cars Into Smithereens | Scrap Kings](https://www.youtube.com/watch?v=WZd6h1-8dZs) · Quest TV · untimed stills  
People in high-visibility vests stand on grass with a large purple truck behind them.

**Compare**  
Track the secondary hit after landing. Study the last instant before a flip. Track blade insertion, vehicle pitch and landing order.

**Run**  
Replay one lift against two different sill heights. A missed engagement must produce no launch.

### 075 · Field boundary · L-223 · L-224 · L-225

**A** [Lawn Mower Demolition Derby at Moniteau County Fair](https://www.youtube.com/watch?v=k78466Oy6FU) · Jefferson City News Tribune · [near ~3:49](https://www.youtube.com/watch?v=k78466Oy6FU&t=224s)  
Small riding machines spread across a dirt ring with a continuous crowd along its far edge.

**B** [Appalachian Fair Demolition Derby (Friday)](https://www.youtube.com/watch?v=Hnpfh2Tm0_s) · Johnson City Press · [near ~0:30](https://www.youtube.com/watch?v=Hnpfh2Tm0_s&t=25s)  
A wide view puts the vehicles in a low dark strip across a broad brown arena.

**Compare**  
Does the outer barrier redirect a disabled rig? Compare turning space and exposure of wheels on compact derby machines.

**Run**  
Use one shed doorway for a mower and a truck. Test whether the mower can turn inside and escape while the truck needs to reverse.

### 076 · Payload · L-226 · L-227 · L-228

**A** [BeamNG Drive VS Real Life - CRASH-TEST DAMAGE COMPARISON | Soft Body Physics](https://www.youtube.com/watch?v=Lqx2KKWI8aM) · BUG-MAN-FR · [near ~6:00](https://www.youtube.com/watch?v=Lqx2KKWI8aM&t=355s)  
An overhead view places differently colored cars side by side in adjacent strips.

**B** [Crash Test Dummy: Ambulance Crashes | BeamNG.drive](https://www.youtube.com/watch?v=U4CTEIekGzM) · BeamNG-FUN · [near ~1:43](https://www.youtube.com/watch?v=U4CTEIekGzM&t=98s)  
The ambulance sits diagonally across the road with its front end folded low beneath the tall rear box.

**Compare**  
Track the delayed impact inside the shell. Compare paired crash footage at the instant of maximum penetration and after rebound.

**Run**  
At matched scale and speed, compare final crush depth, rebound angle and detached mass across ten runs.

### 077 · Chain reaction · L-229 · L-230 · L-231

**A** [FlatOut 2 (PC) - Derby Gameplay Online 2021](https://www.youtube.com/watch?v=HTGicy5XuIE) · Demon27248 · [near ~11:54](https://www.youtube.com/watch?v=HTGicy5XuIE&t=709s)  
An orange flare behind a car fills much of the view on a brown arena floor.

**B** [FLATOUT 2 te DESTROZA el CORTISOL](https://www.youtube.com/watch?v=Vt4Y9hJxezM) · FusaVerso · [near ~15:07](https://www.youtube.com/watch?v=Vt4Y9hJxezM&t=902s)  
A rear view centers the dark car on a reddish surface with grass and barriers ahead.

**Compare**  
Count contacts that occur after steering ends. Compare approach space in the gas station arena at 4:04 and the bowl at 10:03.

**Run**  
Change only the arena boundary. Count collisions initiated by rebounds rather than direct input.

### 078 · Launch line · L-232 · L-233 · L-234

**A** [TEAM CRUSH AND DOUBLE IMPACT! | Burnout 3 Takedown MULTIPLAYER CRASH MODES (Xbox / 2 Player)](https://www.youtube.com/watch?v=Z7S6B11j_Cs) · Couches n' Cables · [near ~30:50](https://www.youtube.com/watch?v=Z7S6B11j_Cs&t=1845s)  
A roadway flanked by buildings appears under a blue sky after dark menu screens.

**B** [BEST CRASH MODE? | Burnout 3 Takedown](https://www.youtube.com/watch?v=KrabH6M_7tE) · BlackPanthaa · [near ~9:57](https://www.youtube.com/watch?v=KrabH6M_7tE&t=592s)  
A long purple vehicle lies broadside across the roadway in the crash view.

**Compare**  
Rotate the launch by a small fixed angle. Follow each player’s initial impact and identify where their collision chains meet.

**Run**  
Launch two rigs with a half-second offset. Credit each secondary contact once and trace it back to the starting impact.

### 079 · Scatter · L-235 · L-236 · L-237

**A** [MASSIVE LEGO NASCAR CRASH & BRIDGE DISASTER! - Brick Rigs Gameplay - Lego City Toy Crash](https://www.youtube.com/watch?v=_OK6HpExGWg) · Camodo Gaming · [near ~12:51](https://www.youtube.com/watch?v=_OK6HpExGWg&t=766s)  
A small dark object hangs above a bridge deck with the roadway and railings visible below.

**B** [Wreckfest - Next Car Game Tech Demo (Free-Play Settings + Gameplay)](https://www.youtube.com/watch?v=Xlh5aJlyRMg) · All Of Chris · [near ~1:11](https://www.youtube.com/watch?v=Xlh5aJlyRMg&t=66s)  
A dark car is tipped steeply onto one edge with its underside facing the camera.

**Compare**  
Separate fragments from still-functional assemblies. Track the first roadway obstruction and count secondary impacts after the aircraft reaches the vehicles.

**Run**  
Drop a loose gantry across a moving convoy in two different lanes. Compare the order and number of secondary impacts.

### 080 · Frame · L-238 · L-239 · L-240

**A** [Space Engineers - "Crash Test" - Alpha Footage 9/2013](https://www.youtube.com/watch?v=nlaY2ELJ2qk) · Space Engineers · [near ~0:44](https://www.youtube.com/watch?v=nlaY2ELJ2qk&t=39s)  
A red and white ship appears amid gray rocks. Later samples show dark fragments around pale hull pieces.

**B** [How to mod BeamNG Drive (Basics)](https://www.youtube.com/watch?v=GL51GpcbI6Y) · Nodes & Beams · [near ~16:54](https://www.youtube.com/watch?v=GL51GpcbI6Y&t=1009s)  
A gray car stands alone on a pale test surface after several dark editor windows.

**Compare**  
Trace a deformed joint to its downstream consequence. Find an off-center collision and track the largest remnant.

**Run**  
At fixed speed change contact offset from zero to half a cab width. Compare yaw and disconnected mass.

## Company IX · Clear the corridor

### 081 · Timed route · L-241 · L-242 · L-243

**A** [Blast Corps Full Gameplay Walkthrough (Longplay)](https://www.youtube.com/watch?v=mcjDaoasdsM) · XCageGame · untimed stills  
A yellow vehicle sits diagonally on gray pavement by a cluster of bright red and blue blocks.

**B** [Blast Corps - N64 Gameplay](https://www.youtube.com/watch?v=bxL59Io3qYI) · N64guide · untimed stills  
An overhead view shows a small yellow vehicle beside oversized red, blue and green blocks on gray paving.

**Compare**  
Which opening is actually wide enough for the carrier? Follow how much of the advancing threat and the next obstruction stay visible together.

**Run**  
Keep a slow carrier moving. Test whether a player can spot the next blocked lane before the current wall falls.

### 082 · Decision time · L-244 · L-245 · L-246

**A** [I Ruined My Day Trying to 100% Speedrun This Mission - Teardown Gameplay](https://www.youtube.com/watch?v=_JfLW4Txx-s) · ScrapMan · [near ~24:13](https://www.youtube.com/watch?v=_JfLW4Txx-s&t=1448s)  
The camera looks along a narrow road between long vehicles, with a pale vehicle ahead.

**B** [Rare Replay: Blast Corps Masterclass (Tips, Help and Secrets)](https://www.youtube.com/watch?v=SbSLtkyNP6E) · Rare Ltd · untimed stills  
Two men sit side by side in a studio with colorful posters behind them.

**Compare**  
Measure the last moment to change tools. Map edits made before an attempt to seconds saved during the run.

**Run**  
Time a stock pickup route, move two barriers and run it again with identical cargo and start position.

### 083 · Second journey · L-247 · L-248 · L-249

**A** [Red Faction Guerrilla Walkthrough - Oasis Sector - Demolitions Master #1](https://www.youtube.com/watch?v=2WdmKyyVfW0) · MahaloVideoGames · untimed stills  
A white flare fills the space directly in front of a dark figure, with a circular map at lower left.

**B** [Teardown: -Location Villa Gordon -Mission: Car Wash](https://www.youtube.com/watch?v=Q5mIsrq824I) · camocamel · [near ~2:26](https://www.youtube.com/watch?v=Q5mIsrq824I&t=141s)  
The dark exterior gives way to a lit paved area with a rectangular structure on the left.

**Compare**  
Reuse the damage on a second pass. Find what makes a constrained demolition attempt readable and repeatable.

**Run**  
Allow three contact tools and one reset. Verify that a change of contact point alone can alter the outcome.

### 084 · Sight line · L-250 · L-251 · L-252

**A** [Instruments of Destruction - Release Date Trailer](https://www.youtube.com/watch?v=PdLPHAlV514) · radiangames · [near ~0:31](https://www.youtube.com/watch?v=PdLPHAlV514&t=26s)  
A yellow-white burst masks most of the structure between two darker fragments.

**B** [Instruments of Destruction - Version 1.0 Launch Trailer](https://www.youtube.com/watch?v=RrdlMYcjBck) · radiangames · untimed stills  
An orange rig sits beside scattered debris. A second view places a wide machine against an open building frame.

**Compare**  
Can the driver see the tool through an entire stroke? Look for the moment that a machine's shape determines how a wall breaks.

**Run**  
Swap a flat bumper for a narrow tine of equal mass and record how many bricks detach per hit.

### 085 · Detour · L-253 · L-254 · L-255

**A** [The Most Satisfying Large-Scale Destruction - ABRISS](https://www.youtube.com/watch?v=84mNBs8GAAY) · Drae · untimed stills  
A long yellow beam projects left from a narrow vertical support, with a bright spot near the right end.

**B** [Nintendo 64 Longplay: Blast Corps](https://www.youtube.com/watch?v=KPQco7E9OrI) · N64 Archive · [near ~113:39](https://www.youtube.com/watch?v=KPQco7E9OrI&t=6814s)  
The overhead view separates a dark diagonal roadway from pale paving on either side.

**Compare**  
Compare a longer clear route with a partial breach. Check whether large failures remain understandable at wide scale.

**Run**  
Record a three-bay collapse from a fixed wide camera. Have a viewer point to the first failed bay.

### 086 · Loose fill · L-256 · L-257 · L-258

**A** [(Walkthrough) Lego Rock Raiders - 3 - Rubble Trouble!](https://www.youtube.com/watch?v=w8q4A4rkRk4) · ShadowOfCygnus · untimed stills  
A purple column of light marks a green square on a dark, rocky floor.

**B** [LEGO Rock Raiders | All Tutorial Levels | Playthrough](https://www.youtube.com/watch?v=p1uC7RQXJ8Q) · Urzek Thalam · untimed stills  
A group of helmeted figures fills two title images. Yellow light picks out a strip of rocky ground in the game view.

**Compare**  
Test whether rubble restores a traversable surface. Find the point where clearing debris restores a route.

**Run**  
Let a fallen wall block the shortest path. Require a machine to clear a continuous tire-width corridor.

### 087 · Drift · L-259 · L-260 · L-261

**A** [The Flame In The Flood: Ep 10 - Upgrading The Raft](https://www.youtube.com/watch?v=CpHY-n6QHQo) · Squeaking Lion · [near ~25:08](https://www.youtube.com/watch?v=CpHY-n6QHQo&t=1503s)  
A pale page divided into a grid replaces the overhead view of the terrain.

**B** [The Flame in the Flood: Complete Edition - Launch Trailer | PS4](https://www.youtube.com/watch?v=xnafuVwgJZk) · PlayStation · [near ~0:15](https://www.youtube.com/watch?v=xnafuVwgJZk&t=10s)  
The elevated view places a small dark figure in the gap between trees and blue water.

**Compare**  
Keep a useful assembly reachable in moving water. Find the first trip after a raft upgrade.

**Run**  
Attach a salvaged float to one side. Measure list and bank strikes on a repeat drift.

### 088 · Roadside failure · L-262 · L-263 · L-264

**A** [Rollover Gooseneck Trailer & It's Hefty Recovery Bill Left Abandoned At The Lot | Winching](https://www.youtube.com/watch?v=z0oHH_V6cJk) · Everything Autos · [near ~20:31](https://www.youtube.com/watch?v=z0oHH_V6cJk&t=1226s)  
A red vehicle with oversized black tires is parked alongside a light-colored building.

**B** [Jalopy - Ep. 1 - The Dilapidated Road Trip! - Let's Play Jalopy Gameplay](https://www.youtube.com/watch?v=x82jrxlRxko) · Blitz · untimed stills  
A roadside billboard and a dashboard with round gauges appear in muted brown views of a rural road.

**Compare**  
Rescue the tow vehicle using its own load. Read the order in which the rolled trailer’s corners regain ground contact.

**Run**  
Winch a tipped trailer with two different cargo offsets. Compare when it rolls upright and which tires land first.

### 089 · Debris limit · L-265 · L-266 · L-267

**A** [CATERPILLAR 385C  high reach demolition excavator ripping down tall building with long boom 🚧👷🏼](https://www.youtube.com/watch?v=y1DfINaAzhI) · DREAM MACHINES · [near ~6:28](https://www.youtube.com/watch?v=y1DfINaAzhI&t=383s)  
A long excavator arm bends back toward the upper edge of a tall, exposed building frame.

**B** [Three Rivers Stadium - Controlled Demolition, Inc.](https://www.youtube.com/watch?v=Uofm9U9o134) · TheLoizeauxGroupLLC · untimed stills  
A long dust cloud follows the waterfront stadium footprint. One view shows a tilted section amid the dust.

**Compare**  
Hold camera position and compare the footprint. Look for the delay between an upper-floor contact and debris reaching the ground.

**Run**  
Release equal fragments from two heights in an empty test yard. Compare landing order and impact momentum.

### 090 · Shelter · L-268 · L-269 · L-270

**A** [Tremors: Getting the bulldozer HD CLIP](https://www.youtube.com/watch?v=9AGP68xVNfA) · Binge Society · untimed stills  
A person stands beside a wooden panel, with open ground visible beyond.

**B** [When I Say Run, You Run Scene | MAXIMUM OVERDRIVE (1986) Movie CLIP HD](https://www.youtube.com/watch?v=zDrL3zGKRG8) · JoBlo Movie Clips · untimed stills  
Two people stand beside a storefront. A man in a white shirt appears low to the ground in another view.

**Compare**  
Can a player judge the exposed crossing before committing? Trace the gap between hitching the trailer and taking up the slack.

**Run**  
Tow the same trailer with two chain lengths. Record the first tension spike, axle lift and turn radius for each.

## Company X · Make scrap act

### 091 · Last intact moment · L-271 · L-272 · L-273

**A** [(1987) in the brave little toaster’s junkyard scene](https://www.youtube.com/watch?v=I1vUT9QgqME) · SuperBat · untimed stills  
A small vertical inset shows a pale car with a face across its windshield, surrounded by text.

**B** [Brave Little Toaster - Worthless](https://www.youtube.com/watch?v=-UfsEj7AOGI) · Tobar · untimed stills  
A purple figure, a face framed by a television and a small blue appliance each have wide cartoon eyes.

**Compare**  
Delay the reveal of the crusher until retreat becomes difficult. Find the steering gesture that interrupts the conveyor rhythm.

**Run**  
Give a loose front wheel one steering input on the moving belt. Compare the final yaw with the wheel locked.

### 092 · Routine · L-274 · L-275 · L-276

**A** [Wall-E Opening Scene](https://www.youtube.com/watch?v=vx-4Hz_W-TY) · LodeVaduh · [near ~1:07](https://www.youtube.com/watch?v=vx-4Hz_W-TY&t=62s)  
A hazy line of narrow towers rises above a brown landscape after the dark space imagery.

**B** [🏗️ How Does Wall-E Stack Trash like a Pro? | WALL-E | Disney Kids](https://www.youtube.com/watch?v=0AGFJOmwAWI) · Disney Kids · untimed stills  
A pair of round mechanical eyes sits above a boxy body amid brown stacks of refuse.

**Compare**  
Let one unusual find interrupt a repeated task. Count the scale changes before a single compressed load becomes legible.

**Run**  
Track a single pressed bale from jaw release to its place in the skyline. Confirm the bale stays in the scene on the next lap.

### 093 · Unseen pull · L-277 · L-278 · L-279

**A** [Walt And Jesse's Magnet Experiment | Live Free or Die | Breaking Bad](https://www.youtube.com/watch?v=Fw2yUbT1Kqk) · Breaking Bad & Beyond · untimed stills  
A low-angle shot places a man’s hands and the rim of an object in front of his face against an overcast sky.

**B** [Breaking Bad Season 5: Episode 1: Yeah, b*tch! Magnets! HD CLIP](https://www.youtube.com/watch?v=vJ7vEZIrfPo) · Binge Society · untimed stills  
A man holds an open laptop beside a chain-link fence. A bald man in glasses appears against dry scrub.

**Compare**  
Use the first small motion to announce a larger force. Identify the smallest visible sign that the magnetic pull has started.

**Run**  
Place three steel scraps and a timber beam at different distances in the game. Change crane strength and log which moves first.

### 094 · Evidence · L-280 · L-281 · L-282

**A** [Christine (1983) - Christine Gets Crushed Scene (10/10) | Movieclips](https://www.youtube.com/watch?v=gt6_2qd75F8) · Movieclips · untimed stills  
After a reaction shot, a crumpled red mass hangs against the sky from a lifting fixture with cables.

**B** [The Destruction of the RV | Sunset | Breaking Bad](https://www.youtube.com/watch?v=JM3FuHcJYbY) · Breaking Bad & Beyond · untimed stills  
Two close-ups show men holding phones to their ears. A yellow portrait over a white waveform fills the last still.

**Compare**  
Leave a recognizable detail visible after deformation. Follow the bulldozer contact point through the loss of the car silhouette.

**Run**  
Push a wreck at the center, then at the corner. Compare yaw and which frame joint yields first.

### 095 · Recognition · L-283 · L-284 · L-285

**A** [Christine (1983) - Show Me Scene (4/10) | Movieclips](https://www.youtube.com/watch?v=oezKQEF0deY) · Movieclips · untimed stills  
The same face framed against darkness is suddenly much brighter across the cheeks and forehead.

**B** [Real Steel  Finding Atom Scene](https://www.youtube.com/watch?v=CqSKk_ymsCQ) · D&H Entertainment · untimed stills  
A blue-white light picks out a boy beneath metal grating. Another close view isolates a scuffed metal face.

**Compare**  
Can a broken machine still be identified in silhouette? Study how a damaged surface shows the order of its repair.

**Run**  
In reverse assembly playback, make a cab door depend on both hinge pins. Pull one and inspect the remaining pivot.

### 096 · Invented machine · L-286 · L-287 · L-288

**A** [First time Coop discovers Megas xlr in junk yard(Birth of Megas Xlr)](https://www.youtube.com/watch?v=GH_hjOhWYdQ) · TeffJr · untimed stills  
An overhead view of a green lot gives way to two figures standing next to a red vehicle.

**B** [SWAT Kats Intro (Season 1)](https://www.youtube.com/watch?v=9YQAL1kievk) · PsycrowX9 · untimed stills  
Animated figures in work clothes stand near machinery. Another shot shows a masked figure holding a long object.

**Compare**  
Preserve one recognizable donor component after transformation. Identify how much of a buried machine needs to show before its potential is clear.

**Run**  
Bury an original motor halfway in a heap. Let the exposed shaft stay grabbable while the bulk remains trapped under scrap.

### 097 · Improvisation · L-289 · L-290 · L-291

**A** [Craig of the Creek | Chased by the King of the Junkyard | Cartoon Network](https://www.youtube.com/watch?v=y7aFTYdk8hM) · Cartoon Network UK · untimed stills  
A character holding a blue-tipped staff appears alone against a burst of yellow after the group shots.

**B** [Ed Edd n Eddy | Cowboys and Eds | Cartoon Network](https://www.youtube.com/watch?v=rKNXCF1eBxs) · Ed Edd n Eddy · untimed stills  
Three cartoon children cluster in front of a wooden fence, then appear tangled together against a bright gradient.

**Compare**  
Make the construction method readable in the result. Track how the pursuer gains ground in the geography of the heap.

**Run**  
Shift a stack to seal one shortcut. A following yard cart must take a longer route or physically dislodge the obstruction.

### 098 · Boundary · L-292 · L-293 · L-294

**A** [1986 - Stand by Me - Junkyard Chopper scene (Corey Feldman)](https://www.youtube.com/watch?v=VNkPDbARQZo) · Child of the 80s · untimed stills  
A chain-link mesh fills the foreground between the viewer and a man outside in daylight.

**B** [The Sandlot | "The Beast" Full Scene | Buy it on Digital](https://www.youtube.com/watch?v=pvOVY_4VweI) · 20th Century Home Ent · untimed stills  
A boy in a blue cap looks back over his shoulder, and other boys stand together on a sunny playing field.

**Compare**  
Reveal danger through changes in access and attention. Map the interval between the first danger cue and the arrival of the dog.

**Run**  
Place a barking guard behind a steel wall. The player should hear the cue before the animal enters the visible gap.

### 099 · Tool silhouette · L-295 · L-296 · L-297

**A** [Transformers: Animated - Wreck-Gar Shenanigans | Transformers HQ](https://www.youtube.com/watch?v=v8SatdBDT0s) · TRANSFORMERS HQ · untimed stills  
A bulky red-and-white robot occupies the center between smaller orange and yellow figures.

**B** [Anatomy of The Turbokat (Swat Kats) — The Most Insane Jet In Cartoon History](https://www.youtube.com/watch?v=k-G6p85ZFoA) · Marvelous Videos · untimed stills  
A presenter appears beside a colorful title image and close-ups of masked feline pilots.

**Compare**  
Is the function legible before activation? Find a gag that depends on the order in which cargo comes out.

**Run**  
Load a spring, a wheel and a brick into a hopper. Reverse the load order and compare the ejection pattern.

### 100 · Rhythm · L-298 · L-299 · L-300

**A** [Fat Albert and the Cosby Kids - We're All Together](https://www.youtube.com/watch?v=gFwLE62JvoE) · Michael Somebody · untimed stills  
A colorful group shot gives way to a long industrial wall with several upright stacks behind it.

**B** [Iconic Junkyard Moments & Fan-Favourite Scenes | Sanford & Son](https://www.youtube.com/watch?v=BV_TN7_-qHE) · Sanford and Son · untimed stills  
Two men face one another in close quarters, and a wider view shows a man spreading both arms across the room.

**Compare**  
Compare work sounds with a comic pause of equal duration. Listen for how individual pieces of discarded material support a collective rhythm.

**Run**  
Strike a loose rim, a bolted rim and a hollow drum. Compare decay and pitch with the screen hidden.

## Reserve sources · substitute by evidence

**Reserve** [Dr. Ido finds Alita in the Scrapyard | Alita: Battle Angel (2019) Original Movie Clip 4K UHD](https://www.youtube.com/watch?v=QU8ixTWBZtE) · ALITA ARMY · untimed stills  
A man in a brimmed hat stands against amber scrap piles. Exposed mechanical fittings surround a pale face.  
Which evidence of life interrupts disposal? Test whether a salvage operator would stop the magnet without a mission prompt.

**Reserve** [Which is the Stronger LEGO Brick Real or Fake? Hydraulic Press Test!](https://www.youtube.com/watch?v=1ySReBNDJBg) · Hydraulic Press Channel · untimed stills  
A red studded brick is shown alone. A yellow window assembly and a small brown figure sit beneath a round metal platen.  
Watch the load reading against the first visible shape change.

**Reserve** [Crash Cam - Burnout Revenge Crash Montage (Part 1 of 3)](https://www.youtube.com/watch?v=1ADxXJKq6-4) · Captain Canuck · [near ~58:53](https://www.youtube.com/watch?v=1ADxXJKq6-4&t=3528s)  
A yellow-orange flash fills the roadway and silhouettes the vehicles along its bottom edge.  
Mark the last frame in which the cause of a secondary crash remains visible. Move the replay cut earlier and later to test comprehension.

**Reserve** [Junkyard Wars USA "Gliders"](https://www.youtube.com/watch?v=HoI0bKID_Ao) · Don Slusarczyk · untimed stills  
A woman stands in front of a large numbered dial and leans beside an exposed frame with a propeller.  
Trace one lightweight structural member from the material pile to the glider. Look for where it carries bending.

**Reserve** [Junkyard Treasures: The Hunt for Abandoned Classics with Mike Hall & JF from Rust Valley Restorers](https://www.youtube.com/watch?v=-10SIv7tp14) · Killer Kustoms  · untimed stills  
A montage of cars accompanies outdoor portraits near snow-covered vehicles.  
Follow how a part hunt changes when a second useful object competes for cargo space.

**Reserve** [Cortex Command 3D Day 001 - Exploring Digging Mechanics in Cortex Command 3D](https://www.youtube.com/watch?v=yO0MmfPa8iI) · Atomontage Inc. · [near ~3:36](https://www.youtube.com/watch?v=yO0MmfPa8iI&t=211s)  
A violet upright object stands out against a flat gray surface and muted green background.  
At the digging tests around 02:01, compare tool footprints. At 04:12 check what becomes movable as support disappears.

**Reserve** [Deponia | Complete Gameplay Walkthrough - Full Game | No Commentary](https://www.youtube.com/watch?v=tCjLM2_k0RY) · Adventure Vault · untimed stills  
Timber ramps cross between rust-colored buildings and a platform projecting into bright blue sky.  
Pick one cluttered location. Which shape, placement or interaction marks an object as reusable scrap?

**Reserve** [Orange Peel Grapple - Excavator Scrap Grab handling metal waste](https://www.youtube.com/watch?v=oRD5xKBiWkM) · McQuaidEngLtd · [near ~2:40](https://www.youtube.com/watch?v=oRD5xKBiWkM&t=155s)  
The grapple hangs clear of the heap with the curved tines gathered into a compact outline.  
Track a projecting piece through closure, lift and release. Which orientation makes it slip through?

**Reserve** [Furiosa: A Mad Max Saga Behind the Scenes | Metal Beasts & Holy Motors | Warner Bros. Entertainment](https://www.youtube.com/watch?v=hB15LYzfrlQ) · Warner Bros. Entertainment · untimed stills  
Two indoor interview portraits contrast with an outdoor speaker framed against vehicles on reddish dirt.  
Which design features survive dust and a distant camera? Test recognition of each vehicle’s job across three camera distances.

**Reserve** [Redneck Rampage Rides Again & Suckin' Grits on Route 66 PC Game Review](https://www.youtube.com/watch?v=K1M4uHvqsbU) · GmanLives · untimed stills  
A bright plume appears above handlebars against an orange sky, beside a green-tinted interior view.  
Find a legible hazard in a cluttered yard.

**Reserve** [Junkyard Rescue! Saving a 1950 GMC Truck - Roadkill Ep. 31](https://www.youtube.com/watch?v=NLmt_VmPwKE) · MotorTrend Channel · untimed stills  
One view looks under the truck at axle height. Another shows hands beside a heavily rusted curved pipe.  
Identify which task needs both overhead and underbody access.

**Reserve** [How-to: LEGO Racers Captain Redbeard](https://www.youtube.com/watch?v=BeJvRFLzGmk) · Studframe Animations · untimed stills  
A pirate figure and small yellow open vehicles appear against a blue parts-selection screen.  
Look for the transition from pieces to a recognizable silhouette.

**Reserve** [HARVERSTER FARMYARD DESTRUCTION! | Wreckfest](https://www.youtube.com/watch?v=ngo_NgOvpEU) · Soundhead Entertainment · untimed stills  
A red harvester with a broad horizontal front attachment sits among smaller vehicles in a dirt arena.  
Measure the reach of the front attachment in a turn.

**Reserve** [Offroad Outlaws: How To Build a FAST MUD RACING QUAD!](https://www.youtube.com/watch?v=LGll-VoJlI0) · TC9700Gaming · untimed stills  
A color wheel sits beside a red truck model. A blue truck has its body raised high above exposed wheels.  
Identify which changes improve mud clearance.

**Reserve** [Vigilante 8 - Full Game Walkthrough in 4K](https://www.youtube.com/watch?v=qcG2gc0UGlo) · PS Series Videos · untimed stills  
Rear chase views frame cars on a snowy bend, between wind turbines and beside a bright blast.  
Find a fixed landmark that makes speed readable.

**Reserve** [FALLOUT 76 | Lore Friendly Junkyard Camp Build.](https://www.youtube.com/watch?v=LfZyWYNy33U) · Darth Xion · untimed stills  
A bright yellow sign stands at the edge of a narrow yard passage. Wall decorations crowd a dim interior.  
Find how one salvage item changes the line of sight through the camp.

**Reserve** [Transformação incrível de um Jeep Wrangler 98 | Os Reis da Sucata | Discovery Turbo Brasil](https://www.youtube.com/watch?v=XHPns1lUdtI) · Discovery Turbo Brasil · untimed stills  
A mechanic reaches up beneath a dark panel. Two men stand in a workshop near a tool chest.  
Locate a before-and-after view of a Jeep attachment.

**Reserve** [Hardspace: Shipbreaker - Gameplay Overview Trailer](https://www.youtube.com/watch?v=kBQ7_H23TOo) · Focus Entertainment · untimed stills  
Red wall panels flank a central passage highlighted in bright green. A gold helmet fills the promotional still.  
Track one released section from first cut to the correct recovery destination and note how its inertia affects the route.

**Reserve** [Hardware (1990) | Official Trailer HD](https://www.youtube.com/watch?v=e0k2YvEns-M) · Umbrella Entertainment · untimed stills  
Faces emerge from dark interiors under a narrow overhead light and a deep red wash.  
What first betrays movement in a heap of apparently inert components? Give a recovering machine a small readable warning before it wakes.

**Reserve** [Scrap Yard Life in the UK | Shearing, Baling & Recycling Metal ♻️](https://www.youtube.com/watch?v=bMKCJrUHpLo) · SupernovaSonia · untimed stills  
A red tipper truck and yellow tracked machine appear in the yard. A close view shows the torn edge of a yellow cylindrical shell.  
Compare the same cylinder before stripping, during shearing and after baling.

**Reserve** [Scrapping the Old Iron Horses: Train Graveyards | British Pathé](https://www.youtube.com/watch?v=4H5Cy6NqUkQ) · British Pathé · untimed stills  
A steam locomotive sits outdoors. Sparks show at a large wheel, and a hand brushes a circular railway emblem.  
Trace a recognizable locomotive component across archival cuts and note any missing steps.

**Reserve** [Interstate '76 (PC) - Complete Playthrough](https://www.youtube.com/watch?v=yX6Yj-gZbrI) · Sinatar · [near ~163:07](https://www.youtube.com/watch?v=yX6Yj-gZbrI&t=9782s)  
A dark dashboard and left windshield pillar frame a bright road and blocky buildings.  
Track when a pursuing rig disappears behind bodywork. Can engine direction and mirrors preserve awareness on a narrow road?

**Reserve** [JUNKYARD SIMULATOR: Restaurieren und Schrott sammeln | SCHROTTPLATZ SIMULATOR](https://www.youtube.com/watch?v=OPcBK-5Pos8) · h0mer · untimed stills  
A small vehicle sits in a paved yard. A separate overhead view reveals the exposed interior of a weathered car body outdoors.  
Track the identity of a part from discovery through repair and compare the cost of recovering it with bulk processing.

**Reserve** [Lego Racers (PC, 1999)](https://www.youtube.com/watch?v=-s3Ii_PDnBw) · Broken Circus · untimed stills  
Yellow blocks float above a small kart in the garage view. A course outline sits beside the road in both racing views.  
Check how a driver reads a custom vehicle silhouette and track hazards at chase-camera distance.

**Reserve** [Making Lego Cars Climb Walls](https://www.youtube.com/watch?v=D0M_kCdCJzw) · Brick Technology · untimed stills  
Hands position a long multiwheel model on a tabletop. A separate view places a small wheeled build below a vertical studded panel.  
At the transition from floor to wall, chart which wheel loses contact first and what shifts the balance.

**Reserve** [Underwater in Little River in Townsend TN](https://www.youtube.com/watch?v=4Km-2t5zsWY) · Just Keep Walkin · [near ~1:17](https://www.youtube.com/watch?v=4Km-2t5zsWY&t=72s)  
Rounded stones show through gray-green water with the far side fading into murk.  
Compare refraction and bed detail at different depths. Test whether the driver can still spot a shallow obstacle beneath the surface.

**Reserve** [Mad Max Beyond Thunderdome (1985) - Underworld Scene (2/9) | Movieclips](https://www.youtube.com/watch?v=fWx9V0xoYsI) · Movieclips · untimed stills  
Two men face each other in a dim, crowded interior with a bright opening between their silhouettes.  
Trace where a town’s essential resource comes from. Can the player infer which service a jammed conveyor would interrupt?

**Reserve** [Mad Max: Fury Road (2015) Featurette - Vehicles](https://www.youtube.com/watch?v=uWCiJLZ9c2E) · Epic Scenes | TV SHOWS | FilmIsNow · untimed stills  
A person stands beside a dark vehicle and a tall red marker in a sandy landscape. Another image shows a presenter beside a screen.  
Can a viewer identify a heavy hauler, a fast escort and a ram by wheelbase and profile at racing speed?

**Reserve** [Let's Learn Mobile Frame Zero: Rapid Attack - Units, Rulers and Sys Basics](https://www.youtube.com/watch?v=CeV_scr0vaA) · Dark Cloud Blogs · untimed stills  
A presenter in a black T-shirt gestures beside an inset of a purple and gray block-built walker.  
Make the range of an attached tool readable in world units and compare it against the physical reach of the build.

**Reserve** [Building the GARAGE to Work on My Race Car! (Mon Bazou)](https://www.youtube.com/watch?v=GFhkWNpFH44) · Camodo Gaming · [near ~9:42](https://www.youtube.com/watch?v=GFhkWNpFH44&t=577s)  
A long bright blue object projects from the lower right of the first-person view toward a wooded clearing.  
Identify the first repair that the garage enables. Does building the workplace change what the player can reach?

**Reserve** [Nothing But Trouble: "Mr. Bonestripper"](https://www.youtube.com/watch?v=enUo-1TjdEs) · mrboombasticx · untimed stills  
Two visitors, a uniformed officer and an older man in red appear against crowded, wood-toned interiors.  
Map anticipation, constrained travel and release. How many machine parts need to move before the conveyor feels inescapable?

**Reserve** [We Back! Exploring Tellico Plains, TN via Jeep Wrangler](https://www.youtube.com/watch?v=gwgXdIl4iks) · Georgia 4Low · untimed stills  
Interior views show a driver and passenger. Another still shows a person leaning beside a large tire.  
Identify places where trail width or turning radius slows progress.

**Reserve** [Demolition Derby | DeKalb County Fair 2021](https://www.youtube.com/watch?v=McGlDudmHrQ) · Dray’s World · untimed stills  
Spectators fill bleachers beside a dirt arena. A green vehicle is visible beyond stacked tires.  
Classify which side of each vehicle is exposed when it commits to contact.

**Reserve** [MotorStorm: Pacific Rift - Online Races 7](https://www.youtube.com/watch?v=tYpGqP0138Y) · Silense · untimed stills  
Off-road trucks crowd a dirt turn and a rocky stretch, with a bright blue truck filling the foreground in one view.  
Compare the monster truck at 0:00 against the buggy at 3:22 and the bike at 11:00 for cues to scale.

**Reserve** [Pacific Drive | Launch Trailer](https://www.youtube.com/watch?v=BGk2u9-GRTA) · Ironwood Studios · untimed stills  
An open engine compartment catches yellow light. A dark blue view isolates bright circular lamps.  
What exterior changes make a repaired vehicle recognizable when the camera cuts between the garage and the road?

**Reserve** [EP321 Honey Hole of Classic Cars near Pigeon Forge TN](https://www.youtube.com/watch?v=ZVnmbeh3hkI) · Junkyards and Barn Finds with Sean · [near ~22:01](https://www.youtube.com/watch?v=ZVnmbeh3hkI&t=1316s)  
Closely packed red and pale vehicle bodies surround a narrow sunlit gap.  
Try identifying three donors using only roofline, glass and fender shape. Keep those cues after a wheel is removed.

**Reserve** [PURE (PS3) GAMEPLAY](https://www.youtube.com/watch?v=wZX4TTONuwM) · gamesoverdose · [near ~4:21](https://www.youtube.com/watch?v=wZX4TTONuwM&t=256s)  
The red quad is silhouetted above the ground with an open gap beneath its tires.  
Compare the rider and chassis pitch across takeoff and landing. Can a player read compression without an impact meter?

**Reserve** [Redneck Rampage: Rides Again gameplay (PC Game, 1998)](https://www.youtube.com/watch?v=8xGnZipKuyI) · Squakenet · [near ~1:24](https://www.youtube.com/watch?v=8xGnZipKuyI&t=79s)  
A large crossbuck stands against dark blue sky above a bright patch on the road.  
Which roadside objects establish scale from a distance? Use one local landmark to orient the player after a spin.

**Reserve** [ZŁOMOWISKO - Mon Bazou (#17)](https://www.youtube.com/watch?v=V4Y0cZhsuCw) · bonkol · untimed stills  
A water-filled barrel, an open vehicle door and a row of purple outlined cylindrical parts appear in first-person views.  
Follow the trip from the driver's seat to a donor part and back.

**Reserve** [Deponia | Full Game Walkthrough | No Commentary](https://www.youtube.com/watch?v=N1_6KBOj85s) · GAMESPUB · untimed stills  
A hand holds a cream-colored diagram showing a jar, a tong-like tool and several other loose components.  
Identify how the same object reads as scenery and as a usable tool.

**Reserve** [Jalopy - Broke Down Road Trip! - Crossing The Border - Jalopy Gameplay Part 1](https://www.youtube.com/watch?v=Uz18ALTC5RU) · Drae · untimed stills  
A yellow canister sits in an open vehicle compartment, with a separate road view through a dark frame.  
Find where a roadside stop changes the next leg of travel.

**Reserve** [There’s A Human Bone In Fred’s Junkyard?! | Sanford and Son](https://www.youtube.com/watch?v=SocWuzlwCRM) · Sanford and Son · untimed stills  
An older man in a checked shirt sits amid household clutter, with another man leaning over his shoulder in one shot.  
Follow the moment a dig site becomes more valuable than the visible salvage.

**Reserve** [Mad Max: Fury Road - Attack on the War Rig Scene (1/10) | Movieclips](https://www.youtube.com/watch?v=k4Lpr1sqKbQ) · Movieclips · untimed stills  
Cab close-ups frame a woman with dark eye paint and a man beside an open window against pale desert sand.  
Track who controls the route as vehicles converge on the heavy rig.

**Reserve** [Teardown and Voxel Based Rendering with Dennis Gustafsson](https://www.youtube.com/watch?v=0J0d-6dx3AU) · Software Engineering Daily · untimed stills  
All three stills repeat the same white title card and speaker portrait.  
Distinguish the renderable surface from the geometry a vehicle can cross.

**Reserve** [Teardown Is Stunning: Next-Generation Physics + Lighting!](https://www.youtube.com/watch?v=7Tu4u_feR4g) · Digital Foundry · untimed stills  
Colored beams span gaps in one view. Another shows a roof above a large ragged opening in a block wall.  
Inspect how changing light and moving fragments affect readability.

**Reserve** [Blast Corps Longplay - Part 1 1080p](https://www.youtube.com/watch?v=cXzfhQWn1Ks) · Veegie Gameplay · untimed stills  
A Nintendo 64 logo, a loading tip and an overhead view with a red route appear in separate stills.  
Use the chapter links at 14:45 and 16:02 to compare Sideswipe with J-Bomb.

**Reserve** [Tennessee Valley](https://www.youtube.com/watch?v=Xv0dPCIl7io) · US National Archives · [near ~28:25](https://www.youtube.com/watch?v=Xv0dPCIl7io&t=1700s)  
Black-and-white views of water and a wooded shoreline alternate with blocks of white lettering on black.  
Compare worker, wagon and dam scale. Where would a broken haul route interrupt delivery to the work face?

**Reserve** [TerraTech Launch Trailer | Steam | Xbox One | PS4 | Switch](https://www.youtube.com/watch?v=rC2bU_6lixI) · Payload Studios · [near ~0:28](https://www.youtube.com/watch?v=rC2bU_6lixI&t=23s)  
A low vehicle crosses bright grass with a trail of small dark shapes behind it.  
Follow a detached block into a new build. Can its new function be understood from where the player attaches it?

**Reserve** [The Iron Giant (5/10) Movie CLIP - Giant Problems (1999) HD](https://www.youtube.com/watch?v=QjCxoikhxSE) · Movieclips · untimed stills  
A towering metal figure stands over a man and heaps of scrap, with several small objects silhouetted against the sky.  
Could a player read a missing machine by the shape of the empty space it leaves? Compare the yard before and after consumption.

**Reserve** [Wall-E in the Garbage Disposal](https://www.youtube.com/watch?v=tH61dU_NKxw) · Wall2WallE · untimed stills  
A white robot with glowing blue eyes fills the frame beside a much smaller robot with binocular-shaped eyes.  
Map the escape routes through moving waste. Which clearances close when the machine cycles?

**Reserve** [TVA and Corps reestablish Wilson Lock operations with barge solution](https://www.youtube.com/watch?v=m0qDVvBaTYE) · FOX54 News Huntsville · [near ~0:34](https://www.youtube.com/watch?v=m0qDVvBaTYE&t=29s)  
A long dark line of barges recedes along the right side of a broad water channel.  
Treat a barge as temporary infrastructure. Remove one link in a crossing and check which routes remain usable.

**Reserve** [Trail to Old Abandoned train from Windrock Park.](https://www.youtube.com/watch?v=KLnCUl_qqTk) · BlueColorKat · [near ~7:29](https://www.youtube.com/watch?v=KLnCUl_qqTk&t=444s)  
A red hood frames a rough pale track tightly enclosed by green foliage.  
How late can the destination become visible while the road still reads clearly? Stage a scrap locomotive reveal after a blind bend.

**Reserve** [Wreckfest - Official PC Launch Trailer](https://www.youtube.com/watch?v=cbsDiIuI7KQ) · THQ Nordic · [near ~1:01](https://www.youtube.com/watch?v=cbsDiIuI7KQ&t=56s)  
A red car sits nose down against a low barrier beside a pale dust cloud.  
Follow a single damaged wheel. Can you infer a change in steering from its orientation before the driver turns again?
