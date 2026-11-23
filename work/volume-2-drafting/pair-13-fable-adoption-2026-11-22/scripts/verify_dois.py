from pathlib import Path
import urllib.request,urllib.parse,json,concurrent.futures,time
R=Path(__file__).resolve().parents[1]
D={
'einstein':'10.1002/andp.19053220806','purcell':'10.1119/1.10903','anderson':'10.1103/PhysRev.109.1492','simon1955':'10.2307/1884852','simon1956':'10.1037/h0042769','merton':'10.1126/science.159.3810.56','scarcity':'10.1126/science.1238041','bachelier':'10.24033/asens.476','langevin-translation':'10.1119/1.18725','kramers':'10.1016/S0031-8914(40)90098-2',
'spinstats':'10.1103/PhysRev.58.716','atlas':'10.1016/j.physletb.2012.08.020','cms':'10.1016/j.physletb.2012.08.021','pmns':'10.1038/s41586-020-2177-0','kilonova-gw':'10.1103/PhysRevLett.119.161101','kilonova-nuclei':'10.1038/nature24453','kilonova-sr':'10.1038/s41586-019-1676-3','miller':'10.1126/science.117.3046.528','bennu':'10.1038/s41550-024-02472-9','turnover':'10.1016/j.cell.2005.04.028','anthropomass':'10.1038/s41586-020-3010-5','tajfel':'10.1002/ejsp.2420010202','netflix':'10.1109/SP.2008.33','unruh':'10.1103/PhysRevD.14.870','pointer':'10.1103/RevModPhys.75.715','vanraamsdonk':'10.1007/s10714-010-1034-0',
'anyons-collisions':'10.1126/science.aaz5601','anyons-braid':'10.1038/s41567-020-1019-1','fractional-charge':'10.1038/38241','graph-braid':'10.1038/s41586-023-05954-4','wigner':'10.2307/1968551','exotics':'10.1103/PhysRevLett.115.072001','gfactor':'10.1103/PhysRevLett.130.071801','majorana':'10.1007/BF02961314','katrin':'10.1126/science.adq9592','quasi':'10.1103/PhysRevLett.50.1395','rubin':'10.1086/150317','bullet':'10.1086/508162','planck':'10.1051/0004-6361/201833910','xenon':'10.1103/PhysRevLett.133.191002','pandax':'10.1103/PhysRevLett.133.191001','axion':'10.1103/PhysRevLett.38.1440','mond':'10.1086/161130','rar':'10.1103/PhysRevLett.117.201101','verlinde':'10.21468/SciPostPhys.2.3.016','weinberg':'10.1103/RevModPhys.61.1','kaloper':'10.1103/PhysRevLett.112.091304'}
def fetch(kv):
 k,d=kv;u='https://api.crossref.org/works/'+urllib.parse.quote(d,safe='')
 try:
  with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'POMA-editorial-source-audit/1.0'}),timeout=25) as h:m=json.load(h)['message']
  out={f:m.get(f) for f in ['DOI','title','published','container-title','volume','issue','page','article-number','URL']};out['authors']=[x.get('family') for x in m.get('author',[])[:5]];out['key']=k
 except Exception as e:out={'key':k,'DOI':d,'error':str(e)}
 print(k, out.get('title',out.get('error')),out.get('page'),flush=True);time.sleep(.25);return out
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as p:rows=list(p.map(fetch,D.items()))
(R/'doi-metadata.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
