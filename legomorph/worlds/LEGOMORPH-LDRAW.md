# LM/4 — Adaptive LDraw Morph

LM/4 separates meaning, state, and physical realization. It does not screenshot a scene and paste it onto a board.

## Live language

The shared record is `{part,color,x,y,z,matrix,source,text}`. Transforms in this grammar use LDraw coordinates (+Y down) and 20 LDU per stud. Scene adapters consume Three.js's native Y-up positions and convert them to real instance transforms. Seven actual LDraw parts and 22 nested primitive/subpart files are embedded with original author/license headers.

- LDraw type-1 model records: part, direct color and affine transform, with optional `0 !LM` provenance.
- HTML: `<lm-part part="3024.dat" color="#caa05a" x="0" y="0" z="0" matrix="1 0 0 0 1 0 0 0 1">text</lm-part>`.
- CSS: `--lm-part`, `--lm-color`, `--lm-x`, `--lm-y`, `--lm-z`, `--lm-matrix`, optional encoded text/source.
- JSON: same record.
- Browser document: measured bounding boxes, computed colors, native text and links can be compiled into scaled part records with `fromDocument`. The standard DOM skin does not yet replace every graphic with 3D geometry.

The Forge binds all four editable grammars to one real Three.js assembly. Download the current LDraw model. Holding a scene instance for 620ms copies a part and its source to a cross-page local rack; dragging a collected part into a scene creates a separate physical object. The rack preserves part and color, not executable game logic.

## Native source adapters

- Wave: original 200 × 40 live vertex field, scroll-dependent equation, colors, camera, and native HTML. Adaptive stud plate instances read the actual source buffer every frame; physical resolution is lower than original sampling.
- Contaminant Jelly: original character chooser with original RIGS and movement/chain simulation. Golden Splat follows its exact native point displacement in CPU code; line segments follow native Verlet chain positions. All ten rigs have geometry adapters. Other custom GLSL deformations and color effects are approximations; film textures with accessible UVs are sampled into individual tiles. Marine snow is also made of parts.
- Elsewhere routes Wave and Contaminant Jelly selection directly to the immersive adapters. Other same-origin documents keep the previous browser-backed physical dock and get semantic part identities and molded CSS faces. Original world navigation is retained.
- Original source links are kept. The Jelly chooser's Swim link opens the original game, not a fully ported game engine.

## Coverage boundary

This is an extensible compiler and two source adapters, not a universal lossless HTML/CSS/GLSL/JS-to-LDraw interpreter. Source semantics, animation and spatial translation are distinct. Unsupported games still need scene-specific adapters. Cross-origin input, DRM and inaccessible textures remain browser-constrained. The native HTML remains authoritative for layout and accessible interaction. No React.

Local tests verified all seven DAT meshes and source simulation updates for all ten jelly rigs, using the original source module with the unused custom-own-jelly import stubbed; all matrices were finite and CSS/LDraw round-tripped. Visual browser tests are separate.

## Document forge

The physical LDraw block on the side dock compiles the visible viewport into independent smooth tiles, using measured DOM footprints, foreground/background, font and source provenance. Actual image URLs and permitted video textures are individually printed on those parts; accessible canvas/SVG graphics can supply a per-element snapshot. The resulting scene has no parent screenshot and can be edited in any of the four languages. Linked tiles remain navigable. It is a view of the current layout rather than a replacement for the native document's complete interaction model; generic canvas snapshots are not real game ports.
