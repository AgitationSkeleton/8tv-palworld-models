from pathlib import Path
import json,zipfile
R=Path(__file__).resolve().parents[1];manifest=R/'pal-playermodels.json';data=json.loads(manifest.read_text());files=[manifest,R/'ASSET_NOTICES.md']
for m in data['models']:
 p=(R/m['file']).resolve();assert p.is_relative_to(R)and p.suffix=='.glb'and p.is_file();files.append(p)
files += [R/n for n in ['thumbnail.png','workshop-cover.jpg','roster.jpg']]
out=R/'dist/8tv-Palworld-Models.zip';out.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED)as z:
 for p in files:z.write(p,p.relative_to(R).as_posix())
print('Built',out.name,'with',len(data['models']),'models')
