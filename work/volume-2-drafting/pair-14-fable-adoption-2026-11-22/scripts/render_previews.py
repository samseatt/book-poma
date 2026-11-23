from pathlib import Path
import subprocess,json,xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];chrome='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';rows=[]
jobs=[]
for p in (R/'assets').glob('*/*.svg'):
 root=ET.parse(p).getroot();w,h=int(root.get('width')),int(root.get('height'));name=p.stem
 html=R/'previews'/f'{name}.html';html.write_text('<html><head><meta charset="utf-8"><style>html,body{margin:0;background:white;}img{display:block;width:1000px}</style></head><body><img src="'+'../'+p.relative_to(R).as_posix()+'"></body></html>')
 jobs.append((html,w,h))
for p in sorted((R/'previews').glob('equations-*.html')):jobs.append((p,1000,850))
for html,w,h in jobs:
 png=html.with_suffix('.png')
 cp=subprocess.run([chrome,'--headless','--disable-gpu','--no-first-run','--no-default-browser-check','--allow-file-access-from-files',f'--user-data-dir=/tmp/poma-r14-render-{html.stem}',f'--screenshot={png}',f'--window-size={w},{h}','--hide-scrollbars',html.as_uri()],capture_output=True,text=True,timeout=40)
 assert cp.returncode==0 and png.exists(),cp.stderr
 rows.append({'file':html.name,'rendered':True,'width':w,'height':h});print(html.stem,flush=True)
(R/'render-checks.json').write_text(json.dumps(rows,indent=2)+'\n')
