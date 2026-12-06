from pathlib import Path
import re,json,hashlib,subprocess,xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[4] if '/work/volume-2-drafting/' in str(Path(__file__).resolve()) else Path('/Users/samseatt/projects/book-poma')
P=R/'work/volume-2-drafting/interlude-22-claude-adoption-2026-12-05';V=P/'validation'
s=(R/'manuscripts/volume-2/22-interlude.md').read_text();b=(P/'inputs/interlude-22.md').read_text();checks={}
checks['all_incoming_comments_preserved']=all(c in s for c in re.findall(r'<!--.*?-->',b,re.S))
checks['incoming_comment_count']=len(re.findall(r'<!--.*?-->',b,re.S))
def part(t,start,end):return t[t.index(start):t.index(end)]
checks['vignette_and_opening_unchanged']=part(s,'<!-- Vignette:','## The Immersed Brain')==part(b,'<!-- Vignette:','## The Immersed Brain')
checks['family_spectrum_quest_paragraph_unchanged']=s[s.index('I was never into science fiction'):].split('\n\n')[0]==b[b.index('I was never into science fiction'):].split('\n\n')[0]
checks['closing_unchanged']=part(s,'![](../assets/shared/separator.png)','<!-- SOURCE NOTES:')==part(b,'![](../assets/shared/separator.png)','<!-- SOURCE NOTES:')
checks['author_racket_press_reading_retained']=part(s,'The press cuts both ways','The dreaming brain')==part(b,'The press cuts both ways','The dreaming brain')
checks['pseudocode_fence_count']=len(re.findall(r'^```$',s,re.M))
checks['figure_numbers']=re.findall(r'^\*Figure ([\d.]+)\.',s,re.M)
checks['figure_sequence_correct']=checks['figure_numbers']==['22.2','22.3','22.4']
checks['source_hashes_preserved']=True
for item in json.loads((P/'provenance.json').read_text()):
 if item.get('purpose'):
  checks['unrelated_i3_edit_untouched']=hashlib.sha256((R/item['path']).read_bytes()).hexdigest()==item['sha256']
 else:
  name=Path(item['path']).name if item['path'].startswith('claude') else '22-interlude-canon-before-adoption.md'
  checks['source_hashes_preserved'] &= hashlib.sha256((P/'inputs'/name).read_bytes()).hexdigest()==item['sha256']
checks['svg']={}
for f in (R/'manuscripts/volume-2/assets/22-interlude').glob('*.svg'):
 root=ET.parse(f).getroot();t=f.read_text(); colors=re.findall(r'#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b',t)
 gray=all((len(set(c[1:]))==1 if len(c)==4 else c[1:3]==c[3:5]==c[5:7]) for c in colors)
 checks['svg'][f.name]={'xml':True,'grayscale':gray,'text_elements':len(root.findall('.//{http://www.w3.org/2000/svg}text')),'sha256':hashlib.sha256(f.read_bytes()).hexdigest()}
 assert gray
checks['passed']=all(v for k,v in checks.items() if isinstance(v,bool)) and checks['pseudocode_fence_count']==2
(V/'preservation-and-figures.json').write_text(json.dumps(checks,indent=2)+'\n')
for path,name in [('manuscripts/volume-2/22-interlude.md','manuscript-check.json'),('manuscripts/front-matter/index.md','index-check.json')]:
 r=subprocess.run(['python3',str(R/'work/editorial-tools/check_manuscript.py'),str(R/path)],capture_output=True,text=True,cwd=R);(V/name).write_text(r.stdout);assert r.returncode==0,(path,r.stdout,r.stderr)
r=subprocess.run(['git','diff','--check'],cwd=R,capture_output=True,text=True);(V/'git-diff-check.txt').write_text(r.stdout+r.stderr or 'No whitespace errors.\n');assert r.returncode==0
print(json.dumps(checks,indent=2));assert checks['passed']
