from pathlib import Path
from datetime import datetime, timezone
import json, shutil, hashlib

A=Path(__file__).resolve().parents[1]
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def write(p,t):
    p.parent.mkdir(parents=True,exist_ok=True);p.write_text(t,encoding='utf-8')

for role in ['author_001','author_002']:
    ret=json.loads((A/'runtime'/role/'RETURN.json').read_bytes())
    assert ret['turn']['status']=='completed', (role,ret)
    assert (A/'runtime'/role/'CLOSE.json').exists(),role

F=A/'math/frozen/packet001'; assert not F.exists()
F.mkdir(parents=True)
for role in ['author_001','author_002']:
    src=A/'native'/role/'results/W6'
    for p in src.iterdir():
        if p.is_file() and p.suffix in ['.md','.json','.mmd','.sha256','.log']:
            out=F/'authors'/role/p.name;out.parent.mkdir(parents=True,exist_ok=True)
            data=p.read_bytes();assert data==p.read_bytes();out.write_bytes(data)

statement=r'''# W6 packet001: exact frozen-instance diagnostics and remaining gap

This is a scoped analytic candidate, not a second-half or CB theorem.
Historical W4 first-half acceptance is preserved. W5 is wrong/unaccepted;
none of its conclusions is imported merely from its old label. Native
registration remains BLOCKED; this packet requests only the separately
identified public independent mathematical assessment.

## Fixed physical data and inherited hypotheses

Use the AC6/AFFC actual coefficient-one plane p=exp(ik d.x), complete
outgoing solvers, physical-area Poisson columns, full radiation load and
Gram, and analytic continuation collar of the explicit B0 torus. Retain
the single originally selected theta_*, finite odd f_N, positive delta,
finite n, positive h, complete root branch, every source and hidden wall.
Use the exact X/Y/Y2 observation norms and the current B=B_a,
D_in=D_src(3/5), as bound by W4. This is a theorem inside those stated
full-operator premises; it does not re-certify all historical source
construction or native registration. Full original sources accompany the
review and are bound in DEPENDENCIES.md.

No frozen parameter is reselected. An auxiliary gap tending to zero below
is a diagnostic family with the same macro point/profile, not a new
executed state or a new condition imposed on the selected positive gap.

## Claims submitted for step-by-step checking

R1. The original two response selectors imply
G >= 49 delta z0^2/64 and gamma=G/sqrt(A_- C) >= 31/32.
The complete even Gram has the signed quadratic expansion in the proof,
with a strictly positive projection floor. Consequently 0<eta<1 and
(961/1024) A_-/(A_++A_-) <= eta^2 <= A_-/(A_++A_-).
This does not prove eta<=1/2 or an actual half-block.

R2. For the same actual passive derivative, with material-normal DtN
Lambda^- = conjugation Lambda^+ conjugation, ordinary radiation energy
E_delta=||(E_delta^+ g_delta)^infinity||_2^2, and h_delta=partial_nu W0,

 r_delta = J_delta Im{conj(g_delta)(Lambda_delta^- g_delta-h_delta)}
                 /(k E_delta).

The physical-area average of r_delta/J_delta is -1, not a pointwise sign.
The full nonzero-boundary-data moving-DtN proof and curvature cancellation
yield an auxiliary finite limit r0, |r_delta-r0|<=C_r delta, and the
complete leading-field estimate on a separately defined radius t_rad.
All constants and restrictions are those of INTERFACE_PROOF §§4-6;
no assertion delta_f<=t_rad, no evaluated bound at delta_f, and no
favorable sign of the limiting even Gram is part of this claim.

R3. The retained source/physical caps and the already executed outer rule
give the scalar bounds in ACTUAL_COMPARISON §4, including
e_in >= 203 S/1920. The signed, fully loaded physical aperture difference
nu_t-nu_in, with all three lift coefficients, background/complement,
actual linked load, Gram and same roots, satisfies

 R_t=R_in-P(nu_t-nu_in),
 J(t)=2 Re<R_in,P(nu_t-nu_in)>_X-||P(nu_t-nu_in)||_X^2,
 ||R_t||_X^2=e_in^2-J(t).

The exact finite differences and equivalent complete weak-operator secant
are proved, not a signed estimate for J. Standard identities and the
reproved scalar packet are not claimed as new terminal mechanisms.

R4. The self-contained logarithmic comparison replacing W5's rejected
task-as-source citation is proved with constants 15/32 and 196/79 and
the telescoping equivalence. It does not prove an actual schedule has
divergent total step size, a second half, or infinite iteration.

## Explicit nonclaims and first unproved arrow

No second half, t_out, new endpoint reentry, changed geometry, evaluated
numerical witness, or physical impossibility is claimed. The necessary
and sufficient residual threshold still unproved on the same safe path is

 exists t in (3/5,1] : J(t) >= 3 e_in^2/4.

The eta<=1/2 test is only one sufficient route and is not made necessary.
The +Q collar-flow program is only a possible next-stage recommendation;
it is not executed here. General CB uniqueness and counterexample status
are unchanged. The candidate outcome is W6_NO_NEW_CARRYING_ESTIMATE,
even if these scoped diagnostic statements pass public review.
'''
write(F/'MATHEMATICAL_STATEMENT.md',statement)

parts=[('# Part I. Frozen witness and exact selector audit','author_001','WITNESS_AUDIT.md'),
       ('# Part II. Actual Gram and complete signed physical response','author_001','ACTUAL_COMPARISON.md'),
       ('# Part III. Incoming-DtN coefficient and auxiliary full-field limit','author_002','INTERFACE_PROOF.md'),
       ('# Part IV. Self-contained citation repair and proof closure','author_001','PROOF.md')]
proof=['# W6 packet001 complete ordered proof\n\nRead with MATHEMATICAL_STATEMENT.md. All bodies below are exact author bytes decoded as UTF-8 and separated by headings; original byte-identical files are retained under authors/. Status sentences in author originals record their pre-review stage and remain unmodified. No proof of the open half-block arrow is asserted.\n']
for heading,role,name in parts:
    proof += ['\n\n'+heading+'\n\n', (F/'authors'/role/name).read_text(encoding='utf-8-sig')]
write(F/'PROOF.md',''.join(proof))

index=json.loads((A/'sources/BOUND_SOURCE_INDEX.json').read_bytes())
save(F/'SOURCE_BINDINGS.json',index)
dep='''# Dependencies and evidence boundary\n\nThe exact remote commit/path/bytes/hash/local alias map is SOURCE_BINDINGS.json.\nRead the actual statements and proofs used below; a hash, name or old verdict is not a mathematical premise.\n\n1. AC6.md (SHA256 20e70b323da6fa057ad2c598f9c218ea7d424935318fd8576546b48c7645a18c): fixed norm, S2 passive derivative, actual phase/profile/gap predicates, full weak inverse, collar estimates and complete scalar physical transfer. Relevant full arguments are §§1-5 and §8; §6-7 only when the stated source selection/outer rule is consumed.\n2. AFFC.md (SHA256 564e8b7342aed0d9816ad4a33cc72e218f1a5336e0ecd9ea7997baa16cdc20b4): full Green/Poisson reciprocity and imaginary kernel, linked original-plane load, three-column passive quotient, balancing, real six-root geometry, complement, aperture trace and full transfer. Full §§1-8 are supplied.\n3. W4 fixed commit 3e77d171098b4f098f90bd7386f086e54215e331: exact proof, statement, return and accepted scoped fact bd62f7fad5a34b2f. Read the fixed-instance/uniform applicability binding and whole-path safety/first-half result. This preserves its scope, does not re-certify every historical construction, and does not supply a second half.\n4. W5 fixed commit b9a22affc1286eabe6e6f2a1b794db2c0faea6bd: original wrong response and full rejected proof are supplied for provenance, selector/outer-rule originals and exact defect. W5 is not an accepted theorem. Scalar candidates consumed in this packet are rederived; the logarithmic citation is repaired self-containedly.\n\nNo new external-paper theorem is used. PDE facts such as complete exterior uniqueness, Green identity and boundary elliptic regularity are consumed with their actual source hypotheses. The local reviewer must distinguish auditing these interfaces from recertifying all older geometry existence.\n\nThere is no native registration or Lean result in this packet. Native verification registration is BLOCKED_INHERITED_NOT_RETRIED, and this remains unchanged by a public independent report.\n'''
write(F/'DEPENDENCIES.md',dep)
write(F/'FIRST_UNPROVED_ARROW.md',r'''# First unproved arrow

For the same frozen witness and t0=3/5, prove

  exists t in (3/5,1] :
  2 Re<R_in,P(nu_t-nu_in)>_X - ||P(nu_t-nu_in)||_X^2 >= 3 e_in^2/4.

All measures here are the actual loaded complete physical aperture traces,
not freely chosen densities. This is equivalent to the finite residual
half-threshold; it has not been proved. The subsequent endpoint reentry
would also need payment if the arrow were closed. The relative even Gram
and the linked signed secant are the concrete quantities unpaid by the
current original selectors. No mathematical impossibility is inferred.
''')
write(F/'REVIEW_SCOPE.md','''# Exact one-shot review scope\n\nReview MATHEMATICAL_STATEMENT R1-R4 and every claimed supporting deduction in PROOF.md, in order, with complete source interfaces. Check failures in both author ATTACK/FAILED_ARROWS records. Do not require proof of explicitly declared open inequalities as though they were claimed conclusions; do not accept them implicitly either.\n\nAssess correctness separately from novelty and terminal contribution. Scalar/Gram/transport identities alone do not satisfy W6. The submitted outcome is no new carrying estimate, with a derived finite auxiliary-gap limit and original-selector diagnostics. Do not infer any frozen-gap tolerance from qualitative smallness.\n\nProduce exactly one public independent report. Native memory/validation/output registration remains blocked and must not be attempted, emulated, or written as a fact. Never write verification.json, a fact_id or a native accepted label. A public correct report means this scoped proof was independently checked; it is not RETHLAS_VERIFIED. On either correct or wrong, stop this review without authoring a repair or launching another request.\n''')

rows=[]
for p in sorted(F.rglob('*')):
    if p.is_file():
        b=p.read_bytes();rows.append({'path':p.relative_to(F).as_posix(),'bytes':len(b),'sha256':sha(b)})
save(F/'FREEZE_MANIFEST.json',{'at':now(),'packet':'W6_PACKET001','statement_sha256':sha((F/'MATHEMATICAL_STATEMENT.md').read_bytes()),'proof_sha256':sha((F/'PROOF.md').read_bytes()),'files':rows,'status':'FROZEN_AUTHOR_CANDIDATE','native_accepted':False})

W=A/'native/review_001';assert not W.exists();W.mkdir()
official=Path('C:/Users/dell/src/Rethlas/agents/verification')
for name in ['mcp','.agents']:
    if (official/name).exists():shutil.copytree(official/name,W/name,ignore=shutil.ignore_patterns('__pycache__'))
shutil.copyfile(official/'AGENTS.md',W/'AGENTS.md')
for name in ['.codex','input','results']:(W/name).mkdir()
cfg=(official/'.codex/config.toml').read_text(encoding='utf-8').replace(official.as_posix(),W.as_posix())
cfg=cfg.replace(W.as_posix()+'/.venv-win/Scripts/python.exe',official.as_posix()+'/.venv-win/Scripts/python.exe')
write(W/'.codex/config.toml',cfg)
shutil.copytree(F,W/'input/frozen')
shutil.copytree(A/'sources',W/'input/sources')
shutil.copyfile(A/'input/TASK.txt',W/'input/TASK.txt')
shutil.copyfile(A/'review/NATIVE_REGISTRATION_STATUS.json',W/'input/NATIVE_REGISTRATION_STATUS.json')

prompt='''Perform ONE independent nonauthor public mathematical review of W6_PACKET001 in this fresh native verification-agent context. You did not author either proof. Read input/TASK.txt, input/NATIVE_REGISTRATION_STATUS.json, then input/frozen/REVIEW_SCOPE.md and MATHEMATICAL_STATEMENT.md. Read PROOF.md completely in textual order, reconstruct each claimed inference, and personally read the complete actually used AC6/AFFC/W4 source statements and proof interfaces under input/sources. Exact source hashes/remote provenance are in input/frozen/SOURCE_BINDINGS.json. A summary or old correct verdict cannot replace a needed source argument. W5 is wrong and supplies no accepted theorem; preserve the original refusal and distinguish a repaired citation from physical progress.\n\nUse the installed verify-sequential-statements, check-referenced-statements and synthesize-verification-report skills for the mathematical method. Operational scope override from the current user task and blocked history: native registration is unavailable and must remain BLOCKED; do not call memory_init/query/append, validate_verification_output or write_verification_output; do not create verification.json, accepted fact IDs or databases. Do not bypass this via scripts or another service. This is explicitly a PUBLIC independent assessment, not a registered native verdict. No other model, child, verifier, search-agent, Goal, Pharos, Horizon or publication call is authorized. Stay in this workspace.\n\nCheck in particular: the exact Cartesian H2 half-turn parity, physical-area point singularities versus smooth traces, signed even cross term, sharp odd-selector estimates, load conjugations and ordinary FF/FF4 factors, the complete incoming adjoint identity with no omitted diagonal distribution, same-field mean -1 calibration, nonzero-trace moving DtN and full collar derivatives, auxiliary denominator radius versus old frozen delta, curvature cancellation and error constants, actual full three-column/complement/aperture equations and weak secant signs, rederived scalar caps and logarithmic repair. Identify every unjustified assertion in a claimed proof, even if the final half-block is explicitly unproved. Do not infer numerical or uniform relative constants not supplied.\n\nWrite results/W6_PUBLIC_REVIEW/REPORT.md plus PUBLIC_REVIEW.json with verdict correct or wrong, critical_errors, gaps, repair_hints, exact per-claim scope, terminal_contribution, native_registration=BLOCKED, native_accepted=false, fact_id=null, and statement/proof SHA256 copied only after checking actual bytes. A correct verdict requires no errors or gaps within R1-R4 and their claimed proofs; a wrong verdict must retain each issue and precise location. Also write READ_LEDGER.json (personally read ranges, not merely files provided), REVIEW_STATE.json, and CHECKSUMS.sha256. Do not repair the submitted package or start a second review. Final response must state the public verdict, exact limits, still-unproved half-block and native blocked status. Stop once the one report is saved.\n'''
write(W/'input/ACTUAL_DISPATCH_STAGED_002.md',prompt)
write(A/'input/ACTUAL_REVIEW_DISPATCH_001.md',prompt)
runner=(A/'runtime/native_role_001.py').read_text(encoding='utf-8')
runner=runner.replace("assert role in ['author_001','author_002','author_003','author_004','history_001','history_002','history_003']","assert role in ['review_001']")
runner=runner.replace('reasoning_agent','verification_agent').replace('rh_w6_finite_role','rh_w6_independent_public_review')
runner=runner.replace("['verify_proof_service','search_arxiv_theorems']","['memory_init','memory_query','memory_append','validate_verification_output','write_verification_output','search_arxiv_theorems']")
runner=runner.replace("assert 'verify_proof_service'in(gate['mcp']['disabled_tools']or[])","assert 'write_verification_output'in(gate['mcp']['disabled_tools']or[])")
runner=runner.replace("['memory_init','memory_append','memory_read','memory_search','memory_context','branch_update']","[]")
runner=runner.replace("'native_verifications_inflight':0","'native_public_reviews_inflight':0 if done else 1")
write(A/'runtime/native_public_review.py',runner)
save(A/'runtime/REVIEW_CAPABILITY_PLAN.json',{'at':now(),'status':'STAGED_NOT_DISPATCHED','role':'review_001','model':'gpt-6-astra','effort':'ultra','native_registration':'BLOCKED_INHERITED_NOT_RETRIED','public_only':True,'shared_config_changed':False,'approval_overrides':False,'denied_actions_replayed':False,'official_agent_sha256':sha((W/'AGENTS.md').read_bytes()),'prompt_sha256':sha(prompt.encode()),'frozen_statement_sha256':sha((F/'MATHEMATICAL_STATEMENT.md').read_bytes()),'frozen_proof_sha256':sha((F/'PROOF.md').read_bytes())})
print(json.dumps({'status':'FROZEN_AND_REVIEW_STAGED','packet':str(F),'proof_bytes':(F/'PROOF.md').stat().st_size,'roles_launched':0}))
