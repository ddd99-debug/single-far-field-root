from pathlib import Path
import hashlib, json

root = Path(__file__).resolve().parent
workspace = root.parents[4]
digest = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
audit_path = root/'FINAL_FREEZE_AUDIT.json'
manifest = root/'CHECKSUMS.sha256'
assert not audit_path.exists() and not manifest.exists(), 'Refusing to rewrite frozen audit/manifest'

baseline_checks = []
for baseline in [root.parent/'FROZEN_BASELINE.json', root/'RECOVERY_FROZEN_BASELINE.json']:
    entries = json.loads(baseline.read_text(encoding='utf-8-sig'))['files']
    for rel, expected in entries.items():
        p = (workspace/rel).resolve()
        assert p.is_relative_to(workspace), rel
        assert p.is_file() and digest(p)==expected, f'Frozen mismatch: {rel}'
    baseline_checks.append({'baseline':str(baseline.relative_to(workspace)),
                            'sha256':digest(baseline), 'files_checked':len(entries), 'mismatches':0})

index = json.loads((root/'VERIFICATION_INDEX.json').read_text(encoding='utf-8-sig'))
for item in index['packets']:
    assert item['verdict']=='correct' and item['critical_errors']==0 and item['gaps']==0
    d = root/item['packet']
    for name, expected in item['sha256'].items():
        assert digest(d/name)==expected, f'Packet altered after verification: {d/name}'

helper_checks = []
for subdir in ['cauchy_helper_001','positive_shell_audit_001']:
    d = root/subdir
    entries = (d/'CHECKSUMS.sha256').read_text(encoding='utf-8-sig').splitlines()
    count = 0
    for line in entries:
        if not line.strip():
            continue
        expected, rel = line.split(None,1)
        rel = rel.strip().lstrip('*')
        p = (d/rel).resolve()
        assert p.is_relative_to(d), f'Helper manifest path outside packet: {rel}'
        assert digest(p)==expected, f'Frozen helper mismatch: {p}'
        count += 1
    helper_checks.append({'packet':subdir,'files_checked':count,'mismatches':0})

before = [p for p in root.rglob('*') if p.is_file()]
audit = {'problem_id':'relay001/main','terminal_verdict':'CHECKPOINT',
         'original_goal_resolved':False,'scope':'recovery001 outputs only',
         'prior_baselines':baseline_checks,'frozen_helper_packets':helper_checks,
         'fresh_scoped_native_acceptances':len(index['packets']),
         'final_manifest_entries':len(before)+1,
         'manifest_exclusion':'Only CHECKSUMS.sha256 itself; FINAL_FREEZE_AUDIT.json is included',
         'no_post_freeze_file_mutation_authorized_in_this_execution':True}
audit_path.write_text(json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8',newline='\n')
files = sorted((p for p in root.rglob('*') if p.is_file() and p != manifest),
               key=lambda p:p.relative_to(root).as_posix())
assert len(files)==audit['final_manifest_entries']
manifest.write_text(''.join(f'{digest(p)}  {p.relative_to(root).as_posix()}\n' for p in files),
                    encoding='utf-8',newline='\n')
for line in manifest.read_text(encoding='utf-8').splitlines():
    expected, rel = line.split('  ',1)
    assert digest(root/rel)==expected
print(json.dumps({'all_checks_passed':True,'baseline_files':[r['files_checked'] for r in baseline_checks],
                  'helper_checks':helper_checks,'manifest_entries':len(files),
                  'manifest_sha256':digest(manifest),'final_audit_sha256':digest(audit_path)},indent=2))
