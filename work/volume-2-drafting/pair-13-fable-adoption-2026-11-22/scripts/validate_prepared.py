from pathlib import Path
import json,re,subprocess,hashlib,xml.etree.ElementTree as ET,math
R=Path(__file__).resolve().parents[1]
checks={}; blocks=[]
for unit in ['chapter','interlude']:
 t=(R/'proposed'/f'13-{unit}.md').read_text();old=(R/'sources'/f'incoming-13-{unit}.md').read_text()
 defs=re.findall(r'^\[\^([^\]]+)\]:',t,re.M);refs=re.findall(r'\[\^([^\]]+)\](?!:)',re.sub(r'<!--.*?-->','',t,flags=re.S))
 protected=re.findall(r'<!--.*?-->',old,re.S)
 assert all(x in t for x in protected),unit
 assert set(refs)==set(defs),(unit,set(refs)-set(defs),set(defs)-set(refs))
 assert len(set(defs))==len(defs)
 oldend=old.split('<!-- SOURCE NOTES:')[0].strip().split('\n\n')[-1]
 assert oldend in t,(unit,'ending changed')
 eqs=re.findall(r'\$\$.*?\$\$',t,re.S)
 checks[unit]={'footnotes':len(defs),'all_incoming_comments':len(protected),'ending_preserved':True,'words_incoming':len(old.split()),'words_final':len(t.split()),'display_math':len(eqs),'footnotes_resolve':True}
 for i,eq in enumerate(eqs,1):blocks.append(f'### {unit}, equation {i}\n\n{eq}\n')
for p in (R/'assets').glob('*/*.svg'):ET.parse(p)
for i in range(0,len(blocks),4):
 md=R/'previews'/f'equations-{i//4+1}.md';md.write_text('\n'.join(blocks[i:i+4]));html=md.with_suffix('.html')
 cp=subprocess.run(['/Applications/quarto/bin/tools/x86_64/pandoc',str(md),'-s','--mathml','--metadata','pagetitle=Rung 13 equation check','-o',str(html)],capture_output=True,text=True,check=True)
 assert not cp.stderr,cp.stderr
 text=html.read_text().replace('</head>','<style>body{max-width:720px;padding:24px;margin:auto;font:20px Georgia}h3{font:18px Arial;margin:26px 0 12px}math{font-size:24px}</style></head>');html.write_text(text)
checks['physics']={'binding_isotopes':31,'a0_m_s2':1.2e-10,'cH0_over_2pi_m_s2':[299792458*h*1000/3.085677581491367e22/(2*math.pi) for h in [67.4,73]],'all_svg_xml_parsed':True}
(R/'pre-install-checks.json').write_text(json.dumps(checks,indent=2)+'\n')
print(json.dumps(checks,indent=2))
