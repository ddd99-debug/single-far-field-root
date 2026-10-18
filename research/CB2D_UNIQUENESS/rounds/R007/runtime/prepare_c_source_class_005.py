from pathlib import Path
import json,hashlib,shutil,datetime
R=Path(__file__).resolve().parents[1];G=R/'native/C';rows=[]
for stage in ['MAIN_004','B_SOURCE_CLASS_003']:
 assert (R/'runtime/dispatches'/stage/'COMPLETION.json').is_file(),stage
 src=R/'results/frozen'/stage;dst=G/'input/inbox'/stage
 assert (src/'FROZEN_MANIFEST.json').is_file() and not dst.exists(),stage
 shutil.copytree(src,dst)
 rows.append({'stage':stage,'manifest_sha256':hashlib.sha256((src/'FROZEN_MANIFEST.json').read_bytes()).hexdigest()})
assert (R/'runtime/dispatches/C_SINGULAR_004/COMPLETION.json').is_file()
prompt='''# CB2D-R007 C 005: exact-source factorization review and updated nonleading decision challenge

Resume the SAME native C and original cb2d/CB2D-R001-20261016. Read AGENTS.md, native memory and unchanged input/RUN_CLOCK.json. HARD_END remains 2026-10-18T21:21:40.818543Z; soft handoff 2026-10-18T18:25:00Z is neither a minimum nor a reset. Model gpt-6-astra/ultra. No new model, Goal, service, Git or whole-target verification; no physical auxiliary incidence, free-density match or counterexample search. Preserve C001-C004, all first reports and their scopes.

A concrete additional original-source test was executed after the packets in your last route challenge. This is not a request to endorse a preset stop. Your earlier challenge remains immutable and does not magically review this new input.

Check both new manifests and read the complete FINAL bearing bodies:
input/inbox/MAIN_004/PERSONAL_DERIVATION_004.md and CONFLUENCE_003.md;
input/inbox/B_SOURCE_CLASS_003/B003_ACTUAL_SOURCE_CLASS_TEST.md and its exact scope.
The B object was prompted to test actual global characteristic-side normalization and correlated two-phase reflection, not unrestricted local H-infinity histories. It used an explicitly incomplete working MAIN004 snapshot; that input distinction is preserved. You have the final main object now. Read any exact source body newly bearing on the proof; reuse your earlier complete A001/A002/B002/A004 reads only with hash and interface checks. Your own old anchored-K note remains reviewer-authored work, not independent evidence certified by you.

Independently reconstruct the genuinely new mathematical statements before making a decision:
1. MAIN004's full scalar source equation E_z=J_s(L1-jL2), the fold critical-value equation, the nonzero-unit factorization Dcal=delta^2 U on its local incidence, and the actual critical-center speed. Recheck cubic coefficients/velocities and the retained P=0 sector. Do not turn pointwise tangency into invariant evolution or infer a holomorphic quotient from smoothness of its real source trace.
2. B003's exact characteristic-side trace normalization, physical derivative and reflection formula, including EVERY actual deck/cut correction and both phases. Verify genuine one-sided domains before any entire-coordinate or reflected overlap use. A field coordinate reaching the source boundary is not automatically an interior evaluation in the mixed-point Banach bidisk. An arbitrary arriving n must not be set to zero. Preserve full E/Ec/J/log, original p, actual q_-/q_+, source periods and hidden fluid.
3. Verify the claimed actual-source numerator factorization and all signs: if the proof obtains N=delta L1/K1 with K1=-iq/(2 bar tau), determine the exact normalization and domain in which it holds, the q!=0 qualification, and which step is still required to use K1 as a holomorphic, controlled coefficient of NEARBY actual histories. Decide whether the global reflection identity supplies a new independent evolution constraint or is preserved identically by the two existing state equations. Read its actual calculation, not the stage summary.
4. Challenge the stated failure: does any source constraint in the exact supplied packets already pay the missing analytic state dependence, a uniqueness estimate, or an actual same-S source exclusion? If so, isolate the precise derivation rather than simply accepting the authors' limitation. If you supply a new proof/repair, label it reviewer-authored and not independently accepted. If not, identify the first unpaid line with its exact source/domain, not merely 'need a new theorem'.
5. MAIN004's cap Poisson comparison is an elementary diagnostic, not a new estimate for original physical arrivals. Reconstruct enough to assess the assertion that legal local continuation alone preserves rather than annuls the old incoming submeasure under that local exit kernel. Do not identify this auxiliary local kernel with an unconstructed global stopping distribution. Keep every endpoint, sheet, return, corner and nonregular exit in the global debt.

Save and FREEZE FIRST_REPORT_005.md, its hash and FIRST_REPORT_FREEZE_005.json before any later main/B response. AUDIT_FINDING_ONLY may cover only exact reconstructed local statements. This is not a complete M/N2 review, not one of two required whole-chain rebuilds, and not acceptance of your own added proof. The old R005 C chain remains inherited same-source/S/ORIGINAL-mu scoped positive mixed mass, not corner nullity.

After that freeze write a separate NONLEADING_ROUTE_CHALLENGE_005.md updating the actual go/no assessment with this NEW source-class test. Is there now a concrete executable fixed-source calculation capable of changing M/N2 in the same remaining window? If yes, give the exact input/formula/domain and first decisive test; if no, explain mathematically why bounded freezing is justified despite the new factorization. Neither completion of reviews/authors nor absence of a web formula, file counts or time use is a reason. Do not invent an approach simply to continue, and do not force a stopping conclusion. The original main will personally synthesize your report and any new author result before the round's decision.

Write REVIEW_SCOPE_005.md, RESULT_005.md, READ_LEDGER_005.json, STATE_DELTA_005.json, DEPENDENCY_GRAPH_005.mmd, CHECKSUMS_005.sha256. Separate corners, regular/singular mixed contacts, original mixed mass, M, N2, X2 and whole CB2D. Return a precise checkpoint, no control action or automatic R008.
'''
p=R/'input/prompts/C_SOURCE_CLASS_005.md';assert not p.exists();p.write_text(prompt,encoding='utf-8')
(R/'runtime/C_SOURCE_CLASS_005_INPUT_BINDING.json').write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'objects':rows,'prompt_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'new_author_response_supplied':False,'whole_branch_review':False,'reason':'New actual-source class test postdates earlier route assessment; review its mature local statements and challenge decision independently.'},indent=2)+'\n',encoding='utf-8')
print('C_SOURCE_CLASS_005 exact prompt and mature input bindings saved before dispatch.')
