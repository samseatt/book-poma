from pathlib import Path
from html import escape
import subprocess,tempfile,json
ROOT=Path(__file__).resolve().parents[1]

class SVG:
    def __init__(self,w,h,title,desc):
        self.w,self.h=w,h
        self.parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">',f'<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>',
        '<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#333"/></marker></defs>',
        '<rect width="100%" height="100%" fill="white"/>',
        '<g font-family="Arial, Helvetica, sans-serif" fill="#171717">']
    def text(self,x,y,lines,size=25,bold=False,anchor='middle',step=32):
        if isinstance(lines,str):lines=[lines]
        weight='700' if bold else '400'
        self.parts.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">'+''.join(f'<tspan x="{x}" dy="{0 if i==0 else step}">{escape(t)}</tspan>' for i,t in enumerate(lines))+'</text>')
    def rect(self,x,y,w,h,fill='#f4f4f4',stroke='#444',rx=7,width=2):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')
    def path(self,d,width=3,dashed=False,arrow=True):
        self.parts.append(f'<path d="{d}" fill="none" stroke="#333" stroke-width="{width}"'+(' stroke-dasharray="9 7"' if dashed else '')+(' marker-end="url(#arrow)"' if arrow else '')+'/>')
    def write(self,path):
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text('\n'.join(self.parts+['</g></svg>']))

s=SVG(1100,715,'The seconds the supervisor was never given','Two illustrative, unscaled handover timelines. In the adequate case, waiting for evidence, orientation, decision, and intervention finish before a deadline. In the inadequate case orientation is still under way at the deadline. Having authority and usable controls is a separate requirement.')
s.text(50,50,'The seconds the supervisor was never given',34,True,'start')
s.text(50,89,'A handover needs time to become an intervention.',25,False,'start')
s.text(840,126,'Last useful moment',23,True)
s.text(70,160,'A. Enough time',25,True,'start')
for x,w,lines,shade in [(70,160,['Evidence','arrives'],'#ededed'),(230,180,['Orient to','the situation'],'#dfdfdf'),(410,130,['Decide'],'#c9c9c9'),(540,180,['Intervene','effectively'],'#b3b3b3')]:
    s.rect(x,180,w,88,shade,rx=0)
    s.text(x+w/2,213 if len(lines)>1 else 229,lines,23,step=29)
s.path('M70 291 H1020',2)
s.text(770,258,'margin',20)
s.text(1020,320,'time',21,anchor='end')
s.text(70,320,'handover needed',21,anchor='start')
s.text(70,360,'B. Too little time',25,True,'start')
s.rect(70,380,320,88,'#ededed',rx=0)
s.text(230,413,['Waiting for usable','evidence'],23,step=29)
s.rect(390,380,620,88,'#dfdfdf',rx=0)
s.text(600,413,['Still reconstructing','the situation'],23,step=29)
s.path('M70 491 H1020',2)
s.path('M840 142 V505',3,True,False)
s.text(927,440,'Too late',23,True)
s.text(1020,520,'time',21,anchor='end')
s.text(70,520,'handover needed',21,anchor='start')
s.rect(50,552,1000,100,'#fafafa')
s.text(75,586,'Time is only one condition.',25,True,'start')
s.text(75,624,'The person must also have authority and controls that still work.',24,False,'start')
s.text(50,689,'Schematic, not to scale; no measured accident response times.',22,False,'start')
s.write(ROOT/'assets/21-chapter/handover-window.svg')

s=SVG(1120,1240,'A partnership with a way to disagree','Human and machine propose, question, and revise. Independently obtained evidence enters comparison. An authorization gate permits a bounded action or holds and reroutes the request; essential work continues separately. Affected people can challenge the gate. Outcomes feed back to changes in model, procedures, allocation and permissions.')
s.text(55,48,'A partnership with a way to disagree',35,True,'start')
s.text(55,85,'An answer is not permission. A hold is not a shutdown.',25,False,'start')
# Feedback outside the forward path, behind the boxes.
s.path('M1010 1092 H1090 V111 H260 V147',2,True)
s.path('M815 111 V147',2,True)
for x,title in [(65,'Human'),(620,'Machine')]:
    s.rect(x,150,390,125,'#e6e6e6')
    s.text(x+195,190,title,29,True)
    s.text(x+195,232,'Propose · question · revise',24)
s.path('M260 275 V304 H565 V345')
s.path('M815 275 V345')
s.rect(65,345,265,175)
s.text(197.5,384,['Evidence from','the world'],25,True,step=30)
s.text(197.5,458,['Not supplied only','by the answer'],23,step=28)
s.path('M330 425 H415')
s.rect(420,345,590,160)
s.text(715,388,'Compare',29,True)
s.text(715,431,['Expose agreement, disagreement','and what remains unknown.'],24,step=32)
s.path('M600 505 V605')
s.text(615,558,'proposal',22,anchor='start')
s.rect(65,605,265,130)
s.text(197.5,646,['Affected people'],25,True)
s.text(197.5,690,['Challenge / appeal'],23)
s.path('M330 670 H415',2,True)
s.rect(420,605,360,130,'#d9d9d9',width=3)
s.text(600,650,'Authorization',29,True)
s.text(600,692,'Who may do what, now?',23)
s.path('M780 670 H845')
s.rect(850,605,220,130)
s.text(960,646,['Hold / reroute'],25,True)
s.text(960,687,['Seek evidence','or revise'],23,step=28)
s.path('M960 605 V550 H790 V510',2,True)
s.path('M600 735 V855')
s.text(615,806,'permitted',22,anchor='start')
s.rect(420,860,360,120,'#d9d9d9')
s.text(600,906,'Bounded action',29,True)
s.text(600,950,'Within agreed limits',24)
s.rect(65,860,265,120)
s.text(197.5,901,['Essential work'],25,True)
s.text(197.5,943,'Continues separately',23)
s.path('M197.5 980 V1092 H415')
s.path('M600 980 V1040')
s.rect(420,1045,590,120)
s.text(715,1083,'Outcomes → review → change',27,True)
s.text(715,1121,['Model · procedure · allocation · permissions'],23)
s.text(55,1205,'Solid: proposed work and its effects. Dashed: challenge, revision and learning.',22,False,'start')
s.write(ROOT/'assets/22-chapter/correctable-partnership.svg')

CHROME='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
results=[]
for unit,name in [('20-chapter','change-boundary'),('21-chapter','handover-window'),('22-chapter','correctable-partnership')]:
    import xml.etree.ElementTree as ET
    svg=ROOT/'assets'/unit/(name+'.svg');root=ET.parse(svg).getroot()
    vb=root.attrib['viewBox'].split();w,h=int(float(vb[2])),int(float(vb[3]))
    html=ROOT/'checks'/(name+'.html');png=ROOT/'checks'/(name+'.png')
    html.write_text(f'<!doctype html><meta charset="utf-8"><style>html,body{{margin:0;padding:0;background:white}}img{{display:block;width:{w}px;height:{h}px}}</style><img src="../assets/{unit}/{name}.svg">')
    with tempfile.TemporaryDirectory(prefix='poma-merge-chrome-') as profile:
        cp=subprocess.run([CHROME,'--headless','--disable-gpu','--no-first-run','--no-default-browser-check','--allow-file-access-from-files','--user-data-dir='+profile,'--screenshot='+str(png),f'--window-size={w},{h}','--hide-scrollbars',html.as_uri()],capture_output=True,text=True,timeout=45)
    results.append(dict(figure=str(svg.relative_to(ROOT)),size=[w,h],exit_code=cp.returncode,png_exists=png.exists()))
    assert cp.returncode==0 and png.exists(),cp.stderr[-2000:]
(ROOT/'checks/figure-render.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps(results,indent=2))
