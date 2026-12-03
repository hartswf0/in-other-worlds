#!/usr/bin/env python3
"""Disassembly: the five composite sheets (V033, V034, V038, V039, V040) cut into parts, each part named as a reusable
component and, where built, rebuilt in code (disassembly/parts.js, language/kit.js). Region boxes, transcriptions and the
"becomes" column are one reader's work on the 1.5k webp copies; small type that could not be read is marked, not guessed."""
import os, html, json
from PIL import Image
import language as L, visual as V

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "disassembly")
e = html.escape
COMP = {"masthead": "Masthead", "hero": "Hero image", "term": "Term card", "graph": "Graph", "icons": "Icon row", "palette": "Palette", "code": "Code window", "pane": "Pane",
        "venn": "Overlap", "branch": "Branch tree", "stepper": "Stepper", "statement": "Statement", "type": "Type spec", "strip": "Still strip", "texture": "Texture"}
BUILT = {"masthead", "term", "graph", "icons", "palette", "code", "pane", "venn", "branch", "stepper", "statement"}
# (name, box, component, reads, becomes, live part)
S = [
 dict(id="V039", world="night", title="Experimental media lab", kind="brand guide",
  made="A lab's front page. Nineteen panels, and under the styling they are eleven kinds of piece: a masthead, three definitions, one pipeline, three working panes, two relation diagrams, a statement, and the specs (logo, colour, type, texture, icons) that dress them.",
  parts=[
   ("Masthead", (0,0,290,290), "masthead", "In Other Worlds™ / EXPERIMENTAL MEDIA LAB / Things could be otherwise. / FILM / GAME / SYSTEM / ARCHIVE / GENERATE / PLAY / COMPARE / REVISE", "Site header: name, one line, four nouns, four verbs. The verbs are the lab's navigation.", "masthead"),
   ("Compound-eye hero", (290,0,955,320), "hero", "No text. A sphere of hexagonal lenses, each holding a different scene.", "Kept as an image. In code it is the shape hex+repeat; the missing mark for the hexagon would be drawn from this.", None),
   ("Three terms", (975,0,1536,215), "term", "soft cinema: generative, intuitive, malleable / database cinema: indexed, searchable, recombinable / cineosis: a state of cinematic becoming", "Three definition cards. Each should carry one Volume 02 mark and one link to its SCION.", "terms"),
   ("Pipeline", (975,220,1536,315), "graph", "TEXT → VIDEO → GAME → RENDER → ARCHIVE, with two return arcs", "The sheet's one sentence. A five-node graph with two returns; takes all three layers.", "g:pipeline"),
   ("Logo system", (0,295,272,590), "type", "Logo lockups in several sizes and grounds. Small captions not legible at this size.", "Not rebuilt. The masthead uses hex+repeat+open as a stand-in logo.", None),
   ("Colour", (0,590,272,680), "palette", "A strip of swatches. Hex values not legible at this size.", "Swatches read by eye, not from printed values. Compare the labelled palette on V034.", "palette:lab"),
   ("Type system", (0,685,272,890), "type", "IOW Grotesk Variable / IOW Serif Display. Specimen lines.", "Two invented faces. The site uses system sans and Georgia in the same two roles.", None),
   ("REC viewport", (275,322,652,522), "pane", "REC ● 00:03:17:12", "A pane with a recording state and a running timecode: the film side of the lab.", "rec"),
   ("World console", (655,322,1030,522), "pane", "world_03 > move > interact > record > branch", "A pane that takes four commands: the game side. Rebuilt as a toy with one counter.", "console"),
   ("Code window", (1048,325,1320,520), "code", "def branch(world, action): alt = world.copy() / alt.apply(action) / return multiverse.add(alt) … for w in multiverse: render(w, style=\"soft\") / compare(w, ref=\"cineosis\")", "A code pane. The code is a picture of code: nothing defines multiverse, render or compare.", "code:branch"),
   ("Lens study", (1328,322,1536,522), "hero", "No text. One lens seen close.", "Kept as an image.", None),
   ("Text / video / code overlap", (275,527,570,737), "venn", "TEXT / VIDEO / CODE in three overlapping circles", "The overlap diagram already in the design language, with three fixed labels.", "venn"),
   ("Branch tree", (572,527,1085,737), "branch", "A tree of worlds splitting left to right. Node labels not legible.", "The branch diagram: one path solid (taken), the others dashed (not taken).", "branch"),
   ("Globe with callouts", (1088,527,1536,737), "hero", "A globe with callout lines. Callout text not legible.", "Not rebuilt. It is a labelled image: a hero plus pins.", None),
   ("Statement", (275,740,530,985), "statement", "A medium for moving between possible, executable, experienced and represented worlds. Not a single world, but a method for making others.", "The one paragraph that says what the lab is. Belongs directly under the masthead.", "statement"),
   ("Contact sheet 001–004", (537,755,742,975), "strip", "Four numbered stills: a sack at a door.", "A strip of numbered stills. This is the unmade film 'the sack at the door' (V082).", None),
   ("World builder", (760,755,1108,975), "graph", "Describe / Imagine / Construct → Compare / Revise → Render / Play / Archive. Timeline 00:00 to 00:09.", "The pipeline again as three columns, with a timeline. Same graph component, plus a scrubber.", "g:builder"),
   ("Material / texture", (1135,745,1536,880), "texture", "Texture swatches. Captions not legible.", "Not rebuilt. Would become background tokens per world.", None),
   ("Iconography", (1135,890,1536,975), "icons", "A row of small interface icons.", "The same icon family as V033 and V034. Rebuilt once, in the kit.", "grammar"),
  ],
  rebuilt='<div data-part="masthead"></div><div data-part="statement"></div><div data-part="g:pipeline"></div><div data-part="terms"></div><div class="tri"><div data-part="rec"></div><div data-part="console"></div><div data-part="code:branch"></div></div><div class="duo"><div data-part="venn"></div><div data-part="branch"></div></div><div data-part="g:builder"></div><div data-part="timeline"></div><div data-part="grammar"></div><div data-part="palette:lab"></div>'),
 dict(id="V040", world="screen", title="Cineosis poster", kind="poster",
  made="A poster that is really a procedure. Take away the sphere and the torn paper and what is left is seven numbered steps, one five-part axis, a loop of code, six database fields and three terms.",
  parts=[
   ("Title", (20,10,335,215), "masthead", "IN OTHER WORLDS", "Masthead, poster weight.", None),
   ("Tagline", (350,10,860,90), "statement", "One line of display type. Not transcribed at this size.", "Statement slot.", None),
   ("Claim", (880,10,1190,95), "statement", "A translation apparatus for moving between cinema / games / code / data / software", "The poster's definition. The five nouns are the five nodes of the axis below.", None),
   ("Seven steps", (20,225,150,360), "stepper", "01 DESCRIBE 02 IMAGINE 03 CONSTRUCT 04 PLAY 05 RENDER 06 COMPARE 07 REGENERATE", "A stepper. Seven verbs in order, and the seventh returns to the first.", "stepper"),
   ("Cinema strip", (420,120,720,245), "strip", "A strip of film frames.", "Still strip.", None),
   ("Game view", (850,300,1190,430), "pane", "A game viewport with a figure on a path.", "Pane: the game side. The console toy on V039 stands in.", None),
   ("Code", (1010,495,1180,690), "code", "def world(): while True: observe() simulate() render() yield world", "Code window. This one is honest about being a loop.", "code:loop"),
   ("Database fields", (830,775,1190,935), "icons", "[scene] [action] [render] [state] [version] [world]", "Six field names. These are the columns a real archive of runs would need.", "fields"),
   ("Software operations loop", (840,950,1190,1065), "graph", "A small loop of operations. Labels not legible.", "Graph, not rebuilt: labels unread.", None),
   ("Compound sphere", (215,235,830,1010), "hero", "No text. The lens sphere, larger, with torn-paper labels over it.", "Kept as an image.", None),
   ("Three torn labels", (10,420,330,560), "term", "soft cinema (also: database cinema, cineosis, on two more torn labels lower down)", "The same three term cards as V039.", "terms"),
   ("Axis", (130,1140,1010,1180), "graph", "CINEMA ↔ GAME ↔ CODE ↔ DATA ↔ OPERATIONS", "A five-node graph where every edge runs both ways. Takes all three layers.", "g:axis"),
   ("Worlds as iterations", (20,1195,860,1300), "strip", "A row of small world thumbnails, each a variant of the last.", "Still strip of versions. Would be filled from real runs.", None),
   ("Footer", (880,1195,1190,1300), "statement", "A recursive media ecology for other worlds.", "Statement, closing.", None),
  ],
  rebuilt='<p class="claim">A translation apparatus for moving between <b>cinema / games / code / data / software</b></p><div data-part="stepper"></div><div data-part="g:axis"></div><div class="duo"><div data-part="code:loop"></div><div><div data-part="fields"></div><div data-part="terms"></div></div></div><p class="claim foot">A recursive media ecology for other worlds.</p>'),
 dict(id="V033", world="paper", title="Icon language sheet", kind="icon sheet",
  made="A second icon language, separate from the 79 marks. Thirty-two labelled icons in four rows say what kind of thing something is (a medium, an operation, a world part, a relation); four example lines show them used as sentences.",
  parts=[
   ("Title", (20,10,300,290), "masthead", "IN OTHER WORLDS / icon language", "Masthead.", None),
   ("Four hero concepts", (310,20,1260,290), "hero", "Multimedia as world / Generative world / Branching realities / Archive ↔ Simulation", "Four large glossy emblems. Kept as images; each restates a diagram the site has (overlap, loop, branch, pair).", None),
   ("Slogan", (1270,40,1448,250), "statement", "A short slogan block. Not transcribed.", "Statement slot.", None),
   ("Media", (22,343,1425,478), "icons", "text, image, video, film, audio, archive, database", "Seven medium icons: what kind of thing sits at a node.", None),
   ("Operations", (22,488,1425,622), "icons", "describe, imagine, build, render, compare, branch, regenerate, transform, loop", "Nine operation icons. They overlap the Volume 02 marks: an icon names the operation, a mark says what it does to a world.", None),
   ("World / Game", (22,632,1425,778), "icons", "world, portal, path, grid, map, player, executable, simulation", "Eight world-part icons. 'portal' is the door the mark set lacks.", None),
   ("Relations", (22,786,1425,922), "icons", "translate, overlap, remix, recurse, layer, network, signal, variant", "Eight relation icons: what kind of edge joins two nodes.", None),
   ("Usage examples", (20,945,1448,1070), "graph", "text → video → game → code / archive → instrument → world / imagine → build → render → variant / branch → simulate → loop", "Four icon sentences. These are graphs with no branches: the same component as the pipeline.", "usage"),
  ],
  rebuilt='<div data-part="icons"></div><h3>Four sentences from the sheet</h3><div data-part="usage"></div>'),
 dict(id="V034", world="night", title="Spectral brand guide", kind="brand guide",
  made="A world, specified. Eight named colours, six named materials, ten named motifs and twelve control icons: enough to define a sixth world token set, and a list that maps almost one-to-one onto the thirteen shapes.",
  parts=[
   ("Title", (20,20,420,450), "masthead", "IN OTHER WORLDS, spectral lockup", "Masthead.", None),
   ("Hero spheres", (420,20,1230,470), "hero", "No text. Lens spheres in spectral colour.", "Kept as an image.", None),
   ("Slogans", (1240,40,1448,430), "statement", "Stacked slogans. Not transcribed.", "Statement slot.", None),
   ("Secondary marks", (20,490,320,810), "type", "Alternate lockups and monograms.", "Not rebuilt.", None),
   ("Core motifs", (335,490,1060,810), "icons", "compound facets, portals, film strips, branching paths, world layers, waveforms, grids, orbital circles, global flows, spectral contours", "Ten motifs. Eight are shapes the language already has; 'world layers' has no shape of its own and is built here as frame+repeat.", "motifs"),
   ("Palette and materials", (1085,490,1448,810), "palette", "Deep Space #06070C, Electric Blue #0B4BFF, Spectral Cyan #00F0FF, Magenta Field #FF2ED6, Acid Lime #C8FF2E, Infrared Red #FF4B2B, Mantle Orange #FF8A3C (?), Light Sand #F2ECE1. Materials: risograph / halftone, print / paper, interference, thermal / lava, atmospheric, archival / grain", "World tokens. One value (Mantle Orange) is uncertain between #FF8A3C and #FFBA3C and is marked with a question mark.", "palette:spectral"),
   ("Icon grammar", (20,825,735,935), "icons", "play, pause, rec, loop, mix, layers, archive, code, game, world, remix, explore", "Twelve control icons. Rebuilt in the kit; 'mix' is drawn with the remix icon.", "grammar"),
   ("Brand language", (750,825,1448,1000), "statement", "A paragraph of brand voice. Not transcribed.", "Statement slot.", None),
  ],
  rebuilt='<div data-part="palette:spectral"></div><h3>Ten motifs as shapes</h3><div data-part="motifs"></div><h3>Icon grammar</h3><div data-part="grammar"></div>'),
 dict(id="V038", world="bench", title="Media wheel", kind="diagram",
  made="One diagram. Eight media sit on a ring around a tunnel, and each hands on to the next. Remove the photographs in the lenses and it is an eight-node cycle: the pipeline of V039 bent into a circle with three more stations.",
  parts=[
   ("Centre tunnel", (545,330,985,690), "hero", "No text. A tunnel of frames receding.", "Kept as an image. In code: door+nest+repeat.", None),
   ("Ring of eight lenses", (235,125,1300,890), "graph", "Eight circular lenses, each with a scene and an interface icon: text, play, game, code, film, loop, layers, camera. Arrows run clockwise.", "A round graph. Takes all three layers; the icons were on the sheet already, which is why this one reads fastest.", "g:wheel"),
   ("Corner registration marks", (0,0,235,125), "texture", "Print registration marks at the corners.", "The .iow-reg component.", None),
  ],
  rebuilt='<div class="wheel" data-part="g:wheel"></div>'),
]
OTHER = [("V023", "forty symbols"), ("V012", "34 smaller figures"), ("V042", "tiles"), ("V059", "tiles"), ("V026", "verb icons")]
NAV = [("../index.html", "&larr; IOW"), ("../language/index.html", "Language"), ("index.html", "Sheets"), ("stage.html", "Stage"), ("compose.html", "Compose"), ("symbols.html", "Symbols"), ("../language/openings.html", "Openings"), ("../language/map.html", "Map")] + [(s["id"].lower() + ".html", s["id"]) for s in S]
CSS = L.CSS + """
.sheet{position:relative;max-width:980px;border:1.6px solid var(--ink)}.sheet img{display:block;width:100%;height:auto}
.sheet a{position:absolute;border:1.5px solid #fff;outline:1px solid #000;color:#000;text-decoration:none}.sheet a b{position:absolute;left:0;top:0;background:#fff;font:800 11px/1 ui-monospace,monospace;padding:3px 4px}.sheet a:hover,.sheet a:focus-visible{background:rgba(255,255,255,.22)}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:14px 0;padding:0;list-style:none;max-width:none}.chips a{display:inline-flex;align-items:center;min-height:44px;padding:4px 10px;border:1.6px solid var(--ink);font:700 12px ui-monospace,monospace;text-decoration:none}
.part{display:grid;gap:14px 26px;border-top:1.6px solid var(--ink);padding:22px 0;scroll-margin-top:104px}.part .crop{display:block;max-width:100%;border:1px solid var(--line)}.part .crop img{display:block;width:100%;height:auto}
.part>*{min-width:0}.part .live>div{min-width:0;max-width:100%}.part h3{margin:0 0 4px}.part h3 small{font:700 11px ui-monospace,monospace;letter-spacing:.08em;margin-left:8px;padding:2px 6px;border:1.4px solid var(--ink);vertical-align:middle;white-space:nowrap}
.part dl{margin:8px 0 0;display:grid;grid-template-columns:auto 1fr;gap:6px 12px;font-size:15px}.part dt{font:700 11px/1.9 ui-monospace,monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}.part dd{margin:0}
.part .live{grid-column:1/-1;border:1.6px dashed var(--ink);padding:14px}.part .live>small,.cap{display:block;font:700 11px ui-monospace,monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin-bottom:8px}
@media(min-width:820px){.part{grid-template-columns:minmax(0,340px) 1fr}}
.layers{position:sticky;top:48px;z-index:4;display:flex;flex-wrap:wrap;gap:6px;align-items:center;background:var(--ground);padding:8px 0;border-bottom:1.6px solid var(--ink);margin-bottom:14px}.layers span{font:700 11px ui-monospace,monospace;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
.lab{display:grid;gap:20px;border:1.6px solid var(--ink);padding:clamp(14px,3vw,30px);background:var(--ground);color:var(--ink)}.lab>*{min-width:0}.lab h3{margin:6px 0 0}.tri,.duo{display:grid;gap:16px}.tri>*,.duo>*{min-width:0}
@media(min-width:820px){.tri{grid-template-columns:1fr 1fr 1.2fr}.duo{grid-template-columns:1fr 1.4fr}}.wheel{max-width:520px;margin:auto;width:100%}
[data-part="g:pipeline"],[data-part="g:builder"],[data-part="g:axis"],[data-part="branch"]{overflow-x:auto}[data-part="g:pipeline"] svg,[data-part="g:builder"] svg,[data-part="g:axis"] svg,[data-part="branch"] svg{min-width:500px}
.claim{font:900 clamp(24px,5vw,44px)/1.02 system-ui,sans-serif;letter-spacing:-.03em;text-transform:uppercase}.claim b{color:var(--signal)}.claim.foot{font-size:clamp(18px,3.4vw,26px)}
.p-mast{display:grid;gap:12px;grid-template-columns:auto 1fr;align-items:center;border-bottom:1.6px solid var(--ink);padding-bottom:14px}.p-logo svg{width:64px;height:64px}.p-mast b{display:block;font:900 clamp(24px,5vw,40px)/.95 system-ui,sans-serif;letter-spacing:-.04em;text-transform:uppercase}
.p-mast small,.p-mast p span{display:block;font:700 11px/1.6 ui-monospace,monospace;letter-spacing:.1em;text-transform:uppercase}.p-mast i{font:italic 17px Georgia,serif}.p-mast p{grid-column:1/-1;margin:0}
.p-terms{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(170px,1fr))}.p-terms article{border:1.6px solid var(--ink);padding:12px}.p-terms svg{width:40px;height:40px}.p-terms h4{margin:6px 0 2px;font:900 19px/1 system-ui,sans-serif;text-transform:uppercase;letter-spacing:-.02em}
.p-terms small{font:700 11px/1.4 ui-monospace,monospace;letter-spacing:.04em;display:block}.p-terms p{margin:8px 0 0;font:italic 15px/1.35 Georgia,serif}
.p-code,.p-pane{margin:0;border:1.6px solid var(--ink)}.p-code figcaption,.p-pane figcaption{display:flex;gap:5px;align-items:center;padding:6px 8px;border-bottom:1.6px solid var(--ink);font:700 11px ui-monospace,monospace;letter-spacing:.08em}
.p-code figcaption i{width:8px;height:8px;border-radius:50%;border:1.4px solid var(--ink)}.p-code figcaption span{margin-left:auto}.p-code pre,.p-con pre{margin:0;padding:10px;font:12.5px/1.5 ui-monospace,Consolas,monospace;overflow:auto;white-space:pre}
.p-pane small{display:block;padding:6px 8px;border-top:1px solid var(--line);font:11px ui-monospace,monospace;color:var(--muted)}.p-rec .dot{width:9px;height:9px;border-radius:50%;background:var(--f1,#b8392b)}.p-rec output{margin-left:auto}
.p-eye{display:grid;place-items:center;padding:10px}.p-eye svg{width:min(100%,150px);height:auto}.p-con pre{min-height:10.5em}.p-con div{display:flex;flex-wrap:wrap;gap:6px;padding:8px}.p-con .b{flex:1 1 40%}
.p-say{margin:0;font:italic clamp(19px,3.6vw,26px)/1.3 Georgia,serif;max-width:34ch}.p-say span{display:block;margin-top:8px;font:800 15px/1.3 system-ui,sans-serif;font-style:normal;text-transform:uppercase}
.p-pal{display:grid;grid-template-columns:repeat(auto-fit,minmax(118px,1fr));border:1.6px solid var(--ink)}.p-pal span{padding:26px 8px 8px;min-height:88px}.p-pal b{display:block;font:800 12px system-ui,sans-serif}.p-pal code{font:11px ui-monospace,monospace}
.p-venn{max-width:300px;margin:auto}.p-venn .v{fill:none}.p-venn .mid{fill:var(--signal)}.p-step ol{display:flex;flex-wrap:wrap;gap:6px;list-style:none;padding:0;margin:0;max-width:none}.p-step .b{display:inline-flex;gap:6px;align-items:center;font:700 12px ui-monospace,monospace;text-transform:uppercase}
.p-step p{margin:10px 0 0;min-height:3em}.p-time{display:grid;grid-template-columns:auto 1fr auto;gap:4px 10px;align-items:center;font:700 12px ui-monospace,monospace}.p-time input{width:100%;min-height:44px;accent-color:var(--signal)}.p-time output{grid-column:1/-1}
.p-sets{display:grid;gap:14px}.p-sets h4{margin:0 0 6px;font:800 13px ui-monospace,monospace;letter-spacing:.08em;text-transform:uppercase}.p-sets p,.p-gram{display:flex;flex-wrap:wrap;gap:10px 6px;margin:0}.p-sets .iow-icl,.p-gram .iow-icl{min-width:74px}.iow-icl{justify-content:flex-end}.iow-row .iow-pic{--psize:40px}
.sym{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px;margin:14px 0}.sym figure{margin:0;border:1.6px solid var(--ink);display:grid;grid-template-rows:118px auto}.sym .im{display:grid;place-items:center;padding:8px;background:#f4efe4}.sym .im.dk{background:#07081a}.sym .im img{max-width:100%;max-height:100px;width:auto;height:auto}
.sym figcaption{padding:7px 8px;border-top:1.6px solid var(--ink);font-size:13.5px;line-height:1.3}.sym b{display:block;font:800 12.5px ui-monospace,monospace;letter-spacing:.05em;text-transform:uppercase}.sym i{display:block;font:italic 14px Georgia,serif}.sym small{display:block;font:11px ui-monospace,monospace;color:var(--muted);margin-top:3px}
.abars{display:grid;gap:4px;max-width:520px;font:700 12px ui-monospace,monospace}.abars div{display:grid;grid-template-columns:70px minmax(0,1fr) 44px;gap:8px;align-items:center}.abars span{height:14px;background:var(--ink)}
.p-use{display:grid;gap:10px}.p-use p{margin:0;overflow-x:auto}.iow-row{display:inline-flex;align-items:center;gap:6px}.p-fields{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 14px}.p-fields code{border:1.6px solid var(--ink);padding:6px 8px;font:700 13px ui-monospace,monospace}
.p-mot{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:10px}.p-mot span{border:1.6px solid var(--ink);padding:10px;display:grid;gap:4px}.p-mot svg{width:48px;height:48px}.p-mot b{font:800 13px system-ui,sans-serif;text-transform:uppercase}.p-mot code{font:11px ui-monospace,monospace;color:var(--muted)}
.mx{border-collapse:collapse;font-size:14px;min-width:560px}.mx th,.mx td{border:1px solid var(--line);padding:6px 8px;text-align:center}.mx th:first-child,.mx td:first-child{text-align:left}.mx td.y{background:var(--ink);color:var(--ground);font-weight:800}.scroll{overflow-x:auto}
.cards{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(250px,1fr))}.cards a{display:block;border:1.6px solid var(--ink);text-decoration:none}.cards img{display:block;width:100%;aspect-ratio:3/2;object-fit:cover;object-position:top}.cards div{padding:10px 12px}.cards b{font:900 18px system-ui,sans-serif;text-transform:uppercase}.cards small{display:block;font:700 11px ui-monospace,monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}.cards p{margin:6px 0 0;font-size:14.5px}
.lay{border-collapse:collapse;font-size:15px}.lay th,.lay td{border-top:1px solid var(--line);padding:8px 10px 8px 0;text-align:left;vertical-align:top}
"""
JS = """IOW.picBase='cut/';const ON={icons:true,real:true,marks:false,status:false};IOWP.hydrate(document,ON);
document.querySelectorAll('.layers button').forEach(b=>b.onclick=()=>{const k=b.dataset.k;ON[k]=!ON[k];document.querySelectorAll('.layers button[data-k="'+k+'"]').forEach(x=>x.setAttribute('aria-pressed',ON[k]));IOWP.relayer(document,ON)});"""
LAYERS = '<div class="layers" role="group" aria-label="Diagram layers"><span>Layers</span><button class="b" type="button" data-k="icons" aria-pressed="true">Medium icons</button><button class="b" type="button" data-k="real" aria-pressed="true">Cut from the sheet</button><button class="b" type="button" data-k="marks" aria-pressed="false">Operation marks</button><button class="b" type="button" data-k="status" aria-pressed="false">Run status</button></div>'
LIMITS = "<section><div class='wrap'><h2>Limits</h2><ul><li>The cuts, the transcriptions and the 'becomes' column are one reader's, made from the 1.5k web copies. Small type that could not be read is marked as not read.</li><li>Icons: where a sheet prints a named icon (V033, V023) the real pixels are cut out and used. Line drawings made by hand stand in only for the eight control icons no sheet names, and when 'Cut from the sheet' is switched off.</li><li>Region boxes on these pages are hand-set. The <a href='stage.html'>stage</a> uses pieces found by a segmentation model instead.</li><li>The marks placed on diagram edges are proposals. No reader has been asked whether they fit.</li><li>Run status: a solid edge means a hand-written deterministic toy exists for that step. It does not mean a model or a real video or game was run. Every other edge is dashed because nothing has been run.</li><li>The console, the stepper, the timeline and the timecode are toys. The code windows show the sheets' code as text; it is not executed.</li></ul></div></section>"


def page(fn, title, desc, body, world="paper"):
    nav = "".join('<a href="%s"%s%s>%s</a>' % (f, ' data-k="%s"' % f if not f.startswith("..") else "", ' aria-current="page"' if f == fn else "", n) for f, n in NAV)
    opts = "".join('<option value="%s"%s>%s</option>' % (w[0], " selected" if w[0] == world else "", w[1]) for w in V.WORLDS)
    return '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#181815">
<link rel="icon" href="../favicon.svg" type="image/svg+xml"><title>%s · In Other Worlds</title><meta name="description" content="%s"><link rel="stylesheet" href="../design/worlds.css"><style>%s</style></head><body data-world="%s">
<nav class="top" aria-label="Sheets">%s<select id="world" aria-label="World">%s</select></nav>
%s<script src="../language/marks.js"></script><script src="../language/lego.js"></script><script src="cut/icons.js"></script><script src="../language/kit.js"></script><script src="parts.js"></script><script>%s%s</script></body></html>
''' % (e(title), e(desc), CSS, world, nav, opts, body, L.HYD, JS)


def sheet(s):
    sid = s["id"]; im = Image.open(os.path.join(ROOT, "field-atlas/media/%s.webp" % sid)).convert("RGB"); W, H = im.size
    pins, chips, arts = [], [], []
    for i, (name, box, comp, reads, becomes, live) in enumerate(s["parts"], 1):
        x0, y0, x1, y1 = box; x1, y1 = min(x1, W), min(y1, H)
        fn = "parts/%s-%02d.webp" % (sid, i); c = im.crop((x0, y0, x1, y1)); c.save(os.path.join(OUT, fn), "WEBP", quality=80)
        pins.append('<a href="#p-%d" style="left:%.2f%%;top:%.2f%%;width:%.2f%%;height:%.2f%%" aria-label="Part %d: %s"><b>%d</b></a>' % (i, 100 * x0 / W, 100 * y0 / H, 100 * (x1 - x0) / W, 100 * (y1 - y0) / H, i, e(name), i))
        chips.append('<li><a href="#p-%d">%02d %s</a></li>' % (i, i, e(name)))
        lv = '<div class="live"><small>Rebuilt in code%s</small><div data-part="%s"></div></div>' % (" · layers apply" if live and live.startswith("g:") else "", live) if live else ""
        arts.append('<article class="part" id="p-%d"><a class="crop" href="../field-atlas/index.html#%s" style="aspect-ratio:%d/%d;width:min(100%%,%dpx)"><img src="%s" width="%d" height="%d" loading="lazy" alt="Part %d of %s: %s"></a><div><h3>%02d %s <small>%s</small></h3><dl><dt>Reads</dt><dd>%s</dd><dt>Becomes</dt><dd>%s</dd></dl></div>%s</article>'
                    % (i, sid, c.width, c.height, max(160, min(340, c.width)), fn, c.width, c.height, i, sid, e(name), i, e(name), COMP[comp], e(reads), e(becomes), lv))
    built = sum(1 for p in s["parts"] if p[5]); kinds = sorted({COMP[p[2]] for p in s["parts"]})
    body = '''<header class="wrap"><h1>%s</h1><p class="say">%s</p><p class="lede">%s, %s. %d parts cut out below, %d rebuilt in code, %d kinds of component: %s.</p></header>
<section><div class="wrap"><h2>The sheet, numbered</h2><p>Each box is one part. The boxes are drawn by hand over the image and link to the part below.</p><div class="sheet" style="aspect-ratio:%d/%d"><img src="../field-atlas/media/%s.webp" width="%d" height="%d" alt="%s with %d numbered regions">%s</div><ul class="chips">%s</ul></div></section>
<section><div class="wrap"><h2>Parts</h2>%s%s</div></section>
<section><div class="wrap"><h2>Reassembled</h2><p>The built parts, put back together as one page. The world switch at the top changes all of it; the layer buttons change the diagrams.</p>%s<div class="lab">%s</div></div></section>%s'''
    body %= (e(s["title"]), e(s["made"]), sid, s["kind"], len(s["parts"]), built, len(kinds), ", ".join(kinds).lower(), W, H, sid, W, H, e(s["title"]), len(s["parts"]), "".join(pins), "".join(chips), LAYERS, "".join(arts), LAYERS, s["rebuilt"], LIMITS)
    open(os.path.join(OUT, sid.lower() + ".html"), "w").write(page(sid.lower() + ".html", "%s, taken apart" % s["title"], s["made"][:150], body, s["world"]))
    return len(s["parts"]), built


SHAPE_OF = {"door": "door", "ladder": "step", "compound view": "hex", "lens array": "hex+circle", "magic circle": "circle", "terrarium": "circle+door", "viewfinder": "frame", "cut": "circle", "loop": "circle", "looping film": "film", "splice": "film", "branch": "arrow", "subjunctive": "arrow+dash", "interference": "circle+wave", "reflection": "wave", "current": "wave", "weather": "wave", "strata": "line", "negative mirror": "circle+split", "print run": "circle", "cineosis": "circle", "swarm": "dot", "dissolve": "dot", "otherwise": "line", "simulation": "grid", "playworld": "circle+grid", "house of rules": "door+frame", "pataphor": "door+step", "institution": "frame", "archive": "frame", "translation": "frame", "soft cinema": "frame", "operative": "arrow+frame", "transformation": "arrow", "database": "arrow+circle", "annotation": "frame+letter", "errata": "letter+line", "palimpsest": "letter", "toolkit": "", "game space": "grid"}


def symbols():
    f = os.path.join(OUT, "cut/icons.json")
    if not os.path.exists(f): return 0
    ic = json.load(open(f))["icons"]; tot = {}
    for v in ic.values():
        for k, n in v["kinds"].items(): tot[k] = tot.get(k, 0) + n
    def fig(k, v):
        at = ", ".join("%d %s" % (n, kk) for kk, n in sorted(v["kinds"].items(), key=lambda x: -x[1])[:3]); sh = SHAPE_OF.get(v["name"], "") if v["sheet"] == "V023" else ""
        return '<figure id="%s"><div class="im%s"><img src="cut/%s" width="%d" height="%d" loading="lazy" alt="%s"></div><figcaption><b>%s%s</b>%s<small>%d atom%s%s</small>%s</figcaption></figure>' % (
            k, " dk" if v["ground"] == "dark" else "", v["src"], v["w"], v["h"], e(v["name"]), ("%02d " % v["number"]) if "number" in v else "", e(v["name"]), "<i>%s</i>" % e(v["gloss"]) if v.get("gloss") else "", len(v["atoms"]), "" if len(v["atoms"]) == 1 else "s", ": " + at if at else "", "<small>shape: %s</small>" % sh if sh else "")
    a = [(k, v) for k, v in ic.items() if v["sheet"] == "V023"]; b = [(k, v) for k, v in ic.items() if v["sheet"] == "V033"]; mx = max(tot.values())
    one = sorted(a, key=lambda kv: len(kv[1]["atoms"])); shp = {}
    for k, v in a:
        for sp in SHAPE_OF.get(v["name"], "").split("+"):
            if sp: shp.setdefault(sp, []).append(v["name"])
    body = '''<header class="wrap"><h1>Seventy-two symbols</h1><p class="say">Two sheets print a named icon set. Here every icon is the sheet's own pixels, cut out, under the name the sheet gives it.</p><p class="lede">V023 prints forty numbered workshop symbols, each with a one-line gloss. V033 prints thirty-two glossy icons in four rows. Each cell was cut on its lines and keyed out of its ground, so the paper or the dark behind the drawing is clear. Each icon was then broken into its connected parts, called atoms here, and each atom was named from its geometry alone. %d icons, %d atoms.</p></header>
<section><div class="wrap"><h2>Forty workshop symbols <small>V023</small></h2><p>These already are a language with definitions: a number, a name and a gloss for each. Several are the openings this project keeps returning to: <a href="#v023-17">17 door</a>, <a href="#v023-18">18 ladder</a>, <a href="#v023-09">09 compound view</a>, <a href="#v023-25">25 lens array</a>, <a href="#v023-04">04 magic circle</a>, <a href="#v023-21">21 terrarium</a>, <a href="#v023-16">16 viewfinder</a>.</p><div class="sym">%s</div></div></section>
<section><div class="wrap"><h2>Thirty-two glossy icons <small>V033</small></h2><p>Four sets: media, operations, world / game, relations. These are the icons the diagrams on the <a href="index.html">sheet pages</a> now place on their nodes.</p><div class="sym">%s</div></div></section>
<section><div class="wrap"><h2>What the icons are made of</h2><p>An atom is one connected part of an icon. The count below is over all %d icons. Most of the ink is dots and irregular blobs; clean bars, rings and frames are the minority. That is a finding about the drawing style: these symbols are textured prints, not geometric line icons, and a redrawn line version loses most of what is there.</p><div class="abars">%s</div>
<h3>Simplest and most complex</h3><p>Fewest atoms: %s. Most atoms: %s. An icon with one or two atoms can be traced to a clean vector; one with fifty is a texture and should stay an image.</p>
<h3>Which of the thirteen shapes each symbol uses</h3><p>Assigned by one reader. %d of the 40 symbols are built on a shape the language already has; the rest are pictures of things.</p><div class="scroll"><table class="lay"><thead><tr><th>Shape</th><th>Symbols</th></tr></thead><tbody>%s</tbody></table></div></div></section>
<section><div class="wrap"><h2>Use one</h2><p>Load <code>disassembly/cut/icons.js</code> and <code>language/kit.js</code>, then <code>IOW.pic('portal')</code> or <code>IOW.pic('v023-17')</code>. In a diagram: <code>IOW.graph(spec, {icons:true, real:true})</code>.</p></div></section>
<section><div class="wrap"><h2>Limits</h2><ul><li>Cell lines are hand-set; names and glosses are transcribed by one reader from the 1.5k copy.</li><li>Keying removes the ground colour everywhere, including inside a drawing where the sheet meant paper to show as paper.</li><li>Atoms are connected pixels. Two strokes that touch are one atom; a dotted line is many. The kind names (dot, bar, ring, frame, block, disc, stroke, blob) come from size, aspect, fill and holes, not from meaning.</li><li>The shape column is a reading, not a measurement.</li></ul></div></section>'''
    body %= (len(ic), sum(len(v["atoms"]) for v in ic.values()), "".join(fig(k, v) for k, v in a), "".join(fig(k, v) for k, v in b), len(ic),
             "".join('<div>%s<span style="width:%.0f%%"></span>%d</div>' % (k, 100.0 * n / mx, n) for k, n in sorted(tot.items(), key=lambda x: -x[1])),
             ", ".join('<a href="#%s">%s</a> (%d)' % (k, v["name"], len(v["atoms"])) for k, v in one[:5]), ", ".join('<a href="#%s">%s</a> (%d)' % (k, v["name"], len(v["atoms"])) for k, v in one[-5:]),
             sum(1 for k, v in a if SHAPE_OF.get(v["name"])), "".join("<tr><td><b>%s</b></td><td>%s</td></tr>" % (sp, ", ".join(names)) for sp, names in sorted(shp.items(), key=lambda x: -len(x[1]))))
    open(os.path.join(OUT, "symbols.html"), "w").write(page("symbols.html", "Seventy-two symbols, cut from the sheets", "Forty workshop symbols and thirty-two glossy icons cut from V023 and V033 as real pixels, with their atoms.", body))
    return len(ic)


def build():
    os.makedirs(os.path.join(OUT, "parts"), exist_ok=True); nsym = symbols()
    tot = [sheet(s) for s in S]; n = sum(t[0] for t in tot); b = sum(t[1] for t in tot)
    comps = [c for c in COMP if any(p[2] == c for s in S for p in s["parts"])]
    rows = "".join('<tr><td>%s%s</td>%s<td>%d</td></tr>' % (COMP[c], "" if c in BUILT else " <small>(not built)</small>", "".join('<td%s>%s</td>' % ((' class="y"', k) if k else ("", "")) for k in [sum(1 for p in s["parts"] if p[2] == c) for s in S]), sum(1 for s in S for p in s["parts"] if p[2] == c)) for c in comps)
    cards = "".join('<a href="%s.html"><img src="../field-atlas/media/%s.webp" loading="lazy" alt="%s"><div><small>%s · %s · %d parts</small><b>%s</b><p>%s</p></div></a>' % (s["id"].lower(), s["id"], e(s["title"]), s["id"], s["kind"], len(s["parts"]), e(s["title"]), e(s["made"])) for s in S)
    body = '''<header class="wrap"><h1>Taken apart</h1><p class="say">Five big sheets are not five designs. They are the same fifteen pieces, arranged five times.</p><p class="lede">The composite images (brand guides, the poster, the icon sheet, the wheel) each hold many things at once. Two passes at them are here. The first, by hand: each sheet cut into numbered parts, every part named as a kind of component, the buildable ones rebuilt in code (%d parts, %d rebuilt, %d kinds). The second, by model: every image segmented, the dense sheets cut into loose pieces that go back together from a list.</p></header>
<section><div class="wrap"><h2>Cut by a model, put back by code</h2><p>The pages below this section use boxes drawn by hand. That was not fine enough. Since then every one of the 100 images has been cut by a segmentation model (SAM 2.1, run locally): %d images, %d masks. On %d dense sheets each mask was cut a second time at close range and saved as a loose piece with clear ground: %d pieces.</p>
<div class="cards"><a href="stage.html"><div><small>%d sheets · %d pieces</small><b>Stage</b><p>A sheet as loose pieces. Put it back together from its list, pull it apart by layer, drag pieces, see the atoms inside each one, collect pieces across sheets.</p></div></a>
<a href="compose.html"><div><small>Five layers</small><b>Compose</b><p>Ground, texture, a view through an opening, cut pieces and a line of type: parts from different sheets assembled into something new.</p></div></a>
<a href="symbols.html"><div><small>%d named icons</small><b>Symbols</b><p>The forty workshop symbols of V023 and the thirty-two glossy icons of V033 as their own pixels, with what each is made of.</p></div></a>
<a href="../language/openings.html"><div><small>Doors, portholes, cells</small><b>Openings</b><p>The recurring motifs as one family, with real pieces found across all 100 images.</p></div></a>
<a href="../language/map.html"><div><small>CLIP · 100 vectors</small><b>Map</b><p>What an image-text model makes of the images, set beside the hand tags.</p></div></a></div>
<p>Does a sheet go back together? Ground layer plus pieces, stacked in order and compared with the source: mean error %s of 255 across the cut sheets (lossy image files account for it). The table is on the <a href="stage.html">stage</a>.</p></div></section>
<section><div class="wrap"><h2>Five sheets</h2><div class="cards">%s</div></div></section>
<section><div class="wrap"><h2>What is really being made</h2><p>Count the parts by kind and the sheets collapse. The pipeline on V039, the axis on V040, the usage lines on V033 and the wheel on V038 are one component, a graph. The three terms appear twice. Icon rows appear on four sheets and are one family.</p><div class="scroll"><table class="mx"><thead><tr><th>Component</th>%s<th>All</th></tr></thead><tbody>%s</tbody></table></div><p>Built components live in <a href="parts.js">parts.js</a> and are called by name: <code>IOWP.render('g:pipeline', {icons:true})</code>, <code>IOWP.render('terms')</code>, <code>IOWP.render('palette:spectral')</code>.</p></div></section>
<section><div class="wrap"><h2>Three layers on one diagram</h2><p>A diagram on these sheets is boxes and arrows. Three more languages can sit on top of it, each answering a different question, and each can be switched off.</p>
<div class="scroll"><table class="lay"><thead><tr><th>Layer</th><th>Sits on</th><th>Answers</th><th>Drawn from</th></tr></thead><tbody>
<tr><td><b>Structure</b></td><td>the whole</td><td>What connects to what?</td><td>The 13 shapes and 8 diagrams</td></tr>
<tr><td><b>Medium icons</b></td><td>nodes</td><td>What kind of thing is this?</td><td>The 40 kit icons, after V033, V034, V038</td></tr>
<tr><td><b>Operation marks</b></td><td>edges</td><td>What is done to get from one to the next?</td><td>The 48 Volume 02 marks (proposed placements)</td></tr>
<tr><td><b>Run status</b></td><td>line style</td><td>Has this step been run?</td><td>Solid: a hand-written toy exists. Dashed: nothing run.</td></tr>
<tr><td><b>Family colour</b></td><td>fill (not built)</td><td>Which of the six families is at work?</td><td>The six family colours</td></tr></tbody></table></div>
%s<div class="lab"><span class="cap">Pipeline, from V039</span><div data-part="g:pipeline"></div><span class="cap">Axis, from V040</span><div data-part="g:axis"></div><div class="duo"><div><span class="cap">World builder, from V039</span><div data-part="g:builder"></div></div><div><span class="cap">Media wheel, from V038</span><div class="wheel" data-part="g:wheel"></div></div></div></div>
<p>With all three layers on, the pipeline reads: text is <a href="../language/table.html#d-m68">unfolded</a> into video; video is <a href="../language/table.html#d-m76">turned from picture into use</a> as a game; play <a href="../language/table.html#d-m50">leaves a mark</a> as a render; the render is <a href="../language/table.html#d-m51">read from what is left</a> in the archive; and the archive <a href="../language/table.html#d-m71">comes back changed</a> as text. One edge is solid.</p></div></section>
<section><div class="wrap"><h2>The second icon set</h2><p>Forty line icons in five sets. They are a different language from the marks: an icon says what a thing is; a mark says what an operation does. Call one with <code>IOW.icon('portal')</code>, a row with <code>IOW.irow(['text','video','game'])</code>.</p><div class="lab"><div data-part="icons"></div></div></div></section>
<section><div class="wrap"><h2>Not yet taken apart</h2><p>By hand, these are still whole: %s. All of them are segmented by the model; those listed on the stage are also cut into pieces. The guide's 274 icons are unchanged.</p></div></section>%s'''
    sam = json.load(open(os.path.join(ROOT, "research/visual/sam/index.json")))["images"] if os.path.exists(os.path.join(ROOT, "research/visual/sam/index.json")) else {}
    ck = json.load(open(os.path.join(OUT, "cut/index.json")))["sheets"] if os.path.exists(os.path.join(OUT, "cut/index.json")) else []
    body %= (n, b, len(comps), len(sam), sum(v["masks"] for v in sam.values()), len(ck), sum(c["pieces"] for c in ck), len(ck), sum(c["pieces"] for c in ck), nsym, ("%.1f" % (sum(c["mean_err"] for c in ck) / len(ck))) if ck else "n/a", cards, "".join("<th>%s</th>" % s["id"] for s in S), rows, LAYERS, ", ".join('<a href="../field-atlas/index.html#%s">%s</a> (%s)' % (i, i, t) for i, t in OTHER), LIMITS)
    open(os.path.join(OUT, "index.html"), "w").write(page("index.html", "Taken apart: five sheets as components", "Five composite sheets cut into parts, named as components and rebuilt in code.", body))
    json.dump({"note": "Regions are hand-set boxes in source pixels of field-atlas/media/<id>.webp. One reader. 'live' names a part in disassembly/parts.js.",
               "sheets": [{"id": s["id"], "title": s["title"], "world": s["world"], "made": s["made"], "parts": [{"n": i, "name": p[0], "box": p[1], "component": p[2], "reads": p[3], "becomes": p[4], "live": p[5]} for i, p in enumerate(s["parts"], 1)]} for s in S]},
              open(os.path.join(OUT, "parts.json"), "w"), indent=1, ensure_ascii=False)
    print("disassembly: %d sheets, %d parts, %d rebuilt, %d component kinds" % (len(S), n, b, len(comps)))


if __name__ == "__main__":
    build()
