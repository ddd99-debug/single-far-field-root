from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
B=Path(r"G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001")
O=B/"continuation_009/local_spectral_realization"
def digest(b): return hashlib.sha256(b).hexdigest()
def text(p): return p.read_bytes().decode("utf-8-sig").replace("\r\n","\n").replace("\r","\n")
def put(name,data):
    (O/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8",newline="\n")
packet="continuation_008/verification/M48_finite_order_realization_and_entire_space_countertests/proof.md"
sources=[
("continuation_006/shape_incidence_continuation/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md","complete canonical first-order proof; all formulas and full tail argument read"),
("continuation_006/shape_incidence_continuation/certify_complex_dipole.py","complete existing finite-certificate source read; not executed in this task"),
("continuation_006/shape_incidence_continuation/complex_dipole_certificate.json","complete existing certificate output read; no new numerical verification inferred"),
("continuation_008/curved_incident_test/PROOF.md","complete proof read; fixes W_1=W_p-U_0 and the canonical first boundary equations"),
("continuation_008/third_order_attack/FINITE_ORDER_REALIZATION.md","complete proof read; all-degree cluster and actual collar estimates, also rederived as needed in new proof"),
(packet,"complete carrying packet available for controller; mechanically bound, not a new whole-packet verifier result"),
]
records=[]
whole=text(B/packet)
for rel,scope in sources:
    p=B/rel
    blob=p.read_bytes()
    record=dict(path=rel,absolute_path=str(p),bytes=len(blob),sha256=digest(blob),read_scope=scope)
    if rel!=packet:
        part=text(p).strip()
        n=whole.find(part)
        assert n>=0,rel
        record["complete_normalized_text_inside_M48"]=dict(
          normalized_sha256=digest(part.encode()),first_line=whole.count("\n",0,n)+1,
          last_line=whole.count("\n",0,n+len(part))+1,
          normalization="UTF-8-sig; CRLF/CR to LF; source outer whitespace stripped only")
    records.append(record)
now=datetime.now(timezone.utc).isoformat()
put("SOURCE_MANIFEST.json",dict(created_utc=now,
    no_verdict_as_premise=True,
    new_mathematics="PROOF.md Sections 3-7; complete finite-dimensional spectral construction and tangent matching",
    minimal_safe_complete_dependency_container=packet,
    container_sha256=digest((B/packet).read_bytes()),
    no_source_edited=True,no_new_numerical_run=True,
    sources=records))
put("PRIMARY_SOURCE_LOCATOR.json",dict(recorded_utc=now,
    primary=[dict(authors="Ahmad El Soufi and Said Ilias",
      title="Domain deformations and eigenvalues of the Dirichlet Laplacian in a Riemannian manifold",
      version="arXiv:0705.1263v1 (2007-05-09)",
      url="https://arxiv.org/pdf/0705.1263",
      actual_read="Proposition 2.1, Corollary 2.1 and Lemmas 3.1-3.2 with their complete relevant proofs, printed pages 4-10",
      use="primary context for analytic domain pullback and full Hadamard form; new multiparameter Riesz frame and matrix formula are independently derived",
      excluded="no inference of multiparameter individual-eigenvector analytic diagonalization",
      no_local_pdf_or_fulltext_export=True)],
    failed_or_unused=[dict(url="https://onlinelibrary.wiley.com/doi/pdf/10.1002/cpa.3160100204",
      outcome="redirected to abstract/metadata HTML; no full proof read; not used"),
      dict(url="https://archive.ymsc.tsinghua.edu.cn/pacm_download/21/767-JDG-81-3-A6-toth.pdf",
      outcome="opened but not fully examined; not used")]))
files=[]
for p in sorted(O.iterdir()):
    if p.is_file() and p.name!="FREEZE_MANIFEST.json":
        b=p.read_bytes()
        files.append(dict(path=p.name,bytes=len(b),sha256=digest(b)))
put("FREEZE_MANIFEST.json",dict(frozen_utc=datetime.now(timezone.utc).isoformat(),
    status="COMPLETE_AUTHOR_CANDIDATE_NOT_SUBMITTED",
    original_goal_resolved=False,domain_scope="actual bounded moving annulus and smooth closure only",
    no_native_call=True,files=files))
print(json.dumps(dict(status="FROZEN",
    files=[r for r in files if r["path"] in ["PROOF.md","STATEMENT.md","SOURCE_MANIFEST.json"]],
    freeze_sha256=digest((O/"FREEZE_MANIFEST.json").read_bytes()),
    carrying_source_matches=len(sources)-1),indent=2))

