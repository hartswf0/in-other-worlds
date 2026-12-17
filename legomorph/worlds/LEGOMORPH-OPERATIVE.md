# LM/6 — Operative LegoMorph

The rendering program, not its framebuffer, is the source material. This prototype contains **no browser-created iframe or page screenshot**. Forge compiles a same-origin source document into the current browsing realm, retains its original program, and obscures the original document with a full-world renderer. The native source remains available for layout, events, and simulation. It does not display a live iframe or rasterize a page into a single face.

## Three entrances into the material

* **HTML/CSS:** computed CSS layout is spatialized into pieces. Text is printed individually on tile faces; image/video assets can be applied to individual face materials. Controls are bound to the live source elements rather than copies. Source events still execute. Links compile the next same-origin document.
* **Canvas 2D:** install hooks before the source scripts run. Capture transforms, path vertices, stroke/fill operations, rectangles, arcs, ellipses, sampled curves, text and image references. Vector path fills are scan-converted in geometry, boundaries into linked studs/plates. Canvas text and source image/video assets are face materials, not screenshots. Nothing calls getImageData or reads rendered pixels. The original Canvas source continues to execute for logic and texture dependencies.
* **Three.js:** compile the scene/render boundary to traverse the live scene graph. Consume geometry attributes, indices, draw ranges, world matrices, vertex colors and material uniforms. Point clouds form source-index-addressable voxel clusters; lines become connected part segments. For the Golden Splat, the CPU vertex deformer directly translates its original shader's pulse, contraction, trailing phase and jitter; material variation comes from its shader uniforms and attributes. Ten original physics-chain tentacles are read from their live positions. The rig and simulation update methods are unchanged; the original visible WebGL draw is replaced by LMForge.three. Wave's animated vertex field uses the source's real BufferGeometry. Generic Three.js shader objects without adapters expose pre-shader vertices.
* **Raw WebGL (experimental):** capture bound typed-array buffers, float attribute pointers, drawArrays and indexed draw calls. Map pre-shader attribute positions to parts. This is not an arbitrary GLSL decompiler or complete WebGL2 state emulator.

## Operate

Tap a physical DOM control to send its action to the source. Tap a jelly brick to pulse the live rig; drag the jelly to swim, drag the sea to orbit, wheel/pinch to scale. Long press a non-base piece for 480 ms, then drag to relocate or release onto the rack. The source address tracks live positions. Dropping a source point cluster modifies the original BufferGeometry attribute array, including each mapped source index. Source-controlled line/Canvas positions use operative placement offsets; solver-owned physics trajectories are not silently rewritten. LDraw import/export uses editable placement records; edits are local and Undo reverses recent changes. Foreign-source rack pieces are saved material samples with source links, not independent live copies of their owning programs.

The catalogue is the existing 359-repository Elsewhere data, grouped into 11 physical islands. The island caption is a zoom target, and each repo brick opens the compiler with its corresponding site. Repositories without published sites open their original repository.

## File format

Type-1 LDraw records use source-coordinate positions (50 LDU to one scene unit), direct RGB color and matrix-scaled part IDs. Each record is preceded by `0 !LM_OP` with source URL, stable operator address, source command index or vertex indices. Parts are based on stud/plate/tile shapes; arbitrary scaled geometry is intentional and is not a promise of physically constructible official sets.

## Limits

Not universal web emulation. Browser same-origin and script policies still apply. Source URLs are fetched and recompiled in the current realm; inline render-boundary rewrite is a practical adapter, not a full JavaScript parser. Shadow DOM, external module rendering not routed through the captured boundary, complex CSS, arbitrary GLSL displacement, WebGPU, audio, protected media, offscreen workers, Canvas Path2D and pixel-only operations require further adapters. Raw GL reports pre-shader geometry. Video assets are individually textured where permitted. Source scripts that depend on the exact location pathname or trusted input may need adapters. Translating fragment shading exactly into pieces is an approximation; physical brick relief deliberately replaces pixel-identical raster output. Cross-page running state is not retained (no hidden browsing contexts). Geometry and placement records persist, not arbitrary JS state.

## Regression

`test-operative.cjs` exercises the actual Wave Explorer source and Contaminant Jelly source against intercepted source files, including the real Three.js module and rig generator (unneeded remote postprocessing/media dependencies are stubbed in the test fixture). It checks no iframes, assembled piece counts, source shader/physics motion, writeback and source control events. The deployed compiler fetches the original portfolio sources.
