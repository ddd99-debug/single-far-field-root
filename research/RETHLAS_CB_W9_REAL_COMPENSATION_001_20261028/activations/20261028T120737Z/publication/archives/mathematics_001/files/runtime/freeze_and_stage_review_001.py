from pathlib import Path
from datetime import datetime, timezone
import json, shutil, hashlib
A=Path(__file__).resolve().parents[1]
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def write(p,t):
    p.parent.mkdir(parents=True,exist_ok=True);p.write_text(t,encoding="utf8")
def save(p,v):write(p,json.dumps(v,ensure_ascii=False,indent=2)+"\n")
for role in ["author_001","author_002"]:
    ret=json.loads((A/"runtime"/role/"RETURN.json").read_bytes())
    close=json.loads((A/"runtime"/role/"CLOSE.json").read_bytes())
    assert ret["turn"]["status"]=="completed" and close["native_exit"]==0
assert (A/"coordinator/AUTHOR_PREFLIGHT_001.md").exists()
F=A/"math/frozen/packet001";assert not F.exists();F.mkdir(parents=True)
wanted=["MATHEMATICAL_STATEMENT.md","PROOF.md","ACTUAL_COMPENSATION_AND_RESPONSE.md",
        "RANGE_AND_BUDGET.md","FIRST_UNPROVED_ARROW.md","DEPENDENCIES.md","RESULT.md"]
for role in ["author_001","author_002"]:
    src=A/"native"/role/"results/W9"
    for n in wanted:
        assert (src/n).is_file(),(role,n)
        b=(src/n).read_bytes();out=F/"authors"/role/n
        out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(b)
    for p in src.iterdir():
        if p.is_file() and p.name not in wanted and p.suffix in [".md",".mmd",".json",".jsonl",".sha256"]:
            shutil.copyfile(p,F/"authors"/role/p.name)
        if p.is_file() and p.name.startswith("exact") and p.suffix in [".ps1",".log"]:
            shutil.copyfile(p,F/"authors"/role/p.name)
    if (src/"drafts").exists():
        for p in (src/"drafts").rglob("*.md"):
            out=F/"authors"/role/p.relative_to(src)
            out.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,out)
    scripts=A/"native"/role/"scripts"
    if scripts.exists():
        for p in scripts.glob("exact*"):
            if p.is_file():
                out=F/"authors"/role/"scripts"/p.name
                out.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,out)
intro="""# W9 packet001 — real compensation on the same actual endpoint

Frozen author candidate. Claimed result class: **D / NO_NEW_CARRYING_ESTIMATE**.
The exact two author statements below and their complete proof companions
constitute ONE submitted package. They are two author attempts, not independent
reviews. Their local notation is scoped to the named part. All claimed
supporting assertions, actual-source bounds, finite-window and cost formulas
are included in the requested nonauthor review.

PRE_REVIEW_ERRATUM_001.md records the corrected author_001 draft range display
(1.4): the final author text already separates the two independent upper
bounds. The original draft error is provenance, not a current claim. Both
original and correction are supplied.

No budget-paying full Y estimate, positive remainder reserve, second
half-level, new physical endpoint, control obstruction, general CB result,
or numerical certificate is claimed. A finite sufficient upper bound is
not class B. An upper bound that does not pay a budget is not a lower
bound proving physical failure.

W7 and W8 remain original wrong packages, with no partial acceptance.
W6's limited public R1-R4 status and native BLOCKED remain unchanged.
The inherited historical source-existence interface is disclosed, not
newly certified by the present deductions. Dependencies must be read at
their actual scope; the task text is NOT a mathematical premise.

## Part I: exact six-real controls, source-linked price and body corrections

"""
statement=intro+(F/"authors/author_001/MATHEMATICAL_STATEMENT.md").read_text(encoding="utf8")
statement+="\n\n## Part II: complete response, finite path and independent attack\n\n"
statement+=(F/"authors/author_002/MATHEMATICAL_STATEMENT.md").read_text(encoding="utf8")
assert (A/"input/TASK.txt").read_text(encoding="utf8").strip() in statement
write(F/"MATHEMATICAL_STATEMENT.md",statement)
for n in ["PROOF.md","ACTUAL_COMPENSATION_AND_RESPONSE.md","RANGE_AND_BUDGET.md","DEPENDENCIES.md"]:
    parts=["# W9 packet001 — "+n.removesuffix(".md").replace("_"," ")+"\n\n"
           "Both exact author texts follow. No mathematical edits were made during assembly. "
           "AUTHOR_RESEARCH labels identify provenance and cannot anticipate a later review. "
           "PRE_REVIEW_ERRATUM_001 documents the draft (1.4) error already corrected in the final text. "
           "Each part uses its own explicitly defined notation; no unproved bound in one "
           "part is supplied by a name reused in the other.\n"]
    for role in ["author_001","author_002"]:
        parts += ["\n\n# "+role+"\n\n",(F/"authors"/role/n).read_text(encoding="utf8")]
    write(F/n,"".join(parts))
write(F/"FIRST_UNPROVED_ARROW.md","""# Unique first unproved response arrow

At the same actual endpoint and the unique real compensation direction,
the proved source-correlated formulas and supporting prices do NOT yet
yield a complete full-Y response estimate that pays a stated downstream
budget with positive reserve. One sufficient, unproved consumer is
a*||D_comp||_Y/S <= a*A1/S < 1/48.
Neither an ordinary-far-field L2 contraction, a small xi, nor A1<infinity
proves this. This package does not prove the opposite inequality either.

Finite coverage lambda_* >= a, the full remainder debit, Q_tail before a
and all source-prefix/geometric costs remain later obligations. No new
half-level or endpoint is certified. The scoped outcome is D, not a
control impossibility theorem.

## Exact author diagnostics
"""+(F/"authors/author_001/FIRST_UNPROVED_ARROW.md").read_text(encoding="utf8")+
"\n\n"+(F/"authors/author_002/FIRST_UNPROVED_ARROW.md").read_text(encoding="utf8"))
shutil.copyfile(A/"sources/BOUND_SOURCE_INDEX.json",F/"SOURCE_BINDINGS.json")
for n in ["AUTHOR_PREFLIGHT_001.md","ENTRY_CALIBRATION_WORKING.md","PRE_REVIEW_ERRATUM_001.md"]:
    shutil.copyfile(A/"coordinator"/n,F/n)
write(F/"REVIEW_SCOPE.md","""# One complete nonauthor public review

Read the complete new statement, both exact proofs, BOTH response and range
companions WITH PRE_REVIEW_ERRATUM_001 explaining the already corrected
author_001 range (1.4); original author draft bytes are preserved. The invalid
draft chain is NOT a current claim. Read the source dependencies and used statements and
proof interfaces. Also review ENTRY_CALIBRATION_WORKING and the mathematical
claims in AUTHOR_PREFLIGHT. Review every supporting claim, including constants,
old range applicability, body terms, finite-step geometry, inverse bounds,
cost recursions and normalization. Outcome D does not excuse an error in a
claimed deduction. Conversely the explicitly unclaimed downstream budget
is not an assertion whose omission alone makes the scoped package wrong.

Correctness, novelty and terminal contribution are separate. No past wrong
package receives partial acceptance. The source-existence assumptions and
old original thresholds must remain explicit. Exact symbolic prices are not
numerically certified prices or newly paid inequalities.

Native registration remains BLOCKED_INHERITED_NOT_RETRIED. Use only the
authorized fresh native verification-agent PUBLIC fallback; do not retry
memory registration, validation, facts or another route to denied persistence.
After the first complete report, correct or wrong, stop. No repair or
second review is authorized in W9. No Horizon/Lean run is claimed.
""")
shutil.copyfile(A/"reading/INCREMENTAL_READING_SCOPE.md",F/"READING_SCOPE.md")
rows=[]
for p in sorted(F.rglob("*")):
    if p.is_file():
        b=p.read_bytes();rows.append({"path":p.relative_to(F).as_posix(),"bytes":len(b),"sha256":sha(b)})
save(F/"FREEZE_MANIFEST.json",{"at":now(),"packet":"W9_PACKET001","files":rows,
 "statement_sha256":sha((F/"MATHEMATICAL_STATEMENT.md").read_bytes()),
 "proof_sha256":sha((F/"PROOF.md").read_bytes()),"status":"FROZEN_AUTHOR_CANDIDATE","native_accepted":False})
W=A/"native/review_001";assert not W.exists();W.mkdir()
official=Path("C:/Users/dell/src/Rethlas/agents/verification")
for n in ["mcp",".agents"]:
    if (official/n).exists():shutil.copytree(official/n,W/n,ignore=shutil.ignore_patterns("__pycache__"))
shutil.copyfile(official/"AGENTS.md",W/"AGENTS.md")
for n in [".codex","input","results"]:(W/n).mkdir()
cfg=(official/".codex/config.toml").read_text(encoding="utf8").replace(official.as_posix(),W.as_posix())
cfg=cfg.replace(W.as_posix()+"/.venv-win/Scripts/python.exe",official.as_posix()+"/.venv-win/Scripts/python.exe")
write(W/".codex/config.toml",cfg)
shutil.copytree(F,W/"input/frozen");shutil.copytree(A/"sources",W/"input/sources")
shutil.copyfile(A/"input/TASK.txt",W/"input/TASK.txt")
shutil.copyfile(A/"review/INHERITED_NATIVE_REGISTRATION_STATUS.json",W/"input/NATIVE_REGISTRATION_STATUS.json")
prompt="""Perform ONE complete independent nonauthor PUBLIC mathematical review of W9_PACKET001 in this fresh native verification-agent context. You authored neither proof. Read input/TASK.txt, input/NATIVE_REGISTRATION_STATUS.json, and input/frozen/REVIEW_SCOPE.md. Read the complete MATHEMATICAL_STATEMENT.md, PROOF.md, ACTUAL_COMPENSATION_AND_RESPONSE.md, RANGE_AND_BUDGET.md, FIRST_UNPROVED_ARROW.md, AUTHOR_PREFLIGHT_001.md and ENTRY_CALIBRATION_WORKING.md. Read both authors' DEPENDENCIES.md and every actual used source statement/proof interface in input/sources using SOURCE_BINDINGS.json. Personally reconstruct the new supporting assertions. Old verdicts, file titles, hashes, and summaries are not proofs. W7 and W8 remain wrong; W6 public R1-R4 scope is limited and native BLOCKED. Do not silently newly certify all historical source construction.

Read PRE_REVIEW_ERRATUM_001.md before assessing author_001 range display (1.4). The author final text already separates its two independently proved upper bounds. The preserved draft chain is not a current claim. Review the correction and all remaining current claims; retain draft errors as provenance, not silently edited originals.

Use the installed verify-sequential-statements, check-referenced-statements and synthesize-verification-report skills for mathematical checking. Explicit user-authorized operational fallback: native registration is BLOCKED and must remain so. Do not call memory_init/query/append, validate_verification_output, write_verification_output or another route to those blocked actions. Do not create verification.json, fact IDs, accepted native labels or databases. No other model, subagent, search agent, verifier, Goal, Pharos, Horizon or publication. Work only in this own workspace. This is an independent PUBLIC assessment, not registered native acceptance.

Check: transported physical moments versus right inverses; exact unchanged Schur coordinates and original actual six-real Jacobian range; R^3 q0^2 physical k normalization; complete collar energy and Frobenius factors; original complex-u source range and full Cauchy prices without differentiating C0 errors; the linked plane load/Gram with FF4=4pi far field; real versus bilinear and Hermitian conventions; all body-source and moment corrections; full inverse and transpose response signs; ordinary-far-field contraction and its STRICT L2 scope; fixed original source selector applicability and explicit unpaid constants; actual affine T_u composition, material/Eulerian acceleration, second coefficient derivatives, normal graph factors for B_lambda, full operator finite-window/remainder bounds, all physical prefix/compensation costs, channel/reach/topology and separation.

Correctness of support, novelty and terminal contribution are separate. The submitted classification is D: no complete S/48 budget is paid, no second halving, no physical obstruction. Check ALL claimed support even though this budget is open. Do not require the explicitly unclaimed inequality as a proved theorem, and do not treat missing estimates or a large upper bound as actual path failure. No numerical six-vector or certified small A1 is claimed. Flag inconsistent constants, hidden strengthened ranges, any unproved supporting claim or improper dependency fit precisely.

Write results/W9_PUBLIC_REVIEW/REPORT.md and PUBLIC_REVIEW.json with verdict correct or wrong, critical_errors, gaps, repair_hints, exact per-claim scope, novelty, terminal_contribution, native_registration=BLOCKED, native_accepted=false, fact_id=null, and actual statement/proof SHA256. Correct requires no errors/gaps in all submitted support. Also write READ_LEDGER.json (personally read ranges), REVIEW_STATE.json and CHECKSUMS.sha256. Do not edit/repair the frozen packet or start a second review. Stop after this one complete report. Final answer: public verdict, exact scope, first unpaid arrow, native blocked status.
"""
write(W/"input/ACTUAL_DISPATCH_STAGED_002.md",prompt)
write(A/"input/ACTUAL_REVIEW_DISPATCH_001.md",prompt)
save(A/"runtime/REVIEW_CAPABILITY_PLAN.json",{"at":now(),"status":"STAGED_NOT_DISPATCHED",
 "role":"review_001","model":"gpt-6-astra","effort":"ultra","public_only":True,
 "native_registration":"BLOCKED_INHERITED_NOT_RETRIED","shared_config_changed":False,
 "denied_actions_replayed":False,"official_agent_sha256":sha((W/"AGENTS.md").read_bytes()),
 "prompt_sha256":sha(prompt.encode()),"statement_sha256":sha((F/"MATHEMATICAL_STATEMENT.md").read_bytes()),
 "proof_sha256":sha((F/"PROOF.md").read_bytes())})
print(json.dumps({"status":"FROZEN_AND_REVIEW_STAGED","packet":str(F),"roles_launched":0}))

