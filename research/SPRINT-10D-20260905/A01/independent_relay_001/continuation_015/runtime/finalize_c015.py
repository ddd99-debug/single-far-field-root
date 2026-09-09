"""C015 packaging only. Default/--check is read-only; root may invoke --write."""
from pathlib import Path, PurePosixPath
import argparse, hashlib, json, os, re, subprocess

HERE = Path(__file__).resolve().parent
RELAY = HERE.parents[1]
REPO = RELAY.parents[3]
RELAY_PATH = 'research/SPRINT-10D-20260905/A01/independent_relay_001'
BASE = '267aa5f69ef35a6cba613d310ebee6a2756c8b4a'
C15 = 'continuation_015'
INVENTORY = C15 + '/EXPORT_INVENTORY.json'
MANIFEST = C15 + '/CHECKSUMS.sha256'
PAGES = C15 + '/runtime/root_checksum_parts/'
ROLLING = {'.gitattributes', 'CHECKSUMS.sha256', 'PR_BODY.md', 'RESULT.md', 'RESUME.md', 'VERIFICATION_INDEX.md'}
MAX_SIZE, PAGE_SIZE = 1_000_000, 524288
BEGIN = b'# BEGIN C015 EXACT OBSERVED WHITESPACE EXCEPTIONS\n'
END = b'# END C015 EXACT OBSERVED WHITESPACE EXCEPTIONS\n'
HEX = re.compile(r'[0-9a-f]{64}\Z')


def require(test, message):
    if not test:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode('utf-8')


def parse_json(data):
    def unique(pairs):
        result = {}
        for k, v in pairs:
            require(k not in result, 'Duplicate JSON key: ' + k)
            result[k] = v
        return result
    return json.loads(data.decode('utf-8-sig'), object_pairs_hook=unique,
                      parse_constant=lambda value: require(False, 'Non-finite JSON constant: ' + value))


def path(name, public=False):
    require(isinstance(name, str) and name and PurePosixPath(name).as_posix() == name, 'Noncanonical path')
    require(not name.startswith('/') and not any(c in name for c in ':\\'), 'Not relay-relative: ' + name)
    require(not any(ord(c) < 32 or ord(c) == 127 for c in name), 'Control character in path')
    require(all(p not in ('', '.', '..') for p in name.split('/')), 'Unsafe path: ' + name)
    if public:
        require(not any(p.casefold() in ('.runtime', '.git', '__pycache__') for p in name.split('/')), 'Private/cache public path: ' + name)
        require(len(str(RELAY / name)) < 260, 'Public path exceeds Windows canonical limit: ' + name)
    target = RELAY / name
    require(target.resolve() == target and target.resolve().is_relative_to(RELAY), 'Redirected/outside relay path: ' + name)
    return target


def git(*args):
    env = dict(os.environ, GIT_OPTIONAL_LOCKS='0', GIT_NO_REPLACE_OBJECTS='1', GIT_NO_LAZY_FETCH='1', GIT_TERMINAL_PROMPT='0')
    for key in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_COMMON_DIR', 'GIT_INDEX_FILE', 'GIT_OBJECT_DIRECTORY', 'GIT_ALTERNATE_OBJECT_DIRECTORIES', 'GIT_NAMESPACE'):
        env.pop(key, None)
    result = subprocess.run(['git', '-c', 'core.longpaths=true', '-c', 'core.fsmonitor=false', *args], cwd=REPO, env=env, capture_output=True)
    require(result.returncode == 0, result.stderr.decode('utf-8', 'replace'))
    return result.stdout


def current_paths():
    found = set()
    for folder, dirs, names in os.walk(path(C15, public=True), followlinks=False):
        dirs[:] = sorted(d for d in dirs if d.casefold() not in ('.runtime', '.git'))
        for child in dirs + names:
            candidate = Path(folder) / child
            require(candidate.resolve() == candidate, 'Redirected C015 child: ' + str(candidate))
        for name in names:
            rel = (Path(folder) / name).relative_to(RELAY).as_posix()
            path(rel, public=True)
            require(rel.casefold() not in {x.casefold() for x in found}, 'Case-colliding C015 path')
            found.add(rel)
    return found


def checksum(data):
    return ''.join(sha(raw) + '  ' + name + '\n' for name, raw in sorted(data.items())).encode('utf-8')


def whitespace_block(original, current):
    require(original.count(BEGIN) == original.count(END) and original.count(BEGIN) <= 1, 'Malformed/duplicate owned whitespace block')
    if BEGIN in original:
        first = original.index(BEGIN)
        end = original.index(END)
        require(end > first, 'Reversed whitespace markers')
        prefix, suffix = original[:first], original[end + len(END):]
    else:
        prefix, suffix = original, b''
        if prefix and not prefix.endswith(b'\n'):
            prefix += b'\n'
    rules = []
    for name, raw in sorted(current.items()):
        lines = raw.split(b'\n')
        if raw.endswith(b'\n'):
            lines.pop()
        lines = [line[:-1] if line.endswith(b'\r') else line for line in lines]
        eof = bool(raw and lines and not lines[-1].strip(b' \t'))
        eol = any(line.rstrip(b' \t') != line for line in lines)
        if not (eof or eol):
            continue
        options = ['cr-at-eol'] + (['-blank-at-eof'] if eof else []) + (['-blank-at-eol'] if eol else [])
        # Quote the precise relative filename and escape pattern metacharacters;
        # no directory, extension wildcard or blanket whitespace suppression.
        literal = ''.join('\\' + c if c in '*?[]' else c for c in name)
        rule = json.dumps(literal, ensure_ascii=False) + ' whitespace=' + ','.join(options)
        rules.append((name, rule))
    body = ''.join(rule + '\n' for _, rule in rules).encode('utf-8')
    return prefix + BEGIN + body + END + suffix, [name for name, _ in rules]


def logical_view(published):
    import importlib.util, sys
    sys.dont_write_bytecode = True
    module_spec = importlib.util.spec_from_file_location('c015_packaging_view', HERE / 'validate_continuation.py')
    module = importlib.util.module_from_spec(module_spec)
    sys.modules[module_spec.name] = module
    module_spec.loader.exec_module(module)
    return module.LogicalBytes(published)


def prepare():
    require(RELAY.relative_to(REPO).as_posix() == RELAY_PATH, 'Unexpected repository/relay layout')
    head = git('rev-parse', '--verify', 'HEAD^{commit}').decode().strip()
    require(git('rev-parse', '--verify', BASE + '^{commit}').decode().strip() == BASE, 'Pinned baseline unavailable')
    baseline = {}
    for item in git('ls-tree', '-r', '-z', '--full-tree', BASE, '--', RELAY_PATH).split(b'\0'):
        if not item:
            continue
        header, full = item.split(b'\t', 1)
        mode, kind, oid = header.decode().split()
        require(kind == 'blob' and mode in ('100644', '100755'), 'Nonregular baseline file')
        name = full.decode('utf-8')
        require(name.startswith(RELAY_PATH + '/'), 'Baseline outside relay')
        name = name[len(RELAY_PATH) + 1:]
        require(name not in baseline, 'Duplicate baseline path')
        baseline[name] = oid
    require(len(baseline) == 6989 and ROLLING <= baseline.keys(), 'Expected exact 6989-file baseline')
    current = current_paths()
    require(not (set(baseline) & current), 'Pinned baseline unexpectedly contains C015')
    observed, source_reads = {}, {}

    def read(name, public=False):
        target = path(name, public=public)
        require(target.is_file(), 'Expected regular file: ' + name)
        data = target.read_bytes()
        previous = source_reads.setdefault(name, data)
        require(previous == data, 'Source changed during reading: ' + name)
        return data

    for name in sorted(set(baseline) | current):
        raw = read(name, public=True)
        if name in baseline and name not in ROLLING:
            obj = b'blob ' + str(len(raw)).encode() + b'\0' + raw
            require(hashlib.sha1(obj).hexdigest() == baseline[name], 'Immutable baseline bytes changed: ' + name)
        observed[name] = raw
    published = dict(observed)
    view = logical_view(published)
    view.validate_current_parts()
    rows, binding_names, seen, skipped_nonexact, excerpt_count = [], [], set(), 0, 0
    for name in sorted(n for n in current if n.rsplit('/', 1)[-1] == 'EXPORT_BINDING.json'):
        obj = view.json(name); parent = name.rpartition('/')[0]
        require(obj.get('destination_relative_to_relay') == parent and isinstance(obj.get('files'), list), 'Invalid binding schema: ' + name)
        binding_names.append(name)
        excerpt_count += len(obj.get('excerpts', []))
        for row in obj['files']:
            require(type(row.get('byte_exact')) is bool, 'Missing explicit byte_exact: ' + name)
            if not row['byte_exact']:
                skipped_nonexact += 1
                continue
            target = parent + '/' + row['export_relative']; source = row['source_relative']
            path(target, public=True); path(source)
            require(target in current and target not in seen, 'Missing/duplicate binding target: ' + target)
            require(target not in (INVENTORY, MANIFEST) and not target.startswith(PAGES), 'Owned generated metadata cannot be a frozen export target')
            require(not row.get('transform') and bool(HEX.fullmatch(row['export_sha256'])), 'Invalid byte-exact row')
            require(row['source_sha256'] == row['export_sha256'], 'Byte-exact hashes disagree')
            source_raw = read(source)
            source_bytes = view.match(source, row['source_sha256']) if source in published else source_raw
            exported = view.match(target, row['export_sha256'])
            require(type(row['bytes']) is int and len(exported) == row['bytes'], 'Export byte count: ' + target)
            require(source_bytes == exported and sha(source_bytes) == row['source_sha256'], 'Original source/export mismatch: ' + target)
            seen.add(target)
            rows.append({'export': target[len(C15) + 1:], 'source_relative_to_relay': source,
                         'sha256': row['export_sha256'], 'source_sha256': row['source_sha256'],
                         'bytes': len(exported), 'byte_exact': True, 'binding_relative_to_relay': name})
    require(binding_names and rows, 'No current C015 whole-file export bindings')
    published[INVENTORY] = encoded({'format': 'c015-export-inventory-v1',
        'scope': 'All whole byte-exact rows from current C015 EXPORT_BINDING files. Excerpts and nonexact derivatives retain their separate original bindings; other controller files are covered by physical checksums.',
        'binding_files': binding_names, 'nonexact_whole_rows_not_in_inventory': skipped_nonexact,
        'excerpt_rows_retained_in_original_bindings': excerpt_count, 'files': sorted(rows, key=lambda r: r['export'])})
    old_pages = {n for n in current if n.startswith(PAGES)}
    for name in old_pages:
        require(bool(re.fullmatch(re.escape(PAGES) + r'part-\d{4}\.sha256', name)), 'Unexpected root page filename')
        published.pop(name)
    published.pop(MANIFEST, None)
    attr_current = {n: raw for n, raw in published.items() if n.startswith(C15 + '/')}
    published['.gitattributes'], whitespace_names = whitespace_block(observed['.gitattributes'], attr_current)
    leaves = {n: raw for n, raw in published.items() if n != 'CHECKSUMS.sha256'}
    parts, part = [], bytearray()
    for name, raw in sorted(leaves.items()):
        line = (sha(raw) + '  ' + name + '\n').encode('utf-8')
        require(len(line) <= PAGE_SIZE, 'One checksum row exceeds page limit')
        if len(part) + len(line) > PAGE_SIZE:
            parts.append(bytes(part)); part.clear()
        part.extend(line)
    if part:
        parts.append(bytes(part))
    generated_pages = {PAGES + f'part-{i:04d}.sha256': raw for i, raw in enumerate(parts, 1)}
    require(old_pages <= generated_pages.keys(), 'Generated page count shrank; refusing to silently leave/delete obsolete files')
    published.update(generated_pages)
    c14_files = {n[len(C15) + 1:]: raw for n, raw in published.items() if n.startswith(C15 + '/')}
    published[MANIFEST] = checksum(c14_files)
    published['CHECKSUMS.sha256'] = checksum({MANIFEST: published[MANIFEST], **generated_pages})
    final_view = logical_view(published)
    for row in rows:
        require(sha(final_view.match(C15 + '/' + row['export'], row['sha256'])) == row['sha256'], 'Generated content changed a bound export')
        source = row['source_relative_to_relay']
        if not any(p.casefold() == '.runtime' for p in source.split('/')):
            require(source in published and sha(final_view.match(source, row['source_sha256'])) == row['source_sha256'], 'Generated content changed a public source')
    for name, raw in published.items():
        path(name, public=True)
        require(len(raw) <= MAX_SIZE and b'\0' not in raw, 'Public size/NUL gate: ' + name)
        raw.decode('utf-8-sig')
        if name.startswith(C15 + '/') and name.endswith('.json'):
            parse_json(raw)
        elif name.startswith(C15 + '/') and name.endswith('.jsonl'):
            for line in raw.decode('utf-8-sig').splitlines():
                if line.strip():
                    parse_json(line.encode('utf-8'))
    expected = set(baseline) | current | {INVENTORY, MANIFEST} | generated_pages.keys()
    require(set(published) == expected, 'Physical file coverage mismatch')
    require(set(leaves) == set(published) - {'CHECKSUMS.sha256', MANIFEST} - generated_pages.keys(), 'Root page graph coverage mismatch')
    outputs = {n: published[n] for n in ({INVENTORY, MANIFEST, 'CHECKSUMS.sha256', '.gitattributes'} | generated_pages.keys())}
    report = {'status': 'PACKAGING_PREPARED_NOT_FORMAL_PASS', 'head_observed': head, 'base_commit': BASE,
              'baseline_files': 6989, 'immutable_baseline_byte_matches': 6983,
              'current_C015_files': sum(n.startswith(C15 + '/') for n in published), 'relay_physical_files': len(published),
              'binding_files': binding_names, 'inventory_whole_byte_exact_rows': len(rows), 'nonexact_rows_skipped': skipped_nonexact,
              'excerpt_rows_in_original_bindings': excerpt_count, 'root_checksum_pages': len(parts),
              'root_leaf_rows': len(leaves), 'root_top_rows': len(parts) + 1,
              'C015_manifest_rows': len(c14_files), 'whitespace_exception_files': whitespace_names,
              'output_files': [{'path': n, 'bytes': len(raw), 'sha256': sha(raw)} for n, raw in sorted(outputs.items())],
              'git_writes': False, 'mathematics_or_native_runs': False, 'public_write_executed': False}
    return outputs, report, observed, source_reads, current, head


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--write', action='store_true')
    args = parser.parse_args()
    outputs, report, observed, source_reads, before_paths, head = prepare()
    require(current_paths() == before_paths and git('rev-parse', '--verify', 'HEAD^{commit}').decode().strip() == head, 'HEAD/C015 path set changed while preparing')
    for name, raw in source_reads.items():
        require(path(name).read_bytes() == raw, 'Input bytes changed before publication write: ' + name)
    if args.write:
        # All bytes and identities are computed and checked before this point.
        # Root should retain stdout as its actual execution/readback receipt.
        for name, raw in sorted(outputs.items(), key=lambda item: (item[0] == 'CHECKSUMS.sha256', item[0])):
            target = path(name, public=True)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(raw)
        require(current_paths() == (before_paths | {n for n in outputs if n.startswith(C15 + '/')}), 'Unexpected final C015 path change')
        for name, raw in outputs.items():
            require(path(name).read_bytes() == raw, 'Generated output readback mismatch: ' + name)
        for name, raw in observed.items():
            if name not in outputs:
                require(path(name).read_bytes() == raw, 'Non-output file changed: ' + name)
        report.update(status='PACKAGING_WRITTEN_BYTE_READBACK_NOT_FORMAL_PASS', public_write_executed=True)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
