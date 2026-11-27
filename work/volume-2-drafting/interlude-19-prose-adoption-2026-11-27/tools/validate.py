from pathlib import Path
import re,json,hashlib,math,collections,subprocess,xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1]
old=(R/'inputs/prior-canon.md').read_text();new=(R/'19-interlude.md').read_text()
strip=lambda t:re.sub(r'<!--.*?-->','',t,flags=re.S)
defs=lambda t:re.findall(r'^\[\^([^\]]+)\]:',strip(t),re.M)
refs=lambda t:re.findall(r'\[\^([^\]]+)\](?!:)',strip(t))
def section(t,a,b):return t[t.index(a):t.index(b,t.index(a))]
def counts(t):
 t=strip(t);t=t[:re.search(r'^\[\^',t,re.M).start()];t=re.sub(r'!\[.*?\]\([^\n]+?\)','',t)
 return len(t.split())
result={
 'opening_unchanged':section(new,'The morning','## Diagnosis')==section(old,'The morning','## Diagnosis'),
 'last_weeks_unchanged':section(new,'## The Last Weeks','## Bob,')==section(old,'## The Last Weeks','## Bob,'),
 'personal_cdh1_unchanged':section(new,'I started digging','When adhesion')==section(old,'I started digging','When adhesion'),
 'closing_dialogue_unchanged':section(new,'> ***Mneme','<!-- SOURCE NOTES')==section(old,'> ***Mneme','<!-- SOURCE NOTES'),
 'bob_wager_unchanged':re.search(r'\*The wager, in one line:.*',new).group()==re.search(r'\*The wager, in one line:.*',old).group(),
 'prior_comments_preserved':all(c in new for c in re.findall(r'<!--.*?-->',old,re.S)),
 'headings_unchanged':re.findall(r'^#+ .*',new,re.M)==re.findall(r'^#+ .*',old,re.M),
 'note_count':len(defs(new)), 'missing_notes':sorted(set(refs(new))-set(defs(new))),
 'unused_notes':sorted(set(defs(new))-set(refs(new))), 'definitions_in_order':defs(new)==list(dict.fromkeys(refs(new))),
 'duplicate_definitions':[k for k,v in collections.Counter(defs(new)).items() if v>1],
 'prose_word_counts':{'before':counts(old),'incoming':counts((R/'inputs/claude-revised.md').read_text()),'adopted':counts(new)},
 'figure_numbers':re.findall(r'!\[\*Figure (19\.\d+)',new),
 'sampling_unchanged':{'p1000':1-.999**1000,'n95':math.ceil(math.log(.05)/math.log(.999))},
}
for k in ['opening_unchanged','last_weeks_unchanged','personal_cdh1_unchanged','closing_dialogue_unchanged','bob_wager_unchanged','prior_comments_preserved','headings_unchanged','definitions_in_order']:assert result[k],k
for k in ['missing_notes','unused_notes','duplicate_definitions']:assert not result[k],k
assert result['note_count']==58
assert result['figure_numbers']==['19.3','19.4','19.5','19.6','19.7']
for f in (R/'assets/19-interlude').glob('*.svg'):ET.parse(f)
p=subprocess.run(['/Applications/quarto/bin/tools/pandoc','-f','markdown','-t','json'],input=new,text=True,capture_output=True,check=True)
assert not p.stderr,p.stderr
def nodes(x):
 if isinstance(x,dict):
  if 't'in x:yield x['t']
  for v in x.values():yield from nodes(v)
 elif isinstance(x,list):
  for v in x:yield from nodes(v)
c=collections.Counter(nodes(json.loads(p.stdout)))
assert c['Note']==58 and c['Image']==7 and c['Math']==3
result['pandoc']={k:c[k] for k in ['Note','Image','Math']}
(R/'checks/validation.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
