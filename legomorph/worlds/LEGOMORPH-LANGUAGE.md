# LegoMorph Language / LM/1

**Information is a part.** An element is not a screenshot. It has a material, an address, a footprint, a printed face, a parent, and an operation.

## Grammar

An LM/1 document has a title, source URL, measured viewport, ordered parts, and container records. Each part carries a stable DOM-tree path, HTML tag, semantic kind, role, text, source rectangle, selected computed CSS, material, parent, and optional link or control type. Runtime DOM references are deliberately not serialized. A blueprint contains the grammar and its physical assembly: dimensions in studs, world positions, height, color, and user offsets. Form values and checked state are omitted from the blueprint.

| HTML | Material form | Operation |
| --- | --- | --- |
| Heading | Raised printed header brick | Reading |
| Text, lists, code | Thin printed plates, reflowed into readable courses | Reading |
| Section, form, styled group | Supporting tiled foundation | Group membership |
| Button, label, submit | Raised tactile brick | Press; invoke source control |
| Link | Printed raised link brick | Follow original anchor in live source |
| Input or editable element | Recessed text field brick | Enter value; dispatch input/change |
| Select | Field brick | Tap to cycle options; dispatch change |
| Checkbox or radio | Marked raised brick | Toggle original control |
| Range | Dial brick | Tap at physical position to set value |
| Image, video, canvas | Framed printed media tile | Snapshot where readable; simple media/canvas actions |

CSS becomes material: background quantization, typography, source row proportions, spacing, and container support; dimensions quantize to studs. Live DOM events and changes are reflected back into the assembly; moving parts writes CSS translate in the live document and records spatial offsets. The source page stays mounted offscreen, not projected onto the canvas. This is a session-local interpretation, not a write to the original repository.

Each build is a temporary physical island in the existing Elsewhere archipelago. Tap a project brick to assemble the project. The return, original, blueprint, and next-deck bricks are physical gateways, not fixed menus. Longer pages have multiple decks.

## Boundaries

LM/1 is a DOM/semantic compiler, not a native-browser renderer or universal JavaScript emulator. It reads same-origin accessible HTML. Cross-origin, non-published, and unreadable pages get an explicit physical source landmark. A canvas or video is represented as a readable still when allowed; synthetic events cannot reproduce every trusted browser input or game interaction. Complex widgets, shadow DOM, CSS pseudo-elements, full stylesheet cascade, animations, media, nested framing, and all possible CSS layout behavior are not fully translated. The original source remains available on the Live brick. Source CSS edits are local to the session; the blueprint retains spatial offsets, not hidden source scripts or user form values.
