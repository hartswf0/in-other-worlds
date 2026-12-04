"""THE MONTAGE (S124: separate from the program camera.json and from the raw frames sources/approach/raw).
One shot, no cut: raw frames 0000-0287 in program order + approach.wav -> clip.mp4; contact sheet; reusable layers list."""
import os, sys, json, subprocess, hashlib
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); FILM = os.path.dirname(os.path.dirname(CELL)); SRC = os.path.join(FILM, 'sources', 'approach')
out = os.path.join(CELL, 'clip.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', os.path.join(SRC, 'raw', '%04d.png'), '-i', os.path.join(SRC, 'approach.wav'),
                '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', out], check=True)
fs = list(range(0, 288, 12)); sh = Image.new('RGB', (240 * 6, 240 * 4), (250, 242, 231))
for i, f in enumerate(fs): sh.paste(Image.open(os.path.join(SRC, 'raw', '%04d.png' % f)).resize((240, 240), Image.LANCZOS), (240 * (i % 6), 240 * (i // 6)))
sh.save(os.path.join(CELL, 'sheet.jpg'), quality=88)
h = hashlib.sha256()
for f in range(288): h.update(open(os.path.join(SRC, 'raw', '%04d.png' % f), 'rb').read())
pr = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,width,height,r_frame_rate,nb_frames,duration', '-of', 'json', out], capture_output=True, text=True).stdout
json.dump(dict(montage='single shot, 288 raw frames in program order, no cut, no dissolve', edit_decision_list=[dict(src='sources/approach/raw/0000-0287.png', frames=[0, 287], camera_family='straight')],
               raw_frames_sha256=h.hexdigest(), clip_bytes=os.path.getsize(out), ffprobe=json.loads(pr)['streams']), open(os.path.join(CELL, 'montage.json'), 'w'), indent=1)
print(os.path.getsize(out), pr[:400])
