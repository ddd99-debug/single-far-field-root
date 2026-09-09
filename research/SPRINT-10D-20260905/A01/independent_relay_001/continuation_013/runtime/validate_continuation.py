"""Read-only c013 publication integrity check of actual Git blobs, not mathematics.

Run after all intended files, including BOTH checksum manifests, are staged:
  python -B validate_continuation.py --tree index --expected-head <old HEAD>
Run after the authorized commit:
  python -B validate_continuation.py --tree HEAD --expected-head <new HEAD>

Only stdout is written. Untracked/ignored files never count as published.
Both manifests cover actual physical Git blobs, excluding only themselves
in their own scopes. The root may use explicit fixed-namespace SHA256 pages;
its c013 manifest child and every page are themselves hash-bound. Explicit
lossless JSON descriptors reconstruct original bytes only for provenance
checks, never instead of physical Git inventory or immutable baseline checks.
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


BASE_COMMIT = '3ed669e6997eb62a9a917c302b087b3e50ae11b2'
BASE_COUNT = 5121
RELAY_PATH = 'research/SPRINT-10D-20260905/A01/independent_relay_001'
CONTINUATION = 'continuation_013'
ROLLING = frozenset({'.gitattributes', 'CHECKSUMS.sha256', 'PR_BODY.md',
                     'RESULT.md', 'RESUME.md', 'VERIFICATION_INDEX.md'})
SHA256 = re.compile(r'[0-9a-f]{64}\Z')
OID = re.compile(r'[0-9a-f]{40}(?:[0-9a-f]{24})?\Z')


class ValidationError(Exception):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValidationError(message)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_value(value, label: str) -> str:
    require(isinstance(value, str) and bool(SHA256.fullmatch(value)),
            f'invalid SHA256: {label}')
    return value


def byte_count(value, label: str) -> int:
    require(type(value) is int and value >= 0, f'invalid byte count: {label}')
    return value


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
        value = sha256_value(row['sha256'], f'{label}: {name}')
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
        name = safe_path(path_bytes.decode('utf-8', 'strict'))
        require(bool(OID.fullmatch(oid)) and set(oid) != {'0'}, f'invalid Git object: {name}')
        require(name not in result and name.casefold() not in folded,
                f'duplicate or case-colliding Git path: {name}')
        folded.add(name.casefold())
        result[name] = Entry(mode, oid, kind)
    return result


class Git:
    def __init__(self, repo: Path):
        self.repo = repo
        self.env = dict(os.environ, GIT_OPTIONAL_LOCKS='0', GIT_NO_REPLACE_OBJECTS='1',
                        GIT_NO_LAZY_FETCH='1', GIT_TERMINAL_PROMPT='0')
        # --tree index must mean this repository's real index. An inherited
        # alternate index/worktree/object database cannot redefine publication.
        for key in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_COMMON_DIR', 'GIT_INDEX_FILE',
                    'GIT_OBJECT_DIRECTORY', 'GIT_ALTERNATE_OBJECT_DIRECTORIES',
                    'GIT_NAMESPACE'):
            self.env.pop(key, None)

    def run(self, *args: str, data: bytes | None = None) -> bytes:
        proc = subprocess.run(['git', '-c', 'core.longpaths=true', '-c', 'core.fsmonitor=false', *args],
                              cwd=self.repo, env=self.env,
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
        if not ids:
            return {}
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
            object_bytes = b'blob ' + str(size).encode('ascii') + b'\0' + result[expected]
            actual_oid = (hashlib.sha1(object_bytes).hexdigest() if len(expected) == 40
                          else hashlib.sha256(object_bytes).hexdigest())
            require(actual_oid == expected, f'Git blob object hash mismatch: {expected}')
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



LOSSLESS_FORMAT = 'c013-lossless-byte-parts-v1'
LOSSLESS_PREFIX = CONTINUATION + '/runtime/lossless_parts/'
ROOT_PARTS_PREFIX = CONTINUATION + '/runtime/root_checksum_parts/'
MAX_PART_BYTES = 524288


def reconstruct_lossless(published: dict[str, bytes]) -> tuple[dict[str, bytes], dict]:
    """One logical layer from authenticated physical blobs; no private reads.

    All actual physical files remain in the tree and checksum inventory.
    Only an explicit descriptor at an original current JSON path replaces
    that path's value in the logical map used for original-byte provenance.
    """
    logical = dict(published)
    descriptors = []
    used_parts = set()
    for name, data in published.items():
        if not name.startswith(CONTINUATION + '/') or not name.endswith('.json'):
            continue
        record = json_data(data, name)
        if not isinstance(record, dict):
            continue
        fmt = record.get('format')
        if isinstance(fmt, str) and fmt.startswith('c013-lossless-byte-parts-'):
            require(fmt == LOSSLESS_FORMAT, f'{name}: unsupported lossless format')
        if fmt != LOSSLESS_FORMAT:
            continue
        require(set(record) == {'format', 'logical_sha256', 'logical_bytes', 'parts'},
                f'{name}: unexpected or missing lossless descriptor fields')
        wanted = sha256_value(record['logical_sha256'], name + ' logical')
        total = byte_count(record['logical_bytes'], name + ' logical')
        require(total > 0, f'{name}: empty logical JSON')
        parts = record['parts']
        require(isinstance(parts, list) and bool(parts), f'{name}: empty/non-list parts')
        collected = []
        offset = 0
        for index, row in enumerate(parts, 1):
            require(isinstance(row, dict) and set(row) ==
                    {'path', 'sha256', 'bytes', 'start_byte', 'end_byte_exclusive'},
                    f'{name}: invalid part row')
            part = safe_path(row['path'])
            require(part == LOSSLESS_PREFIX + wanted + f'/part-{index:04d}.txt',
                    f'{name}: noncanonical, out-of-scope or unordered part path: {part}')
            require(part in published, f'{name}: part is not an actual Git blob: {part}')
            raw = published[part]
            size = byte_count(row['bytes'], part)
            require(0 < size <= MAX_PART_BYTES and len(raw) == size,
                    f'{name}: part size mismatch or limit exceeded: {part}')
            require(b'\0' not in raw, f'{name}: NUL in physical text part: {part}')
            text(raw, part)
            require(digest(raw) == sha256_value(row['sha256'], part),
                    f'{name}: part Git blob hash mismatch: {part}')
            start = byte_count(row['start_byte'], part + ' start')
            end = byte_count(row['end_byte_exclusive'], part + ' end')
            require(start == offset and end == start + size and end <= total,
                    f'{name}: gap, overlap, reordering or wrong extent: {part}')
            collected.append(raw)
            used_parts.add(part)
            offset = end
        restored = b''.join(collected)
        require(offset == total and len(restored) == total and digest(restored) == wanted,
                f'{name}: exact logical byte reconstruction failed')
        restored_record = json_data(restored, name + ' reconstructed original JSON')
        require(not (isinstance(restored_record, dict) and
                     restored_record.get('format') == LOSSLESS_FORMAT),
                f'{name}: nested logical descriptors are forbidden')
        logical[name] = restored
        descriptors.append({'path': name, 'descriptor_sha256': digest(data),
                            'logical_sha256': wanted, 'logical_bytes': total,
                            'parts': len(parts), 'byte_exact_reconstruction': True})
    actual_parts = {name for name in published if name.startswith(LOSSLESS_PREFIX)}
    require(used_parts == actual_parts,
            'unreferenced or missing physical lossless parts: '
            + str(sorted(actual_parts ^ used_parts)[:12]))
    return logical, {'lossless_descriptors_reconstructed': descriptors,
                     'lossless_logical_file_count': len(descriptors),
                     'lossless_distinct_physical_parts': len(used_parts),
                     'lossless_private_sources_opened': 0,
                     'logical_descriptor_blobs_claimed_as_original_bytes': 0}


def check_root_manifest(rows: dict[str, str], published: dict[str, bytes]) -> dict:
    """Explicit two-level standard-SHA256 tree; all paths are relay-relative.

    Only the dedicated root page namespace expands. Historical author/native
    checksum files are ordinary leaves with their original bytes and bases.
    The c013 manifest is a direct root child and covers root pages as files;
    root pages may not point to any root page or either top-level manifest.
    """
    pages = {name for name in published if name.startswith(ROOT_PARTS_PREFIX)}
    if not pages:
        check_manifest(rows, published, 'CHECKSUMS.sha256')
        return {'root_checksum_pages': 0, 'root_checksum_logical_rows': len(rows),
                'root_checksum_top_rows': len(rows), 'root_checksum_graph_acyclic': True}
    for page in pages:
        suffix = page[len(ROOT_PARTS_PREFIX):]
        require('/' not in suffix and suffix.endswith('.sha256'),
                f'noncanonical root checksum page: {page}')
    current_manifest = CONTINUATION + '/CHECKSUMS.sha256'
    require(set(rows) == pages | {current_manifest},
            'root checksum top must list exactly c013/CHECKSUMS and all fixed-namespace pages')
    covered = dict(rows)
    forbidden = pages | {'CHECKSUMS.sha256', current_manifest}
    for name, wanted in rows.items():
        require(name in published and digest(published[name]) == wanted,
                f'root checksum direct Git blob hash mismatch: {name}')
    for page in sorted(pages):
        require(len(published[page]) <= MAX_PART_BYTES,
                f'root checksum page exceeds text-part limit: {page}')
        for name, wanted in checksum_rows(published[page], page).items():
            require(name not in forbidden, f'root checksum page self/cross cycle: {page} -> {name}')
            require(name not in covered, f'duplicate expanded root checksum target: {name}')
            covered[name] = wanted
    check_manifest(covered, published, 'expanded CHECKSUMS.sha256')
    return {'root_checksum_pages': len(pages),
            'root_checksum_logical_rows': len(covered),
            'root_checksum_top_rows': len(rows), 'root_checksum_graph_acyclic': True}


def check_exports(published: dict[str, bytes], *, require_current: bool = True) -> dict:
    """Bind every current/historical inventory to supplied actual Git blobs.

    Private provenance is never opened. A lossless UTF-8 derivative is
    checked by reconstructing the declared source bytes from its public
    blob, not by pretending its export hash is a source-byte hash.
    require_current=False is only for isolated pure tests of a baseline;
    validate() always uses the default True.
    """
    published, lossless_report = reconstruct_lossless(published)
    derivatives = {}
    binding_rows = 0
    excerpt_rows = 0
    binding_names = []
    for name, data in published.items():
        if name.rsplit('/', 1)[-1] != 'EXPORT_BINDING.json':
            continue
        record = json_data(data, name)
        parent = name.rpartition('/')[0]
        require(record.get('destination_relative_to_relay') == parent,
                f'{name}: binding destination differs from actual parent')
        require(isinstance(record.get('files'), list), f'{name}: files must be a list')
        binding_names.append(name)
        seen = set()
        for row in record['files']:
            require(isinstance(row, dict), f'{name}: non-object binding row')
            rel = safe_path(row['export_relative'])
            target = (parent + '/' if parent else '') + rel
            require(target not in seen, f'{name}: duplicate binding destination: {target}')
            seen.add(target)
            require(target in published, f'{name}: export not in actual Git tree: {target}')
            raw = published[target]
            value = sha256_value(row['export_sha256'], target)
            require(digest(raw) == value, f'{name}: export blob hash mismatch: {target}')
            require(len(raw) == byte_count(row['bytes'], target), f'{name}: export byte count: {target}')
            source_value = sha256_value(row['source_sha256'], target + ' source')
            safe_path(row['source_relative'])
            exact = row.get('byte_exact')
            require(type(exact) is bool, f'{name}: explicit byte_exact required: {target}')
            if exact:
                require(source_value == value, f'{name}: false byte-exact hash claim: {target}')
                require(not row.get('transform'), f'{name}: byte-exact row has a transform: {target}')
            else:
                require(row.get('transform') == 'cp936_to_utf8_lossless',
                        f'{name}: unsupported or unspecified derivative: {target}')
                require(row.get('rename_only') is False,
                        f'{name}: a transcoding is not a rename-only export: {target}')
                try:
                    restored = raw.decode('utf-8', 'strict').encode('cp936', 'strict')
                except UnicodeError as exc:
                    raise ValidationError(f'{name}: derivative cannot be inverted: {target}') from exc
                require(len(restored) == byte_count(row['source_bytes'], target + ' source')
                        and digest(restored) == source_value,
                        f'{name}: inverse transcoding does not bind source bytes: {target}')
                require(restored.decode('cp936', 'strict').encode('utf-8') == raw,
                        f'{name}: UTF-8 derivative does not round-trip exactly: {target}')
                require(target not in derivatives, f'duplicate derivative binding: {target}')
                derivatives[target] = {'binding': name, 'source_sha256': source_value,
                                       'export_sha256': value}
            binding_rows += 1
        excerpts = record.get('excerpts', [])
        require(isinstance(excerpts, list), f'{name}: excerpts must be a list')
        for row in excerpts:
            require(isinstance(row, dict), f'{name}: non-object excerpt row')
            rel = safe_path(row['export_relative'])
            target = (parent + '/' if parent else '') + rel
            require(target not in seen, f'{name}: duplicate excerpt destination: {target}')
            seen.add(target)
            require(target in published, f'{name}: excerpt is not a Git blob: {target}')
            raw = published[target]
            require(digest(raw) == sha256_value(row['export_sha256'], target)
                    and len(raw) == byte_count(row['bytes'], target),
                    f'{name}: excerpt hash or length mismatch: {target}')
            start = byte_count(row['source_start_byte'], target + ' offset')
            end = byte_count(row['source_end_byte_exclusive'], target + ' end')
            source_size = byte_count(row['source_file_bytes'], target + ' source')
            require(start <= end <= source_size and end - start == len(raw),
                    f'{name}: excerpt extent mismatch: {target}')
            sha256_value(row['source_file_sha256'], target + ' source')
            require(row.get('byte_exact_contiguous_excerpt') is True,
                    f'{name}: excerpt type is unspecified: {target}')
            excerpt_rows += 1

    if require_current:
        require(CONTINUATION + '/EXPORT_INVENTORY.json' in published,
                'current EXPORT_INVENTORY.json is not in the selected Git tree')
    export_count = 0
    inventory_names = []
    for name, data in published.items():
        if name.rsplit('/', 1)[-1] != 'EXPORT_INVENTORY.json':
            continue
        parent = name.rpartition('/')[0]
        record = json_data(data, name)
        rows = hash_rows(record['files'], 'export', name)
        inventory_names.append(name)
        for row in record['files']:
            export = safe_path(row['export'])
            target = (parent + '/' if parent else '') + export
            value = rows[export]
            require(target in published and digest(published[target]) == value,
                    f'export inventory does not match actual Git blob: {target}')
            if 'bytes' in row:
                require(len(published[target]) == byte_count(row['bytes'], target),
                        f'export inventory byte count mismatch: {target}')
            source = safe_path(row['source_relative_to_relay'])
            derivative = derivatives.get(target)
            if derivative:
                require(row.get('byte_exact') is not True,
                        f'derivative is incorrectly claimed as original bytes: {target}')
                require(value == derivative['export_sha256'], f'derivative binding mismatch: {target}')
                if 'source_sha256' in row:
                    require(row['source_sha256'] == derivative['source_sha256'],
                            f'derivative source binding mismatch: {target}')
            else:
                require(row.get('byte_exact') is not False and not row.get('transform'),
                        f'derivative lacks its separate current binding: {target}')
                if 'source_sha256' in row:
                    require(row['source_sha256'] == value, f'byte-exact source hash mismatch: {target}')
            if not any(p.casefold() == '.runtime' for p in source.split('/')):
                require(source in published, f'public source is not in selected Git tree: {source}')
                source_hash = derivative['source_sha256'] if derivative else value
                require(digest(published[source]) == source_hash,
                        f'public source/export mismatch: {source}')
            export_count += 1
    for name in published:
        if '.utf8.' in name.rsplit('/', 1)[-1].lower():
            require(name in derivatives, f'UTF-8 derivative lacks separate current binding: {name}')
    return {
        'export_inventories_checked': sorted(inventory_names),
        'export_inventory_rows_bound_to_git_blobs': export_count,
        'current_export_bindings_checked': sorted(binding_names),
        'complete_selected_binding_rows_checked': binding_rows,
        'selected_excerpt_rows_checked': excerpt_rows,
        'lossless_utf8_derivatives_separately_bound': len(derivatives),
        'private_provenance_files_opened': 0,
        'export_binding_byte_view': 'physical Git blobs, or exact original bytes reconstructed from explicit descriptors',
        **lossless_report,
    }


def check_tree_contract(base_entries: dict[str, Entry], entries: dict[str, Entry]):
    """Pure path/blob/mode contract; inputs come from Git, never a file walk."""
    prefix = RELAY_PATH + '/'
    selected = {p[len(prefix):]: e for p, e in entries.items() if p.startswith(prefix)}
    baseline = {p[len(prefix):]: e for p, e in base_entries.items() if p.startswith(prefix)}
    require(len(baseline) == BASE_COUNT, 'actual pinned Git baseline is not 5121 relay files')
    require(not any('.runtime' in [s.casefold() for s in p.split('/')] for p in entries),
            'private .runtime content exists in the selected Git tree')
    for name, entry in {**baseline, **selected}.items():
        require(entry.kind == 'blob' and entry.mode in ('100644', '100755'),
                f'publication path is not a regular Git file: {name}')
    changed = {p for p in set(base_entries) | set(entries) if base_entries.get(p) != entries.get(p)}
    require(all(p.startswith(prefix) for p in changed), 'changes outside the authorized relay')
    require(not (set(base_entries) - set(entries)), 'a previously published Git path was deleted')
    additions = set(entries) - set(base_entries)
    require(all(p.startswith(prefix + CONTINUATION + '/') for p in additions),
            'every new Git path must be under continuation_013; no recovered-log exceptions')
    for name, old in baseline.items():
        new = selected.get(name)
        require(new is not None, f'baseline file missing: {name}')
        require(new.mode == old.mode, f'baseline file mode changed: {name}')
        if name not in ROLLING:
            require(new == old, f'immutable baseline file changed: {name}')
    return baseline, selected


def validate(args) -> dict:
    relay = Path(__file__).resolve().parents[2]
    repo_raw = Git(relay).run('rev-parse', '--show-toplevel')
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
    baseline, selected = check_tree_contract(base_entries, entries)
    blob_data = git.blobs(list(baseline.values()) + list(selected.values()))
    published = {p: blob_data[e.oid] for p, e in selected.items()}
    base_bytes = {p: blob_data[e.oid] for p, e in baseline.items()}
    logical, _ = reconstruct_lossless(published)

    def load(name):
        require(name in published, f'required artifact is not in selected Git tree: {name}')
        return json_data(logical[name], name)

    baseline_record = load(CONTINUATION + '/runtime/PUBLISHED_BASELINE.json')
    require(baseline_record['commit'] == BASE_COMMIT, 'baseline record commit mismatch')
    require(baseline_record.get('actual_git_inventory') is True,
            'baseline record must declare an actual Git inventory')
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

    continuation_prefix = CONTINUATION + '/'
    current = {p[len(continuation_prefix):]: data for p, data in published.items()
               if p.startswith(continuation_prefix)}
    for name, data in current.items():
        text(data, CONTINUATION + '/' + name)  # actual Git blob UTF-8 gate
    manifests = [('CHECKSUMS.sha256', published), (CONTINUATION + '/CHECKSUMS.sha256', current)]
    manifest_counts = {}
    root_manifest_report = {}
    intended_manifests = [name for name, _ in manifests] + sorted(
        name for name in published if name.startswith(ROOT_PARTS_PREFIX))
    for name in intended_manifests:
        local = relay / name
        require(local.is_file() and local.read_bytes() == published[name],
                f'local intended checksum node differs from selected Git blob: {name}')
    for name, scope in manifests:
        require(name in published, f'checksum manifest not in selected tree: {name}')
        local = relay / name
        require(local.is_file() and local.read_bytes() == published[name],
                f'local intended checksum manifest differs from selected Git blob: {name}')
        rows = checksum_rows(published[name], name)
        if name == 'CHECKSUMS.sha256':
            root_manifest_report = check_root_manifest(rows, scope)
            manifest_counts[name] = root_manifest_report['root_checksum_logical_rows']
        else:
            check_manifest(rows, scope, name)
            manifest_counts[name] = len(rows)
    if args.expected_public_files is not None:
        require(len(published) == args.expected_public_files, 'public count differs from explicit expected count')
    if args.expected_continuation_files is not None:
        require(len(current) == args.expected_continuation_files,
                'c013 count differs from explicit expected count')

    export_report = check_exports(published)

    validator_name = CONTINUATION + '/runtime/validate_continuation.py'
    require(validator_name in published and Path(__file__).read_bytes() == published[validator_name],
            'executed validator bytes are not the selected Git validator blob')

    for name in intended_manifests:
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
        'executed_validator_matches_selected_blob_sha256': digest(published[validator_name]),
        'published_relay_files': len(published),
        'published_continuation_files': len(current),
        'root_checksum_rows': manifest_counts['CHECKSUMS.sha256'],
        'continuation_checksum_rows': manifest_counts[CONTINUATION + '/CHECKSUMS.sha256'],
        **root_manifest_report,
        'self_checksum_exclusions': ['CHECKSUMS.sha256', CONTINUATION + '/CHECKSUMS.sha256 (local scope only)'],
        'baseline_actual_git_files': len(baseline),
        'immutable_baseline_files_preserved': BASE_COUNT - len(ROLLING),
        'rolling_baseline_snapshots_verified': len(ROLLING),
        'rolling_files_actually_changed': sorted(p for p in ROLLING if selected[p] != baseline[p]),
        'new_path_exceptions_outside_continuation': 0,
        'new_relay_files_vs_baseline': len(set(selected) - set(baseline)),
        **export_report,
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
    parser.add_argument('--expected-continuation-files', type=int, help='optional exact c013 file count')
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
