from pathlib import Path
import re,csv,json,hashlib,shutil,argparse
B=Path(__file__).resolve().parent
parser=argparse.ArgumentParser(description='Rebuild rung 10 figures from archived source and CSVs; does not modify canon by default.')
parser.add_argument('--output',type=Path,default=B/'generated-assets')
args=parser.parse_args()
src=B/'source-assets'
dest=args.output

def rows(name):return [{k:float(v) for k,v in r.items()} for r in csv.DictReader((B/name).open())]
def derived(s,n):
 h=hashlib.sha256((src/n).read_bytes()).hexdigest()
 s=re.sub(r'<metadata\b[\s\S]*?</metadata>','',s)
 s=s.replace(' xmlns:c2pa="http://c2pa.org/manifest"','')
 return s.replace('<title',f'<!-- Derived from Fable asset {n}; SHA-256 {h}. Codex checked/revised 2026-11-20; signed original retained in adoption source-assets. -->\n<title',1)
def replace_data_paths(s,paths):
 j=iter(paths)
 return re.sub(r'<path d="[^"]+"',lambda m:'<path d="'+next(j)+'"',s)
def coords(points):return ' '.join(('M' if j==0 else 'L')+f'{x:.1f} {y:.1f}' for j,(x,y) in enumerate(points))

for n in ['10-chapter/gaia-chapters.svg','10-chapter/daisyworld.svg','10-interlude/service-map.svg','10-interlude/hnsw.svg','10-interlude/goodput.svg']:
 p=dest/n;p.parent.mkdir(parents=True,exist_ok=True)
 s=(src/n).read_text()
 if n.endswith('/daisyworld.svg'):
  s=derived(s,n);d=rows('daisyworld.csv')
  x=lambda r:120+(r['luminosity']-.6)*780/1.1
  yt=lambda t:286.6666667-t*260/90
  yc=lambda c:500-c*137.5
  paths=[coords([(x(r),yt(r[k])) for r in d]) for k in ['bare','living']]
  for k in ['white','black']:paths.append(coords([(120,500)]+[(x(r),yc(r[k])) for r in d]+[(900,500)])+' Z')
  s=replace_data_paths(s,paths)
  s=s.replace('about 25 degrees','about 24 degrees').replace('19 and 26','19 and 29').replace('about 0.75 to about 1.55','about 0.71 to about 1.55')
 if n.endswith('/goodput.svg'):
  s=derived(s,n);d=rows('serving-goodput.csv')
  paths=[coords([(130,460)]+[(130+75*r['arrival_rate'],460-370*r[k]/7) for r in d]) for k in ['throughput','goodput']]
  s=replace_data_paths(s,paths)
  s=s.replace('about 6.4','about 6.6')
  peak=max(d,key=lambda r:r['goodput']); y=460-370*peak['goodput']/7
  # The incoming annotation already sits at the same sampled peak (load 5).
  s=re.sub(r'(<circle cx="505\.0" cy=")[^"]+("[^>]*>)',lambda m:m[1]+f'{y:.1f}'+m[2],s)
 if n.endswith('/hnsw.svg'):
  s=derived(s,n)
  # Move one unvisited point consistently in all layers, so the displayed
  # upper greedy hop actually improves most among its drawn neighbors.
  s=s.replace('872.7','932.7')
  s=s.replace('and repeats, finishing among','and repeats; the lower-layer search can explore several candidates, finishing among')
  a='<line x1="804.7" y1="435.0" x2="850.3" y2="439.9" stroke="#111" stroke-width="3"/><polygon points="862.2,441.2 849.6,445.9 850.9,434.0" fill="#111"/>'
  b='<line x1="862.2" y1="441.2" x2="823.8" y2="448.7" stroke="#111" stroke-width="3"/><polygon points="812.1,451.0 822.7,442.8 825.0,454.6" fill="#111"/>'
  assert a in s and b in s
  # Add a short admissible graph edge and show one improving final hop.
  s=s.replace(a,'<line x1="804.7" y1="435.0" x2="819.0" y2="453.2" stroke="#111" stroke-width="3"/><polygon points="826.1,462.2 814.6,456.7 823.8,449.5" fill="#111"/>').replace(b,'')
  s=s.replace('<circle cx="812.1" cy="451.0" r="9"','<circle cx="826.1" cy="462.2" r="9"')
  s=s.replace('x1="812.1" y1="461.0" x2="812.1" y2="530"','x1="826.1" y1="472.2" x2="826.1" y2="530"').replace('x="812.1" y="548"','x="826.1" y="548"')
  # The query star's center is (830.8,448.7); this hop decreases 29.5 ->14.3.
  s=s.replace('nearest found','best found')
 p.write_text(s)

print('Wrote five figures to',dest)
