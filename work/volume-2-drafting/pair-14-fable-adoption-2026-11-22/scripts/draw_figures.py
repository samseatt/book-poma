from pathlib import Path
from math import sin,cos,pi,sqrt,exp
from html import escape
import random,bisect,json,xml.etree.ElementTree as ET,itertools
R=Path(__file__).resolve().parents[1]
for d in ['assets/14-chapter','assets/14-interlude','previews']:(R/d).mkdir(parents=True,exist_ok=True)
class SVG:
 def __init__(self,w,h,title,desc):
  self.s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">',f'<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>',f'<rect width="{w}" height="{h}" fill="white"/>','''<defs><marker id="arrow" markerWidth="12" markerHeight="12" refX="10" refY="6" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0L12 6L0 12Z" fill="#222"/></marker></defs><style>text{font-family:Arial,Helvetica,sans-serif;fill:#171717;font-size:25px}.head{font-size:31px;font-weight:700}.sub{font-size:27px;font-weight:700}.small{font-size:23px}.eq{font-family:Georgia,'Times New Roman',serif;font-size:29px}.node{font-size:31px;font-weight:700}</style>''']
 def text(self,x,y,t,cls='',anchor='start'):self.s.append(f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}">{escape(t)}</text>')
 def lines(self,x,y,ls,cls='',gap=32,anchor='start'):
  for j,t in enumerate(ls):self.text(x,y+j*gap,t,cls,anchor)
 def path(self,d,sw=2.3,stroke='#222',dash=None,fill='none',arrow=False):self.s.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"'+(f' stroke-dasharray="{dash}"' if dash else '')+(' marker-end="url(#arrow)"' if arrow else '')+'/>')
 def line(self,a,b,c,d,**kw):self.path(f'M{a},{b}L{c},{d}',**kw)
 def rect(self,x,y,w,h,fill='#f5f5f5',stroke='#999'):self.s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
 def circle(self,x,y,r,fill='#222',stroke='#222'):self.s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
 def save(self,path):
  t='\n'.join(self.s+['</svg>'])+'\n';ET.fromstring(t);(R/path).write_text(t)
def points(v):return 'M'+'L'.join(f'{x:.3f},{y:.3f}' for x,y in v)

# Causal roles: edges specify a model, not an empirical finding.
s=SVG(1000,1050,'Three hidden relations','A common cause points to X and Y; a mediator lies between X and Y; a selection variable is caused by both X and Y. Conditioning on these different positions has different consequences. The three graphs are teaching models, not fitted models of Berkeley admissions or Wald’s aircraft.')
s.text(40,50,'Three hidden relations','head');s.text(40,91,'The same association can come from different causal arrangements.','small')
for y,title in [(145,'A  A shared cause'),(435,'B  An intermediate step'),(725,'C  Selection on a common effect')]:s.text(40,y,title,'sub')
def n(x,y,t,selected=False):
 s.circle(x,y,30,'white');s.text(x,y+10,t,'node','middle')
 if selected:s.rect(x-39,y-39,78,78,fill='none',stroke='#222')
n(220,215,'U');n(110,315,'X');n(330,315,'Y')
s.line(197,236,133,293,arrow=True);s.line(243,236,307,293,arrow=True)
s.lines(440,218,['U helps produce both X and Y.','Accounting for U can remove','their shared-cause association.'],'',gap=35)
n(90,535,'X');n(220,535,'M');n(350,535,'Y')
s.line(122,535,187,535,arrow=True);s.line(252,535,317,535,arrow=True)
s.lines(440,490,['X acts through M to reach Y.','Holding M fixed blocks that route;','it changes the effect being asked about.'],'',gap=35)
n(110,805,'X');n(330,805,'Y');n(220,905,'S',True)
s.line(134,827,190,878,arrow=True);s.line(306,827,250,878,arrow=True)
s.lines(440,800,['X and Y both help determine S.','Selecting on S can create an','association absent in the full sample.'],'',gap=35)
s.line(40,982,960,982,stroke='#bbb',sw=1.2)
s.text(40,1020,'Arrows are causal assumptions. A box means “conditioned on / selected.”','small')
s.save('assets/14-chapter/three-hidden-relations.svg')

# The example uses Gaussian transmitting apertures in a coherent far-field approximation.
# Coherent density ∝ exp(-u²/2) [1 + cos(8u)]. Incoherent/single density ∝ exp(-u²/2).
grid=[-3.2+6.4*j/4000 for j in range(4001)]
raw=[exp(-u*u/2)*(1+cos(8*u)) for u in grid];total=sum(raw);cdf=[];a=0
for z in raw:a+=z/total;cdf.append(a)
rng=random.Random(140022);samples=[grid[bisect.bisect_left(cdf,rng.random())] for _ in range(1500)]
s=SVG(1000,1020,'From individual detections to interference','A schematic electron source sends one electron at a time through two slits. Simulated dots accumulate at a screen, with fringes generated from a Gaussian-aperture far-field model. Below, normalized curves show coherent two-slit interference versus the noninterfering envelope; one Gaussian slit has that envelope as well. These are illustrative calculations, not measurements.')
s.text(40,50,'From individual detections to interference','head');s.text(40,91,'One electron at a time • two coherent paths • one dot per detection','small')
s.circle(105,285,32,'#eee');s.text(105,294,'e⁻','eq','middle')
s.text(105,160,'Source','sub','middle');s.text(390,160,'Two slits','sub','middle');s.text(790,160,'Screen','sub','middle')
for y,h in [(185,52),(251,70),(335,80)]:s.rect(380,y,20,h,'#333','#333')
for sy in [244,328]:s.path(f'M140 285L380 {sy}L722 285',sw=2.2,dash='6 5')
s.text(246,215,'ψL','eq');s.text(246,365,'ψR','eq')
s.rect(720,185,140,230,'#fafafa','#777')
for u in samples:
 y=300+u*34;x=rng.uniform(726,854);s.circle(x,y,1.25,'#333',stroke='none')
s.line(882,190,882,408,arrow=True,sw=1.6);s.text(902,303,'y','eq')
s.lines(455,365,['Amplitudes add.','Counts accumulate.'],'small',gap=31)
s.text(40,470,'Accumulated pattern, unfolded along the screen coordinate y','sub')
x0,y0,w,h=85,778,820,230
X=lambda u:x0+w*(u+3.2)/6.4
Y=lambda v:y0-h*v/2.05
s.line(x0,y0,x0+w+10,y0,arrow=True,sw=1.6);s.line(x0,y0,x0,y0-h-10,arrow=True,sw=1.6)
s.text(x0,516,'Relative density','small')
# Both profiles normalized over the plotted window, then divided by a common scale.
du=grid[1]-grid[0];norm=sum(raw)*du;env=[exp(-u*u/2) for u in grid];enorm=sum(env)*du
scale=1/enorm
s.path(points([(X(u),Y(z/norm/scale)) for u,z in zip(grid,raw)]),sw=3.7)
s.path(points([(X(u),Y(z/enorm/scale)) for u,z in zip(grid,env)]),sw=2.5,stroke='#777',dash='8 6')
for u,l in [(-3,'−3'),(0,'0'),(3,'3')]:s.line(X(u),y0,X(u),y0+7,sw=1.5);s.text(X(u),y0+35,l,'small','middle')
s.text(900,842,'y (relative units)','small','end')
s.line(70,863,145,863,sw=3.7);s.text(165,871,'Two slits, no path record: interference','small')
s.line(70,910,145,910,sw=2.5,stroke='#777',dash='8 6');s.text(165,918,'One slit, or two with path information: smooth envelope','small')
s.lines(40,970,['Illustration: Gaussian apertures, far field, equal normalized totals.', 'Dots are a reproducible simulation; actual patterns depend on the apparatus.'],'small',gap=31)
s.save('assets/14-interlude/double-slit.svg')

s=SVG(1000,940,'A bound that nature can cross','Alice and Bob independently choose one of two settings and each record plus or minus one for an entangled pair. The CHSH expression combines four correlations. A scale shows the local bound two, Hensen’s 2015 measured S of 2.42 plus or minus 0.20, and the quantum maximum 2 square root two. No fabricated cluster of observations is shown.')
s.text(40,50,'A bound that nature can cross','head')
s.text(40,91,'CHSH: two settings on each side; a result of +1 or −1 on every trial.','small')
s.rect(45,145,260,98);s.lines(175,181,['Alice chooses','a or a′'],'',gap=34,anchor='middle')
s.rect(695,145,260,98);s.lines(825,181,['Bob chooses','b or b′'],'',gap=34,anchor='middle')
s.circle(500,300,49,'#eee');s.lines(500,290,['Pair','source'],'small',gap=28,anchor='middle')
s.rect(70,280,210,87);s.text(175,332,'Measure','sub','middle');s.rect(720,280,210,87);s.text(825,332,'Measure','sub','middle')
s.line(449,300,292,320,arrow=True,sw=4);s.line(551,300,708,320,arrow=True,sw=4)
s.line(175,245,175,269,arrow=True,sw=1.8);s.line(825,245,825,269,arrow=True,sw=1.8)
s.text(175,410,'A = +1 or −1','eq','middle');s.text(825,410,'B = +1 or −1','eq','middle')
s.text(500,458,'Compare the two result lists after the trials.','small','middle')
s.text(500,514,'S = E(a,b) + E(a,b′) + E(a′,b) − E(a′,b′)','eq','middle')
X=lambda z:90+820*z/3
s.line(X(0),730,X(3)+10,730,arrow=True,sw=1.8)
for z in [0,1,2,3]:s.line(X(z),723,X(z),740,sw=1.7);s.text(X(z),773,str(z),'','middle')
s.line(X(2),605,X(2),730,sw=2.3,dash='6 5');s.lines(X(2)-18,610,['Local limit','|S| ≤ 2'],'small',gap=32,anchor='end')
s.line(X(sqrt(8)),610,X(sqrt(8)),730,sw=2.3,dash='3 4');s.lines(960,563,['Quantum limit','2√2 ≈ 2.83'],'small',gap=31,anchor='end')
lo,hi=X(2.22),X(2.62);py=686
s.line(lo,py,hi,py,sw=3);s.line(lo,py-9,lo,py+9,sw=2);s.line(hi,py-9,hi,py+9,sw=2);s.circle(X(2.42),py,7)
s.text(X(2.42),655,'2.42 ± 0.20','small','middle')
s.lines(40,835,['Point and error bar: Hensen et al. (2015), conventional reported uncertainty.', 'The bound assumes local causality and settings independent of hidden variables.', 'Quantum correlations violate that bound; they do not send faster-than-light signals.'],'small',gap=34)
s.save('assets/14-interlude/chsh.svg')

# Orthographic projection of a true sphere: two orthonormal screen axes.
s=SVG(1000,1060,'One qubit, two angles','A Bloch sphere shows the pure-state direction set by polar angle theta and azimuth phi. Equatorial axis ends are the plus and minus x and y states. The example has theta 55 degrees and phi 48 degrees. Probabilities in the zero-one basis depend on theta; phi controls relative phase. The surface represents pure states, the interior mixed states, and the overall complex phase is absent.')
s.text(40,50,'One qubit, two angles','head');s.text(40,91,'Pure states are directions. A global phase does not change the state.','small')
cx,cy,r=435,415,230;aa=40*pi/180;bb=24*pi/180
u=(cos(aa),sin(aa),0);v=(sin(aa)*sin(bb),-cos(aa)*sin(bb),-cos(bb))
def proj(q):return (cx+r*sum(a*b for a,b in zip(q,u)),cy+r*sum(a*b for a,b in zip(q,v)))
def xyz(t,p):return (sin(t)*cos(p),sin(t)*sin(p),cos(t))
s.circle(cx,cy,r,'#fafafa','#555')
# Equator split into front/back based on viewer normal; front/back convention follows projection.
view=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
for j in range(120):
 p0=2*pi*j/120;p1=2*pi*(j+1)/120;q=xyz(pi/2,(p0+p1)/2)
 s.path(points([proj(xyz(pi/2,p0)),proj(xyz(pi/2,p1))]),sw=1.7,stroke='#888',dash='3 3' if sum(a*b for a,b in zip(q,view))<0 else None)
axis=[((1,0,0),'x'),((0,1,0),'y'),((0,0,1),'z')]
for q,label in axis:
 pn=proj(tuple(-a for a in q));pp=proj(q);s.line(*pn,*pp,sw=1.6,stroke='#888',arrow=True)
 s.circle(*pp,4,'white');s.circle(*pn,4,'white')
theta,phi=55*pi/180,48*pi/180;state=xyz(theta,phi);p=proj(state);pbase=proj((state[0],state[1],0))
s.line(cx,cy,*p,sw=4.3,arrow=True);s.circle(*p,7);s.text(p[0]+15,p[1]-12,'|ψ⟩','eq')
s.line(*p,*pbase,sw=1.5,dash='5 4');s.line(cx,cy,*pbase,sw=1.5,dash='5 4')
s.path(points([proj(tuple(.32*a for a in xyz(t,phi))) for t in [theta*j/60 for j in range(61)]]),sw=2.2)
qtheta=proj(tuple(.43*a for a in xyz(theta/2,phi)));s.text(qtheta[0],qtheta[1]-8,'θ','eq')
s.path(points([proj((.44*cos(t),.44*sin(t),0)) for t in [phi*j/60 for j in range(61)]]),sw=2.2)
qphi=proj((.58*cos(phi/2),.58*sin(phi/2),0));s.text(qphi[0]+3,qphi[1]+28,'φ','eq')
top=proj((0,0,1));bottom=proj((0,0,-1))
s.lines(top[0],top[1]-46,['|0⟩','+z'],'eq',gap=32,anchor='middle');s.lines(bottom[0],bottom[1]+42,['−z','|1⟩'],'eq',gap=32,anchor='middle')
# Label axis states by short keys, then use a roomy key below rather than long labels crossing the sphere.
for q,lab,dx,dy in [((1,0,0),'+x',22,30),((-1,0,0),'−x',-23,-16),((0,1,0),'+y',20,-14),((0,-1,0),'−y',-25,35)]:
 pp=proj(q);s.text(pp[0]+dx,pp[1]+dy,lab,'eq','middle')
s.text(760,225,'Surface: pure','small');s.text(760,260,'Inside: mixed','small');s.text(760,295,'Center: I/2','small')
s.circle(cx,cy,4,'#555')
s.line(40,751,960,751,sw=1.2,stroke='#bbb')
s.text(40,797,'|ψ⟩ = cos(θ/2)|0⟩ + eⁱᵠ sin(θ/2)|1⟩','eq')
s.text(40,844,'P(0) = cos²(θ/2)','eq');s.text(520,844,'P(1) = sin²(θ/2)','eq')
s.text(40,901,'±x:  (|0⟩ ± |1⟩)/√2','eq');s.text(510,901,'±y:  (|0⟩ ± i|1⟩)/√2','eq')
s.lines(40,964,['θ sets the 0/1 probabilities; φ sets the relative phase.', 'Opposite directions are orthogonal states, not opposite global phases.', 'Example shown: θ = 55°, φ = 48°.'],'small',gap=32)
s.save('assets/14-interlude/bloch-sphere.svg')

classical=[a*b+a*bp+ap*b-ap*bp for a,ap,b,bp in itertools.product([-1,1],repeat=4)]
assert set(classical)=={-2,2}
prob0=cos(theta/2)**2;prob1=sin(theta/2)**2
assert abs(prob0+prob1-1)<1e-12 and abs(sum(z*z for z in state)-1)<1e-12
checks={'seed':140022,'detections':len(samples),'pattern':'Gaussian-aperture far field: exp(-u²/2)*(1+cos(8u)); normalized over [-3.2,3.2]','density_integral':sum(z/norm*du for z in raw),'minimum_density':min(raw),'all_16_local_CHSH_values':classical,'quantum_bound':sqrt(8),'Hensen_2015':{'S':2.42,'conventional_uncertainty':.20,'source':'https://arxiv.org/abs/1508.05949'},'Bloch_example':{'theta_deg':55,'phi_deg':48,'P0':prob0,'P1':prob1,'global_phase_quotiented':True},'GRW_years_at_rate_1e_minus16_s':1e16/(365.25*86400)}
(R/'figure-checks.json').write_text(json.dumps(checks,indent=2)+'\n')
print('Four original grayscale figures created and numerically checked.')
