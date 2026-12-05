from pathlib import Path
from html import escape

root = Path(__file__).parent
dest = root / 'assets/20-interlude'
dest.mkdir(parents=True, exist_ok=True)
parts = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1310" viewBox="0 0 1200 1310" role="img" aria-labelledby="title desc">
<title id="title">The worker and the workshop</title>
<desc id="desc">Two distinct loops. In the inner agent loop, context feeds a fixed-weight model, whose tool requests pass to a runtime. Tools affect a workspace and observations return to context; the model can instead finish or ask for help. In the outer DGM process, a fixed procedure selects an archived parent. A diagnostic model proposes a change, the parent implements it in agent software, and coding-task evaluations yield a candidate and records. Operationally valid candidates enter the archive, which can retain older and lower-scoring agents. The foundation weights and outer search procedure are not evolved here.</desc>
<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 Z" fill="#333"/></marker></defs>
<style>text{font-family:Arial,Helvetica,sans-serif;fill:#171717}.title{font-size:34px;font-weight:700}.head{font-size:27px;font-weight:700}.label{font-size:25px;font-weight:600}.small{font-size:22px}.tiny{font-size:20px}.box{fill:white;stroke:#333;stroke-width:2}.flow{fill:none;stroke:#333;stroke-width:3;marker-end:url(#arrow)}.thin{fill:none;stroke:#555;stroke-width:2;marker-end:url(#arrow)}</style>
<rect width="1200" height="1310" fill="white"/>
<text x="56" y="57" class="title">The worker and the workshop</text>
<text x="56" y="87" class="small">Figure 20.2 · A schematic of the Darwin Gödel Machine</text>
<rect x="32" y="112" width="1136" height="430" rx="12" fill="#f4f4f4" stroke="#888"/>
<text x="56" y="153" class="head">A · Working on a task</text>
<rect x="32" y="580" width="1136" height="630" rx="12" fill="#f4f4f4" stroke="#888"/>
<text x="56" y="622" class="head">B · Producing another version of the worker</text>
<text x="56" y="655" class="small">Fixed outer procedure · agent software changes; model weights do not</text>
''']

def text(x,y,s,cls='small',anchor='middle'):
    parts.append(f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}">{escape(s)}</text>')

def box(x,y,w,h,title,lines):
    parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" class="box"/>')
    text(x+w/2,y+33,title,'label')
    for i,line in enumerate(lines): text(x+w/2,y+63+27*i,line)

def arrow(d,thin=False):
    parts.append(f'<path d="{d}" class="{"thin" if thin else "flow"}"/>')

box(64,190,300,102,'Current context',['Task + selected records'])
box(450,190,300,102,'Foundation model',['Weights stay fixed'])
box(836,190,300,102,'Runtime + tools',['Dispatch the request'])
arrow('M364 241 H444'); arrow('M750 241 H830')
box(836,378,300,92,'Workspace',['Files / processes'])
box(450,378,300,92,'Observations',['Outputs / errors'])
arrow('M986 292 V372'); arrow('M836 424 H756')
arrow('M450 424 H214 V298')
text(214,460,'Update the next context','tiny')
arrow('M600 292 V328',True)
text(600,355,'Finish / ask / stop at limit','small')
text(56,510,'An accepted tool call can change the world. A claim that it ran cannot.',anchor='start')

box(64,705,300,102,'Archive',['Agents + their records'])
box(450,705,300,102,'Select a parent',['Code chooses a version'])
box(836,705,300,102,'Diagnose',['Model proposes a change'])
arrow('M364 756 H444'); arrow('M750 756 H830')
box(836,903,300,102,'Parent edits a copy',['Modified agent software'])
box(450,903,300,102,'Evaluate candidate',['Coding tasks + records'])
box(64,903,300,102,'Admission check',['Runs / produces edits'])
arrow('M986 807 V897'); arrow('M836 954 H756'); arrow('M450 954 H370')
text(600,866,'Candidate uses loop A','small')
arrow('M600 874 V897',True)
arrow('M214 903 V813')
text(230,860,'Admit','tiny','start')
arrow('M214 1005 V1040',True)
text(214,1067,'Otherwise: no admission','tiny')
text(56,1121,'The archive can retain older and lower-scoring agents for later exploration.',anchor='start')
text(56,1155,'A candidate’s test score is evidence for selection, not proof of general improvement.',anchor='start')
text(56,1250,'Original drawing from the May 2025 paper and released implementation.','tiny',anchor='start')
text(56,1280,'Arrows show information and work flow; no experimental lineage is reproduced.','tiny',anchor='start')
parts.append('</svg>')
(dest/'worker-and-workshop.svg').write_text('\n'.join(parts))
(root/'figure-preview.html').write_text('<!doctype html><meta charset="utf-8"><style>body{margin:0;background:white}img{display:block;width:1200px}</style><img src="assets/20-interlude/worker-and-workshop.svg">')
