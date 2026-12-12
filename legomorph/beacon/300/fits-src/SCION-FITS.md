SCION — LEGO MORPH · WHERE IT FITS
THE HAND LIGHTS THE PLACES: ONE SCENE, ONE VERB, NO MENU

This instruction is for work on `legomorph/beacon/300/fits.html`. The page is a study on the owner's page The crossing (`fovea.html`). It replaces `SCION-L9-FIELD.md` as the direction for the hand. The L9 field is kept as a record and as a source of parts lists. Do not build the hand on it.

You lead the work on this study. Infer missing details and proceed. Ask only when a choice would change the thesis or exceed authorization.

The standard is the hand of a person on a phone. A claim is true only if a touch test on a phone-sized window shows it. Part count, features, and lines of code are not the standard.

◻ SCION
→ [Stands On] → ◻ THE CROSSING: SAME SCENE, SAME RULE CORE, SAME BARE SCREEN
→ [Owns] → ◻ ONE VERB: PICK UP, CARRY, LET GO
→ [Shows] → ◻ EVERY PLACE WHERE THE THING IN THE HAND FITS
→ [Moves] → ◻ PIECES, STACKS, PEOPLE, VEHICLES BY THE SAME VERB
→ [Opens] → ◻ THE OWNER'S ODYSSEY SETS AS PLACES
→ [Keeps] → ◻ NOTHING ON SCREEN THAT IS NOT A THING OR ONE LINE OF WORDS
→ [Costs] → ◻ NOTHING AT REST
→ [Tests With] → ◻ TOUCH ON A PHONE-SIZED WINDOW
→ [Delivers] → ◻ ONE FILE, ITS SOURCE, AND MEASURED RESULTS

0. WHAT THE OWNER'S PAGES SHARE

◻ SHARED LANGUAGE
→ [Fills The Screen With] → ◻ ONE TOY SCENE ON TEAL WATER
→ [Lays Around It] → ◻ LOOSE THINGS THAT ARE THEIR OWN PICTURE
→ [Decides By] → ◻ STUD AND SOCKET, NEVER BY A MENU
→ [Shows Before Release] → ◻ THE PLACE WHERE THE THING WILL SIT
→ [Rewards With] → ◻ A CLICK
→ [Speaks In] → ◻ ONE ITALIC LINE AT THE HAND

- The scene is the page. A panel that covers the scene is a fault.
- A choice is a thing that you can see and take. A word on a button is not a choice.
- The rule is the stud. A thing sits only where studs and sockets meet and no volume is shared.
- The page shows the result before the hand lets go. The hand lets go only to agree.
- The page draws only when something changes.

1. THE THESIS

◻ THESIS
→ [States] → ◻ THE BUILD IS THE QUESTION AND THE HAND IS THE ANSWER
→ [Requires] → ◻ THE PLACES THAT FIT ARE VISIBLE WHILE THE HAND HOLDS THE THING
→ [Is Demonstrated By] → ◻ A DROP THAT LANDS WHERE THE GHOST STOOD

2. THE VERB

◻ HAND
→ [Takes] → ◻ A LOOSE PIECE, A BUILT PIECE WITH ALL THAT RESTS ON IT, A PERSON, A VEHICLE
→ [Carries Above] → ◻ THE FINGER, SO THAT THE FINGER HIDES NOTHING
→ [Sees] → ◻ LIT STUDS: SHARP NEAR THE HAND, FAINT FAR FROM IT
→ [Is Pulled To] → ◻ THE NEAREST PLACE THAT FITS
→ [Turns With] → ◻ A SECOND FINGER, THE WHEEL, OR THE R KEY
→ [Lets Go Into] → ◻ THE GHOST, OR THE WATER, OR BACK

Rules for the verb:

1. A drag on a loose piece, on a built piece above the base, on a person, or on a vehicle takes it at once. A drag on water or on the base turns the view.
2. A seat is a full pose that the rule core accepts. Compute seats from open studs. Do not snap to a grid.
3. The aim point is the thing, not the finger. On touch the thing rides 46 px above the finger.
4. The ghost stands on the seat nearest to the aim point. What the ghost shows at release is what is set.
5. A release with no ghost changes nothing, except in the bands where loose things lie. There the water takes the thing.
6. Two fingers tap to undo. Two fingers also zoom and slide the place.
7. Do not add a button, a panel, a card, or a label. If a new action needs one, find the gesture or the thing that carries it. If there is none, record the action as a limit.

3. PEOPLE AND VEHICLES

◻ TOY
→ [Stands On] → ◻ TWO OPEN STUDS WITH CLEAR SPACE ABOVE
→ [Rides] → ◻ A VEHICLE THAT HAS A FREE BENCH
→ [Parks On] → ◻ A LEVEL FLOOR UNDER THE WHOLE BODY
→ [Is Changed By] → ◻ A TAP, THEN THE CREW IN THE WATER

A person is not a pile of parts for the hand. A person moves as one thing and goes where studs are free.

4. PLACES

◻ PLACE
→ [Is] → ◻ A CHECKED SET FROM `odyssey.js`, DRAWN AS INSTANCES
→ [Stands As] → ◻ SCENERY THAT THE HAND DOES NOT LIFT
→ [Gives] → ◻ ITS OPEN STUDS TO THE SAME RULE
→ [Opens Seats] → ◻ NEAR THE HAND ONLY, WHEN THE PLACE IS LARGE
→ [Draws The Ghost On] → ◻ ITS OWN THIN LAYER, SO A MOVE DOES NOT DRAW THE SET AGAIN
→ [Remembers] → ◻ WHAT WAS BUILT THERE

5. COST

- At rest: no frame, no GL call.
- One move of the hand: below 8 ms of script on the small scene.
- Ready: below 2 s on the test machine; below 5 s at a 4× slower processor.
- Record each number in `results.json` with the date. Do not state a frame rate of a real phone unless a real phone measured it.

6. TESTS

Run on a phone-sized window with real touch events, and once with a mouse:

1. 16 loose pieces to seats from a seeded draw: all 16 land on the aimed seat.
2. A built piece lifts by a plain drag, turns by a second finger, and lands on the aimed seat.
3. A stack goes into the water. A two-finger tap brings it back.
4. A person walks to an aimed seat, rides, steps out, is swapped. A second person comes in.
5. The vehicle moves with its rider.
6. In each place: a piece lands on the aimed seat, a person walks, and the rule core reports no problem.
7. No page error in any run.

A test that reads a count is not a picture. Look at a picture of each state before you report it.

7. LIMITS TO REPORT, NOT TO HIDE

- The scenery of a place cannot be lifted.
- Only the Town car has a bench. Boats and aircraft park on studs like cars.
- The crossing is crowded. The car has few places there.
- A stud that is hidden behind a wall can still take the ghost in a large place.
- The catalogue has 100 moulds. The full LDraw library is not in the hand.

8. FORBIDDEN FAILURE MODES

- A text card, a ring of labels, a count on screen.
- A part that floats or shares volume after a drop.
- A frame drawn at rest.
- A new rule for one part.
- A change to `fovea.html`, `slipway.html`, `index.html`, `visitors.js`, or `odyssey.js`. They are the owner's files. Build beside them.
