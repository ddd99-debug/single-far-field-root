from pathlib import Path
import shutil,json,hashlib
from datetime import datetime,timezone
A=Path(__file__).resolve().parents[1];S=A/'native/author_001';W=A/'native/author_002';W.mkdir(exist_ok=False)
for n in ['mcp','.agents']:shutil.copytree(S/n,W/n,ignore=shutil.ignore_patterns('__pycache__'))
shutil.copyfile(S/'AGENTS.md',W/'AGENTS.md')
for n in ['.codex','input','data','results']:(W/n).mkdir()
(W/'.codex/config.toml').write_text((S/'.codex/config.toml').read_text(encoding='utf8').replace(str(S).replace('\\','/'),str(W).replace('\\','/')),encoding='utf8')
shutil.copyfile(A/'input/TASK.txt',W/'data/W6.md')
shutil.copytree(A/'sources',W/'input/sources')
prompt='''Finite independent INTERFACE author role for W6, NOT the final nonauthor reviewer. problem_id=W6, problem_file=data/W6.md, reference_dir=input/sources. Read full W6 task. No recursive roles, no verification, no Goal/platform/permissions changes, no Pharos, no alternate instance, no publication. Use own native memory; denial preserved without retry by another channel. This finite user scope overrides indefinite iterations. Another author handles the full remaining-path halving question; do NOT duplicate that broad assignment.

Concrete task: independently attack/check the actual passive coefficient r_delta, using full AC6 and AFFC original sources. Root's new proposal (UNPROVED, not accepted): if Lambda_delta^+ is the full outgoing DtN, Lambda_delta^- its complex-conjugate kernel/incoming DtN, g_delta=W0|Gamma_delta, h_delta=partial_nu W0|Gamma_delta, q_C=h_delta-Lambda_delta^+g_delta, and y=y_delta, then the actual load/Gram definition S2 and full imaginary-kernel identity AFFC (1.3) may imply

 r_delta = J_delta(y) [ Im(conj(g_delta(y)) (Lambda_delta^-g_delta)(y)) - Im(conj(g_delta(y)) h_delta(y)) ] / (k ||(E_delta g_delta)^infty||_L2^2).

Check EVERY sign, conjugation, FF4 versus ordinary far-field factor, density and pointwise interpretation. Derive only from real physical Poisson reciprocity and the complete kernel, not an independent load. The proposed small-gap consequence is that r_delta may actually have a finite limit, despite AC6 not claiming a uniform bound. Set q=q_B0, H=mean curvature in partial_nu^2 W0=-Hq. Because g_delta=-delta q+delta^2 partial_nu^2W0/2+..., h_delta=q-delta partial_nu^2W0+..., the imaginary part of conj(g_delta)h_delta may be O(delta^3), while Lambda_delta^-g_delta=-delta Lambda_0^-q+O(delta^2). Candidate limit:

 r_0=J_0(y) Im(conj(q(y))(Lambda_0^-q)(y)) / [k ||(E_0^+q)^infty||_L2^2].

This is a proposed identity/limit, not a fact. Pay moving-domain DtN regularity and all finite-error bounds with the existing full inverse/collar estimates, and identify any new unprovided constant or radius. Do not confuse a limit in an auxiliary gap parameter with changing the actually frozen gap. If valid, L_delta/delta would approach -J_0 q(y)Obs P_0,y - r_0 Obs E_0^+q, with odd part Z0; quantify what this says and DOES NOT say about actual eta, signed even Gram and the frozen second-half test. Can it yield a new usable estimate at the SAME frozen delta from its original selection conditions, or does the required comparison remain unpaid? No generic unknown-norm renaming counts as a paid estimate. Do not merely assert delta small. In particular do not assume the original selection enforces a new error tolerance for this limit.

Read exact full AC6 S2-S6 and proof sections 1-4 plus complete weak/domain/collar ingredients actually used; full AFFC S definitions and proof sections 1,3,4 and kernel/Gram conventions. Both sources are exact bytes at input/sources/AC6.md, AFFC.md. Source mapping/hashes in BOUND_SOURCE_INDEX.json. W4 accepted and W5 wrong evidence available but do not reproduce their conditional half theorem. No external model-backed retrieval or calculations; analytic checking only. Distinguish an actually proved same-field identity/limit, conditional quantitative inequality, and the still unproved frozen-instance margin. This is a targeted new probe, not a new parameter selection or independent broad research program.

Output complete self-contained INTERFACE_PROOF.md, ATTACK.md, READ_LEDGER.json and RESULT.md under results/W6/. Retain any failed candidate signs/formulas and corrections; do not label accepted. End after this one bounded interface assessment; root will combine and arrange at most one true independent review of a mature freeze. No ordinary-control +Q flow research in this role.
'''
(W/'input/ACTUAL_DISPATCH_STAGED_002.md').write_text(prompt,encoding='utf8')
print(json.dumps({'role':'author_002','at':datetime.now(timezone.utc).isoformat(),'prompt_sha256':hashlib.sha256(prompt.encode()).hexdigest()}))
