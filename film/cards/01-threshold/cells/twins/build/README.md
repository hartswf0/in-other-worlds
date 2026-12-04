Rebuild (from cells/twins): 
  ffmpeg extraction of source frames is described in ledger.json (derivation step 1), then
  python3 build/01_matte_boy.py && python3 build/02_matte_man.py && python3 build/03_render.py && python3 build/05_fork_history.py && python3 build/06_tests.py
03 writes frames to ../../sources/twins/frames-render/, trace.json, build/sound.wav, clip.mp4 (= scene.mp4).
04_judge.py is called by 06 with image paths only. Deterministic (noise seed 1940).
