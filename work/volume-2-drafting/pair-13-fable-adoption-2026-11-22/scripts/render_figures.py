from pathlib import Path
import subprocess, json
root=Path(__file__).resolve().parents[1]
chrome='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
rows=[]
for i,p in enumerate(sorted((root/'assets').glob('*/*.svg'))):
 import xml.etree.ElementTree as ET
 el=ET.parse(p).getroot(); w=int(el.attrib['width']);h=int(el.attrib['height'])
 # HTML removes browser default margins. SVG fills page at a 760px reading width.
 html=root/'previews'/f'{p.stem}.html';png=root/'previews'/f'{p.stem}.png'
 rh=round(h*760/w)
 html.write_text(f'<html><style>html,body{{margin:0;background:white;}}img{{width:760px;height:auto;display:block}}</style><img src="../{p.relative_to(root).as_posix()}"></html>')
 args=[chrome,'--headless','--disable-gpu','--no-first-run','--no-default-browser-check',f'--user-data-dir=/tmp/poma-r13-adoption-chrome-{i}','--hide-scrollbars',f'--screenshot={png}',f'--window-size=760,{rh}',html.as_uri()]
 r=subprocess.run(args,capture_output=True,text=True,timeout=45)
 rows.append({'source':str(p.relative_to(root)),'preview':str(png.relative_to(root)),'exit_code':r.returncode,'png_exists':png.exists()})
 if not png.exists():print(r.stderr[-2000:])
(root/'render-checks.json').write_text(json.dumps(rows,indent=2)+'\n')
print(json.dumps(rows,indent=2))
