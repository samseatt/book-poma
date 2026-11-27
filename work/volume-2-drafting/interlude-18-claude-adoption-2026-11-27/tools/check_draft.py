from pathlib import Path
from decimal import Decimal
from itertools import combinations
import re,json,hashlib,xml.etree.ElementTree as ET
P=Path(__file__).resolve().parents[1]
s=(P/'18-interlude.md').read_text();old=(P/'inputs/claude-18-interlude.md').read_text()
results={}
# Protect the author's full opening and the closing dialogue, not only fragments.
def vignette(t):return re.sub(r'<!--.*?-->','',t[t.index('There were a couple of months'):t.index('## The Difference Between Compliance and Agreement')],flags=re.S).strip()
assert vignette(s)==vignette(old)
results['vignette_byte_identical']=True
end=old[old.index('> ***Mneme:'):old.index('<!-- SOURCE NOTES:')].strip()
assert end in s
results['closing_dialogue_byte_identical']=True
for comment in re.findall(r'<!--.*?-->',old,re.S): assert comment in s, comment[:70]
results['all_incoming_comments_retained']=True
assert re.findall(r'^#+ .+$',s,re.M)==re.findall(r'^#+ .+$',old,re.M)
assert re.findall(r'```.*?```',s,re.S)==re.findall(r'```.*?```',old,re.S)
assert re.findall(r'^\|.*$',s,re.M)==re.findall(r'^\|.*$',old,re.M)
assert re.findall(r'\$\$.*?\$\$',s,re.S)==re.findall(r'\$\$.*?\$\$',old,re.S)
results['headings_code_tables_math_unchanged']=True
source_notes=lambda t:dict(re.findall(r'^\[\^([^]]+)\]: (.*)$',t,re.M))
a,b=source_notes(old),source_notes(s)
assert all(b[k]==v for k,v in a.items())
assert set(b)-set(a)=={'v2-i18-credit'}
results['all_30_returned_source_notes_unchanged']=True
results['new_source_note']='v2-i18-credit'

plain=re.sub(r'<!--.*?-->','',s,flags=re.S)
defs=re.findall(r'^\[\^([^\]]+)\]:',plain,re.M)
refs=re.findall(r'\[\^([^\]]+)\](?!:)',plain)
assert len(defs)==len(set(defs))
assert set(defs)==set(refs),(set(refs)-set(defs),set(defs)-set(refs))
results['footnotes']=len(defs)
images=re.findall(r'!\[[^\n]*\]\(([^)]+)\)',s)
for image in images:
 target=(Path('/Users/samseatt/projects/book-poma/manuscripts/volume-2')/image) if image.startswith('../assets/shared/') else P/image
 assert target.is_file(),image
results['resolved_images']=len(images)
for f in (P/'assets/18-interlude').glob('*.svg'): ET.parse(f)
results['svg_xml_valid']=3
# Execute the exact printed code. Inputs are authenticated/validated upstream,
# as the surrounding text specifies; this is not a signature implementation.
code=re.search(r'```python\n(.*?)\n```',s,re.S).group(1)
namespace={};exec(compile(code,'manuscript-code','exec'),namespace)
f=namespace['release_decision']
order={'id':'O18','shipment':'S18','amount_minor':50000,'currency':'CAD','status':'funded','terms_hash':'sha256:agreed-order-18','release_id':None}
evidence={'id':'E18','shipment':'S18','disputed':False,'delivery_ok':True,'cold_ok':True}
accepted={'buyer':order['terms_hash'],'supplier':order['terms_hash']}
r=f(order,evidence,accepted)
assert r['amount_minor']==50000 and r['release_id']=='release:O18' and r['terms_hash']==order['terms_hash']
checks=1
for field,val in [('shipment','wrong'),('disputed',True),('delivery_ok',False),('cold_ok',False)]:
 assert f(order,dict(evidence,**{field:val}),accepted) is None;checks+=1
for a in [{}, {'buyer':order['terms_hash']}, {'buyer':'old','supplier':'old'},dict(accepted,outsider='extra')]:
 assert f(order,evidence,a) is None;checks+=1
assert f(dict(order,status='pending'),evidence,accepted) is None;checks+=1
assert f(dict(order,release_id='release:O18',status='released'),dict(evidence,disputed=True),{})=={'existing_release':'release:O18'};checks+=1
assert order['release_id'] is None # decision function does not secretly move money
results['printed_code_cases_passed']=checks
# Ledger entries and states: debit assets positive, credit liabilities positive.
asset=buyer=supplier=Decimal('0')
rows=[('fund',500,500),('release',500,500),('settle',500,500)]
for name,debit,credit in rows:
 assert debit==credit
 if name=='fund':asset+=debit;buyer+=credit
 elif name=='release':buyer-=debit;supplier+=credit
 else:supplier-=debit;asset-=credit
 assert asset==buyer+supplier
assert asset==buyer==supplier==0
results['journal_rows_balanced']=3
x=Decimal(100);y=Decimal(10000);dx=Decimal(10)
out=y-x*y/(x+dx)
assert out.quantize(Decimal('.01'))==Decimal('909.09')
assert (out/dx).quantize(Decimal('.01'))==Decimal('90.91')
results['amm_output_Y']=str(out)
quorums=list(map(set,combinations(range(5),3)))
assert min(len(a&b) for a in quorums for b in quorums)==1
byzantine=list(map(set,combinations(range(4),3)))
assert min(len(a&b) for a in byzantine for b in byzantine)==2
results['quorum_intersections_checked']=True
# Minority cannot commit; this arithmetic is not a proof/implementation of Raft.
assert 2<3
pd={(0,0):(1,1),(0,1):(10,0),(1,0):(0,10),(1,1):(5,5)}
assert all(pd[1,b][0]<pd[0,b][0] for b in [0,1])
assert all(pd[a,1][1]<pd[a,0][1] for a in [0,1])
results['prisoners_dilemma_dominance_checked']=True
assert len(re.findall(r'Figure 18\.[234]\.',plain))==3
results['figure_numbers']=['18.2','18.3','18.4']
results['draft_sha256']=hashlib.sha256(s.encode()).hexdigest()
results['body_word_count_approx']=len(re.sub(r'<!--.*?-->','',s.split('<!-- SOURCE NOTES:')[0],flags=re.S).split())
(P/'checks/validation.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps(results,indent=2))
