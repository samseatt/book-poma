from pathlib import Path
import re,json,hashlib,difflib,subprocess,html
R=Path(__file__).resolve().parents[1]
p=R/'proposed/12-interlude.md';s=p.read_text()
s=s.replace('flows equably without relation to anything external.', 'flows equably without regard to anything external.')
s=s.replace('in the 1729 English translation by Andrew Motte.', 'in the [1729 English translation by Andrew Motte](https://emend.press/principia.html#scholium), spelling and capitalization modernized.')
s=s.replace('Einstein described the thought, from 1907, in an unpublished 1920 manuscript; see Abraham Pais, *Subtle Is the Lord* (1982).', 'Einstein recalled the 1907 thought in his 1920 manuscript, “Fundamental Ideas and Methods of the Theory of Relativity, Presented in Their Development,” *Collected Papers*, vol. 7, doc. 31; see also Abraham Pais, *Subtle Is the Lord* (1982). The [quoted passage reproduced by Lawrence Berkeley Laboratory](https://aether.lbl.gov/www/classes/p10/gr/Thehappiestthoughtofmylife.html) describes a freely falling observer, not a witnessed accident.')
s=s.replace('<!-- AI-added 2026-11-22; bibliographic and mechanism repair checked at adoption. -->','<!-- AI-added 2026-11-22; bibliographic and mechanism repair checked at adoption. Original verification request archived in the incoming source snapshot. -->')
s += '\n<!-- Figure source: Hamilton and Lisle, The river model of black holes (2008), https://doi.org/10.1119/1.2830526. Horizon figure uses local radial null slopes in ingoing Painleve–Gullstrand coordinates; see numerical checks in the rung 12 adoption packet. -->\n'
p.write_text(s)
p=R/'proposed/12-chapter.md';s=p.read_text().replace('"The Black Swan of Cairo" (2011), *Foreign Affairs* 90(3).','"[The Black Swan of Cairo](https://fooledbyrandomness.com/ForeignAffairs.pdf)" (2011), *Foreign Affairs* 90(3): 33–39.');p.write_text(s)
# Archive meaningful comparison, not whole tool transcript.
for unit in ['chapter','interlude']:
 final=(R/'proposed'/f'12-{unit}.md').read_text()
 for label,source in [('incoming',R/'sources'/f'incoming-12-{unit}.md'),('prior-canon',R/'sources'/f'prior-canon-12-{unit}.md')]:
  d=''.join(difflib.unified_diff(source.read_text().splitlines(True),final.splitlines(True),fromfile=source.name,tofile=f'12-{unit}.md'))
  (R/f'{unit}-{label}-to-adopted.diff').write_text(d)
checks={}
for unit in ['chapter','interlude']:
 src=(R/'sources'/f'incoming-12-{unit}.md').read_text();s=(R/'proposed'/f'12-{unit}.md').read_text()
 sc=re.findall(r'<!--.*?-->',src,re.S)
 refs=set(re.findall(r'\[\^([^\]]+)\](?!:)',s));defs=re.findall(r'^\[\^([^\]]+)\]:',s,re.M)
 assert len(defs)==len(set(defs))
 assert refs==set(defs),(unit,refs-set(defs),set(defs)-refs)
 assert all(c in s for c in sc),'Lost incoming comment'
 # No changes before the first substantive section following the vignette.
 hs=list(re.finditer(r'^## ',src,re.M)); first=hs[0].start()
 assert s[:s.index('\n## ')]==src[:src.index('\n## ')],unit
 checks[unit]={'footnotes':len(defs),'all_references_resolve':True,'all_incoming_comments_preserved':True,'opening_before_first_section_unchanged':True,'words_including_notes_comments':len(s.split())}
 # Ending before notes remains verbatim, including Mneme/Logos.
 end=re.split(r'^\[\^.*?\]:',src,1,flags=re.M)[0].rstrip().splitlines()[-6:]
 checks[unit]['last_six_lines_before_notes_preserved']=all(l in s for l in end)
 assert checks[unit]['last_six_lines_before_notes_preserved']
(R/'preservation-checks.json').write_text(json.dumps(checks,indent=2)+'\n')
# Small independent render sheets for every display equation, and a native notes sample.
pandoc='/Applications/quarto/bin/tools/x86_64/pandoc'
blocks=[]
for unit in ['chapter','interlude']:
 s=(R/'proposed'/f'12-{unit}.md').read_text()
 for n,m in enumerate(re.findall(r'\$\$.*?\$\$',s,re.S),1):blocks.append(f'### {unit}, equation {n}\n\n{m}\n')
for i in range(0,len(blocks),5):
 md=R/'previews'/f'equations-{i//5+1}.md';md.write_text('\n'.join(blocks[i:i+5]))
 htmlp=md.with_suffix('.html')
 cp=subprocess.run([pandoc,str(md),'-s','--mathml','--metadata','pagetitle=Rung 12 equation check','-o',str(htmlp)],capture_output=True,text=True,check=True)
 assert not cp.stderr,cp.stderr
 t=htmlp.read_text();t=t.replace('</head>','<style>body{max-width:720px;padding:24px;margin:auto;font:20px Georgia}h3{font:18px Arial;margin:26px 0 12px}math{font-size:24px}</style></head>');htmlp.write_text(t)
print('Prepared preservation checks, diffs and',len(blocks),'display equations for render.')
