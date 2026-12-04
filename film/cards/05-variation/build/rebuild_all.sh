#!/bin/sh
# Card 05: rebuild the film from a clean checkout. Needs python3 (numpy, cv2, PIL) and ffmpeg.
# Reads only committed files: cells/*/layers, cells/*/*.json, cells/*/build, build/, ref/card.png, stage.py.
# (The archive clips are needed only to re-CUT the layers, which is cells/as-it-was/build/run_all.sh and cells/other-bodies/build/01_cut.py;
#  cells/as-it-was/build/05_sound.py also measures one clip's sound if the cache is present and skips that measurement if not.)
set -e; cd "$(dirname "$0")/.."
mkdir -p sources/as-it-was sources/let-go sources/other-bodies sources/chorus sources/world-otherwise sources/film/r1
(cd cells/as-it-was/build && python3 05_sound.py > /dev/null)          # the five handmade sound stems (wav, git-ignored)
(cd cells/let-go/build && python3 sound.py > /dev/null)
(cd cells/other-bodies/build && python3 04_sound.py > /dev/null)
(cd cells/chorus/build && python3 04_sound.py > /dev/null)
(cd cells/world-otherwise/build && python3 03_sound.py > /dev/null)
for c in c1 c2 c4 c5; do python3 build/restage.py $c > sources/film/r1/$c.log 2>&1 & done   # every shot re-rendered from the layers
python3 build/restage_cell3.py > sources/film/r1/c3.log 2>&1 &
wait
python3 build/film.py render 15       # frames -> film.mp4, poster.jpg, side-by-side.jpg, film_trace.json
python3 build/film.py hash            # second pass in a fresh process; compares frame hashes
python3 build/check.py > sources/film/check.log    # measurements on the released file -> checks.json
python3 build/provenance.py > /dev/null            # ledger.json, credits.json
python3 build/s198.py > /dev/null
