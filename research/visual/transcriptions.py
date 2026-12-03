"""Hand transcriptions of the 20 plates in assets/plates, read from the images.
[illegible: ...] and [cropped: ...] mark what could not be read. Line breaks follow the plate.
T[n] = (class_id, order, transcription, topology edges). CAPTURE[n] = extra text visible only in the phone capture."""
C1, C3, C5, C6 = "C1_ONTOLOGICAL_HINGES", "C3_APPARATUS_SCHEMATICS", "C5_OPERATIVE_REMAINDERS", "C6_WORKSHOP_REINVENTION"
T = {
1: (C1, "I", """[cropped: top edge shows the lower half of a line ending …WORLDS]
IN OTHER WORLDS  (white on a black band across a tree, between crown and roots)
IN
OTHER WORLDS  (below three overlapping discs: blue, pink, yellow)
IN OTHER WORLDS  (in the gap between an upper and a lower half-globe)""",
 ["crown --[black band: IN OTHER WORLDS]--> roots", "blue disc --[overlap]--> pink disc", "pink disc --[overlap]--> yellow disc", "yellow disc --[overlap]--> blue disc", "upper half-globe --[gap: IN OTHER WORLDS]--> lower half-globe"]),
2: (C1, "I", """IN OTHER WORLDS
A WORKSHOP OF POTENTIAL MEDIA
CONCEPT SHEET / 10 MARKS
Experimental symbols for worldmaking practices
01 ONE LETTER — A word becomes a world
02 FILM KEPT OFF — Translation becomes action
03 TWO LISTS — A world that exists for a while
04 NOT QUITE — A metaphor you can run
05 SUBJUNCTIVE — As if—another world could be
06 STANZA — A figure becomes a place
07 MAKE THE MEANS — An apparatus that changes itself
08 NEGATIVE MIRROR — Encounter without possession
09 WORLDS MAKE WORLDS — A world that makes another world
10 POTENTIAL WORKSHOPS — A workshop of potential media
IN OTHER WORDS, THE SAME THING. IN OTHER WORLDS, NOT QUITE.
IN OTHER WORLDS / CONCEPT SERIES""",
 ["02 glyph: character 文 --[blue arrow]--> running figure", "02 glyph: running figure --[blue arrow]--> character 文", "07 glyph: gear --[arrow]--> gear (closed square of arrows)", "05 glyph: stem --[branch]--> blue lobe with star", "05 glyph: stem --[branch]--> black lobe with star"]),
3: (C3, "II", """I/O/W
MEDIA 01 · TRANSLATION 02 · RULES 03 · WORLDS 04
IN OTHER WORLDS
Make the means of making otherwise.
description → rule
metaphor → world
image → operation
story → consequence
(handwritten) production cycle
(handwritten, red, circled) new descriptions (from what we find)
(handwritten, red, circled) unexpected discoveries
(handwritten) a description can become a rule-set.
describe · imagine · interpret · construct · enact · observe
intralingual
interlingual
intersemiotic
operative ?  (circled in red)
world {
  rules: [...],
  actions: [...],
  consequences: [...],
}
run();
(handwritten, red, circled) a temporary world (a different set of rules)
(handwritten) the world supplies a consequence.
(handwritten) from description to a world you can act in.
▶ 00:03:21:08
A WORKSHOP OF POTENTIAL MEDIA
WORKS · RULES · WORLDS · REMAKING  (four bars)
[illegible: small block of dotted text, lower left]""",
 ["describe --> imagine", "imagine --> interpret", "interpret --> construct", "construct --> enact", "enact --> observe", "observe --> describe", "observe <--[red]--> unexpected discoveries", "unexpected discoveries --[red, dashed]--> describe", "new descriptions (from what we find) --[red]--> describe", "description --> rule", "metaphor --> world", "image --> operation", "story --> consequence"]),
4: (C6, "IV", """WORD — Steiner · Wittgenstein
MANIFESTATION — Cinema · Deleuze
WORLD — Huizinga · Turner
DEED — Anscombe · Austin
DISCOVERY — Calvino · Lugones
APPARATUS — Benjamin · Rheinberger
(centre, dashed circle) IN OTHER WORLDS
What can follow?
What can be otherwise?
THE RESULT CHANGES THE MEANS.""",
 ["WORD --> MANIFESTATION", "MANIFESTATION --> WORLD", "WORLD --> DEED", "DEED --> DISCOVERY", "DISCOVERY --> APPARATUS", "APPARATUS --> WORD"]),
5: (C6, "IV", """DESCRIPTION — What might happen?
CONSTRUCTION — What can happen?
EXPERIENCE — What does happen?
DISCOVERY — What did we not anticipate?
REINVENTION — What else can now happen?
REVISE THE WORLD  (dashed red return)
REVISE THE APPARATUS  (solid red return)
Two feedback processes: discoveries revise the constructed world; discoveries about construction revise the means of worldmaking.""",
 ["DESCRIPTION --> CONSTRUCTION", "CONSTRUCTION --> EXPERIENCE", "EXPERIENCE --> DISCOVERY", "DISCOVERY --> REINVENTION", "DISCOVERY --[REVISE THE WORLD, dashed]--> CONSTRUCTION", "REINVENTION --[REVISE THE APPARATUS]--> DESCRIPTION"]),
6: (C1, "I", """IN OTHER
WORLDS  (the L is green and runs down the page as a trunk)
A WORKSHOP OF
POTENTIAL MEDIA.
A world is a word
with time in it.
We make worlds to
discover what we
could not imagine.
Make the means of
making otherwise.  (on a green block)
t₀  t₁  t₂  t₃  …""",
 ["L of WORLDS --[trunk]--> t₀", "trunk --> ruined castle on a hill -->", "trunk --> film frame: an eye -->", "trunk --> platform game, running figure, gamepad -->", "trunk --> wireframe cube -->", "trunk --> forest path -->", "trunk --> walking figure in four exposures -->", "t₀ --> t₁ --> t₂ --> t₃ --> …"]),
7: (C1, "I", """[no text]
A dot and a line enter from the left. A stair climbs to an arched door on a ledge. A second line leaves the fork, is marked × and continues dashed. Below, a platform with concentric ripples around a dot. A long arrow curves from the platform back up to the door.""",
 ["dot --[line]--> fork", "fork --[stair]--> arched door", "fork --[× , dashed]--> (unconnected)", "platform with ripples --[long curved arrow]--> arched door"]),
8: (C1, "I", """IN OTHER
WORLDS
A WORKSHOP
OF PO[malformed]EN[malformed]IAL
MEDIA
[malformed: S]IX RELATIONAL FORCES
RELAT[malformed]ONS BETWEEN RELATIONS
ATTRACTION / REPULSION
CONCEALMENT / REVELATION
ANTICIPATION / INTERRUPTION
PURSUIT / ESCAPE
REPETITION / DEVIATION
KNOWLEDGE / IGNORANCE
[30 unlabelled line figures in three rows of ten]
[4 unlabelled composite figures]
IN
OTHER
WORLDS""",
 ["six labelled figures --[row]--> thirty unlabelled variations", "thirty variations --[row]--> four composites", "four composites --> wordmark"]),
9: (C3, "II", """IN OTHER
WORLDS
INTRALINGUAL
INTERLINGUAL
INTERSEMIOTIC
OPERATIVE  (italic)
ANOTHER
WAY
TO
WORLD
TRANSLATION
Equivalence in difference is the cardinal problem of language
ROMAN JAKOBSON · ON LINGUISTIC ASPECTS OF TRANSLATION, 1959""",
 ["cloud --[three lines, crossing; one dotted]--> blocks", "{INTRALINGUAL, INTERLINGUAL, INTERSEMIOTIC, OPERATIVE} --[bracket, arrow]--> ANOTHER WAY TO WORLD", "|— TRANSLATION —| spans the crossing zone"]),
10: (C1, "I", """[no text]
A solid line and a dashed line enter from the left, cross, pass through three nested arches, and leave on the right as one line that turns from solid to dashed.""",
 ["solid line --[crosses]--> dashed line", "both lines --[through three nested arches]--> single exit line, solid then dashed"]),
11: (C1, "I", """IN
OTHER
WORLDS
New worlds are born
between the lines
GEORGE STEINER · AFTER BABEL""",
 ["horizontal rule --[parts]--> opening", "opening --[contains]--> room with a lit doorway", "opening --[closes]--> horizontal rule"]),
12: (C5, "III", """IN OTHER
WORLDS
A WORKSHOP
OF POTENTIAL
MEDIA
KARL MARX · THESES ON FEUERBACH, XI, 1845
The philosophers have
only interpreted the
world, in various ways;
the point is to change it.
INTERPRETATION ————→ CHANGE""",
 ["INTERPRETATION --> CHANGE", "flat grid --[bends around the quotation]--> warped grid", "warped grid --[fills]--> checkerboard", "checkerboard --> solid stair"]),
13: (C5, "III", """“The world actually writes itself
with the many-leveled, unfixable
intricacy and openness of a
work of literature.”
Write a world that writes back.
[illegible: handwriting across both pages of the open book; it is rendered as script-like strokes, not words]
[illegible: red and green strike-throughs, circles and arrows over that handwriting]""",
 ["page --[red arrow]--> landscape", "landscape --[red arrow]--> page", "left page --[green arrow]--> right page", "book --[rises into]--> tree, path with figures, shelters with hanging cloth, river"]),
14: (C1, "I", """IN OTHER WORLDS
ARGUMENT AND OUTLINE
IN
OTHER
WORDS
IN
OTHER
WORLDS  (the L is red and drops below the line)
ROOM | STAGE | SCREEN | PLAYABLE
RULE-SPACE
Make the metaphor somewhere to live.""",
 ["IN OTHER WORDS --[rule]--> IN OTHER WORLDS", "red L --> ROOM", "red L --> STAGE", "red L --> SCREEN", "red L --> PLAYABLE RULE-SPACE"]),
15: (C3, "II", """IN OTHER
WORLDS
A
WORKSHOP
OF
POTENTIAL
MEDIA
/ 03
OPERATIVE TRANSLATION
from description to executable consequence
DESCRIPTION — The rain has stopped.
INTRALINGUAL — The storm is over.
INTERLINGUAL — Ha dejado de llover.
INTERSEMIOTIC — [film frame: wet road with footprints]
OPERATIVE — Water stops falling. The ground remains wet. Footprints persist. Someone can now cross the flooded road.
A FILM / A DESCRIPTION
A PLAYABLE WORLD / A CONSEQUENCE
A MEMORY HOUSE (EXECUTABLE)
01 Construct rooms as memories.
02 Remove a doorway when a memory becomes inaccessible.
03 Attempt to recover the missing rooms.
Not another world.
Another way to world.
Reality has a subjunctive.
“New worlds are born between the lines.” — GEORGE STEINER · AFTER BABEL
“Im Anfang war die Tat!” In the beginning was the Deed! — GOETHE · FAUST, PART ONE
“Equivalence in difference is the cardinal problem of language.” — ROMAN JAKOBSON · ON LINGUISTIC ASPECTS OF TRANSLATION
“The philosophers have only interpreted the world, in various ways; the point is to change it.” — KARL MARX · THESES ON FEUERBACH, XI""",
 ["DESCRIPTION --> INTRALINGUAL", "INTRALINGUAL --> INTERLINGUAL", "INTERLINGUAL --> INTERSEMIOTIC", "INTERSEMIOTIC --> OPERATIVE", "A FILM / A DESCRIPTION --[blue arrow]--> A PLAYABLE WORLD / A CONSEQUENCE"]),
16: (C1, "I", """IN OTHER WORLDS
VOL. 02 / 01
FICTION / FACT
A form is shaped. A deed leaves a world changed.
49 THE MOLD — The cavity and its cast are different objects.
50 THE IMPRESSION — A mark produces a lasting depression.
51 FACTUM — The action is legible in the material it leaves behind.
52 THE USEFUL FICTION — An imagined support acquires a load-bearing role.
53 THE PERFORMATIVE — A mark makes its own baseline tilt.
54 THE CAST-OFF — A discarded shape becomes another productive mold.
55 WORD / DEED — A stroke becomes a material step.
56 THE CONSEQUENCE — A tiny input overturns a large arrangement.
A WORKSHOP OF POTENTIAL MEDIA
48 NEW OPERATIVE MARKS""", []),
17: (C1, "I", """IN OTHER WORLDS
VOL. 02 / 03
VERSE / VERSION
Turning a line is a way of making a world.
65 THE PLOUGH — A line turns back and writes a different field.
66 THE STANZA — A poem becomes a room.
67 VERSION — A turning changes the same form into a new figure.
68 THE NEW VERSE — A line of type unfolds into a plane.
69 BOUSTROPHEDON — The direction of reading changes at each turn.
70 THE ROOM WITHIN — A line of a poem makes space for an inhabitant.
71 REFRAIN — The same motif returns under changed conditions.
72 THE PIVOT — One small turn reorganizes two entire fields.
A WORKSHOP OF POTENTIAL MEDIA
48 NEW OPERATIVE MARKS""", []),
18: (C1, "I", """IN OTHER WORLDS
VOL. 02 / 02
ALTERNITY
The indicative is only one possible arrangement.
57 AS IF — An unreal form casts a real shadow.
58 THE SUBJUNCTIVE MOOD — An alternative sits beneath an asserted line.
59 ALTERNITY — A repeated module turns its difference into a new order.
60 THE CONDITIONAL — A whole construction depends on one movable joint.
61 OTHERWISE — The same division produces unequal results.
62 THE NOT-YET — Absence is reserved, not filled.
63 DIFFERENT GRAVITY — A change in law produces a different orientation.
64 A CHANGED RULE — One repetition changes the grammar of those following.
A WORKSHOP OF POTENTIAL MEDIA
48 NEW OPERATIVE MARKS""", []),
19: (C1, "I", """IN OTHER WORLDS
VOL. 02 / 05
IN PLAY / SITUATION
A temporary arrangement changes what can happen.
81 IN-PLAY — A boundary becomes a playable object.
82 SPOIL-SPORT — A missing piece changes the whole field.
83 THE SCREEN IS A COURT — The image and the playfield share a structure.
84 A SITUATION — Four temporary constraints create a new place.
85 CHANGE THE DIE — The pieces of chance become movable rules.
86 THE PLAYGROUND MOVES — A boundary changes when a player reaches it.
87 LIMINAL INTERVAL — Ordinary order is suspended between two structures.
88 THE GUEST RULE — A visiting piece brings a different way of playing.
A WORKSHOP OF POTENTIAL MEDIA
48 NEW OPERATIVE MARKS""", []),
20: (C1, "I", """IN OTHER WORLDS
VOL. 02 / 49–96
01 FICTION FACT — 49 THE MOLD · 50 THE IMPRESSION · 51 FACTUM · 52 THE USEFUL FICTION · 53 THE PERFORMATIVE · 54 THE CAST-OFF · 55 WORD / DEED · 56 THE CONSEQUENCE
02 ALTERNITY — 57 AS IF · 58 THE SUBJUNCTIVE MOOD · 59 ALTERNITY · 60 THE CONDITIONAL · 61 OTHERWISE · 62 THE NOT-YET · 63 DIFFERENT GRAVITY · 64 A CHANGED RULE
03 VERSE VERSION — 65 THE PLOUGH · 66 THE STANZA · 67 VERSION · 68 THE NEW VERSE · 69 BOUSTROPHEDON · 70 THE ROOM WITHIN · 71 REFRAIN · 72 THE PIVOT
04 CARRY ACROSS — 73 REWORDING · 74 TRANSMUTATION · 75 CARRIED ACROSS · 76 OPERATIVE TRANSLATION · 77 THE SURPLUS · 78 UNEARNED AFFORDANCE · 79 TRANSLATION LOSS · 80 UNTRANSLATED
05 IN PLAY SITUATION — 81 IN-PLAY · 82 SPOIL-SPORT · 83 THE SCREEN IS A COURT · 84 A SITUATION · 85 CHANGE THE DIE · 86 THE PLAYGROUND MOVES · 87 LIMINAL INTERVAL · 88 THE GUEST RULE
06 WORLD WORLDING — 89 COSMOS · 90 NO-PLACE · 91 THE SPELL · 92 WORLDS MAKE US · 93 THE OTHER SPEAKS · 94 THE TURNING TOOL · 95 THE PLURIVERSE · 96 WORLD IN THE MAKING
A WORKSHOP OF POTENTIAL MEDIA
A SIGN THAT CHANGES ITS WORLD""", ["six rows × eight marks, numbered 49 to 96, one accent colour per row"]),
}
CAPTURE = {
1: """[phone capture of a larger sheet; the same three emblems as the cropped plate]
[cropped: neighbouring panels at the left and right edges, not readable]
[black bar at the bottom of the screen]""",
4: """6:20   80  (phone status bar)
[partly hidden by the app bar] …capable of producing consequences that challenge the builder’s interpretation.
[partly hidden] …ise alone is not an adequate ethic, […] …enance, consent, the capacity to ref[…] participation and the authority to revise or exit a world also matter.
The new theoretical architecture
[diagram, transcribed on the cropped plate]
The loop becomes theoretically meaningful when a discovery changes the next operation or establishes a new instrument.
This is still a research proposition. The archaeological dossiers and SCION instructions give us a repertoire of possible experiments; they [cut off by the input bar]
Ask ChatGPT""",
5: """6:27   76  (phone status bar)
[partly hidden by the app bar] III. How this changes the research […]ument
The project now has several distinguishable levels of intervention.
[diagram, transcribed on the cropped plate]
The essential distinction is between operating on media and media that operate.
Operating on media means changing an artifact, its composition or its conditions of production. [cut off by the input bar]
Ask ChatGPT""",
}
