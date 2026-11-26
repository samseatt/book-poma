from pathlib import Path
import json,re
R=Path(__file__).resolve().parents[1];p=R/'proposed/16-chapter.md';s=p.read_text();edits=json.loads((R/'local-edits.json').read_text())
a='And the doublings arrive in a ratio that converges to the same number, about 4.669, not only in this equation but across a whole family of systems that double their way into chaos, dripping faucets, heated fluids and electronic circuits among them: Chapter 12\'s universality, appearing in time rather than in space.'
b='And the doublings arrive in a ratio that converges to the same number, about 4.669, not only in this equation but across a whole family of systems that double their way into chaos: Chapter 12\'s universality, appearing in time rather than in space. Heated fluids and electronic circuits have yielded experimental estimates of that ratio. Even a dripping faucet can double its rhythm on the way to chaos.'
assert a in s;s=s.replace(a,b);edits.append({'kind':'B','before':a,'after':b,'reason':'Separate measured universal scaling in convection/circuits from observing period doubling in a faucet; preserve all three concrete examples.'})
old=re.search(r'(?m)^\[\^v2-c16-feigenbaum\]:[^\n]*',s).group()
new=old+' See Paul S. Linsay, ["Period Doubling and Chaotic Behavior in a Driven Anharmonic Oscillator"](https://doi.org/10.1103/PhysRevLett.47.1349) (1981), *Physical Review Letters* 47: 1349–1352; A. Libchaber, C. Laroche and S. Fauve, "Period doubling cascade in mercury, a quantitative measurement" (1982), *Journal de Physique Lettres* 43: L211–L216; and P. Martien et al., ["The chaotic behavior of the leaky faucet"](https://icsabai.github.io/classes/compsimf17em/Slides2019/dripping_faucet_chaos.pdf) (1985), *Physics Letters A* 110: 399–404.'
s=s.replace(old,new);edits.append({'kind':'B','before':old,'after':new,'reason':'Add primary experimental sources for the three examples.'})
p.write_text(s);(R/'local-edits.json').write_text(json.dumps(edits,ensure_ascii=False,indent=2)+'\n')
