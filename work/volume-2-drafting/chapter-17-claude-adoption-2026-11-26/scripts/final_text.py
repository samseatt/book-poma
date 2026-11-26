from pathlib import Path
import json,re
R=Path(__file__).resolve().parents[1]; S=R.parents[2]
p=S/'manuscripts/volume-2/17-chapter.md'; s=p.read_text(); edits=[]
def replace(old,new,why,kind='B'):
 global s
 assert s.count(old)==1,(old,s.count(old))
 s=s.replace(old,new);edits.append(dict(before=old,after=new,reason=why,classification=kind))
replace("It's to keep a door in every cage: to build the ways of thinking, institutions and technologies that let a model be revised before it fails catastrophically.","It's to keep a door in every cage: to build the ways of thinking, institutions and technologies that let a model be revised before it fails catastrophically. Even skepticism about models is itself a model of how systems behave.","Restore the prior canon's self-implication without interrupting the anomaly passage.",'C')
replace('produced no terrorism convictions','produced no known terrorism convictions','Use the documented public-record claim rather than asserting access to every possible case.')
replace("Three months may be too short to move a fixed point a decade in the making, or the effect may be smaller than the critics fear.","In a seven-week experiment on X, turning the ranked feed on shifted some political views to the right; turning it off for existing users produced no comparable shift. Users kept following accounts they had encountered through the algorithm.[^v2-c17-x2026] Changing the feed need not erase its history.","A pre-freeze experimental result adds a concrete mechanism; on/off groups are not described as a within-person reversal test.")
note='Germain Gauthier, Roland Hodler, Philine Widmer and Ekaterina Zhuravskaya, [“The political effects of X’s feed algorithm”](https://doi.org/10.1038/s41586-026-10098-2), published online 18 February 2026, before this volume’s cutoff. The 2023 experiment randomized active US users for seven weeks. Effects concerned selected political views, not a detectable shift in self-reported party identity or affective polarization. Initial feed groups differed; the on/off asymmetry is not a within-person crossover estimate. The followings mechanism helps explain persistence, not a proof of a permanent societal fixed point.'
s+='\n[^v2-c17-x2026]: '+note+'\n'
# The 2024 correction is within the narrative horizon; the later correction is tracked in the audit.
pat=r'^(\[\^v2-c17-meta2023\]:.*)$'
match=re.search(pat,s,re.M);assert match
old=match.group(0)
new=old+' See also the [2024 correction](https://doi.org/10.1126/science.adu8261).'
s=s.replace(old,new)
p.write_text(s)
(R/'final-edits.json').write_text(json.dumps(edits,ensure_ascii=False,indent=2)+'\n')
print('Final local edits:',len(edits))
