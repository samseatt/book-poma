from pathlib import Path
import subprocess, tempfile
ROOT=Path(__file__).resolve().parents[1]
html=ROOT/'checks/change-boundary.html'
html.write_text('<!doctype html><meta charset="utf-8"><style>html,body{margin:0;padding:0;background:white}img{display:block;width:1000px;height:1070px}</style><img src="../assets/20-chapter/change-boundary.svg">')
with tempfile.TemporaryDirectory(prefix='poma-c20-chrome-') as profile:
    cmd=['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless','--disable-gpu','--no-first-run','--no-default-browser-check','--allow-file-access-from-files','--user-data-dir='+profile,'--screenshot='+str(ROOT/'checks/change-boundary.png'),'--window-size=1000,1070','--hide-scrollbars',html.as_uri()]
    result=subprocess.run(cmd,capture_output=True,text=True)
    print('Chrome exit:',result.returncode)
    print('PNG exists:',(ROOT/'checks/change-boundary.png').exists())
    if result.returncode: print(result.stderr[-2000:])
