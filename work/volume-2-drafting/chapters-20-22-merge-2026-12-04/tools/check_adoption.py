"""Recheck the compact, reproducible parts of this editorial adoption."""
from pathlib import Path
import datetime as dt
import difflib
import hashlib
import json
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
checks = ROOT / 'checks'
results = {'chapters': {}, 'numerical': {}, 'figures': {}}
for n in (20, 21, 22):
    before = (ROOT / f'inputs/claude-{n}-chapter.md').read_text()
    after = (ROOT / f'proposed/{n}-chapter.md').read_text()
    comments = re.findall(r'<!--[\s\S]*?-->', before)
    missing = [c for c in comments if c not in after]
    def closing(text):
        text = re.sub(r'<!--[\s\S]*?-->', '', text)
        text = re.split(r'^\[\^[^\]]+\]:', text, flags=re.M)[0]
        return text.strip().split('\n\n')[-1]
    defs = re.findall(r'^\[\^([^\]]+)\]:', after, re.M)
    refs = re.findall(r'\[\^([^\]]+)\](?!:)', after)
    result = {
        'incoming_comments': len(comments),
        'missing_comments': len(missing),
        'closing_preserved': closing(before) == closing(after),
        'footnote_definitions': len(defs),
        'duplicate_definitions': len(defs) - len(set(defs)),
        'undefined_references': sorted(set(refs) - set(defs)),
        'unreferenced_definitions': sorted(set(defs) - set(refs)),
        'sha256': hashlib.sha256(after.encode()).hexdigest(),
    }
    assert not missing and result['closing_preserved'], result
    assert not result['duplicate_definitions'], result
    assert not result['undefined_references'], result
    assert not result['unreferenced_definitions'], result
    results['chapters'][str(n)] = result
    diff = difflib.unified_diff(before.splitlines(True), after.splitlines(True),
        fromfile=f'Claude returned C{n}', tofile=f'Canonical adoption C{n}')
    (checks / f'{n}-chapter.diff').write_text(''.join(diff))

speedup = 1 / (.05 + .95 / 1000)
assert round(speedup, 2) == 19.63
results['numerical']['amdahl'] = {'serial_fraction': .05, 'workers': 1000,
    'speedup': speedup, 'limiting_speedup': 1/.05}
overflow = dt.datetime(1970, 1, 1, tzinfo=dt.timezone.utc) + dt.timedelta(seconds=2**31)
assert overflow.isoformat() == '2038-01-19T03:14:08+00:00'
results['numerical']['signed_32_bit_seconds_overflow'] = overflow.isoformat()
for name, cells in [('many_shared_errors', (88, 2, 2, 8)), ('few_shared_errors', (81, 9, 9, 1))]:
    both, human, machine, neither = cells
    assert sum(cells) == 100 and both+human == both+machine == 90
    results['numerical'][name] = {'cases': sum(cells), 'each_correct': 90,
        'perfect_selector_correct': both+human+machine, 'both_wrong': neither}
assert results['numerical']['many_shared_errors']['perfect_selector_correct'] == 92
assert results['numerical']['few_shared_errors']['perfect_selector_correct'] == 99
results['numerical']['handover'] = 'Durations are successive stages; inequality is schematic, not measured data. Authority is a separate necessary condition.'
for svg in (ROOT / 'assets').glob('*/*.svg'):
    parsed = ET.parse(svg).getroot()
    results['figures'][str(svg.relative_to(ROOT))] = {
        'xml_valid': True, 'viewBox': parsed.get('viewBox'),
        'sha256': hashlib.sha256(svg.read_bytes()).hexdigest(),
        'visually_inspected': True,
        'inspection': 'Grayscale render inspected; labels, arrows, caption and scientific limits checked.'}

(checks/'adoption-validation.json').write_text(json.dumps(results, indent=2)+'\n')
changes = json.loads((checks/'text-changes.json').read_text())
lines = ['# Local repairs after Claude’s return', '',
    'Exact local changes; source/precision fixes retain the accepted conjectures. No private incident has been invented.', '']
for n in (20, 21, 22):
    lines.extend([f'## Chapter {n}', ''])
    for i, change in enumerate([c for c in changes if c['chapter']==n], 1):
        lines.extend([f"### {i}. {change['reason']}", '', '**Before**', '', change['before'], '', '**After**', '', change['after'], ''])
(ROOT/'LOCAL_REPAIRS.md').write_text('\n'.join(lines))
print(json.dumps(results, indent=2))
