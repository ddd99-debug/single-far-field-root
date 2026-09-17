#!/usr/bin/env python3
"""Finite foreground replay of the round11 inner-phase certificate.

Only reads declared inputs and writes into a fresh output directory. No network,
publication, installation, old research main, density fit, or local RH operation.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

NODE_BLOCKS = [(0,64),(64,64),(128,64),(192,64),(256,32),(288,32),
               (320,32),(352,32),(384,32),(416,32),(448,32),(480,32),(512,1)]
FOURIER_BLOCKS = [(i, min(64, 515-i)) for i in range(0,515,64)]

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--web-root', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    web, out = args.web_root.resolve(), args.out.resolve()
    code = Path(__file__).resolve().parent
    if not web.is_dir():
        parser.error('--web-root must be an existing restored WEB directory')
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        parser.error('--out must be absent or an empty directory')
    if out == web or out in web.parents:
        parser.error('--out must not be the WEB root or one of its ancestors')
    out.mkdir(parents=True, exist_ok=True)
    bounds = out / 'domain' / 'inner_domain_certificate.json'
    common = ['--web-root', str(web)]
    stages = [('domain', 'certify_inner_domain.py', common)]
    for start, count in NODE_BLOCKS:
        tag = f'nodes_{start:04d}_{start+count-1:04d}'
        stages.append((tag, 'certify_inner_nodes.py', common +
                       ['--bounds', str(bounds), '--start', str(start), '--count', str(count)]))
    for start, count in FOURIER_BLOCKS:
        tag = f'fourier_{start:03d}_{start+count-1:03d}'
        stages.append((tag, 'certify_inner_fourier.py', common +
                       ['--bounds', str(bounds), '--nodes-root', str(out),
                        '--start', str(start), '--count', str(count)]))
    stages.extend([
        ('acceptance', 'assemble_inner_acceptance.py', common +
         ['--bounds', str(bounds), '--nodes-root', str(out), '--fourier-root', str(out)]),
        ('identities', 'verify_identities.py', [])])
    journal = {'campaign_id': 'WEB-B01-GOAL20B-20260916', 'campaign_round': 11,
               'scope': 'SAME_AUTHOR_COMPONENT_REPLAY_NOT_INDEPENDENT_PDE_AUDIT',
               'web_root': str(web), 'stages': [], 'complete': False,
               'publication_performed': False, 'local_RH_action': 'NONE'}
    for tag, script, argv in stages:
        command = [sys.executable, str(code/script), *argv, '--out', str(out/tag)]
        print('RUN', tag, flush=True)
        with (out/(tag+'.stdout')).open('wb') as stdout, (out/(tag+'.stderr')).open('wb') as stderr:
            try:
                result = subprocess.run(command, stdout=stdout, stderr=stderr, check=False)
                exit_code = result.returncode
            except OSError as exc:
                stderr.write((str(exc)+'\n').encode())
                exit_code = 127
        (out/(tag+'.exitcode')).write_text(str(exit_code)+'\n')
        journal['stages'].append({'tag': tag, 'command': command, 'exit_code': exit_code,
          'source_sha256': hashlib.sha256((code/script).read_bytes()).hexdigest()})
        (out/'REPLAY_EXECUTION.json').write_text(json.dumps(journal, indent=2)+'\n')
        if exit_code != 0:
            print(f'STOP {tag}: exit {exit_code}; see recorded logs', file=sys.stderr)
            return 1
    journal['complete'] = True
    (out/'REPLAY_EXECUTION.json').write_text(json.dumps(journal, indent=2)+'\n')
    print('COMPLETE_FIXED_TRIAL_INNER_PHASE_REPLAY; FULL_SCHUR_AND_F_ZERO_NOT_CERTIFIED')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
