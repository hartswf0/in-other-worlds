# FLOOR forage: gumball-emotion-machine

Track: The evolutionary floor (https://gumball-emotion-machine.webflow.io/)
Forager date: 2026-12-20. Do not commit.

## 1. Can we read the site? No.

| Attempt | URL | Result |
|---|---|---|
| curl | https://gumball-emotion-machine.webflow.io/ | proxy `CONNECT tunnel failed, response 403`, host not on this session's allowed network list |
| WebFetch | https://gumball-emotion-machine.webflow.io/ | `getaddrinfo ENOTFOUND` (host outside allowed domains) |
| WebFetch | https://web.archive.org/web/2026/https://gumball-emotion-machine.webflow.io/ | "unable to fetch from web.archive.org" |
| WebFetch | https://create-x.gatech.edu/company/gumball-emotion-machine | `getaddrinfo ENOTFOUND` (host outside allowed domains) |

The proxy told me to stop probing more hosts after two of them failed, so I stopped.
**I opened no page that describes the floor machine.** To read the primary source, someone has to add
`gumball-emotion-machine.webflow.io` and/or `create-x.gatech.edu` to the session's network allowlist.

## 2. What the search engine shows (snippets only, NOT opened)

I ran 8 WebSearch queries. Only one family of results matches the name: a Georgia Tech
**Create-X** startup profile, "Gumball Emotion Machine"
(https://create-x.gatech.edu/company/gumball-emotion-machine). It also shows up on Create-X
category pages (Blockchain /taxonomy/term/522, Retail & Services, Media, Food & Beverage).
I did not open any of these pages. The text below is the search tool's paraphrase of the snippet:

- Company name: "Gumball Emotion Machines (GEM)".
- "first product is a vending machine that captures consumer emotions"
- it "displays them in an engaging and bold way"
- "emotion data is exchanged for gumballs and other prizes"
- "consumers benefit by taking back control of their biometric data" and can be paid for it by companies.
- It is tagged Blockchain / Retail & Services / Media / Food & Beverage (category listings).

**Inference (not verified):** the webflow.io site is probably GEM's own marketing site, because the
name matches exactly and Create-X startups often host on Webflow. I could not confirm this.

Searches for the webflow site itself, YouTube, LinkedIn, Devpost, founders and the sensing method found
nothing. One search summary says explicitly that the profile "doesn't name a founder or confirm the
facial recognition method."

## 3. What the floor machine is (as far as the evidence goes)

| Attribute | What the evidence says | Status |
|---|---|---|
| Concept | A vending machine that captures a user's emotion and pays out gumballs or other prizes for that emotion data, instead of coins | snippet (Create-X), not opened |
| Emotion I/O | Captures consumer emotions (as "biometric data") and displays them "in an engaging and bold way" | snippet |
| Sensing method | UNKNOWN. Camera or face reading is plausible but NOT stated in anything I saw | unknown |
| Dispense mechanism | UNKNOWN (wheel, auger, gate: nothing seen) | unknown |
| Motors | UNKNOWN | unknown |
| Phone control / app | UNKNOWN; nothing mentions a phone | unknown |
| Capacity | UNKNOWN | unknown |
| Payload variety | "gumballs and other prizes", so more than one payload type | snippet |
| Data / consent | Users "take back control of their biometric data"; blockchain tag | snippet |
| LEGO? | No evidence. It is a commercial startup product, not a LEGO build | unknown, probably not |
| Size, speed, reliability | UNKNOWN | unknown |

## 4. FLOOR SCORECARD

The floor is defined only by the behaviours we saw evidence for (F1 to F5). The mission's own
axes (motor, phone, capacity) have **no floor value we could read**, so M1 to M5 are LEONIDAS mission
requirements with ASSUMED thresholds. They are not floor facts.

### Must meet or beat (evidence-backed floor)
- **F1 Non-coin trigger.** A dispense is triggered by a user's interaction or emotion signal, not a coin.
  Test: a scripted "emotion event" sent over the control channel causes exactly one payout.
- **F2 Emotion capture.** The machine takes in an emotion signal from the user. Our version: the phone
  sends an emotion label (picked by the user or classified on the phone). Beat the floor by logging
  the label alongside each dispense.
- **F3 Bold emotion display.** The machine shows the captured emotion back in a visible way. LEGO version:
  a motorized indicator such as a rotating emoji drum or flag, or a hub light-matrix or colour light,
  that changes state per emotion. Test: the indicator pose or state differs for each of N emotions
  (N >= 3, ASSUMED).
- **F4 Multiple prize types.** "Gumballs and other prizes". Must offer at least 2 selectable payload
  lanes or hoppers, and the emotion maps to a lane. Test: the lane chosen matches the mapping 100% of the time.
- **F5 Exchange semantics / consent.** One emotion event gives one payout, with an explicit
  opt-in before capture. Phone UI requirement; it has no mechanical test.

### Mission axes (floor value UNKNOWN, thresholds ASSUMED)
- **M1 Motorized.** Every dispense comes from a motor with no hand crank. Floor value: unknown.
- **M2 Phone-controlled.** BLE or Wi-Fi from a phone triggers a dispense in under 2 s (ASSUMED).
  Floor value: unknown, not mentioned.
- **M3 Capacity.** Hold at least 100 gumballs of the arena ball diameter (ASSUMED). Floor value: unknown.
- **M4 Singulation.** Exactly 1 ball per command in at least 95% of trials and a jam rate of 2% or less
  over 200 trials (ASSUMED).
- **M5 Drains to empty.** The hopper empties to 5% or less residual without stalling (ASSUMED).

## 5. Arena tests derived

1. `single_dispense`: send 1 command and count the balls crossing the exit plane. Pass if 1 ball, in >= 95% of 200 runs.
2. `emotion_lane_map`: for each emotion e, send dispense(e) and check the ball comes from lane map[e].
3. `display_state`: after each emotion command, read the indicator joint angle and assert it is distinct per emotion and within tolerance.
4. `capacity_fill`: drop N balls into the hopper until overflow and record N (the capacity score).
5. `drain_to_empty`: keep dispensing until 3 empty actuations in a row, then measure residual and jams.
6. `latency`: time from the command timestamp to the first ball crossing the exit.
7. `no_double_payout`: 50 rapid commands must produce exactly 50 balls, with no doubles and no misses.

## 6. Rules for prompts
- Do not claim to beat the floor on motor, phone or capacity. Those floor values are unknown. Say "exceeds mission threshold" instead.
- The evolved machine must have an emotion input and an emotion display, because those are the floor's defining features.
- It must support at least 2 payload types or lanes, because the floor dispenses "gumballs and other prizes".
- Every dispense must be one actuation giving one ball, and the arena must verify this.

## 7. Sources
Opened (all failed): the four URLs in section 1.
Seen only as search results (not opened): create-x.gatech.edu/company/gumball-emotion-machine;
create-x.gatech.edu/taxonomy/term/522; create-x.gatech.edu/industry/retail-services?page=1;
create-x.gatech.edu/industry/media?page=1; create-x.gatech.edu/taxonomy/term/523.
Unrelated results I saw and did not use as floor evidence: raspberrypi.com compliment-activated gumball
machine; learn.browndoggadgets.com hands-free cardboard gumball machine (micro:bit + servo beam);
hackaday.io/project/159353 "ULTIMATE Gumball Machine" (web-page triggered).

## 8. Could not see
The webflow site itself: all text, images, video, specs, mechanism, motors, phone, capacity and team.
The Create-X page body. Any video of the machine.
