from pathlib import Path
from html import escape
import math,json,xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];S=R.parents[2];A=S/'manuscripts/volume-2/assets/17-chapter';A.mkdir(parents=True,exist_ok=True)
class SVG:
 def __init__(self,name,h,title,desc):
  self.name=name;self.e=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{h}" viewBox="0 0 1000 {h}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc><defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#333"/></marker><pattern id="hatch" patternUnits="userSpaceOnUse" width="12" height="12"><path d="M-3 3 L3 -3 M0 12 L12 0 M9 15 L15 9" stroke="#ddd" stroke-width="1.5"/></pattern></defs><rect width="1000" height="100%" fill="white"/><g font-family="Arial, Helvetica, sans-serif" fill="#222">'];self.text(40,52,title,34,bold=True)
 def text(self,x,y,t,size=26,anchor='start',bold=False,fill='#222'):
  self.e.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{700 if bold else 400}" fill="{fill}">{escape(t)}</text>')
 def line(self,x,y,a,b,w=2,dash='',color='#333',arrow=False):self.path(f'M{x} {y} L{a} {b}',w,dash,color,arrow)
 def path(self,d,w=2,dash='',color='#333',arrow=False):
  self.e.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}"'+(f' stroke-dasharray="{dash}"' if dash else '')+(' marker-end="url(#arrow)"' if arrow else '')+'/>')
 def rect(self,x,y,w,h,fill,dash=''):
  self.e.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="#444" stroke-width="2"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
 def save(self):
  p=A/(self.name+'.svg');p.write_text('\n'.join(self.e)+'</g></svg>\n');ET.parse(p)
s=SVG('description-length',740,'A shorter score, not a better model','Two illustrative stacked bars. Complete description includes the model and all data given the model. The institutional score leaves evidence out; its dashed segment remains as unscored remainder. Proper MDL still charges for noise.')
s.text(40,97,'Same model. Less evidence submitted to judgment.',26)
s.text(255,165,'COMPLETE DESCRIPTION',25,'middle',True)
s.text(755,165,'INSTITUTION’S SCORE',25,'middle',True)
s.rect(130,220,250,240,'#e5e5e5');s.rect(130,460,250,90,'#555')
s.text(255,295,'L(data | model)',27,'middle',True);s.text(255,337,'all evidence kept',24,'middle');s.text(255,376,'noise included',24,'middle')
s.text(255,515,'L(model)',27,'middle',True,'white')
s.rect(630,220,250,170,'url(#hatch)','8 6');s.rect(630,390,250,70,'#e5e5e5');s.rect(630,460,250,90,'#555')
s.text(755,280,'Evidence omitted',24,'middle');s.text(755,315,'from the score',24,'middle');s.text(755,433,'Evidence kept',24,'middle');s.text(755,515,'L(model)',27,'middle',True,'white')
s.line(622,350,507,350,w=1.8,arrow=True);s.text(494,388,'Remainder',24,'middle')
s.text(255,595,'The whole bill',26,'middle',True);s.text(755,595,'An incomplete bill',26,'middle',True)
s.line(40,625,960,625,color='#bbb',w=1)
s.text(40,667,'MDL charges for noise. Omission is not a cheaper explanation.',25)
s.text(40,705,'Illustrative lengths; institutional analogy, not an MDL result.',24)
s.save()
s=SVG('forecast-fixed-point',850,'When the forecast helps make the outcome','Illustrative normalized response W(p)=0.2+0.6p+0.08 sin(2 pi p). The curve crosses the equality diagonal at p=0.5. A fixed point of a forecast-response loop does not establish truth about an unaffected world, or stability in general.')
s.text(40,96,'A response to a published forecast can agree with that forecast.',25)
X,Y,W,H=155,190,550,550
px=lambda p:X+W*p;py=lambda y:Y+H*(1-y)
for a in [0,.25,.5,.75,1]:
 s.line(X,py(a),X+W,py(a),w=1,color='#e5e5e5');s.line(px(a),Y,px(a),Y+H,w=1,color='#eee')
 s.text(X-18,py(a)+8,f'{a:g}',24,'end');s.text(px(a),Y+H+35,f'{a:g}',24,'middle')
s.text(40,154,'Outcome W(p)',26)
s.line(X,Y,X,Y+H);s.line(X,Y+H,X+W,Y+H)
s.line(X,Y+H,X+W,Y,w=2.5,dash='9 7',color='#777')
f=lambda p:.2+.6*p+.08*math.sin(2*math.pi*p)
pts=[(px(j/1000),py(f(j/1000))) for j in range(1001)]
s.path('M'+' L'.join(f'{x:.3f} {y:.3f}' for x,y in pts),w=4.5)
s.e.append(f'<circle cx="{px(.5)}" cy="{py(.5)}" r="7" fill="#222"/>')
s.line(px(.5),py(.5)+12,px(.5),Y+H,w=1.5,dash='4 5',color='#aaa')
s.text(742,242,'Dashed:',24,bold=True);s.text(742,276,'W = p',27)
s.text(742,337,'Solid:',24,bold=True);s.text(742,371,'W(p)',27)
s.path(f'M{px(.5)+12} {py(.5)} H748 V451',w=1.5)
s.text(742,426,'p* = 0.5',28,bold=True)
s.text(742,493,'A forecast',24);s.text(742,525,'that fulfills',24);s.text(742,557,'itself',24)
s.text(430,818,'Published forecast p',26,'middle')
s.save()
checks={'response_formula':'W(p)=0.2+0.6p+0.08 sin(2 pi p)','illustrative':True,'fixed_point':.5,'residual':f(.5)-.5,'range':[min(f(j/10000) for j in range(10001)),max(f(j/10000) for j in range(10001))],'plot_axes_equal_pixels':W==H,'sampled_exact_roots':[j/10000 for j in range(10001) if abs(f(j/10000)-j/10000)<1e-12],'bar_complete':[90,240],'bar_incomplete':[90,70],'bar_omitted':170}
assert checks['residual']==0 and 70+170==240
(R/'figure-numerics.json').write_text(json.dumps(checks,indent=2)+'\n')
print(A)
