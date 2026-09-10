from pathlib import Path
import hashlib,shutil,json
from datetime import datetime,timezone
relay=Path(__file__).resolve().parent.parent
runtime=relay/'.runtime'/'generation'
c=relay/'continuation_016'
lane='continuation_016_all_mode'
refs=runtime/'data'/'relay001'/(lane+'.refs')
assert not refs.exists()
refs.mkdir()
src=runtime/'results'/'relay001'/'continuation_016'
bindings=[]
for name in ['PROOF.md','SCOPED_STATEMENT.md','spectral_diagnostics.py','COMPUTATION_RAW.json']:
    p=src/name;d=refs/name;shutil.copyfile(p,d)
    bindings.append({'source':str(p.relative_to(relay)),'copy':str(d.relative_to(relay)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
base=(c/'inputs'/'ORIGINAL_PROBLEM.md').read_text(encoding='utf-8-sig').split('## Independent research protocol')[0]
prompt=base+'''
## Native all-mode continuation, within current independent A research

CONTRACT_REVISION=A_INDEPENDENT_RELAY_V1_20260908; DEVICE=A.
Configured mathematical roles gpt-6-astra / ultra; effective backend UNVERIFIED.
Use native AGENTS.md, append-only native memory, exact theorem retrieval and
primary public literature. This is a new bounded continuation of the method
selected independently in the immediately preceding native C016 author run.
It is not a new assumption that this method succeeds. No B narrative or
controller route ranking is supplied. The original endpoint above is OPEN.

Use problem_id=relay001/continuation_016_all_mode. Initialize fresh memory.
Read the full original problem above first and record your current independent
mathematical assessment. Then read the complete proof and actual diagnostic
source/results staged in data/relay001/continuation_016_all_mode.refs. These
are the preceding A author's claims, NOT independently accepted premises.
Read the exact degree-one seed, equations (M),(REC), rapid smooth-trace
condition (R), and their complete derivation. Verify the equations you use.

The preceding native author actually replaced a failing hard cutoff by two
free tail coefficients. The low coefficients stabilized while the first
unenforced residual decreased. This is Decimal evidence, not a convergence
theorem or even a certified finite enclosure. The substantive next question
is whether the all-degree system (M) has a rapidly decaying solution (R).
Pursue this now by an actual proof or countertest, not a checkpoint restatement.
You may derive a discrete invariant, a stable/unstable recurrence splitting,
weighted operator estimates, an exact generating function, or another method
you choose. Do not assume that any one of these suggestions works. Test the
full infinite boundary conditions and outgoing versus incoming components;
solvability of each finite truncation does not select a smooth solution.

If you obtain a rigorous linear solution, continue to the first nonlinear
solvability/obstruction question, including real wall heights, degeneracy at
the poles and possible second-order compatibility. A linear result is not a
physical equal-data pair. If this path fails, preserve the exact failure and
make a substantive repair or change of mechanism with actual equations.
Only epsilon=1 supplies the original coefficient-one plane illumination.
Do not silently replace it by the seed or mixed incident waves.

Write ONLY to results/relay001/continuation_016_all_mode,
memory/relay001/continuation_016_all_mode,
logs/relay001/continuation_016_all_mode and this lane's .refs directory.
Never modify frozen C016 results or other lanes, B, Git, Goal, shared config
or services. Keep complete statements/proofs, actual scripts and outputs,
source scopes, dependencies, RESULT, RESUME and STATE_DELTA. Exclude changing
logs and final/status files from immutable proof manifests.
Use at most one indispensable bounded native helper, same model/effort.
The controller will submit complete claims to separate fresh Rethlas
verification. Do not duplicate verifier requests. No scoped PASS or subprocess
exit completes the original Goal. Continue useful repairs without individual
lemma prompts; no minimum runtime, token consumption or empty loop is required.
Use installed runtime only. No installs, upgrades, purchases, reset redemption,
new paid APIs, model switches, publication or merges. Preserve final independent
verification capacity and report actual limitations candidly.
'''
dest=runtime/'data'/'relay001'/(lane+'.md')
assert not dest.exists();dest.write_text(prompt,encoding='utf-8')
(c/'inputs'/'NATIVE_ALL_MODE_INPUT.md').write_bytes(dest.read_bytes())
(c/'inputs'/'NATIVE_ALL_MODE_BINDING.json').write_text(json.dumps({'prepared_at_utc':datetime.now(timezone.utc).isoformat(),'input_sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'references':bindings},indent=2)+'\n')
script=(relay/'.runtime'/'run_native_c016.ps1').read_text(encoding='utf-8-sig').replace('continuation_016','continuation_016_all_mode')
old="'Use native AGENTS.md and solve the exact original problem in data/relay001/continuation_016_all_mode.md."
start=script.index(old)
end=script.index("' `",start)+1
script=script[:start]+"'Use native AGENTS.md and the full current task in data/relay001/continuation_016_all_mode.md, problem_id=relay001/continuation_016_all_mode and its matching reference_dir. Follow the staged original-problem-first reading requirement and exact output boundaries. Continue the actual all-degree smooth-solvability question from the previous independent native author. Perform substantive mathematics and necessary computation; neither a finite truncation nor a local result is the original endpoint.'"+script[end:]
launch=relay/'.runtime'/'run_native_c016_all_mode.ps1'
assert not launch.exists();launch.write_text(script,encoding='utf-8')
print(json.dumps({'input':str(dest),'launcher':str(launch),'references':len(bindings)},indent=2))
