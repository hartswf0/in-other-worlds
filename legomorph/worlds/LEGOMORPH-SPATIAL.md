# LegoMorph Language / LM/3: assembled and loose matter

**HTML is structure. CSS is material. Browser behavior is authoritative.**

LM/2 rasterizes individual elements. It is useful for detachable pieces, but cannot preserve exact HTML layout or every behavior of the original browser. LM/3 keeps the actual native document mounted on the flush planar face of a physical assembly. The browser lays it out at the operator's normal viewport dimensions. The physical substrate is partitioned using measured DOM rectangles rather than guessed row spacing. Only cutouts become independent molded pieces.

## Operations

- Tap and scroll the assembled source normally. Native source navigation, CSS animations, menus, selects, canvas, video and keyboard interactions remain native.
- Hold a heading, image, link, or control for 520 ms to lift it. The held footprint is removed visually from the original page without changing its HTML layout. The extracted piece is mapped to a real textured mesh in the side dock.
- Alt-lift a complex native surface on desktop. Shift-hold selects a containing component where one exists.
- Drag a docked piece onto the active page, and drag it back out to store it. Returning a piece to its original socket reassembles the surface.
- Same-origin hyperlinks load into the same physical assembly. When a piece has been extracted, its source browsing context is kept alive for the remainder of the session.
- The dock retains up to 30 pieces across page navigation and stores eligible non-form material snapshots in this browser's local storage. Reloaded pieces keep their image and provenance; they do not magically restore a discarded execution context.
- External destinations open normally when same-origin traversal is unavailable. Native browser restrictions on embedding, media pixels and authenticated forms still apply.

## Source study

The prototype consumes actual DOM geometry and runtime interaction inventory on each page. Initial representative audits inspected Elsewhere (125 anchors, 25 buttons, native disclosure and game logic), Role Deck (eight buttons, select, disclosure and card state), Moto (713 anchors), Wygwyl (153 anchors, 31 buttons, select, disclosures and CSS animations), and Beacon (canvas interaction).

The deployed interaction study exercises true native layouts, menu expansion, select controls, CSS state changes, moving film and animations, image extraction, cross-page hyperlink navigation, and placement of the extracted Wygwyl image on Role Deck.

## Boundary

Assembled fidelity comes from the actual browser surface, not from a universal DOM-to-WebGL renderer. The flush page is a native document projected onto the physical deck; independent pieces are WebGL textures when readable. Styled clones in detached pieces are an approximation, particularly for nested cross-origin frames, canvas buffers and complex compositing. Only original same-origin handlers remain live while their source frame is retained; a detached copy is not a complete autonomous program. Changes are local compositions, not edits to the original portfolio repositories. Mobile gestures and every portfolio project require further testing.
