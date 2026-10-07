from pathlib import Path
import hashlib, json, shutil, datetime

R=Path(__file__).resolve().parent.parent
G=R/'.runtime/generation'
C=R/'continuation_016'
lane='continuation_016_actual_source'
refs=G/'data/relay001'/f'{lane}.refs'
assert not refs.exists()
refs.mkdir()
items=[]
for folder,names in [('continuation_016_tail_attack',['PROOF.md','METHOD.md','RESULT.md','RESUME.md','quadratic_base.py','commutator_diagnostics.py','certify_blocks.py']),('continuation_016_quadratic_continue',['PROOF.md'])]:
    for name in names:
        a=G/'results/relay001'/folder/name
        b=refs/(('prior_' if folder.endswith('quadratic_continue') else '')+name)
        shutil.copyfile(a,b)
        items.append({'source':a.relative_to(R).as_posix(),'copy':b.relative_to(R).as_posix(),'bytes':a.stat().st_size,'sha256':hashlib.sha256(a.read_bytes()).hexdigest()})
base=(C/'inputs/ORIGINAL_PROBLEM.md').read_text(encoding='utf-8-sig').split('## Independent research protocol')[0]
prompt=base+'''
## Native A actual nonlinear-source attack

CONTRACT_REVISION=A_INDEPENDENT_RELAY_V1_20260908; DEVICE=A.
Use native AGENTS.md, problem_id=relay001/continuation_016_actual_source.
Configured mathematical role gpt-6-astra/ultra, effective backend UNVERIFIED.
Read the complete original target and SAVE your independent assessment in
native memory before opening only this task's staged selected references.
No B narrative or inherited route ranking is supplied. No helper/verifier
calls: root runs fresh verification separately. No installs/upgrades, config,
Git, Goal, B operations, publishing, purchases or reset redemption.

New substantive input, rather than repeating the preceding task: the prior
native task has derived an explicit real-radial comparison sequence x0_l,
the actual infinite first-trace correction R_l with a nonzero factorial-cubed
leading term, exact entire order 1/3 and type tau_r=3[b^4/(4r)]^(1/3), the
actual radial commutator B, and the necessary implication QTAIL => the actual
two-wall quadratic source Phi has order <=1/2 with type <=sqrt(2ab).
This whole candidate is now being sent to fresh M96; no pending acceptance is
a premise. Check every used assertion from its complete supplied derivation.
The previous generic m=0 inverse proof is supplied in full and is not inferred
from historical PASS. Treat diagnostics as finite nonpremises.

Attack the exact remaining multiplication and TWO-RADIUS SUBTRACTION for
the actual quadratic source. You may prove an unbounded-coefficient lower
bound, determine exact directional growth of Phi, establish a rigorously
controlled cancellation that changes the route, or choose a more decisive
endpoint-connected method if the new input exposes one. Do not stop merely
because a new hypothesis is unverified: formulate and test it.

Root's NEW UNPROVED OBSERVATION to test, not a premise or prescribed route:
the large exponential scales gamma_a=b^2/a and gamma_b=b match after applying
the real wall multiplier Q_l~(a/b)^(l+1). The order-1/3 correction types also
match: tau_a*(a/b)^(1/3)=tau_b. Thus separate exponential indicators or separate
radial type estimates cannot exclude exact two-wall cancellation. A useful
next calculation may be matched asymptotics of the ACTUAL products and the
Q_l multiplier including the first surviving coefficient, with uniform
remainders and all conjugate cross terms. At the coefficient level a product
between factorial and factorial-cubed sequences has a possible sublinear
saddle n of size l^(1/3). This heuristic must be derived or rejected, not
hidden as a theorem. The exact angular product is Legendre/associated-Legendre,
not a monomial convolution; account for its lower-degree contributions.

For any negative QTAIL conclusion require a nonzero surviving term on an
unbounded sequence with rigorous control; for a positive conclusion require
the actual weighted rapid estimates. Huge finite s_l values or visible
cancellation cannot decide either. Replacing the source with an arbitrary
entire function or removing one cross term does not test the physical
source. Do not merely change incidence again to obtain one more finite jet.
Any result about this auxiliary route must retain its limited consequence:
it does not prove the original coefficient-one obstacle theorem or pair.

Use actual primary public retrieval and necessary installed-runtime
computation where useful, preserving full mathematical statements/proofs,
actual code/output/errors, METHOD, RESULT, RESUME, STATE_DELTA, and stable
mathematical checksums. Write only this lane's matching results, memory, logs
and reference folder. Do not include live status/logs in immutable checksums.
No forced minimum runtime/token count; if this new input yields a substantive
honest checkpoint, save its exact next arrow instead of an empty loop.
'''
p=G/'data/relay001'/f'{lane}.md'
assert not p.exists()
p.write_text(prompt,encoding='utf-8')
(C/'inputs/NATIVE_ACTUAL_SOURCE_INPUT.md').write_bytes(p.read_bytes())
(C/'inputs/NATIVE_ACTUAL_SOURCE_BINDING.json').write_text(json.dumps({'prepared_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'input_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'references':items},indent=2)+'\n',encoding='utf-8')
launcher=(R/'.runtime/run_native_c016_tail_attack.ps1').read_text(encoding='utf-8-sig').replace('continuation_016_tail_attack',lane)
target=R/'.runtime/run_native_c016_actual_source.ps1'
assert not target.exists()
target.write_text(launcher,encoding='utf-8')
print(json.dumps({'lane':lane,'launcher':str(target),'source_files':len(items),'input_sha256':hashlib.sha256(p.read_bytes()).hexdigest()}))
