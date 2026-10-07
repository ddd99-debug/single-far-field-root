"""Replay user-supplied certificates without modifying their source directories."""
from pathlib import Path
import datetime, hashlib, json, shutil, subprocess, sys, time

BASE = Path(__file__).resolve().parent
WORKSPACE = BASE.parents[1]
RELAY = WORKSPACE.parents[1]
REPLAY = BASE / 'replay'
REPLAY.mkdir(exist_ok=True)
SOURCES = [
    RELAY / 'continuation_007/actual_defect_attack/actual_N_interval_evaluation_v3.py',
    RELAY / 'continuation_006/shape_incidence_continuation/certify_complex_dipole.py',
    RELAY / 'continuation_006/second_order_independent_attack/exact_angular_checks.py',
]
SUPPLIED = [
    SOURCES[0].with_suffix('.json'),
    SOURCES[1].with_name('complex_dipole_certificate.json'),
    SOURCES[2].with_suffix('.json'),
]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
manifest = {'started_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
            'interpreter': sys.executable, 'python': sys.version,
            'RH_MODE': 'AUDIT_RH', 'prior_verdict_used': False, 'runs': []}
for supplied in SUPPLIED:
    target = REPLAY / ('supplied_' + supplied.name)
    if target.exists(): raise FileExistsError(target)
    shutil.copyfile(supplied, target)
for source in SOURCES:
    target = REPLAY / source.name
    if target.exists(): raise FileExistsError(target)
    shutil.copyfile(source, target)
    assert sha(source) == sha(target)
    if source.name == 'actual_N_interval_evaluation_v3.py':
        assert sha(target) == '39d849b6bc9dbf63d9b90aba8cd09101b30dd82c15fd8d6c3ccad1093ba6e74b'
    command = [sys.executable, '-X', 'utf8', str(target)]
    started = time.monotonic()
    with (REPLAY/(source.name+'.stdout.log')).open('wb') as out, (REPLAY/(source.name+'.stderr.log')).open('wb') as err:
        result = subprocess.run(command, cwd=REPLAY, stdout=out, stderr=err)
    entry = {'source': str(source), 'replay_source': str(target), 'sha256': sha(target),
             'command': command, 'exit_code': result.returncode, 'seconds': time.monotonic()-started}
    manifest['runs'].append(entry)
    (BASE/'replay_manifest.json').write_text(json.dumps(manifest, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(entry), flush=True)
manifest['finished_utc'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
(BASE/'replay_manifest.json').write_text(json.dumps(manifest, indent=2)+'\n', encoding='utf-8')
