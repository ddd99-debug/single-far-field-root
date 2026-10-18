from pathlib import Path
import json,hashlib,datetime
R=Path(__file__).resolve().parents[1];G=R/'native/generation'
assert (R/'runtime/dispatches/MAIN_004/COMPLETION.json').is_file()
stages=['B_SOURCE_CLASS_003','C_SOURCE_CLASS_005']
for s in stages:
 assert (R/'runtime/dispatches'/s/'COMPLETION.json').is_file()
 assert (G/'input/inbox'/s/'FROZEN_MANIFEST.json').is_file()
prompt='''# CB2D-R007 MAIN 005: synthesize the actual source factorization and independent challenge; make one justified decision

Continue SAME original native main 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf and problem cb2d/CB2D-R001-20261016. Read AGENTS.md, native memory and unchanged input/RUN_CLOCK.json. HARD_END is still 2026-10-18T21:21:40.818543Z. Soft handoff 2026-10-18T19:00:00Z is not a minimum or reset. Use authorized gpt-6-astra/ultra; no new model, Goal, service, Git, physical auxiliary incidence, free-density matching, physical counterexample search or incomplete whole-target verification. Preserve all numbered earlier files, historical scopes and original source/measure identities.

The pending actual-source test in MAIN004 has now completed. Its new mathematical input postdated C004's route assessment, so a separate actual C005 reconstruction/challenge was obtained. Read/check both frozen manifests, then fully read:
input/inbox/B_SOURCE_CLASS_003/B003_ACTUAL_SOURCE_CLASS_TEST.md and the exact result/scope/read ledger;
input/inbox/C_SOURCE_CLASS_005/FIRST_REPORT_005.md, FIRST_REPORT_FREEZE_005.json, REVIEW_SCOPE_005.md and NONLEADING_ROUTE_CHALLENGE_005.md, with its actual new decisions. Do not anticipate the report from this prompt. A reviewer's new proof is not independently accepted by that reviewer. No local review substitutes for two fresh full-chain M/N2 rebuilds.

You must personally synthesize this last substantive actual-source attack, not merely forward its checkpoint. Rebuild B's entire-coordinate source trace with the real arriving nu and cut changes. Keep Fhat=F-i nu B/2 distinct from the actual zero history F. Recompute the coefficientwise reflection on its true overlap and retain its opposite total-log correction. Then compute the source-restricted columns and N=delta L1/K1, where the manuscript defines K1 through a one-sided physical normal derivative. Check every sign and denominator. Distinguish this actual-trace algebra from a regular holomorphic quotient on a neighborhood of actual constrained histories.

Connect the result explicitly with your MAIN004 fold/cubic evolution. B may pay an actual-trace factorization that your former unrestricted-state argument did not; do not leave the earlier blanket wording unqualified. Determine exactly whether the remaining debt is analytic state dependence, a source-boundary extension, the full source-jet closure/estimate, or something actually repaired by C005. Read and assess the reflected-graph side argument and the K-to-H2 evolution. Do not call an unknown analytic state space into existence by defining it. Your original complete source and two-wall field constrain those quantities; a nonphysical surrogate cannot establish their failure.

Also retain the independent global debt: a legal continuation, even on more regular mixed sectors, does not delete an end of the ORIGINAL S or replace ORIGINAL mu. If the exact reports supply a genuinely executable different original-source route, test its first decisive formula within this same window rather than freezing because a reviewer returned. If they do not, give a mathematically justified bounded freeze after the actual second/third attacks and the nonleading challenge. There is no instruction to use all remaining time or to manufacture another small lemma. No waiting for a web formula or quota/file-count target.

Write a new PERSONAL_DERIVATION_005.md containing your actual final source synthesis and remaining first unpaid implication; CONFLUENCE_004.md; RESULT_005.md; READ_LEDGER_005.json; STATE_DELTA_005.json; DEPENDENCY_GRAPH_005.mmd; CHECKSUMS_005.sha256. Return one concrete next decision, with the mathematical reason and exact proof/assumption limits. Distinguish: corner tails, regular/nonregular mixed arrival, strongest newly reconstructed source relationship, M, general N2, X2 and original CB2D. R005 C is still only its inherited scoped same-source/S/original-mu positive mixed witness; it is not corner nullity or N2. All original walls, p, actual q, two phases, full E/J/log/source histories, arriving integers, resonance kernels and hidden fluid stay in scope.

This is original-main mathematical work. The outer coordinator will carry out the separately bound closing controller, supported Goal pause/readback and fixed-commit publication after an accurate result. Do not mutate any Goal or claim it is already paused; do not make a control decision for another project. If a complete M/N2 candidate actually appears, preserve it and identify the two whole-chain reviews still needed; whole-CB2D alone opens the whole-target verifier gate. No automatic R008.
'''
p=R/'input/prompts/MAIN_005.md';assert not p.exists();p.write_text(prompt,encoding='utf-8')
(R/'runtime/MAIN_005_INPUT_BINDING.json').write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'same_native_main':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','objects':[{'stage':s,'manifest_sha256':hashlib.sha256((G/'input/inbox'/s/'FROZEN_MANIFEST.json').read_bytes()).hexdigest()} for s in stages],'prompt_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'decision_not_predetermined':True,'deadline_unchanged':'2026-10-18T21:21:40.818543Z'},indent=2)+'\n',encoding='utf-8')
print('MAIN_005 exact prompt and actual completed inputs saved before dispatch.')
