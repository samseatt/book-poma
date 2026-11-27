from pathlib import Path
import subprocess,re,json,sys
R=Path(__file__).resolve().parents[1];D=R/'assets/19-interlude';C=R/'checks';out=[]
for p in D.glob('*.svg'):
 if len(sys.argv)>1 and p.name not in sys.argv[1:]:continue
 h=int(re.search(r'height="(\d+)"',p.read_text()).group(1));html=C/(p.stem+'.html');png=C/(p.stem+'.png')
 html.write_text('<!doctype html><meta charset="utf-8"><style>html,body{margin:0;background:white}img{display:block;width:1000px}</style><img src="'+p.as_uri()+'">')
 args=['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless','--disable-gpu','--no-first-run','--no-default-browser-check','--allow-file-access-from-files','--user-data-dir=/tmp/poma-i19-prose-render-'+p.stem,'--screenshot='+str(png),'--window-size=1000,'+str(h),'--hide-scrollbars',html.as_uri()]
 r=subprocess.run(args,capture_output=True,text=True,timeout=40)
 out.append({'figure':p.name,'exit':r.returncode,'png_exists':png.exists(),'stderr':r.stderr[-800:]})
 print(p.name,r.returncode,png.exists())
(C/('render-results-followup.json' if len(sys.argv)>1 else 'render-results.json')).write_text(json.dumps(out,indent=2)+'\n')
