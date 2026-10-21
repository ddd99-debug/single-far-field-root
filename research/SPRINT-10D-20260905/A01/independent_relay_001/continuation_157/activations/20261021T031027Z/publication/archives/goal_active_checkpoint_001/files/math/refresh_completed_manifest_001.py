"""Refresh the author manifest AFTER the owned serial pipeline completes.

No numerical evaluation, subprocess, permission change, Goal access, or review.
Run only after session54324/PID49588 has returned. --check is read-only.
The pipeline's original pre-final-log manifest is preserved byte-for-byte.
"""
from pathlib import Path
from fractions import Fraction
from datetime import datetime, timezone
import hashlib
import json
import sys

O = Path(__file__).resolve().parent
R = O.parents[1]
LOG = O / 'AUTHOR_SERIAL_PIPELINE_RUN_002.jsonl'


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def read(name):
    return json.loads((O / name).read_text(encoding='utf8'))


def files():
    return sorted(p for p in O.rglob('*') if p.is_file()
                  and '__pycache__' not in p.parts
                  and p.name != 'CHECKSUMS.sha256')


def main():
    assert sys.argv[1:] in ([], ['--check'])
    log_bytes = LOG.read_bytes()
    records = [json.loads(line) for line in log_bytes.splitlines()]
    ready = bool(records and records[-1]['event'] == 'COMPUTATION_FINISHED')
    if not ready:
        if sys.argv[1:] == ['--check']:
            print(json.dumps(dict(status='NOT_READY_NO_WRITES',
                                  last_pipeline_event=records[-1]['event'] if records else None,
                                  required='COMPUTATION_FINISHED and full frozen certificate')))
            return
        raise RuntimeError('Refusing manifest refresh before serial pipeline completion.')

    launch = read('SERIAL_COMPUTATION_LAUNCH_003.json')
    assert all(row['pid'] == launch['pid'] for row in records)
    assert records[0]['event'] == 'START'
    assert records[0]['script_sha256'] == sha_bytes((O / 'serial_full_after_goal_002.py').read_bytes())
    assert not any(row['event'] == 'FAILURE_PRESERVED' for row in records)
    assert any(row['event'] == 'FULL_BOX_STRICT_MARGIN' for row in records)
    certificate = read('FULL_BOX_CERTIFICATE_001.json')
    assert Fraction(*certificate['advertised_strict_margin']) > 0
    assert certificate['combiner_sha256'] == sha_bytes((O / 'combine_full_box_001.py').read_bytes())
    for name, digest in certificate['artifact_sha256'].items():
        target = (O / name).resolve()
        assert target.is_relative_to(O)
        assert sha_bytes(target.read_bytes()) == digest, name
    state = read('STATE_DELTA.json')
    assert state['verdict'] == 'CHECKPOINT'
    assert state['full_box_author_candidate'] is True
    assert state['independent_review'] == 'NONE'
    assert state['advertised_margin'] == certificate['advertised_strict_margin']
    assert LOG.read_bytes() == log_bytes
    if sys.argv[1:] == ['--check']:
        print(json.dumps(dict(status='READY_NO_WRITES',
                              independent_review='NONE',
                              next='Run without --check after owned process exit.')))
        return

    manifest = O / 'CHECKSUMS.sha256'
    old = O / 'CHECKSUMS_PRE_FINAL_LOG_001.sha256'
    if not old.exists():
        with old.open('xb') as out:
            out.write(manifest.read_bytes())
    record = dict(event='POST_COMPLETION_MANIFEST_REFRESH',
                  at=datetime.now(timezone.utc).isoformat(),
                  script_sha256=sha_bytes(Path(__file__).read_bytes()),
                  pipeline_log_sha256=sha_bytes(log_bytes),
                  full_certificate_sha256=sha_bytes((O / 'FULL_BOX_CERTIFICATE_001.json').read_bytes()),
                  prior_manifest_sha256=sha_bytes(old.read_bytes()),
                  numerical_reevaluation=False, independent_review='NONE',
                  verdict='CHECKPOINT', goal_mutated=False)
    (O / 'POST_COMPLETION_MANIFEST_REFRESH_001.json').write_text(
        json.dumps(record, indent=2) + '\n', encoding='utf8')
    paths = files()
    hashes = {p: sha_bytes(p.read_bytes()) for p in paths}
    assert paths == files(), 'File inventory changed during closeout.'
    for p, digest in hashes.items():
        assert sha_bytes(p.read_bytes()) == digest, 'File changed: ' + str(p)
    assert LOG.read_bytes() == log_bytes
    manifest.write_text(''.join(hashes[p] + '  ' + p.relative_to(R).as_posix() + '\n'
                                for p in paths), encoding='utf8')
    print(json.dumps(dict(status='MANIFEST_REFRESHED_AUTHOR_CHECKPOINT',
                          files=len(paths), manifest_sha256=sha_bytes(manifest.read_bytes()),
                          numerical_reevaluation=False, independent_review='NONE')))


if __name__ == '__main__':
    main()
