from pathlib import Path
import subprocess,json
R=Path(__file__).resolve().parents[1]
for name,w,h in [('logistic-map',1000,700),('math',1000,700)]:
 html=R/'previews'/f'{name}.html';png=html.with_suffix('.png')
 cp=subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless','--disable-gpu','--no-first-run','--no-default-browser-check','--allow-file-access-from-files',f'--user-data-dir=/tmp/poma-c16-final-{name}',f'--screenshot={png}',f'--window-size={w},{h}','--hide-scrollbars',html.as_uri()],capture_output=True,text=True,timeout=40)
 assert cp.returncode==0,cp.stderr;print(name)
