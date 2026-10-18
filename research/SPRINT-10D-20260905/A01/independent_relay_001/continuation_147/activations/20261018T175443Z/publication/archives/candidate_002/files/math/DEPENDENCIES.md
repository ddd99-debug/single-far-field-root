# C147 practical dependency and reading ledger

Frozen review_001 A-E have native independent acceptance; subsequent
live additions remain AUTHOR_RESEARCH. The unchanged target
is reproduced in STATEMENT.md. Native memory is NOT_INITIALIZED; genuine
refusals are in logs/NATIVE_TOOL_REFUSALS_001.json. These are authorized
ordinary research files, not a replacement memory initialization.

## Imported analytic theorem, with conventions and proof check

**paper_id:** Persson_1981_ArkMat_19_177_191.
Jan Persson, *On the analytic continuation of holomorphic solutions of
partial differential equations*, Arkiv for Matematik 19 (1981), 177–191.
**theorem_id:** Theorems 2.1–2.2; no arXiv identifier supplied.
Sources: data/c147.refs/literature/Persson_1981.txt and the bound original
PDF; original pages181,182,183 were visually read. SOURCE_RECEIPT.json
records provenance. This is the general-complex-dimension theorem, not the
paper's C2-specific boundary classification.

Write D_j=partial/partial z_j (no factor i), alpha=(alpha1,alpha'),
beta=(m,0,...,0), |z'|_infty=max_{j>=2}|z_j|. Let M,T>0, c in Cn,
and S={|z'-c'|_infty<M, |z1-c1|<T}. For holomorphic bounded coefficients
a_alpha, |alpha|<=m, set A_alpha=sup_S|a_alpha| and

    L=m e max_{1<=j<=m}
        (sum_{|alpha'|=j,|alpha|=m} alpha'! A_alpha)^(1/j).

Theorem2.1: if f is bounded holomorphic on S, the equation

    D1^m u + sum_{alpha!=beta,|alpha|<=m} D1^alpha1 D'^alpha'(a_alpha u)=f

with zero normal derivatives of orders0,...,m-1 on z1=c1 has a unique
holomorphic solution on S_L={z in S:|z'-c'|_infty<M-L|z1-c1|}.
The original printed O(z1^m) is in translated coordinates c=0.
The accompanying remark permits general holomorphic initial data by
subtracting their normal Taylor polynomial, and unbounded f by compact
exhaustion. It also converts to nondivergence form without changing the
principal coefficients. The domain slope depends only on those principal
coefficients. L=0 gives S itself by uniqueness and the limit of any L>0.

Theorem2.2: let Omega be open convex in Cn, with bounded holomorphic
coefficients a_alpha, |alpha|<=m, a_beta=1, and P=sum a_alpha D^alpha.
Compute L by the displayed formula using Omega (the author replaces
L=0 by1 for this theorem). Let

    S(r)={Re z1=0, |Im z1|<r, |z'|_infty<r},
    K(r)={|Im z1|<r, |z'|_infty<r-L|Re z1|}.

If V subset Omega is open convex, S(r) subset V, K(r) subset Omega,
u is holomorphic on V and f holomorphic on K(r), and Pu=f on their
domain of comparison, then a holomorphic solution v on K(r) exists
and agrees with u on V intersect K(r). The original text says Pu=f
in V although f is listed on K(r); our use is f=0 entire, so there
is no domain ambiguity in the actual application.

Proof read and checked: Lemma2.1 gives alpha'! h^(-|alpha'|) for
Cauchy derivatives. With |w|_r=sup_{|z'|<M-r}|w|, the printed p182
chooses

    K=1+max_j (me/L)^j sum_{|alpha|<m,alpha1=m-j} alpha'! A_alpha.

For j=m-alpha1>=1 it obtains the operator estimate

    sum_{alpha1=m-j}|D'^alpha'(a_alpha w)|_r
      <= |w|_(r-h) (L/(me))^j (h^(-1)+K)^j.

The recursion v0=f, v_(p+1)=-sum D1^(-m+alpha1)D'^alpha'(a_alpha v_p)
has the explicit majorant

    |v_p|_r <= N m^(p-1) sum_{j=p}^{mp}
         (L/(me))^j (p/r+K)^j |z1|^j/j!.

The induction uses h=r/(p+1), leaving pr/(p+1) for the previous
iterate, and counts at most m terms of each total order. Equations
(2.11)–(2.14) then bound this by C p (L|z1|/r)^p, proving compact
normal convergence in S_L. Repeated radial integration recovers u;
formal power-series uniqueness matches the solutions used in2.2.
For2.2 apply2.1 at every z1=i y1 and glue using the original initial
normal derivatives and uniqueness. This covers the full real slice.

**Coefficient-order caveat actually resolved for our use.** On p181
the printed transition from v=D1^m u to(2.3) commutes normal integration
past coefficient multiplication; for variable coefficients that equality
does not literally follow in that form. No such commutation is needed
without justification here: all coefficients after the affine unitary
change are constant. In this constant-coefficient case the printed
recursion, its estimates, and recovery u=D1^(-m)v are directly valid.
Our application uses only this fully checked special case; no amended
variable-coefficient proof or unrestricted version is claimed.

For C147 m=2 the coefficients are exactly those in PROOF section5.
The transverse second-order weights are2,1,2 on alpha'=20,11,02.
The mixed operator term already has its factor2. Thus
L=2e max(A110+A101,sqrt(2A020+A011+2A002)). Constant kappa^2/H11
enters the lower-order majorant K and remains present in the equation.
The original ball is convex, the complete closed slice has the strict
computed margin, and coefficients and zero forcing are entire. Every
used hypothesis is therefore supplied. The result is a standard local
continuation input, not a new middle-transport theorem.

## Read but not consumed as a continuation theorem

The supplied Tsuno_1976.txt was read completely. The original author is
**Yoshimichi Tsuno**; 'Yukio' in earlier metadata is a bibliographic error.
No Tsuno extension is invoked: no complete new pluriharmonic half-side
has been certified. Neither a Q-zero trace nor the symbol of Q is used
as a substitute. Its original PDF/text/receipt remain the source record.

## Actual old premises consumed

Paths below are relative to data/c147.refs. Original witness choices are
retained even when existential. No old TASK is executed.

| Source actually read | Use and boundary |
|---|---|
| TASK.md, MATH_NOTE.md, CAUCHY_CYCLE_CANDIDATE.md, DESIGN_REVIEW.md, SOURCES.md, SOURCE_BINDINGS.json, RUN_CONTRACT.json, START_AUTHORIZATION.md | Task and proposed design; no inherited acceptance for the proposals. |
| C146_review004_full_dependencies/DERIVATION_009_ACTUAL_SUPPORT_Q_APPROACH.md | Original A,t,B_*,Y_* and endpoint algebra. Full document read. |
| C146_inherited/C145_017.md | Actual fixed-t algebraic root; full document read. |
| C146_review004_full_dependencies/DERIVATION_011_SUPPORT_ENDPOINT_ELLIPTIC_REAL_FORM.md | Original complete endpoint field premise; full read. |
| C146_review004_full_dependencies/DERIVATION_012_ENDPOINT_REGULARITY_AND_SOURCE_CROSSING.md | Endpoint field and original G scope; full read. |
| C146_review004_full_dependencies/AMENDMENT_013_TWO_LAYER_SCOPE.md | Mandatory two-layer scope; full read. No suppression of a Green term. |
| C146_inherited/C145_COMPLETE_PROOF.md, derivation003 sections1–9 | Original F,d1 and matched A1 construction; only specified sections read, not whole file. |
| C146_review004_full_dependencies/DERIVATION_015_ENLARGED_ENVELOPE_AND_COMPLETE_RETURN.md | 015 pieces and all-overlap identity; full read. |
| C146_review004_full_dependencies/COORDINATOR_007_SUPPORT_LEAF_PROPAGATION_CANDIDATE.md | Entire leaf proof and actual harmonic-measure widths; full read. No uniform leaf width or automatic zero at another Q root. |
| C146_math__SOURCE_FRONTIER.md_SOURCE_FRONTIER.md | Actual A0 and characteristic contact scope; full read. |
| C146_math__ACTUAL_Q_TRANSPORT.md_ACTUAL_Q_TRANSPORT.md | Original transport labels and unclosed arrow; full read. |
| C146_math__CONVERGENCE.md_CONVERGENCE.md | First180 lines and targeted atlas passages only. No whole-file reading claim. |
| C146_scope_ACCEPTED_SCOPE_MAP.md | C146 review001–004 limited scopes; full read. Author packet004 is a distinct object. |
| COORDINATOR_HELPER_INPUT_AUDIT_001.md, COORDINATOR_NULL_RAY_TEST_002.md, COORDINATOR_HELPER_MIXED_FRONT_003.md, COORDINATOR_MIXED_SOURCE_BARRIER_004.md | Full read, AUTHOR_RESEARCH only. Current formulas are reconstructed; no acceptance inherited. |

The G-only cycle proof uses elementary Cauchy estimates, maximum/identity
principles, Stokes for finite piecewise smooth chains, compactness, and
the explicit deformation retraction of the affine quadric. The needed
cover homotopy and H2 computation are proved in PROOF, not imported as
an unread specialized continuation theorem. Frozen review001 does not
consume the complete C146 review004 proof as a lemma about arbitrary
cycles. The later actual read and limited B use are recorded below.

## Reproducibility and limits

The symbolic checks in code/exact_front_algebra.js use exact BigInt
polynomials/rationals. The raw successful output is
logs/exact_front_algebra_js.log; it is an author computation, not
independent verification. The earlier Python launcher failed and its
raw status is retained separately. No floating scan or numerical
scattering/optimization is used.

Read manifests and SHA256 lists bind bytes; they do not prove claims.
No actual arrival correction R has been defined, no physical pair is
excluded, and no statement about the maximal domain of U is made.

## Post-freeze dependency increment

PROOF11 reads and uses the complete
C146_review004_full_dependencies/DERIVATION_004_COMPLETE_PHYSICAL_RETURN.md
for the complete real source filling and outer-period calibration. Its
alpha is -eta in the current notation. This source was not used as a
black box in frozen review001; it is newly consumed in live author work.
The new parallel-wall incidence calculation is direct and assumes only
the original smooth tubular boundary and global support inequality.

## Post-freeze complete tube theorem use

PROOF12 has now read and consumed the complete coordinator frozen
C146_proof4_PROOF_PACKET_004.md and C146_statement4_STATEMENT_PACKET_004.md,
with C146_deps4_DEPENDENCIES_PACKET_004.md, C146_acceptance4_ACCEPTANCE.json
and C146_response4_ACTUAL_RESPONSE.json. Only its B statement is imported:
endpoint/postcontact actual-T closed lifted cycles have zero full Green
period by the completed-cover contraction and global eta=d beta+H.
Its precise target hypotheses and exclusions are restated in PROOF12.3.
The relative comparison for the new nonconvex Gamma_h is reconstructed
from its own full exterior-fluid filling; old C-D acceptance is not
silently transferred from the earlier analytic level. The precontact
critical source is explicitly retained, and the B theorem is not used there.

The cut-height regularization uses the scalar regular-value fact for a
smooth function on a compact surface: its critical values have measure
zero. PROOF17 proves this directly, so no unread external Sard theorem
is a premise. Its only role is selecting a smooth finite seam inside
a precomputed strictly positive kernel-gap interval. It neither supplies
an analytic continuation theorem nor removes an actual characteristic
barrier. No condition is added to the target D.

## Native acceptance actually read

Read review_001/ACTUAL_RESPONSE.json, NATIVE_VERIFICATION.json,
NATIVE_RETURN_BINDING.json and ACCEPTANCE.json. Recomputed native SHA256
cef30f7dfef59d606e0c485ad12bd7891de1118cd814cc0e2edcff553c086f3f;
recomputed frozen S/P/deps SHA values agree with ACCEPTANCE.json.
The reserialized ACTUAL_RESPONSE copy has SHA256
67c0261dc6ae992faf170fa80a6628530f1c6cb5e541b85cd9626fa219bee1c1.
Its mathematical JSON content agrees. Accepted scope is frozen A-E only,
not live PROOF11 onward or T_QN. No author verification call was made.
Section15 consumes only exact local algebra and the original atlas tests
already read; its additional conclusions inherit no acceptance.

## Review002 direct reads and precise application boundary

The complete original003 was subsequently read directly at
C146_review004_full_dependencies/DERIVATION_003_PAID_SOURCE_ENVELOPE_PERIOD_LAW.md.
Its sections1-2 supply the unchanged A0/F/d1 and real-projection clearance
used in PROOF16.3; its later far consumers are not used. Original004 and
the full C146 review004-B proof remain the source-history dependencies.
C145 review002 statement/dependency scope and C145_ACCEPTED_SCOPE were
read; transitive provision of all earlier originals is not whole-file
reading or acceptance of every earlier claim.

COORDINATOR_HELPER_FINITE_FRONT_005.md was read in full and its consumed
inequalities recomputed; SHA256
ae46aad0ffc267d1ee0ed463d623d4c35ac7a4c0650530d18c30d028519cd930.
It is included completely in review002 and remains author research.
COORDINATOR_HELPER_Q_ZERO_FRONT_006.md was also read in full; SHA256
f8d95ac49241eba1fbc8cb8d0a4096c505b1a180773e36f7f4eee1508e1d9558.
Its isolated-pole result needs an unpaid matching meromorphic model of
the actual field, is not consumed by review002, and remains author-only.

review002 supplies exact new S/P/dependencies and 96 byte-checked source
copies, including the full review001 38-file dependency set and complete
C146 review004 provided closure. N1-N5 alone form the proposed new scope.
Live14 and16.4 are not submitted. The larger-A1 test is sufficient only,
unproved at the required targets, and supplies no same-Q zero chain.
Selected Y_dagger at B=b+2R is used ONLY for C!=0; the C=0 branch is used
only on its proved positive-root interval through the first G exit.
