from pathlib import Path
import subprocess,xml.etree.ElementTree as ET,json
R=Path(__file__).resolve().parents[1];rows=[]
for p in sorted((R/'assets').glob('*/*.svg')):
 root=ET.parse(p).getroot();w,h=int(root.get('width')),int(root.get('height'))
 html=R/'previews'/f'{p.stem}.html';png=html.with_suffix('.png')
 html.write_text('<html><meta charset="utf-8"><style>html,body{margin:0;background:white}img{display:block;width:1000px}</style><img src="../'+p.relative_to(R).as_posix()+'"></html>')
 cmd=['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless','--disable-gpu','--no-first-run','--no-default-browser-check','--allow-file-access-from-files',f'--user-data-dir=/tmp/poma-r15-{p.stem}',f'--screenshot={png}',f'--window-size={w},{h}','--hide-scrollbars',html.as_uri()]
 cp=subprocess.run(cmd,capture_output=True,text=True,timeout=40)
 assert cp.returncode==0 and png.exists(),cp.stderr
 rows.append({'file':p.name,'width':w,'height':h,'rendered':True});print(p.stem,flush=True)
(R/'render-checks.json').write_text(json.dumps(rows,indent=2)+'\n')
