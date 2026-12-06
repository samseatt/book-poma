from pathlib import Path
from html import escape
import sys, math
O=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/private/tmp/poma-i22-work/figures');O.mkdir(parents=True,exist_ok=True)
class Fig:
 def __init__(self,name,title,num,h,desc):
  self.name=name;self.h=h;self.a=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{h}" viewBox="0 0 1200 {h}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc><defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#333"/></marker></defs><style>text{{font-family:Arial,Helvetica,sans-serif;fill:#171717}}.title{{font-size:35px;font-weight:700}}.head{{font-size:29px;font-weight:700}}.label{{font-size:26px;font-weight:600}}.small{{font-size:24px}}.tiny{{font-size:22px}}.line{{fill:none;stroke:#444;stroke-width:2}}.flow{{fill:none;stroke:#333;stroke-width:3;marker-end:url(#arr)}}.cause{{fill:none;stroke:#666;stroke-width:2;marker-end:url(#arr)}}.proposal{{fill:none;stroke:#555;stroke-width:2.5;stroke-dasharray:8 7;marker-end:url(#arr)}}</style><rect width="1200" height="{h}" fill="white"/>'];self.text(45,55,title,'title');self.text(45,91,f'Figure {num} · Original schematic','small')
 def text(self,x,y,t,c='small',anchor='start',gap=31):
  for i,line in enumerate(t.split('\n')):self.a.append(f'<text x="{x}" y="{y+i*gap}" class="{c}" text-anchor="{anchor}">{escape(line)}</text>')
 def path(self,d,c='line',extra=''):self.a.append(f'<path d="{d}" class="{c}" {extra}/>')
 def box(self,x,y,w,h,fill='#f4f4f4',r=8):self.a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="#777" stroke-width="1.6"/>')
 def circle(self,x,y,r,fill='white'):self.a.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="#333" stroke-width="2"/>')
 def save(self):(O/self.name).write_text('\n'.join(self.a)+'\n</svg>\n')
# 22.2: continuum and author’s extension, without invented quantitative axes.
f=Fig('worlds-and-representations.svg','Which world reaches the senses?','22.2',1120,'The reality–virtuality continuum distinguishes a real environment, augmented reality, augmented virtuality and a virtual environment. Mixed reality spans the interior. A qualitative table extends the discussion to daydreams without claiming a measured presence scale or a generated experiencing person.')
f.text(45,145,'A · The display continuum','head');f.path('M125 255H1075','flow')
for x in [125,445,755,1075]:f.circle(x,255,6,'#333')
for x,txt in [(125,'Real\nenvironment'),(445,'Augmented\nreality'),(755,'Augmented\nvirtuality'),(1075,'Virtual\nenvironment')]:f.text(x,190,txt,'label','middle',30)
f.path('M300 280V302H935V280');f.text(617,338,'Mixed reality','label','middle')
f.text(45,386,'XR groups augmented, mixed and virtual reality technologies.','small')
f.text(45,420,'The real endpoint remains a reference, not a virtual addition.','small')
f.text(45,480,'B · More questions than one line can answer','head')
x=[45,260,485,710,935,1160];ys=[515,600,715,825,935,1045]
f.box(45,515,1115,530,'white',0)
for i in [0,2,4]:f.a.append(f'<rect x="45" y="{ys[i]}" width="1115" height="{ys[i+1]-ys[i]}" fill="#eee"/>')
for xx in x:f.path(f'M{xx} 515V1045')
for yy in ys:f.path(f'M45 {yy}H1160')
for i,txt in enumerate(['Question','Ordinary\nview','Passthrough\nAR','VR\nheadset','Daydream']):f.text((x[i]+x[i+1])/2,549,txt,'label','middle',29)
rows=[['World\npresented','Light from\nsurroundings','Camera view +\nvirtual additions','Rendered\nscene','Remembered /\nimagined scene'],['Body\nrepresented','Physical\nbody','Camera view /\noverlay','Avatar or\nvirtual hands','Imagined body\nor role'],['Other\nparticipants','People\npresent','People +\nvirtual figures','People, scripts\nor learned agents','An imagined\ncast'],['What updates\nthe scene?','Action and\nsensory evidence','Tracking +\nscene software','Tracking +\nscene software','Internal activity;\noutside cues enter']]
for j,row in enumerate(rows):
 for i,txt in enumerate(row):f.text((x[i]+x[i+1])/2,ys[j+1]+39,txt,'small' if i else 'label','middle',31)
f.text(45,1085,'Daydream extends the comparison. The person is not an entry in the scene graph.','small');f.save()
# 22.3: app and bodily/room loops; head pose bypasses physics, event audio bypasses visual compositor.
f=Fig('one-rally-two-loops.svg','One rally, two loops','22.3',1470,'Tracking splits into controller input for the world update and predicted head pose for the eye views. Fixed physics updates the ball, contact and score. Contact events drive audio and haptics independently of visual compositing. Runtime reprojection uses late head pose. The wearer and runtime keep a route to the real room outside the application. An inset shows a mesh becoming shaded pixels.')
f.box(45,130,1110,100,'#e8e8e8');f.text(67,167,'The outer room remains real','head');f.text(67,204,'Floor, furniture, another person approaching — and a wearer who can stop.','small')
f.box(280,430,860,570,'#fafafa')
f.box(45,540,185,145,'#e8e8e8');f.text(137,588,'Real','head','middle');f.text(137,622,'player','head','middle');f.text(137,658,'Moves / senses','tiny','middle')
f.box(300,285,825,115);f.text(320,324,'Tracking: cameras + inertial sensors','head');f.text(320,366,'Controller pose','label');f.text(825,366,'Head pose','label')
f.path('M137 540V340H290','flow');f.path('M675 230V275','cause');f.text(700,260,'Room features','tiny')
f.box(315,505,365,140,'white');f.text(335,545,'World update','head');f.text(335,580,'Ball, racket, contact, score','small');f.text(335,616,'Clock: fixed physics steps','tiny')
f.path('M490 400V495','flow')
f.box(790,505,330,140,'white');f.text(810,545,'Render eye views','head');f.text(810,580,'Scene + predicted pose','small');f.text(810,616,'Clock: app frame','tiny')
f.path('M955 400V495','flow');f.text(965,450,'Predicted for','tiny');f.text(965,478,'display time','tiny')
f.path('M680 570H780','flow');f.text(735,551,'State','tiny','middle')
f.box(790,740,330,115,'white');f.text(810,780,'Runtime / compositor','label');f.text(810,817,'Late-pose reprojection','small');f.path('M955 645V730','flow')
f.path('M1125 342H1177V797H1130','cause');f.text(1170,692,'Late pose','tiny','end')
f.box(315,740,365,115,'white');f.text(335,780,'Audio + haptics','head');f.text(335,818,'Spatial sound; contact buzz','small');f.path('M490 645V730','flow');f.text(508,695,'Contact events','tiny')
f.path('M315 798H137V695','flow')
f.box(790,900,330,73,'white');f.text(955,930,'Displays','label','middle');f.text(955,959,'Clock: display time','tiny','middle');f.path('M955 855V890','flow')
f.path('M790 936H82V695','flow');f.text(348,928,'Light reaches the wearer','small')
# Outer return bypass, deliberately outside app panel.
f.path('M45 180H20V1030H260V660H240','proposal');f.path('M1120 810H1155V1030H260','line','stroke-dasharray="8 7"');f.text(55,1084,'Return belongs to wearer + runtime; the application cannot veto it.','label')
# Graphics inset: triangular sphere -> raster grid, conceptual not data.
f.box(45,1115,1110,295,'white');f.text(65,1155,'From mesh to pixels','head')
cx,cy,rr=183,1284,77
f.circle(cx,cy,rr,'#f4f4f4'); pts=[]
for i in range(8):
 a=2*math.pi*i/8;pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
for px,py in pts:f.path(f'M{cx} {cy}L{px:.1f} {py:.1f}','line')
f.path('M128 1229L237 1339M128 1339L237 1229M183 1207L260 1284L183 1361L106 1284Z','line')
f.text(183,1383,'Triangle mesh','tiny','middle');f.path('M282 1284H360','flow')
f.text(390,1245,'Transform vertices','label');f.text(390,1285,'Rasterize triangles','label');f.text(390,1325,'Shade covered pixels','label');f.path('M720 1284H800','flow')
for i in range(12):
 for j in range(10):
  dx=(i-5.5)/5;dy=(j-4.5)/4
  if dx*dx+dy*dy<=1:
   g=int(100+120*(1-(dx+1)/2)); col=f'#{g:02x}{g:02x}{g:02x}';f.a.append(f'<rect x="{825+i*17}" y="{1200+j*17}" width="17" height="17" fill="{col}" stroke="white" stroke-width=".4"/>')
f.text(927,1383,'Shaded image','tiny','middle');f.text(45,1449,'Schematic paths; physics, application frames and display refresh need not run in lockstep.','small');f.save()
# 22.4: action-conditioned observation vs explicit simulation, no inferred proprietary internals.
f=Fig('ways-to-make-a-world.svg','Same court, different ways to make it','22.4',1030,'A real participant supplies actions to two different interfaces. An explicit simulator updates exposed state and renders views. A generated-world interface accepts action and context and provides successive views, without an exposed ball-and-score ledger in the cited demonstration. A possible hybrid keeps ball and score explicit while generating surroundings; this is a proposal.')
f.box(365,130,470,88,'#e8e8e8');f.text(600,165,'Real participant','head','middle');f.text(600,198,'Chooses actions; receives views','small','middle')
f.path('M470 218V252H300V290','flow');f.path('M730 218V252H900V290','flow')
f.box(45,300,520,450,'#fafafa');f.box(635,300,520,450,'#fafafa')
f.text(70,342,'Explicit simulation','head');f.text(660,342,'Generated-world interface','head')
f.box(80,375,450,80,'white');f.text(305,408,'Exposed state','label','middle');f.text(305,439,'Ball position, velocity, score','small','middle');f.path('M305 455V485','flow')
f.box(80,495,450,72,'white');f.text(305,539,'Rules update the state','label','middle');f.path('M305 567V597','flow')
f.box(80,607,450,72,'white');f.text(305,651,'Render a view of that state','label','middle')
f.text(70,721,'An explicit ledger can outlast the view.','small')
f.box(670,375,450,80,'white');f.text(895,408,'Action + visual context','label','middle');f.text(895,439,'Supplied through the interface','small','middle');f.path('M895 455V485','flow')
f.box(670,495,450,72,'white');f.text(895,539,'Generate the next view','label','middle');f.path('M895 567V597','flow')
f.box(670,607,450,72,'white');f.text(895,651,'Continue the visual encounter','label','middle')
f.text(660,721,'No ball-and-score ledger exposed here.','small')
f.path('M305 750V795H600V830','proposal');f.path('M895 750V795H600','line','stroke-dasharray="8 7"')
f.box(175,840,850,115,'white');f.text(600,877,'Possible hybrid · proposal','head','middle');f.text(600,916,'Explicit ball and score; generated surroundings and surprises.','small','middle')
f.text(45,1000,'Right panel describes an interface, not the unpublished architecture of Genie 3.','small');f.save()
print('Drew',len(list(O.glob('*.svg'))),'figures in',O)
