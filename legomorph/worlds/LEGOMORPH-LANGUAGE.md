# LegoMorph Language / LM/2

Information has a material, address, footprint, surface, parent, and operation.

LM/2 retains the LM/1 DOM-to-physical grammar and adds optical material. A document is compiled from live same-origin HTML, with stable DOM paths, actual element rectangles, semantic roles, CSS, color, visual element types and original control wiring. CSS color is no longer reduced to a palette. Source hierarchy becomes support plates; side-by-side source elements become neighboring assemblies.

| Source | Physical material |
| --- | --- |
| HTML text and controls | Molded assemblies with native CSS-composed faces; physical press, drag and input |
| CSS paint | Actual computed color, gradient, background images, borders, shadows, typography, layout, and generated content on the face |
| SVG and decorative shapes | Graphic plates retaining the source visual |
| Image | Pixels mapped to a stud-bordered physical face |
| Native video and canvas | Live face texture, updated for visible media |
| Embedded media | When permitted, a native surface mapped to the projected face footprint |
| Containers | Actual painted structural support plates |

The optical compiler clones the rendered element with computed styles, inlines accessible image assets, and rasterizes the styled element through the browser's SVG foreignObject renderer. The result becomes an origin-clean canvas texture on a real 3D mesh. It is not an image of the entire site. Video and canvas use direct pixel copying where origin-clean. WebGL's security rules still apply: protected content cannot be read as a texture. Native media faces use the same projected footprint when texture access is unavailable. The operator taps real physical controls, pauses/plays native video, follows source links, and drags bricks to write live CSS translation.

The assembly is session-local. The source stays mounted offscreen; blueprint export includes physical positions and CSS, not the original scripts or form values. Longer pages extend across physical decks. No fixed project panels.

Limitations: the clone is a rendered approximation, not a complete browser implementation. Exact web fonts, complex compositing, animation, pseudo-elements, SVG external references, shadow DOM, trusted input events, WebGL canvases with discarded buffers, and protected/blocked embeds can differ or fail. Native media overlays are projected surfaces rather than WebGL textures, and cannot always reproduce physically occluded surfaces. The original page remains available from its physical Live brick.
