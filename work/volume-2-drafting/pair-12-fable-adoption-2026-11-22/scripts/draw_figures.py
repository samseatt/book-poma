from pathlib import Path
from math import sqrt
from html import escape
import json, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
class SVG:
 def __init__(self,w,h,title,desc):
  self.w,self.h=w,h
  self.s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">',f'<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>', '''<defs><marker id="arrow" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0L9 4.5L0 9Z" fill="#222"/></marker></defs><style>text{font-family:Arial,Helvetica,sans-serif;fill:#171717;font-size:24px} .head{font-size:29px;font-weight:700}.sub{font-size:25px;font-weight:700}.small{font-size:21px}.eq{font-family:Georgia,'Times New Roman',serif;font-size:27px}.muted{fill:#555}</style>''',f'<rect width="{w}" height="{h}" fill="white"/>']
 def text(self,x,y,s,cls='',anchor='start'):
  self.s.append(f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}">{escape(s)}</text>')
 def lines(self,x,y,ls,cls='',gap=31,anchor='start'):
  for i,s in enumerate(ls):self.text(x,y+i*gap,s,cls,anchor)
 def path(self,d,stroke='#222',sw=2.5,fill='none',dash=None,arrow=False):
  self.s.append(f'<path d="{d}" stroke="{stroke}" stroke-width="{sw}" fill="{fill}"'+(f' stroke-dasharray="{dash}"' if dash else '')+(' marker-end="url(#arrow)"' if arrow else '')+'/>')
 def line(self,x1,y1,x2,y2,**kw):self.path(f'M{x1},{y1} L{x2},{y2}',**kw)
 def circle(self,x,y,r,fill='white',sw=2.5):self.s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="#222" stroke-width="{sw}"/>')
 def rect(self,x,y,w,h,fill='#f4f4f4',stroke='#aaa'):
  self.s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
 def save(self,p):
  p=ROOT/p;p.parent.mkdir(parents=True,exist_ok=True);t='\n'.join(self.s+['</svg>'])+'\n';ET.fromstring(t);p.write_text(t)

def plot(s,f,xlo,xhi,X,Y,sx,sy,**kw):
 pts=[(X+sx*x,Y-sy*f(x)) for x in [xlo+(xhi-xlo)*i/220 for i in range(221)]]
 s.path('M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in pts),**kw)

s=SVG(1000,800,'Two routes to collective change','Panel A: a zero-field Landau free-energy model has one stable minimum above the critical temperature and two below it. Panel B: a spherical nucleus in a metastable phase must cross a surface-energy barrier. These illustrate different mechanisms, not measurements of a society.')
s.text(40,47,'Two routes to collective change','head')
s.text(40,92,'A  Symmetry breaking','sub');s.text(535,92,'B  Nucleation','sub')
s.lines(40,127,['The central minimum loses stability.'],'small')
s.lines(535,127,['A new phase must cross a barrier.'],'small')
# Landau reduced free energy f=m^4+a m^2, a=+1 and -1.
X,Y,sx,sy=272,400,155,135
s.line(65,Y,474,Y,sw=1.8,arrow=True);s.line(X,486,X,177,sw=1.8,arrow=True)
s.text(444,437,'m','eq');s.text(286,224,'f','eq')
plot(s,lambda m:m**4+m*m,-.9,.9,X,Y,sx,sy,sw=3,dash='9 7',stroke='#666')
plot(s,lambda m:m**4-m*m,-1.3,1.3,X,Y,sx,sy,sw=4.5)
for m in [-1/sqrt(2),1/sqrt(2)]:s.circle(X+sx*m,Y+sy/4,5,'#222',1)
s.circle(X,Y,5,'white',2)
s.line(45,164,91,164,sw=3,dash='9 7',stroke='#666');s.text(101,171,'T > T꜀','small')
s.line(257,164,303,164,sw=4);s.text(313,171,'T < T꜀','small')
s.lines(62,515,['Zero applied field; a continuous transition.'],'small')
s.text(62,553,'f(m) = m⁴ + a m²','eq');s.text(62,587,'Dashed: a = +1.  Solid: a = −1.','small')
# Nucleation reduced coordinates y=3x^2-2x^3.
X,Y,sx,sy=568,423,225,188
s.line(X-12,Y,945,Y,sw=1.8,arrow=True);s.line(X,489,X,184,sw=1.8,arrow=True)
s.text(580,187,'ΔG / ΔG*','eq');s.text(650,463,'r / r*','eq')
plot(s,lambda x:3*x*x-2*x**3,0,1.55,X,Y,sx,sy,sw=4.5)
s.line(X+sx,Y,X+sx,Y-sy,sw=1.5,dash='5 5',stroke='#777')
s.circle(X+sx,Y-sy,5,'#222',1);s.text(X+sx,Y+31,'1','small','middle')
s.text(807,228,'barrier','small')
s.line(746,336,643,371,sw=2.2,arrow=True);s.text(642,292,'shrinks','small')
s.line(861,316,910,371,sw=2.2,arrow=True);s.text(870,278,'grows','small')
s.lines(545,515,['A metastable phase; a critical seed size.'],'small')
s.text(545,553,'ΔG(r) = 4πγr² − 4πgr³/3','eq')
s.text(545,587,'r* = 2γ/g','eq')
s.line(40,620,960,620,stroke='#aaa',sw=1.5)
s.lines(40,656,['A: m is the order parameter; f is a scaled free energy.',
 'B: γ is the interface cost; g > 0 is the bulk free-energy gain per volume.',
 'The curves explain two mechanisms. They are not interchangeable,',
 'and a social analogy still needs its own variables and evidence.'],'small',gap=33)
s.save(Path('assets/12-chapter/phase-and-nucleation.svg'))

s=SVG(1000,950,'Same reunion, different elapsed times','A flat spacetime diagram with space and ct in the same scale. The home twin ages ten years. A traveler moving at 0.6c for each five-year leg in the home frame ages eight years in total. An idealized brief turnaround changes direction. Dashed lines bound the light cone at departure.')
s.text(40,46,'Same reunion, different elapsed times','head')
s.text(40,85,'Flat spacetime; equal scales on the two axes.','small')
# c=1, one graphical unit=46px, x=light-years, t=years.
ox,oy,k=465,636,46
# cone clipped by page region: future to t=10, past t=-2.8
s.path(f'M{ox},{oy} L{ox-460},{oy-460} L{ox+460},{oy-460}Z',stroke='none',fill='#f0f0f0',sw=0)
s.path(f'M{ox},{oy} L{ox-129},{oy+129} L{ox+129},{oy+129}Z',stroke='none',fill='#f0f0f0',sw=0)
for sign in [-1,1]:s.line(ox-129*sign,oy+129,ox+460*sign,oy-460,sw=2,dash='8 7',stroke='#888')
s.line(45,oy,955,oy,sw=1.8,arrow=True);s.line(ox,772,ox,125,sw=1.8,arrow=True)
s.text(478,136,'ct','eq');s.text(882,671,'x (light-years)','small','middle')
s.text(49,615,'elsewhere','small');s.text(783,614,'elsewhere','small')
s.text(180,300,'future','small');s.text(465,750,'past','small','middle')
# Worldlines
s.line(ox,oy,ox,oy-10*k,sw=5)
s.path(f'M{ox},{oy} L{ox+3*k},{oy-5*k} L{ox},{oy-10*k}',sw=5)
for x,t in [(0,0),(3,5),(0,10)]:s.circle(ox+x*k,oy-t*k,6,'white',2.5)
s.text(438,625,'D: depart','small','end');s.text(478,166,'R: reunite','small')
s.rect(615,371,332,69,fill='white',stroke='none');s.lines(620,397,['Turn around','5 years on home clock'],'small',29)
s.line(614,400,606,405,sw=1.5)
s.lines(425,409,['Home clock','10 years'],'',31,'end')
s.lines(656,508,['Traveler’s clock','8 years'],'',31)
s.line(642,508,568,474,sw=1.5)
s.text(625,254,'v = −0.6c','small');s.line(610,260,540,286,sw=1.4)
s.text(604,589,'v = +0.6c','small')
s.text(70,478,'light: |x| = ct','small');s.line(235,485,310,481,sw=1.2,stroke='#888')
s.text(40,814,'τ = ∫ √(1 − v²/c²) dt','eq')
s.text(525,814,'Traveler: 10√(1 − 0.6²) = 8 years','eq')
s.lines(40,859,['Both paths join the same events; their proper times differ.',
 'The turn is idealized as brief. The straight inertial path has the greatest',
 'proper time between these events in flat spacetime.'],'small',gap=30)
s.save(Path('assets/12-interlude/proper-time-paths.svg'))

s=SVG(1000,820,'Gravity, clock rates, and a falling ball','In a weak static field near Earth, identical clocks held at different heights accumulate different proper times. The higher clock runs faster. A slowly moving freely falling ball accelerates downward in these laboratory coordinates. The clock-rate gradient and Newtonian gravitational acceleration are two features of the same weak-field metric, not a claim that a clock pulls the ball.')
s.text(40,47,'Gravity, clock rates, and a falling ball','head')
s.text(40,87,'Weak, static field near Earth; clocks held at fixed heights.','small')
s.line(68,578,943,578,sw=5);s.text(725,610,'floor','small')
s.line(151,270,414,270,sw=4);s.text(301,301,'shelf','small')
def clock(cx,cy,hx,hy):
 s.circle(cx,cy,61,fill='white',sw=3)
 for dx,dy in [(0,-48),(48,0),(0,48),(-48,0)]:s.line(cx+dx*.85,cy+dy*.85,cx+dx,cy+dy,sw=2)
 s.line(cx,cy,cx,cy-34,sw=3);s.line(cx,cy,cx+hx,cy+hy,sw=3.5);s.circle(cx,cy,3,'#222',1)
clock(227,204,37,-4);clock(227,512,36,9)
s.text(316,185,'Higher clock','sub');s.lines(316,221,['Runs slightly faster.'],'small')
s.text(316,484,'Lower clock','sub');s.lines(316,520,['Reference rate.'],'small')
s.line(99,204,99,512,sw=2);s.line(88,204,111,204,sw=2);s.line(88,512,111,512,sw=2)
s.text(70,367,'Δh','eq','middle')
s.lines(651,151,['A ball released with','horizontal velocity'],'small',29)
# x=640+190t, y=230+280t^2, 0<=t<=1
pts=[(642+194*t/100,224+280*(t/100)**2) for t in range(101)]
s.path('M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in pts),sw=4,arrow=True)
for t in [0,.32,.64]:s.circle(642+194*t,224+280*t*t,8,'#666',1.5)
s.lines(586,405,['Falling toward','slower time.'],'small',29)
s.line(882,268,882,341,sw=2,arrow=True);s.text(904,310,'g','eq')
s.text(40,667,'(Δτhigher − Δτlower) / Δτlower ≈ gΔh/c²','eq')
s.lines(40,713,['At a height difference of 1 m: about 9.4 picoseconds more per day.',
 'Dial differences are exaggerated. This relation is the weak-field limit;',
 'general gravity involves the full spacetime geometry.'],'small',gap=31)
s.save(Path('assets/12-interlude/gravity-and-clocks.svg'))

s=SVG(1000,840,'At the horizon, the future points inward','Local radial light cones for a nonrotating, uncharged black hole in ingoing Painlevé–Gullstrand coordinates. At radius 2rs one future light direction points outward. At rs the outgoing direction stays on the horizon. At 0.6rs both future radial light directions have decreasing radius. The drawing shows local tangent cones, not extended light trajectories; local observers still measure light at c.')
s.text(40,47,'At the horizon, the future points inward','head')
s.text(40,87,'A nonrotating, uncharged black hole; radial directions only.','small')
s.rect(48,180,422,390,fill='#f1f1f1',stroke='none')
s.text(58,157,'INSIDE','sub');s.text(785,157,'OUTSIDE','sub')
# horizontal coordinate scale, cones defined by dr/d(ct_pg)=-sqrt(rs/r)+/-1
origin,scale=110,360
hx=origin+scale
s.line(hx,175,hx,590,sw=2.5,dash='8 6')
s.text(hx+14,207,'horizon: r = rₛ','small')
s.line(48,573,944,573,sw=1.8,arrow=True);s.text(795,607,'radius r →','small')
s.line(68,544,68,230,sw=1.8,arrow=True);s.lines(82,247,['time','ctPG'],'small',28)
cy=439;dt=78
for rho in [.6,1.,2.]:
 x=origin+scale*rho;w=sqrt(1/rho);xl=x+(-w-1)*dt;xr=x+(-w+1)*dt
 s.path(f'M{x},{cy} L{xl},{cy-dt} L{xr},{cy-dt}Z',stroke='none',fill='#ccc',sw=0)
 s.line(x,cy,xl,cy-dt,sw=3,arrow=True);s.line(x,cy,xr,cy-dt,sw=3,arrow=True)
 # A timelike direction halfway between the two null directions.
 s.line(x,cy,x-w*dt*.65,cy-dt*.65,sw=2,arrow=True)
 s.circle(x,cy,5,'#222',1)
 s.rect(x-37,459,74,28,fill='white',stroke='none');s.text(x,480,f'{rho:g} rₛ','small','middle')
s.lines(145,287,['Both future light directions','lead to smaller radius.'],'small',29)
s.lines(490,287,['Outgoing light','stays on the horizon.'],'small',29)
s.lines(773,287,['Outward is','still possible.'],'small',29)
s.text(40,657,'dr / d(ctPG) = −√(rₛ/r) ± 1','eq')
s.lines(40,704,['Ingoing Painlevé–Gullstrand coordinates; shaded wedges are local futures.',
 'The tilt depends on coordinates. The causal restriction does not:',
 'inside this horizon, no future-directed path can increase r.',
 'These are tangent cones, not full light paths. Light is locally measured at c.'],'small',gap=30)
s.save(Path('assets/12-interlude/horizon-light-cones.svg'))

checks={
 'twin_home_years':10,
 'twin_traveler_years':10*sqrt(1-.6**2),
 'height_1m_gain_ps_per_day':9.80665/299792458**2*86400*1e12,
 'nucleation_scaled_barrier_at_one':3-2,
 'nucleation_derivative_at_one':6-6,
 'horizon_null_slopes':{str(r):[-sqrt(1/r)-1,-sqrt(1/r)+1] for r in [.6,1,2]},
 'landau_minima_lowT':[-1/sqrt(2),1/sqrt(2)]}
assert checks['twin_traveler_years']==8
assert checks['horizon_null_slopes']['0.6'][1]<0
assert checks['horizon_null_slopes']['1'][1]==0
assert checks['horizon_null_slopes']['2'][1]>0
(ROOT/'figure-math-checks.json').write_text(json.dumps(checks,indent=2)+'\n')
print('Wrote four SVGs and numerical checks.')
