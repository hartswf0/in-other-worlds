#!/usr/bin/env bash
# Build each falsifier as a full copy of spec/ with ONE change, then run the checker
# with a fresh cache. A falsifier passes (is "rejected") only if antt exits 1.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"; SPEC="$HERE/.."; ANTT=/home/user/anthropics/rattle/antt/target/release/antt
mk() { rm -rf "$HERE/$1"; mkdir -p "$HERE/$1"; cp -r "$SPEC/antt-project.json" "$SPEC/src" "$HERE/$1/"; }
run() {  # name file
  ( cd "$HERE/$1" && ANTT_CACHE_DIR=$(mktemp -d) "$ANTT" check "src/$2" > "$HERE/$1.out" 2>&1; echo "EXIT=$?" >> "$HERE/$1.out" )
  echo "$1: $(tail -1 "$HERE/$1.out")"
}
# F1 (T1): a wheel whose pocket takes two balls per detent step
mk F1-two-per-detent
python3 - "$HERE/F1-two-per-detent/src/Dispenser.antt" <<'PY'
import sys; p=sys.argv[1]; s=open(p).read()
old="    go (suc h) zero = record s { hopper = h; pocket = 1 }"
assert old in s
s=s.replace(old,"    go (suc (suc h)) zero = record s { hopper = h; pocket = 2 }\n    go (suc zero) zero = record s { hopper = 0; pocket = 1 }")
open(p,'w').write(s)
PY
cat >> "$HERE/F1-two-per-detent/src/T1.antt" <<'A'

-- negated instance: one coin, one forward detent (p = 1) from a hopper of 5 gives 2 balls
f1_witness : ((run 4 1 (fresh 5) (coin ∷ fwd ∷ [])).out ≡ 2) × ((run 4 1 (fresh 5) (coin ∷ fwd ∷ [])).coins ≡ 1)
unfolding run step step_coin step_fwd advance load_at load dump fresh
f1_witness = (refl, refl)
A
run F1-two-per-detent T1.antt
# F2 (T2): the pawl left out (the forward step ignores the coin)
mk F2-no-pawl
python3 - "$HERE/F2-no-pawl/src/Dispenser.antt" <<'PY'
import sys; p=sys.argv[1]; s=open(p).read()
old="step_fwd k p s = cond s.paid (advance k p s) s"
assert old in s
s=s.replace(old,"step_fwd k p s = advance k p s")
open(p,'w').write(s)
PY
cat >> "$HERE/F2-no-pawl/src/T2.antt" <<'A'

-- negated instance: no coin, one forward detent (p = 1) gives a ball
f2_witness : (run 4 1 (fresh 5) (fwd ∷ [])).out ≡ 1
unfolding run step step_fwd advance load_at load dump fresh
f2_witness = refl
A
sed -i 's/^from forge.Dispenser use \(.*\)$/from forge.Dispenser use \1, advance, load_at, load, dump, fresh/' "$HERE/F2-no-pawl/src/T2.antt"
run F2-no-pawl T2.antt
# F3 (T3): a feed channel 2d wide (70 LDU = 2 x 35)
mk F3-channel-2d
sed -i 's/^tube_x = 60$/tube_x = 70/' "$HERE/F3-channel-2d/src/T3.antt"
grep -q '^tube_x = 70$' "$HERE/F3-channel-2d/src/T3.antt" || echo "F3 PATCH FAILED"
run F3-channel-2d T3.antt
# F7 (T7): a 12-tooth gear with a 24-tooth gear at 2 studs, claimed as a legal mesh
mk F7-12t-24t-2studs
cat >> "$HERE/F7-12t-24t-2studs/src/T7.antt" <<'A'

f7_claim : Mesh 12 24 2
f7_claim = omega
A
run F7-12t-24t-2studs T7.antt
