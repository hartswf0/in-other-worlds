Rebuild (from this folder's parent): python3 build/cut_objects.py && python3 build/build.py && python3 build/finish.py && python3 build/rebuild.py && python3 build/ledger.py
Needs: cells/put/build/{law,rig,runtime}.py, cells/put/layers/hand_*.png + hand_rig.json, cells/put/world.json, cells/put/logs/ticks.json (for the replay check),
sources/clips.json, and decoded frames under sources/refuse/fr_<clip8>/%04d.png (ffmpeg -vsync 0 from the four archive clips).
