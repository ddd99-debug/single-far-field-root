from pathlib import Path
import shutil,json,hashlib,datetime
R=Path(__file__).resolve().parents[1]
assert (R/'runtime/dispatches/C_002/COMPLETION.json').is_file(),'Replace completed C slot only'
G=R/'native/B';src=R/'reviews/reference/frozen_v1';dst=G/'input/frozen_reference_v1';assert not dst.exists();shutil.copytree(src,dst)
shutil.copytree(R/'results/frozen/A_001',G/'input/inbox/A_001')
shutil.copytree(R/'results/frozen/R1_CONTACT_001',G/'input/inbox/R1_CONTACT_001')
prompt='''# CB2D-R007 B: execute a second actual-source attack from the newly paid reference structure

Resume your existing native B session and the same problem cb2d/CB2D-R001-20261016. Read AGENTS.md and input/RUN_CLOCK.json; initialize/read native memory and append exact new findings. Preserve B001 and old originals. Write only new numbered outputs in this workspace. No nested agents/models, other-workspace access, Goal/service/Git changes, auxiliary physical incidence or matching, free-density physical construction, or whole-target verifier call. The original six-hour HARD_END remains 2026-10-18T21:21:40.818543Z; soft handoff 2026-10-18T17:05:00Z is not a required duration. Native gpt-6-astra/ultra is authorized. You occupy C's completed slot; capacity remains main plus at most three roles.

You have a concrete new source input to test, not another request to invent a small lemma. Fully read the exact hash-bound input/frozen_reference_v1/A002_FULL_SOURCE_REFERENCE_TRANSPORT.md. This frozen A002 remains AUTHOR_RESEARCH while R1 independently reconstructs it; independently verify any part you use and record conditional use until its review is adjudicated. It asserts that the original interior zero identity makes the full mixed reference entire in its interior characteristic coordinate; the two references split the actual exterior field; their two-wall differences are opposite entire Helmholtz fields. The full original moving arc remains. It derives the complete local system

0 = R_f(b(t),g(t)) + (i/2) integral[t0,t] J((b(t)-b(s))(g(t)-bar b(s))) f(s) ds,
f=q or bar q, g=phi(b), phi holomorphic on the actual exterior collar,

where R_f is analytic in its two field variables and still contains all original fixed reference, full-wall n terms and histories. The conjugated kernel remainder K-bar K is not zero. Your B001 rank reduction and complex residual remain present, including d=0.

Make an actual attempt to close M or to obtain a genuinely source-valid continuation/exclusion on the forced same-S positive-original-mu mixed witness using THIS stronger complete-source system. First compare the old full R005 symbol/phase and R006 ratio/forcing bodies, so nonzero principal determinant or smooth ODE solvability is not called new analytic regularity. Investigate whether the exterior holomorphic graph constraint plus the original q-conjugacy and paid analytic R_f supplies an analytic boundary regularity/continuation theorem. Derive its true principal and lower-order/nonlocal conditions, and either prove the needed estimate/continuation or identify a precise actual remaining obstruction. Do not assume analytic inner geometry, free q, a positive-measure arc, finite/proper projection, or a new conditioned angular measure. No arbitrary-density model can refute the original-source statement.

In the d!=0 / Delta!=0 sector, determine what is genuinely paid and what remains before a boundary regularity theorem is applicable. Retain all degenerate sectors and their original-mu coverage; there is no permission to discard them. If this method fails, attempt a substantively different consequence of the exact two-component/entire-transition source structure toward the same actual witness, rather than repeating the fat-Cantor example, defining another necessary condition, or merely requesting a new theorem. If no second consequence is mathematically executable, give the specific checked reason and freeze the real attempt; do not manufacture a route or a terminal result.

The frozen A001 contact theorem and its new R1 report are supplied in input/inbox for an optional dependence: graph extension, both full-phase extension, and physical continuation are equivalent at a regular actual mixed collar. If used, read the bearing author proof, not only the verdict. The review is scoped; it neither forces the premise nor removes mass from the original S. A new proof you add is author work, not an independent extension of that review.

Use the original k,d, unit p, actual q_-/q_+, full walls, both phases, full E/J/log terms and n, all resonance kernels, hidden fluid and actual endpoint correlations throughout. R005 C retains only its old same-source/same-S/same-original-mu AUDIT_FINDING_ONLY. Distinguish an existing identity, a new estimate or theorem, and an unproved sufficient route. Main is separately attacking original plane-annihilation and full annular resonance; C is probing a different full-source global mechanism. Do not stop the whole round on returning.

Save results/R007_B/B002_SOURCE_REGULARITY_ATTACK.md, RESULT_002.md, STATE_DELTA_002.json, DEPENDENCY_GRAPH_002.mmd, READ_LEDGER_002.json and CHECKSUMS_002.sha256. Keep complete derivations and failures, actual checked novelty relative to bearing originals, what actual object is constrained, and exactly the first unpaid arrow. A full M/N2 candidate must return a complete dependency chain including C's original measure for two new nonauthor reconstructions; no partial object is a whole-problem verifier submission.
'''
p=R/'input/prompts/B_002.md';assert not p.exists();p.write_text(prompt,encoding='utf-8')
(R/'runtime/B_SECOND_INPUT_BINDING.json').write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reference_manifest':json.loads((dst/'FROZEN_MANIFEST.json').read_text()),'old_B_stage':'B_001','new_author_response_or_R1_reference_verdict_supplied':False,'capacity_replaces':'completed C_002'},indent=2)+'\n',encoding='utf-8')
print('B_002 prompt and source inputs saved before launch.')
