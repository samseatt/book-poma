from pathlib import Path
import subprocess,json,os,xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];S=R.parents[2];rows=[]
for p in sorted((S/'manuscripts/volume-2/assets/17-chapter').glob('*.svg')):
 svg=ET.parse(p).getroot();w,h=int(svg.get('width')),int(svg.get('height'));html=R/'previews'/f'{p.stem}.html';png=html.with_suffix('.png')
 html.write_text('<meta charset="utf-8"><style>html,body{margin:0;background:white}img{display:block;width:1000px}</style><img src="'+os.path.relpath(p,html.parent)+'">')
 cmd=['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless','--disable-gpu','--no-first-run','--no-default-browser-check','--allow-file-access-from-files',f'--user-data-dir=/tmp/poma-c17-{p.stem}',f'--screenshot={png}',f'--window-size={w},{h}','--hide-scrollbars',html.as_uri()]
 r=subprocess.run(cmd,capture_output=True,text=True,timeout=40);assert r.returncode==0 and png.exists(),r.stderr
 rows.append({'asset':p.name,'width':w,'height':h,'png':str(png.relative_to(R))});print(png)
(R/'render-checks.json').write_text(json.dumps(rows,indent=2)+'\n')
