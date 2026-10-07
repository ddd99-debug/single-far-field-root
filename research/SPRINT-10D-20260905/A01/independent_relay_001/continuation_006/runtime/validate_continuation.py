"""Read-only c006 publication integrity check of actual Git blobs, not mathematics.

Run after all intended files, including BOTH checksum manifests, are staged:
  python -B validate_continuation.py --tree index --expected-head <old HEAD>
Run after the authorized commit:
  python -B validate_continuation.py --tree HEAD --expected-head <new HEAD>

Only stdout is written. Untracked/ignored files never count as published.
The root manifest excludes only itself; the c006 manifest excludes only
itself. The root manifest DOES include c006/CHECKSUMS.sha256. This avoids
self-checksum cycles without exempting the validator or any output file.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys


BASE_COMMIT = '3b420c22594b469f8ada25526c367f50263ac9ad'
BASE_COUNT = 1357
RELAY_PATH = 'research/SPRINT-10D-20260905/A01/independent_relay_001'
CONTINUATION = 'continuation_006'
ROLLING = frozenset({'.gitattributes', 'CHECKSUMS.sha256', 'PR_BODY.md',
                     'RESULT.md', 'RESUME.md', 'VERIFICATION_INDEX.md'})
RECOVERED_LOGS = {
    'continuation_005/boundary_critical_curve_attack/arb_newton.log':
        ('6227551aa82dcefc71ca4cfc9572a34af4c67766d0f0f809c87192f2988ee12e', 3738),
    'continuation_005/boundary_critical_curve_attack/new_region_scan.log':
        ('e2eaec97b7664df88c3d610168c20bf32a582793d705be88fea5dd9914f58e40', 3221),
    'continuation_005/boundary_critical_curve_attack/phase_newton.log':
        ('c4ecdbc63f32c1d7724a123222150443866e71e4ba1be44a1c1cceed96a4b76f', 2614),
}
SHA256 = re.compile(r'[0-9a-f]{64}\Z')
OID = re.compile(r'[0-9a-f]{40}(?:[0-9a-f]{24})?\Z')


class ValidationError(Exception):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValidationError(message)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def safe_path(name: str) -> str:
    require(isinstance(name, str) and bool(name), 'empty or non-string path')
    require(not any(ord(c) < 32 or ord(c) == 127 for c in name),
            'control character in publication path')
    require('\\' not in name and ':' not in name and not name.startswith('/'),
            f'non-relative POSIX path: {name!r}')
    require(all(part not in ('', '.', '..') for part in name.split('/')),
            f'non-canonical path: {name!r}')
    require(PurePosixPath(name).as_posix() == name, f'non-canonical path: {name!r}')
    return name


def text(data: bytes, label: str) -> str:
    try:
        return data.decode('utf-8-sig')
    except UnicodeDecodeError as exc:
        raise ValidationError(f'not UTF-8: {label}') from exc


def json_data(data: bytes, label: str):
    def unique_object(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, f'duplicate JSON key in {label}: {key}')
            result[key] = value
        return result
    try:
        return json.loads(text(data, label), object_pairs_hook=unique_object)
    except json.JSONDecodeError as exc:
        raise ValidationError(f'invalid JSON in {label}: {exc}') from exc


def hash_rows(rows, path_key: str, label: str) -> dict[str, str]:
    require(isinstance(rows, list), f'{label}: files must be a list')
    result = {}
    for row in rows:
        require(isinstance(row, dict), f'{label}: non-object row')
        name = safe_path(row[path_key])
        value = row['sha256']
        require(isinstance(value, str) and bool(SHA256.fullmatch(value)),
                f'{label}: invalid SHA256 for {name}')
        require(name not in result, f'{label}: duplicate path {name}')
        result[name] = value
    return result


def checksum_rows(data: bytes, label: str) -> dict[str, str]:
    rows = {}
    for line_number, line in enumerate(text(data, label).splitlines(), 1):
        require(bool(line), f'{label}:{line_number}: blank checksum line')
        require(len(line) >= 67 and line[64:66] == '  ',
                f'{label}:{line_number}: expected SHA256, two spaces, path')
        value, name = line[:64], safe_path(line[66:])
        require(bool(SHA256.fullmatch(value)), f'{label}:{line_number}: bad SHA256')
        require(name not in rows, f'{label}: duplicate checksum path {name}')
        rows[name] = value
    require(bool(rows), f'{label}: empty checksum inventory')
    return rows


@dataclass(frozen=True)
class Entry:
    mode: str
    oid: str
    kind: str = 'blob'


def parse_entries(raw: bytes, source: str) -> dict[str, Entry]:
    result = {}
    folded = set()
    for record in raw.split(b'\0'):
        if not record:
            continue
        header, sep, path_bytes = record.partition(b'\t')
        require(bool(sep), f'malformed Git {source} entry')
        fields = header.decode('ascii').split()
        require(len(fields) == 3, f'malformed Git {source} header')
        if source == 'index':
            mode, oid, stage = fields
            require(stage == '0', 'unmerged Git index entry: ' + text(path_bytes, 'path'))
            kind = 'commit' if mode == '160000' else 'blob'
        else:
            mode, kind, oid = fields
        name = safe_path(text(path_bytes, 'Git path'))
        require(bool(OID.fullmatch(oid)) and set(oid) != {'0'}, f'invalid Git object: {name}')
        require(name not in result and name.casefold() not in folded,
                f'duplicate or case-colliding Git path: {name}')
        folded.add(name.casefold())
        result[name] = Entry(mode, oid, kind)
    return result


class Git:
    def __init__(self, repo: Path):
        self.repo = repo
        self.env = dict(os.environ, GIT_OPTIONAL_LOCKS='0', GIT_NO_REPLACE_OBJECTS='1')

    def run(self, *args: str, data: bytes | None = None) -> bytes:
        proc = subprocess.run(['git', *args], cwd=self.repo, env=self.env,
                              input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        require(proc.returncode == 0,
                'git ' + ' '.join(args) + ': ' + proc.stderr.decode('utf-8', 'replace').strip())
        return proc.stdout

    def head(self) -> str:
        return self.run('rev-parse', '--verify', 'HEAD^{commit}').decode('ascii').strip()

    def tree(self, commit: str) -> tuple[dict[str, Entry], bytes]:
        raw = self.run('ls-tree', '-r', '-z', '--full-tree', commit)
        return parse_entries(raw, 'tree'), raw

    def index(self) -> tuple[dict[str, Entry], bytes]:
        raw = self.run('ls-files', '--stage', '-z')
        # Intent-to-add entries are visible to ls-files but not a committable
        # addition. Reject them rather than counting their placeholder blobs.
        visible = self.run('diff', '--cached', '--name-only', '-z', '--ita-visible-in-index')
        invisible = self.run('diff', '--cached', '--name-only', '-z', '--ita-invisible-in-index')
        require(visible == invisible, 'intent-to-add index entries are not a published tree')
        return parse_entries(raw, 'index'), raw

    def blobs(self, entries: list[Entry]) -> dict[str, bytes]:
        ids = sorted({entry.oid for entry in entries})
        raw = self.run('cat-file', '--batch', data=('\n'.join(ids) + '\n').encode('ascii'))
        result = {}
        position = 0
        for expected in ids:
            end = raw.find(b'\n', position)
            require(end >= 0, 'truncated git cat-file header')
            fields = raw[position:end].decode('ascii').split()
            require(len(fields) == 3 and fields[0] == expected and fields[1] == 'blob',
                    f'expected Git blob: {expected}')
            size = int(fields[2])
            position = end + 1
            require(size >= 0 and position + size < len(raw), 'truncated git cat-file body')
            result[expected] = raw[position:position + size]
            position += size
            require(raw[position:position + 1] == b'\n', 'bad git cat-file delimiter')
            position += 1
        require(position == len(raw), 'unexpected trailing git cat-file output')
        return result


def check_manifest(rows: dict[str, str], actual: dict[str, bytes], label: str) -> None:
    expected = set(actual) - {'CHECKSUMS.sha256'}
    require(set(rows) == expected,
            f'{label}: actual tree differs from intended inventory; '
            f'missing={sorted(set(rows)-expected)[:12]}, extra={sorted(expected-set(rows))[:12]}')
    for name, value in rows.items():
        require(digest(actual[name]) == value, f'{label}: Git blob checksum mismatch: {name}')


def validate(args) -> dict:
    relay = Path(__file__).resolve().parents[2]
    repo_raw = subprocess.check_output(['git', 'rev-parse', '--show-toplevel'], cwd=relay)
    repo = Path(repo_raw.decode('utf-8').strip()).resolve()
    require(relay.relative_to(repo).as_posix() == RELAY_PATH, 'validator is outside the prescribed relay')
    git = Git(repo)
    head_before = git.head()
    if args.expected_head is not None:
        require(bool(OID.fullmatch(args.expected_head)), '--expected-head must be a full commit OID')
        require(head_before == args.expected_head, 'HEAD does not match --expected-head')
    require(git.run('rev-parse', '--verify', BASE_COMMIT + '^{commit}').decode().strip() == BASE_COMMIT,
            'pinned baseline commit is unavailable')
    base_entries, _ = git.tree(BASE_COMMIT)
    entries, selected_raw = git.index() if args.tree == 'index' else git.tree(head_before)
    prefix = RELAY_PATH + '/'
    selected = {p[len(prefix):]: e for p, e in entries.items() if p.startswith(prefix)}
    baseline = {p[len(prefix):]: e for p, e in base_entries.items() if p.startswith(prefix)}
    require(len(baseline) == BASE_COUNT, 'actual pinned Git baseline is not 1357 relay files')
    require(not any('.runtime' in [s.casefold() for s in p.split('/')] for p in entries),
            'private .runtime content exists in the selected Git tree')
    for name, entry in {**baseline, **selected}.items():
        require(entry.kind == 'blob' and entry.mode in ('100644', '100755'),
                f'publication path is not a regular Git file: {name}')
    changed = {p for p in set(base_entries) | set(entries) if base_entries.get(p) != entries.get(p)}
    require(all(p.startswith(prefix) for p in changed), 'changes outside the authorized relay')
    require(not (set(base_entries) - set(entries)), 'a previously published Git path was deleted')
    for name, old in baseline.items():
        new = selected.get(name)
        require(new is not None, f'baseline file missing: {name}')
        require(new.mode == old.mode, f'baseline file mode changed: {name}')
        if name not in ROLLING:
            require(new == old, f'immutable baseline file changed: {name}')
    blob_data = git.blobs(list(baseline.values()) + list(selected.values()))
    published = {p: blob_data[e.oid] for p, e in selected.items()}
    base_bytes = {p: blob_data[e.oid] for p, e in baseline.items()}

    def load(name):
        require(name in published, f'required artifact is not in selected Git tree: {name}')
        return json_data(published[name], name)

    baseline_record = load(CONTINUATION + '/runtime/PUBLISHED_BASELINE.json')
    require(baseline_record['commit'] == BASE_COMMIT, 'baseline record commit mismatch')
    frozen = hash_rows(baseline_record['files'], 'path', 'PUBLISHED_BASELINE')
    require(set(frozen) == set(baseline) and len(frozen) == BASE_COUNT,
            'baseline record is not the complete actual pinned Git tree inventory')
    for name, value in frozen.items():
        require(digest(base_bytes[name]) == value, f'baseline record hash is not Git baseline: {name}')
        if name not in ROLLING:
            require(digest(published[name]) == value, f'frozen baseline digest changed: {name}')
    rolling = load(CONTINUATION + '/runtime/ROLLING_CONTROLLER_FILES.json')['allowed_modified_existing_files']
    require(isinstance(rolling, list) and len(rolling) == 6 and set(rolling) == ROLLING,
            'rolling exceptions must be exactly the six prescribed files')
    snapshot_prefix = CONTINUATION + '/baseline_controller/'
    snapshots = {p[len(snapshot_prefix):] for p in published if p.startswith(snapshot_prefix)}
    require(snapshots == ROLLING, 'baseline_controller must contain exactly the six rolling snapshots')
    for name in ROLLING:
        require(published[snapshot_prefix + name] == base_bytes[name],
                f'rolling snapshot differs from original Git baseline: {name}')

    correction = load(CONTINUATION + '/runtime/INVENTORY_CORRECTION.json')
    require(correction['commit'] == BASE_COMMIT and correction['actual_preceding_published_files'] == 1357
            and correction['preceding_local_inventory_including_three_untracked_numeric_logs'] == 1360,
            'inventory correction baseline/count mismatch')
    logs = correction['retained_frozen_numeric_outputs_to_publish_unchanged']
    require(hash_rows(logs, 'path', 'INVENTORY_CORRECTION') == {p: v[0] for p, v in RECOVERED_LOGS.items()},
            'recovered numeric logs do not match the three frozen hashes')
    require({r['path']: r['bytes'] for r in logs} == {p: v[1] for p, v in RECOVERED_LOGS.items()},
            'recovered numeric log byte counts differ from frozen values')
    for name, (value, size) in RECOVERED_LOGS.items():
        require(name not in baseline, f'recovered log was unexpectedly already in baseline: {name}')
        require(name in published, f'previously ignored numeric log still not published: {name}')
        require(len(published[name]) == size and digest(published[name]) == value,
                f'recovered numeric log changed: {name}')

    continuation_prefix = CONTINUATION + '/'
    current = {p[len(continuation_prefix):]: data for p, data in published.items()
               if p.startswith(continuation_prefix)}
    manifests = [('CHECKSUMS.sha256', published), (CONTINUATION + '/CHECKSUMS.sha256', current)]
    manifest_counts = {}
    for name, scope in manifests:
        require(name in published, f'checksum manifest not in selected tree: {name}')
        local = relay / name
        require(local.is_file() and local.read_bytes() == published[name],
                f'local intended checksum manifest differs from selected Git blob: {name}')
        rows = checksum_rows(published[name], name)
        check_manifest(rows, scope, name)
        manifest_counts[name] = len(rows)
    if args.expected_public_files is not None:
        require(len(published) == args.expected_public_files, 'public count differs from explicit expected count')
    if args.expected_continuation_files is not None:
        require(len(current) == args.expected_continuation_files,
                'c006 count differs from explicit expected count')

    export_count = 0
    for name, data in published.items():
        parts = name.split('/')
        is_inventory = name == 'EXPORT_INVENTORY.json' or (
            len(parts) == 2 and parts[0].startswith('continuation_') and parts[1] == 'EXPORT_INVENTORY.json')
        if not is_inventory:
            continue
        parent = name.rpartition('/')[0]
        record = json_data(data, name)
        rows = hash_rows(record['files'], 'export', name)
        for export, value in rows.items():
            target = (parent + '/' if parent else '') + export
            require(target in published and digest(published[target]) == value,
                    f'export inventory does not match actual Git blob: {target}')
            export_count += 1
        for row in record['files']:
            source = safe_path(row['source_relative_to_relay'])
            if source in published:
                require(digest(published[source]) == row['sha256'], f'public source/export mismatch: {source}')
            # Private source references are provenance, not published files.
            # Their local existence is never counted as Git publication.

    for name, _ in manifests:
        require((relay / name).read_bytes() == published[name],
                f'local intended checksum manifest changed during validation: {name}')
    require(git.head() == head_before, 'HEAD changed during validation; rerun on a stable target')
    if args.tree == 'index':
        _, ending_raw = git.index()
        require(ending_raw == selected_raw, 'Git index changed during validation; rerun')
    return {
        'status': 'PASS_PUBLICATION_INTEGRITY',
        'validation_scope': 'actual Git tree inventory and immutable-byte preservation only',
        'mathematical_goal_verdict': 'NOT_ASSESSED',
        'tree': args.tree,
        'head_observed': head_before,
        'baseline_commit': BASE_COMMIT,
        'selected_git_entries_sha256': digest(selected_raw),
        'published_relay_files': len(published),
        'published_continuation_files': len(current),
        'root_checksum_rows': manifest_counts['CHECKSUMS.sha256'],
        'continuation_checksum_rows': manifest_counts[CONTINUATION + '/CHECKSUMS.sha256'],
        'self_checksum_exclusions': ['CHECKSUMS.sha256', CONTINUATION + '/CHECKSUMS.sha256 (local scope only)'],
        'baseline_actual_git_files': len(baseline),
        'immutable_baseline_files_preserved': BASE_COUNT - len(ROLLING),
        'rolling_baseline_snapshots_verified': len(ROLLING),
        'rolling_files_actually_changed': sorted(p for p in ROLLING if selected[p] != baseline[p]),
        'previously_ignored_numeric_logs_now_in_tree': len(RECOVERED_LOGS),
        'new_relay_files_vs_baseline': len(set(selected) - set(baseline)),
        'export_inventory_rows_bound_to_git_blobs': export_count,
        'untracked_files_counted_as_published': 0,
        'private_runtime_paths_in_tree': 0,
        'local_intended_manifests_match_selected_tree': True,
        'git_mutations_performed': False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--tree', required=True, choices=('index', 'HEAD'))
    parser.add_argument('--expected-head', help='optional full commit OID; pins the observed HEAD')
    parser.add_argument('--expected-public-files', type=int, help='optional exact total relay file count')
    parser.add_argument('--expected-continuation-files', type=int, help='optional exact c006 file count')
    args = parser.parse_args()
    try:
        for value in (args.expected_public_files, args.expected_continuation_files):
            require(value is None or value > 0, 'expected file counts must be positive')
        report = validate(args)
        code = 0
    except (ValidationError, OSError, KeyError, TypeError, ValueError, subprocess.CalledProcessError) as exc:
        report = {'status': 'FAIL_PUBLICATION_INTEGRITY', 'tree': args.tree,
                  'mathematical_goal_verdict': 'NOT_ASSESSED', 'error': str(exc)}
        code = 1
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return code


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    raise SystemExit(main())
