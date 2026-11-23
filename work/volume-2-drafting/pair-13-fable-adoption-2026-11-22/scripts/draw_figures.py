from pathlib import Path
from math import sqrt
from html import escape
import re,json,xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1]
class SVG:
 def __init__(self,w,h,title,desc):
  self.s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">',f'<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>',f'<rect width="{w}" height="{h}" fill="white"/>','''<defs><marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0L10 5L0 10Z" fill="#222"/></marker></defs><style>text{font-family:Arial,Helvetica,sans-serif;fill:#171717;font-size:24px}.head{font-size:30px;font-weight:700}.sub{font-size:26px;font-weight:700}.small{font-size:22px}.symbol{font-size:38px;font-weight:700}.eq{font-family:Georgia,'Times New Roman',serif;font-size:28px}</style>''']
 def text(self,x,y,t,cls='',anchor='start'):self.s.append(f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}">{escape(t)}</text>')
 def lines(self,x,y,ls,cls='',gap=31,anchor='start'):
  for j,t in enumerate(ls):self.text(x,y+j*gap,t,cls,anchor)
 def path(self,d,sw=2.3,stroke='#222',dash=None,fill='none',arrow=False):self.s.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"'+(f' stroke-dasharray="{dash}"' if dash else '')+(' marker-end="url(#arrow)"' if arrow else '')+'/>')
 def line(self,a,b,c,d,**kw):self.path(f'M{a},{b}L{c},{d}',**kw)
 def rect(self,x,y,w,h,fill='#f4f4f4',stroke='#888'):self.s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
 def circle(self,x,y,r,fill='#222'):self.s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="#222" stroke-width="1.5"/>')
 def save(self,path):
  t='\n'.join(self.s+['</svg>'])+'\n';ET.fromstring(t);(R/path).write_text(t)
# Chapter: one physical equation, no invented biography or empirical trajectories.
s=SVG(1000,760,'A particle and its milieu','A classical Brownian particle in a double-well potential. On the left, motion up the well is opposed by the potential force and by drag, with independent random kicks shown schematically. On the right, the four terms of the Langevin equation are identified. A barrier height is measured from a well bottom to the peak. Thermal escape increases exponentially in rarity with barrier height divided by kBT, within Kramers assumptions.')
s.text(40,48,'A particle and its milieu','head');s.text(40,88,'One classical model; four contributions to motion.','small')
s.text(40,140,'A  A landscape, not empty space','sub')
x0,y0,sx,sy=280,430,145,165
pts=[(x0+sx*x,y0-sy*(x*x-1)**2) for x in [-1.38+2.76*j/250 for j in range(251)]]
s.path('M'+'L'.join(f'{x:.2f},{y:.2f}' for x,y in pts),sw=4)
s.line(65,470,495,470,sw=1.5,arrow=True);s.text(490,505,'x','eq')
s.line(65,470,65,206,sw=1.5,arrow=True);s.text(43,196,'U','eq')
s.line(135,430,285,430,sw=1.5,dash='5 5',stroke='#777')
s.line(280,430,280,265,sw=1.5,dash='5 5',stroke='#777')
s.text(292,356,'ΔE','eq')
x=-.65;px=x0+sx*x;py=y0-sy*(x*x-1)**2
s.circle(px,py,10,'white');s.line(px+14,py-23,px+68,py-23,sw=3,arrow=True);s.text(px+45,py-39,'v','eq')
s.line(px-12,py+20,px-68,py+20,sw=3,arrow=True);s.lines(83,231,['drag +','slope force'],'small',gap=27)
s.path(f'M{px+14},{py+19}l17,18l-13,13l18,19',sw=1.7,dash='4 3',arrow=True)
s.text(211,515,'random kicks','small')
s.text(535,140,'B  What the equation retains','sub')
s.text(535,199,'m dv/dt = −γv − dU/dx + ξ(t)','eq')
for j,(term,desc) in enumerate([('m dv/dt','inertia: response to net force'),('−γv','drag: opposes velocity'),('−dU/dx','slope: pulls toward lower U'),('ξ(t)','noise: unresolved collisions')]):
 y=245+j*67;s.text(542,y,term,'eq');s.text(542,y+28,desc,'small')
s.line(40,535,960,535,sw=1.5,stroke='#aaa')
s.lines(40,576,['The fluid both resists and kicks:  D = kBT / γ.','For a high barrier in thermal equilibrium:  τ ∝ exp(ΔE / kBT).'],'eq',gap=45)
s.lines(40,677,['The curve is an illustrative potential, U ∝ (x² − 1)²; no measured data.', 'A social analogy needs its own variables. This is not a fitted model of a life.'],'small',gap=33)
s.save(Path('assets/13-chapter/particle-and-milieu.svg'))
# Standard model: readable cards, separate neutrino flavors from mass eigenstates.
s=SVG(1000,1280,'The Standard Model: identities by their numbers','Three generations of quarks and leptons, beside gauge bosons and a separate Higgs card. Each card gives mass, electric charge in units of e and spin in units of hbar. Neutrino flavor states are mixtures of mass eigenstates and do not have individual definite masses. Rounded mass values from PDG 2024; quark masses use the conventions of that source.')
s.text(36,48,'The Standard Model: identities by their numbers','head');s.text(36,87,'Mass m • electric charge q (in e) • spin s (in ℏ)','small')
for x,t in [(40,'I'),(270,'II'),(500,'III'),(740,'Gauge bosons')]:s.text(x+105,132,t,'sub','middle')
rows=[
 [('u','up','2.2 MeV/c²','+2/3'),('c','charm','1.27 GeV/c²','+2/3'),('t','top','172.6 GeV/c²','+2/3'),('g','gluon × 8','0','0')],
 [('d','down','4.7 MeV/c²','−1/3'),('s','strange','93.5 MeV/c²','−1/3'),('b','bottom','4.18 GeV/c²','−1/3'),('γ','photon','0','0')],
 [('e','electron','0.511 MeV/c²','−1'),('μ','muon','105.7 MeV/c²','−1'),('τ','tau','1.777 GeV/c²','−1'),('Z','Z boson','91.2 GeV/c²','0')],
 [('νₑ','e neutrino','mixed masses','0'),('νμ','μ neutrino','mixed masses','0'),('ντ','τ neutrino','mixed masses','0'),('W±','W bosons','80.4 GeV/c²','±1')]]
for row,cs in enumerate(rows):
 y=155+row*174
 for col,(sym,name,mass,q) in enumerate(cs):
  x=[40,270,500,740][col];s.rect(x,y,210,158,fill='#ececec' if row<2 and col<3 else '#fafafa')

  if row==3 and col<3:
   s.s.append(f'<text x="{x+15}" y="{y+44}" class="symbol">ν<tspan baseline-shift="sub" font-size="25px">{["e","μ","τ"][col]}</tspan></text>')
  else:s.text(x+15,y+44,sym,'symbol')
  s.text(x+15,y+75,name,'small');s.text(x+15,y+107,('m: ' if mass!='mixed masses' else '')+mass,'small');s.text(x+15,y+139,f'q: {q}     s: '+('1' if col==3 else '½'),'small')
s.text(40,882,'Fermions: quarks above; leptons below. Antiparticles not shown.','small')
s.rect(40,914,910,105,fill='#ededed')
s.text(60,961,'H','symbol');s.text(116,955,'Higgs boson','sub');s.text(116,990,'m: 125.2 GeV/c²       q: 0       s: 0','small')
s.lines(40,1060,['Neutrino flavors are mixtures of three mass states, not three fixed masses.',
 'Oscillations require at least two nonzero masses; their origin needs physics',
 'beyond the minimal Standard Model.',
 'Quarks carry color. Their quoted masses depend on a specified scheme',
 'and scale; they are not masses measured for isolated free quarks.',
 'All masses are rounded (PDG 2024). Box size does not represent mass.'],'small',gap=32)
s.save(Path('assets/13-interlude/standard-model.svg'))
# Reproducible binding curve from NIST atomic masses, no hand-drawn data.
records={}
if (R/'research/nist-masses.html').exists():
 t=(R/'research/nist-masses.html').read_text()
 for z,sym,a,m in re.findall(r'Atomic Number = (\d+)\s+Atomic Symbol = (\w+)\s+Mass Number = (\d+)\s+Relative Atomic Mass = ([\d.]+)',t):records[(int(z),int(a))]={'Z':int(z),'A':int(a),'symbol':sym,'atomic_mass_u':float(m)}
else:
 for r in json.loads((R/'binding-energy-data.json').read_text())['data']:
  records[(r['Z'],r['A'])]={k:r[k] for k in ['Z','A','symbol','atomic_mass_u']}
pairs=[(1,1),(1,2),(2,3),(2,4),(3,6),(3,7),(4,9),(5,10),(5,11),(6,12),(7,14),(8,16),(10,20),(12,24),(14,28),(16,32),(20,40),(26,56),(28,62),(30,64),(36,84),(40,90),(50,120),(54,132),(60,142),(64,158),(72,180),(79,197),(82,208),(90,232),(92,238)]
mh=records[(1,1)]['atomic_mass_u'];mn=1.008664916;uc2=931.494
rows=[]
for k in pairs:
 r=records[k].copy();r['binding_MeV_per_nucleon']=(r['Z']*mh+(r['A']-r['Z'])*mn-r['atomic_mass_u'])*uc2/r['A'];rows.append(r)
(R/'binding-energy-data.json').write_text(json.dumps({'source':'https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=&all=all&ascii=ascii2&isotype=all','method':'[Z*m(H1)+(A-Z)*m(n)-m(atom)]*c^2/A; atomic electron-binding correction neglected at plotted precision','neutron_mass_u':mn,'u_c2_MeV':uc2,'data':rows},indent=2)+'\n')
s=SVG(1000,800,'Why fusion and fission can both release energy','Selected nuclei plotted using NIST isotope masses. Binding energy per nucleon rises rapidly among light nuclei and peaks near iron and nickel before declining toward uranium. A separate light-nuclei panel resolves the helium-4 local peak. Lines guide the eye between selected isotopes and are not a continuous physical law.')
s.text(40,48,'Why fusion and fission can both release energy','head');s.text(40,89,'Binding energy per nucleon (MeV)','small')
def panel(x,y,w,h,amax,data):
 X=lambda a:x+w*a/amax;Y=lambda b:y-h*b/9
 for b in [0,2,4,6,8]:
  s.line(x,Y(b),x+w,Y(b),sw=1,stroke='#ccc');s.text(x-13,Y(b)+7,str(b),'small','end')
 s.line(x,y,x+w+7,y,sw=1.5);s.line(x,y,x,y-h-8,sw=1.5)
 for a in ([0,4,8,12,16,20] if amax==20 else [0,50,100,150,200,240]):
  s.line(X(a),y,X(a),y+6,sw=1.3);s.text(X(a),y+31,str(a),'small','middle')
 s.text(x+w/2,y+69,'Mass number A','small','middle')
 s.path('M'+'L'.join(f"{X(r['A']):.2f},{Y(r['binding_MeV_per_nucleon']):.2f}" for r in data),stroke='#777',sw=2)
 for r in data:s.circle(X(r['A']),Y(r['binding_MeV_per_nucleon']),4)
 return X,Y
s.text(65,145,'Light nuclei','sub');s.text(447,145,'The full span','sub')
X,Y=panel(65,542,315,330,20,[r for r in rows if r['A']<=20])
for a,b,l,dx,dy in [(4,7.074,'⁴He',-8,-17),(2,1.112,'²H',13,-4),(12,7.68,'¹²C',-12,41)]:s.text(X(a)+dx,Y(b)+dy,l,'small')
X,Y=panel(447,542,500,330,240,rows)
# crowded maximum labeled above panel with leaders, separated from curve.
for a,l,tx,ty in [(56,'⁵⁶Fe',507,188),(62,'⁶²Ni',641,188)]:
 r=next(r for r in rows if r['A']==a);s.text(tx,ty,l,'small');s.line(tx+20,ty+7,X(a),Y(r['binding_MeV_per_nucleon'])-7,sw=1.2)
r=rows[-1];s.text(884,300,'²³⁸U','small');s.line(916,279,X(238),Y(r['binding_MeV_per_nucleon'])+7,sw=1.2)
s.line(464,451,570,365,sw=4,arrow=True);s.lines(479,483,['fusion can','release energy'],'small',gap=27)
s.line(893,377,742,342,sw=4,arrow=True);s.lines(717,414,['fission can','release energy'],'small',gap=27)
s.line(40,645,960,645,sw=1.5,stroke='#aaa')
s.lines(40,683,['The vertical scale is the average energy per nucleon to dismantle a nucleus.',
 'Points: selected isotopes from NIST atomic masses. Lines only guide the eye.',
 'A particular reaction releases energy only if its complete products are',
 'more tightly bound overall; this curve does not make every reaction favorable.'],'small',gap=31)
s.save(Path('assets/13-interlude/binding-energy.svg'))
assert 8.79<next(r for r in rows if r['A']==62)['binding_MeV_per_nucleon']<8.8
assert next(r for r in rows if r['A']==62)['binding_MeV_per_nucleon']>next(r for r in rows if r['A']==56)['binding_MeV_per_nucleon']
print('Three SVGs built; NIST points',len(rows));print([(r['symbol'],r['A'],round(r['binding_MeV_per_nucleon'],5)) for r in rows if r['A'] in [4,56,62,238]])
