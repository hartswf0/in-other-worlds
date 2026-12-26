# Estuary

[Play the fourteen worlds](https://hartswf0.github.io/in-other-worlds/experiments/studs.html) · [Whole table](https://hartswf0.github.io/in-other-worlds/experiments/studs.html#all) · [Previous thirteen](https://hartswf0.github.io/in-other-worlds/experiments/studs-table.html)

## Building by hand

The empty banks between River and Rain are the fourteenth world. Pull a door by its frame, carry the crossing by its rails, or lift the storm by its cloud. Drag the wood to pan. Pinch or wheel to zoom. Tap bare wood for the wide view.

Drag individual exposed bricks onto the studs. When a piece also belongs to a movable assembly, hold it until it lifts to detach an eligible brick. Pull the top piece first. Tap a loose brick to play its remembered action. Hold and release it to turn it a quarter turn when there is room. Drag it out to put it back. Replacing a mechanism returns the one it displaced. A two-finger tap or Ctrl/Cmd Z undoes the last placement in this session.

Hold the smooth navy tile at the front left of Estuary for about a second and release to download your own MPD. Hold for two seconds to save the entire table. Ctrl/Cmd S and Ctrl/Cmd Shift S do the same on a keyboard. The browser keeps the layout locally when storage is available.

## Three builds

* [Fourteen.mpd](Fourteen.mpd) contains the thirteen original sets around an 86-piece empty crossing site. Each scene has its own named subassemblies and steps.
* [Floodgate.mpd](Floodgate.mpd) is the same inventory after the red door, memory, storm, timber span and a visitor have moved. Inspect the holes in the donors.
* [Estuary.mpd](Estuary.mpd) is a standalone build exported during touch testing. It adds River's tree and a flower. The door is hinged open.

[Fourteen-Parts.csv](Fourteen-Parts.csv) counts the whole table, with 2,343 pieces in 321 part and color combinations. Do not buy the example builds separately.

## Under the table

The game expands Fourteen.mpd, reads real part references, and picks against the transformed triangles. Its HTML includes the model, JavaScript, LDraw.org geometry buffers, attribution and licenses. The numbered part instances survive moves. The saved MPD uses physical colors and rest poses, with the Estuary door angle and occupied bank preserved. Activity lights and temporary lifts are animation. LDraw readers display the construction. The HTML runs the rules.

The two crossing plates locate on four studs. The weather, door and visitor use separate bearings. The black 3795 strip uses two diagonal studs. Loose pieces use measured stud footprints and top contacts. Some modules need their own clearance, so an occupied site may return smaller parts to their donors. The foundation, concealed supports, hinge halves and other captive parts stay together in the browser.

A new action passes through the installed modules. Changing a part changes which signals get through. An ordinary brick remembers its donor's most recent action, falling back to its column of the donor's strip. The model export includes comments for the carried beats.

## Checks

Both full MPDs were reopened and expanded to the same inventory. The example crossing was checked with the visitor on both banks and with both decks. Checks included mating points, rigid transforms, non-mating mesh intersections, vertical removal samples and a door sweep. The 15 optional left-bank assemblies were checked separately with the timber crossing in place. Browser tests covered picking, drag and drop, replacement, undo, local restoration, strip playback and MPD export. Free builds use stud and clearance constraints. Arbitrary combinations have no guarantee against overhangs, interference or weak clutch. No physical build was tested.
