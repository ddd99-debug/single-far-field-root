from pathlib import Path
import datetime, hashlib, json, shutil

R = Path(__file__).resolve().parents[1]
S = R / 'results/frozen/B_002'
assert (R / 'runtime/dispatches/B_002/COMPLETION.json').is_file()
assert S.is_dir()
proof = S / 'B002_SOURCE_REGULARITY_ATTACK.md'
b = proof.read_bytes()
assert b'This section will record' not in b, 'Do not review an unfinished proof'
G = R / 'native/R1'
dest = G / 'input/inbox/B_002'
assert not dest.exists()
shutil.copytree(S, dest)
binding = {'at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
           'author': 'B', 'reviewer': 'R1', 'proof': proof.name,
           'sha256': hashlib.sha256(b).hexdigest(), 'bytes': len(b),
           'review_scope': 'new local complete-history reflection/continuation theorem only; not full M or N2',
           'new_B_author_response_supplied': False,
           'new_C_source_report_supplied': False}
(R / 'runtime/B_REVIEW_003_INPUT_BINDING.json').write_text(json.dumps(binding, indent=2)+'\n', encoding='utf-8')
prompt = '''# CB2D-R007 R1: independent reconstruction of B's full-history continuation theorem

Resume the same native R1 and original problem cb2d/CB2D-R001-20261016. Read AGENTS.md and input/RUN_CLOCK.json, initialize/read native memory, and append the real new review. Preserve prior source/contact reports. Write only new numbered outputs. No other-workspace reads, nested model/agent, Goal/service/Git action, physical auxiliary incidence, free-density construction, or whole-target verifier. Authorized model gpt-6-astra/ultra; unchanged HARD_END 2026-10-18T21:21:40.818543Z. Soft handoff 2026-10-18T17:30:00Z is neither a minimum duration nor a new clock.

The completed author packet is input/inbox/B_002. Verify its FROZEN_MANIFEST.json and read B002_SOURCE_REGULARITY_ATTACK.md in full. It claims a source-specific local continuation theorem at a good regular actual mixed collar where Delta=q Q_barq-bar(q) Q_q is nonzero. This is a mature LOCAL proof for review, not a complete M/N2 candidate. You did not author it. Your prior A002 source report reviewed only the exact v1 used by B, and your A001 contact report is a separate dependency. No new B response or C report is supplied before your first report. Freeze FIRST_REPORT_003.md plus SHA256 and timestamp before reading any later response.

Independently reconstruct the full proof, and locate the exact first gap if one exists:
1. Check that the actual collar supplies the holomorphic graph and one-sided smoothness on an arc WITHOUT inferring an arc in the positive-angular-measure arrival set. Pay the actual source domains of F_t, its fixed full bidisk, the full fixed-end history derivative, actual q/bar(q) conjugacy, every n/cut term, both original walls and phase kernels. No free analytic reference may substitute for the actual source.
2. Recompute the Banach-state equations from both original zero equations. C_t(eta)=overline(F_t(bar eta)) does not mean same-point physical U# conjugacy. Verify the swap matrix, signs, division by the same tangent in both source components, the determinant identity and all retained degeneracies. Does evolution preserve BOTH zeros rather than only B001's real conjugacy sum?
3. Prove or refute the claimed bounded analytic vector field in fixed H-infinity bidisks. Distinguish bounded derivative evaluation at interior roots from an unbounded full differentiation operator. Check state analyticity, Cauchy bounds, invertibility neighborhood, all full-history kernels, joint continuity and no shrinking-domain loss.
4. Check the boundary-initial Picard construction on the actual smooth cap, primitive path independence, uniform path-length and local quasiconvex bounds, continuous boundary derivatives and uniqueness for the actual real-parameter histories. Do not apply an ordinary interior analytic ODE theorem at an unproved analytic boundary.
5. Reconstruct the Schwarz-function conclusion, local injectivity up to the boundary, side reversal/inverse chart, Morera gluing and graph continuation. Check that the continuation matches the SAME original graph and both complete fields; use the exact scoped A001 if that implication is invoked, and retain the distinction between physical analytic continuation and the zero interior source branch.
6. Verify all claimed consequences and novelty against the full old symbol/ratio/phase bodies actually used. In particular no positivity, principal symbol, smooth real ODE or local extension alone proves original-mu nullity. Do not exclude q=0, Delta=0, both Q=0, nonregular endpoints, or any resonant/hidden-fluid branch without proof. A theorem on Delta!=0 does not establish that this sector has the required measure or that its continuation removes the boundary of the ORIGINAL S.

Use your existing full-read ledger with exact-hash reuse only where legitimate. Fully read newly bearing dependencies from input/REFERENCE_CATALOG.json / reference (as installed), including the actual collar if needed. Your own prior audit labels are not proof substitutes. R005 C keeps its original same-source/same-S/original-mu AUDIT_FINDING_ONLY, and no full C-chain acceptance is claimed here. No external theorem is needed if the author pays the stated elementary steps; if you use an external theorem, document and verify its exact hypotheses.

Save results/R007_R1/FIRST_REPORT_003.md, FIRST_REPORT_003.sha256, FIRST_REPORT_FREEZE_003.json, REVIEW_SCOPE_003.md, RESULT_003.md, READ_LEDGER_003.json, STATE_DELTA_003.json, DEPENDENCY_GRAPH_003.mmd and CHECKSUMS_003.sha256. Give the exact reviewed object hash, reconstructed theorem assumptions/conclusion, first unsupported line if any, zero/rank/measure scope, and one actionable next mathematical decision. If it passes, report only the scoped AUDIT_FINDING_ONLY. Any genuinely new proof repair you supply is reviewer-authored and needs a different checker; do not independently accept it yourself. Do not invent a whole-target submission or terminate R007. Return a local checkpoint for main's second synthesis.
'''
p = R / 'input/prompts/R1_B_CONTINUATION_003.md'
assert not p.exists()
p.write_text(prompt, encoding='utf-8')
print(json.dumps(binding))
