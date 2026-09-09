"""Freeze this completed lane once, excluding live runtime-owned state.

No checksum self-reference; no overwrite of an earlier manifest.
"""
from pathlib import Path
import hashlib
import json

root=Path.cwd().resolve()
base=root/'results/relay001/continuation_013'
refs=root/'data/relay001/continuation_013.refs/public'
logs=root/'logs/relay001/continuation_013'
lognames=['sphere_probe_v1.log','two_sphere_probe_v1.log','two_sphere_probe_v2.log',
          'freeze_multipoles_v1.log','certify_vortex_v1.log',
          'complete_certificate_v1.log','complete_certificate_v2.log','build_blueprint_v1.log']
deps=['AGENTS.md','data/relay001/continuation_013.md']
for name in ('M70_STATEMENT.md','M70_PROOF.md','M73_STATEMENT.md','M73_PROOF.md'):
    deps.append('data/relay001/continuation_013.refs/after_initial_judgment/'+name)
for name in ('obtain-immediate-conclusions','search-math-results','construct-counterexamples',
             'propose-subgoal-decomposition-plans','direct-proving','identify-key-failures','query-memory'):
    deps.append('.agents/skills/'+name+'/SKILL.md')

scope={'covered':'completed result artifacts, public downloads, selected exact read-only inputs/skills, explicitly named completed computation logs',
       'completed_logs_included':lognames,'read_only_dependencies_included':deps,
       'excluded':['this top-level CHECKSUMS.sha256 itself','all __pycache__ and .pyc runtime caches',
                   'logs/relay001/continuation_013/native.log (live runtime-owned)',
                   'logs/relay001/continuation_013/run_status.json (live runtime-owned)',
                   'any other non-whitelisted logs in the live runtime log directory',
                   'memory/relay001/continuation_013 (mutable append-only native memory)'],
       'earlier_manifest_policy':'helper original CHECKSUMS.sha256 and CHECKSUMS_v2.sha256 preserved, included as ordinary files'}
with (base/'HASH_INPUTS.json').open('x',encoding='utf-8') as f:json.dump(scope,f,indent=2)
files=[]
for folder in (base,refs):
    files.extend(p for p in folder.rglob('*') if p.is_file() and '__pycache__' not in p.parts
                 and p.suffix!='.pyc' and p!=base/'CHECKSUMS.sha256')
files.extend(logs/name for name in lognames)
files.extend(root/name for name in deps)
files=sorted(set(files),key=lambda p:p.relative_to(root).as_posix())
rows=[]
for p in files:
    assert p.is_relative_to(root) and p.is_file()
    rows.append(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(root).as_posix())
with (base/'CHECKSUMS.sha256').open('x',encoding='utf-8') as f:f.write('\n'.join(rows)+'\n')
# Immediate read-back only. This run's live stdout is deliberately not hashed.
for row in (base/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    digest,rel=row.split('  ',1)
    assert hashlib.sha256((root/rel).read_bytes()).hexdigest()==digest
print(json.dumps({'manifest_entries':len(rows),'all_hashes_match':True,
                  'noncyclic':True,'live_runtime_logs_excluded':True}))
