# stage11r2b — controlled round04 natural report

Report time: 2026-10-14 11:19:26 UTC. Project cb-uniqueness-20261010t153933z;
activation 20261014T075449Z. Assignment: actual-fluid constraints on the
regular-C, rank-two flat endpoint branch. Status: AUTHOR_UNVERIFIED
mathematical progress; the requested lower-state upper bound remains open.

## Outcome and completed work

The complete new object is ACTUAL_FLUID_STATEMENT.md plus
ACTUAL_FLUID_PROOF.md, v02, packaged without omissions as
WHOLE_ACTUAL_FLUID.md. It proves at author level a uniform whole-field
doubling estimate on the actual three-sector own-fluid union, computes
the full two-phase current with extra real nodal sheets retained, and
derives two original-source moments which recover both endpoint data.
It does not exclude the surviving n>=6 endpoint branch.

1. **Actual domain and uniform continuation bound.** The physical fields
   glue on O={y1>0 or y2>0}, using equality only on the exposed common
   quadrant. The missing fourth sector remains material. Only the two
   negative wall halves bound O; a zero extension owes both conormal
   sources. A harmonic lift of each real phase permits a weighted
   frequency argument. Moving the center by A_geo r^2(nu1+nu2) makes both
   physical boundary terms nonnegative. Weighted Rellich identities and
   shifted-center comparison give G(r/2)>=exp(-D_*)G(r), uniformly over a
   compact edge subarc and the unit real phase circle. D_* is explicitly
   determined by fixed geometric bounds and actual fixed-scale mass
   ratios. The bound crosses all nearby twist zeros and accumulating
   components without dividing by tau. Its observation is the whole field.

2. **Complete current and actual extra nodal sheets.** For every distinct
   positive even pair m<l, the exact three-sector current yields the
   general cap coefficient
   c_ml=2ml[1-(-1)^((m+l)/2)]/[(m+l)(l-m)(m+l+2)].
   It cancels in each complete own-fluid half-disk. The m=2,l=4
   specialization gives F++=tau Delta1 R^8/24+O(R^9) and
   G++=delta Delta1 R^8/3+O(R^9), exactly reproducing
   (tau Delta_i)'=-8delta Delta_i, Delta2=-Delta1.
   The extra real nodal sheet carries leading integrated flux
   -Delta1 R^6/12; it was not removed. In general at least
   (l-gcd(m,l))/2 unshared real nodal sheets occur in the common quadrant.
   This prevents application of a same-zero-set ratio theorem to that
   pair, while leaving all other nodal and critical sets in the exact current.

3. **Entire original-source response at the endpoint.** Set
   w=U1^0-U2^0, retaining actual differences in hidden common fluid, and
   f_R=2 grad chi_R.grad w+(Delta chi_R)w. Two exact entire Helmholtz tests,
   cos(kz) Re[(xi1+i xi2)^(n-1)] and
   sin(kz)/k Re[(xi1+i xi2)^(n-1)], give source moments
   Q0=n I_n A(0)R^(2n)+O(R^(2n+1)) and
   Q1=n J_n A'(0)R^(2n+2)+O(R^(2n+3)), with explicit positive I_n,J_n
   and Q_b=-integral f_R phi_b. Both wall maps, source traces, area factors
   and cutoff corrections are retained; every A(0) contribution at the
   second-moment order cancels by t parity. The full source moment matrix
   tends to an invertible multiple of the endpoint two-vector when
   Im(conj(A(0))A'(0))!=0. The real two-phase map v->f_R[v] has singular
   values comparable to R^(n-1/2) and R^(n+1/2). Thus the complete
   annular forcing is nonflat although all finite lower-source norms
   are flat. The mathematical tests add no physical measurements.

## Exact remaining comparison

Let L_(p,n)(R;v) be the maximum, on |t|<=2R, of every original conormal
coefficient below degree n-1 and its t derivatives up to a fixed p.
A fixed-power upper estimate

    ||f_R[v]||_L2 <= C R^(-N) L_(p,n)(R;v)

would contradict the sharp lower singular scale and flatness of L.
This is proof (7.3), explicitly UNPROVED. It is one sufficient
interval-observation route, not an asserted equivalence to every
pointwise transfer bound. Uniform whole-field doubling does not provide
this conversion. No estimate F_j/tau bounded, analytic wall extension,
smooth-unit quotient, negligible annular load, or missing nodal flux is
assumed.

The current route is worth continuing: **uncertain**. The complete-source
route now has a precise observation and a fully computed cost to compare,
so it is more concrete. The tested leading unweighted current projection
adds no independent determinant information and should not simply be
repeated. The next useful step is a genuinely global relation among the
same original sources which controls this response, or a different
global incompatibility retaining it. A stronger superpolynomial LOWER
transfer estimate or another finite jet does not address this gap.
Consult main's existing quotient/source work before opening an overlapping
energy derivation.

## Published evidence

- d90939f1b1a39010 — initial physical union/frequency/current plan and first
  concrete formula, saved within the first 30 minutes.
- 547d0d14e355d96e — retained v1 complete current and source-cost derivation.
- e47fc505de527928 — the entire v02 statement and carrying proof, including
  the uniform two-face doubling argument and exact open comparison.
- a48ab8ea9d5868ec — narrow failed-implication synthesis, with per-plan
  obstructions and next-test implications. It does not declare every
  continuation/current method or the endpoint branch refuted.

## Review, sources and preserved truth boundary

Accepted premises are e134fee5ad2d6fa8, 2c98210dc59fde04 and
352e15c5acb74e86 at their printed scopes. The accepted whole zero-arc
result 13151e527ea18cb0 supplies only the optional regular-C entrance
giving a nonzero leading Wronskian. Its acceptance does not cover the
round02 endpoint transfer or the new v02 object.

SOURCE_READINGS.md records exact primary versions and actual reading
ranges: Kenig--Zhao 2102.07281v1, including the entire Section 3 frequency
proof; Logunov--Malinnikova 1506.08041v3, including the relevant common-zero
definitions and carrying ratio proof. The full 78-page first paper and
all intervening proofs of the second were not read. Matlas returned
neighboring/unrelated results rather than exact target theorem matches;
the theorem locations come from the primary PDFs. External estimates
were tested for applicability, not used as black-box proof premises.
The withdrawn Liu paper is not used.

REVIEW_AND_FAILED_TESTS.md contains the author's sign, parity, domain,
constant and remainder audit. It is not an independent checker verdict.
No numerical computation was needed.

## Artifacts and unchanged inputs

All new files are under stages/20261014T075449Z/authors/B/round04/.
The whole object is statement + one LF + proof, with SHA256:

- statement: 3597634bcf41efa3feaef028061b3e9e9a86df6a6196bf31838d1ba8000f0737
- proof: cf9b5ddac6574af75eb90a80aba2f1cdf745c560fe72badd6bfceb144e4b10c9
- whole: 480573c79e3a9462f269af80a1ba5b687c74ad53c89d6fd0ee9d5ceed3285997

The frozen inputs were rehashed unchanged this round:

- round02 ENDPOINT_STATEMENT.md:
  653e402f29b86b31b081a89a811807f34e6b0bc66abab88b032bcf6b1ee03673
- round02 ENDPOINT_TRANSFER.md:
  56de4fb32362e4ff48cf5f54585148bde50eb1b5b9c21e50f8bc382e8766a16a
- round02 SOURCE_READINGS.md:
  0495ff4e2b4b8c29a05683e3b99c3cadc63a986340c03e31216fe48a6b221b35
- round03 ROUND_REPORT.md:
  c7d976c766f11012c46938865527298eda5121083a615a3083e75eec1ae6ba15

ROUND_INDEX.md and NEW_OUTPUTS.sha256 bind the completed round packet,
including this report's exact copy. No prior packet was overwritten.

## Control record and handoff

Zero new fact_submit calls; zero native fact writes; no helper or child,
private-worker-memory access, computation, new illumination, physical
counterpair, geometry/source change, material PDE continuation, Git,
account, backend/model or Goal action. No claim of general N/X/CB/SC
uniqueness is made. The checker slot was not used and no review outcome
is invented.

This is the required real round report. Main may read the whole candidate
and decide further review or a concrete new assignment. No automatic next
round or additional submission is initiated.

