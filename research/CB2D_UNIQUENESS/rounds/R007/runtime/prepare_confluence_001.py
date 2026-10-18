from pathlib import Path
import shutil,hashlib,json,datetime
R=Path(__file__).resolve().parents[1]
def copy_packet(role,label,source):
    target=R/'native'/role/'input/inbox'/label
    assert not target.exists(),str(target)
    shutil.copytree(source,target)
    return {str(p.relative_to(target)):hashlib.sha256(p.read_bytes()).hexdigest() for p in target.rglob('*') if p.is_file()}
bindings={}
for role,labels in [('generation',['A_001','B_001','C_001']),('C',['A_001','B_001','MAIN_001'])]:
    bindings[role]={label:copy_packet(role,label,R/'results/frozen'/label) for label in labels}
    bindings[role]['ERRATUM_C']=copy_packet(role,'ERRATUM_C',R/'reviews/erratum/C_first')
common='''# CB2D-R007 same-identity second substantive stage

Continue your existing native session, not a new project, main, Goal, or round. Read AGENTS.md and the current input/RUN_CLOCK.json; initialize/read native memory for exactly cb2d/CB2D-R001-20261016 and append actual new work. The original problem and R007 TASK/MATH_START remain binding. Unchanged previously read originals can be reused by verified hash and exact scope; fully read each newly bearing proof and record it in a new READ_LEDGER_002.json. No reading outside this isolated workspace, no nested agents/models, no Goal or service operations, no Git publication, and no physical auxiliary illumination/free-density matching. You are one of at most main plus three live roles, using the authorized gpt-6-astra/ultra.

Preserve original fixed k,d, unit plane wave p, actual two q densities and full walls, both phases, complete regular and logarithmic terms, actual sheet numbers/endpoints, resonance kernels and hidden fluid. R005 C retains only its exact previously audited same-source/same-S/same-original-mu scope. It forces positive mixed mass conditionally; it does not exclude all corners or establish M/N2/X2/CB2D. No proper/finite-degree/global compact-filling assumption; no analytic inner wall, arc from positive measure, free q, mixed-point modulus square, discarded h' volume, or replaced original angular measure. Old source originals and first-stage results are immutable; write new numbered files only.

The targeted erratum first report is frozen in input/inbox/ERRATUM_C. Its narrow fixed-cut algebra and paid local collar statements are accepted at that report's scope only. It is neither a new exclusion nor independent acceptance of C's later newly authored proofs. A local contact candidate has been frozen for fresh nonauthor R1; that independent review is still pending. Do not infer acceptance from being sent to review. No complete original blueprint exists, so no whole-problem verifier or Lean claim.

The six-hour clock is unchanged, HARD_END=2026-10-18T21:21:40.818543Z. This stage's soft handoff is 2026-10-18T16:55:00Z; it is not a minimum duration. Save real mathematical progress promptly and return when a substantive attempt is ready. Do not stop the whole round because a role returned, first method failed, or a correction was checked. Do not generate small tasks merely to fill time.
'''
main=common+'''
# Original mathematical main: first formula-bearing confluence and new actual-source attack

You remain native main 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf. Fully read the frozen proofs in input/inbox/A_001, B_001, C_001, their result/dependency/read ledgers, and the erratum first report. Your own PERSONAL_DERIVATION_001 is a separate author calculation, not an independent review of A. Save CONFLUENCE_001.md early: for each claimed advance give its exact strongest formula, actual object/hypotheses, what is new over the old sources, and the first unproved implication toward full M or direct N2. Distinguish actual-source equalities, local conditional theorems, abstract stress tests, and independently checked scope.

A's genuine candidate is the local equivalence between a holomorphically extendible regular mixed graph, both arriving phase germs continuing across that contact, and physical Helmholtz continuation across the inner wall, with physical analyticity then necessary. It does not establish its hypothesis or remove any original-mu contact. B's real-ODE reduction still has the complex residual R_q; treating the ODE as automatic continued common zeros is forbidden. C's ordered positive smoothing range criterion is conditional, and its infinite-dimensional counterexample refutes generic range division without representing a physical obstacle. Your natural-boundary geometry model is nonphysical; no full original source has been realized.

Then personally perform another substantive attack using a specific ORIGINAL SOURCE constraint absent from those stress tests, aimed at full M or direct general N2. A_002 concurrently investigates whether coupled full jumps and actual q/conjugacy pay analytic regularity or the graph premise; do not merely duplicate that local principal-symbol calculation. You may use a global full-source relation, actual annular Cauchy/range or fixed-plane-wave growth constraint, provided all source remainders, entire J/Hankel terms, mode kernels, and domains are paid. Derive rather than propose. If a chosen relation is tautological, circular, or an old screened mechanism, show exactly why and switch to a genuinely different attack with a distinct substantive input. The target is actual source exclusion, not an extra local necessary condition by default.

Write PERSONAL_DERIVATION_002.md, RESULT_002.md, STATE_DELTA_002.json, DEPENDENCY_GRAPH_002.mmd, READ_LEDGER_002.json and CHECKSUMS_002.sha256 under results/R007_MAIN. Keep at least one explicit executable next arrow, or explain with actual derivations why the attempted arrows fail; do not label 'need a source theorem' as a result. A second confluence after new attacks/reviews is still required; this first confluence is not the terminal round decision. Mature complete M/N2 would require two new nonauthor full-chain reconstructions, and only a complete original blueprint may reach whole verification.
'''
c=common+'''
# C: nonleading challenge followed by a distinct substantive attack where justified

First fully read the frozen A_001, B_001 and MAIN_001 packets in input/inbox. Independently reconstruct and challenge their strongest claims; you have not been given R1's conclusions. Write CHALLENGE_FIRST_REPORT_002.md and its SHA256 before receiving author responses or any R1 report. This is a real nonleading mathematical challenge, not a restatement of author checklists. Do not independently certify your own C001 or your own additions to the erratum review.

Check especially the finite-contact Goursat/Volterra equivalence and correct actual deck matching, whether physical continuation genuinely implies local analyticity even at a critical zero, and why such continuation does NOT itself exclude the original mixed endpoint. Recompute B's complex residual and d=0 cases; assess whether any actual source class or positive original-mu set has actually been removed. Rebuild main's full nonphysical natural-boundary construction, including normal convergence/all derivatives, natural boundary argument, exterior univalence, analytic outer oval, reflected actual test normalization, and canonical disk harmonic measures; do not count this as a physical counterexample. If a claim fails, exhibit the precise failed step and scope, preserving the unmodified first report.

After freezing that report, seek a substantively different actual-source input toward M/direct N2 or a genuinely distinct X2 route. You already derived an ordered-range obstruction; do not repeat generic positive paths, phase winding, finite-dimensional resonance, or an unqualified inverse Gram as new work. If a new source comparison is attempted, use original p and actual q, retain all wall and endpoint terms and every kernel, and establish the needed mapping/domain statement before canceling. A precise failed calculation is useful, but manufacturing another abstract example merely because no source theorem emerged is not a target. State how the new attempt differs from both A_002 local source regularity and your C001 ordered range division.

Save C002_ACTUAL_SOURCE_ATTACK.md if a real new derivation is made, RESULT_002.md, STATE_DELTA_002.json, DEPENDENCY_GRAPH_002.mmd, READ_LEDGER_002.json and CHECKSUMS_002.sha256 under results/R007_C. A new proof supplied by you remains author work pending another checker. M/N2/X2/original theorem are separate statuses. The coordinator and original main will synthesize; your completion is not round completion.
'''
for stage,body in [('MAIN_002',main),('C_002',c)]:
    p=R/'input/prompts'/f'{stage}.md';assert not p.exists();p.write_text(body,encoding='utf-8')
(R/'runtime/CONFLUENCE_001_INPUT_BINDING.json').write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'bindings':bindings},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Prepared MAIN_002 and C_002 exact visible prompts and immutable inbox packets.')
