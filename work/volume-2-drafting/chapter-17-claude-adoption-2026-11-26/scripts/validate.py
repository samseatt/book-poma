from pathlib import Path
import re,json,hashlib,subprocess,xml.etree.ElementTree as ET,importlib.util
R=Path(__file__).resolve().parents[1];S=R.parents[2]
repo=Path('/Users/samseatt/projects/book-poma');rel=Path('manuscripts/volume-2/17-chapter.md');p=S/rel;s=p.read_text()
incoming=(R/'inputs/17-chapter.md').read_text();old=(R/'inputs/prior-canon-17-chapter.md').read_text()
spec=importlib.util.spec_from_file_location('checker',repo/'work/editorial-tools/check_manuscript.py');c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)
defs,refs,duplicates,missing,unused=c.note_inventory(s)
opening=lambda t:t[t.index('The auditorium'):t.index('## The Model Before the Cage')]
ending=lambda t:t[t.index('## Toward Encapsulation'):].split('<!-- SOURCE NOTES')[0].strip()
comments=lambda t:re.findall(r'<!--.*?-->',t,re.S)
protected=[v for v in comments(incoming)+comments(old) if re.search(r'AI|DIAGRAM|OVERLAP',v,re.I)]
lost=[v for v in protected if v not in s]
proc=subprocess.run(['/Applications/quarto/bin/tools/pandoc','--from=markdown','--to=json',str(p)],text=True,capture_output=True,check=True)
nodes=list(c.nodes(json.loads(proc.stdout)));imgs=[n['c'][-1][0] for n in nodes if n['t']=='Image']
missingimgs=[u for u in imgs if not (p.parent/u).exists() and not ((repo/rel).parent/u).exists()]
collisions=[]
for other in (repo/'manuscripts').rglob('*.md'):
 if other==repo/rel:continue
 shared=set(defs)&set(c.note_inventory(other.read_text())[0])
 if shared:collisions.append({'file':str(other),'ids':sorted(shared)})
figs=[]
for f in (p.parent/'assets/17-chapter').glob('*.svg'):
 root=ET.parse(f).getroot();colors=set(re.findall(r'#[0-9a-fA-F]{3,6}',f.read_text()))
 assert all((len(set(v[1:]))==1 if len(v)==4 else v[1:3]==v[3:5]==v[5:7]) for v in colors),colors
 figs.append({'file':str(f.relative_to(S)),'valid_xml':True,'grayscale':True,'minimum_label_px':min(float(e.attrib['font-size']) for e in root.iter() if 'font-size' in e.attrib)})
manifest=json.loads((S/'work/manuscript-manifest.json').read_text());base=json.loads((repo/'work/manuscript-manifest.json').read_text());changed=[]
for a,b in zip(base['documents'],manifest['documents']):
 if a!=b:changed.append(a['unit_id'])
entry=next(d for d in manifest['documents'] if d['unit_id']=='v2-17-chapter')
dad='his daily weights trended down, his weakness grew, the atrophy of his skeletal muscle was visible and his serum albumin kept falling'
recoveries=['The system becomes exquisitely instrumented—and permanently confused.','The model is learned as posture.','The cage is not made of darkness. It is made of orientation.','Even skepticism about models is itself a model of how systems behave.']
report={'incoming_opening_verbatim':opening(s)==opening(incoming),'incoming_ending_verbatim':ending(s)==ending(incoming),'father_observations_retained':dad in s and dad in incoming,'lost_protected_comments':lost,'restorations_present':all(x in s for x in recoveries),'cages_at_every_scale_retained':'## Cages at Every Scale' in s,'defined_notes':len(defs),'references':len(refs),'duplicates':duplicates,'missing_notes':missing,'unused_notes':unused,'bookwide_collisions':collisions,'display_math':sum(n['t']=='Math' and n['c'][0]['t']=='DisplayMath' for n in nodes),'images':imgs,'missing_images':missingimgs,'figures':figs,'manifest_units_changed':changed,'manifest_hash_matches':entry['active_source']['sha256']==hashlib.sha256(p.read_bytes()).hexdigest(),'source_inputs_unchanged':all(hashlib.sha256(Path(r['source']).read_bytes()).hexdigest()==r['sha256'] for r in json.loads((R/'input-hashes.json').read_text())),'limitations':['Full correction notices for the Meta 2020 study require final-reference follow-up; see SOURCE_AUDIT.md.','No new patient-record reconstruction or full-book print build.']}
report['passed']=all(report[k] for k in ['incoming_opening_verbatim','incoming_ending_verbatim','father_observations_retained','restorations_present','cages_at_every_scale_retained','manifest_hash_matches','source_inputs_unchanged']) and not any([lost,duplicates,missing,unused,collisions,missingimgs]) and changed==['v2-17-chapter'] and report['display_math']==3 and len(figs)==2
(R/'validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps(report,ensure_ascii=False,indent=2));assert report['passed']
