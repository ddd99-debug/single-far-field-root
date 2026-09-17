#!/usr/bin/env python3
"""Finite foreground replay of GOAL20B round14; no network or publication."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--web-root', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    root, out = args.web_root.resolve(), args.out.resolve()
    code = Path(__file__).resolve().parent
    if out.exists() and any(out.iterdir()):
        raise FileExistsError(f'Replay output must be empty: {out}')
    manifest = json.loads((code.parent / 'INPUT_FILES.json').read_text())
    for item in manifest['files']:
        path = root / item['web_relative_path']
        if not path.is_file():
            raise FileNotFoundError(path)
        if path.stat().st_size != item['bytes'] or sha(path) != item['sha256']:
            raise ValueError(f'Dependency identity mismatch: {path}')
    out.mkdir(parents=True, exist_ok=True)
    history = []

    def run(name: str, script: str, options: list[str]) -> None:
        command = [sys.executable, str(code / script), *options]
        stdout, stderr = out / (name + '.stdout'), out / (name + '.stderr')
        with stdout.open('wb') as so, stderr.open('wb') as se:
            result = subprocess.run(command, stdout=so, stderr=se, check=False)
        history.append({'stage': name, 'command': command,
                        'exit_code': result.returncode,
                        'stdout_sha256': sha(stdout), 'stderr_sha256': sha(stderr)})
        (out / 'EXECUTIONS.json').write_text(json.dumps(history, indent=2) + '\n')
        print(name, result.returncode, flush=True)
        if result.returncode:
            raise RuntimeError(f'Stage failed; inspect {stderr}')

    for channel, columns in [('inner', 515), ('outer', 516)]:
        for start in range(0, columns, 64):
            count = min(64, columns - start)
            name = f'{channel}_fft_{start:03d}_{start+count-1:03d}'
            run(name, 'primal_coefficients.py', [
                'fourier', '--web-root', str(root), '--channel', channel,
                '--out', str(out / name), '--start', str(start), '--count', str(count)])
    for channel, first, stop in [('inner', 128, 512), ('outer', 131, 896)]:
        for start in range(first, stop, 64):
            count = min(64, stop - start)
            name = f'{channel}_residual_{start:03d}_{start+count-1:03d}'
            run(name, 'primal_coefficients.py', [
                'assemble', '--web-root', str(root), '--channel', channel,
                '--fourier-root', str(out), '--out', str(out / name),
                '--start', str(start), '--count', str(count)])
    run('acceptance', 'certify_full_primal.py', [
        '--web-root', str(root), '--bands-root', str(out), '--out', str(out / 'acceptance')])
    run('identities', 'verify_identities.py', ['--out', str(out / 'identities')])
    numeric = []
    for path in sorted(out.rglob('*.json')):
        if path.name == 'EXECUTIONS.json':
            continue
        numeric.append({'path': path.relative_to(out).as_posix(),
                        'bytes': path.stat().st_size, 'sha256': sha(path)})
    (out / 'OUTPUTS.json').write_text(json.dumps(numeric, indent=2) + '\n')
    print('All finite stages completed. No physical update or phase-feedback acceptance.', flush=True)


if __name__ == '__main__':
    main()
