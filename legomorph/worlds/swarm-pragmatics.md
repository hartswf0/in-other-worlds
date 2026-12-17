# Swarm 1 — Pragmatics: a sign is its use

**Operator:** Operational Pragmatist / Stepping Stone Collector. Abandoned target: an intrinsic universal "switch" icon. Novelty bait: one unchanged native button can acquire unrelated actions from three real source-derived contexts. Deceptive step: the exact same button clicks in a dead dock but has no context from which to inherit behavior. Repair: an explicit copper connection binds that dock to the last inhabited context; the button stays physically isolated and the original relation is visible.

## Three source specimens

- **Railway:** [the-fork/RAILWAY GAME/railway-full-integration.html](https://github.com/hartswf0/the-fork/blob/main/RAILWAY%20GAME/railway-full-integration.html), verified blob SHA `a582d6315dda8b706211e719e3b3f85d26286ea8`. Lines 1228–34 define track radii (15,18,12,20,10), 1560–68 build circular curves, 1769–80 maps a 45-meter square world to a 9×9 clamped collision grid, 2119–60 gates collision and pauses, 2185–2204 switches radius and resumes. These operations have been adapted to a native canvas running a live locomotive: move its route with SHIFT, independently pause/resume or switch, toggle collision obstacles by tapping studs. Actual collision pauses the train. No original language-model API, chat system or full Three.js railway is loaded.
- **Film:** [cineosis-lab/lab/wygwyl.html](https://github.com/hartswf0/cineosis-lab/blob/main/lab/wygwyl.html), blob SHA `f8e9c727fa7eb80d8e51c7334e8a55a763f6153c`. Lines 114–135 specify cuts, release assets, binary-search shot index; 185–201 update time/head/shot and seek; 200–221 switch cuts while keeping time/play state. Both actual Suite and Drift patch JSON lists were retrieved from `lab/wygwyl/cuts/{suite,drift}/patches.json`; 169 original shot boundaries, chapter indices and clip titles per cut are embedded. The video uses the original native HTMLMediaElement controls and verified release-asset references, not a generated or flattened film: `https://github.com/hartswf0/cineosis-lab/releases/download/wygwyl-v1/wygwyl-suite.mp4` and `.../wygwyl-drift.mp4`. Metadata: Suite 132,806,837 bytes; Drift 122,758,330 bytes. The actual online streams may fail or need time to load; the actual source shot index remains seekable and an explicit failure status/link is shown.
- **Field:** [unsettled-atlas/field-of-unsettled-coordinates-mobile-time-map.html](https://github.com/hartswf0/unsettled-atlas/blob/main/field-of-unsettled-coordinates-mobile-time-map.html), blob SHA `53af1c494720e4f8933e79738e60e46485c98402`. Lines 416–433 give seven thresholds and five zones; 488–492 define terrain; 550–556 define segment distance and route membership; 750–772 specify pathways and six sensor positions; 912–919 toggle contested arrangement and normalization (-18 / +9); 1030–1037 toggle scan; 1059–1077 adapt movement speed and normalization depending on path; 1079–1088 interpolate contested transforms. All seven threshold positions/names, five zone locations, route segments, six sensors, terrain/route math and contested normalization deltas drive a living canvas field. The alternate path shapes are a new interpretation, not verbatim original transforms. Movement, scan and inspect remain usable whether SHIFT is present or not. This is not the full original 3D simulation, its 38 people, full annotation system, or the genuine original UI.

## Try it

1. Press the gold SHIFT brick already seated in the Railway. It switches the radius, resumes after collision.
2. Grip its studs and drag to Film (or tap grip, then tap a destination). The exact DOM node is moved, not copied. Press SHIFT to switch cuts at the same film time.
3. Seat it in Field and press. The existing route is questioned, hidden alternatives appear and normalization drops. Native scan/walk/inspect still operate independently.
4. Seat it in the unwired dock. Press SHIFT. **The native press increments; no inherited operation fires.** This is the counterexample.
5. Connect the copper relay to the last inhabited context. Press SHIFT in the dock: that context now operates without moving the brick. Open the contact to disconnect again.

The physical stud is a grip; the button face is a standard native button. Each lived world owns its delegated listener. The inert dock has no handler until the explicit relay connects. Meaning is neither intrinsic to the label nor entirely bound to physical ancestry: the relation itself is a portable specimen.

## Browser proof

Actual Chromium headless Playwright test, local standalone page: desktop 1280×900; emulated 390×844 touch mobile. For deterministic native-media transport testing, browser network routing supplied a local 30-second VP8 WebM test pattern with byte-range support in place of the remote film. **This fixture was only in test harness; it is not included in the standalone HTML and does not verify original-footage playback.** Remote media asset links are independently verified by the GitHub release metadata, while the HTML player requests the real original files. A separate unmocked local headless test received ERR_EMPTY_RESPONSE and MediaError code 4 from the release request; the page correctly reported stream unavailable, kept the real source shot index, and offered the original MP4. The final experiment also allows opening the downloaded cut as a native local video file. This runtime did not establish real-video playback.

- Railway starts main radius 15, actual obstacle collision counted, SHIFT advances track to 18. Independent native switch advances to 12.
- Mouse pointer drag moves the exact original SHIFT DOM node from Railway to Film. The button listener is still native.
- Native video seek to 12.5 sec gives shot 2; SHIFT swaps to Drift at 12.5 sec, independent change-cut swaps back to Suite at 12.5 sec. Native currentTime tested, not just displayed string.
- Field SHIFT toggles contested true and normalization 64→46.
- Dock press: nativeCount 4, routedCount 3, field still contested.
- Copper contact and dock press: nativeCount 5, routedCount 4, field restored; sign remains docked identity=true.
- Native scan independently activates.
- Touch tap-grip, touch destination, touch SHIFT works in mobile; width 390 = viewport width; no sideways overflow.
- Zero page-level JavaScript errors in both desktop and mobile proof runs. 

The experiment is deliberately modest visually: an original three-specimen tabletop and physical conductors, not a complete morph of Elsewhere. Actual video network/codec performance will depend on client browser and GitHub release availability. The big next fork is a physically transportable connection with explicit capability signatures, not a bigger deck of button-shaped wrappers.
