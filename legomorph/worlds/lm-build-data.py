import re,gzip,base64,json
from pathlib import Path
d=json.loads(gzip.decompress(base64.b64decode(re.search(r'["\']([A-Za-z0-9+/=]{10000,})["\']',Path('kit/parts.js').read_text()).group(1))))
out={}
def collect(k):
 if k in out:return
 out[k]=d[k]
 for ln in d[k].splitlines():
  p=ln.split()
  if p and p[0]=='1':
   name=' '.join(p[14:]).replace('\\','/').lower()
   for key in [name,'parts/'+name,'p/'+name]:
    if key in d:collect(key);break
   else:raise Exception(name)
for part in ['3024','3005','3023b','3004','3062b','6141','3070b']:collect('parts/'+part+'.dat')
Path('lm-ldraw-data.js').write_text('// LDraw parts, original author and license headers preserved.\nwindow.LM_LDRAW_DATA='+json.dumps(out,separators=(',',':'))+';\n')
print(len(out),Path('lm-ldraw-data.js').stat().st_size)
