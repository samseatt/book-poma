from pathlib import Path
import json,re
R=Path(__file__).resolve().parents[1]
p=R/'proposed/13-interlude.md';s=p.read_text()
s=s.replace('have since had their braiding demonstrated on quantum processors','have since been made on quantum processors')
s=s.replace('These are quasiparticles of two-dimensional systems, not fundamental particles.','For a realization of non-Abelian topological order and its anyons, see M. Iqbal et al., [*Nature* 626 (2024): 505–511](https://doi.org/10.1038/s41586-023-06934-4). These are engineered quasiparticles or defects, not new fundamental particles.')
p.write_text(s)
p=R/'local-edits.json';rows=json.loads(p.read_text());rows=[x for x in rows if x['before']!='have since been made on quantum processors'];p.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
p=R/'scripts/draw_figures.py';s=p.read_text().replace("'93 MeV/c²'","'93.5 MeV/c²'");p.write_text(s)
# Exact old draft annotation and trailers are preserved in the source snapshots and a focused recovery file.
c=(R/'sources/prior-canon-13-chapter.md').read_text();i=(R/'sources/prior-canon-13-interlude.md').read_text()
trailer=c[c.index('\\_NOTES:'):]
(R/'CANON_NOTES_TRAILER.md').write_text(trailer)
ann=re.findall(r'\[\[.*?\]\]',i,re.S)
(R/'AUTHOR_ANNOTATIONS.md').write_text('# Original Interlude 13 annotation\n\nSource: prior canon, immediately before the Lemuria vignette. The revised vignette retains the measurement/category-system idea. No clinical or physical measurement of the narrator is asserted.\n\n'+ '\n\n'.join(ann)+'\n')
# Structural checks before installation (real local paths checked after installation).
checks={}
for unit in ['chapter','interlude']:
 t=(R/'proposed'/f'13-{unit}.md').read_text();old=(R/'sources'/f'incoming-13-{unit}.md').read_text()
 defs=re.findall(r'^\[\^([^\]]+)\]:',t,re.M);refs=re.findall(r'\[\^([^\]]+)\](?!:)',re.sub(r'<!--.*?-->','',t,flags=re.S))
 protected=[x for x in re.findall(r'<!--.*?-->',old,re.S) if any(k in x for k in ['AI','OVERLAP','DIAGRAM','PLACEHOLDER'])]
 assert all(x in t for x in protected)
 assert set(refs)==set(defs),(unit,set(refs)-set(defs),set(defs)-set(refs))
 assert len(set(defs))==len(defs)
 oldend=old.split('<!-- SOURCE NOTES:')[0].strip().split('\n\n')[-1]
 assert oldend in t,(unit,'ending changed')
 checks[unit]={'footnotes':len(defs),'protected_comments':len(protected),'ending_preserved':True,'words_incoming':len(old.split()),'words_final':len(t.split()),'display_math':len(re.findall(r'\$\$.*?\$\$',t,re.S))}
(R/'pre-install-checks.json').write_text(json.dumps(checks,indent=2)+'\n');print(json.dumps(checks,indent=2))
