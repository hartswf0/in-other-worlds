"""Render a recorded arena run (rec_*.npz from evaluate.py) to MP4 (+ a PNG still).

    /home/user/s3dvenv/bin/python render.py REC.npz OUT.mp4 [--still OUT.png] [--fps 30] [--max-seconds 60]

MuJoCo offscreen rendering, MUJOCO_GL=egl, falling back to osmesa (each tried in a child process).
960x720, H.264 (libx264) yuv420p, +faststart; every frame is stamped 'SIMULATION' with the counters.
The hopper walls (fixed parts reaching above the hopper floor) are drawn translucent so the balls show.
If neither EGL nor OSMesa works, this script stops with an error: the three.js/Chromium fallback named in
the task was not built, because EGL worked in this container (see README).
"""
import argparse
import json
import os
import subprocess
import sys

W, H = 960, 720


def _render(a):
    import mujoco
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont

    z = np.load(a.rec, allow_pickle=False)
    xml = str(z["xml"])
    t, qpos, overlay = z["t"], z["qpos"], [json.loads(s) for s in z["overlay"]]
    m = mujoco.MjModel.from_xml_string(xml)
    d = mujoco.MjData(m)
    # translucent hopper walls: fixed visual geoms whose top is above the hopper floor
    mujoco.mj_forward(m, d)
    osite = m.site("outlet").id
    deck_level = d.site_xpos[osite][2] + m.site_size[osite][2] + 0.005   # just above the outlet sensor
    root = 1
    for g in range(m.ngeom):
        nm = m.geom(g).name
        if not nm.startswith("v|") or m.geom_bodyid[g] != root:
            continue
        mid = m.geom_dataid[g]
        vs = m.mesh_vert[m.mesh_vertadr[mid]:m.mesh_vertadr[mid] + m.mesh_vertnum[mid]]
        top = (d.geom_xmat[g].reshape(3, 3) @ vs.T).T[:, 2].max() + d.geom_xpos[g][2]
        if top > deck_level:
            m.geom_rgba[g][3] = a.alpha
    r = mujoco.Renderer(m, H, W)
    opt = mujoco.MjvOption()
    for gi in range(6):
        opt.geomgroup[gi] = 1 if gi in (0, 1, 2) else 0
        opt.sitegroup[gi] = 1 if gi == 0 else 0
    cam = mujoco.MjvCamera()
    cam.type = mujoco.mjtCamera.mjCAMERA_FREE
    cam.lookat[:] = m.stat.center
    cam.lookat[2] = m.stat.center[2] * 0.9
    cam.distance = m.stat.extent * 1.55
    cam.azimuth = a.azimuth
    cam.elevation = a.elevation
    # inset: close-up of the outlet sensor
    r2 = mujoco.Renderer(m, 240, 320)
    cam2 = mujoco.MjvCamera()
    cam2.type = mujoco.mjtCamera.mjCAMERA_FREE
    cam2.lookat[:] = d.site_xpos[osite]
    cam2.lookat[2] += 0.01
    cam2.distance = 0.19
    cam2.azimuth = 180.0
    cam2.elevation = -12.0
    fpath = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    try:
        f_big = ImageFont.truetype(fpath, 34)
        f_small = ImageFont.truetype(fpath.replace("-Bold", ""), 20)
    except OSError:
        f_big = f_small = ImageFont.load_default()
    n = len(t)
    if a.only_still:
        n = int(a.only_still * a.fps) + 1
    if a.max_seconds and n:
        n = min(n, int(a.max_seconds * a.fps))
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                           "-s", f"{W}x{H}", "-r", str(a.fps), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                           "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", a.out],
                          stdin=subprocess.PIPE)
    still_idx = None
    if a.still:
        # 0.1 s after the 3rd ball is counted (it is then in the outlet), else 40 % in
        for i, o in enumerate(overlay[:n]):
            if o.get("dispensed", 0) >= 3:
                still_idx = min(n - 1, i + int(0.1 * a.fps))
                break
        if still_idx is None:
            still_idx = int(0.4 * n)
    for i in range(n):
        d.qpos[:] = qpos[i]
        mujoco.mj_forward(m, d)
        r.update_scene(d, camera=cam, scene_option=opt)
        img = Image.fromarray(r.render())
        r2.update_scene(d, camera=cam2, scene_option=opt)
        ins = Image.fromarray(r2.render())
        img.paste(ins, (W - 330, H - 34 - 250))
        dr = ImageDraw.Draw(img)
        dr.rectangle([W - 331, H - 34 - 251, W - 9, H - 34 - 9], outline=(255, 255, 255), width=2)
        dr.text((W - 324, H - 34 - 248), "outlet close-up", font=f_small, fill=(255, 255, 255))
        o = overlay[i]
        dr.rectangle([0, 0, W, 92], fill=(0, 0, 0))
        dr.text((16, 10), "SIMULATION", font=f_big, fill=(255, 70, 60))
        dr.text((250, 18), f"MuJoCo {mujoco.__version__}  -  {o.get('mode', '?')} loop  -  t = {t[i]:5.2f} s",
                font=f_small, fill=(230, 230, 230))
        cnt = (f"command {o.get('cmd', 0)}/{o.get('K', '?')}   one {o.get('one', 0)}   zero {o.get('zero', 0)}   "
               f"double {o.get('double', 0)}   jams {o.get('jams', 0)}   dispensed {o.get('dispensed', 0)}")
        dr.text((16, 56), cnt, font=f_small, fill=(255, 220, 90))
        dr.rectangle([0, H - 34, W, H], fill=(0, 0, 0))
        dr.text((16, H - 30), a.caption, font=f_small, fill=(200, 200, 200))
        ff.stdin.write(img.tobytes())
        if i == still_idx:
            img.save(a.still)
    ff.stdin.close()
    ff.wait()
    print(json.dumps({"mp4": a.out, "frames": n, "fps": a.fps, "seconds": round(n / a.fps, 2),
                      "still": a.still, "gl": os.environ.get("MUJOCO_GL")}))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("rec")
    ap.add_argument("out")
    ap.add_argument("--still")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--max-seconds", type=float, default=0)
    ap.add_argument("--only-still", type=float, default=0, help="render up to this time only (testing)")
    ap.add_argument("--caption", default="LEONIDAS arena - translucent: hopper walls - green box: outlet sensor")
    ap.add_argument("--azimuth", type=float, default=150.0)
    ap.add_argument("--elevation", type=float, default=-28.0)
    ap.add_argument("--alpha", type=float, default=0.22, help="opacity of fixed parts above the deck")
    ap.add_argument("--gl", default=None, help=argparse.SUPPRESS)
    a = ap.parse_args()
    if a.gl:   # child: actually render with this backend
        _render(a)
        return
    last = None
    for gl in ("egl", "osmesa"):
        env = dict(os.environ, MUJOCO_GL=gl, PYOPENGL_PLATFORM=gl)
        p = subprocess.run([sys.executable, __file__] + sys.argv[1:] + ["--gl", gl], env=env,
                           capture_output=True, text=True)
        if p.returncode == 0:
            sys.stdout.write(p.stdout)
            return
        last = p.stderr[-1500:]
        sys.stderr.write(f"[render] MUJOCO_GL={gl} failed:\n{last}\n")
    sys.exit("offscreen GL unavailable (egl, osmesa); three.js fallback not built")


if __name__ == "__main__":
    main()
