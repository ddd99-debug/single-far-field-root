"""Assemble the root checkpoint without touching staged references or control state."""
from pathlib import Path
import json,hashlib,datetime,difflib
ROOT=Path.cwd();PID="relay001/continuation_016_mixed_lower"
OUT=ROOT/"results"/PID; LOG=ROOT/"logs"/PID; REF=ROOT/"data"/(PID+".refs")
def save(name,text):
    p=OUT/name
    if p.exists(): raise FileExistsError(p)
    p.write_text(text,encoding="utf-8")
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
first_open="For the unique bounded solution of the unchanged forced M02 recurrence, prove that the complete actual Psi^0 has positive exponential type; equivalently, its Borel germ does not extend single-valuedly and holomorphically throughout zeta != 0. In the head-sensitivity formulation, the actual epsilon=0 must be shown nonexceptional."
result="""# RESULT

Terminal verdict: CHECKPOINT.

RH_MODE=RETHLAS_ONLY; DEVICE=A. One native lead; no helper/model delegation and no verifier call. Required configuration gpt-6-astra/ultra; effective backend identity UNVERIFIED. No verified blueprint is asserted.

The original-first gate was completed before any matching reference was opened: native save 2026-09-10T16:28:03.108213+00:00; INITIAL_ASSESSMENT.md filesystem save 2026-09-10T16:28:04.1755804Z. The first objective/reference-scope read began after 2026-09-10T16:28:16.4901492Z.

The complete root mixed-error proof and fixed-delta addendum survive independent reconstruction. Fresh exact M02 interval arithmetic confirms the finite inverse bound below 13, every required finite divisor, and the rational tail bound. No source label, prior acceptance or verifier status is a premise.

New scoped derivations:

- The SAME path approximants have error exp(-d l^2 log l) for every d<3/8, by bounding each path layer at its own minimum degree. The complete fixed-delta norm and coefficient transfer consequently hold for kappa<delta^2/8, improving the supplied delta^2/12 range without changing the approximants.
- For the actual reduced functional, the free-head perturbation x_2 -> x_2+i epsilon has a complete response H with N![w^N]H=K N^3 b^N(1+O(1/N)) for all large even N, with K=24 C_b sigma_2(b) Im(q_2)/(A_b b^2)>0. All mixed products and the entire radial operator are included. Its Borel transform has a nonremovable singularity at b.
- Along this free-head line, at most one epsilon can have exponential type below b. The actual epsilon=0 may be that exception. The perturbation violates the forced recurrence at degree 4, so this is an actual-operator sensitivity result, not another actual first field.
- Exact normally convergent Borel differential formulas for all four products, the full radial Borel PDE, and a near-circle Borel error bound were derived. An explicit paired-cancellation model defeats any inference from factor types alone.

No signed lower for the actual value Psi^[N,delta] or actual complete Psi^0 has been established. The stronger error and the response lower do not supply it.

One first open arrow:

> """+first_open+"""

The packet is blueprint.md, AUDIT.md, HEAD_SENSITIVITY_PROOF.md, SHARPER_PATH_ERROR.md, BOREL_PROOF.md, METHOD.md, RESUME.md, SOURCE_BINDINGS.md, STATE_DELTA.json and DEPENDENCY_GRAPH.mmd, with native memory and exact hashes. Rejected/failed versions and logs remain available.

Original physical alternatives A and B remain unresolved. Even a future auxiliary positive-type theorem would address only the selected quadratic route, not whole-class fixed-incidence uniqueness or an exact same-plane-wave counterpair.
"""
save("RESULT.md",result)
method="""# METHOD

The actual workspace AGENTS.md and complete task were read first. Native memory was initialized before reasoning. The substantive assessment was appended to memory and saved to INITIAL_ASSESSMENT.md before opening or listing matching references. The original assessment initially considered positive-definite-kernel tests; after the definitions were read, that preliminary interpretation was explicitly corrected: this lane concerns positive exponential type of an entire function.

Local workspace skills used were obtain-immediate-conclusions, construct-counterexamples, search-math-results, propose-subgoal-decomposition-plans, direct-proving and identify-key-failures. The single-lead and no-verifier overrides were maintained. No other lane, provenance origin, external configuration, Git state, Goal status or account was inspected or changed.

Three mechanisms were screened. The signed finite-path/contour approach gains a sharper actual remainder but still lacks a complete signed amplitude estimate and permitted contour argument. The selected direct Borel approach yields exact normally convergent product operators and the full radial PDE. The finite-head sensitivity approach provides a concrete nonzero direction of the actual map and a generic sharp-type statement, but does not decide its forced value. These mechanisms were worked by the same lead, without delegated model roles.

The decisive fresh calculation is the imaginary coordinate-two head variation. Its inner diagonal T_2 response vanishes, while the actual complex transport creates an outer real U_2 response Im(q_2)>0. Multiplication by the large comparison U^0 produces an N^3 b^N coefficient. Every inner radial shell is bounded by O(N b^N). This yields a signed response lower and a genuine Borel singularity, then exposes the exact remaining exceptional-value issue.

The sharper path estimate uses a layer-dependent absolute bound rather than reusing the last layer's worst degree. The exact sum m(l-m-1), m=floor(l/4), changes the logarithmic constant from 1/4 to 3/8. This is for the unchanged actual forcing and path depth; it does not approximate the mixed sum by a hypergeometric model.

The Borel product rule is derived from absolute coefficient convolution and Cauchy derivative bounds. The radial identity retains the low Taylor values and both characteristic families. Neither statement is a noncancellation theorem.

Failures retained:

1. Download of the Pauls–Frisch primary PDF succeeded; pypdf extraction failed because that package is absent. Installed pdftotext then extracted the same PDF successfully. The original JSON still records its real failure; no package was installed.
2. new_exact_tests.py failed on real-interval-left multiplication of a complex rectangle. new_exact_tests_v2.py reverses that operand order and uses an explicit integer parity sign for negative Laurent exponents. The first source and stdout/stderr were not overwritten; the exact diff is archived.
3. Factorwise positive-type reasoning fails by the full four-term paired-cancellation model in BOREL_PROOF.md.
4. Treating a free-head response as another forced solution fails at l=4 by -i epsilon p_2.
5. The root sources' old missing-mpmath failure and conditional radial interval examples were inspected as their actual scope warrants, not rerun as purported successful diagnostics.

Fresh exact computations: M02 finite inverse and rational tail; 57 multiplier identities and one complete conjugate-product check; nine central/overflow checks and 83 angular conversions; 16 rational Borel-algebra cases (three identities each); actual radius intervals for the positive response constant and p_2!=0. Finite arithmetic supports the stated constant/algebra checks; the infinite conclusions have separate complete proofs. No finite precision source trend is used.

First open arrow: """+first_open+"\n"
save("METHOD.md",method)
resume=r"""# RESUME

Terminal verdict: CHECKPOINT. Continue only within this exact isolated lane.

Read RESULT.md, blueprint.md and the single first open arrow below. The complete selected author inputs remain immutable under data/relay001/continuation_016_mixed_lower.refs/. Source origin paths are provenance only. Current native memory is memory/relay001/continuation_016_mixed_lower/. No other lane's memory or review is needed.

First open arrow: """+first_open+r"""

The best concrete starting facts are the actual degree-two response, its Borel singularity at b, and the at-most-one-exception corollary. A continuation must use the unique forced recurrence to decide its actual head, or control the complete Borel singular germs of all products and Q. It must not replace the forced head by a generic one.

Existing exact artifacts are frozen. For reproduction, execute the already adapted sources with the permitted interpreter, -Xutf8 -B, retaining raw stdout/stderr. The original commands were:

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -Xutf8 -B results/relay001/continuation_016_mixed_lower/certify_blocks.py 02
    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -Xutf8 -B results/relay001/continuation_016_mixed_lower/transform_checks.py
    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -Xutf8 -B results/relay001/continuation_016_mixed_lower/reduction_checks.py
    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -Xutf8 -B results/relay001/continuation_016_mixed_lower/new_exact_tests_v2.py

Before rerunning, preserve these outputs and make a new exact destination-only adaptation in this same lane. Some scripts refuse existing output; the certificate script itself does not, so do not rerun it directly onto the frozen JSON. No installation, environment replacement or external workspace access is needed.

The failed test predecessor and failed pypdf extraction remain separate evidence. The successful extraction command was:

    pdftotext -layout data/relay001/continuation_016_mixed_lower.refs/retrieval/Pauls_Frisch_nlin0609025.pdf data/relay001/continuation_016_mixed_lower.refs/retrieval/Pauls_Frisch_nlin0609025.txt

No verifier was called; no verification JSON or blueprint_verified.md exists from this run. Root independently decides any subsequent verification. Mathematical proofs here remain scoped author derivations until that separate audit. Original alternatives A and B remain open.
"""
save("RESUME.md",resume)
state={"terminal_verdict":"CHECKPOINT","RH_MODE":"RETHLAS_ONLY","device":"A","problem_id":PID,"created_utc":now,"configured_role_requirement":{"model":"gpt-6-astra","reasoning_effort":"ultra"},"effective_backend_identity":"UNVERIFIED","history_visibility":"Original task and native assessment first; exact matching staged references thereafter; public primary retrieval and new lane work only.","delegation_calls":0,"verifier_calls":0,"blueprint_verified_created":False,"canonical_state_modified":False,"git_or_goal_modified":False,"original_alternatives":{"A":"unresolved","B":"unresolved"},"root_error_audit":"Independently reconstructed with fresh exact M02 finite evidence; no defect found in stated interface.","scoped_new_derivations":[{"id":"path_layer_bound","result":"same approximants: d<3/8"},{"id":"mixed_transfer_improvement","result":"fixed delta: kappa<delta^2/8"},{"id":"actual_head_response","result":"N![w^N]H=K N^3 b^N(1+O(1/N)), K>0, even N"},{"id":"head_exception","result":"at most one free-head epsilon has type below b; actual epsilon=0 not identified"},{"id":"borel_calculus","result":"exact product differential operators, full radial PDE, near-circle approximation"}],"actual_signed_lower":"not established","first_open_arrow":first_open,"proof_files":["AUDIT.md","SHARPER_PATH_ERROR.md","HEAD_SENSITIVITY_PROOF.md","BOREL_PROOF.md"],"prohibited_promotions":["No positive-type theorem for actual forced Psi0","No physical endpoint","No verification label","No claim status inherited"],"failure_artifacts":["logs/relay001/continuation_016_mixed_lower/primary_retrieval.json","logs/relay001/continuation_016_mixed_lower/primary_retrieval.stderr.txt","results/relay001/continuation_016_mixed_lower/new_exact_tests.py","logs/relay001/continuation_016_mixed_lower/new_exact_tests.stderr.txt"]}
save("STATE_DELTA.json",json.dumps(state,indent=2)+"\n")
graph="""flowchart TD
  T["Frozen original physical alternatives"] --> S["Auxiliary scope only"]
  G["Original-first saved gate"] --> R["Complete staged bytes and fresh source bindings"]
  R --> I["Actual M02 recurrence + fresh exact finite inverse + analytic tail"]
  I --> D["Exact U,V,D,T; fixed U0,D0; F3 bridge and all overflow"]
  D --> Q["Full spectral Q and divided differences"]
  I --> P["Same local paths: layerwise error d less than 3/8"]
  P --> E["Whole mixed error: kappa less than delta^2/8, fixed delta"]
  D --> E
  Q --> E
  D --> H["Actual-map imaginary x2 response: K N^3 b^N"]
  Q --> H
  H --> X["At most one exceptional free-head parameter"]
  D --> B["Convergent full Borel product formulas"]
  Q --> B
  H --> HB["Response Borel singularity at b"]
  B --> O["OPEN: actual forced x has nonzero surviving Borel singularity"]
  X --> O
  HB --> O
  E --> O
  O -. "if proved: selected auxiliary obstruction only" .-> S
"""
save("DEPENDENCY_GRAPH.mmd",graph)
bindings=json.loads((LOG/"source_binding_and_adaptation.json").read_text())
source="# SOURCE BINDINGS AND APPLICABILITY\n\nAll staged source bytes were checked at the first complete read. Names and hashes are provenance, not mathematical premises. Origin paths were not followed. The necessary statements were reconstructed in AUDIT.md and the new proof files.\n\n"
source+="| Staged matching file | SHA256 |\n|---|---|\n"
for b in bindings["bound_files"]:
    source+="| "+b["path"].replace("\\","/").split(".refs/")[-1]+" | "+b["sha256"]+" |\n"
source+="\nDependency instantiations: M02_COMPLETE_PROOF Lemmas 1-4 supplies the exact finite/tail inverse and source; TAIL_PROOF and COMPLEX_ORDER_BLUEPRINT Lemmas 4-5 supply comparison normalization and factorial classes; ACTUAL_SOURCE_PROOF and NEW_AUTHOR_BRIDGE_REPAIR bind the literal scalar source; SIGNED_TRANSFORM_PROOF and COMPLEX_ORDER_BLUEPRINT Theorem 6 supply all angular/radial sums and overflow; the complete root path/error/addendum files supply the audited interfaces. Every used part was checked by mathematical reconstruction. Higher-jet and pending acceptance material is not a premise.\n\n"
source+="New public retrieval: Pauls–Frisch, arXiv:nlin/0609025v2, Section IV equations (31)-(41) and Section V, [primary record](https://arxiv.org/abs/nlin/0609025). The downloaded paper's general Polya proof is explicitly omitted, so that theorem was not imported. Its examples motivate the singularity test; all used Borel rules and the qualitative type criterion are proved locally. The native search returns were screened without importing their unrelated results.\n\n"
for p in sorted((REF/"retrieval").glob("*")):
    if p.is_file():source+=f"- {p.name}: {sha(p)}\n"
source+="\nNo source provides the actual noncancellation conclusion. Source search failure and a false claim remain distinct findings.\n"
save("SOURCE_BINDINGS.md",source)
# Preserve the exact difference between failed and successful new-test versions.
v1=(OUT/"new_exact_tests.py").read_text().splitlines(True)
v2=(OUT/"new_exact_tests_v2.py").read_text().splitlines(True)
save("archive/new_exact_tests_v1_to_v2.diff","".join(difflib.unified_diff(v1,v2,fromfile="new_exact_tests.py",tofile="new_exact_tests_v2.py")))
original=(ROOT/"data"/(PID+".md")).read_text(encoding="utf-8").split("## New matching native task:",1)[0].rstrip()
intro="# Independent mixed-lower checkpoint blueprint\n\nTerminal verdict: CHECKPOINT. RH_MODE=RETHLAS_ONLY. One lead; no delegation or verifier. The exact original target appears last. The statements below are scoped derivations, not a verified complete proof of either physical alternative. The complete actual signed lower remains unresolved.\n\n"
parts=[(OUT/name).read_text(encoding="utf-8") for name in ("AUDIT.md","SHARPER_PATH_ERROR.md","HEAD_SENSITIVITY_PROOF.md","BOREL_PROOF.md")]
final="\n\n# final target: original fixed-incidence inverse obstacle problem\n\n## statement\n\n"+original+"\n\n## proof status\n\nNeither alternative A nor alternative B has been established. No exact physical obstacle pair, endpoint continuation or whole-class uniqueness theorem is asserted. The input's task-specific no-verifier instruction overrides its quoted generic verifier step for this lane; none was called.\n\nThe original fixed k,d, coefficient-one plane wave, full complex far field, obstacle class and quantifiers remain unchanged. The auxiliary derivations above cannot substitute for them.\n\nOne first open arrow: "+first_open+"\n\nTerminal verdict: CHECKPOINT.\n"
save("blueprint.md",intro+"\n\n".join(parts)+final)
# Mechanical packet checks are not proof verification.
blue=(OUT/"blueprint.md").read_text()
assert original in blue and blue.rfind("# final target:")>blue.rfind("# lemma ")
assert not (OUT/"blueprint_verified.md").exists()
assert all((OUT/p).exists() for p in ("RESULT.md","STATE_DELTA.json","DEPENDENCY_GRAPH.mmd","METHOD.md","RESUME.md"))
check={"kind":"MECHANICAL_PACKET_CHECK_NOT_PROOF_VERIFICATION","timestamp_utc":now,"original_complete_statement_preserved":True,"original_statement_sha256_normalized_utf8":hashlib.sha256(original.encode()).hexdigest(),"native_initial_file_sha256":sha(OUT/"INITIAL_ASSESSMENT.md"),"blueprint_sha256":sha(OUT/"blueprint.md"),"failed_version_retained":True,"new_test_version_diff":"archive/new_exact_tests_v1_to_v2.diff","verified_file_absent":True,"proof_verifier_calls":0}
(LOG/"packet_checks.json").write_text(json.dumps(check,indent=2)+"\n",encoding="utf-8")
print(json.dumps(check,indent=2))

