from pathlib import Path
import urllib.request,concurrent.futures,json,re,hashlib
R=Path(__file__).resolve().parents[1];(R/'research').mkdir(exist_ok=True)
urls={
'nist-masses':'https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=&all=all&ascii=ascii2&isotype=all',
'carroll':'https://www.gutenberg.org/cache/epub/11/pg11.txt',
'purcell':'https://www.damtp.cam.ac.uk/user/gold/pdfs/teaching/old_literature/Purcell1977.pdf',
'pdg-quarks':'https://pdg.lbl.gov/2024/tables/rpp2024-sum-quarks.pdf',
'pdg-leptons':'https://pdg.lbl.gov/2024/tables/rpp2024-sum-leptons.pdf',
'pdg-bosons':'https://pdg.lbl.gov/2024/tables/rpp2024-sum-gauge-higgs-bosons.pdf',
'pdg-neutrino':'https://pdg.lbl.gov/2024/reviews/rpp2024-rev-neutrino-mixing.pdf',
'feynman':'https://www.nobelprize.org/uploads/2018/06/feynman-lecture.pdf',
'git':'https://git-scm.com/book/en/v2/Git-Internals-Git-Objects',
'sweeney':'https://dataprivacylab.org/projects/identifiability/',
'muon':'https://arxiv.org/html/2505.21476v3',
'desi':'https://arxiv.org/html/2503.14738v3',
}
def get(kv):
 k,u=kv
 try:
  q=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
  with urllib.request.urlopen(q,timeout=30) as f:data=f.read()
  ext='.pdf' if data.startswith(b'%PDF') else '.txt' if k=='carroll' else '.html'
  (R/'research'/f'{k}{ext}').write_bytes(data)
  return {'key':k,'url':u,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'file':f'research/{k}{ext}'}
 except Exception as e:return {'key':k,'url':u,'error':str(e)}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as p:rows=list(p.map(get,urls.items()))
(R/'research-index.json').write_text(json.dumps(rows,indent=2)+'\n')
for r in rows:print(r['key'],r.get('bytes',r.get('error')))
