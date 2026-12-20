# Forage: Phone-to-LEGO motor control coupling (closing the loop)

Forager track: phone -> LEGO motor dispenser, with a sensor that counts the ball that came out. Date 2026-12-20.

## What I could and could not see
- Network: only github.com / raw.githubusercontent.com, PyPI and npm were reachable. BLOCKED (proxy 403/DNS): docs.pybricks.com, pybricks.com, code.pybricks.com, lego.github.io, lego.com, education.lego.com, cdn.shopify.com (LEGO fact-sheet PDFs), caniuse.com, developer.mozilla.org, philohome.com, raspberrypi.com, brickset, bricklink, wikipedia.
- So I read the *source repositories* of those docs instead (cloned from GitHub / packed from npm). No video was watched. No hardware was run. LEGO's own torque sheets were seen only as search snippets (marked SNIPPET).

## Sources actually opened
| # | URL (what I opened) | What it gave |
|---|---|---|
| S1 | https://github.com/LEGO/lego-ble-wireless-protocol-docs (clone; docs/3-GATT.html, CHANGELOG.md) | LWP 3.1.00 (changelog 2026-12-08); service/characteristic UUIDs; 0x81/0x0B, 0x41, 0x45, 0x82 formats |
| S2 | https://github.com/pybricks/pybricks-api (clone @7b06a51, 2026-11-26): src/pybricks/_common.py, pupdevices.py, doc/main/micropython/usys.rst, uselect.rst, doc/common/extensions/requirements-static.py, doc/main/diagrams/pupmotors.png | Motor/ColorSensor signatures; stdin via Pybricks Code; which hubs have stdin |
| S3 | https://github.com/pybricks/pybricks-micropython (clone @922d142, 2026-11-26): lib/lego/lego/lump.h, lib/pbio/src/motor/servo_settings.c, lib/pbio/doc/control/motor_data.py | Device type IDs; rated max speeds; measured torque/speed model points |
| S4 | https://github.com/pybricks/pybricks-code (clone @ea9af98, 2026-04-02): src/ble-pybricks-service/protocol.ts, src/ble/alerts/translations/en.json, src/ble/alerts/NoWebBluetooth.tsx | Pybricks GATT UUIDs; WriteStdin=6; browser support text |
| S5 | https://github.com/RaspberryPiFoundation/python-build-hat (clone @535de87): buildhat/devices.py, motors.py, serinterface.py, docs/buildhat/*.rst | Set numbers <-> device IDs; 7.5 V supply; /dev/serial0 115200 |
| S6 | npm `@mdn/browser-compat-data` 8.1.14 (data.json, timestamp 2026-12-17) | Web Bluetooth support per browser |
| S7 | npm `node-poweredup` 10.1.0 README.md | Product codes for hubs/motors/sensors |
| S8 | Local LDraw 2023-01-30 + forge/facts/tools/ldraw_bbox.py (run) | Part design IDs and measured bboxes |

Search-only (SNIPPET, not opened): lego.com/product/technic-hub-88012 (Control+ app, Powered Up app compatible, 4 ports, 6xAA); LEGO Education 45603/45602 fact sheets; apps.apple.com WebBLE id1193531073 (v1.7 "added support for pybricks").

## Phone side: what talks to the hub
- **LWP 3 (stock LEGO firmware)** [S1]: one GATT service `00001623-1212-EFDE-1623-785FEABCD123`, one characteristic `00001624-...` (write-without-response + notify). Header = Length, Hub ID (always 0x00), Message Type. Motor command = Port Output Command 0x81; byte "Startup/Completion" 0x11 = execute immediately + command feedback; sub-command 0x0B `StartSpeedForDegrees(Degrees Int32, Speed Int8 %, MaxPower, EndState 0/126 HOLD/127 BRAKE, UseProfile)`. Progress comes back as 0x82 Port Output Command Feedback. Sensor values: 0x41 Port Input Format Setup (mode, delta interval, notify) -> 0x45 Port Value notifications. Example (derived from S1 tables, not sent to hardware): one 90 deg step on port A = `0E 00 81 00 11 0B 5A 00 00 00 32 64 7E 00`.
- **Official apps**: LEGO's page says Technic Hub 88012 pairs with Technic CONTROL+ and Powered Up apps (SNIPPET). They are closed apps: no way for our machine to report "ball counted" back to a custom phone UI except via in-app blocks. Not verified.
- **Pybricks firmware + Pybricks Code** [S2,S4]: Pybricks replaces LEGO firmware; the browser IDE connects with Web Bluetooth to service `c5f50001-8280-46da-89f4-6d8051e4aeef`, control/event char `c5f50002-...`. Command `WriteStdin = 6` (profile >=1.3.0) feeds keystrokes to `usys.stdin`; `WriteStdout = 1` events carry `print()` back. stdin is in the "stm32-extra" feature set: City, Technic, Prime, Inventor, Essential hubs, **not** BOOST Move Hub [S2 requirements-static.py]. Also `WriteAppData = 7` for a binary buffer.
- **Web Bluetooth by browser** [S6]: Chrome Android 56+ yes; Samsung Internet 6.0+ yes; Opera Android 43+ yes; desktop Chrome 70+/Edge 79+ yes (Linux off by default); Firefox (all) no; Safari macOS and **Safari iOS no** (webkit bug 101034); Android WebView no. Pybricks Code's own alert says "use Chrome, Edge or on iOS WebBLE" [S4]. That iOS Chrome is also WebKit and therefore lacks Web Bluetooth is ASSUMED (BCD has no chrome_ios entry).
- **BuildHAT** [S5]: Raspberry Pi HAT, four LPF2 ports, needs external 7.5 V; Python talks to it over `/dev/serial0` at 115200. Phone then needs only Wi-Fi/HTTP to the Pi, so it works on any phone browser incl. iOS. API: `Motor.run_for_degrees`, `run_to_position`, `ColorSensor.get_reflected_light`, `wait_until_color`.

## Parts (set number / LDraw design / type ID / numbers)
Set numbers from S5 devices.py comments and S7; type IDs from S3 lump.h; bbox from S8 run (LDU x0.4 = mm; motor parts without cable).

| Device | Set no. | LDraw part | Type ID | Envelope mm | Speed/torque |
|---|---|---|---|---|---|
| Technic Medium Angular (cyan, SPIKE) | 45603 | 54696 | 48 | 24x32x71.6 | Pybricks rated 1000 deg/s; model point 0.0999 N m @ 4.6 rad/s, no-load 16.6 rad/s @7.2 V [S3]. LEGO sheet: stall 18 N cm, 185 rpm no-load (SNIPPET) |
| Technic Large Angular (cyan, SPIKE) | 45602 | 54675 | 49 | 40x32x72 | rated 1000 deg/s; 0.0999 N m @ 12.7 rad/s; no-load 16.6 rad/s @7.2 V [S3]. LEGO sheet: stall 25 N cm (SNIPPET) |
| Technic Small Angular | 45607 | 68488 | 65 | 24x32x39.6 | rated 620 deg/s, 6 V max; 0.0312 N m @ 5.5 rad/s; no-load 13.3 rad/s [S3] |
| Technic M / L Angular (grey) | 88018 / 88017 | - | 75 / 76 | - | Pybricks treats 48==75, 49==76 [S3] |
| Technic Large Motor (Control+ L) | 88013 | 22169 | 46 | 24x31.2x64 | rated 1500 deg/s; 0.0881 N m @198 rpm, no-load 315 rpm @9 V [S3, "partially based on philohome"] |
| Technic XL Motor | 88014 | 22172 | 47 | 40x39.2x64 | rated 1500 deg/s; 0.0881 N m @198 rpm, no-load 330 rpm @9 V [S3] |
| SPIKE Color Sensor | 45605 | 37308 | 61 | 24x23.2x23.6 | `reflection()`, `color(surface=False)` reads screens [S2] |
| BOOST Color & Distance | 88007 | 26912 | 37 | 16x20.8x32 | `reflection()`, `distance()` [S2] |
| SPIKE Distance / Force | 45604 / 45606 | 37316 / 37312 | 62 / 63 | 56x23.2x31.6 (dist.) | - |
| Technic Hub (Control+) | 88012 (SNIPPET) | 22127 | - | 72x40x71.2 | 4 ports, 6xAA (SNIPPET) |
| SPIKE Prime hub | 45601 per LDraw file name (not otherwise opened) | 45601c01 | - | 56x32x88 | 6 ports (LDraw name) |
| SPIKE Essential hub | 45609 [S7] | - | - | - | - |

Mapping set no. <-> LDraw design ID is by matching names; ASSUMED where no single source states both.

No microphone exists among the 21 LUMP device types in lump.h [S3], so an acoustic phone->LEGO path needs a Pi/microcontroller with a mic (ASSUMED design).

## Control program sketch (Pybricks)
File: `breeder/forage/phone/dispense_one.py`. Phone (Android Chrome, Pybricks Code) sends "1"; hub homes a 4-pocket metering wheel with `run_until_stalled(duty_limit=30)`, advances 90 deg with `run_target(..., wait=False)`, watches `stalled()` for jams (back off one step, retry), then waits for a rise-then-fall of `ColorSensor.reflection()` across the exit chute. Ball seen -> prints `OK n`; up to 4 empty pockets -> `EMPTY`. All tuning constants (pockets, 300 deg/s, 60 % duty, 1500 ms, margin 15 %) are ASSUMED.

Test run (mock only): a stub of the Pybricks API (`breeder/forage/phone/mock_sim.py`, not physics) exercised the logic: 20 commands with 13 balls available -> 13 `OK` + 7 `EMPTY`, 13 balls physically out (3 seeds identical); 5 commands with a full hopper -> 5 OK, 5 out. This checks bookkeeping only; it does not test timing, double-feeds, or real sensor levels.

## Species
1. **BLE-stdin metering wheel + exit beam** (above). Strongest; Android/desktop only, iOS via WebBLE app.
2. **Stock-firmware Web Bluetooth page**: a custom page speaks LWP3 0x81/0x0B to a stock hub and subscribes (0x41) to the colour sensor's 0x45 values to count; no flashing. Logic lives on the phone, so a dropped link mid-dispense loses the count.
3. **Screen-flash optical link**: phone page flashes a colour; a SPIKE Color Sensor 45605 pressed against the screen uses `color(surface=False)`; a second sensor counts the ball. Works on iPhone (no Bluetooth), one-way only unless the hub light/beeper is read back by the phone camera/mic (ASSUMED).
4. **BuildHAT Pi server**: phone HTTP -> Pi -> `run_for_degrees` + colour sensor; any browser; adds Pi + 7.5 V supply.
5. **Acoustic tone -> Pi mic** (ASSUMED): DTMF-like tone triggers dispense; no LEGO-native mic.
6. **Encoder-only count** (open loop): count = pockets advanced; cheap but cannot see empty pockets or double-feeds.

## Rules for the prompt
- The dispense command must be "one pocket per command, confirmed by a sensor edge at the exit", never "run motor for t seconds".
- Put the sensor *downstream of the metering element*, in a chute only slightly wider than one ball so balls pass single file.
- Home the metering wheel against a hard stop with a duty-limited stall at start; use `stalled()` as the jam detector.
- Retry up to one full revolution of pockets, then report EMPTY to the phone.
- Name the phone/browser explicitly (Android Chrome or WebBLE on iOS) or choose a non-BLE link (screen flash, Pi HTTP).
- Use a hub with stdin (Technic 88012, Prime/Inventor, Essential, City), not the BOOST Move Hub.

## Arena tests proposed
- One-command-one-ball: N commands -> exactly N bodies cross the exit plane, or an EMPTY report when the hopper runs out.
- Double-feed: preload 2 balls in one pocket; the exit sensor must log 2 edges (or the pocket must be too small for 2).
- Jam: block the wheel for 1 s; the program must back off and still deliver one ball, with no motor torque above the stall limit.
- Exit-plane spacing: minimum time gap between consecutive balls at the sensor must exceed the sensor sample period (ASSUMED 2-10 ms loop).
