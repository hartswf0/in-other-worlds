# LM/5 — Native material

**An HTML element is a live LDraw part. An LDraw part is an addressable HTML element.**

LM/5 returns to Elsewhere's LM/3 archipelago and browser-backed spatial world, rather than sending the operator to a separate remeshed game. Its material is actual live HTML and its own CSS and JavaScript. There is no bitmap substitution for a placed native element.

## Operating the world

- Tap or scroll normally. The original document is running.
- Hold an element for 520 ms to lift it. Drag directly to another place, or release onto the physical rack. On mobile, holding and releasing first, then pulling the rack brick, avoids interference with the browser scroll gesture.
- Drop a part back onto its own document: a compatible flex/grid/list sibling is a DOM insertion socket; otherwise move it by an independent CSS translate. The node itself, its original event handlers, and its owner document remain.
- Navigate to another source and pull a piece in from the rack. For a retained source, a clipped projection of its native browsing context renders the original node. It retains its original event path. Multiple owning contexts can coexist on the physical deck. This is a composition of live documents, not cross-context JavaScript transplantation.
- Grip is a physical tool for moving canvases, fields, and games without making their normal gestures unusable. Undo reverses the last placement in the active source document.
- Down/up LDraw bricks export and import the actual document's placement records. The export contains addresses, part IDs, material colors and transforms (20 LDU per 28 CSS px), not input values, script copies, images or screenshots.
- 0 !LM_NODE identifies a DOM node by source URL, selector, and tag. An edited type-1 line changes the live element's LDraw position and, when changed, color/scale/rotation. CSS variables --lm-dx, --lm-dz, --lm-color, --lm-scale-x, --lm-scale-z and --lm-angle are the editable material bindings.
- Layout edits and pocket addresses are persisted locally. Active browsing contexts retain their JavaScript state until they are destroyed. Reload restores recorded placement, not arbitrary game state.

## Native language for new projects

Call LMNative.register() in a document to define ldraw-assembly and ldraw-brick. The latter is an ordinary custom element with real HTML children. The attributes part, x, z, width-ldu, depth-ldu, color, and angle define its geometry. Native DOM events, forms, CSS and JavaScript are not replaced.

## Scope and engineering boundaries

Same-origin documents are accessible, so this version supports the portfolio. Cross-origin sites still obey browser isolation. Owner-context composition preserves event delegation and direct events without adopting nodes into unrelated documents. It does not guarantee arbitrary changes to a framework-owned DOM won't be reconciled away, or that every CSS clipping, top-layer, transform, sensitive input, pointer-lock, and fullscreen behavior will survive a move. A parked token on its currently active owner page represents the native node; a retained foreign owner frame renders the actual piece. CSS positioning changes can alter layout or hit-test assumptions in source-specific code. Source addresses from dynamic or reordered pages may require stable IDs for replay.

Tested locally using native browser interactions: actual node identity and delegated clicks before/after CSS translation, DOM reorder, popup portal in same owner and parent, and position changes driven by exported LDraw records. The Tide/Beacon native instrument is a regression fixture with a canvas, range, CSS animation, delegated controls, text field, details and real hyperlinks. LM/4 direct geometry remeshes remain available separately.
