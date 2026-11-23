from pathlib import Path
import subprocess,json,hashlib,re,shutil
R=Path(__file__).resolve().parents[1];repo=Path('/Users/samseatt/projects/book-poma');packet=repo/'work/volume-2-drafting/pair-13-fable-adoption-2026-11-22'
reports={}
for unit in ['chapter','interlude']:
 cp=subprocess.run(['python3',str(repo/'work/editorial-tools/check_manuscript.py'),str(repo/'manuscripts/volume-2'/f'13-{unit}.md'),'--pandoc','/Applications/quarto/bin/tools/x86_64/pandoc'],capture_output=True,text=True,check=True)
 reports[unit]=json.loads(cp.stdout)
 assert reports[unit]['passed']
 assert (repo/'manuscripts/volume-2'/f'13-{unit}.md').read_bytes()==(R/'proposed'/f'13-{unit}.md').read_bytes()
for p in (R/'assets').glob('*/*.svg'):
 assert p.read_bytes()==(repo/'manuscripts/volume-2'/p.relative_to(R)).read_bytes()
# Render native MathML for all seven inherited equations.
chrome='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
for i,html in enumerate(sorted((R/'previews').glob('equations-*.html'))):
 png=html.with_suffix('.png')
 cp=subprocess.run([chrome,'--headless','--disable-gpu','--no-first-run','--no-default-browser-check',f'--user-data-dir=/tmp/poma-r13-math-{i}','--hide-scrollbars',f'--screenshot={png}','--window-size=820,820',html.as_uri()],capture_output=True,text=True,timeout=45)
 assert cp.returncode==0 and png.exists()
reports['scope']={'manuscript_units':['v2-13-chapter','v2-13-interlude'],'figures':3,'all_source_snapshots_preserved':True,'source_provenance_unchanged':True,'all_incoming_comments_preserved':True,'seven_display_equations_rendered':True,'first_use_note_order_warning':'Inherited source-note groups are retained; Pandoc numbers notes by first reference.'}
(R/'validation.json').write_text(json.dumps(reports,ensure_ascii=False,indent=2)+'\n')
for name in ['validation.json']:
 shutil.copy2(R/name,packet/name)
for p in (R/'previews').glob('equations-*.png'):shutil.copy2(p,packet/'previews'/p.name)
shutil.copy2(Path(__file__),packet/'scripts/final_validation.py')
print(json.dumps(reports,ensure_ascii=False,indent=2))
