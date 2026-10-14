"""Operational byte/status inventory; no mathematical computation or Git writes."""
from pathlib import Path
import datetime
import hashlib
import json

ROOT = Path(__file__).resolve().parents[3]
STAGE = Path(__file__).resolve().parents[1]
OPS = Path('/home/ddd/src/Pharos/runtime/ops/20261013T170103Z')
DELIVERY = STAGE / 'delivery'
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
old_path = DELIVERY / 'FULL_STAGE_OBJECT_INDEX.json'
old = json.loads(old_path.read_text()) if old_path.exists() else {}
old_items = {x['path']: x for x in old.get('objects', [])}
bindings = {}
for receipt in sorted(OPS.glob('*REMOTE*READBACK*.json')):
    try:
        data = json.loads(receipt.read_text())
    except (OSError, ValueError):
        continue
    for row in data.get('files', []):
        if not (row.get('path_bound') and row.get('remote_bytes_equal')):
            continue
        full = row.get('path', '')
        if '/stage/' not in full:
            continue
        local = full.split('/stage/', 1)[1]
        key = (local, row.get('sha256'))
        bindings.setdefault(key, []).append({
            'commit': data.get('payload_commit'), 'path': full,
            'sha256': row.get('sha256'), 'receipt': str(receipt),
        })

facts = sorted(x.stem for x in (ROOT / 'fact_graph/facts').glob('*.md'))
accepted_a05 = {
    'authors/A/round05/STATEMENT.md': '9f069a44654c9f9014b947e9f43654d929ed13837235463d93319e45c1c2e8e6',
    'authors/A/round05/WHOLE_PROOF.md': '93c09f12369a3361542edd731b43eba38305191a29033d7a0f5ce6fd576bdd61',
    'authors/A/round05/FROZEN_OBJECT.json': '6d96a5c5c7a48b007972efe09b8fecb4a9e0ea1cb670a4a40d3edf62a1b3c421',
}
accepted_b05 = {
    'authors/B/round05/SUBMITTED_STATEMENT.md': '5eabc81861a937436106fc5e1de954842d8f17ec164796fe68c983749cf98575',
    'authors/B/round05/SUBMITTED_PROOF.md': '25924ac9902e8abc4ad79091e8bf02d5f59a354c373ce7a556dbbc2f34ab92dc',
    'authors/B/round05/CALL_PAYLOAD.json': '676696fe7f9fb4773a4c33de993db4d5ace2e29cf0c7c30916cda953c4bb3283',
}
objects, unstable = [], []
for path in sorted(STAGE.rglob('*')):
    if not path.is_file() or path.is_symlink():
        continue
    rel = path.relative_to(STAGE).as_posix()
    if '.checkpoint-drafts/' in rel or '__pycache__/' in rel:
        continue
    if rel in {'delivery/FULL_STAGE_OBJECT_INDEX.json', 'delivery/UNUPLOADED.json'}:
        continue
    try:
        before = path.stat()
        content = path.read_bytes()
        after = path.stat()
    except OSError:
        unstable.append(rel)
        continue
    if before.st_size != after.st_size or before.st_mtime_ns != after.st_mtime_ns:
        unstable.append(rel)
        continue
    sha = hashlib.sha256(content).hexdigest()
    prior = old_items.get(rel, {})
    if accepted_b05.get(rel) == sha:
        status = 'NATIVE_ACCEPTED f366476c1c676ab0; exact full graph/source/log bound; fact_get proof prefix truncation retained in B05_MAIN_ACCEPTANCE_BINDING; exact cubic14jet scope only'
    elif accepted_a05.get(rel) == sha:
        status = 'NATIVE_ACCEPTED ca96da6a801f83a9; exact complete object bound by control/A05_MAIN_ACCEPTANCE_BINDING.json; scoped D0/Pnonzero exclusion only'
    elif prior.get('sha256') == sha and 'ACCEPTED' in prior.get('status', ''):
        status = prior['status']
    elif rel.startswith('authors/A/round05/'):
        status = 'AUTHOR_UNVERIFIED_OR_CONTROL; only exact S/P/payload hashes separately bound to ca96da6a801f83a9 are accepted; postterminal Pzero work remains unverified'
    elif rel.startswith('authors/') or rel.startswith('math-main/'):
        status = 'AUTHOR_UNVERIFIED unless an exact separate native binding applies'
    elif rel.startswith('independent/'):
        status = 'EXPOSED_NONAUTHOR_ADVICE; exact read/version scopes in role ledger'
    elif rel.startswith('materials/'):
        status = 'FIXED_SOURCE_CONTEXT; acquired does not imply read or accepted'
    elif rel.startswith('baseline/'):
        status = 'BASELINE_EVIDENCE; exact native scope and reading ledger govern'
    else:
        status = 'CONTROL_OR_DELIVERY_EVIDENCE; not a mathematical fact'
    remote = bindings.get((rel, sha), [])
    # Keep previously observed exact bindings, even when an old receipt rotates.
    if prior.get('sha256') == sha:
        for item in prior.get('exact_current_remote_bindings', []):
            if item not in remote:
                remote.append(item)
    objects.append({'path': rel, 'bytes': len(content), 'sha256': sha,
                    'status': status, 'exact_current_remote_bindings': remote})

result = {'at_utc': now, 'stage': STAGE.name, 'research_continues': True,
          'entry_fact_count': 32, 'graph_count': len(facts), 'actual_fact_ids': facts,
          'new_native_facts': ['352e15c5acb74e86', 'aa913544e84338bb', '2978768bbff6e4fe', 'ca96da6a801f83a9', 'f366476c1c676ab0'],
          'self_hash_policy': 'Index and UNUPLOADED excluded; later archive receipt binds them',
          'unstable_files_not_counted': unstable, 'objects': objects}
old_path.write_text(json.dumps(result, indent=2) + '\n')
unbound = [{k: x[k] for k in ('path', 'bytes', 'sha256', 'status')}
           for x in objects if not x['exact_current_remote_bindings']]
(DELIVERY / 'UNUPLOADED.json').write_text(json.dumps({
    'at_utc': now, 'meaning': 'No exact current remote byte binding observed; not proof of remote absence',
    'objects': unbound, 'unstable_files_not_counted': unstable,
}, indent=2) + '\n')
print(json.dumps({'at_utc': now, 'objects': len(objects),
                  'not_exactly_bound': len(unbound), 'unstable': len(unstable),
                  'graph_count': len(facts)}))
