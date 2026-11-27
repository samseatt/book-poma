#!/usr/bin/env python3
"""Read-only local checks for the I19 drafting packet; not a clinical audit."""
from pathlib import Path
import collections
import hashlib
import json
import math
import re
import subprocess
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
text = (ROOT / '19-interlude.md').read_text()
incoming = (ROOT / 'inputs/fable-interlude-19.md').read_text()
prior = (ROOT / 'inputs/prior-canon.md').read_text()
visible = re.sub(r'<!--.*?-->', '', text, flags=re.S)
defs = re.findall(r'^\[\^([^\]]+)\]:', visible, re.M)
refs = re.findall(r'\[\^([^\]]+)\](?!:)', visible)
comments = re.findall(r'<!--.*?-->', incoming, re.S)

def opening(t):
    return t[t.index('The morning'):t.index('## Diagnosis by Elimination')].strip()

def body(t):
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    return t[:re.search(r'^\[\^.+?\]:', t, re.M).start()]

figures = []
for p in sorted((ROOT / 'assets/19-interlude').glob('*.svg')):
    tree = ET.parse(p)
    figures.append({'file': p.name, 'sha256': hashlib.sha256(p.read_bytes()).hexdigest(),
                    'xml_valid': True, 'viewBox': tree.getroot().get('viewBox'),
                    'rendered_png_present': (ROOT / 'checks' / (p.stem + '.png')).exists()})

ast_run = subprocess.run(['/Applications/quarto/bin/tools/pandoc', '-f', 'markdown', '-t', 'json'],
                         input=text, text=True, capture_output=True, check=True)
ast = json.loads(ast_run.stdout)
def walk(x):
    if isinstance(x, dict):
        if 't' in x: yield x
        for v in x.values(): yield from walk(v)
    elif isinstance(x, list):
        for v in x: yield from walk(v)

types = collections.Counter(n['t'] for n in walk(ast))
out = {
    'notes': len(defs), 'references': len(refs),
    'missing_notes': sorted(set(refs)-set(defs)),
    'unused_notes': sorted(set(defs)-set(refs)),
    'duplicate_notes': [k for k,v in collections.Counter(defs).items() if v>1],
    'first_use_order': defs == list(dict.fromkeys(refs)),
    'incoming_comments': len(comments),
    'all_incoming_comments_retained': all(c in text for c in comments),
    'opening_byte_identical_to_incoming': opening(text) == opening(incoming),
    'closing_line_retained': '> ***Both:** Restraint isn\'t the price of the commons. It\'s the commons.*' in text,
    'recovered_regret': "I still haven't forgiven myself for not letting her go right then." in text,
    'body_words': len(body(text).split()), 'incoming_body_words': len(body(incoming).split()),
    'bob_words': len(text[text.index('## Bob,'):text.index('![](../assets/shared/separator.png)')].split()),
    'figure_numbers': re.findall(r'!\[\*Figure (19\.\d+)', text),
    'figures': figures, 'pandoc_node_counts': {k: types[k] for k in ['Note','Image','Math','RawBlock']},
    'pandoc_warnings': ast_run.stderr,
    'sampling': {'q': .001, 'p_at_1000': 1-.999**1000, 'n_for_at_least_95pct': math.ceil(math.log(.05)/math.log(.999)), 'p_at_2995': 1-.999**2995},
}
assert not any(out[k] for k in ['missing_notes','unused_notes','duplicate_notes'])
assert all(out[k] for k in ['first_use_order','all_incoming_comments_retained','opening_byte_identical_to_incoming','closing_line_retained','recovered_regret'])
assert out['figure_numbers'] == ['19.3','19.4','19.5','19.6','19.7']
assert types['Note'] == len(refs) and types['Image'] == 7 and types['Math'] == 3
assert out['sampling']['n_for_at_least_95pct'] == 2995
(ROOT/'checks/draft-validation.json').write_text(json.dumps(out, indent=2)+'\n')
print(json.dumps(out, indent=2))
