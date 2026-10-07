"""Extract only executable/JSON attachments for byte-bound independent replay."""
from pathlib import Path
import hashlib, json, subprocess, sys, datetime
BASE = Path(__file__).resolve().parent
TEXT = (BASE / 'prompt.md').read_text(encoding='utf-8')
DEST = BASE / 'replay'
DEST.mkdir(exist_ok=True)
PYTHON = Path('C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe')
names = ['actual_N_interval_evaluation_v3.py', 'actual_N_interval_evaluation_v3.json',
         'certify_complex_dipole.py', 'complex_dipole_certificate.json',
         'exact_angular_checks.py', 'exact_angular_checks.json']
bindings = []
for name in names:
    header = '# Complete accompanying file: ' + name
    assert TEXT.count(header) == 1, (name, TEXT.count(header))
    start = TEXT.index(header) + len(header)
    fence = TEXT.index('```', start)
    begin = TEXT.index('\n', fence) + 1
    end = TEXT.index('\n```', begin)
    raw = (TEXT[begin:end] + '\n').encode('utf-8')
    target = DEST / (name if name.endswith('.py') else 'supplied_' + name)
    assert not target.exists(), target
    target.write_bytes(raw)
    bindings.append({'name':name,'attachment_sha256_lf':hashlib.sha256(raw).hexdigest(),
                     'replay_source':target.name,'normalization':'prompt text LF, one final newline'})
(DEST/'source_bindings.json').write_text(json.dumps({'prompt_sha256':hashlib.sha256((BASE/'prompt.md').read_bytes()).hexdigest(),'files':bindings},indent=2)+'\n',encoding='utf-8')
metadata = []
for name in ['certify_complex_dipole.py', 'exact_angular_checks.py', 'actual_N_interval_evaluation_v3.py']:
    command = [str(PYTHON), '-X', 'utf8', str(DEST/name)]
    if name == 'certify_complex_dipole.py':
        command += ['--output', str(DEST/'complex_dipole_certificate.fresh.json')]
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    print('START ' + name, flush=True)
    with (DEST/(name+'.stdout.log')).open('wb') as out, (DEST/(name+'.stderr.log')).open('wb') as err:
        result = subprocess.run(command, cwd=DEST, stdout=out, stderr=err)
    metadata.append({'source':name,'command':command,'start_utc':started,'exit_code':result.returncode,'end_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()})
    (DEST/'execution.json').write_text(json.dumps(metadata,indent=2)+'\n',encoding='utf-8')
    print('EXIT ' + name + ': ' + str(result.returncode), flush=True)
    if result.returncode:
        print((DEST/(name+'.stderr.log')).read_text(encoding='utf-8'), flush=True)
        sys.exit(result.returncode)
