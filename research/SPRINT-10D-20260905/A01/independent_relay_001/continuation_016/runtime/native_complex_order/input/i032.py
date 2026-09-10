from pathlib import Path
import datetime, hashlib, json

HERE=Path(__file__).resolve().parent
W=HERE.parents[3]
PID='relay001/continuation_016_complex_order'
REF=W/'data/relay001/continuation_016_complex_order.refs'
DATA=W/'data/relay001/continuation_016_complex_order.md'
LOG=W/'logs'/PID
def sha(raw): return hashlib.sha256(raw).hexdigest()
def jb(obj): return (json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode('utf8')
def fresh(path,raw):
    with path.open('xb') as f: f.write(raw)
    assert path.read_bytes()==raw

assert not (HERE/'LAUNCH_CONFIG.json').exists()
assert not (W/'results'/PID).exists() and not (W/'memory'/PID).exists()
assert set(p.name for p in LOG.iterdir())=={'preparation'}
bindings=json.loads((REF/'REFS_BINDINGS.json').read_bytes())
assert bindings['problem_id']==PID
for row in bindings['selected_complete_original_references']:
    original=Path(row['source_path']).read_bytes()
    copied=(W/row['staged_workspace_path']).read_bytes()
    assert original==copied and len(copied)==row['bytes'] and sha(copied)==row['sha256']
original=Path(bindings['original_problem']['source_path']).read_bytes()
assert sha(original)==bindings['original_problem']['sha256']
assert DATA.read_bytes().startswith(original)
assert sha(DATA.read_bytes())==bindings['input_sha256']
assert sha((W/'AGENTS.md').read_bytes())==bindings['actual_generation_contract']['sha256']

# These are still task-owned preparation files, not native output. Preserve
# their actual initial revision before adding a precise hypothesis reminder.
for source,name in [(REF/'REFS_BINDINGS.json','initial_REFS_BINDINGS.json'),
                    (REF/'CHECKSUMS.sha256','initial_refs_CHECKSUMS.sha256'),
                    (REF/'LANE_OBJECTIVE.md','initial_LANE_OBJECTIVE.md'),
                    (DATA,'initial_input.md')]:
    fresh(HERE/name,source.read_bytes())
data=DATA.read_bytes()
old=b'Follow the actual workspace AGENTS.md, with the explicit user exceptions\nbelow.'
new=b'Follow the actual workspace AGENTS.md, with the root-assigned scope\nbelow.'
assert data.count(old)==1
data=data.replace(old,new)
old=b'### Explicit user scope overrides for this run'
new=b'### Root-assigned scope for this native subtask'
assert data.count(old)==1
data=data.replace(old,new)
assert data.startswith(original)
DATA.write_bytes(data)
bindings.update(input_bytes=len(data),input_sha256=sha(data))
objective=(REF/'LANE_OBJECTIVE.md').read_bytes()
needle=b'   possible Stokes transitions rather than extrapolating sampled values.\n'
assert objective.count(needle)==1
reminder=(b'   When consulting DLMF 10.19 or a related source, check the actual\n'
 b'   order-domain hypotheses: a positive-real-order asymptotic cannot\n'
 b'   establish a complex-order sector estimate. A reference index for\n'
 b'   zeros is not a quantitative zero-free theorem. Large-argument\n'
 b'   expansions do not replace the fixed-argument, growing-order result\n'
 b'   needed here. Direct J_nu series, Y_nu connection identities or\n'
 b'   exact finite Hankel polynomials may be investigated independently.\n')
objective=objective.replace(needle,needle+reminder)
(REF/'LANE_OBJECTIVE.md').write_bytes(objective)
(HERE/'LANE_OBJECTIVE.template.md').write_bytes(objective)
for row in bindings['new_task_files']:
    raw=(REF/row['path']).read_bytes()
    row.update(bytes=len(raw),sha256=sha(raw))
bindings['finalized_at_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
(REF/'REFS_BINDINGS.json').write_bytes(jb(bindings))
files=sorted(p for p in REF.rglob('*') if p.is_file() and p.name!='CHECKSUMS.sha256')
checks=''.join(sha(p.read_bytes())+'  '+p.relative_to(REF).as_posix()+'\n' for p in files).encode()
(REF/'CHECKSUMS.sha256').write_bytes(checks)

config={
 'problem_id':PID,'state':'PREPARED_NOT_LAUNCHED',
 'input_path':DATA.relative_to(W).as_posix(),
 'reference_dir':REF.relative_to(W).as_posix(),
 'input_sha256':sha(DATA.read_bytes()),
 'refs_bindings_sha256':sha((REF/'REFS_BINDINGS.json').read_bytes()),
 'refs_checksums_sha256':sha(checks),
 'generation_AGENTS_sha256':bindings['actual_generation_contract']['sha256'],
 'launcher_path':str(HERE/'launch.ps1'),
 'launcher_sha256':sha((HERE/'launch.ps1').read_bytes()),
 'configured_model':'gpt-6-astra','configured_reasoning_effort':'ultra',
 'effective_backend_identity':'UNVERIFIED',
 'single_fresh_lead':True,'helpers_authorized':False,'internal_verifier_authorized':False,
 'launch_owner':'root; preparation does not authorize this preparer to start',
 'launch_command':"& '"+str(HERE/'launch.ps1')+"' -Start",
 'native_process_started':False,
 'original_assessment_gate':'native author must save its own assessment before any matching reference read',
 'prepared_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()
}
fresh(HERE/'LAUNCH_CONFIG.json',jb(config))
scope='''# Prepared native complex-order task

Status: PREPARED_NOT_LAUNCHED. This package prepares one fresh native lead;
no process, helper, verifier, memory initialization or initial assessment
has been created by the preparer. The root owns the explicit launch.

The input retains the complete original problem as an exact byte prefix.
Its gate requires the native author to save its own original-first assessment
before opening any matching reference. Seventeen complete source files are
staged with current source-to-copy byte hashes: seven author documents,
eight necessary original code files, and two code-bound arithmetic reports.
Their source paths are provenance only. New task instructions supplement
these references without changing their original bytes. M97R is not an
accepted premise. All new preparation is in this matching logs/preparation
directory; no public file, prior lane, source or account setting was changed.

The actual generation AGENTS.md was read in tool d5b2c6. Existing signed
launcher conventions were read in 520835; the new mathematical prompt was
authored independently. The root-assigned scope requests a single lead,
no internal verifier, and a complete candidate or substantive checkpoint
for root review without a minimum runtime or token quota.

Run launch.ps1 only with the root's explicit -Start. It first checks the
prepared input, every staged original and task instruction, actual AGENTS,
and absence of prior results/memory/terminal evidence, then creates an atomic
one-shot lock. Model configuration is gpt-6-astra/ultra; effective backend
identity remains UNVERIFIED. A static syntax check is preparation evidence,
not an actual launch or a guarantee of future service availability.

PREPARATION_RECEIPT.json and initial_* files preserve the first preparation
revision. LAUNCH_CONFIG.json and the final readback receipt identify the
final input and refs after adding the order-domain hypothesis reminder.
No native mathematical output has been produced or claimed.
'''
fresh(HERE/'PREPARATION_SCOPE.md',scope.encode('utf8'))
print(json.dumps(config,indent=2))
