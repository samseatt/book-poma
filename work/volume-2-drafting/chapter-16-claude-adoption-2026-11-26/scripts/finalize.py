from pathlib import Path
import json,re
R=Path(__file__).resolve().parents[1];p=R/'proposed/16-chapter.md';s=p.read_text();edits=json.loads((R/'local-edits.json').read_text())
old=re.search(r'(?m)^\[\^v2-c16-einstein\]:[^\n]*',s).group()
new='[^v2-c16-einstein]: Albert Einstein, fundraising telegram for the Emergency Committee of Atomic Scientists, May 1946. The [Minnesota Historical Society archival scan](https://storage.googleapis.com/mnhs-finding-aids-public/library/findaids/00355/pdfa/00355-00178.pdf#page=132), PDF page 132, preserves the wording "and we thus drift." The telegram is signed by Einstein; its dateline ends in "22." Capitalization and punctuation are normalized here.'
s=s.replace(old,new);edits.append({'kind':'A/B','before':old,'after':new,'reason':'Epigraph checked visually against signed archival telegram; exact page supplied, no unverified conventional May 24 date imposed.'})
p.write_text(s);(R/'local-edits.json').write_text(json.dumps(edits,ensure_ascii=False,indent=2)+'\n')
# In the bifurcation image, spell out the period rather than leaving a bare numeral.
p=R/'scripts/draw_figures.py';s=p.read_text().replace("(3.5,'4')","(3.5,'Period 4')");p.write_text(s)
