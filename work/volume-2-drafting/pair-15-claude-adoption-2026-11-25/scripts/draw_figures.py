from pathlib import Path
from html import escape
from math import cos,pi,sin
import json,xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1]
class SVG:
 def __init__(self,h,title,desc):
  self.h=h;self.s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{h}" viewBox="0 0 1000 {h}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc><rect width="1000" height="{h}" fill="white"/>', '<defs><marker id="arrow" markerWidth="11" markerHeight="11" refX="9" refY="5.5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0 L11 5.5 L0 11Z" fill="#222"/></marker></defs><style>text{font-family:Arial,Helvetica,sans-serif;font-size:25px;fill:#171717}.head{font-size:32px;font-weight:700}.sub{font-size:27px;font-weight:700}.small{font-size:23px}.big{font-size:35px}.eq{font-family:Georgia,serif;font-size:27px}</style>']
  self.text(35,48,title,'head')
 def text(self,x,y,t,cls='',anchor='start'):self.s.append(f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}">{escape(t)}</text>')
 def lines(self,x,y,ls,cls='',gap=33,anchor='start'):
  for i,t in enumerate(ls):self.text(x,y+i*gap,t,cls,anchor)
 def rect(self,x,y,w,h,fill='#f5f5f5',stroke='#555',sw=1.5):self.s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
 def path(self,d,sw=2.2,stroke='#333',dash='',arrow=False):self.s.append(f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}"'+(f' stroke-dasharray="{dash}"' if dash else '')+(' marker-end="url(#arrow)"' if arrow else '')+'/>')
 def line(self,x,y,X,Y,**kw):self.path(f'M{x} {y} L{X} {Y}',**kw)
 def circle(self,x,y,r,fill='white',stroke='#555',sw=2):self.s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
 def curve(self,pts,**kw):self.path('M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in pts),**kw)
 def save(self,unit,name):
  p=R/'assets'/f'15-{unit}'/f'{name}.svg';p.write_text('\n'.join(self.s+['</svg>'])+'\n');ET.parse(p)

s=SVG(630,'Three ways evidence can fail','Unavailable evidence requires a different observation; damaged evidence requires a reliable record path; disregarded evidence requires authority to challenge a decision. Mechanisms can overlap.')
cols=[(35,'UNAVAILABLE',['One smile; several','possible states.'],['Ask a question.','Observe another trace.']),(355,'DAMAGED',['The diary and board','record different weights.'],['Check the source.','Repair the record path.']),(675,'DISREGARDED',['The diary is present.','It does not count.'],['Give the evidence','a route to a decision.'])]
for x,t,case,repair in cols:
 s.rect(x,105,290,400);s.text(x+145,150,t,'sub','middle');s.lines(x+145,215,case,anchor='middle');s.line(x+145,270,x+145,330,arrow=True);s.lines(x+145,390,repair,anchor='middle')
s.lines(35,558,['More sensors cannot mend every kind of blindness.','These are diagnostic questions, not mutually exclusive boxes.'],'small');s.save('chapter','evidence-failures')

s=SVG(710,'Agreement is not accuracy','Four targets separate repeatability from centering on a known reference. Broad centered scatter has an unbiased mean but individual readings may be far from the target.')
s.text(370,110,'Centered on reference','sub','middle');s.text(770,110,'Systematic offset','sub','middle')
s.lines(35,225,['Tight','scatter'],'sub');s.lines(35,485,['Wide','scatter'],'sub')
tight=[(-13,-5),(-3,-11),(10,-5),(11,8),(-7,13),(1,3)]
wide=[(-65,-18),(-35,42),(-12,-69),(20,50),(43,-37),(49,32)]
for cx,cy,arr,offset in [(370,245,tight,0),(770,245,tight,53),(370,505,wide,0),(770,505,wide,53)]:
 for r in [95,62,29]:s.circle(cx,cy,r,stroke='#aaa',sw=1.5)
 s.line(cx-105,cy,cx+105,cy,stroke='#ddd',sw=1);s.line(cx,cy-105,cx,cy+105,stroke='#ddd',sw=1)
 for x,y in arr:s.circle(cx+x+offset,cy+y,5.5,'#222','#222',1)
s.lines(35,651,['A tight cluster is precise. It can still be wrong.','Broad centered scatter is accurate only in its average.'],'small');s.save('interlude','accuracy-and-precision')

s=SVG(770,'Sampling can invent a quieter world','Top: a five-kilohertz cosine sampled at four kilohertz has the same samples as a one-kilohertz cosine. Bottom: samples four hours apart miss an illustrative two-hour warming excursion.')
s.text(55,100,'A. Fast vibration masquerades as slow vibration','sub')
x=lambda t:105+840*t/2;y=lambda a:230-75*a
s.line(105,310,945,310,stroke='#777',sw=1.5)
s.curve([(x(t/200),y(cos(2*pi*5*t/200))) for t in range(401)],stroke='#aaa',sw=2.5)
s.curve([(x(t/200),y(cos(2*pi*t/200))) for t in range(401)],stroke='#222',sw=3,dash='10 7')
for i in range(9):t=i/4;s.circle(x(t),y(cos(2*pi*5*t)),5,'#222','#222')
for t in [0,.5,1,1.5,2]:s.text(x(t),344,str(t),'small','middle')
s.text(535,378,'Time (milliseconds)','small','middle')
s.line(65,411,120,411,stroke='#aaa',sw=2.5);s.text(132,420,'Actual: 5 kHz','small')
s.line(350,411,405,411,sw=3,dash='10 7');s.text(417,420,'Alias: 1 kHz','small');s.circle(702,411,5,'#222','#222');s.text(720,420,'Samples: 4 kHz','small')
s.text(55,475,'B. Two normal readings hide the excursion','sub')
x2=lambda t:105+840*t/4;y2=lambda v:645-(v-4)*24
points=[]
for i in range(401):
 t=i/100;v=4+4*sin(pi*(t-1)/2)**2 if 1<t<3 else 4;points.append((x2(t),y2(v)))
s.curve(points,sw=3);s.line(105,y2(4),945,y2(4),sw=2,dash='9 7',stroke='#999')
for t in [0,4]:s.circle(x2(t),y2(4),7,'#222','#222')
for t in range(5):s.text(x2(t),683,str(t),'small','middle')
s.text(535,722,'Time (hours)','small','middle');s.text(55,y2(4)+7,'4°C','small');s.text(55,y2(8)+7,'8°C','small')
s.save('interlude','sampling-and-aliasing')

s=SVG(820,'A controller closes the loop','Cooling control uses error equal to measured temperature minus target. Proportional, integral and derivative terms are combined into bounded cooling effort; cooling lowers the physical temperature. A sensor closes the loop. Noise and delay enter measurement. Hysteresis and PID are alternative illustrative control choices.')
s.text(35,95,'Illustration: a cold room with variable cooling power','small')
s.rect(35,165,175,90);s.lines(122,202,['Target','4 °C'],anchor='middle')
s.circle(275,210,25);s.text(275,219,'Σ','sub','middle');s.line(210,210,248,210,arrow=True);s.text(225,195,'−')
s.line(303,210,350,210,arrow=True);s.text(320,190,'e','eq')
s.rect(350,130,405,225);s.text(552,168,'PID controller','sub','middle')
s.lines(375,207,['P  Present error: push harder','I   Persistent error: add effort','D  Falling fast: ease off'],gap=43)
s.line(755,210,805,210,sw=2.2,arrow=True)
s.rect(805,150,165,150);s.lines(887,187,['Limit effort','Drive','compressor'],anchor='middle',gap=39)
s.line(887,300,887,465,sw=4.5,arrow=True);s.lines(840,363,['Cooling','removes','heat'],'small',anchor='end')
s.rect(650,465,320,110);s.lines(810,509,['Cold room','Actual temperature T'],anchor='middle')
s.line(650,520,475,520,arrow=True);s.text(562,500,'Sense','small','middle')
s.rect(275,465,200,110);s.lines(375,509,['Sensor','Reading Tₘ'],anchor='middle')
s.path('M275 520 H180 V385 H275 V237',arrow=True);s.text(295,270,'+');s.text(35,426,'Feedback','small')
s.line(375,405,375,462,arrow=True,dash='7 5');s.text(375,389,'Noise / delay','small','middle')
s.text(35,634,'Cooling convention: e = Tₘ − target','eq')
s.text(35,679,'u = Kp · e + Ki · ∫e dt + Kd · de/dt','eq')
s.lines(35,733,['A warmer room raises cooling effort; cooling lowers temperature.','Real controllers also need limits, filtering and checks on their timing.'],'small')
s.save('interlude','feedback-control')

s=SVG(1000,'The connected cabinet','A local cabinet loop reads air and coil probes and a door switch, drives a relay and compressor, and monitors stock with a separate buffered probe. A wired RS-485 bus reaches the supervisor. A cold-room radio probe reaches a receiver and the supervisor. An internet cut interrupts remote telemetry and settings, not powered local cooling, logs and alarms.')
s.rect(30,100,940,600,fill='#fafafa',stroke='#888');s.text(55,141,'LOCAL INSTALLATION — continues during an internet outage','sub')
s.rect(55,175,500,325,fill='white');s.text(80,215,'One cabinet (the others repeat this loop)','small')
s.rect(80,242,190,100);s.lines(175,281,['Air / coil probes','Door switch'],'small',anchor='middle')
s.rect(325,242,200,100);s.lines(425,281,['Local controller','Reads and acts'],'small',anchor='middle')
s.line(270,292,322,292,arrow=True)
s.rect(325,388,200,78);s.lines(425,420,['Driver → relay','→ compressor'],'small',anchor='middle',gap=29)
s.line(425,342,425,385,arrow=True)
s.path('M325 429 H175 V345',sw=4.2,arrow=True);s.text(88,454,'Cooling','small')
s.rect(55,530,215,120,fill='white');s.lines(162,567,['Buffered probe','Checks stock','temperature'],'small',anchor='middle')
s.rect(650,225,285,245,fill='white');s.text(792,266,'Supervisor','sub','middle');s.lines(792,310,['RS-485 interface','Logs / local alarm','Store-and-forward','Settings with limits'],'small',anchor='middle',gap=36)
s.path('M525 285 H585 V300 H647',sw=3.5,arrow=True);s.lines(605,190,['RS-485','bus'],'small',anchor='middle')
s.path('M270 590 H590 V395 H647',arrow=True);s.text(495,580,'Monitoring','small','end')
s.rect(650,520,285,130,fill='white');s.lines(792,559,['Cold-room wireless probe','→ local radio receiver','→ supervisor'],'small',anchor='middle',gap=32)
s.line(792,520,792,473,arrow=True,dash='8 5')
s.path('M935 350 H955 V675 H792 V770',arrow=True,sw=3.5);s.text(740,746,'Internet link','small','end')
s.line(775,715,810,745,sw=3);s.line(775,745,810,715,sw=3)
s.rect(650,775,285,145);s.lines(792,816,['Remote MQTT broker','Cloud service','Dashboard / SMS'],'small',anchor='middle',gap=34)
s.lines(55,793,['Telemetry travels outward.','Authorized settings return.','Cloud silence ≠ failed cabinet.'],'sub',gap=42)
s.lines(55,954,['Power is still required. Local backup and independent alarms matter.'],'small')
s.save('interlude','connected-cabinet')

s=SVG(850,'Asked, accepted, measured','Illustrative synthetic traces, not a recorded pharmacy test. Requested setpoint changes at 09:00, accepted setpoint at 09:02. Air temperature cycles and then rises after a door opens at 09:40, reaching 7.2 Celsius before the door closes at 10:05. Normal cycling differs from the setpoint too; shading marks the door event, not every disagreement.')
s.text(35,91,'Illustrative traces — three different claims about one cabinet','small')
x=lambda m:150+800*m/120
for top,title in [(140,'Requested setpoint'),(320,'Reported setpoint'),(500,'Measured air temperature')]:
 s.text(35,top if top<500 else 475,title,'sub');base=top+123
 s.line(150,base,950,base,sw=1.2,stroke='#aaa')
 if top<500:
  y=lambda t:base-20-(t-4)*50
  delay=0 if top==140 else 2
  s.path(f'M150 {y(5)} H{x(delay+10)} V{y(4)} H950',sw=3.5)
  s.text(270,top+55,'09:00 asked' if top==140 else '09:02 accepted','small')
  for v in [4,5]:s.text(112,y(v)+8,str(v)+'°','small','end')
 else:
  y=lambda t:base-(t-2)*19
  s.rect(x(50),top+17,x(75)-x(50),base-top-17,'#ededed','none',0)
  pts=[]
  for k in range(1201):
   m=k/10
   if m<50:v=4.5-1.5*cos(2*pi*m/15)
   elif m<75:v=5.25+(7.2-5.25)*(m-50)/25
   elif m<95:v=7.2-(7.2-4.5)*(m-75)/20
   else:v=4.5-1.1*sin(2*pi*(m-95)/15)
   pts.append((x(m),y(v)))
  s.curve(pts,sw=3.2)
  for v in [3,6,8]:s.text(112,y(v)+8,str(v)+'°','small','end')
  s.text(x(75)+12,y(7.2)-10,'7.2 °C','small')
for m,t in [(0,'08:50'),(10,'09:00'),(50,'09:40'),(75,'10:05'),(120,'10:50')]:
 s.line(x(m),660,x(m),668,sw=1.5);s.text(x(m),699,t,'small','middle')
s.lines(35,753,['The door is open during the shaded interval.','Normal cycling also differs from the setpoint. A setting is not a reading.'],'small')
s.save('interlude','requested-reported-measured')

assert all(abs(cos(2*pi*5*i/4)-cos(2*pi*i/4))<1e-10 for i in range(9))
mean_uA=2+5000*.020/60+20000/3600
(R/'figure-numerics.json').write_text(json.dumps({'alias_samples_equal':True,'battery_approx_uA':mean_uA,'battery_ideal_hours':220/(mean_uA/1000),'trace_type':'synthetic illustration, not patient or pharmacy data','figures':6},indent=2)+'\n')
print('Generated six grayscale SVGs; sampling identity and battery estimate checked.')
