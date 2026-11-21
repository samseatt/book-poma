#!/usr/bin/env python3
"""Reproduce Fable's saved n-gram illustration against its exact corpus.

Uses only Python's standard library and this repository's Git history.
The source model is preserved unchanged in source/ngram.py. This wrapper
changes only its input-file list and working directory, then checks both CSV
and corpus-manifest output byte-for-byte against the supplied evidence.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=HERE.parents[2])
    parser.add_argument('--output-dir', type=Path, required=True)
    args = parser.parse_args()
    repo = args.repo.resolve()
    output = args.output_dir.resolve()
    if output == HERE or HERE in output.parents:
        parser.error('Use a separate output directory, not the audit package.')
    manifest = json.loads((HERE / 'corpus-manifest.json').read_text())
    with tempfile.TemporaryDirectory(prefix='poma-rung11-') as temp:
        temp = Path(temp)
        corpus = temp / 'corpus'
        corpus.mkdir()
        for item in manifest:
            if 'git_commit' in item:
                data = subprocess.check_output(
                    ['git', 'show', item['git_commit'] + ':' + item['git_path']], cwd=repo)
            else:
                data = (HERE / item['fallback']).read_bytes()
            actual = hashlib.sha256(data).hexdigest()
            if actual != item['sha256']:
                raise ValueError('Corpus hash mismatch: ' + item['name'])
            (corpus / item['name']).write_bytes(data)
        source = (HERE / 'source/ngram.py').read_text()
        source, count = re.subn(r'^files=sorted\(.*\)$',
            lambda _: 'files=' + repr([str(p) for p in sorted(corpus.glob('*.md'))]),
            source, count=1, flags=re.M)
        if count != 1:
            raise ValueError('Expected one file-list line in supplied source')
        subprocess.run([sys.executable, '-c', source], cwd=temp, check=True)
        checks = {}
        for name in ['ngram-results.csv', 'ngram-corpus.txt']:
            actual = (temp / name).read_bytes()
            expected = (HERE / 'source' / name).read_bytes()
            checks[name] = {'byte_identical': actual == expected,
                            'sha256': hashlib.sha256(actual).hexdigest()}
        if not all(check['byte_identical'] for check in checks.values()):
            raise ValueError('Output mismatch: ' + json.dumps(checks))
        output.mkdir(parents=True, exist_ok=True)
        for name in ['ngram-results.csv', 'ngram-corpus.txt', 'ngram.json']:
            (output / name).write_bytes((temp / name).read_bytes())
        (output / 'validation.json').write_text(json.dumps(checks, indent=2) + '\n')
        print('PASS: all 20 corpus hashes and both supplied output files match exactly.')

if __name__ == '__main__':
    main()
