"""Read-only c015 publication integrity check of actual Git blobs, not mathematics.

Run after all intended files, including BOTH checksum manifests, are staged:
  python -B validate_continuation.py --tree index --expected-head <old HEAD>
Run after the authorized commit:
  python -B validate_continuation.py --tree HEAD --expected-head <new HEAD>

Only stdout is written. Untracked/ignored files never count as published.
Both manifests cover actual physical Git blobs, excluding only themselves
in their own scopes. The root may use explicit fixed-namespace SHA256 pages;
its c015 manifest child and every page are themselves hash-bound. Explicit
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


BASE_COMMIT = '267aa5f69ef35a6cba613d310ebee6a2756c8b4a'
BASE_COUNT = 6989
RELAY_PATH = 'research/SPRINT-10D-20260905/A01/independent_relay_001'
CONTINUATION = 'continuation_015'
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
        return json.loads(text(data, label), object_pairs_hook=unique_object,
                          parse_constant=lambda value: require(False, f'non-finite JSON constant in {label}: {value}'))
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



LOSSLESS_FORMAT = 'c015-lossless-byte-parts-v1'
LOSSLESS_PREFIX = CONTINUATION + '/runtime/lossless_parts/'
ROOT_PARTS_PREFIX = CONTINUATION + '/runtime/root_checksum_parts/'
MAX_PART_BYTES = 524288
DESCRIPTOR_FORMATS = {'c013-lossless-byte-parts-v1': 'continuation_013',
                      'c014-lossless-byte-parts-v1': 'continuation_014',
                      LOSSLESS_FORMAT: CONTINUATION}


class LogicalBytes:
    """Physical bytes stay authoritative; exact expected SHA selects a logical view.

    Old C013 descriptors are expanded only when a particular JSON object or
    source binding needs the original bytes. No checksum recursion occurs here.
    """
    def __init__(self, published: dict[str, bytes]):
        self.physical = published
        self.restored = {}
        self.used_current_parts = set()
        self.events = []

    def descriptor(self, name):
        require(name in self.physical, f'artifact absent from physical Git tree: {name}')
        if not name.endswith('.json') or not any(name.startswith(x + '/') for x in DESCRIPTOR_FORMATS.values()):
            return None
        obj = json_data(self.physical[name], name)
        if not isinstance(obj, dict):
            return None
        fmt = obj.get('format')
        if isinstance(fmt, str) and re.match(r'c01[345]-lossless-byte-parts-', fmt):
            require(fmt in DESCRIPTOR_FORMATS, f'unsupported descriptor version: {name}')
        if not isinstance(fmt, str) or fmt not in DESCRIPTOR_FORMATS:
            return None
        require(name.startswith(DESCRIPTOR_FORMATS[fmt] + '/'), f'descriptor format/namespace mismatch: {name}')
        return obj

    def original(self, name):
        if name in self.restored:
            return self.restored[name]
        obj = self.descriptor(name)
        if obj is None:
            return self.physical[name]
        require(set(obj) == {'format', 'logical_sha256', 'logical_bytes', 'parts'},
                f'invalid descriptor fields: {name}')
        whole = sha256_value(obj['logical_sha256'], name)
        size = byte_count(obj['logical_bytes'], name)
        require(size > 0 and isinstance(obj['parts'], list) and bool(obj['parts']), f'empty descriptor: {name}')
        namespace = DESCRIPTOR_FORMATS[obj['format']]
        chunks = []
        offset = 0
        for index, row in enumerate(obj['parts'], 1):
            require(isinstance(row, dict) and set(row) == {'path', 'sha256', 'bytes', 'start_byte', 'end_byte_exclusive'},
                    f'invalid part row: {name}')
            part = safe_path(row['path'])
            require(part == namespace + f'/runtime/lossless_parts/{whole}/part-{index:04d}.txt',
                    f'noncanonical part namespace or order: {part}')
            require(part in self.physical, f'missing physical part: {part}')
            raw = self.physical[part]
            count = byte_count(row['bytes'], part)
            require(0 < count <= MAX_PART_BYTES and len(raw) == count and b'\0' not in raw,
                    f'part text size/NUL mismatch: {part}')
            raw.decode('utf-8', 'strict')
            require(digest(raw) == sha256_value(row['sha256'], part), f'part SHA mismatch: {part}')
            start = byte_count(row['start_byte'], part)
            end = byte_count(row['end_byte_exclusive'], part)
            require(start == offset and end == offset + count and end <= size, f'part gap/overlap/extent: {part}')
            chunks.append(raw)
            offset = end
            if namespace == CONTINUATION:
                self.used_current_parts.add(part)
        restored = b''.join(chunks)
        require(offset == size and len(restored) == size and digest(restored) == whole, f'whole logical mismatch: {name}')
        parsed = json_data(restored, name + ' original')
        require(not (isinstance(parsed, dict) and isinstance(parsed.get('format'), str)
                     and re.match(r'c01[345]-lossless-byte-parts-', parsed['format'])), f'nested descriptor forbidden: {name}')
        self.restored[name] = restored
        self.events.append({'path': name, 'descriptor_sha256': digest(self.physical[name]),
                            'logical_sha256': whole, 'logical_bytes': size, 'parts': len(chunks)})
        return restored

    def match(self, name, expected_sha):
        sha256_value(expected_sha, name)
        require(name in self.physical, f'bound file absent: {name}')
        if digest(self.physical[name]) == expected_sha:
            return self.physical[name]
        raw = self.original(name)
        require(digest(raw) == expected_sha, f'physical or exact-original SHA mismatch: {name}')
        return raw

    def json(self, name):
        return json_data(self.original(name), name)

    def validate_current_parts(self):
        for name in self.physical:
            if name.startswith(CONTINUATION + '/') and name.endswith('.json') and self.descriptor(name) is not None:
                self.original(name)
        actual = {n for n in self.physical if n.startswith(LOSSLESS_PREFIX)}
        require(actual == self.used_current_parts, 'unreferenced/missing C015 physical parts: ' + str(sorted(actual ^ self.used_current_parts)[:12]))

    def report(self):
        return {'explicit_logical_reconstructions': self.events,
                'old_c013_expanded_only_for_specific_bindings': True,
                'physical_descriptor_blobs_remain_in_inventory': True,
                'private_provenance_files_opened': 0}


def check_root_manifest(rows: dict[str, str], published: dict[str, bytes]) -> dict:
    """Explicit two-level standard-SHA256 tree; all paths are relay-relative.

    Only the dedicated root page namespace expands. Historical author/native
    checksum files are ordinary leaves with their original bytes and bases.
    The c015 manifest is a direct root child and covers root pages as files;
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
            'root checksum top must list exactly c015/CHECKSUMS and all fixed-namespace pages')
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
    view = LogicalBytes(published)
    view.validate_current_parts()
    derivatives = {}
    binding_rows = 0
    excerpt_rows = 0
    binding_names = []
    for name, data in published.items():
        if name.rsplit('/', 1)[-1] != 'EXPORT_BINDING.json':
            continue
        record = view.json(name)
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
            value = sha256_value(row['export_sha256'], target)
            raw = view.match(target, value)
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
            raw = view.match(target, sha256_value(row['export_sha256'], target))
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
        record = view.json(name)
        rows = hash_rows(record['files'], 'export', name)
        inventory_names.append(name)
        for row in record['files']:
            export = safe_path(row['export'])
            target = (parent + '/' if parent else '') + export
            value = rows[export]
            raw = view.match(target, value)
            require(target in published and digest(raw) == value,
                    f'export inventory does not match actual Git blob: {target}')
            if 'bytes' in row:
                require(len(raw) == byte_count(row['bytes'], target),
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
                require(digest(view.match(source, source_hash)) == source_hash,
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
        **view.report(),
    }


def check_tree_contract(base_entries: dict[str, Entry], entries: dict[str, Entry]):
    """Pure path/blob/mode contract; inputs come from Git, never a file walk."""
    prefix = RELAY_PATH + '/'
    selected = {p[len(prefix):]: e for p, e in entries.items() if p.startswith(prefix)}
    baseline = {p[len(prefix):]: e for p, e in base_entries.items() if p.startswith(prefix)}
    require(len(baseline) == BASE_COUNT, 'actual pinned Git baseline is not 6989 relay files')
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
            'every new Git path must be under continuation_015; no recovered-log exceptions')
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
    logical = LogicalBytes(published)
    logical.validate_current_parts()

    def load(name):
        require(name in published, f'required artifact is not in selected Git tree: {name}')
        return logical.json(name)

    baseline_record = load(CONTINUATION + '/runtime/PUBLISHED_BASELINE.json')
    require(baseline_record['commit'] == BASE_COMMIT, 'baseline record commit mismatch')
    require(baseline_record.get('file_count') == BASE_COUNT, 'baseline file_count mismatch')
    require(baseline_record.get('actual_git_inventory') is True,
            'baseline record must declare an actual Git inventory')
    frozen = hash_rows(baseline_record['files'], 'path', 'PUBLISHED_BASELINE')
    require(set(frozen) == set(baseline) and len(frozen) == BASE_COUNT,
            'baseline record is not the complete actual pinned Git tree inventory')
    original_rows = {row['path']: row for row in baseline_record['files']}
    for name, value in frozen.items():
        row = original_rows[name]
        require(row.get('mode') == baseline[name].mode and row.get('kind') == baseline[name].kind
                and row.get('oid') == baseline[name].oid and row.get('bytes') == len(base_bytes[name]),
                f'baseline physical mode/OID/length mismatch: {name}')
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
        require(b'\0' not in data, f'NUL in new C015 physical file: {name}')
        require(len(data) <= 1_000_000, f'new C015 physical file exceeds 1 MB: {name}')
        if name.endswith('.json'):
            json_data(data, name)
        elif name.endswith('.jsonl'):
            for line_no, line in enumerate(text(data, name).splitlines(), 1):
                if line.strip():
                    json_data(line.encode('utf-8'), f'{name}:{line_no}')
    for name in ROLLING:
        require(len(published[name]) <= 1_000_000 and b'\0' not in published[name], 'rolling size/NUL gate: ' + name)
        text(published[name], name)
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
                'c015 count differs from explicit expected count')

    candidate_report = check_c015_candidate(published)
    export_report = check_exports(published)
    verifier_report = check_complete_verifiers(published)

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
        **candidate_report,
        **export_report,
        **verifier_report,
        'untracked_files_counted_as_published': 0,
        'private_runtime_paths_in_tree': 0,
        'local_intended_manifests_match_selected_tree': True,
        'git_mutations_performed': False,
    }


VERIFIER_REGISTRY = CONTINUATION + '/runtime/COMPLETE_VERIFIER_BINDINGS.json'
VERIFIER_FORMAT = 'c015-complete-verifier-bindings-v1'
VERIFIER_ROLES = {'request', 'submitted_statement', 'submitted_proof', 'response', 'transport',
                  'native_export_binding', 'native_run_binding', 'native_prompt', 'root_acceptance'}


def check_complete_verifiers(published):
    """Verify declared complete packet bytes and verdict consistency, not proofs.

    This checks that every first-level verification packet is explicitly
    represented. Root must supply truthful complete-read acceptance records;
    no parser can certify that a human/agent really read or proved mathematics.
    """
    view = LogicalBytes(published)
    registry = view.json(VERIFIER_REGISTRY)
    require(isinstance(registry, dict) and set(registry) == {'format', 'records'}
            and registry['format'] == VERIFIER_FORMAT, 'invalid complete-verifier registry')
    require(isinstance(registry['records'], list) and bool(registry['records']), 'complete verifier records missing')
    prefix = CONTINUATION + '/verification/'
    actual = {n[len(prefix):].split('/')[0] for n in published if n.startswith(prefix)}
    seen = set()
    report = []
    for row in registry['records']:
        require(isinstance(row, dict) and set(row) == {'id', 'accepted', 'text_normalization', 'artifacts'}, 'invalid verifier record fields')
        ident = row['id']
        require(isinstance(ident, str) and bool(re.fullmatch(r'[A-Za-z0-9_.-]+', ident)) and ident not in ('.', '..'), 'invalid verifier id')
        require(ident not in seen, 'duplicate verifier registry id')
        seen.add(ident)
        require(type(row['accepted']) is bool and row['text_normalization'] in ('exact', 'lf'), 'invalid verifier status/normalization')
        artifacts = row['artifacts']
        require(isinstance(artifacts, dict) and set(artifacts) == VERIFIER_ROLES, 'all complete-verifier artifact roles are required')
        bound = {}
        refs = {}
        directory = prefix + ident + '/'
        for role, ref in artifacts.items():
            require(isinstance(ref, dict) and set(ref) == {'path', 'sha256', 'bytes'}, f'invalid verifier artifact: {role}')
            path = safe_path(ref['path'])
            require(path.startswith(CONTINUATION + '/') and not any(x.casefold() == '.runtime' for x in path.split('/')), 'verifier artifact must be public C015')
            if role != 'root_acceptance':
                require(path.startswith(directory), f'verifier artifact outside its packet: {role}')
            raw = view.match(path, sha256_value(ref['sha256'], role))
            require(len(raw) == byte_count(ref['bytes'], role), f'verifier artifact byte count: {role}')
            bound[role] = raw
            refs[role] = ref
        require(len({r['path'] for r in refs.values()}) == len(refs), 'distinct verifier roles must have distinct public artifacts')
        request = json_data(bound['request'], 'verifier request')
        require(isinstance(request, dict) and isinstance(request.get('statement'), str) and isinstance(request.get('proof'), str), 'request must contain complete statement/proof strings')
        normalize = (lambda s: s.replace('\r\n', '\n').replace('\r', '\n')) if row['text_normalization'] == 'lf' else (lambda s: s)
        require(normalize(request['statement']) == normalize(text(bound['submitted_statement'], 'submitted statement')),
                'request statement does not match bound submitted statement')
        require(normalize(request['proof']) == normalize(text(bound['submitted_proof'], 'submitted proof')),
                'request proof does not match bound submitted proof')
        require(request['statement'].strip() and request['proof'].strip(), 'empty verifier statement/proof')
        response = json_data(bound['response'], 'verifier response')
        verdict = response.get('verdict')
        checks = response.get('verification_report')
        require(verdict in ('correct', 'wrong') and isinstance(checks, dict), 'invalid terminal verifier response')
        errors, gaps = checks.get('critical_errors'), checks.get('gaps')
        require(isinstance(errors, list) and isinstance(gaps, list), 'verifier issues must be lists')
        require((verdict == 'correct') == (not errors and not gaps), 'verdict/count inconsistency')
        require(not row['accepted'] or verdict == 'correct', 'a rejected/wrong packet cannot be marked accepted')
        transport = json_data(bound['transport'], 'verifier transport')
        require(transport.get('state') == 'FINISHED' and bool(transport.get('started_at_utc')) and bool(transport.get('finished_at_utc')), 'verifier transport is not terminal')
        require(transport.get('request_sha256') == refs['request']['sha256'] and transport.get('response_sha256') == refs['response']['sha256'], 'transport request/response identity mismatch')
        require(transport.get('model') == 'gpt-6-astra' and transport.get('reasoning_effort') == 'ultra', 'verifier configured model pair mismatch')
        binding = json_data(bound['native_export_binding'], 'native export binding')
        require(refs['native_export_binding']['path'].endswith('/EXPORT_BINDING.json'), 'native export binding must use its canonical filename')
        require(binding.get('destination_relative_to_relay') == refs['native_export_binding']['path'].rpartition('/')[0], 'native export binding parent mismatch')
        require(isinstance(binding.get('files'), list) and bool(binding['files']), 'native whole-file export binding is empty')
        whole_targets = {(binding['destination_relative_to_relay'] + '/' + safe_path(r['export_relative'])): r for r in binding['files']}
        for role in ('native_run_binding', 'native_prompt'):
            ref = refs[role]
            require(ref['path'] in whole_targets and whole_targets[ref['path']]['export_sha256'] == ref['sha256']
                    and whole_targets[ref['path']]['bytes'] == ref['bytes'], f'{role} is not a complete whole-file native export')
        prompt = normalize(text(bound['native_prompt'], 'native prompt'))
        require(normalize(request['statement']).strip() in prompt and normalize(request['proof']).strip() in prompt,
                'native whole prompt does not contain the complete normalized submitted statement/proof')
        require(prompt.strip() and text(bound['root_acceptance'], 'root acceptance').strip(), 'empty prompt or root acceptance')
        # The heterogeneous native run record is hash-bound as a whole; its
        # semantic/full-read assertions remain root audit evidence, not a proof.
        require(isinstance(json_data(bound['native_run_binding'], 'native run binding'), dict), 'native run binding must be an object')
        report.append({'id': ident, 'accepted': row['accepted'], 'verdict': verdict,
                       'critical_errors': len(errors), 'gaps': len(gaps), 'artifact_roles': len(refs)})
    require(seen == actual, 'missing/extra verifier registry packets: ' + str(sorted(seen ^ actual)))
    return {'complete_verifier_packets_bound': report, 'verifier_packet_registry_coverage_complete': True,
            'root_complete_read_assertions': 'Hash-bound evidence; actual reading and mathematical validity are not machine-assessed',
            'backend_identity': 'UNVERIFIED'}



CANDIDATE_SPECS = CONTINUATION + '/runtime/CANDIDATE_SPECS.json'
CANDIDATE_SPECS_FORMAT = 'c015-candidate-specs-v1'
M87_CANDIDATE = 'M87_complete_killing_symmetry_and_finite_rigid_orbit_v1'


def candidate_public_path(value):
    name = safe_path(value)
    require(name.startswith(CONTINUATION + '/')
            and not any(x.casefold() == '.runtime' for x in name.split('/')),
            'candidate source/spec must be public C015: ' + name)
    return name


def candidate_id(value):
    require(isinstance(value, str) and bool(re.fullmatch(r'[A-Za-z0-9_.-]+', value))
            and value not in ('.', '..'), 'invalid candidate id')
    return value


def submitter_read_text(raw, label):
    # Path.read_text(encoding='utf-8-sig'), newline=None, in the actual
    # submit_c015_complete.py. This is distinct from physical file bytes.
    return text(raw, label).replace('\r\n', '\n').replace('\r', '\n')


def check_m87_assembly(view, source_raw):
    assembly = view.json(CONTINUATION + '/symmetry_and_data_center/ASSEMBLY_BINDING.json')
    rows = assembly.get('source_files')
    require(isinstance(rows, list) and bool(rows), 'empty M87 assembly source list')
    seen = set()
    for row in rows:
        require(isinstance(row, dict), 'invalid M87 assembly row')
        target = candidate_public_path(row['destination'])
        safe_path(row['source'])
        require(target not in seen, 'duplicate M87 assembly target')
        seen.add(target)
        require(row.get('whole_file_byte_exact') is True, 'assembly must bind whole files')
        raw = view.match(target, sha256_value(row['sha256'], target))
        require(len(raw) == byte_count(row['bytes'], target), 'assembly byte count mismatch')
    for role in ('statement', 'proof'):
        require(sha256_value(assembly[role + '_sha256'], role) == digest(source_raw[role]),
                'M87 assembly/spec source hash mismatch: ' + role)
    require(assembly.get('original_goal_completed') is False, 'assembly must not claim original Goal completion')
    return len(rows)


def check_c015_candidate(published):
    """Bind all declared scientific specs to their canonical registry triples.

    Only scientific-input identity is checked here. check_complete_verifiers
    separately requires all nine roles and actual terminal evidence. No
    acceptance, verdict or future terminal state is manufactured by this check.
    """
    view = LogicalBytes(published)
    mapping = view.json(CANDIDATE_SPECS)
    require(isinstance(mapping, dict) and set(mapping) == {'format', 'records'}
            and mapping['format'] == CANDIDATE_SPECS_FORMAT, 'invalid candidate-spec mapping')
    require(isinstance(mapping['records'], list) and bool(mapping['records']), 'candidate specs missing')
    candidates = {}
    spec_paths = set()
    for row in mapping['records']:
        require(isinstance(row, dict) and set(row) == {'candidate', 'spec_relative_to_relay', 'spec_sha256'},
                'invalid candidate-spec record')
        ident = candidate_id(row['candidate'])
        source = candidate_public_path(row['spec_relative_to_relay'])
        require(source.endswith('.json') and source not in spec_paths, 'duplicate/non-JSON candidate spec')
        require(ident not in candidates, 'duplicate candidate mapping id')
        spec_paths.add(source)
        raw = view.match(source, sha256_value(row['spec_sha256'], source))
        spec = json_data(raw, source)
        require(isinstance(spec, dict) and spec.get('candidate') == ident, 'mapped spec candidate mismatch')
        candidates[ident] = (spec, source, raw)

    registry = view.json(VERIFIER_REGISTRY)
    require(isinstance(registry, dict) and set(registry) == {'format', 'records'}
            and registry['format'] == VERIFIER_FORMAT, 'invalid complete-verifier registry')
    require(isinstance(registry['records'], list) and bool(registry['records']), 'complete verifier records missing')
    registered = {}
    for row in registry['records']:
        require(isinstance(row, dict), 'invalid verifier record')
        ident = candidate_id(row['id'])
        require(ident not in registered, 'duplicate verifier registry id')
        require(isinstance(row.get('artifacts'), dict), 'verifier artifact roles missing')
        registered[ident] = row
    prefix = CONTINUATION + '/verification/'
    actual = {n[len(prefix):].split('/')[0] for n in published if n.startswith(prefix)}
    require(set(candidates) == set(registered) == actual,
            'candidate specs, verifier records and actual packets must correspond 1:1')
    require(M87_CANDIDATE in candidates, 'required original M87 candidate is missing')

    reports = []
    assembly_count = 0
    for ident, (spec, spec_path, spec_raw) in sorted(candidates.items()):
        packet = prefix + ident + '/'
        role_paths = {'request': packet + 'request.json',
                      'submitted_statement': packet + 'statement.md',
                      'submitted_proof': packet + 'proof.md'}
        bound = {}
        for role, canonical in role_paths.items():
            ref = registered[ident]['artifacts'].get(role)
            require(isinstance(ref, dict) and set(ref) == {'path', 'sha256', 'bytes'},
                    'candidate lacks exact registry role: ' + ident + '/' + role)
            require(safe_path(ref['path']) == canonical, 'registry role is not canonical candidate file: ' + role)
            raw = view.original(canonical)
            require(sha256_value(ref['sha256'], canonical) == digest(raw)
                    and byte_count(ref['bytes'], canonical) == len(raw),
                    'registry/canonical candidate SHA or byte count mismatch: ' + role)
            bound[role] = raw

        source_raw = {}
        for role, path_key, hash_key in (
            ('statement', 'statement_source', 'statement_source_sha256'),
            ('proof', 'author_source', 'author_source_sha256'),
        ):
            name = candidate_public_path(spec[path_key])
            source_raw[role] = view.match(name, sha256_value(spec[hash_key], name))
        if ident == M87_CANDIDATE:
            assembly_count = check_m87_assembly(view, source_raw)

        expected = {role: submitter_read_text(raw, ident + ' ' + role + ' source')
                    for role, raw in source_raw.items()}
        appendices = spec.get('append_complete_files', [])
        require(isinstance(appendices, list), 'append_complete_files must be an ordered list')
        for item in appendices:
            require(isinstance(item, dict) and set(item) == {'path', 'sha256'}, 'invalid appendix binding')
            name = candidate_public_path(item['path'])
            raw = view.match(name, sha256_value(item['sha256'], name))
            p = PurePosixPath(name)
            expected['proof'] += ('\n\n# Complete accompanying file: ' + p.name + '\n\n```'
                                  + ('python' if p.suffix == '.py' else 'text') + '\n'
                                  + submitter_read_text(raw, name) + '\n```\n')
        require(isinstance(spec.get('fresh_scope'), str) and bool(spec['fresh_scope'].strip()),
                'fresh_scope must be a nonempty string')
        # The JSON string value itself is appended verbatim by the submitter;
        # it is not subjected to universal-newline source-file reading.
        expected['proof'] += '\n\n# Fresh complete verification boundary\n\n' + spec['fresh_scope'] + '\n'
        request = json_data(bound['request'], ident + ' request')
        require(isinstance(request, dict) and set(request) == {'statement', 'proof'}, 'invalid candidate request fields')
        physical_reports = {}
        for role in ('statement', 'proof'):
            require(isinstance(request[role], str) and request[role] == expected[role],
                    'request differs from full deterministic submitter reconstruction: ' + ident + '/' + role)
            # Actual audited Windows Path.write_text(..., encoding='utf-8'):
            # every LF is written as CRLF; no trimming, BOM or added newline.
            physical = expected[role].replace('\n', '\r\n').encode('utf-8')
            submitted = bound['submitted_' + role]
            require(submitted == physical, 'submitted physical bytes differ from Windows submitter serialization: ' + role)
            physical_reports[role] = {'request_text_utf8_sha256': digest(expected[role].encode('utf-8')),
                                      'submitted_physical_sha256': digest(submitted), 'submitted_bytes': len(submitted)}
        reports.append({'candidate': ident, 'spec_path': spec_path, 'spec_sha256': digest(spec_raw),
                        'canonical_request_sha256': digest(bound['request']), 'complete_appendices': len(appendices),
                        'source_read_newlines': 'universal LF', 'submitted_write_newlines': 'Windows CRLF',
                        'complete_fresh_scope_bound': True, 'registry_canonical_triple_bound': True,
                        'text_and_physical_bytes': physical_reports})
    return {'current_scientific_whole_file_bindings': assembly_count,
            'candidate_specs_registry_coverage_complete': True,
            'candidate_request_identities_checked': reports, 'mathematics_assessed': False}


def dry_run(args):
    require(args.relay_root is not None, '--dry-run requires --relay-root')
    relay = args.relay_root.resolve()
    require(relay.as_posix().endswith('/' + RELAY_PATH), 'dry-run relay path mismatch')
    required = ['runtime/PUBLISHED_BASELINE.json', 'runtime/ROLLING_CONTROLLER_FILES.json',
                'runtime/CANDIDATE_SPECS.json',
                'runtime/COMPLETE_VERIFIER_BINDINGS.json', 'EXPORT_INVENTORY.json', 'CHECKSUMS.sha256']
    return {'status': 'DRY_RUN_NOT_PUBLICATION_VERIFIED', 'base_commit': BASE_COMMIT,
            'baseline_physical_files': BASE_COUNT, 'immutable_physical_files': BASE_COUNT - len(ROLLING),
            'rolling_root_files': sorted(ROLLING), 'new_path_prefix': CONTINUATION + '/',
            'required_c015_artifacts_present_on_disk_only': {name: (relay / CONTINUATION / name).is_file() for name in required},
            'selected_git_tree_not_checked_by_dry_run': True,
            'public_pass_requires': ['actual Git selected blobs', '6983 immutable baseline entries',
                                     'complete physical root/C015 manifests', 'exact source/export bindings',
                                     'complete candidate/spec/request mapping',
                                     'complete terminal verifier registry', 'executed validator equals selected Git blob'],
            'mathematical_goal_verdict': 'NOT_ASSESSED', 'git_mutations_performed': False}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--tree', choices=('index', 'HEAD'), default='HEAD')
    parser.add_argument('--dry-run', action='store_true', help='Read-only readiness plan; never an integrity PASS')
    parser.add_argument('--relay-root', type=Path, help='Required only for a private --dry-run; never used by validation')
    parser.add_argument('--expected-head', help='optional full commit OID; pins the observed HEAD')
    parser.add_argument('--expected-public-files', type=int, help='optional exact total relay file count')
    parser.add_argument('--expected-continuation-files', type=int, help='optional exact c015 file count')
    args = parser.parse_args()
    try:
        for value in (args.expected_public_files, args.expected_continuation_files):
            require(value is None or value > 0, 'expected file counts must be positive')
        if args.dry_run:
            report = dry_run(args)
        else:
            require(args.relay_root is None, '--relay-root is available only for --dry-run')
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
