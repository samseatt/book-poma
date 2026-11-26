from pathlib import Path
import re,json,hashlib,difflib,subprocess,xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];repo=Path('/Users/samseatt/projects/book-poma');H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
p=R/'proposed/16-chapter.md';t=p.read_text();src=(R/'inputs/claude-16-chapter.md').read_text();old=(R/'inputs/prior-canon-16-chapter.md').read_text();base=(R/'inputs/fable-base-16-chapter.md').read_text()
refs=re.findall(r'\[\^([^\]]+)\](?!:)',t);defs=re.findall(r'^\[\^([^\]]+)\]:',t,re.M)
assert set(refs)==set(defs),(set(refs)-set(defs),set(defs)-set(refs));assert len(defs)==len(set(defs))
comments=re.findall(r'<!--.*?-->',src,re.S);assert all(c in t for c in comments),'Lost incoming comment'
assert all(c in t for c in re.findall(r'<!--.*?-->',base,re.S)),'Lost Fable base comment'
assert t.split('## ')[0]==src.split('## ')[0],'Opening changed from return'
# The incoming return differs from Fable only in the epigraph before the memoir.
assert t.split('In my case,')[1].split('## Fire Before Wisdom')[0]==base.split('In my case,')[1].split('## Fire Before Wisdom')[0]
a=src.split('<!-- SOURCE NOTES:')[0].rstrip().split('\n')[-1];b=t.split('<!-- SOURCE NOTES:')[0].rstrip().split('\n')[-1];assert a==b,'Ending changed'
images=re.findall(r'!\[[^\]]*\]\(([^)]+)\)',t)
for f in images:
 q=R/'assets'/Path(f).name if f.startswith('assets/16-chapter/') else repo/'manuscripts/volume-2'/f
 assert q.exists(),str(q)
for label,txt in [('incoming',src),('prior-canon',old),('fable-base',base)]:
 (R/f'{label}-to-adopted-16-chapter.diff').write_text(''.join(difflib.unified_diff(txt.splitlines(True),t.splitlines(True),fromfile=f'{label}/16-chapter.md',tofile='adopted/16-chapter.md')))
cp=subprocess.run(['/Applications/quarto/bin/tools/x86_64/pandoc',str(p),'-f','markdown','-t','json'],capture_output=True,text=True,check=True);ast=json.loads(cp.stdout);(R/'previews/16-chapter.ast.json').write_text(cp.stdout)
def walk(x):
 if isinstance(x,dict):
  if 't' in x:yield x
  for v in x.values():yield from walk(v)
 elif isinstance(x,list):
  for v in x:yield from walk(v)
nodes=list(walk(ast));assert sum(x['t']=='Note' for x in nodes)==len(refs)
mathnodes=[x for x in nodes if x['t']=='Math'];display=[x for x in mathnodes if x['c'][0]['t']=='DisplayMath'];assert len(display)==3
# Each display contains one equation block; the third has all three SIR equations.
mathmd='# Chapter 16 equations\n\n'+'\n\n'.join('$$'+x['c'][1]+'$$' for x in display)
(R/'previews/math.md').write_text(mathmd)
cp=subprocess.run(['/Applications/quarto/bin/tools/x86_64/pandoc','-f','markdown','-t','html','--mathml'],input=mathmd,capture_output=True,text=True,check=True)
(R/'previews/math.html').write_text('<meta charset="utf-8"><style>body{font:24px Arial;padding:30px;}math{margin:70px auto;font-size:28px;}</style>'+cp.stdout)
svgs=[]
for f in sorted((R/'assets').glob('*.svg')):
 root=ET.parse(f).getroot();assert root.find('{http://www.w3.org/2000/svg}title') is not None;assert root.find('{http://www.w3.org/2000/svg}desc') is not None
 for color in re.findall(r'#[0-9a-fA-F]{3,6}\b',f.read_text()):
  c=color[1:];assert (len(c)==3 and len(set(c))==1) or (len(c)==6 and c[:2]==c[2:4]==c[4:]),color
 assert (R/'previews'/f'{f.stem}.png').exists();svgs.append({'file':f.relative_to(R).as_posix(),'sha256':H(f)})
assert len(svgs)==4
for path,rec in json.loads((R/'input-hashes.json').read_text()).items():assert H(Path(path))==rec['sha256'],('Changed input',path)
recoveries=['an accumulated stock disguised as a sudden crisis','first flame, then surprise, then retrospective ethics, then a committee, then repetition under a new acronym','The sharpest danger may not be','build the hearth with the flame','We build the engine, then ask the ethicists to keep up with the smoke',"Systems don't politely pause between your meetings"]
assert all(t.count(x)==1 for x in recoveries)
result={'chapter_sha256':H(p),'words_including_notes':len(t.split()),'notes':len(defs),'note_references':len(refs),'comments_preserved':len(comments),'opening_unchanged':True,'ending_unchanged':True,'all_six_recoveries_present_once':True,'images':len(images),'pandoc_parse':True,'math_nodes':len(mathnodes),'display_blocks':len(display),'figures':svgs,'source_files_unchanged':True}
(R/'validation.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='figures'},indent=2))
