from pathlib import Path
import math,json,xml.etree.ElementTree as ET
from html import escape
R=Path(__file__).resolve().parents[1]; A=R/'assets'; checks={}
class SVG:
 def __init__(self,name,h,title,desc):
  self.name=name;self.h=h;self.e=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{h}" viewBox="0 0 1000 {h}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc><defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#333"/></marker></defs><rect width="1000" height="{h}" fill="white"/><g font-family="Arial, Helvetica, sans-serif" fill="#222">'];self.text(40,48,title,32,bold=True)
 def text(self,x,y,t,size=24,anchor='start',bold=False,fill='#222'):
  self.e.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{700 if bold else 400}" fill="{fill}">{escape(str(t))}</text>')
 def path(self,d,w=2,color='#333',dash='',arrow=False):
  self.e.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}"'+(f' stroke-dasharray="{dash}"' if dash else '')+(' marker-end="url(#arr)"' if arrow else '')+'/>')
 def line(self,x1,y1,x2,y2,**kw):self.path(f'M{x1} {y1} L{x2} {y2}',**kw)
 def rect(self,x,y,w,h,fill='#f2f2f2'):
  self.e.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="#555" stroke-width="1.5"/>')
 def dot(self,x,y,r=5):self.e.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="#222"/>')
 def curve(self,pts,**kw):self.path('M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in pts),**kw)
 def save(self):
  p=A/(self.name+'.svg');p.write_text('\n'.join(self.e)+ '</g></svg>\n');ET.parse(p)
# 1. Causal loops: two routes between stocks/rates; arrowheads end at boxes.
s=SVG('feedback-loops',610,'Two signs of feedback','Causal links, not material flows. Population and births reinforce. Room temperature reduces the gap below a setpoint; gap increases heating; heating raises temperature. Strength and delay can change stability.')
s.text(245,104,'REINFORCING',25,'middle',True);s.text(750,104,'BALANCING',25,'middle',True)
s.line(490,120,490,475,color='#ccc',w=1)
s.rect(45,242,180,70);s.text(135,285,'Population',24,'middle')
s.rect(270,242,180,70);s.text(360,285,'Births / time',24,'middle')
s.path('M135 242 V181 H360 V235',arrow=True);s.text(382,218,'+',30)
s.path('M360 312 V400 H135 V319',arrow=True);s.text(110,358,'+',30)
s.text(247,286,'R',30,'middle',True);s.text(245,464,'More parents, more births.',23,'middle')
s.rect(620,145,250,72);s.text(745,188,'Room temperature',23,'middle')
s.rect(540,335,225,84);s.text(652,368,'Gap below',23,'middle');s.text(652,398,'setpoint',23,'middle')
s.rect(800,340,160,70);s.text(880,383,'Heating',23,'middle')
s.path('M620 181 H562 V326',arrow=True);s.text(578,285,'−',30)
s.path('M765 378 H793',arrow=True);s.text(782,336,'+',28,'middle')
s.path('M880 340 V181 H878',arrow=True);s.text(904,280,'+',30)
s.text(748,281,'B',30,'middle',True);s.text(750,464,'A larger gap calls for more heat.',23,'middle')
s.text(40,530,'+  Change in the same direction     −  Change in the opposite direction',23)
s.text(40,566,'Other inputs held fixed. Loop signs alone do not guarantee stability.',23)
s.save()
# 2. Analytic logistic trajectory and its early exponential extrapolation.
s=SVG('logistic-growth',670,'Growth can lose speed while still growing','Analytic logistic population with fixed carrying capacity K, r=0.8 per time unit and N(0)=0.02 K. Inflection at K/2; plateau approaches K. Dashed exponential extrapolation has the same initial population and rate.')
X,Y,W,H=115,132,825,390
px=lambda t:X+W*t/12; py=lambda n:Y+H*(1.2-n)/1.2
for n,lab in [(0,'0'),(.5,'K / 2'),(1,'K')]:
 s.line(X,py(n),X+W,py(n),color='#aaa',w=1,dash='6 6' if n else '');s.text(X-15,py(n)+8,lab,23,'end')
s.line(X,Y,X,Y+H);s.line(X,Y+H,X+W,Y+H)
for t in [0,2,4,6,8,10,12]:s.text(px(t),555,t,23,'middle')
s.text(40,101,'Population N',23);s.text(525,596,'Time (model units)',24,'middle')
pts=[]
for j in range(1201):
 t=12*j/1200;n=.02*math.exp(.8*t)
 if n<=1.2:pts.append((px(t),py(n)))
s.curve(pts,w=2.4,color='#999',dash='8 6')
s.curve([(px(t),py(1/(1+49*math.exp(-.8*t)))) for t in [j*.01 for j in range(1201)]],w=4)
tstar=math.log(49)/.8;s.dot(px(tstar),py(.5));s.line(px(tstar),py(.5)+9,px(tstar),py(0),w=1,dash='3 5',color='#aaa')
s.text(132,166,'Early rate, extrapolated',23,fill='#666');s.line(362,174,px(4.8),py(.02*math.exp(.8*4.8)),color='#999',w=1)
s.text(610,344,'Inflection: N = K / 2',24);s.text(610,375,'growth stops accelerating',22);s.line(602,348,px(tstar)+10,py(.5),w=1)
s.text(675,174,'Carrying capacity K',23)
s.text(40,641,'Illustrative model: r = 0.8, N(0) = 0.02 K; carrying capacity stays fixed.',22)
s.save();checks['logistic']={'inflection_time':tstar,'N_at_inflection':1/(1+49*math.exp(-.8*tstar)),'r':.8,'N0_over_K':.02}
# 3. Numerically iterated logistic map, points quantized only for legibility/file size.
s=SVG('logistic-map',700,'A simple rule, many possible long-term rhythms','Bifurcation diagram of x next = r x (1-x), r from 2.5 to 4. A fixed point splits into periods 2, 4 and more, then chaotic bands with periodic windows, including period 3 near r=3.83. Deterministic numerical illustration, not observed population data.')
X,Y,W,H=100,178,840,370
px=lambda r:X+W*(r-2.5)/1.5;py=lambda x:Y+H*(1-x)
s.text(40,96,'xₙ₊₁ = r xₙ (1 − xₙ)',27);s.text(40,145,'Long-term x',23)
for x in [0,.25,.5,.75,1]:
 s.line(X,py(x),X+W,py(x),w=1,color='#e5e5e5');s.text(X-14,py(x)+7,f'{x:g}',22,'end')
points=set()
for j in range(1401):
 r=2.5+1.5*j/1400;x=.317
 for _ in range(2500):x=r*x*(1-x)
 for _ in range(160):
  x=r*x*(1-x);points.add((round(px(r),1),round(py(x),1)))
s.path(' '.join(f'M{x} {y}h.6' for x,y in sorted(points)),w=.8,color='#444')
s.line(X,Y,X,Y+H);s.line(X,Y+H,X+W,Y+H)
for r in [2.5,2.75,3,3.25,3.5,3.75,4]:s.text(px(r),580,f'{r:g}',22,'middle')
s.text(525,619,'Growth parameter r',24,'middle')
for r,lab in [(2.8,'Fixed point'),(3.18,'Period 2'),(3.5,'Period 4'),(3.83,'Period 3')]:
 s.text(px(r),133,lab,21,'middle');s.line(px(r),141,px(r),171,w=1,color='#666')
s.text(40,663,'2,500 transient steps discarded at each r; 160 subsequent values shown.',22)
s.save()
periods={}
for r in [3.2,3.5,3.83]:
 x=.317
 for _ in range(10000):x=r*x*(1-x)
 v=[]
 for _ in range(100):x=r*x*(1-x);v.append(round(x,9))
 periods[str(r)]=len(set(v))
assert list(periods.values())==[2,4,3];checks['logistic_map']={'observed_periods':periods,'parameter_samples':1401,'transient':2500,'retained_per_sample':160,'rendered_unique_points':len(points)}
# 4. Closed SIR, normalized population, RK4.
def sir(beta,gamma,T,dt):
 y=[.999,.001,0.];out=[(0.,*y)]
 def f(z):s,i,r=z;v=beta*s*i;return [-v,v-gamma*i,gamma*i]
 for j in range(round(T/dt)):
  a=f(y);b=f([y[k]+dt*a[k]/2 for k in range(3)]);c=f([y[k]+dt*b[k]/2 for k in range(3)]);d=f([y[k]+dt*c[k] for k in range(3)])
  y=[y[k]+dt*(a[k]+2*b[k]+2*c[k]+d[k])/6 for k in range(3)];out.append(((j+1)*dt,*y))
 return out
runs={'full':sir(.3,.1,160,.1),'below':sir(.09,.1,700,.1),'above':sir(.12,.1,700,.1)}
for k,v in runs.items():
 assert min(min(z[1:]) for z in v)>-1e-12
 assert max(abs(sum(z[1:])-1) for z in v)<1e-12
 beta=.3 if k=='full' else .09 if k=='below' else .12
 S0,I0=.999,.001; Sstar=.1/beta
 predicted=I0+S0-Sstar-Sstar*math.log(S0/Sstar) if Sstar<S0 else I0
 peak=max(z[2] for z in v);print(k,peak,predicted,abs(peak-predicted));assert abs(peak-predicted)<1e-5
 checks[k]={'R0':beta/.1,'initial_effective_R':beta/.1*.999,'peak_I':peak,'analytic_peak_I':predicted,'final_I':v[-1][2],'max_mass_error':max(abs(sum(z[1:])-1) for z in v)}
# Step-halving check at matched outputs.
finer=sir(.3,.1,160,.05);err=max(abs(runs['full'][j][k]-finer[2*j][k]) for j in range(len(runs['full'])) for k in [1,2,3]);assert err<1e-8;checks['sir_step_halving_error']=err
s=SVG('sir-threshold',780,'A threshold changes the direction of an outbreak','Closed SIR model with no new susceptible arrivals. Left: susceptible, infectious and removed fractions for R0=3. Right: infectious fractions near R0=1. Both eventually decline. The two panels use different vertical scales, explicitly labeled; gamma=0.1/day and initial infectious fraction=0.001.')
s.text(45,101,'A. The whole population',25,bold=True);s.text(555,101,'B. Close to the threshold',25,bold=True)
def axes(X,Y,W,H,tm,ym,yticks,xticks):
 px=lambda t:X+W*t/tm;py=lambda y:Y+H*(1-y/ym)
 for v,lab in yticks:
  s.line(X,py(v),X+W,py(v),w=1,color='#ddd');s.text(X-12,py(v)+7,lab,21,'end')
 s.line(X,Y,X,Y+H);s.line(X,Y+H,X+W,Y+H)
 for t in xticks:s.text(px(t),Y+H+31,t,21,'middle')
 return px,py
s.text(45,143,'People (% of population)',22);s.text(555,143,'Infectious people (%)',22)
px,py=axes(92,170,365,350,160,1,[(0,'0'),(.25,'25'),(.5,'50'),(.75,'75'),(1,'100')],[0,40,80,120,160])
for k,color,dash in [(1,'#888',''),(2,'#111',''),(3,'#555','8 6')]:s.curve([(px(z[0]),py(z[k])) for z in runs['full'][::4]],w=3.2,color=color,dash=dash)
px,py=axes(611,170,335,350,700,.02,[(0,'0'),(.005,'0.5'),(.01,'1.0'),(.015,'1.5'),(.02,'2.0')],[0,200,400,600])
for k,color,dash in [('above','#111',''),('below','#777','8 6')]:s.curve([(px(z[0]),py(z[2])) for z in runs[k][::10]],w=3.2,color=color,dash=dash)
s.text(275,586,'Time (days)',23,'middle');s.text(778,586,'Time (days)',23,'middle')
for y,txt,col,dash in [(625,'S: susceptible','#888',''),(658,'I: infectious','#111',''),(691,'R: removed','#555','8 6')]:
 s.line(50,y-8,100,y-8,w=3,color=col,dash=dash);s.text(114,y,txt,23)
for y,txt,col,dash in [(625,'R₀ = 1.2; initial Rₑ ≈ 1.199','#111',''),(658,'R₀ = 0.9; initial Rₑ ≈ 0.899','#777','8 6')]:
 s.line(544,y-8,586,y-8,w=3,color=col,dash=dash);s.text(598,y,txt,21)
s.text(50,738,'A: R₀ = 3.  Both panels: I(0) = 0.1%, R(0) = 0, γ = 0.1/day.',22)
s.text(548,698,'Different scales; both outbreaks fade.',21)
s.save();(R/'figure-numerics.json').write_text(json.dumps(checks,indent=2)+'\n')
print('Four SVGs generated; analytic and numerical checks passed.')
