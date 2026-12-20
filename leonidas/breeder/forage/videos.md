# FORAGE: Motorized LEGO gumball / candy dispenser videos

Forager track: motorized LEGO gumball / candy dispenser videos. Date 2026-12-20.

## What I could and could not do (read first)

- **No video was watched.** YouTube playback is blocked here. Watch pages return a Google "sorry" (429) page to curl, and WebFetch of a watch page returned only the footer. So **I read no video descriptions and no chapters.**
- **What I opened per video:** the public oEmbed JSON (`youtube.com/oembed?...`), which gives title and channel, and the thumbnail stills `hq1/hq2/hq3/maxresdefault/hqdefault.jpg` from i.ytimg.com. I tiled each set into `sheet.jpg` and looked at it with Read. Stills are in `forage/videos/<id>/`. **Stills cannot show timing, torque, jam rate or how many units come out per cycle.**
- **Cue windows:** none. The only allowed timestamps are ones stated in titles, descriptions or chapters I read. I read no descriptions or chapters, and no title contains a timestamp.
- **WebFetch hosts that failed DNS (not allowed in this session):** jkbrickworks.com, instructables.com, hackster.io, eurobricks.com, inductivekickback.blogspot.com. After those failures I stopped trying new hosts. An attempt to call YouTube's internal player API was denied by the permission system, and I did not retry it.
- **Opened non-video source:** `https://raw.githubusercontent.com/inductivekickback/hallows/master/README.md` (curl, HTTP 200).
- Anything marked **[snippet]** comes from a WebSearch result summary. Those pages were NOT opened, so treat them as leads, not sources.

## Builds (one row per distinct build)

| ID / URL | Builder (oEmbed) | What the stills show | Meter-one mechanism | Capacity | Motors / control |
|---|---|---|---|---|---|
| [sNebGsu8xfM](https://www.youtube.com/watch?v=sNebGsu8xfM) "EV3 - Candy Circles Dispenser System - Second proto" | Sioux .NETonTrack | A ring of about 15-16 grey tilting trays around a central motor on a 48x48-style baseplate. Each tray holds one pink wrapped cube candy. A ring of red Technic pins points inward (likely cams or stops). Wrapped candies have dropped onto the table in front. An EV3-style brick is at the left edge. | Indexed carousel. One tray tips per index step (inferred from the stills). [snippet]: "16 stops, so the motor rotates until it reaches a stop and no calibration is needed." | 1 candy per tray, so about 16 per load (tray count read from stills; ASSUMED ±1) | EV3 (title). Control unknown. |
| [9wK4ELRcMGQ](https://www.youtube.com/watch?v=9wK4ELRcMGQ) "Meet CB" | 08milluz | A large yellow ring with yellow scoop paddles dips into an orange Halloween bowl of bulk wrapped candy. It feeds an inclined tread/link conveyor with blue side rails that carries single wrapped candies. Grey brick with screen (NXT/EV3-like) and Technic frame. | Bucket-wheel elevator from a bulk bowl, then a conveyor. Singulation is unclear from the stills. | Bulk bowl, the largest reservoir seen. Count unknown. | [snippet]: "automated candy dispenser made entirely of LEGO ... powered by LEGO motors" |
| [MRDxj8oO4eA](https://www.youtube.com/watch?v=MRDxj8oO4eA) "LEGO Mini Chocolate Machine - Halloween Robot 2017" | JK Brickworks | A long black tread conveyor carries one KitKat to a white skeleton hand. Grey motor with red hub. Pumpkin unit with a cable (likely the sensor housing). | Flat-item conveyor indexed to the end, presented one at a time. | Several bars along the belt (count not readable) | Mindstorms-type motor. Trigger device in the pumpkin (inferred). |
| [4TadPdqOF2A](https://www.youtube.com/watch?v=4TadPdqOF2A) "LEGO Candy Thrower - Halloween Robot 2016" | JK Brickworks | A vertical tower magazine of stacked mini chocolate bars above a throwing arm. EV3 brick at the base. A Mindstorms EV3 31313 box is in the shot. | Gravity stack magazine: the bottom bar is taken by the throwing arm. | About 12-14 bars visible in the stack (count from the still, ±2) | EV3 31313 |
| [xyTFBYTtXII](https://www.youtube.com/watch?v=xyTFBYTtXII) "Vortex LEGO Candy Launcher - Halloween Robot 2018" | JK Brickworks | LEGO BOOST-coloured parts. An inclined tread conveyor tray of candy boxes (Smarties, KitKat) above a spinning disc launcher with a black dome. Motion blur on the disc. | Conveyor magazine indexes one box onto a spinning launcher. | About 6 boxes on the tray | BOOST (by part colours; ASSUMED) |
| [_dAWT5jECu4](https://www.youtube.com/watch?v=_dAWT5jECu4) "LEGO EV3 candy vending machine (with building tutorial)" | Mr. Da Zhuang | A vertical twin-beam column of small gumballs. At its base, two large grey gears side by side on red axles with differential-like gears (instruction steps 16-17 show 2x gear plus the bevel assembly). EV3 brick, black coin tube, touch sensor (red button). Coins in hand, small gumballs on the table. | Vertical gravity column. A geared rotor at the base releases the bottom ball (the exact action is not visible). | Single column, about 10-15 small balls (ASSUMED from the still) | EV3 + touch sensor. Coin-triggered. |
| [NoZ4b9deUtk](https://www.youtube.com/watch?v=NoZ4b9deUtk) "LEGO EV3 Automatic Candy Vending Machine \| Step-by-Step Building Instructions" | STEM PLUS | Instruction renders of the same architecture as above: vertical column, paired gears at the base, EV3, sensor tower. Classroom photo. | Same as above | - | EV3 |
| [yINIhH-vh94](https://www.youtube.com/watch?v=yINIhH-vh94) "Lego M&M's and Skittles Machine - 2 Option" | RubiksWiiU | Rear view: an EV3 brick at the bottom, two grey EV3 motors with red hubs (one per lane), a coin tray with a coin. Front view: M&M and Skittles lanes, transparent level windows, shared output chute. | One motor per product lane. The metering element is not visible. | 2 lanes. Level windows look tall (ASSUMED) | EV3, 2 motors. Coin. [snippet]: "dispenses M&M's or Skittles for 2 quarters" |
| [CN2Wk2zZWxc](https://www.youtube.com/watch?v=CN2Wk2zZWxc) "LEGO + ARDUINO Candy Machine \| 5 Options, Gobstopper" | Legowizz777 | A transparent-brick wall holding about 5 vertical columns of coloured gobstoppers. On top, a board with 5 coloured-ball selector indicators. Blue hobby-servo-like part and wiring. A long red lever. | Multi-column gravity lanes, one gate per colour (servo, inferred). | 5 columns, roughly 8-10 balls each (from the still, ASSUMED) | Arduino (title) + servo(s) |
| [VNQNFusaGac](https://www.youtube.com/watch?v=VNQNFusaGac) "Sno3pr, a Lego Mindstorms Ev3 Candy Vending Machine" | Dirk Houbrechts | Wrapped chews lined up single-file on a red inclined slope lane (7942-marked slope). A grey Technic arm or lever near the lane end. Glass display box. | Gravity lane plus an escapement lever (inferred) | One lane of about 4-5 visible | EV3 (title) |
| [NOp3YycMcrU](https://www.youtube.com/watch?v=NOp3YycMcrU) "Lego mindstorms EV3 sugus candy machine" | Minh Bao's LEGO & gaming channel | Closed multicolour brick box. Lid lifted for "RELOADING". No mechanism visible. | Not visible. [snippet]: EV3 on ev3dev, two motors, colour sensor, nickel | - | EV3 / ev3dev [snippet] |
| [TGKRIMS0yeg](https://www.youtube.com/watch?v=TGKRIMS0yeg) "Lego Mindstorms Candy Machine V4 [GIGANTIC]" | ElectryDragonite | Large white "CANDY" cabinet, 3 product windows, red selector buttons, coin slot. Inside: an EV3 cable loom and a Mindstorms colour sensor ("Removing Color Sensor" caption). | Not visible | [snippet]: 64x32 studs footprint (about 512x256 mm by the 8 mm stud pitch) | Mindstorms + colour sensor |
| [PKl0MV04g9Q](https://www.youtube.com/watch?v=PKl0MV04g9Q) "Third Candy Machine - First With Lego Mindstorms EV3" | Wulfy Woos | White box, push button, output door, side panel opening. | Not visible. [snippet]: "not relying on gravity" | - | EV3 (title) |
| [829RKT8v8M0](https://www.youtube.com/watch?v=829RKT8v8M0) "LEGO Boost Color Sorter Machine" | Andrey Pokhilko | A BOOST motor drives a yellow/blue cross-shaped paddle over Skittles. Coloured sorting channels. "speed x2" overlay. | Rotary paddle singulator (feeds one candy at a time to the sensor) | Bin of bulk candy | BOOST hub (app-programmed BLE hub) |
| [P6-ad6_ile8](https://www.youtube.com/watch?v=P6-ad6_ile8) "Lego Gumball Machine (Awesome Mechanism!)" | JurassicBrickProductions | Closed box with a Technic gear knob on the side, a coin slot on top, and an output slot. | Knob-turned internal rotor (pocket wheel, inferred). Manual. | - | none |
| [3VnsviDlVoM](https://www.youtube.com/watch?v=3VnsviDlVoM) "I made a GIANT LEGO CANDY Vending Machine!" | BRIKLE | A clear hopper over a tan body. A coin goes into a grey push slider (drawer). A handful of Skittles comes out of the chute. | Sliding shuttle/drawer gate. The still shows a handful, not one. | Small hopper | none |
| [qhHqBrTUNJk](https://www.youtube.com/watch?v=qhHqBrTUNJk) | LEGO Life Machines | Animation / taffy-puller. **Not a dispenser, excluded.** | - | - | - |

**Phone/remote-controlled evidence (opened):** `inductivekickback/hallows` README. An EV3 candy machine with **4 dispensers**. A BLE remote (central) sends one ASCII byte '1'..'4'. An nRF52840 dongle on an EV3 sensor port relays it over UART (115200 8n1) as a DISPENSE opcode with index [0,3]. It also has a SYNC keep-alive opcode. The mechanism is not described in the README.

**App-controlled Powered Up / SPIKE candy dispenser: not found.** Only [snippet] leads: JK Brickworks 51515 Robot Inventor lollipop launcher (Port A catapult, Port B "rotates the supply", Tootsie Pops Miniatures, sensor-triggered); Packt "Build and Code Creative Robots with LEGO BOOST", ch.10, a candy dispenser robot driven by the colour sensor; LEGO Ideas "Working Gumball Machine" (coin, hand-cranked); el2LkYegi7Q "LEGO Spike Candy Scanner"; LEGO Powered Up pages saying the app gives Bluetooth control; Pybricks running programs on the hub itself.

## Mechanical species

1. **Indexed carousel of tipping trays** (sNebGsu8xfM). One unit per pocket. Hard stops give self-calibration [snippet]. Capacity = number of pockets, so it is small unless tiered.
2. **Bucket-wheel elevator + conveyor from a bulk bowl** (9wK4ELRcMGQ). Largest reservoir seen. Metering is downstream.
3. **Flat-item tread conveyor** (MRDxj8oO4eA, xyTFBYTtXII). Belt pitch = one item. Suits bars and boxes, not spheres.
4. **Vertical stack magazine + bottom extractor** (4TadPdqOF2A; the 51515 lollipop launcher [snippet]). Gravity column, and the extractor takes the bottom unit.
5. **Vertical ball column + geared base rotor** (_dAWT5jECu4, NoZ4b9deUtk). Single-file gumball column with a geared release. The closest species to a gumball machine.
6. **Multi-lane gravity columns + per-lane gate** (CN2Wk2zZWxc, yINIhH-vh94). One actuator per lane. Capacity scales with the number of lanes.
7. **Inclined single-file lane + escapement lever** (VNQNFusaGac).
8. **Rotary paddle / star singulator over a bulk bin** (829RKT8v8M0). A feeder from sorter builds, reusable as a metering wheel.
9. **Pocket wheel, hand crank** (P6-ad6_ile8). The classic gumball rotor, made motor-ready by replacing the knob with a motor axle.
10. **Sliding shuttle/drawer gate** (3VnsviDlVoM). The still shows it gives a handful, not one, so it is a poor meter.

## Rules for prompts

- Separate bulk storage from metering. High-capacity builds feed a single-file column or lane from a big reservoir (bowl+elevator, tall column). Never meter straight out of a big hopper.
- Meter by geometry, one pocket or pitch = one unit. Index with hard stops or a sensor, not timed motor runs (the 16-stop carousel [snippet]).
- One actuator per product lane when there are several flavours (2-motor EV3, 5-option Arduino).
- Control chain = phone/remote, then BLE hub, then a single "dispense(index)" command, then motor index. Mirror the hallows protocol (index + keep-alive).
- Size pockets to the candy: spheres go in columns or wheels, flat bars on belts or stacks. A drawer gate gave a handful.

## Arena tests

- Single-unit test: command 1 dispense and count bodies leaving the chute. Pass = exactly 1 over N≥50 cycles.
- Jam test: full reservoir, 100 cycles, report stalls (motor torque at limit, no body out).
- Capacity test: count spheres loaded until overflow, then count dispensed until empty. Report the residue left behind.
- Index-drift test: 200 cycles with ±5% motor speed noise. A pocket must stay aligned with the outlet (hard-stop or sensor indexing).
- Multi-lane routing: dispense(k) must deliver only from lane k.
- Collision prerequisite: pockets need decomposed collision geometry (convex-hull loss noted in the environment brief).

## Files
Stills and contact sheets: `/home/user/in-other-worlds/leonidas/breeder/forage/videos/<id>/{hq1,hq2,hq3,maxresdefault,hqdefault,sheet}.jpg`
