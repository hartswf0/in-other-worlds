Rebuild (from the cell folder), each stage its own process:
  python3 build/cut_objects.py
  python3 build/build.py twin      # run A executed, trace + snapshots stored
  python3 build/build.py fork      # run A's stored world after tick 7 restored, changed command issued at tick 8 -> run B; instrument hash written
  python3 build/build.py trials    # checks the instrument hash against the file from the fork stage, then held-out trials + outcome table
  python3 build/build.py frames    # frames from stored traces + edit; proofs; control composites
  python3 build/finish.py && python3 build/rebuild.py && python3 build/ledger.py
  python3 build/strip.py host guest t0 t1 step k cx cy out.jpg   # silent textless frame run of one execution
Needs: cells/put/build/{law,rig,runtime}.py, cells/put/layers/hand_*.png + hand_rig.json, cells/put/world.json, cells/put/logs/ticks.json,
sources/clips.json, and decoded frames under sources/refuse/fr_<clip8>/%04d.png (ffmpeg -vsync 0 from the four archive clips).
