from pathlib import Path
import re,json,hashlib,difflib,subprocess,platform,xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];repo=Path('/Users/samseatt/projects/book-poma');rows=[]
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
for u in ['chapter','interlude']:
 p=R/'proposed'/f'15-{u}.md';t=p.read_text();src=(R/'sources'/f'incoming-15-{u}.md').read_text();old=(R/'sources'/f'prior-canon-15-{u}.md').read_text()
 refs=re.findall(r'\[\^([^\]]+)\](?!:)',t);defs=re.findall(r'^\[\^([^\]]+)\]:',t,re.M)
 assert set(refs)==set(defs),(set(refs)-set(defs),set(defs)-set(refs));assert len(defs)==len(set(defs))
 comments=re.findall(r'<!--.*?-->',src,re.S);assert all(c in t for c in comments)
 assert t.split('## ')[0]==src.split('## ')[0],'Personal opening changed'
 a=src.split('<!-- SOURCE NOTES:')[0].rstrip().split('\n')[-1];b=t.split('<!-- SOURCE NOTES:')[0].rstrip().split('\n')[-1];assert a==b,'Ending changed'
 images=re.findall(r'!\[[^\]]*\]\(([^)]+)\)',t)
 for f in images:
  q=R/f if f.startswith('assets/') else repo/'manuscripts/volume-2'/f
  assert q.exists(),str(q)
 for label,base in [('incoming',src),('prior-canon',old)]:
  (R/f'{label}-to-adopted-15-{u}.diff').write_text(''.join(difflib.unified_diff(base.splitlines(True),t.splitlines(True),fromfile=f'{label}/15-{u}.md',tofile=f'adopted/15-{u}.md')))
 arch='aarch64' if platform.machine() in ['arm64','aarch64'] else 'x86_64'
 cp=subprocess.run([f'/Applications/quarto/bin/tools/{arch}/pandoc',str(p),'-f','markdown','-t','json'],capture_output=True,text=True,timeout=60)
 assert cp.returncode==0,cp.stderr;ast=json.loads(cp.stdout);(R/'previews'/f'15-{u}.ast.json').write_text(cp.stdout)
 def walk(x):
  if isinstance(x,dict):
   if 't' in x:yield x['t']
   for v in x.values():yield from walk(v)
  elif isinstance(x,list):
   for v in x:yield from walk(v)
 nodes=list(walk(ast));assert nodes.count('Note')==len(refs),(u,nodes.count('Note'),len(refs))
 rows.append(dict(unit=u,sha256=H(p),words=len(t.split()),notes=len(defs),comments_preserved=len(comments),opening_unchanged=True,ending_unchanged=True,images=len(images),pandoc_parse=True,math_nodes=nodes.count('Math'),code_blocks=nodes.count('CodeBlock')))
svgs=[]
for p in sorted((R/'assets').glob('*/*.svg')):
 root=ET.parse(p).getroot();assert root.find('{http://www.w3.org/2000/svg}title') is not None;assert root.find('{http://www.w3.org/2000/svg}desc') is not None
 for color in re.findall(r'#[0-9a-fA-F]{3,6}\b',p.read_text()):
  c=color[1:];assert (len(c)==3 and len(set(c))==1) or (len(c)==6 and c[:2]==c[2:4]==c[4:]),color
 assert (R/'previews'/f'{p.stem}.png').exists();svgs.append(dict(file=p.relative_to(R).as_posix(),sha256=H(p)))
assert len(svgs)==6
for f in json.loads((R/'input-hashes.json').read_text())['files']:assert H(Path(f['path']))==f['sha256'],('Changed input',f['path'])
payload={'manuscripts':rows,'figures':svgs,'source_files_unchanged':True,'visual_review':'All six inspected; connection route and labels repaired and re-rendered.','limits':'Individual figure/AST QA; not full publication layout or complete medical-record audit.'}
(R/'validation.json').write_text(json.dumps(payload,indent=2)+'\n')
print(json.dumps({'manuscripts':rows,'figures':len(svgs)},indent=2))
