"""Original grayscale dependency schematic for the Chapter 20 working draft."""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets/20-chapter/change-boundary.svg'
parts = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1070" viewBox="0 0 1000 1070" role="img" aria-labelledby="title desc">
<title id="title">What must change together?</title>
<desc id="desc">Two arrangements receive the same change to a source file's layout, with its meaning unchanged. In A, each of three direct readers needs revision. In B, an adapter needs revision but presents an unchanged contract to those same three readers. Arrows show data flow, not change propagation. Gray boxes and explicit labels mark the revisions. The adapter costs work to maintain; a changed meaning or contract can require changes on both sides.</desc>
<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#333"/></marker></defs>
<style>text{font-family:Arial,Helvetica,sans-serif;fill:#171717} .title{font-size:36px;font-weight:700}.sub{font-size:25px}.panel{font-size:28px;font-weight:700}.label{font-size:26px}.small{font-size:23px}.tag{font-size:21px;font-weight:700;letter-spacing:1px}.flow{fill:none;stroke:#333;stroke-width:3;marker-end:url(#arrow)}.branch{fill:none;stroke:#333;stroke-width:3}</style>
<rect width="1000" height="1070" fill="white"/>
''']

def text(x, y, s, cls='label', anchor='middle'):
    parts.append(f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}">{escape(s)}</text>')

def box(x, y, w, h, title, status, changed=False):
    parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{"#e4e4e4" if changed else "#fff"}" stroke="#333" stroke-width="2"/>')
    text(x+w/2, y+37, title)
    text(x+w/2, y+69, status, 'tag' if changed else 'small')

def line(d, arrow=True):
    parts.append(f'<path d="{d}" class="{"flow" if arrow else "branch"}"/>')

text(40, 54, 'What must change together?', 'title', 'start')
text(40, 95, 'Same change in both panels: file layout changes; meaning stays the same.', 'small', 'start')
parts.append('<rect x="40" y="122" width="25" height="25" fill="#e4e4e4" stroke="#333"/>')
text(80, 143, 'Changed or revised', 'small', 'start')
line('M365 135 H420')
text(438, 143, 'Data flow', 'small', 'start')

parts.append('<path d="M40 171 H960" stroke="#aaa"/>')
text(40, 215, 'A · Each reader knows the file layout', 'panel', 'start')
box(80, 328, 235, 95, 'Source file', 'LAYOUT CHANGES', True)
for y, label in [(246,'Reader 1'),(328,'Reader 2'),(410,'Reader 3')]:
    box(680, y, 240, 76, label, 'REVISE PARSER', True)
line('M315 375 H500', False)
line('M500 284 V448', False)
for y in (284,366,448):
    line(f'M500 {y} H675')
text(80, 531, 'Three readers must learn the new layout.', 'sub', 'start')

parts.append('<path d="M40 560 H960" stroke="#aaa"/>')
text(40, 604, 'B · One adapter knows the file layout', 'panel', 'start')
box(55, 751, 225, 95, 'Source file', 'LAYOUT CHANGES', True)
box(340, 751, 225, 95, 'Adapter', 'REVISE PARSER', True)
for y, label in [(661,'Reader 1'),(751,'Reader 2'),(841,'Reader 3')]:
    box(735, y, 220, 76, label, 'Unchanged')
line('M280 798 H335')
line('M565 798 H660', False)
line('M660 699 V879', False)
for y in (699,789,879):
    line(f'M660 {y} H730')
parts.append('<path d="M610 690 V909" stroke="#555" stroke-width="2" stroke-dasharray="6 5"/>')
text(580, 651, 'Same contract', 'small')
text(580, 679, 'to the readers', 'small')
text(55, 958, 'One adapter absorbs this change—and must be maintained.', 'sub', 'start')
text(55, 1005, 'If the meaning or contract changes, the readers may need revision too.', 'small', 'start')
text(55, 1044, 'Conceptual example · no maintenance costs measured', 'small', 'start')
parts.append('</svg>\n')
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text('\n'.join(parts))
print(OUT)
