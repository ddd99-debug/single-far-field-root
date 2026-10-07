from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, shutil, sys
sys.stdout.reconfigure(encoding='utf-8')
relay=Path(__file__).resolve().parent.parent
gen=relay/'.runtime/generation'; c=relay/'continuation_016'
lane='continuation_016_tail_attack'; source=gen/'results/relay001/continuation_016_quadratic_continue'
refs=gen/'data/relay001'/f'{lane}.refs'
assert not refs.exists()
refs.mkdir()
bindings=[]
for name in ['PROOF.md','GEOMETRY.md','FOURTH_ORDER.md','RESULT.md','RESUME.md','certify_blocks.py','quadratic_diagnostics.py']:
    a=source/name; b=refs/name; shutil.copyfile(a,b)
    bindings.append({'source':a.relative_to(relay).as_posix(),'copy':b.relative_to(relay).as_posix(),'sha256':hashlib.sha256(a.read_bytes()).hexdigest()})
base=(c/'inputs/ORIGINAL_PROBLEM.md').read_text(encoding='utf-8-sig').split('## Independent research protocol')[0]
prompt=base+'''
## Native actual-tail attack, independent A continuation

CONTRACT_REVISION=A_INDEPENDENT_RELAY_V1_20260908; DEVICE=A.
Use native AGENTS.md, problem_id=relay001/continuation_016_tail_attack,
matching reference_dir only, configured gpt-6-astra/ultra. Effective backend
UNVERIFIED. Read the complete original target first and SAVE an independent
assessment through native memory before opening the staged selected references.
No B narrative or old controller route ranking is supplied. The selected
previous author claims are undergoing separate fresh M95, not accepted merely
by subprocess exit. Derive or check the precise statements you actually use.

The preceding author has advanced the j1 two-sphere route through a complete
cubic real-wall jet on explicit incidence I3 with I3(1)=the original plane.
Its fourth trace equation is reduced to actual QTAIL4. It has not established
any exact nonzero-parameter zero-wall family or any original endpoint pair.

Perform a substantive attack on the actual unresolved tail, rather than
another automatic higher finite jet. You may choose the actual fourth source
QTAIL4, the original actual quadratic QTAIL, or a more decisive mathematical
method connected to the original endpoint. Do not assume the preceding route
is mandatory or its final arrow is correct. A promising concrete possibility
is to derive large-degree asymptotics or exponential-type singularity data
from the now explicit infinite paired inverse, including quantitative control
of its remainder, and test whether nonlinear products can cancel the
incoming component. Finite huge coefficients, numerical agreement, or an
upper bound alone do not prove a nonrapid tail. Any exclusion must cover an
unbounded sequence of actual coefficients. Any positive tail statement must
establish the required weighted bounds, all polar and resonance conditions.
No prerequisite of an already verified new idea is imposed: propose and test
new hypotheses honestly. If a route fails, save the exact failure and make
useful repairs autonomously.

You may inspect primary public literature with actual native retrieval and
use necessary computations in the installed runtime. Do not merely move the
open scalar condition to order five by changing the incidence again. If an
entire-path correction is used, pursue a substantive convergence/integration
or fixed-endpoint argument and state the missing theorem exactly. Never
represent an auxiliary incident field, a formal jet, or small residual as
the prescribed physical scattering solution.

No additional helper or verifier calls: root separately audits complete
claims and preserves final verification capacity. Write ONLY this lane's
results, memory, logs and matching refs. Preserve frozen sources and all
actual failures. Produce complete statements/proofs, source and code/raw
outputs, RESULT/RESUME/STATE_DELTA and immutable mathematical checksums;
exclude live logs/status from immutable manifests. No B, Git, Goal, publication,
merge, shared config/service changes, installs/upgrades, new paid APIs,
model changes, purchases or reset redemption. A complete scoped candidate or
substantive unresolved input is a checkpoint, never completion of the original
Goal. No artificial minimum time/token consumption or empty loop.
'''
dst=gen/'data/relay001'/f'{lane}.md'
assert not dst.exists(); dst.write_text(prompt,encoding='utf-8')
(c/'inputs/NATIVE_TAIL_ATTACK_INPUT.md').write_bytes(dst.read_bytes())
(c/'inputs/NATIVE_TAIL_ATTACK_BINDING.json').write_text(json.dumps({'prepared_at_utc':datetime.now(timezone.utc).isoformat(),'input_sha256':hashlib.sha256(dst.read_bytes()).hexdigest(),'references':bindings},indent=2)+'\n',encoding='utf-8')
launcher=(relay/'.runtime/run_native_c016_quadratic_continue.ps1').read_text(encoding='utf-8-sig').replace('continuation_016_quadratic_continue',lane).replace('Continue the actual full nonlinear second-order problem specified in this input.','Attack the actual infinite nonlinear tail or make a substantive endpoint-directed method change as specified in this input.')
target=relay/'.runtime/run_native_c016_tail_attack.ps1'
assert not target.exists(); target.write_text(launcher,encoding='utf-8')
print(json.dumps({'lane':lane,'references':bindings,'launcher':str(target)},indent=2))
