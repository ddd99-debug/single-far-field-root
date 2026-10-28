from pathlib import Path
from datetime import datetime, timezone
import json, shutil, hashlib

A=Path(__file__).resolve().parents[1]
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
def write(p,t):
    p.parent.mkdir(parents=True,exist_ok=True);p.write_text(t,encoding='utf8')

for role in ['author_001','author_002']:
    ret=json.loads((A/'runtime'/role/'RETURN.json').read_bytes())
    assert ret['turn']['status']=='completed',(role,ret)
    assert (A/'runtime'/role/'CLOSE.json').exists(),role
F=A/'math/frozen/packet001';assert not F.exists();F.mkdir(parents=True)
for role in ['author_001','author_002']:
    src=A/'native'/role/'results/W8'
    for p in src.rglob('*'):
        rel=p.relative_to(src)
        if p.is_file() and 'logs' not in rel.parts and '__pycache__' not in rel.parts and p.suffix in ['.md','.json','.mmd','.sha256','.log','.py','.ps1']:
            out=F/'authors'/role/rel;out.parent.mkdir(parents=True,exist_ok=True)
            b=p.read_bytes();assert b==p.read_bytes();out.write_bytes(b)

intro='''# W8 packet001 — complete forcing and two matched comparisons

Frozen author candidate. Outcome claimed: **D — NO_NEW_CARRYING_ESTIMATE**.
No S/48 estimate, second half-level, new endpoint, actual path obstruction,
general CB result, or certificate-class impossibility is claimed.

This package submits the supporting deductions in the two exact author
statements and their complete proofs below. They are independent author
attempts on the SAME frozen object, not independent reviews. Their local
notation is scoped to the named part. W7's original wrong verdict remains
wrong; its favorable review prose grants no partial acceptance. W6's public
R1-R4 scope remains native BLOCKED. The inherited original source-existence
interface is not newly certified by this packet.

The main statement's comparison uses full compatible skeleton traces.
The sums of face conormals mean the assembled whole-cell functional, as
defined in ACTUAL_FORCING_AND_MATCHING section 3, not independently
restrictable distributions on arbitrary nonsmooth face edges.
The two statements explicitly define the physical moments, entire weak
space and DtN, normalization, full observation, and frozen parameter range.

The sole review must distinguish correctness of these supporting deductions
from novelty and terminal contribution. The local coercivity and induced
dual bounds contain unpaid actual input/coupling prices and are not class B.

## Main author statement (exact text)

'''
statement=intro+(F/'authors/author_001/MATHEMATICAL_STATEMENT.md').read_text(encoding='utf8')
statement+='\n\n## Source/norm author statement (exact text)\n\n'+(F/'authors/author_002/MATHEMATICAL_STATEMENT.md').read_text(encoding='utf8')
write(F/'MATHEMATICAL_STATEMENT.md',statement)
proof=['# W8 packet001 complete proof and scope\n\nThe two component proofs below are preserved without mathematical edits. Read their separate notation with the corresponding statements. Their original author-only labels remain provenance, not a later review result. The explicitly open budget is not a claimed theorem. All supporting claims, including the exact cut/forcing accounting and old-source majorants, are within the requested review.\n']
for heading,role in [('Part I: full local solves and common-exterior matching','author_001'),('Part II: actual finite-cell norms and old-interior/moved-exterior matching','author_002')]:
    proof+=['\n\n# '+heading+'\n\n',(F/'authors'/role/'PROOF.md').read_text(encoding='utf8')]
write(F/'PROOF.md',''.join(proof))
for n in ['ACTUAL_FORCING_AND_MATCHING.md','RANGE_AND_BUDGET.md','FIRST_UNPROVED_ARROW.md']:
    shutil.copyfile(F/'authors/author_001'/n,F/n)
shutil.copyfile(A/'sources/BOUND_SOURCE_INDEX.json',F/'SOURCE_BINDINGS.json')
write(F/'DEPENDENCIES.md','''# Actual dependency and evidence scope

SOURCE_BINDINGS.json maps each immutable source to its original commit,
path, byte count and SHA-256. All source bytes are supplied to the reviewer.
Hashes identify text; neither hashes nor verdicts replace reading.

- BE009.md, sections 3-7: exact rounded geometry, fixed original root map,
  physical moments, full exterior/complement distinctions, complete linked
  field decomposition, the old lift/background bounds (4.2),(5.4), shared
  homogeneous receiver proof (6.2)-(6.4), full tube Wronskians, and the whole
  disk/half-space energy. Reconstruct each actually used input. No forced
  uniform receiver bound is imported. Sections 8-9 only as actually needed
  for retained same-root physical coefficient control.
- AFFC.md sections 6-8, particularly (6.2)-(6.7): original fixed-housing,
  fixed-route compact parameter box, all three lift coefficients, complete
  linked load, original error moduli and actual source-family costs. Its
  uniform C0 observation theorem is not differentiated or migrated to W8.
- AC6.md original fixed torus, profile, collar and selector clauses: the
  fixed k,d,p, k delta<1/2, a||f||<delta/256, exact observation convention,
  and already executed B_lambda. No new smallness condition is imposed.
- W4_SUBMITTED_STATEMENT.md and W4_SUBMITTED_PROOF.md: historical scoped
  source-existence/applicability boundary, legal full source path and actual
  velocity price (proof sections 4-5). Historical fact bd62f7fad5a34b2f is
  preserved at its original scope; this packet does not re-certify all W1
  or six-root foundations.
- W6_PROOF.md Part II section 4 (lines 283-315) and its precise statement:
  scalar packet e_in>=203S/1920, epsilon_1<=S/32, b<=33/128. These remain
  within public R1-R4 correct / native BLOCKED scope. W6_SOURCE_BINDINGS.json
  preserves the prior source map.
- W7_STATEMENT.md, W7_PROOF.md full G/M/R/A/H/E and exact actual review:
  W7 is wrong, accepted=false, fact_id=null. Its forcing, cap, flow and
  geometry calculations used here are recomputed, not accepted by label.
  Supporting source reports/literature are diagnostic reading, not new
  theorems. The missing statement-level moment definition is repaired only
  in W8, with W7's original bytes and refusal unchanged.

No new external literature theorem is used. No finite-mode substitute,
new h/delta/a selection, numerical scattering, or Lean theorem is claimed.
The original-plane condition and all hidden fluid, sources and complete
outgoing components remain in the weak formulation.
''')
write(F/'REVIEW_SCOPE.md','''# One complete independent nonauthor public review

Read both frozen statements, both complete proofs, the complete forcing and
matching companion, and the actual dependency statements/proof interfaces.
Review all supporting assertions, including the source-majorant formulas;
do not exempt an erroneous assertion merely because the terminal budget is
open. Conversely do not require the explicitly unclaimed S/48 inequality
as if the packet asserted it. Assess correctness, novelty and terminal
contribution separately. Outcome D is not a physical no-go theorem.

Native registration remains BLOCKED_INHERITED_NOT_RETRIED. This is a fresh
native verification-agent PUBLIC assessment under the user's permitted
fallback. Do not invoke denied registration tools through another route,
write verification.json/facts, or describe this as native accepted.
On the first report, correct or wrong, stop. No repair or second review.
''')
shutil.copyfile(A/'coordinator/AUTHOR_PREFLIGHT_001.md',F/'AUTHOR_PREFLIGHT_001.md')
write(F/'READING_LEDGER.md','''# W8 reading ledger

Exact personally read ranges and source hashes from each author are retained
unchanged under authors/ (SOURCE_READ_LEDGER or READING_LEDGER files). The
coordinator read both complete statements and proofs and the full main
forcing/matching companion before freeze. Targeted personal checks also
covered BE009 sections 4-7, AFFC 6.2-6.7 and the fixed-box/cost sections,
W4 proof sections 4-5, and W6 Part II section 4 scalar arithmetic.
W7 core statements, G/M/R/A/H/E calculations, original actual review,
dependencies and failure reports were read during this activation; the
inherited cursor record distinguishes older receipt inheritance from fresh
source retrieval. The sole reviewer must write a separate personal ledger.

Task input and provenance hashes are not mathematical dependencies. Unread
historical cursors remain inherited; no claim of re-reading the whole corpus
or revalidating all old source existence is made.
''')
rows=[]
for p in sorted(F.rglob('*')):
    if p.is_file():
        b=p.read_bytes();rows.append({'path':p.relative_to(F).as_posix(),'bytes':len(b),'sha256':sha(b)})
save(F/'FREEZE_MANIFEST.json',{'at':now(),'packet':'W8_PACKET001','statement_sha256':sha((F/'MATHEMATICAL_STATEMENT.md').read_bytes()),'proof_sha256':sha((F/'PROOF.md').read_bytes()),'files':rows,'status':'FROZEN_AUTHOR_CANDIDATE','native_accepted':False})

W=A/'native/review_001';assert not W.exists();W.mkdir()
official=Path('C:/Users/dell/src/Rethlas/agents/verification')
for n in ['mcp','.agents']:
    if (official/n).exists():shutil.copytree(official/n,W/n,ignore=shutil.ignore_patterns('__pycache__'))
shutil.copyfile(official/'AGENTS.md',W/'AGENTS.md')
for n in ['.codex','input','results']:(W/n).mkdir()
cfg=(official/'.codex/config.toml').read_text(encoding='utf8').replace(official.as_posix(),W.as_posix())
cfg=cfg.replace(W.as_posix()+'/.venv-win/Scripts/python.exe',official.as_posix()+'/.venv-win/Scripts/python.exe')
write(W/'.codex/config.toml',cfg)
shutil.copytree(F,W/'input/frozen');shutil.copytree(A/'sources',W/'input/sources')
shutil.copyfile(A/'input/TASK.txt',W/'input/TASK.txt')
shutil.copyfile(A/'review/INHERITED_NATIVE_REGISTRATION_STATUS.json',W/'input/NATIVE_REGISTRATION_STATUS.json')
prompt='''Perform ONE complete independent nonauthor public mathematical review of W8_PACKET001 in this fresh native verification-agent context. You authored neither proof. Read input/TASK.txt, input/NATIVE_REGISTRATION_STATUS.json, input/frozen/REVIEW_SCOPE.md and MATHEMATICAL_STATEMENT.md fully. Read PROOF.md, ACTUAL_FORCING_AND_MATCHING.md, RANGE_AND_BUDGET.md and FIRST_UNPROVED_ARROW.md completely. Personally reconstruct each claimed supporting assertion and read the actual used source statements and proof interfaces under input/sources as specified in DEPENDENCIES.md and SOURCE_BINDINGS.json. Old correct labels, summaries, source titles and hashes are not proofs. W7 is actual wrong, accepted=false; no partial acceptance exists. W6 public correct is limited R1-R4 and native remains BLOCKED. Preserve the inherited source-existence scope without silently upgrading it.\n\nUse installed verify-sequential-statements, check-referenced-statements and synthesize-verification-report skills for the mathematical method. Operational override under the explicit user fallback: native registration is BLOCKED and must remain so. Do not call memory_init/query/append, validate_verification_output, write_verification_output or another channel to perform those actions. Do not create verification.json, registered accepted labels, fact IDs or databases. No other model, child, verifier, search agent, Goal, Pharos, Horizon or publication. Remain in this own workspace. This is a PUBLIC independent assessment, not a registered native verdict.\n\nCheck the self-contained actual moments and right inverse, full physical geometry and constants, bilinear versus Hermitian conventions, actual conormal/area derivatives, virtual-cap stress jump and edges, all localization terms, A_p*rho_p normalization and output restoration, finite-cell quotient spaces/edge compatibility and complete modes, positive local-subdivision solves, full cut source reactions and sphere residual, the exact comparison constructions and all conormal increments, old-field majorants and their correct historical scopes, full transpose/cancellation and conditional consumer. A common-exterior cancellation or standard identity must not be called paid response. Do not infer actual path impossibility from an upper bound or missing estimate. The submission's classification is D: no carrying budget paid. Correctness of support, novelty, and terminal contribution are different questions. Check ALL claimed deductions even though S/48 itself is expressly open.\n\nWrite results/W8_PUBLIC_REVIEW/REPORT.md and PUBLIC_REVIEW.json with verdict correct or wrong, critical_errors, gaps, repair_hints, exact per-claim scope, novelty, terminal_contribution, native_registration=BLOCKED, native_accepted=false, fact_id=null, actual statement/proof SHA256 after checking bytes. Correct requires no gaps/errors within the submitted supporting claims; wrong must give precise locations and retained errors. Also write READ_LEDGER.json with personally read ranges, REVIEW_STATE.json and CHECKSUMS.sha256. Do not repair the frozen packet or issue a second review. Stop after this one complete report; final answer states public verdict, precise scope, first unpaid arrow and native blocked status.\n'''
write(W/'input/ACTUAL_DISPATCH_STAGED_002.md',prompt);write(A/'input/ACTUAL_REVIEW_DISPATCH_001.md',prompt)
old=Path('G:/RH_A01_20260908_001/publication/research/RETHLAS_CB_W6_FROZEN_SOURCE_HALVING_001_20261026/activations/20261026T054855Z/runtime/native_public_review.py')
write(A/'runtime/native_public_review.py',old.read_text(encoding='utf8').replace('rh_w6_independent_public_review','rh_w8_independent_public_review'))
save(A/'runtime/REVIEW_CAPABILITY_PLAN.json',{'at':now(),'status':'STAGED_NOT_DISPATCHED','role':'review_001','model':'gpt-6-astra','effort':'ultra','native_registration':'BLOCKED_INHERITED_NOT_RETRIED','public_only':True,'shared_config_changed':False,'approval_overrides':False,'denied_actions_replayed':False,'official_agent_sha256':sha((W/'AGENTS.md').read_bytes()),'prompt_sha256':sha(prompt.encode()),'statement_sha256':sha((F/'MATHEMATICAL_STATEMENT.md').read_bytes()),'proof_sha256':sha((F/'PROOF.md').read_bytes())})
print(json.dumps({'status':'FROZEN_AND_REVIEW_STAGED','packet':str(F),'proof_bytes':(F/'PROOF.md').stat().st_size,'roles_launched':0}))
