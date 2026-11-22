from pathlib import Path
from html import escape

OUT=Path(__file__).resolve().parent / 'generated-assets'
OUT.mkdir(exist_ok=True)

class SVG:
    def __init__(self,name,title,desc,h=900):
        self.name=name; self.h=h
        self.parts=[f'''<svg xmlns="http://www.w3.org/2000/svg" width="700" height="{h*.7:g}" viewBox="0 0 1000 {h}" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>
<!-- Original Codex schematic, 2026-11-21. Mechanism illustration, not a patient record or clinical recommendation. -->
<defs><marker id="cause" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 1 L9 5 L0 9" fill="none" stroke="#222" stroke-width="1.5"/></marker>
<marker id="flow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#222"/></marker>
<style>text{{font-family:Arial,Helvetica,sans-serif;font-size:24px;fill:#111}}.head{{font-size:28px;font-weight:700}}.small{{font-size:22px}}.box{{fill:#f4f4f4;stroke:#222;stroke-width:2}}.flow{{fill:none;stroke:#222;stroke-width:5;marker-end:url(#flow)}}.cause{{fill:none;stroke:#222;stroke-width:2.5;marker-end:url(#cause)}}.hyp{{fill:none;stroke:#555;stroke-width:2.5;stroke-dasharray:8 6;marker-end:url(#cause)}}</style></defs>
<rect width="1000" height="{h}" fill="white"/>''']
        self.text(35,43,title,cls='head')
    def raw(self,s): self.parts.append(s)
    def text(self,x,y,txt,anchor='start',cls='',**attrs):
        a=' '.join(f'{k.replace("_","-")}="{v}"' for k,v in attrs.items())
        for i,line in enumerate(txt.split('\n')):
            self.raw(f'<text x="{x}" y="{y+i*30}" text-anchor="{anchor}" class="{cls}" {a}>{escape(line)}</text>')
    def box(self,x,y,w,h,txt,cls='box',size='',**attrs):
        a=' '.join(f'{k.replace("_","-")}="{v}"' for k,v in attrs.items())
        self.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" class="{cls}" {a}/>')
        n=len(txt.split('\n'));self.text(x+w/2,y+h/2-(n-1)*15+8,txt,'middle',size)
    def path(self,d,cls='cause'):self.raw(f'<path d="{d}" class="{cls}"/>')
    def frame(self,x,y,w,h):self.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="none" stroke="#777" stroke-width="2" stroke-dasharray="9 7"/>')
    def save(self):
        self.raw('</svg>');(OUT/self.name).write_text('\n'.join(self.parts)+'\n')

# The latest brief selects these three figures. Further in-text requests are
# tracked separately; do not silently imply that every old request is fulfilled.
s=SVG('nephron-drug-map.svg','The nephron: one tube, several doors',
 'A schematic map follows filtrate from the glomerulus through the proximal tubule, descending and thick ascending limbs, distal convoluted tubule and collecting duct. Drug targets are placed at each segment. Macula densa cells sense salt; neighboring juxtaglomerular cells release renin. Percentages are approximate shares of filtered sodium, not guaranteed drug-induced losses.',1080)
s.text(35,82,'Schematic pathway; proportions vary with the body’s needs.',cls='small')
s.box(55,125,260,90,'Glomerulus\nfilters plasma')
s.text(205,250,'filtrate',cls='small');s.path('M185 215 V275','flow')
s.box(55,285,350,110,'Proximal tubule  ≈65%\nSGLT2: Na⁺ + glucose')
s.text(75,435,'SGLT2 inhibitors block uptake.',cls='small')
s.text(75,466,'Furosemide is secreted here;',cls='small')
s.text(75,496,'it acts farther along the tube.',cls='small')
s.path('M185 395 V412 H35 V550 H185 V570','flow')
s.box(55,580,300,85,'Descending limb\nwater can leave')
s.path('M205 665 V720 Q205 765 250 765 H445 Q485 765 485 720 V695','flow')
s.text(345,809,'Loop of Henle','middle',cls='small')
s.box(380,535,280,150,'Thick ascending limb\n≈25%: NKCC2; ROMK\nFurosemide\nblocks NKCC2.',size='small')

s.path('M515 535 V400','flow')
s.box(415,305,250,85,'Macula densa\nsenses NaCl')
s.box(405,140,260,95,'Juxtaglomerular\ncells release renin')
s.path('M490 305 V245');s.text(685,166,'β₁-blockers reduce',cls='small');s.text(685,196,'renin release.',cls='small')

s.raw('<path d="M315 168 H405" fill="none" stroke="#777" stroke-width="6"/>')
s.text(350,120,'arteriole','middle',cls='small')
s.path('M665 347 H725','flow')
s.box(735,300,230,180,'Distal tubule\n≈5%: NCC\nNa⁺ + Cl⁻\nMetolazone\nblocks NCC.',size='small')

s.path('M850 480 V520','flow')
s.box(710,530,270,170,'Collecting system\n≈1–3%\nENaC: Na⁺ uptake\nK⁺ / H⁺ secretion')
s.path('M850 700 V790','flow');s.text(865,762,'urine',cls='small')
s.text(710,840,'Spironolactone blocks the',cls='small');s.text(710,870,'mineralocorticoid receptor.',cls='small')
s.box(40,860,600,100,'Every segment uses a blood-side Na⁺/K⁺ pump.\nADH adds AQP2 water channels in principal cells.',size='small')
s.text(40,1005,'Thick arrows: tubular flow. Thin arrows: signaling / drug action.',cls='small')
s.text(40,1040,'Renin comes from arteriole cells, not from the macula densa.',cls='small')
s.save()

s=SVG('label-and-reserve-loop.svg','The loop I came to suspect',
 'The author’s proposed loop, not an established diagnosis in his father. A glucose label may sustain a regimen containing an SGLT2 inhibitor. Urinary glucose loss is established; net energy deficit, muscle loss and higher measured glucose are conditional. A separate inhibitory arrow shows the drug’s direct glucose-lowering effect.',1000)
s.frame(30,95,940,735)
s.text(500,133,'THE MACHINE: RECORDS, TARGETS, RENEWALS, REVIEW','middle',cls='small')
s.box(80,180,300,95,'Glucose label\nregimen renewed')
s.box(620,180,300,95,'SGLT2 inhibition\nurinary glucose loss')
s.path('M380 225 H610');s.text(500,207,'may sustain','middle',cls='small')
s.box(620,500,300,125,'If intake falls short:\nnet energy deficit\nand loss of reserve',size='small')
s.path('M770 275 V490','hyp');s.text(785,411,'conditional',cls='small')
s.box(80,500,300,125,'Muscle loss?\nLess glucose disposal;\nresistance may add to it',size='small')
s.path('M620 555 H390','hyp')
s.box(80,350,300,70,'Higher glucose reading?',size='small')
s.path('M230 500 V430','hyp');s.path('M230 350 V285','hyp')
s.text(257,318,'reinforces?',cls='small')
s.raw('<defs><marker id="inhibit" viewBox="0 0 10 20" refX="5" refY="10" markerWidth="10" markerHeight="20" markerUnits="userSpaceOnUse" orient="auto"><path d="M5 1 V19" fill="none" stroke="#222" stroke-width="2.5"/></marker></defs>')
s.raw('<path d="M920 225 H945 V755 H450 V385 H390" class="cause" style="marker-end:url(#inhibit)"/>')
s.text(250,732,'Flat bar: opposes.','middle',cls='small')
s.text(660,720,'Direct glucose-lowering effect','middle',cls='small');s.text(660,750,'opposes the loop.','middle',cls='small')
s.text(250,692,'R?  A possible reinforcing loop.','middle',cls='small')
s.text(40,871,'Solid links: prescribing / established drug effect.',cls='small')
s.text(40,906,'Dashed arrows: conditional links, not findings about this patient.',cls='small')
s.text(40,955,'Illness, intake, inactivity and congestion can also change reserve.',cls='small')
s.save()

s=SVG('self-driving-stack.svg','Two ways from a measurement to a movement',
 'A conceptual comparison, not a commercial blueprint. Modular perception, tracking, prediction and planning are shown beside a learned end-to-end mapping. Both receive calibrated, time-aligned sensor measurements and vehicle state; both require physical control and feedback. The surrounding machine provides operational limits, validation, software release, fleet support and roads. End-to-end does not mean absence of safety checks or control hardware.',1080)
s.frame(25,90,950,935)
s.text(500,130,'THE MACHINE AROUND BOTH DESIGNS','middle',cls='head')
s.text(500,165,'Roads • operating limits • validation • releases • fleet support','middle',cls='small')
s.box(90,205,820,95,'Cameras / lidar / radar + vehicle state + maps where used\nCalibrate positions; align timestamps',size='small')
s.path('M130 300 V355','flow');s.path('M575 300 V355','flow')
s.text(280,342,'MODULAR','middle',cls='head');s.text(730,342,'END-TO-END','middle',cls='head')
s.box(105,370,350,75,'Perception + localization')
s.path('M280 445 V470','flow')
s.box(105,485,350,75,'Tracks + possible futures')
s.path('M280 560 V585','flow')
s.box(105,600,350,75,'Planning: choose a path')
s.box(555,370,350,305,'Learned mapping\n\nobservations + history\n↓\ntrajectory / driving actions\n\nintermediate forms vary',size='small')
s.path('M280 675 V750 H335','flow');s.path('M730 675 V750 H665','flow')
s.box(345,700,310,100,'Checks + control\nsteering / braking')
s.path('M500 800 V840','flow')
s.box(325,855,350,80,'Vehicle + tires + road')
s.path('M675 895 H940 V250 H920','flow')
s.text(810,925,'measured feedback','middle',cls='small')
s.text(500,982,'Both need timely evidence, actuators and a tested operating envelope.','middle',cls='small')
s.text(35,1063,'Thick arrows: data / command flow.',cls='small')
s.save()

print('Created',len(list(OUT.glob('*.svg'))),'SVGs')
