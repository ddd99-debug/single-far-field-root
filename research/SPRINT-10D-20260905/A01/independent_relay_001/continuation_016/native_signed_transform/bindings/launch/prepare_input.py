from pathlib import Path
import json, hashlib, datetime
R=Path(r"G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001")
W=R/".runtime/generation"
name="continuation_016_signed_transform"
old="continuation_016_actual_source"
src=W/"results/relay001"/old
ref=W/"data/relay001"/(name+".refs")
assert not ref.exists()
ref.mkdir()
paths=[(src/"PROOF.md","ACTUAL_SOURCE_PROOF.md"),(src/"METHOD.md","ACTUAL_SOURCE_METHOD.md"),(src/"RESUME.md","ACTUAL_SOURCE_RESUME.md"),(src/"certify_blocks.py","certify_blocks.py"),(src/"quadratic_base.py","quadratic_base.py"),(src/"matched_source.py","matched_source.py"),(src/"algebra_checks.py","algebra_checks.py")]
oldref=W/"data/relay001"/(old+".refs")
paths.extend([(oldref/"PROOF.md","TAIL_PROOF.md"),(oldref/"prior_PROOF.md","M02_COMPLETE_PROOF.md")])
rows=[]
for p,n in paths:
 b=p.read_bytes(); (ref/n).write_bytes(b)
 assert (ref/n).read_bytes()==b
 rows.append(dict(source=str(p),staged=n,size=len(b),sha256=hashlib.sha256(b).hexdigest()))
original=(W/"data/relay001"/(old+".md")).read_text(encoding="utf-8").split("## Native A actual nonlinear-source attack")[0]
new=original+"""## Native A signed-transform continuation

CONTRACT_REVISION=A_INDEPENDENT_RELAY_V1_20260908; DEVICE=A.
problem_id=relay001/continuation_016_signed_transform.
Required mathematical role gpt-6-astra/ultra, effective backend UNVERIFIED.
Read the full original target first and SAVE your own independent assessment
in native memory BEFORE opening the matching staged references. References
contain actual mathematical derivations, not historical verdicts or B
narrative. No helper or verifier calls; root separately submits complete
candidates for fresh verification. No installs, upgrades, configuration,
Git, Goal, B operations, publishing, reset redemption, or purchases.

The newly completed actual-source proof derives the exact signed ALL-SHELL
formula (27), the exact shifted amplitudes (26), and Theorem 7: a uniformly
positive surviving individual top-shell amplitude Lambda/m after both cross
terms and both radii are combined. The complete proof and every used M02/tail
dependency are supplied, without importing their audit verdicts. Verify any
used claim from its derivation. Full-source diagnostics remain NONPREMISES.

There is now a concrete next step: attack the COMPLETE SIGNED SUM or an
equivalent exact transform of the actual source, with every lower Legendre
shell and both radii retained. Test whether the new matched term yields an
unbounded-sequence lower bound violating (40), or whether an exact structural
cancellation blocks it. Do not replace actual coefficients by merely similar
factorial sequences. Do not add another incident path or another finite jet.

Root has an UNPROVED suggestion, not a prescribed method or premise:
For z=iR, i^(-l)P_l(iR) is a real polynomial with nonnegative coefficients.
The real rotated U sequence contributes an exponential-scale transform;
the V sequence has factorial-cubed scale. An exact odd-sector transform can
combine the two conjugate products before estimating. A signed cubic saddle
may carry an oscillating exp(const*R^(1/3)) factor. The two-radius multiplier
aligns exponential scales, so its first surviving amplitude must be handled
as an operator, not discarded. Ordinary coefficient O(1/m) errors are
insufficient for a relative bound after alternating cancellation. Explore
analytic continuation of the exact coefficient recurrences, generating/Borel
transforms, or the exact bulk identity if useful; primary sources must be
fully context checked before use. Consider complex-direction growth or
support/singularity arguments only with their actual hypotheses proved.
You may reject this suggestion and choose a more decisive endpoint-connected
method. Formulate unproved hypotheses and actually attack them.

Any negative QTAIL result must prove a nonzero lower bound on an unbounded
sequence for the actual infinite mismatch; any positive result must prove
its actual weighted rapid estimates. Keep all low degrees, all lower shells,
uniform error ranges and radial continuation. A finite N computation, a
hypergeometric surrogate, a local maximal term, a one-wall indicator, or an
exact cancellation for an auxiliary sequence is not the actual conclusion.
Even a proved QTAIL failure excludes only this selected auxiliary route;
it does not prove original uniqueness or an exact physical pair.

Persist substantive complete statements/proofs, successful and failed tests,
primary retrieval scope, exact code/output, METHOD, RESULT, RESUME,
STATE_DELTA and checksums. Write only this problem's matching results,
memory, logs and reference directory. Use only the existing standard-library
native interpreter when needed:
C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe
You may execute that permitted installed interpreter but not inspect outside
this generation workspace. Copied numerical code output paths still name
the old lane: BEFORE running, make and preserve a new version targeting this
lane, assert its exact source changes, and never overwrite old outputs.
No forced minimum duration or token use; perform the real next mathematical
attack. A substantive result with a newly precise open arrow is an honest
checkpoint, not a terminal original Goal or automatic reason to loop.
"""
data=new.encode("utf-8")
task=W/"data/relay001"/(name+".md")
with task.open("xb") as f:f.write(data)
pub=R/"continuation_016/inputs"
for p,b in [(pub/"NATIVE_SIGNED_TRANSFORM_INPUT.md",data),(pub/"NATIVE_SIGNED_TRANSFORM_BINDING.json",(json.dumps({"at_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"input_sha256":hashlib.sha256(data).hexdigest(),"original_target_preserved":True,"source_native_actual_terminal":{"root_chunk":"b6db31","exit_code":0,"finished_at_utc":"2026-09-10T13:36:23.6580894Z"},"references":rows,"scope":"New actual signed-sum research; no verdict premise; no endpoint claim."},ensure_ascii=False,indent=2)+"\n").encode())]:
 with p.open("xb") as f:f.write(b)
oldlaunch=R/".runtime/run_native_c016_actual_source.ps1"
launch=oldlaunch.read_bytes().replace(old.encode(),name.encode()).replace(b"Attack the actual infinite nonlinear tail or make a substantive endpoint-directed method change as specified in this input.",b"Attack the actual complete signed sum or an equivalent exact transform as specified in this input.")
dest=R/".runtime/run_native_c016_signed_transform.ps1"
with dest.open("xb") as f:f.write(launch)
print(json.dumps({"input":str(task),"input_sha256":hashlib.sha256(data).hexdigest(),"refs":rows,"launcher":str(dest),"launcher_sha256":hashlib.sha256(launch).hexdigest()},indent=2))
