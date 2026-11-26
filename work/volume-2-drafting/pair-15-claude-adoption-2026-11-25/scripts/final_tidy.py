from pathlib import Path
import json
R=Path(__file__).resolve().parents[1];E=json.loads((R/'local-edits.json').read_text())
def fix(u,a,b,why):
 p=R/'proposed'/f'15-{u}.md';t=p.read_text();assert t.count(a)==1,(a,t.count(a));p.write_text(t.replace(a,b,1));E.append(dict(unit=u,kind='A/B',before=a,after=b,reason=why))
fix('chapter','Or did it arrive intact and get denied authority: disregarded, suppressed, or simply not on the list of things anyone is obliged to read.','Or did it arrive intact, only to be disregarded, suppressed, or simply left off the list of things anyone is obliged to read?','Complete the diagnostic question grammatically.')
fix('interlude','one that reads 71, 73, 72 and 70 is accurate on average but imprecise.','one that reads 70, 74, 71 and 73 is accurate on average but imprecise.','Make the stated mean exactly 72 kg.')
fix('interlude',"a hundred billion times weaker than the Earth's", "billions of times weaker than the Earth's",'Avoid turning a bandwidth-dependent best sensitivity into one universal device specification.')
(R/'local-edits.json').write_text(json.dumps(E,ensure_ascii=False,indent=2)+'\n')
