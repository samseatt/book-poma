"""Original, conceptual grayscale SVG. No quantitative model is implied."""
from pathlib import Path
from html import escape
OUT=Path(__file__).resolve().parents[4]/'manuscripts/volume-2/assets/coda'
a=['''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1180" viewBox="0 0 1200 1180" role="img" aria-labelledby="title desc">
<title id="title">Eleven lenses, one proposed regulator</title>
<desc id="desc">The world being regulated contains state (12), parts (13), hidden causes (14), dynamics (16), and shared substrate (19). Observation proceeds through sensing (15) to a model (17). A bounded operator (21) can revise the model and target (18). The model and target inform comparison and release, closure (22). Existing local effectors act on the world. A parallel dotted branch shows the collective Extended Hand proposed for Volume III. Wiring (20) concerns the connections throughout. All participants remain inside the larger system.</desc>
<defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0L8 4L0 8Z" fill="#333"/></marker></defs>
<style>text{font-family:Arial,Helvetica,sans-serif;fill:#202020}.title{font-size:35px;font-weight:700}.head{font-size:27px;font-weight:700}.label{font-size:25px;font-weight:600}.small{font-size:23px}.line{fill:none;stroke:#444;stroke-width:2}.flow{fill:none;stroke:#333;stroke-width:3;marker-end:url(#arrow)}.revise{fill:none;stroke:#555;stroke-width:2;marker-end:url(#arrow)}.future{fill:none;stroke:#555;stroke-width:3;stroke-dasharray:9 7;marker-end:url(#arrow)}</style>
<rect width="1200" height="1180" fill="white"/>''']
def text(x,y,t,c='small',anchor='start',gap=32):
 for i,l in enumerate(t.split('\n')):a.append(f'<text x="{x}" y="{y+i*gap}" class="{c}" text-anchor="{anchor}">{escape(l)}</text>')
def box(x,y,w,h,fill='#f5f5f5',dash=False):
 a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{fill}" stroke="#555" stroke-width="1.6"'+(' stroke-dasharray="9 7"' if dash else '')+'/>')
def path(d,c='flow'):a.append(f'<path d="{d}" class="{c}"/>')
text(40,50,'Eleven lenses, one proposed regulator','title')
text(40,89,'Figure II.1 · The book’s synthesis of Chapters 12–22')
# Domain is not a sixth widget: it is the structured thing regulated.
box(40,235,330,660,'#efefef')
text(65,280,'THE WORLD','head');text(65,315,'being regulated')
items=[(375,'12 · State','What condition persists?'),(470,'13 · Parts','Who or what must fit?'),(565,'14 · Hidden causes','What lies underneath?'),(660,'16 · Dynamics','What changes what?'),(755,'19 · Shared substrate','What bears the load?')]
for y,h,t in items:text(65,y,h,'label');text(65,y+35,t)
text(65,853,'Holons in their milieu','small')
# Deliberative side. Operator is a finite participant, not an outside monarch.
box(470,180,260,120);text(600,219,'21 · Operator','head','middle');text(600,257,'A bounded mind','small','middle')
box(830,180,300,120);text(980,219,'18 · Target','head','middle');text(980,257,'What should hold?','small','middle')
path('M730 240H830','revise')
text(780,217,'revises','small','middle')
path('M600 300V355H980V430','revise');text(750,343,'revises the model','small','middle')
box(470,430,260,140);text(600,471,'15 · Sensing','head','middle');text(600,510,'What reaches us?','small','middle');text(600,543,'What is missed?','small','middle')
box(830,430,300,140);text(980,471,'17 · Model','head','middle');text(980,510,'Which account fits?','small','middle');text(980,543,'What would correct it?','small','middle')
path('M370 500H470');path('M730 500H830')
path('M510 430V300','revise');text(526,397,'evidence','small')
path('M980 570V690');text(1000,620,'compare','small')
path('M1130 240H1160V760H1130');text(1147,660,'','small')
box(830,690,300,140);text(980,730,'22 · Closure','head','middle');text(980,768,'Pause, compare,','small','middle');text(980,801,'revise or release','small','middle')
box(470,690,260,140);text(600,732,'Local effectors','head','middle');text(600,770,'Already present','small','middle');text(600,803,'in Volume II','small','middle')
path('M830 760H730');path('M470 790H370')
text(411,821,'action','small','middle')
# Proposed collective capability is visibly separate from existing local actuation.
box(470,940,660,125,'#fafafa',True)
text(800,982,'The Extended Hand · Volume III','head','middle')
text(800,1020,'Collective action, offered and answerable','small','middle')
path('M980 830V940','future')
path('M470 1005H205V895','future')
text(370,975,'action','small','middle')
# Wiring identifies the arrangements, not an additional serial stage.
text(470,145,'20 · Wiring: how these parts can work together','label')
text(40,1118,'Solid: observation and action already possible. Dotted: collective capacity to build.')
text(40,1152,'Observer, model and effectors are themselves parts of the larger world.')
(OUT/'eleven-lenses-regulator.svg').write_text('\n'.join(a)+'\n</svg>\n')
print(OUT/'eleven-lenses-regulator.svg')
