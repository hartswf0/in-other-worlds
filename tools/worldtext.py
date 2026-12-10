#!/usr/bin/env python3
"""Generates index.html (the worldtext) and atlas/index.html (the plate atlas,
read under the SCION 000 instruction). Called by tools/build.py."""
import html, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REG = {s["site_id"]: s for s in json.loads((ROOT / "research/scion/scion-register.json").read_text(encoding="utf-8"))}
e = lambda s: html.escape(s, quote=True)

FAM = [  # number, title, colour, tagline, slug
    ("01", "Fiction / Fact", "#b8392b", "A form is shaped. A deed leaves a world changed.", "fiction-fact"),
    ("02", "Alternity", "#2550cc", "The indicative is only one possible arrangement.", "alternity"),
    ("03", "Verse / Version", "#7a54a6", "Turning a line is a way of making a world.", "verse-version"),
    ("04", "Carry Across", "#17705c", "A passage changes what the thing can do.", "carry-across"),
    ("05", "In Play / Situation", "#b9691c", "A temporary arrangement changes what can happen.", "in-play"),
    ("06", "World / Worlding", "#333a78", "A sign that changes its world.", "worlding"),
]
MARKS = {
    "01": "The Mold|The Impression|Factum|The Useful Fiction|The Performative|The Cast-Off|Word / Deed|The Consequence",
    "02": "As If|The Subjunctive Mood|Alternity|The Conditional|Otherwise|The Not-Yet|Different Gravity|A Changed Rule",
    "03": "The Plough|The Stanza|Version|The New Verse|Boustrophedon|The Room Within|Refrain|The Pivot",
    "04": "Rewording|Transmutation|Carried Across|Operative Translation|The Surplus|Unearned Affordance|Translation Loss|Untranslated",
    "05": "In-Play|Spoil-Sport|The Screen Is a Court|A Situation|Change the Die|The Playground Moves|Liminal Interval|The Guest Rule",
    "06": "Cosmos|No-Place|The Spell|Worlds Make Us|The Other Speaks|The Turning Tool|The Pluriverse|World in the Making",
}

# ---------------------------------------------------------------- plates
# n, file, w, h, title, kind, observed, instruments, proposition, tension/test, status
PLATES = [
 (1, "01-emblems", 1020, 2245, "Three emblems", "Identity study · cropped capture",
  "Three stacked emblems from a larger sheet whose neighbours are cut off: a tree whose crown and roots are divided by a black band carrying the title; three overlapping discs of blue, pink and yellow; a globe split into an upper and a lower half with the title in the gap. Low resolution.",
  ["S231", "S184", "S214"],
  "In each emblem the title sits in a division: above and below ground, the overlap of three colours, the gap between two hemispheres. The name is placed where two versions meet, not on either one.",
  "Identity only. A fair test is practical: which emblem still reads at 32 pixels and in one ink.",
  "Identity candidate"),
 (2, "02-ten-marks", 1448, 1086, "Concept sheet / 10 marks", "Mark sheet",
  "Ten black marks with one blue accent, each numbered, named and glossed: One Letter, Film Kept Off, Two Lists, Not Quite, Subjunctive, Stanza, Make the Means, Negative Mirror, Worlds Make Worlds, Potential Workshops. Footer: “In other words, the same thing. In other worlds, not quite.”",
  ["S234", "S241", "S098"],
  "A mark is a compressed proposition: it should be possible to say what the mark lets you do, not only what it depicts.",
  "Recorded before classifying: several names do not match their glyph or gloss (02 “Film Kept Off” shows a translation glyph; 03 “Two Lists” shows an hourglass). Test: show the marks without captions and see which glosses readers recover. The ones nobody recovers are illustrations, not operators.",
  "Mark candidates · mismatches noted"),
 (3, "03-production-cycle", 1247, 1261, "The production cycle", "Poster",
  "A cycle of six verbs around a doorway onto a red sky: describe → imagine → interpret → construct → enact → observe. Two dashed returns are handwritten in red: “unexpected discoveries” and “new descriptions (from what we find)”. Margins carry description → rule, metaphor → world, image → operation, story → consequence; the list intralingual, interlingual, intersemiotic, and “operative ?” circled with its question mark; a code stub world { rules, actions, consequences } run(); a film strip with a wet road, a figure, an arch, a cutaway house and a hand.",
  ["S001", "S003", "S260", "S211", "S240"],
  "The method is a cycle whose return path carries discoveries, not corrections. What comes back from the world is a new description.",
  "This plate keeps the question mark on “operative”. The argument does too. Test: the recursive loop against a non-recursive control, as the argument proposes. That integration is proposed, not validated.",
  "Method · proposed"),
 (4, "04-theoretical-architecture", 1020, 990, "The theoretical architecture", "Diagram · cropped from a chat capture",
  "Six stations in a loop: WORD (Steiner · Wittgenstein) → MANIFESTATION (Cinema · Deleuze) → WORLD (Huizinga · Turner) → DEED (Anscombe · Austin) → DISCOVERY (Calvino · Lugones) → APPARATUS (Benjamin · Rheinberger) → WORD. Centre: “What can follow? What can be otherwise?” Caption: “The result changes the means.” The surrounding text in the capture says the loop is meaningful “when a discovery changes the next operation or establishes a new instrument” and that this “is still a research proposition”.",
  ["S097", "S220", "S222", "S213", "S244"],
  "A discovery only counts in this loop if it reaches the apparatus. Otherwise it is a result, not a change of means.",
  "The author pairs attached to each station are constructed analogies, not documented relationships between those writers and this project. They are redrawn on the worldtext without the names so the diagram does not read as a citation.",
  "Theory · research proposition"),
 (5, "05-levels-of-intervention", 1020, 1305, "Levels of intervention", "Diagram · cropped from a chat capture",
  "Five levels in a column: DESCRIPTION (What might happen?) → CONSTRUCTION (What can happen?) → EXPERIENCE (What does happen?) → DISCOVERY (What did we not anticipate?) → REINVENTION (What else can now happen?). Two returns: a dashed one from discovery to construction, “revise the world”; a solid one from reinvention to description, “revise the apparatus”. The text beneath distinguishes “operating on media” from “media that operate”.",
  ["S212", "S198", "S148", "S034"],
  "There are two feedback loops and they must not be confused. Fixing the world you built is one thing. Changing how worlds get built is another.",
  "This is the only plate that separates the two returns, and it matches SCION 000’s first and third orders of inquiry. Test: every logged change in an experiment must say which loop it went through. A log that cannot say is evidence the distinction is not operating.",
  "Theory · adopted as the rule for the loop"),
 (6, "06-word-with-time", 1199, 1312, "A word with time in it", "Poster",
  "The title in heavy black type. The L of WORLDS is green and runs down the page as a trunk, then along a time axis marked t₀, t₁, t₂, t₃. Six branches leave it and open onto a ruined castle, a film frame of an eye, a platform game, a wireframe cube, a forest path and a chronophotographic walker. Beside it: “A world is a word with time in it.” “We make worlds to discover what we could not imagine.” “Make the means of making otherwise.”",
  ["S091", "S068", "S064", "S217"],
  "The letter that separates word from world is drawn as an axis of time, and time is drawn as branching. A world is what a word becomes when it has continuations.",
  "The argument states that word/world is poetic typography, not etymology; the plate should be read the same way. The branches sit side by side, which agrees with the notebook: none of these capacities is intrinsically superior.",
  "Identity · adopted for the opening"),
 (7, "07-mark-entry-return", 1536, 1024, "Mark: entry and return", "Mark",
  "An isometric line drawing. A point enters along a line, climbs a short stair to an arched door. A dashed branch leaves the path and is crossed with an ×. Below, a platform carries a dot with ripples spreading from it. A long arrow loops from the platform back to the door.",
  ["S270", "S054", "S208"],
  "One glyph holds four things the project keeps separate elsewhere: an entry, a branch not taken, a consequence that spreads, and a return to the entrance.",
  "The reading is an interpretation; nothing on the plate labels its parts. As a mark it is dense: it may not survive small sizes.",
  "Mark candidate"),
 (8, "08-six-relational-forces", 1536, 1024, "Six relational forces", "Mark sheet",
  "Six line figures labelled attraction / repulsion, concealment / revelation, anticipation / interruption, pursuit / escape, repetition / deviation, knowledge / ignorance. Thirty smaller unlabelled variations. Four composite figures. Header: “Six relational forces · Relations between relations”. Some header lettering is malformed (“PO-EN-IAL”), an artefact of image generation.",
  ["S264", "S221", "S224", "S152"],
  "What passes between a film and a game is a relation, not an object. A chase survives translation; the thing chasing may not.",
  "The Contaminant audit reported 70 of 86 levels playing substantially the same game. Six named forces are only worth having if they yield six distinguishable mechanics. Test: build one small mechanic per force and ask whether players can tell them apart without labels.",
  "Vocabulary · untested"),
 (9, "09-equivalence-in-difference", 1536, 1024, "Equivalence in difference", "Poster",
  "A cloud texture on the left, a block pattern on the right. Three lines leave the cloud, cross one another through a zone marked TRANSLATION, and arrive at the blocks. Top right: intralingual, interlingual, intersemiotic, operative, bracketed together and pointing to “another way to world”. Quotation: “Equivalence in difference is the cardinal problem of language” — Roman Jakobson, On Linguistic Aspects of Translation, 1959.",
  ["S234", "S229", "S258", "S055"],
  "Translation is drawn as lines that cross: what arrives is in a different order from what left. The interest is in the crossing.",
  "Tension with the argument: this plate lists “operative” as a fourth kind beside Jakobson’s three. The argument says it is not necessarily a fourth exclusive category, because signs already act. Where they disagree the text governs and the question mark stays.",
  "Lineage · overstated on the plate"),
 (10, "10-mark-passage", 1536, 1024, "Mark: passage", "Mark",
  "A solid line and a dashed line approach from the left, cross inside three nested arches, and leave on the right having exchanged places: the solid line exits dashed and the dashed line exits solid.",
  ["S219", "S090"],
  "Passing through an apparatus exchanges the actual and the potential. What was only possible on the way in is what happens on the way out, and the reverse.",
  "The cleanest single mark in the set. It says “operative translation” without a word, and it holds at small sizes.",
  "Mark · strongest candidate"),
 (11, "11-between-the-lines", 1086, 1448, "Between the lines", "Poster",
  "A single horizontal rule parts in the middle of the page and opens like a fold. Inside the opening is a small room with a lit doorway. Text: “New worlds are born between the lines” — George Steiner, After Babel.",
  ["S219", "S099", "S061"],
  "A line of text has an inside. Alternity is not somewhere else; it is what a statement makes room for.",
  "The quotation is carried by the plate and has not been checked here against the primary text.",
  "Lineage · quotation unverified"),
 (12, "12-interpretation-change", 1086, 1448, "Interpretation → change", "Poster",
  "A regular grid bends around a card carrying a quotation, then turns into a checkerboard and finally into solid black steps. Text: “The philosophers have only interpreted the world, in various ways; the point is to change it.” — Karl Marx, Theses on Feuerbach, XI, 1845. A footer arrow runs from INTERPRETATION to CHANGE.",
  ["S244", "S239", "S203"],
  "A description, held in place, deforms the grid it sits in. The surface that was a diagram becomes something you could stand on.",
  "Tension with plates 3, 4 and 5: the footer draws a one-way arrow, while the loops put interpretation inside the cycle of change. The image agrees with the loops better than its own footer does.",
  "Lineage"),
 (13, "13-world-writes-back", 1536, 1024, "A world that writes back", "Collage",
  "An open handwritten book, heavily corrected in red and green. A landscape rises out of its pages: a tree, a path with walking figures, shelters hung with cloth, a river drawn as a map. Text: “The world actually writes itself with the many-leveled, unfixable intricacy and openness of a work of literature.” and “Write a world that writes back.” The first sentence is unattributed on the plate.",
  ["S243", "S272", "S115", "S250"],
  "A world worth making is one that resists and corrects its maker. The red ink in the book goes both ways.",
  "The quoted sentence is associated with Spivak’s In Other Worlds, which the argument names as an earlier use of the title; it should be attributed and checked against the primary text. This is the only painterly plate and the only one that depicts people in a recognisable kind of place. The argument asks whose possibilities are expanded and who can refuse the rules; the plate should not stand in for anyone’s actual world.",
  "Ethic · attribution needed"),
 (14, "14-words-worlds", 1199, 1312, "In other words / in other worlds", "Poster",
  "The two phrases side by side. The L of WORLDS is red and drops below the line, where it opens onto four panels: ROOM, STAGE, SCREEN, PLAYABLE RULE-SPACE. Banner: “Make the metaphor somewhere to live.”",
  ["S225", "S056", "S222", "S203"],
  "One added letter is the whole argument: the difference between saying it again and giving it somewhere to happen.",
  "The four panels read left to right like a progression ending in the playable. The notebook denies that ranking. Plate 6 draws the same idea as parallel branches, and the worldtext follows plate 6.",
  "Argument · adopted with a correction"),
 (15, "15-operative-translation", 1199, 1312, "Operative translation", "Poster · /03",
  "A sequence: DESCRIPTION “The rain has stopped.” → INTRALINGUAL “The storm is over.” → INTERLINGUAL “Ha dejado de llover.” → INTERSEMIOTIC, a film frame of a wet road → OPERATIVE “Water stops falling. The ground remains wet. Footprints persist. Someone can now cross the flooded road.” Below, a film of the road beside a cutaway concrete house labelled A MEMORY HOUSE (EXECUTABLE): 01 Construct rooms as memories. 02 Remove a doorway when a memory becomes inaccessible. 03 Attempt to recover the missing rooms. Then: “Not another world. Another way to world. Reality has a subjunctive.” Four quotations, from Steiner, Goethe, Jakobson and Marx.",
  ["S234", "S272", "S260", "S062", "S073"],
  "The operative version is the only one in the row that says what persists and what someone can now do. That is the difference being claimed.",
  "This plate is a specification for two of the argument’s proofs, the rain and the memory house. Both are proposed constructions, not completed demonstrations. It is the plate most worth building.",
  "Specification · rain built as a toy (Experiment 002) · memory house not built"),
 (16, "16-vol02-fiction-fact", 1440, 790, "Vol. 02 / 01 · Fiction / Fact", "Mark sheet · marks 49–56",
  "Eight marks in black and red: The Mold, The Impression, Factum, The Useful Fiction, The Performative, The Cast-Off, Word / Deed, The Consequence. Each has a one-line gloss, for example “The cavity and its cast are different objects.” Heading: “A form is shaped. A deed leaves a world changed.”",
  ["S268", "S092", "S270"],
  "Fiction and fact share a root in making. A fiction is a mould; a fact is what the mould leaves behind.",
  "The glosses here are operational: each says what changes. This family pairs each form with a verb and an observable change.",
  "Mark family"),
 (17, "17-vol02-verse-version", 1440, 790, "Vol. 02 / 03 · Verse / Version", "Mark sheet · marks 65–72",
  "Eight marks in black and violet: The Plough, The Stanza, Version, The New Verse, Boustrophedon, The Room Within, Refrain, The Pivot. Heading: “Turning a line is a way of making a world.”",
  ["S096", "S064", "S273"],
  "Verse and version both come from turning. To turn a line is to produce another version, and a stanza is literally a room.",
  "Stanza appears on plate 2 as well, glossed there as “A figure becomes a place” and here as “A poem becomes a room”. Same mark, two glosses; keep both until one is tested.",
  "Mark family"),
 (18, "18-vol02-alternity", 1440, 790, "Vol. 02 / 02 · Alternity", "Mark sheet · marks 57–64",
  "Eight marks in black and blue: As If, The Subjunctive Mood, Alternity, The Conditional, Otherwise, The Not-Yet, Different Gravity, A Changed Rule. Heading: “The indicative is only one possible arrangement.”",
  ["S217", "S091", "S054"],
  "What is the case is one arrangement among those that could be. A world model is a way of holding the others open.",
  "“Different Gravity” and “A Changed Rule” are the two that describe an intervention you could actually run; they connect this family to the counterfactual benches in the archive.",
  "Mark family"),
 (19, "19-vol02-in-play", 1440, 790, "Vol. 02 / 05 · In Play / Situation", "Mark sheet · marks 81–88",
  "Eight marks in black and orange: In-Play, Spoil-Sport, The Screen Is a Court, A Situation, Change the Die, The Playground Moves, Liminal Interval, The Guest Rule. Heading: “A temporary arrangement changes what can happen.”",
  ["S222", "S224", "S017"],
  "Play is a temporary order inside the ordinary one. Its rules can be moved by the players, and by whoever arrives.",
  "“Spoil-Sport” and “The Guest Rule” name the two figures the argument cares about: the one who refuses the rules and the one who brings different ones.",
  "Mark family"),
 (20, "20-vol02-overview", 1920, 1520, "Vol. 02 / marks 49–96", "Overview sheet",
  "Forty-eight marks numbered 49 to 96 in six rows of eight, each row a family with its own colour: 01 Fiction / Fact, 02 Alternity, 03 Verse / Version, 04 Carry Across, 05 In Play / Situation, 06 World / Worlding. Footer: “A sign that changes its world.”",
  ["S274", "S231", "S120"],
  "Six families are six things one can do with a description: make it, vary it, turn it, carry it, play it, world it.",
  "The expanded visual field atlas supplies the detailed sheets for families 04 and 06. Marks 1 to 48 (Vol. 01) remain unlocated. The six families organise the worldtext; they are an editorial structure, not a finding.",
  "Structure · adopted for the worldtext"),
]
PBY = {p[0]: p for p in PLATES}

CSS = """*{box-sizing:border-box}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%;text-size-adjust:100%;scroll-padding-top:64px}
:root{--paper:#f5f2ea;--ink:#181815;--dim:#5d5d55;--line:#cfcabb;--card:#fbf9f3;--c:#181815;--mono:ui-monospace,SFMono-Regular,Consolas,monospace;--serif:Georgia,'Times New Roman',serif}
body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.55 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif}
a{color:inherit;text-underline-offset:.18em}a:focus-visible,summary:focus-visible{outline:3px solid var(--c);outline-offset:3px}
img{display:block;max-width:100%;height:auto}
.wrap{max-width:1080px;margin:auto;padding:0 clamp(16px,4vw,44px)}
.top{position:sticky;top:0;z-index:10;background:var(--ink);color:var(--paper)}
.top .wrap{display:flex;align-items:center;gap:4px;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch}
.top .wrap::-webkit-scrollbar{display:none}
.top a{flex:none;display:inline-flex;align-items:center;min-height:48px;padding:0 10px;font:700 12px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;text-decoration:none;white-space:nowrap}
.top a.brand{padding-left:0;letter-spacing:.16em}.top a i{font-style:normal;display:inline-block;width:9px;height:9px;margin-right:7px;background:var(--k)}
h1,h2,h3,p,figure,ul,ol{margin:0}
.display{font-weight:900;letter-spacing:-.055em;line-height:.86;text-transform:uppercase}
h1.display{font-size:clamp(58px,10.4vw,126px);margin:.28em 0 .22em}
h1 .l{color:#22c41a}
.say{font:italic clamp(23px,5.4vw,36px)/1.22 var(--serif);max-width:24ch}
.lede{font-size:clamp(17px,2.3vw,20px);max-width:58ch;margin-top:18px}
.kick{font:700 12px/1.4 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--dim)}
.btns{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px}
.btn{display:inline-flex;align-items:center;justify-content:space-between;gap:14px;min-height:50px;padding:12px 18px;border:2px solid var(--ink);font-weight:700;font-size:15px;text-decoration:none}
.btn.solid{background:var(--ink);color:var(--paper)}
.hero{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,.86fr);gap:clamp(20px,4vw,48px);align-items:center;padding:8px 0 44px}
section.ch{border-top:4px solid var(--ink);padding:26px 0 54px}
.ch-head{display:grid;grid-template-columns:auto 1fr;gap:6px 18px;align-items:end;margin-bottom:26px}
.ch-num{font:900 clamp(54px,13vw,116px)/.8 system-ui,sans-serif;letter-spacing:-.06em;color:var(--c)}
.ch h2.display{font-size:clamp(34px,8.2vw,76px)}
.ch-tag{grid-column:1/-1;font:italic clamp(20px,4.2vw,28px)/1.25 var(--serif);color:var(--c);margin-top:10px}
.cols{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(22px,4vw,48px);align-items:start}
.prose p{margin-bottom:1em;max-width:62ch}.prose p:last-child{margin-bottom:0}
.prose strong{font-weight:750}
.pull{font:italic clamp(22px,4.6vw,31px)/1.25 var(--serif);border-left:5px solid var(--c);padding:4px 0 4px 16px;margin:6px 0 20px;max-width:26ch}
figure.plate{margin:0}figure.plate a{display:block;border:1px solid var(--ink);background:#fff}
figure.plate figcaption{display:flex;justify-content:space-between;gap:12px;font:12px/1.4 var(--mono);letter-spacing:.04em;color:var(--dim);padding-top:7px}
figure.plate figcaption a{display:inline;border:0;background:none;color:var(--ink);white-space:nowrap}
.stack{display:grid;gap:22px}
.marks{display:flex;flex-wrap:wrap;gap:6px;margin-top:22px;padding:0;list-style:none}
.marks li{font:700 11.5px/1 var(--mono);letter-spacing:.06em;text-transform:uppercase;padding:8px 9px;border:1px solid var(--c);color:var(--c)}
.marks li b{color:var(--ink);font-weight:700;margin-right:6px}
.steps{list-style:none;padding:0;display:grid;gap:0;border-top:1px solid var(--ink);margin:4px 0 20px}
.steps li{display:grid;grid-template-columns:8.6em 1fr;gap:12px;padding:11px 0;border-bottom:1px solid var(--line);align-items:baseline}
.steps li span{font:700 11.5px/1.3 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--dim)}
.steps li q{quotes:none;font:italic 19px/1.3 var(--serif)}
.steps li.op{border-bottom:0;background:var(--c);color:#fff;padding:13px 12px;margin:0 -12px}.steps li.op span{color:#fff}
.dia{border:1px solid var(--ink);background:var(--card);padding:14px}
.dia svg{display:block;width:100%;height:auto;font-family:system-ui,sans-serif}
.dia p{font-size:14px;color:var(--dim);margin-top:10px}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.card{display:flex;flex-direction:column;gap:8px;min-height:138px;padding:16px;border:1px solid var(--ink);background:var(--card);text-decoration:none}
.card:hover{box-shadow:4px 4px 0 var(--c)}
.card h3{font-size:19px;line-height:1.15;letter-spacing:-.01em}.card p{font-size:14.5px;color:#4b4b44}
.card .go{margin-top:auto;font:700 12px var(--mono);letter-spacing:.08em;color:var(--c)}
.tag{font:700 11.5px/1.4 var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--c)}
h3.sub{font:900 clamp(24px,5vw,34px)/1 system-ui,sans-serif;letter-spacing:-.035em;text-transform:uppercase;margin:38px 0 16px}
.lines{border-top:1px solid var(--ink)}
.lines a{display:flex;justify-content:space-between;align-items:center;gap:14px;min-height:54px;padding:10px 0;border-bottom:1px solid var(--line);text-decoration:none;font-weight:700}
.lines a span{font:12px var(--mono);font-weight:400;color:var(--dim);text-align:right}
.note{border-left:5px solid var(--ink);background:#e9e4d6;padding:14px 16px;font-size:15px;margin-top:26px}
.strip{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}
.strip a{display:block;border:1px solid var(--ink);background:#fff;aspect-ratio:1;overflow:hidden}.strip img{width:100%;height:100%;object-fit:cover}
.end{background:var(--ink);color:var(--paper);padding:38px 0 30px;margin-top:10px}
.end .say{max-width:none}.end p+p{margin-top:8px}.end small{display:block;margin-top:26px;font:12px/1.6 var(--mono);color:#b9b6aa}
.end small a{display:inline-block;padding:10px 0}
@media(max-width:760px){body{font-size:16.5px}h1.display{font-size:clamp(54px,17.5vw,130px)}.hero,.cols{grid-template-columns:1fr}.hero{padding-bottom:34px}.grid{grid-template-columns:1fr}.card{min-height:0}
.btns .btn{width:100%}.steps li{grid-template-columns:1fr;gap:3px}.strip{grid-template-columns:repeat(4,minmax(0,1fr))}section.ch{padding:22px 0 42px}
.lines a{flex-direction:column;align-items:flex-start;gap:2px}.lines a span{text-align:left}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
@media print{.top{display:none}}
"""

HEAD = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#181815"><meta name="color-scheme" content="light">
<meta name="description" content="%(desc)s">
<meta property="og:title" content="%(title)s"><meta property="og:description" content="%(desc)s"><meta property="og:image" content="https://hartswf0.github.io/in-other-worlds/assets/plates/06-word-with-time.webp">
<link rel="icon" href="%(up)sfavicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="%(up)sapple-touch-icon.png"><link rel="manifest" href="%(up)ssite.webmanifest">
<title>%(title)s</title><style>%(css)s</style></head><body id="top">"""


def plate(n, up="", sizes="(max-width:760px) 100vw, 520px", eager=False):
    _, f, w, h, title, kind, *_ = PBY[n]
    return ('<figure class="plate"><a href="%sassets/plates/%s.webp" aria-label="Open plate %d full size">'
            '<img src="%sassets/plates/%s-800.webp" srcset="%sassets/plates/%s-800.webp 800w, %sassets/plates/%s.webp %dw" sizes="%s" width="%d" height="%d" alt="%s"%s></a>'
            '<figcaption><span>Plate %02d · %s</span><a href="%satlas/index.html#p%02d">Reading →</a></figcaption></figure>') % (
        up, f, n, up, f, up, f, up, f, w, sizes, w, h, e(title + ". " + PBY[n][6]), "" if eager else ' loading="lazy" decoding="async"', n, e(title), up, n)


def marks(num, start):
    return '<ul class="marks" aria-label="Marks in this family">' + "".join(
        "<li><b>%d</b>%s</li>" % (start + i, e(m)) for i, m in enumerate(MARKS[num].split("|"))) + "</ul>"


def chapter(i, body):
    num, title, col, tag, slug = FAM[i]
    return ('<section class="ch" id="%s" style="--c:%s"><div class="wrap"><div class="ch-head"><div class="ch-num" aria-hidden="true">%s</div>'
            '<h2 class="display">%s</h2><p class="ch-tag">%s</p></div>%s%s</div></section>') % (slug, col, num, e(title), e(tag), body, marks(num, 49 + 8 * i))


LOOP_SVG = """<svg viewBox="0 0 340 340" role="img" aria-label="A cycle of six verbs: describe, imagine, interpret, construct, enact, observe, returning to describe. A dashed return from observe to describe is labelled new descriptions from what we find.">
<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 10 5 0 10z" fill="#181815"/></marker>
<marker id="ac" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 10 5 0 10z" fill="#7a54a6"/></marker></defs>
<circle cx="170" cy="170" r="112" fill="none" stroke="#181815" stroke-width="1.5"/>
<g fill="none" stroke="#181815" stroke-width="1.5" marker-end="url(#ah)"><path d="M216 68l18 10"/><path d="M282 150v20"/><path d="M236 261l-18 10"/><path d="M124 272l-18-10"/><path d="M58 190v-20"/><path d="M104 79l18-10"/></g>
<path d="M82 128C96 92 124 82 150 86" fill="none" stroke="#7a54a6" stroke-width="2" stroke-dasharray="5 4" marker-end="url(#ac)"/>
<g font-weight="800" font-size="15" text-anchor="middle"><g fill="#fbf9f3" stroke="#181815" stroke-width="1.5"><rect x="123" y="42" width="94" height="32"/><rect x="220" y="98" width="94" height="32"/><rect x="220" y="210" width="94" height="32"/><rect x="123" y="266" width="94" height="32"/><rect x="26" y="210" width="94" height="32"/><rect x="26" y="98" width="94" height="32"/></g>
<g fill="#181815"><text x="170" y="63">describe</text><text x="267" y="119">imagine</text><text x="267" y="231">interpret</text><text x="170" y="287">construct</text><text x="73" y="231">enact</text><text x="73" y="119">observe</text></g></g>
<g text-anchor="middle" fill="#181815"><text x="170" y="160" font-size="13" font-weight="800">What can follow?</text><text x="170" y="180" font-size="13" font-weight="800">What can be</text><text x="170" y="197" font-size="13" font-weight="800">otherwise?</text></g>
</svg>"""

LADDER_SVG = """<svg viewBox="0 0 340 420" role="img" aria-label="Five levels from top to bottom: description, construction, experience, discovery, reinvention. A dashed return runs from discovery back to construction, labelled revise the world. A solid return runs from reinvention back to description, labelled revise the apparatus.">
<defs><marker id="b1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 10 5 0 10z" fill="#181815"/></marker>
<marker id="b2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0 10 5 0 10z" fill="#7a54a6"/></marker></defs>
<g fill="#fbf9f3" stroke="#181815" stroke-width="1.5"><rect x="8" y="8" width="230" height="58"/><rect x="8" y="94" width="230" height="58"/><rect x="8" y="180" width="230" height="58"/><rect x="8" y="266" width="230" height="58"/></g>
<rect x="8" y="352" width="230" height="58" fill="#7a54a6" stroke="#181815" stroke-width="1.5"/>
<g stroke="#181815" stroke-width="1.5" marker-end="url(#b1)"><path d="M123 66v26"/><path d="M123 152v26"/><path d="M123 238v26"/><path d="M123 324v26"/></g>
<g text-anchor="middle"><g font-weight="800" font-size="14" letter-spacing="1.6" fill="#181815"><text x="123" y="32">DESCRIPTION</text><text x="123" y="118">CONSTRUCTION</text><text x="123" y="204">EXPERIENCE</text><text x="123" y="290">DISCOVERY</text></g>
<text x="123" y="376" font-weight="800" font-size="14" letter-spacing="1.6" fill="#fff">REINVENTION</text>
<g font-size="13.5" fill="#181815"><text x="123" y="52">What might happen?</text><text x="123" y="138">What can happen?</text><text x="123" y="224">What does happen?</text><text x="123" y="310">What did we not anticipate?</text></g>
<text x="123" y="396" font-size="13.5" fill="#fff">What else can now happen?</text></g>
<path d="M238 295h28V123h-24" fill="none" stroke="#7a54a6" stroke-width="2" stroke-dasharray="5 4" marker-end="url(#b2)"/>
<path d="M238 381h74V37h-70" fill="none" stroke="#7a54a6" stroke-width="2.5" marker-end="url(#b2)"/>
<g font-size="11" font-weight="800" letter-spacing="1" fill="#7a54a6"><text transform="translate(282 209) rotate(-90)" text-anchor="middle">REVISE THE WORLD</text><text transform="translate(328 209) rotate(-90)" text-anchor="middle">REVISE THE APPARATUS</text></g>
</svg>"""


def index():
    nav = '<a class="brand" href="#top">IOW</a>' + "".join(
        '<a href="#%s" style="--k:%s"><i></i>%s</a>' % (s, c, n) for n, t, c, tg, s in FAM) + \
        '<a href="#archive">Archive</a><a href="presentation/index.html">Deck</a><a href="atlas/index.html">Plates</a><a href="field-atlas/index.html">Visual field atlas</a><a href="design/language/catalog.html">Marks &amp; SCIONs</a><a href="#everything">Everything</a>'
    out = [HEAD % {"up": "", "css": CSS, "title": "In Other Worlds — A workshop of potential media",
                   "desc": "A world is a word with time in it. A worldtext in six families, twenty plates read through SCION 000, and an archive of 274 sites."}]
    out.append('<nav class="top" aria-label="Chapters"><div class="wrap">%s</div></nav>' % nav)
    out.append('''<header class="wrap"><div class="hero"><div><p class="kick" style="margin-top:26px">A workshop of potential media · worldtext, edition 2026.12</p>
<h1 class="display">In other<br>wor<span class="l">l</span>ds</h1>
<p class="say">A world is a word with <em>time</em> in it.</p>
<p class="lede">Videos make games. Games make videos. Worlds make worlds. We make worlds to discover what we could not imagine, and we make the means of making otherwise.</p>
<div class="btns"><a class="btn solid" href="#fiction-fact">Read the worldtext <span>↓</span></a><a class="btn" href="presentation/index.html">The presentation <span>→</span></a><a class="btn" href="atlas/index.html">Twenty plates, read <span>→</span></a><a class="btn" href="field-atlas/index.html">Visual field atlas · 100 images <span>→</span></a><a class="btn" href="library/crate.html">Dig the archive <span>→</span></a></div></div>
%s</div></header><main>''' % plate(6, sizes="(max-width:760px) 100vw, 460px", eager=True))

    out.append(chapter(0, '''<div class="cols"><div class="prose"><p class="pull">In other words, the same thing. In other worlds, not quite.</p>
<p><em>In other words</em> marks a reformulation: the thing said again. <em>In other worlds</em> proposes different conditions under which a statement has consequences. One added letter is the whole argument.</p>
<p>A word names a door. A picture gives it a surface. A film opens it. A game gives someone a reason to shut it. Each of these is a making, and each leaves something behind: a fiction is a mould, and a fact is what the mould leaves.</p>
<p>The plate draws four places a metaphor can live: a room, a stage, a screen, a playable rule-space. It reads left to right, as if the last were the goal. It is not. <strong>None of these capacities is superior.</strong> They are branches, as on the opening poster, and the work is to find what each one can establish that the others cannot.</p>
<p><a href="theory/manifesto.html">Read the manifesto →</a> · <a href="theory/argument.html">The argument →</a></p></div>
<div class="stack">%s%s</div></div>''' % (plate(14), plate(16))))

    out.append(chapter(1, '''<div class="cols"><div class="stack">%s%s</div><div class="prose"><p class="pull">Reality has a subjunctive.</p>
<p>What is the case is one arrangement among those that could be. A line of text has an inside, and a description always makes room for more than it states. That room is alternity: the as-if, the not-yet, the otherwise.</p>
<p>The archive holds many ways of keeping the alternatives open: forking narratives, combinatorial poems, counterfactual benchmarks, world models that can be asked what would have happened. The smallest mark in the set says it without a word. Two lines enter an arch, one actual and one only possible. They leave having exchanged places.</p>
<p>A represented possibility is not a demonstrated capacity. A proposed capacity, an implemented one and an enacted event each need different evidence, and this project keeps them apart.</p>
<p><a href="theory/notebook.html">Four competing explanations of what a world is →</a></p></div></div>
<div style="margin-top:22px">%s</div>''' % (plate(11), plate(10), plate(18, sizes="(max-width:760px) 100vw, 1000px"))))

    out.append(chapter(2, '''<div class="cols"><div class="prose"><p class="pull">The result changes the means.</p>
<p>Verse and version both come from turning. The method here is a turn that comes back different: describe, imagine, interpret, construct, enact, observe, and then describe again from what was found. The return path carries discoveries, not corrections.</p>
<p>There are two returns and they must not be confused. A discovery can <strong>revise the world</strong> that was built. A discovery about building can <strong>revise the apparatus</strong>, the way worlds get built at all. Only the second is what this project means by making the means of making otherwise.</p>
<p>The loop is a research proposition. It becomes meaningful when a discovery changes the next operation or establishes a new instrument, and the full recursive loop has not been run against a control.</p>
<div class="dia">%s<p>The cycle, redrawn from plates 3 and 4. The dashed line is the return: new descriptions, from what we find.</p></div></div>
<div class="stack">%s<div class="dia">%s<p>Two feedback processes, redrawn from plate 5.</p></div></div></div>
<div style="margin-top:22px">%s</div>''' % (LOOP_SVG, plate(3), LADDER_SVG, plate(17, sizes="(max-width:760px) 100vw, 1000px"))))

    out.append(chapter(3, '''<div class="cols"><div class="prose"><p class="pull">Not another world. Another way to world.</p>
<p>To translate is to carry across. Jakobson named three kinds: rewording within a language, translation between languages, transmutation between sign systems. This project asks about a passage that changes what the thing can <em>do</em>.</p>
<ol class="steps"><li><span>Description</span><q>The rain has stopped.</q></li><li><span>Intralingual</span><q>The storm is over.</q></li><li><span>Interlingual</span><q>Ha dejado de llover.</q></li><li><span>Intersemiotic</span><q>A film of a wet road.</q></li>
<li class="op"><span>Operative ?</span><q>Water stops falling. The ground remains wet. Footprints persist. Someone can now cross the flooded road.</q></li></ol>
<p>The last version is the only one that says what persists and what someone can now do. The question mark stays: operative translation is a provisional concept, and it may not be a fourth kind beside the other three, because signs already act.</p>
<p>What crosses arrives in a different order. Something is lost, something untranslated remains, and sometimes there is a surplus: an affordance nobody put in. That surplus is a proposal, not an event that happened in the source.</p></div>
<div class="stack">%s%s</div></div>''' % (plate(15), plate(9))))

    out.append(chapter(4, '''<div class="cols"><div class="stack">%s%s</div><div class="prose"><p class="pull">Same film. Different worlds.</p>
<p>Play is a temporary order inside the ordinary one. Its test is intervention: three door mechanisms can produce exactly the same film, and only acting on them shows they are different worlds.</p>
<p>What passes between a film and a game is a relation, not an object: attraction and repulsion, concealment and revelation, anticipation and interruption, pursuit and escape, repetition and deviation, knowledge and ignorance. Six forces are only worth naming if they yield six games a player can tell apart. That has not been shown.</p>
<p>The spoil-sport who refuses the rules and the guest who brings different ones are part of the situation, not failures of it.</p></div></div>
<h3 class="sub" id="experiments">Make the theory happen</h3><div class="grid">
<a class="card" href="experiments/operative-equivalence.html"><span class="tag">Experiment 001 · runs here</span><h3>Same film. Different worlds.</h3><p>Three mechanisms, one appearance. Intervene to tell them apart.</p><span class="go">PLAY →</span></a>
<a class="card" href="experiments/rain.html"><span class="tag">Experiment 002 · runs here</span><h3>The rain has stopped.</h3><p>Five versions of one sentence. Let it rain again and see which can answer.</p><span class="go">PLAY →</span></a>
<a class="card" href="experiments/crossed-out-branch.html"><span class="tag">Experiment 003 · runs here</span><h3>The crossed-out branch.</h3><p>Switch one deed. See what is kept, what is invalidated and why.</p><span class="go">PLAY →</span></a>
<a class="card" href="experiments/crossing-rule.html"><span class="tag">Experiment 004 · runs here</span><h3>The crossing rule.</h3><p>Two rewrite rules. Every arrangement of arches reduces to one or none.</p><span class="go">PLAY →</span></a>
<a class="card" href="experiments/forking-histories.html"><span class="tag">Experiment 005 · runs here</span><h3>Six histories.</h3><p>Six branches with written commitments. Which can both be true?</p><span class="go">PLAY →</span></a>
<a class="card" href="experiments/open-the-line.html"><span class="tag">Experiment 006 · runs here</span><h3>Open the line.</h3><p>One parameter opens a line into a room. Find the door.</p><span class="go">PLAY →</span></a>
<a class="card" href="experiments/cloud-and-blocks.html"><span class="tag">Experiment 007 · runs here</span><h3>Cloud and blocks.</h3><p>Two coupled media. Remove one and see if the other notices.</p><span class="go">PLAY →</span></a>
<a class="card" href="experiments/two-arrows.html"><span class="tag">Experiment 008 · runs here</span><h3>Two arrows.</h3><p>Lock what would count against the claim, then run the sealed cases.</p><span class="go">PLAY →</span></a>
<a class="card" href="experiments/eight-deeds.html"><span class="tag">Experiment 009 · runs here</span><h3>Eight deeds.</h3><p>Eight marks as deeds with conditions. Inadmissible ones are refused.</p><span class="go">PLAY →</span></a>
<a class="card" href="experiments/six-forces.html"><span class="tag">Experiment 010 · runs here</span><h3>Six forces.</h3><p>Six named forces as grey boxes. Which collapse when played?</p><span class="go">PLAY →</span></a>
<a class="card" href="experiments/land-decides.html"><span class="tag">Experiment 011 · runs here</span><h3>The land decides.</h3><p>Sentences propose changes. The land accepts or refuses, with exact undo.</p><span class="go">PLAY →</span></a>
<a class="card" href="experiments/speech-acts.html"><span class="tag">Experiment 012 · runs here</span><h3>Four ways to say it.</h3><p>Report, propose, command, suppose: four contracts over one room.</p><span class="go">PLAY →</span></a>
<a class="card" href="experiments/three-versions.html"><span class="tag">Experiment 013 · runs here</span><h3>Three versions.</h3><p>Division, composition, deletion. What each version keeps and is good for.</p><span class="go">PLAY →</span></a>
<a class="card" href="works/contaminant-presentation.html"><span class="tag">Talk · 29 slides</span><h3>Contaminant Jelly</h3><p>86 levels, 70 of them the same game. Swipe through the deck.</p><span class="go">OPEN →</span></a>
<a class="card" href="https://hartswf0.github.io/contaminant-jelly/"><span class="tag">World</span><h3>Contaminant</h3><p>Cinematic signs become playable encounters.</p><span class="go">OPEN ↗</span></a>
<a class="card" href="https://hartswf0.github.io/bolas/paeleo/abominable-house/"><span class="tag">World</span><h3>Abominable House</h3><p>Combinatorial film, deeds and situated knowledge.</p><span class="go">OPEN ↗</span></a>
<a class="card" href="https://hartswf0.github.io/terrarium/"><span class="tag">World</span><h3>Terrarium</h3><p>Words acquire spatial consequences.</p><span class="go">OPEN ↗</span></a>
<a class="card" href="https://hartswf0.github.io/make-photo/"><span class="tag">World</span><h3>Donkey Water</h3><p>Procedural worlds and cinematic performance.</p><span class="go">OPEN ↗</span></a>
<a class="card" href="https://hartswf0.github.io/bolas/paeleo/scion/oulipo/screening/"><span class="tag">Workshop</span><h3>Oulipo Screening Room</h3><p>Formal constraints become cinematic instruments.</p><span class="go">OPEN ↗</span></a>
<a class="card" href="https://github.com/lovisdotio/video-to-game"><span class="tag">Video → game</span><h3>Video-to-Game</h3><p>From a moving image to an executable interpretation.</p><span class="go">OPEN ↗</span></a>
<a class="card" href="https://github.com/AlayaLab/AnyGameRenderer"><span class="tag">Game → video</span><h3>AnyGameRenderer</h3><p>From gameplay to cinematic manifestation.</p><span class="go">OPEN ↗</span></a></div>
<div style="margin-top:22px">%s</div>''' % (plate(8), plate(7), plate(19, sizes="(max-width:760px) 100vw, 1000px"))))

    out.append(chapter(5, '''<div class="cols"><div class="prose"><p class="pull">Write a world that writes back.</p>
<p>A world worth making resists and corrects its maker. The world refuses. The world surprises. The world writes back. Surprise alone is not an ethic: whose possibilities are expanded, whose are restricted, and who can refuse or revise the rules must stay explicit.</p>
<p>To world is a verb. The philosophers interpreted the world; the point was to change it. Here interpretation is not left behind. It is one station in the turn, and what it finds goes back into the means.</p>
<p id="archive">The project’s instrument for this is an archive that can act: <strong>274 sites</strong> excavated as dossiers, read as analyses, and reconstituted as 274 proposed system instructions called SCIONs. <strong>SCION 000</strong> is the swarm of swarms: it composes those instruments into encounters and lets the results revise the theory that selected them.</p>
<p><a href="theory/SCION_000.html">Read SCION 000 →</a></p></div>
<div class="stack">%s%s</div></div>
<h3 class="sub">Enter the archive</h3><div class="grid">
<a class="card" href="library/crate.html"><span class="tag">Browse · 274 sites</span><h3>Crate Digger</h3><p>Search every site, read dossier and analysis together, keep notes.</p><span class="go">OPEN →</span></a>
<a class="card" href="library/excavations.html"><span class="tag">Evidence</span><h3>Prime Archaeologist</h3><p>Five-layer dossiers, sources and open questions.</p><span class="go">OPEN →</span></a>
<a class="card" href="library/analyses.html"><span class="tag">Interpretation</span><h3>Master Analyst</h3><p>Insights, contradictions and proposed inquiries.</p><span class="go">OPEN →</span></a>
<a class="card" href="guide/index.html"><span class="tag">Start here · 274 at a glance</span><h3>Field guide</h3><p>What each SCION does, in one line, with an icon, a family and an operation.</p><span class="go">OPEN →</span></a>
<a class="card" href="library/scion.html"><span class="tag">274 instruments</span><h3>SCION library</h3><p>Every site as a standalone system instruction.</p><span class="go">OPEN →</span></a>
<a class="card" href="theory/SCION_000.html"><span class="tag">000 · meta-apparatus</span><h3>SCION 000</h3><p>Compose local theories, test encounters, revise the apparatus.</p><span class="go">READ →</span></a>
<a class="card" href="language/amounts.html"><span class="tag">Start here</span><h3>What it amounts to</h3><p>One question, five kinds of part, six chains from a picture to something that runs, and a ledger of what is observed, measured, proposed and run.</p><span class="go">OPEN →</span></a>
<a class="card" href="disassembly/stage.html"><span class="tag">SAM 2.1 · loose pieces</span><h3>Stage</h3><p>Dense sheets cut by a segmentation model into pieces with clear ground. Put them back, pull them apart by layer, drag them, collect them.</p><span class="go">OPEN →</span></a>
<a class="card" href="disassembly/compose.html"><span class="tag">Five layers</span><h3>Compose</h3><p>Ground, texture, a view through a door or porthole or fly's eye, cut pieces and type: parts of different sheets made into something new.</p><span class="go">MAKE →</span></a>
<a class="card" href="language/openings.html"><span class="tag">Door · porthole · cell · frame</span><h3>Openings</h3><p>The recurring motifs as one family with definitions, code and real pieces found across all 100 images.</p><span class="go">READ →</span></a>
<a class="card" href="disassembly/symbols.html"><span class="tag">72 named icons · real pixels</span><h3>Symbols</h3><p>Forty workshop symbols and thirty-two glossy icons cut from their sheets, each broken into its atoms.</p><span class="go">OPEN →</span></a>
<a class="card" href="language/map.html"><span class="tag">CLIP · 100 images</span><h3>Map</h3><p>What an image-text model sees in the atlas, beside the hand tags: neighbours, clusters, agreements and misses.</p><span class="go">OPEN →</span></a>
<a class="card" href="disassembly/index.html"><span class="tag">Five sheets · 52 parts · 22 rebuilt</span><h3>Taken apart</h3><p>The big composite sheets cut into numbered parts, named as components, rebuilt in code and put back together as pages.</p><span class="go">OPEN →</span></a>
<a class="card" href="film/index.html"><span class="tag">Six marks · eight endings</span><h3>It rains. The roof leaks.</h3><p>A short playable film built from the marks and shapes, passing through all five worlds.</p><span class="go">PLAY →</span></a>
<a class="card" href="language/table.html"><span class="tag">13 shapes · 8 operators · 48 marks</span><h3>Periodic table</h3><p>Every defined mark with what to do, how to tell it is done, a blind reading and its nearest instruments.</p><span class="go">OPEN →</span></a>
<a class="card" href="design/language/catalog.html"><span class="tag">413 marks · 274 SCIONs</span><h3>Marks and SCIONs</h3><p>Inspect every symbol, find its source and see which procedures you can try.</p><span class="go">OPEN CATALOG →</span></a>
<a class="card" href="design/language/index.html"><span class="tag">100 studies · 413 traced marks</span><h3>The visual language</h3><p>Follow one circle from a leaking roof to a reversed world and the index of Tlön. Run each relation and assemble your own.</p><span class="go">OPEN →</span></a>
<a class="card" href="language/index.html"><span class="tag">79 marks · read blind · buildable</span><h3>Mark language</h3><p>The marks as a language: thirteen shapes, eight operators, what two blind readers made of each mark, and a bench for building new ones in code.</p><span class="go">OPEN →</span></a>
<a class="card" href="design/index.html"><span class="tag">Five worlds · 53 marks · 8 diagrams</span><h3>Design language</h3><p>The hundred images turned into rules and code: colours for five worlds, marks cut out to be repainted, diagrams that change world.</p><span class="go">OPEN →</span></a>
<a class="card" href="continuum/index.html"><span class="tag">100 images · one page</span><h3>Continuum</h3><p>Every image in one unframed scroll through five worlds, each rated and given one job.</p><span class="go">OPEN →</span></a>
<a class="card" href="atlas/index.html"><span class="tag">20 plates</span><h3>Plate atlas</h3><p>Every image, read through SCION 000: observed, proposed, in tension.</p><span class="go">OPEN →</span></a></div>
<h3 class="sub">The marks</h3><div class="cols"><div>%s</div><div>%s</div></div>
<div class="strip" style="margin-top:12px">%s</div>''' % (
        plate(13), plate(12), plate(20), plate(2),
        "".join('<a href="atlas/index.html#p%02d" aria-label="Plate %d: %s"><img src="assets/plates/%s-800.webp" alt="" loading="lazy" width="200" height="200"></a>' % (n, n, e(PBY[n][4]), PBY[n][1]) for n in (1, 4, 5, 16)))))

    out.append('''<section class="ch" id="everything"><div class="wrap"><div class="ch-head"><h2 class="display" style="grid-column:1/-1">Everything, in the browser</h2><p class="ch-tag">Nothing to download. Every reader and deck opens as a page.</p></div>
<div class="lines">
<a href="field-atlas/index.html">Visual field atlas · 100 source images <span>Presentation and index</span></a><a href="presentation/index.html">Presentation · twenty plates, twenty instruments <span>New · 22 slides</span></a><a href="atlas/index.html">Plate atlas · twenty images read through SCION 000 <span>New</span></a>
<a href="theory/manifesto.html">Manifesto <span>Theory</span></a><a href="theory/argument.html">Argument and outline <span>Theory</span></a><a href="theory/notebook.html">Theory notebook <span>Six notebooks</span></a><a href="theory/SCION_000.html">SCION 000 <span>System instruction</span></a>
<a href="library/crate.html">Complete research reader · all dossiers and analyses <span>274 sites · searchable</span></a>
<a href="library/excavations.html">Prime Archaeologist · final excavation <span>Pass 03</span></a>
<a href="library/analyses.html">Master Analyst · complete analysis <span>274 analyses</span></a>
<a href="language/amounts.html">What it amounts to <span>Start here</span></a><a href="film/two-worlds/index.html">Two worlds make a third · film from twenty references <span>96 s</span></a><a href="language/families.html">Families · 3,150 small units in 70 groups <span>CLIP per piece</span></a><a href="disassembly/stage.html">Stage · all 100 sheets as loose pieces <span>SAM 2.1</span></a><a href="disassembly/compose.html">Compose · five layers <span>Bench</span></a><a href="language/openings.html">Openings · door, porthole, cell <span>Motifs</span></a><a href="disassembly/symbols.html">Seventy-two symbols <span>Real pixels</span></a><a href="language/map.html">CLIP map <span>100 vectors</span></a><a href="disassembly/index.html">Taken apart · five sheets as components <span>52 parts</span></a><a href="film/index.html">It rains. The roof leaks. · a film in six marks <span>Eight endings</span></a><a href="language/table.html">Periodic table · 48 definitions <span>Linked to instruments</span></a><a href="design/language/index.html">Visual language · source studies, cut marks and assembly <span>Field manual</span></a><a href="language/index.html">Mark language · shapes, marks read blind, a bench to build with <span>Four pages</span></a><a href="design/index.html">Design language · five worlds, cut-out marks, diagrams in code <span>Draft 1</span></a><a href="continuum/index.html">Continuum · all 100 images, rated, in one scroll <span>One page</span></a>
<a href="guide/index.html">Field guide · what each of the 274 does <span>One line each</span></a>
<a href="library/scion.html">SCION · all 274 system instructions <span>Full text</span></a>
<a href="library/excavations-v2.html">Prime Archaeologist · pass 02 <span>Earlier edition</span></a>
<a href="library/excavations-v1.html">Prime Archaeologist · pass 01 <span>Earlier edition</span></a>
<a href="experiments/operative-equivalence.html">Experiment 001 · operative equivalence <span>Runs in the page</span></a>
<a href="experiments/rain.html">Experiment 002 · the rain has stopped <span>Runs in the page</span></a>
<a href="experiments/crossed-out-branch.html">Experiment 003 · the crossed-out branch <span>Runs in the page</span></a>
<a href="experiments/crossing-rule.html">Experiment 004 · the crossing rule <span>Runs in the page</span></a>
<a href="experiments/forking-histories.html">Experiment 005 · six histories <span>Runs in the page</span></a>
<a href="experiments/open-the-line.html">Experiment 006 · open the line <span>Runs in the page</span></a>
<a href="experiments/cloud-and-blocks.html">Experiment 007 · cloud and blocks <span>Runs in the page</span></a>
<a href="experiments/two-arrows.html">Experiment 008 · two arrows <span>Runs in the page</span></a>
<a href="experiments/eight-deeds.html">Experiment 009 · eight deeds <span>Runs in the page</span></a>
<a href="experiments/six-forces.html">Experiment 010 · six forces <span>Runs in the page</span></a>
<a href="experiments/land-decides.html">Experiment 011 · the land decides <span>Runs in the page</span></a>
<a href="experiments/speech-acts.html">Experiment 012 · four ways to say it <span>Runs in the page</span></a>
<a href="experiments/three-versions.html">Experiment 013 · three versions <span>Runs in the page</span></a>
<a href="works/contaminant-presentation.html">Contaminant conference deck <span>29 slides</span></a></div>
<p class="note"><strong>Evidence boundary.</strong> 273 preliminary source-checked dossiers and one unresolved identity (S252). The analyses are interpretations. The 274 SCIONs and SCION 000 are proposed architectures, not executed or validated swarms. The plates are generated images supplied by the author; quotations on them have not been checked against primary texts here. Word/world is poetic typography, not etymology. Check rights and sources before reuse.</p></div></section></main>
<footer class="end"><div class="wrap"><p class="say">In other words, the same thing.</p><p class="say">In other worlds, not quite.</p>
<small>IN OTHER WORLDS · a workshop of potential media · <a href="https://github.com/hartswf0/in-other-worlds">source repository</a> · <a href="#top">back to top ↑</a></small></div></footer></body></html>''')
    (ROOT / "index.html").write_text("\n".join(out), encoding="utf-8")


ATLAS_CSS = CSS + """
.intro{padding-top:26px;padding-bottom:30px}.intro h1.display{font-size:clamp(46px,12vw,110px);margin:.2em 0 .2em}
.method{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:22px}
.method div{border:1px solid var(--ink);background:var(--card);padding:14px;font-size:15px}.method b{display:block;font:700 12px var(--mono);letter-spacing:.12em;text-transform:uppercase;margin-bottom:6px}
.toc{display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:6px;margin-top:22px}
.toc a{display:block;position:relative;border:1px solid var(--ink);aspect-ratio:1;overflow:hidden;background:#fff}.toc img{width:100%;height:100%;object-fit:cover}
.toc span{position:absolute;left:0;bottom:0;background:var(--ink);color:var(--paper);font:700 11px var(--mono);padding:3px 5px}
article.pl{border-top:4px solid var(--ink);padding:22px 0 44px;display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:clamp(20px,4vw,44px);align-items:start}
article.pl header{grid-column:1/-1;display:flex;align-items:baseline;gap:14px;flex-wrap:wrap}
article.pl .n{font:900 clamp(40px,9vw,72px)/.8 system-ui,sans-serif;letter-spacing:-.05em}
article.pl h2{font:900 clamp(24px,5.4vw,38px)/1 system-ui,sans-serif;letter-spacing:-.035em;text-transform:uppercase}
article.pl .img a{display:block;border:1px solid var(--ink);background:#fff}
article.pl .img small a{display:inline;border:0;background:none}article.pl .img img{max-height:150vh;width:auto;margin:auto}article.pl .img small{display:block;font:12px var(--mono);color:var(--dim);margin-top:7px}
dl{margin:0}dt{font:700 11.5px/1.4 var(--mono);letter-spacing:.13em;text-transform:uppercase;color:var(--dim);margin-top:16px}dt:first-child{margin-top:0}
dd{margin:5px 0 0}dd.prop{font:italic 20px/1.32 var(--serif)}
.inst{display:flex;flex-wrap:wrap;gap:6px;list-style:none;padding:0;margin:0}
.inst a{display:block;border:1px solid var(--ink);padding:8px 10px;text-decoration:none;font-size:13.5px;line-height:1.25;background:var(--card);min-height:44px}
.inst b{font:700 11.5px var(--mono);letter-spacing:.06em;display:block}
.status{display:inline-block;font:700 11.5px var(--mono);letter-spacing:.08em;text-transform:uppercase;background:var(--ink);color:var(--paper);padding:6px 9px}
.enc{border:1px solid var(--ink);background:var(--card);padding:18px;margin-top:12px}.enc h3{font:900 21px/1.1 system-ui,sans-serif;letter-spacing:-.02em;margin-bottom:6px}
.enc .tag{color:var(--dim);display:block;margin-bottom:8px}.enc p{margin-top:8px;max-width:70ch}.enc p b{font:700 11.5px var(--mono);letter-spacing:.1em;text-transform:uppercase;margin-right:6px}
ul.plain{padding-left:1.2em}ul.plain li{margin-bottom:.6em;max-width:70ch}
@media(max-width:760px){article.pl{grid-template-columns:1fr}.method{grid-template-columns:1fr}.toc{grid-template-columns:repeat(5,minmax(0,1fr))}}
"""

ENCOUNTERS = [
 ("Is “operative” a fourth kind of translation?", "Plates 3, 9, 15 · argument",
  "Plate 3 writes “operative ?” with a question mark. Plates 9 and 15 list it flatly as the fourth term after Jakobson’s three. The argument says it is not necessarily a fourth exclusive category, because signs already act.",
  "The worldtext keeps the question mark. The rain sequence is shown as five versions, with the fifth marked provisional.",
  "Find a case where an intersemiotic translation already changes what someone can do. If such cases are common, “operative” names a property of translations, not a kind."),
 ("Sequence or branching?", "Plates 6, 14 · notebook 01",
  "Plate 14 lays room, stage, screen and playable rule-space in a row that reads as progress toward the playable. Plate 6 draws six continuations as parallel branches from one trunk. The notebook says none of these capacities is intrinsically superior.",
  "Plate 6 opens the site. Plate 14 is kept for its first half, the single added letter, and the text beside it corrects the ranking.",
  "Many successful works end deliberately in a film. A theory that ranks the playable last-and-best cannot account for them."),
 ("Three loops that are not the same loop", "Plates 3, 4, 5",
  "Plate 3 has six verbs and two handwritten returns. Plate 4 has six stations and one closed circuit. Plate 5 has five levels and two returns with different targets. They are easy to merge and they do not say the same thing: only plate 5 distinguishes revising the world from revising the apparatus.",
  "The worldtext uses plate 3’s verbs for the method and plate 5’s two returns as the rule. Plate 4’s author pairs are left in the atlas and off the redrawn diagram.",
  "Run any small loop and log each change as world-revision or apparatus-revision. If the second column stays empty, the project is iterating, not reinventing."),
 ("Six forces and six families", "Plates 8, 20",
  "There are two sixes. The relational forces describe what happens between things inside a world. The mark families describe what can be done to a description. The matching count invites a table that pairs them one to one.",
  "They are not paired. The forces stay in the chapter on play; the families organise the whole text.",
  "A forced pairing would be a longer workflow, not a new capacity. If a real correspondence exists it should show up as a force that only one family can produce."),
 ("A one-way arrow on a looping project", "Plate 12 against plates 3 to 5",
  "The footer of plate 12 runs INTERPRETATION → CHANGE. Every loop in the set puts interpretation inside the cycle. The image above the footer, a grid that bends around a description, agrees with the loops.",
  "The plate is used with the text: interpretation is not left behind, it is one station in the turn.",
  "None needed. This is a caption to fix, not a hypothesis."),
]


def atlas():
    out = [HEAD % {"up": "../", "css": ATLAS_CSS, "title": "Plate atlas — In Other Worlds",
                   "desc": "Twenty plates for In Other Worlds, each read under the SCION 000 instruction: what is observed, which instruments it calls, what it proposes and where it is in tension."}]
    out.append('<nav class="top" aria-label="Atlas"><div class="wrap"><a class="brand" href="../index.html">← In Other Worlds</a><a href="../presentation/index.html">Presentation</a><a href="../field-atlas/index.html">Visual field atlas</a><a href="#plates">Plates</a><a href="#encounters">Encounters</a><a href="#changes">What changed</a><a href="#gaps">Gaps</a><a href="../theory/SCION_000.html">SCION 000</a></div></nav>')
    toc = "".join('<a href="#p%02d" aria-label="Plate %d: %s"><img src="../assets/plates/%s-800.webp" alt="" width="120" height="120" loading="lazy"><span>%02d</span></a>' % (p[0], p[0], e(p[4]), p[1], p[0]) for p in PLATES)
    out.append('''<header class="wrap intro"><p class="kick">Plate atlas · read through SCION 000</p><h1 class="display">Twenty plates</h1>
<p class="say">Read the instruments, not only their labels.</p>
<p class="lede">Twenty images were added to the project: posters, mark sheets, single marks and two diagrams. This page holds every one of them and reads each under the SCION 000 instruction, which asks that observation, inference and proposal be kept apart and that contradictions be preserved, not smoothed.</p>
<div class="method"><div><b>How it was read</b>One sequential, labelled pass by a single reader. SCION 000 allows this where delegation is unavailable. No swarm was instantiated and no agents were invented.</div>
<div><b>What was used</b>The plates themselves, the argument, the theory notebook and the SCION register. Instruments are named because their stated proposition bears on the plate; their full instructions were not executed.</div>
<div><b>What it is not</b>No experiment was run. Nothing here is a result. Each reading ends in a test that could be run, or says plainly that none is needed.</div></div>
<div class="toc">%s</div></header><main class="wrap" id="plates">''' % toc)
    for n, f, w, h, title, kind, obs, inst, prop, tens, status in PLATES:
        chips = "".join('<li><a href="../library/scion.html#%s"><b>%s</b>%s<br><span style="color:var(--dim)">%s</span></a></li>' % (
            s, s, e(REG[s]["scion"].title()), e(REG[s]["title"])) for s in inst)
        cap = ' · <a href="../assets/plates/%s-capture.webp">full capture</a>' % f if (ROOT / "assets/plates" / (f + "-capture.webp")).exists() else ""
        out.append('''<article class="pl" id="p%02d"><header><span class="n">%02d</span><h2>%s</h2><span class="kick">%s</span></header>
<div class="img"><a href="../assets/plates/%s.webp"><img src="../assets/plates/%s-800.webp" srcset="../assets/plates/%s-800.webp 800w, ../assets/plates/%s.webp %dw" sizes="(max-width:760px) 100vw, 540px" width="%d" height="%d" alt="%s" loading="lazy" decoding="async"></a><small>Tap to open full size%s</small></div>
<dl><dt>Observed</dt><dd>%s</dd><dt>Proposition</dt><dd class="prop">%s</dd><dt>Tension, limit or test</dt><dd>%s</dd><dt>Instruments called</dt><dd><ul class="inst">%s</ul></dd><dt>Status</dt><dd><span class="status">%s</span></dd></dl></article>''' % (
            n, n, e(title), e(kind), f, f, f, f, w, w, h, e(title), cap, e(obs), e(prop), e(tens), chips, e(status)))
    out.append('</main><section class="ch" id="encounters"><div class="wrap"><div class="ch-head"><h2 class="display" style="grid-column:1/-1">Encounters</h2><p class="ch-tag">Second order: what one plate establishes that another cannot.</p></div>')
    for t, where, diff, dec, test in ENCOUNTERS:
        out.append('<div class="enc"><h3>%s</h3><span class="tag">%s</span><p><b>Difference</b>%s</p><p><b>Decision</b>%s</p><p><b>Would settle it</b>%s</p></div>' % (e(t), e(where), e(diff), e(dec), e(test)))
    out.append('''</div></section><section class="ch" id="changes"><div class="wrap"><div class="ch-head"><h2 class="display" style="grid-column:1/-1">What the reading changed</h2><p class="ch-tag">Third order: revisions to how the project is presented.</p></div>
<ul class="plain"><li><strong>The site is now a worldtext in six chapters</strong>, one per mark family from plate 20: Fiction / Fact, Alternity, Verse / Version, Carry Across, In Play / Situation, World / Worlding. Each chapter takes its colour from its sheet.</li>
<li><strong>The opening is plate 6</strong>: the L of WORLDS as a branching time axis. It replaces the earlier orbit emblem.</li>
<li><strong>The loop is drawn with two returns</strong>, after plate 5, and the diagrams are redrawn as live vector figures so they are readable on a phone.</li>
<li><strong>“Operative” keeps its question mark</strong> everywhere it appears.</li>
<li><strong>The rain sequence from plate 15 is set as text</strong>, so the central example can be read and searched without opening an image.</li>
<li><strong>All 48 mark names of Vol. 02 are set as text</strong> under their chapters. The field atlas also transcribes the glosses on all six detailed sheets.</li></ul>
<div class="enc"><h3>Candidate instrument: a mark bench</h3><span class="tag">Unvalidated · not added to the registry</span>
<p>The plates introduce more than a hundred marks and none of the 274 SCIONs is built to test one. SCION 000 allows a new instrument to be commissioned when the existing ones cannot express a relationship. A mark bench would take a mark and its gloss, withhold the gloss, and record whether readers recover the operation and whether the operation can be enacted in a small world. Its proof would be a mark that fails. Until that proof exists this is a proposal.</p></div></div></section>
<section class="ch" id="gaps"><div class="wrap"><div class="ch-head"><h2 class="display" style="grid-column:1/-1">Gaps and limits</h2></div>
<ul class="plain"><li>Marks 1 to 48 (Vol. 01) are not in this set. Plate 2 may be an earlier, separate series of ten.</li>
<li>The expanded archive supplies the detailed sheets for <a href="../field-atlas/index.html#V019">04 · Carry Across (V019)</a> and <a href="../field-atlas/index.html#V016">06 · World / Worlding (V016)</a>. Both can now be read alongside the overview.</li>
<li>Plate 1 is a low-resolution crop of a larger emblem sheet.</li>
<li>Plates 4 and 5 are crops from phone captures of a chat conversation. The diagrams and the sentences quoted from around them are reproduced as found.</li>
<li>The plates are generated images. Some lettering is malformed (plate 8), and some mark names do not match their glyphs (plate 2). These are recorded, not repaired.</li>
<li>Quotations attributed on the plates to Steiner, Goethe, Jakobson and Marx, and the unattributed sentence on plate 13, have not been checked against primary texts.</li>
<li>No experiment was run for this atlas. Every “test” above is a proposal.</li></ul>
<p class="note">The aim is not to make all media interchangeable. It is to discover what becomes possible because they are not. <a href="../theory/SCION_000.html">SCION 000 →</a></p></div></section>
<footer class="end"><div class="wrap"><p class="say">In other words, the same thing.</p><p class="say">In other worlds, not quite.</p><small><a href="../index.html">← In Other Worlds</a> · <a href="#top">back to top ↑</a></small></div></footer></body></html>''')
    (ROOT / "atlas").mkdir(exist_ok=True)
    (ROOT / "atlas/index.html").write_text("\n".join(out), encoding="utf-8")


# ---------------------------------------------------------------- presentation
ACTS = [("I", "A word with time in it", "#2550cc"), ("II", "Carry across", "#17705c"),
        ("III", "In play", "#b9691c"), ("IV", "Worlding", "#333a78")]
# plate, scion, headline, what this SCION makes of the plate
DECK = [
 (6, "S091", "One trunk, six histories.",
  "Treat the six branches as six divergent histories leaving the same t₀. For each one, write its commitments: what must already have happened by t₁ for the castle to be a ruin, or for the walker to be mid-stride. Branches that share every commitment are merged. Branches that cannot both be true are marked as incompatible, not as variations."),
 (14, "S225", "Four rooms, one door.",
  "Take the doorway in the ROOM panel and specify it four times: depicted, staged, projected, and manipulable. For each, list what you can do to the door, what is still true afterwards, and how it fails. Compare the four lists, not the four pictures."),
 (11, "S219", "Open the line.",
  "Model the rule on this poster as a surface with one parameter: how far it has been opened. At zero it is a line of text. At one it is a room. Move the parameter and find the value at which the doorway first becomes visible. This is a geometric analogy, not a reading of the quoted author."),
 (18, "S217", "Write down what could happen, first.",
  "Before building anything from these eight marks, commit the option space to paper: everything “Different Gravity” and “A Changed Rule” are expected to permit. After building, anything that happened and is not on the list is a candidate discovery. Then try it in a second case before calling it one."),
 (10, "S197", "A mark is a distinction.",
  "Read each arch as a crossing that exchanges solid for dashed. Write that as a rewrite rule and check it against the drawing: an odd number of crossings should swap the two lines and an even number should restore them. The plate shows three arches and a swap, so the rule holds for this mark. That is a formal check on a drawing, not a claim about media."),
 (9, "S229", "Make the cloud and the blocks need each other.",
  "Build the smallest pair in which the cloud image drives the block pattern and the block pattern changes the cloud. Then remove one. If the other carries on unchanged, it was a layer on top, not a medium taking part in producing another."),
 (15, "S234", "Five versions of the rain, five pathways.",
  "Produce each version in the row by an actual pathway: a rewording, a translation, a generated frame, a rule set. Record what was really done for each. Then intervene once: let the rain start again. Only the versions that hold state can answer."),
 (3, "S260", "Two programs for one film strip.",
  "Write at least two world { rules, actions, consequences } programs that both reproduce the wet road and footprints in the film strip. Then choose one intervention that separates them, for example walking across before the rain has stopped. Keep every rival that survives."),
 (4, "S213", "When does a discovery become an instrument?",
  "For the step from DISCOVERY to APPARATUS, write the stabilisation criterion: what has to be true before a surprising result is promoted into a tool. Freeze the apparatus as it was, repeat the result in a second setup, and log the new questions it raises."),
 (5, "S198", "Make the two arrows falsifiable.",
  "Turn “revise the world” and “revise the apparatus” into predictions. If the apparatus really changed, the next unrelated world should be built differently. Say in advance what result would count against that, and do not change the criterion afterwards."),
 (17, "S096", "One incident, eight turns.",
  "Take one small incident, someone crossing a wet road, and realise it once under each of the eight marks: ploughed back on itself, as a stanza that is a room, as a refrain under changed conditions. Declare what stays the same across all eight, and flag which versions add a capacity and which only add a style."),
 (16, "S268", "Eight marks as eight deeds.",
  "Give each mark an actor, a recipient and a consequence: who presses The Impression into what, and what stays depressed afterwards. Record the pairings that are not admissible, such as a Cast-Off with no mould before it."),
 (7, "S270", "Take the crossed-out branch.",
  "Switch on the branch marked ×. Recompute everything downstream of it: do the ripples still spread, and does the long arrow still return to the door? Invalidate whatever no longer follows, and keep the original path reproducible beside the new one."),
 (8, "S264", "Six forces, six mechanics, or it is one game.",
  "For each of the six forces write a mechanic contract: the body parameter it touches, the action it permits, the state it changes. Build each as a grey box. Keep a register of the forces that collapse into one another when played."),
 (19, "S222", "Same die, different game.",
  "Hold one sign fixed, the die in “Change the Die”, and change only the playable relation around it. Then ask players what the die means now. Their answers are the evidence; the inputs they pressed are not."),
 (12, "S244", "Find where the grid breaks.",
  "Treat the image generator that made this poster as the apparatus. Change one setting at a time, such as the length of the quotation or the density of the grid, and map where the grid stops bending and starts being a floor. An error is not a freedom; note which is which."),
 (13, "S272", "Let the page propose and the land decide.",
  "Read each handwritten correction in the book as an utterance proposing a change to the landscape above it. Run them as transactions: accepted, or rejected with a reason, each with an exact undo. The red ink becomes the rejection log."),
 (2, "S098", "Ten marks, ten speech acts.",
  "Sort the ten marks by the kind of act each performs: reporting, proposing, commanding, supposing. “Subjunctive” must not change anything. “Make the Means” may. Each kind gets a different contract, so that a supposition can never be mistaken for a command."),
 (20, "S120", "Do not freeze the panel.",
  "Load the forty-eight marks as movable tiles. Keep the six rows as arrangement one, then build others: by operation, by what persists, by shape alone. Every adjacency must cite the two marks it joins. Compare the arrangements; none is the authoritative one."),
 (1, "S231", "Three ways to make one world.",
  "Name the operation each emblem performs: division for the tree and its roots, composition for the overlapping discs, deletion for the band missing from the globe. For each, state what it keeps and what it leaves out. None of the three recovers “the” world."),
]

DECK_CSS = """*{box-sizing:border-box}html,body{height:100%}html{-webkit-text-size-adjust:100%;text-size-adjust:100%}
:root{--paper:#f5f2ea;--ink:#181815;--dim:#5d5d55;--line:#cfcabb;--card:#fbf9f3;--c:#181815;--mono:ui-monospace,SFMono-Regular,Consolas,monospace;--serif:Georgia,'Times New Roman',serif}
body{margin:0;background:var(--paper);color:var(--ink);font:16.5px/1.5 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;overflow:hidden}
a{color:inherit;text-underline-offset:.18em}a:focus-visible,button:focus-visible,select:focus-visible{outline:3px solid var(--c);outline-offset:2px}
h1,h2,p,dl,dd{margin:0}
.slide{display:none;position:absolute;inset:0 0 58px;overflow:auto;-webkit-overflow-scrolling:touch}
.slide.active{display:grid}
.slide{grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);grid-template-rows:auto 1fr;gap:0 clamp(20px,3.5vw,48px);padding:0 clamp(16px,4vw,48px) 22px;align-content:start}
.bar{grid-column:1/-1;display:flex;justify-content:space-between;gap:12px;align-items:center;border-bottom:3px solid var(--ink);padding:12px 0 9px;margin-bottom:16px;font:700 11.5px/1.3 var(--mono);letter-spacing:.13em;text-transform:uppercase}
.bar b{color:var(--c)}.bar span:last-child{white-space:nowrap}
.pic{align-self:start}.pic a{display:block;border:1px solid var(--ink);background:#fff}
.pic img{display:block;width:100%;height:auto;max-height:calc(100vh - 190px);max-height:calc(100dvh - 190px);object-fit:contain}
.pic small a{display:inline;border:0;background:none}.pic small{display:block;font:11.5px var(--mono);color:var(--dim);margin-top:6px}
.txt{min-width:0;padding-bottom:10px}
.chip{display:inline-flex;flex-direction:column;gap:2px;border:2px solid var(--ink);border-left:10px solid var(--c);padding:8px 12px;text-decoration:none;background:var(--card);margin-bottom:14px;min-height:48px}
.chip b{font:700 11.5px var(--mono);letter-spacing:.1em}.chip span{font-weight:800;font-size:17px;line-height:1.15;letter-spacing:-.01em}.chip i{font:normal 13px/1.3 system-ui,sans-serif;color:var(--dim)}
h2{font:900 clamp(27px,5.6vw,50px)/.98 system-ui,sans-serif;letter-spacing:-.04em;margin-bottom:14px}
dt{font:700 11.5px/1.4 var(--mono);letter-spacing:.13em;text-transform:uppercase;color:var(--dim);margin-top:14px}
dd{margin-top:4px;max-width:62ch}dd.make{font-size:17.5px}dd.goal{font:italic 18px/1.35 var(--serif)}dd.rule{font-size:15px;color:#3d3d37}
.cover{grid-template-columns:1fr!important}.cover>div{min-width:0}.cover h1{font:900 clamp(34px,11.4vw,124px)/.88 system-ui,sans-serif;letter-spacing:-.055em;text-transform:uppercase;margin:.1em 0 .2em}
.cover .say{font:italic clamp(22px,4.6vw,34px)/1.25 var(--serif);max-width:26ch}
.cover p.body{max-width:60ch;margin-top:16px}
.acts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin-top:22px}
.acts a:focus-visible{outline:3px solid var(--k);outline-offset:2px}a.run{display:inline-flex;align-items:center;min-height:46px;margin-top:12px;padding:8px 14px;background:var(--c);color:#fff;font-weight:800;text-decoration:none}
.acts button,.acts a{all:unset;box-sizing:border-box;cursor:pointer;border:1px solid var(--ink);border-top:8px solid var(--k);background:var(--card);padding:12px;min-height:84px}
.acts button b,.acts a b{display:block;font:700 11.5px var(--mono);letter-spacing:.12em}.acts button span,.acts a span{display:block;font-weight:800;font-size:17px;line-height:1.15}
.acts button small,.acts a small{display:block;font:12px var(--mono);color:var(--dim);margin-top:4px}
.note{border-left:5px solid var(--ink);background:#e9e4d6;padding:12px 14px;font-size:15px;margin-top:20px;max-width:70ch}
nav{position:fixed;left:0;right:0;bottom:0;height:58px;display:flex;align-items:center;gap:7px;padding:8px clamp(10px,3vw,48px);background:var(--ink);z-index:5}
nav a,nav button,nav select{font:inherit;color:var(--paper);background:#2b2b27;border:1px solid #55554d;border-radius:4px;min-height:42px;padding:6px 12px;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center;justify-content:center}
nav a,nav button{min-width:44px;font-size:18px}nav select{flex:1;min-width:0;font-size:16px;max-width:560px}
nav button:disabled{opacity:.35}#count{color:#c9c6ba;font:12px var(--mono);white-space:nowrap}
#prog{position:fixed;left:0;bottom:58px;height:3px;background:var(--c);z-index:6;transition:width .2s}
@media(max-width:820px){.slide{grid-template-columns:1fr;grid-template-rows:auto;gap:0}.pic{margin-bottom:16px}.pic img{max-height:46vh;max-height:46dvh;background:#fff}
.acts{grid-template-columns:1fr 1fr}.bar{font-size:11px;letter-spacing:.09em}}
@media(prefers-reduced-motion:reduce){#prog{transition:none}}
@media print{body{overflow:visible}nav,#prog{display:none}.slide{display:grid!important;position:static;break-after:page;overflow:visible}}
"""

DECK_JS = """const S=[...document.querySelectorAll('.slide')],sel=document.getElementById('sel'),cnt=document.getElementById('count'),pv=document.getElementById('prev'),nx=document.getElementById('next'),pg=document.getElementById('prog');let i=0;
function show(n,push){i=Math.max(0,Math.min(S.length-1,n));S.forEach((s,j)=>s.classList.toggle('active',i===j));S[i].scrollTop=0;sel.value=i;cnt.textContent=(i+1)+' / '+S.length;pv.disabled=i===0;nx.disabled=i===S.length-1;
const c=S[i].style.getPropertyValue('--c')||'#181815';document.documentElement.style.setProperty('--c',c);pg.style.width=((i+1)/S.length*100)+'%';if(push!==false)history.replaceState(null,'','#'+(i+1))}
pv.onclick=()=>show(i-1);nx.onclick=()=>show(i+1);sel.onchange=()=>show(+sel.value);
document.querySelectorAll('[data-go]').forEach(b=>b.onclick=()=>show(+b.dataset.go));
addEventListener('keydown',e=>{if(e.target.matches('select'))return;if(['ArrowRight','PageDown',' '].includes(e.key)){e.preventDefault();show(i+1)}if(['ArrowLeft','PageUp'].includes(e.key)){e.preventDefault();show(i-1)}if(e.key==='Home')show(0);if(e.key==='End')show(S.length-1)});
let x0=null,y0=0;addEventListener('touchstart',e=>{if(e.touches.length!==1||e.target.closest('nav')){x0=null;return}x0=e.touches[0].clientX;y0=e.touches[0].clientY},{passive:true});
addEventListener('touchend',e=>{if(x0===null)return;const t=e.changedTouches[0],dx=t.clientX-x0,dy=t.clientY-y0;x0=null;if(Math.abs(dx)>60&&Math.abs(dx)>2*Math.abs(dy))show(i+(dx<0?1:-1))},{passive:true});
addEventListener('hashchange',()=>show((+location.hash.slice(1)||1)-1,false));show((+location.hash.slice(1)||1)-1,false);"""


BUILT = {"S234": "rain", "S270": "crossed-out-branch", "S197": "crossing-rule",
         "S091": "forking-histories", "S219": "open-the-line", "S229": "cloud-and-blocks", "S198": "two-arrows", "S268": "eight-deeds", "S264": "six-forces", "S272": "land-decides", "S098": "speech-acts", "S231": "three-versions"}


def deck():
    assert len({d[1] for d in DECK}) == len(DECK) == 20 and {d[0] for d in DECK} == set(range(1, 21))
    opts = ['<option value="0">Start · Twenty plates, twenty instruments</option>']
    acts = "".join('<button type="button" data-go="%d" style="--k:%s"><b>ACT %s</b><span>%s</span><small>Slides %02d–%02d</small></button>' % (
        1 + 5 * k, c, r, e(t), 1 + 5 * k, 5 + 5 * k) for k, (r, t, c) in enumerate(ACTS))
    out = [HEAD % {"up": "../", "css": DECK_CSS, "title": "Twenty plates, twenty instruments — In Other Worlds",
                   "desc": "A presentation in four acts: twenty images, each taken up by a different SCION instrument."}]
    out.append('''<section class="slide cover"><div class="bar"><span>In Other Worlds · presentation</span><span>00</span></div><div>
<h1>Twenty plates,<br>twenty instruments</h1><p class="say">Each image is handed to a different SCION. Each SCION does one thing with it.</p>
<p class="body">Twenty slides in four acts. On every slide: the plate, the instrument that takes it up, that instrument’s own stated goal, what it would make of this image, and the rule it must keep. No instrument is used twice.</p>
<div class="acts">%s</div>
<p class="note"><strong>What these are.</strong> Twenty briefs, not twenty results. Each goal and rule is quoted from the SCION register; each “what it makes” is a proposed assignment written for this deck. Twelve have since been built as small deterministic toys, each marked “Built · run it” on its slide; the other eight have not been executed. Swipe, use the arrows, or pick a slide below.</p></div></section>''' % acts)
    for k, (n, sid, head, make) in enumerate(DECK):
        _, f, w, h, title, kind, *_ = PBY[n]
        r, at, col = ACTS[k // 5]
        s = REG[sid]
        opts.append('<option value="%d">%02d · %s — %s</option>' % (k + 1, k + 1, e(title), e(s["scion"].title())))
        out.append('''<section class="slide" style="--c:%s"><div class="bar"><span><b>Act %s</b> · %s</span><span>%02d / 20</span></div>
<div class="pic"><a href="../assets/plates/%s.webp"><img src="../assets/plates/%s-800.webp" srcset="../assets/plates/%s-800.webp 800w, ../assets/plates/%s.webp %dw" sizes="(max-width:820px) 100vw, 50vw" width="%d" height="%d" alt="%s"%s></a><small>Plate %02d · %s · <a href="../atlas/index.html#p%02d">reading</a></small></div>
<div class="txt"><a class="chip" href="../library/scion.html#%s"><b>%s · %s</b><span>%s</span><i>after %s</i></a>
<h2>%s</h2><dl><dt>What it makes of this plate</dt><dd class="make">%s</dd><dt>The instrument’s goal</dt><dd class="goal">%s</dd><dt>The rule it must keep</dt><dd class="rule">%s</dd></dl>%s</div></section>''' % (
            col, r, e(at), k + 1, f, f, f, f, w, w, h, e(title), "" if k == 0 else ' loading="lazy"', n, e(title), n,
            sid, sid, e(s["family"].upper()), e(s["scion"].title()), e(s["title"]), e(head), e(make), e(s["goal"]), e(s["proof"]),
            '<a class="run" href="../experiments/%s.html">Built · run it →</a>' % BUILT[sid] if sid in BUILT else ""))
    opts.append('<option value="21">End · What was built</option>')
    out.append('''<section class="slide cover"><div class="bar"><span>In Other Worlds · presentation</span><span>End</span></div><div>
<h1>Twelve built.<br>Eight open.</h1><p class="say">The aim is not to make all media interchangeable. It is to discover what becomes possible because they are not.</p>
<p class="body">Twelve of the twenty briefs now run in a page, each as a hand-written deterministic toy that states its rules and its limits. None is a model result, and none settles the plate it came from. The eight still open need what a page of fixed rules cannot supply: players (slides 09, 11, 15), a real image generator (slide 16), the forty-eight marks transcribed (slide 19), or a design that would not simply repeat Experiment 001 (slides 02, 04, 08).</p>
<div class="acts"><a href="../experiments/rain.html" style="--k:#17705c"><b>EXPERIMENT 002</b><span>The rain</span><small>From slide 07 · run it →</small></a><a href="../experiments/crossed-out-branch.html" style="--k:#b9691c"><b>EXPERIMENT 003</b><span>The crossed-out branch</span><small>From slide 13 · run it →</small></a><a href="../experiments/crossing-rule.html" style="--k:#2550cc"><b>EXPERIMENT 004</b><span>The crossing rule</span><small>From slide 05 · run it →</small></a><button type="button" data-go="0" style="--k:#181815"><b>START</b><span>Back to the beginning</span><small>00</small></button></div>
<p class="note"><a href="../index.html">Worldtext</a> · <a href="../field-atlas/index.html">Visual field atlas · 100 images</a> · <a href="../atlas/index.html">Plate atlas</a> · <a href="../index.html#experiments">All twelve built experiments</a> · <a href="../experiments/operative-equivalence.html">Experiment 001</a> · <a href="../library/scion.html">All 274 SCIONs</a> · <a href="../theory/SCION_000.html">SCION 000</a></p></div></section>''')
    out.append('<div id="prog"></div><nav aria-label="Slides"><a href="../index.html" aria-label="Back to In Other Worlds">⌂</a><button id="prev" aria-label="Previous slide">←</button><button id="next" aria-label="Next slide">→</button><span id="count"></span><select id="sel" aria-label="Go to slide">%s</select></nav><script>%s</script></body></html>' % ("".join(opts), DECK_JS))
    (ROOT / "presentation").mkdir(exist_ok=True)
    (ROOT / "presentation/index.html").write_text("\n".join(out), encoding="utf-8")


def build():
    index(); atlas(); deck()


if __name__ == "__main__":
    build()
