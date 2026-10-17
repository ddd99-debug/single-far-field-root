"""Publish/read back a fixed R004 commit, recording actual subprocess returns."""
import argparse
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
REPO = R.parents[4]
BRANCH = 'root/cb2d-r004-20261016'
parser = argparse.ArgumentParser()
parser.add_argument('stage', choices=['research', 'closure'])
parser.add_argument('action', choices=['push', 'readback'])
args = parser.parse_args()
label = args.stage.upper()+'_'+args.action.upper()
publication = json.loads((R/(args.stage.upper()+'_PUBLICATION.json')).read_text())
commit = publication[args.stage+'_commit']
head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=REPO).decode().strip()
assert head == commit and len(commit) == 40
assert subprocess.check_output(['git', 'branch', '--show-current'], cwd=REPO).decode().strip() == BRANCH
response_path = R/(label+'_RESPONSE.json')
assert not response_path.exists(), 'Inspect existing actual response; do not overwrite.'

def wsl_path(path):
    path = path.resolve()
    assert path.drive.upper() == 'G:'
    return '/mnt/g/'+str(path)[3:].replace('\\', '/')

if args.action == 'push':
    command = ['wsl', '-e', 'git', '-C', '/mnt/g/CB2D-R001-20261016',
        '-c', 'credential.helper=', '-c', 'credential.helper=!gh auth git-credential',
        'push', 'origin', 'HEAD:refs/heads/'+BRANCH]
else:
    paths = R/('PUBLICATION_PATHS.txt' if args.stage == 'research' else 'CLOSURE_PATHS.txt')
    output = R.parent/'delivery/REMOTE_READBACK.json' if args.stage == 'research' else R/'FINAL_CLOSURE_READBACK.json'
    assert not output.exists(), 'Preserve and inspect existing readback before retry.'
    command = ['wsl', '-e', 'python3', wsl_path(R/'remote_readback.py'), commit,
               wsl_path(paths), wsl_path(output)]
request = {'saved_before_dispatch_at_utc': datetime.now(timezone.utc).isoformat(),
    'round': 'CB2D-R004', 'stage': args.stage, 'action': args.action,
    'fixed_commit': commit, 'branch': BRANCH, 'argv': command,
    'scope': 'Existing independent R004 branch only; no force, no merge, no PR.'}
(R/(label+'_REQUEST.json')).write_text(json.dumps(request, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
started = datetime.now(timezone.utc).isoformat()
proc = subprocess.Popen(command, cwd=REPO, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
chunks = []
for line in iter(proc.stdout.readline, b''):
    chunks.append(line)
    print(line.decode('utf-8', errors='replace').rstrip(), flush=True)
code = proc.wait()
response = {'started_at_utc': started, 'finished_at_utc': datetime.now(timezone.utc).isoformat(),
    'argv': command, 'returncode': code,
    'stdout_and_stderr': b''.join(chunks).decode('utf-8', errors='replace')}
response_path.write_text(json.dumps(response, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
raise SystemExit(code)
