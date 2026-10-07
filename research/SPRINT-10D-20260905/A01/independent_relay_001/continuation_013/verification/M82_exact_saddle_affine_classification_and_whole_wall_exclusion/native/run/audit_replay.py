"""Read-only frozen-packet validation and a new private exact replay. Stdlib only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import subprocess
import sys

HERE = Path(__file__).resolve().parent
WORKSPACE = HERE.parents[1]
AUTHOR = WORKSPACE.parent / 'c013_saddle_exploration'
PYTHON = Path('C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe')
EXPECTED = '''76aaab3e25b291a18a6a7e867fad20125c7f647fdc411a95d8b14b313591b3a0  check_saddle.py
858f55fc3627430a8a1482c813817f9adf38cb692281d4edb2819f80befc582a  CHECKS.json
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  CHECKS.stderr.txt
858f55fc3627430a8a1482c813817f9adf38cb692281d4edb2819f80befc582a  CHECKS.stdout.json
28af9218a6280146a0115c8bbc0517aa3c8448eead2781f105a23a14afe85712  FAILURES_AND_LIMITS.md
3e5094847c96abe864427cd32a7bd52ab8f588de3b809a2090b75f467e81be54  freeze_packet.py
c75dedbecac06714f676b521999ea658eb32c789bf71fc25d12249fc25e2be6d  PROOF.md
abc74d856ed28249e350dd677c9e554d06207f675136971a932b3354de03fb81  RESULT.md
1a4e29f7e13e173710322386265b7ceebe4422623969d3876fdf03b07d3729c3  RESUME.md
70a03eeed956a9ffccfc9c91ae33f2225872bed3a8932058295bc189820b4127  run_checks.py
4e269b6a623f369f4eab64a0941e08f0cb77ebaaa9dec168a9e1a207ddfccbb2  RUN_RECORD.json
1798b3b442e40229befa25abfd1f6ca15316fad724b34ba91ec7b54052fca480  SOURCES_AND_SCOPE.md
75fc142cfc8f8645a643e7fe9dde721abcb738d80e901eda0b4c6d38dbde333f  STATEMENT.md
'''

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def write_new(path, raw):
    with path.open('xb') as stream:
        stream.write(raw)

def json_new(path, value):
    write_new(path, (json.dumps(value, indent=2, ensure_ascii=False) + '\n').encode())

def capture(name, command, cwd):
    start = datetime.now(timezone.utc).isoformat()
    proc = subprocess.run(command, cwd=cwd, capture_output=True)
    write_new(HERE / (name + '.stdout.txt'), proc.stdout)
    write_new(HERE / (name + '.stderr.txt'), proc.stderr)
    record = {'command': command, 'cwd': str(cwd), 'started_at_utc': start,
              'finished_at_utc': datetime.now(timezone.utc).isoformat(),
              'exit_code': proc.returncode, 'stdout_bytes': len(proc.stdout),
              'stderr_bytes': len(proc.stderr), 'stdout_sha256': sha(proc.stdout),
              'stderr_sha256': sha(proc.stderr)}
    json_new(HERE / (name + '.run.json'), record)
    assert proc.returncode == 0, record
    assert not proc.stderr, record
    return record

def main():
    assert PYTHON.is_file()
    assert Path(sys.executable).resolve() == PYTHON.resolve()
    assert not sys.flags.optimize, 'Assertions must execute'
    manifest = (AUTHOR / 'CHECKSUMS.sha256').read_bytes()
    assert manifest == EXPECTED.encode(), 'Supplied author manifest differs'
    names = []
    records = []
    for line in EXPECTED.splitlines():
        expected, name = line.split('  ', 1)
        raw = (AUTHOR / name).read_bytes()
        assert sha(raw) == expected, name
        names.append(name)
        records.append({'name': name, 'bytes': len(raw), 'sha256': expected})
    assert len(names) == 13 and len(set(names)) == 13
    assert {p.relative_to(AUTHOR).as_posix() for p in AUTHOR.rglob('*') if p.is_file()} == set(names + ['CHECKSUMS.sha256'])
    snapshot = HERE / 'frozen_input'
    replay = HERE / 'exact_replay'
    snapshot.mkdir(exist_ok=False)
    replay.mkdir(exist_ok=False)
    for name in names + ['CHECKSUMS.sha256']:
        write_new(snapshot / name, (AUTHOR / name).read_bytes())
    for name in ['check_saddle.py', 'run_checks.py']:
        write_new(replay / name, (snapshot / name).read_bytes())
    freeze = capture('freeze_check', [str(PYTHON), '-B', str(snapshot / 'freeze_packet.py'), '--check'], snapshot)
    run = capture('exact_replay', [str(PYTHON), '-B', str(replay / 'run_checks.py')], replay)
    actual = (replay / 'CHECKS.json').read_bytes()
    assert actual == (replay / 'CHECKS.stdout.json').read_bytes() == (snapshot / 'CHECKS.json').read_bytes()
    assert not (replay / 'CHECKS.stderr.txt').read_bytes()
    cert = json.loads(actual)
    counts = {'truncation_cases': 45, 'exact_polynomial_assertions': 270,
              'angular_Taylor_coefficients': 8775, 'disk_moment_coefficients': 273,
              'next_system_cases': 5}
    assert cert['counts'] == counts and cert['all_checks_passed']
    for record in records:
        assert sha((AUTHOR / record['name']).read_bytes()) == record['sha256']
    assert (AUTHOR / 'CHECKSUMS.sha256').read_bytes() == manifest
    report = {'run_id': '20260909T114900Z_75fc142cfc8f', 'RH_MODE': 'AUDIT_RH',
              'python': str(PYTHON), 'python_version': sys.version, 'optimization': sys.flags.optimize,
              'original_packet_read_only': True, 'original_manifest_unchanged': True,
              'exact_original_file_set': True, 'original_manifest_rows': 13,
              'original_manifest_sha256': sha(manifest), 'files': records,
              'freeze_check': freeze, 'replay': run, 'counts': counts,
              'output_byte_identical_to_author': True,
              'scope': 'Finite exact checks corroborate identities only; analytic audit separately decides the theorem.'}
    json_new(HERE / 'REPRODUCTION.json', report)
    print(json.dumps({'reproduction': 'passed', 'counts': counts, 'stdout_bytes': len(actual),
                      'stdout_sha256': sha(actual), 'original_packet_unchanged': True}))

if __name__ == '__main__':
    main()
