from pathlib import Path
import json,re,subprocess,hashlib,xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];repo=Path('/Users/samseatt/projects/book-poma')
checks={};blocks=[]
for u in ['chapter','interlude']:
 t=(R/'proposed'/f'14-{u}.md').read_text();old=(R/'sources'/f'incoming-14-{u}.md').read_text()
 defs=re.findall(r'^\[\^([^\]]+)\]:',t,re.M);refs=re.findall(r'\[\^([^\]]+)\](?!:)',re.sub(r'<!--.*?-->','',t,flags=re.S))
 protected=re.findall(r'<!--.*?-->',old,re.S)
 assert all(c in t for c in protected),u
 assert set(refs)==set(defs),(u,set(refs)-set(defs),set(defs)-set(refs));assert len(defs)==len(set(defs))
 ending=old.split('<!-- SOURCE NOTES:')[0].strip().split('\n\n')[-1];assert ending in t
 for m in re.findall(r'!\[[^\]]*\]\(([^)]+)\)',t):
  assert (R/m).exists() or (repo/'manuscripts/volume-2'/m).exists(),m
 eqs=re.findall(r'\$\$.*?\$\$',t,re.S)
 checks[u]={'footnotes':len(defs),'references':len(refs),'all_incoming_comments_preserved':len(protected),'ending_preserved':True,'words_incoming':len(old.split()),'words_final':len(t.split()),'display_math':len(eqs),'image_links_resolve':True}
 for j,eq in enumerate(eqs,1):blocks.append(f'### {u}, equation {j}\n\n{eq}\n')
 # Native parser must preserve all note references and all math blocks.
 cp=subprocess.run(['/Applications/quarto/bin/tools/x86_64/pandoc',str(R/'proposed'/f'14-{u}.md'),'-t','json'],capture_output=True,text=True,check=True)
 assert not cp.stderr,cp.stderr
 ast=json.loads(cp.stdout)
 def count(x,k):
  if isinstance(x,dict):return int(x.get('t')==k)+sum(count(v,k) for v in x.values())
  if isinstance(x,list):return sum(count(v,k) for v in x)
  return 0
 assert count(ast,'Note')==len(refs)
 checks[u]['pandoc_notes']=count(ast,'Note');checks[u]['pandoc_math']=count(ast,'Math')
for p in (R/'assets').glob('*/*.svg'):ET.parse(p)
for i in range(0,len(blocks),4):
 md=R/'previews'/f'equations-{i//4+1}.md';md.write_text('\n'.join(blocks[i:i+4]));html=md.with_suffix('.html')
 cp=subprocess.run(['/Applications/quarto/bin/tools/x86_64/pandoc',str(md),'-s','--mathml','--metadata','pagetitle=Rung 14 equation check','-o',str(html)],capture_output=True,text=True,check=True);assert not cp.stderr,cp.stderr
 html.write_text(html.read_text().replace('</head>','<style>body{max-width:820px;padding:24px;margin:auto;font:20px Georgia}h3{font:18px Arial;margin:25px 0 12px}math{font-size:25px}</style></head>'))
checks['figures']=json.loads((R/'figure-checks.json').read_text())
(R/'pre-install-checks.json').write_text(json.dumps(checks,indent=2)+'\n')
print(json.dumps(checks,indent=2))
