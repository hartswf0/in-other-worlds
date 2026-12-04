# layers (cell c1-knock)

- `knocker_rgb.mp4` + `knocker_alpha.mp4`: the man, 264 frames, 640x480, 24 fps; frame u = film frame 72+u. Alpha is luminance of the second file. Source frames are listed in `build/blows.json` (`unique_src_frames`). Place with screen = (src - (80,0)) * 2 for the wide outside camera.
- `knocker_u020.png` ... : five RGBA stills of the same cut.
- `wall_wide.png`: the green flat on transparent ground, wall space = 960x960 outside camera (from `build/wall.py`).
- `ring_closed_plan.png`: the closed plan ring at 3.4x, centred (480,480).
All cut with cv2.grabCut and plate difference; no SAM model is installed.
