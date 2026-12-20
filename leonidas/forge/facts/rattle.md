# Rattle facts (Observer, FORGE pass 1)

- **Repo:** `/home/user/anthropics/rattle` at `3237c1496bb7566637d2bacf51c67d8c984d4e56`, committed 2026-12-17. It was read only.
- **Paths:** paths below are relative to `/home/user/anthropics/rattle/rattle/`.

## What a ray-tracer scene accepts
Source: `examples/ray_tracer/optics/src/lib.rt`, 68 lines, `#![total]`.

- `Scene { things: Vec<Thing>, sun: Sun, sky: Color, camera: Camera, width: u16, height: u16, noise: Vec<[u16; 16]> }`
- `Thing { shape: Shape, color: Color, gloss: u8 /* 0 matte .. 255 mirror */, glow: Color }`
- `enum Shape { Ball { center: Point, radius: i16 }, Block { low: Point, high: Point } }`
  - Only spheres and axis-aligned boxes are allowed. There are no cylinders, no rotation and no meshes.
  - `optics/specs/Solids.antt` defines the shapes:
    - `block low high p = In low.x high.x p.x × In low.y high.y p.y × In low.z high.z p.z`
    - `ball center radius p = length (p ⊖ center) ≤ radius`
- `Sun { center: Point /* direction */, radius: i16, color: Color }`
- `Camera { eye, corner, right, down: Point }`
- **Coordinate type:** `Point { x: i16, y: i16, z: i16 }`, documented as "in units of 1/32768".
  - `optics/specs/Space.antt` lines 49–53 define `fixed n = rat (int n) / 32768`.
  - So the whole world is the cube [−1, 1) with a resolution of 2⁻¹⁵.
- **Color:** `Color { red: u8, green: u8, blue: u8 }`.

### How a scene is written
- Scenes live in `examples/ray_tracer/scenes/src/`. That folder holds `lib.rt`, `stairs.rs`, `town.rs`, `room.rs`, `hall.rs`, `desk.rs` and `tools/`.
- They are written in the **Rust dialect** (`#![dialect(Rust)]`), with "no contracts", because "every `Scene` is valid".
- Each scene is a `pub fn scene(width: u16, height: u16) -> Scene`. It is registered in the `match` of `scenes::named(name, width, height)` in `scenes/src/lib.rt`, and its module is added with `mod`.
- The helpers are in `scenes/src/tools/props.rs`:
  - `at(x, y, z) -> Point`
  - `rgb(r, g, b) -> Color`
  - `paint(r, g, b) -> Material`, with `.gloss(n)` and `.glow(r, g, b)`
  - `material.block(x_range, y_range, z_range) -> Thing`
  - `material.ball(center, radius) -> Thing`
  - `material.pillar(x, y_range, z, reach)`
- `stairs.rs` is a 56-line example made of blocks and balls only.
- **Axes:** the scenes' `lib.rt` says "In all of them y is up". LDraw has −Y up, so an LDU-to-scene mapping must flip y.
- The scale must fit i16. For example, 32 units per LDU maps a 32 × 32 baseplate (640 LDU) to 20 480 units. That is a design choice, not a fact.
- **Refusals:** the driver `demo` calls `ordinary::check(&scene)`. Its refusals are listed in `demo/src/flaws.rs` and `ordinary/specs/Flaws.antt`:
  - **z-fighting:** two things that overlap in all three axes, have a flush face, and differ in color, gloss or glow. Blocks that only touch at a face do not overlap, so they are allowed.
  - any color channel = 255 ("the limit is 254")
  - a camera inside or on a thing
  - a block with no volume
  - a view with no area
  - a sun radius of 0
- **Render command:** from `examples/ray_tracer/README.md`, `bazel build //examples/ray_tracer/demo`, then `bazel-bin/examples/ray_tracer/demo/demo fast <scene> W H > out.ppm`.
- The `claim` binary is "the same renderer as a whole program, whose `main` carries the contract on the picture it writes".

## Toolchain on this machine
- `rattle/build/rattle` (full path `/home/user/anthropics/rattle/rattle/build/rattle`) **does not exist**. The `build/` folder is absent.
- `bazel` is **not installed**: `which bazel` finds nothing.
- `antt` is not on PATH. The Commander's background AnTT build is writing `antt/target/release/`, and I did not touch it.
- `rustup`, `cargo` and `gcc` are present.
- The machine has 4 cores and 15 GiB of RAM (`free -g`: total 15). `df -h /` shows 41 G available. The CPU has AVX2.

## What R2 would cost (`rattle/README.md`)
- **"Building from source":** bootstrapping takes "four to six hours on 12 cores with 32 GiB of memory".
  - It also needs rustup, network access, Bash ≥ 4.4, coreutils ≥ 8.31 and `../x86-model`.
  - The steps are `(cd ../antt && rustup target add x86_64-unknown-linux-musl)` and then `./bootstrap.sh`.
  - The output is `build/rattle`, which is rebuilt 4×, and the last two builds must match byte for byte.
  - A later `./bootstrap.sh build/rattle` takes about 45 min.
- **"Getting started":**
  - It needs x86-64 Linux with AVX2, **16 GiB** of memory, about 10 GB of disk, network access, gcc, and Bazelisk installed as `bazel`.
  - The first Bazel build checks the logic and std library in "about 5 minutes on 12 cores".
- **"Testing":** about 90 + 45 min on 12 cores, with 32 GiB of memory and 100 GB of disk.
- **Verdict for this machine:** R2 is **not reachable**.
  - The machine has 15 GiB, against 32 GiB for the bootstrap and 16 GiB even to use a built compiler.
  - It has 4 cores, against the 12 the time estimates assume.
  - Bazel is absent.
  - At best this is a scaling guess, R0: 4–6 h × 12/4 cores ≈ 12–18 h, even if memory allowed it.
