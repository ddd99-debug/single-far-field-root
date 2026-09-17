#!/usr/bin/env python3
"""Finite synchronous replay of GOAL20B round06. No networking or publication.

All dependencies are checked by the child acceptance programs. This wrapper
never edits them; it requires an empty output directory and performs no old
research workflow, root search, density fit, or local RH action.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

RANGES = [(0,32),(32,32),(64,32),(96,32),(128,64),(192,64),
          (256,32),(288,32),(320,32),(352,32),(384,32),(416,32),
          (448,32),(480,32),(512,1)]

def digest(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--web-root', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    web, out = args.web_root.resolve(), args.out.resolve()
    code = Path(__file__).resolve().parent
    if not web.is_dir():
        parser.error('--web-root must contain the declared existing inputs')
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        parser.error('--out must not exist or must be an empty directory')
    out.mkdir(parents=True, exist_ok=True)
    blocks = out/'direct_blocks'
    blocks.mkdir()
    executions = []
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    env.pop('TRACE_NODE_EVAL', None)
    def run(label: str, program: str, params: list[str]) -> None:
        cmd = [sys.executable, str(code/program), *params]
        with (out/(label+'.stdout')).open('wb') as stdout, (out/(label+'.stderr')).open('wb') as stderr:
            result = subprocess.run(cmd, stdout=stdout, stderr=stderr, env=env, check=False)
        executions.append({'label': label, 'argv': cmd, 'exit_code': result.returncode})
        (out/'EXECUTIONS.json').write_text(json.dumps(executions, indent=2)+'\n', encoding='utf-8')
        if result.returncode:
            raise RuntimeError(f'{label} failed; inspect the retained stderr; no completion receipt written')
        print(label+' completed', flush=True)
    for start, count in RANGES:
        label = f'nodes_{start:04d}_{start+count-1:04d}'
        dest = out/'node_batches'/label
        run(label, 'certify_outer_nodes.py', ['--web-root',str(web),'--start',str(start),'--count',str(count),'--out',str(dest)])
        shutil.copyfile(dest/'outer_node_certificate.json', blocks/(label+'.json'))
    run('merge', 'merge_reflected_nodes.py', ['--web-root',str(web),'--blocks',str(blocks),'--out',str(out/'assembled')])
    run('row', 'certify_node_data_channel.py', ['--web-root',str(web),'--nodes',str(out/'assembled/all_outer_nodes.json'),'--out',str(out/'row')])
    run('quad', 'certify_finite_outer_quadrature.py', ['--web-root',str(web),'--row-certificate',str(out/'row/node_data_channel.json'),'--out',str(out/'quad')])
    run('identities', 'verify_node_identities.py', ['--out',str(out/'identities')])
    final = ['assembled/all_outer_nodes.json','row/node_data_channel.json',
             'quad/finite_outer_quadrature.json','identities/identity_checks.json']
    receipt = {'scope':'SAME_AUTHOR_NUMERICAL_REPLAY_ONLY_NOT_PDE_AUDIT',
               'direct_node_evaluations':513,'reflected_node_labels':511,
               'commands_actually_completed':len(executions),
               'outputs':[{'path':r,'bytes':(out/r).stat().st_size,'sha256':digest(out/r)} for r in final],
               'publication_performed':False,'local_RH_action':'NONE'}
    (out/'REPLAY_RUN.json').write_text(json.dumps(receipt, indent=2)+'\n', encoding='utf-8')
    print('FINITE_OUTER_EVALUATION_REPLAY_COMPLETE; FULL_PHYSICAL_SCHUR_AND_ZERO_NOT_CERTIFIED')

if __name__ == '__main__':
    main()
