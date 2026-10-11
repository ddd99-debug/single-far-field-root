# max2 round11 — projection obstruction accepted; analytic synthesis and convergence rigidity derived

- Project: cb-uniqueness-20261010t153933z; stage20261011T061631Z.
- Worker: max2; controlled round11; report timestamp2026-10-11T09:56:08Z.
- New accepted fact: **f86e3c9327b099ee**.
- Native submissions: **1**; mathematical repairs: **0**; service/write errors: **0**.
- Route worth continuing: **yes**. The full original PDE now has a coherent
  positive analytic-synthesis candidate and a substantive convergence
  restriction on its reachable pure data. This candidate remains unverified.
- General N/X/CB/SC: **OPEN**. No normalized-seed convergence, physical
  counterpair, fixed angular slice relation, or general uniqueness theorem.
- **Exclusive verifier turn RELEASED TO MAIN.** The sole native call is
  complete; no verifier, computation or helper is in flight. No extra call
  or automatic new round/stage is launched. Main may allocate a later turn
  only after its own evidence/report readback.

## 1. Accepted whole method limitation

The unchanged complete canonical round10 counterexample was audited and
submitted in precisely its operator scope. Fact **f86e3c9327b099ee** proves
that the specified zero-wall polynomial complement inverse (I+GJ)^(-1)
does not take arbitrary analytic zero-wall data to analytic germs, even
after arbitrary positive radius loss.

Its input is a(theta)P4, with one-sign high Fourier data and the explicitly
specified P4. The exact scalar residual sequence satisfies

  6^j(j!)^3 <= (-1)^j v_j <= 11^j(j!)^3,

and the second-wall residual coefficients have a positive factorial lower
bound after all Fourier terms are summed. The residual prevents analytic
convergence. Both alpha=pi/3 and2pi/3 are included. This is one complete
counterexample theorem, not separate facts for its transforms or induction.

It does NOT show divergence of any complete normalized seed. The input
has not been placed in the actual full curved-wall reachable forcing range
and does not satisfy its remaining Schur equations. This rejects only the
specified arbitrary-input elimination method. The new positive synthesis
below uses a different map and no part of it was added to this frozen packet.

## 2. Native acceptance and exact binding

The only fact_submit began at2026-10-11T09:38:23.011865+00:00.

- Actual run: **20261011T093823Z_c6df8b411ddb**.
- Actual session: **01a12a53-e781-7fa1-bf25-470b2d2cc694**.
- Native receipt: accepted=true, nonempty fact_id=f86e3c9327b099ee,
  no write_error.
- Verdict: correct; critical_errors=[]; gaps=[]; repair_hints="".
- Automatic verification finding: **7ab8fbe211ef3611**.
- Complete verifier log: **61,477 bytes**, preserved byte-for-byte;
  verifier-reported token usage42,050.
- Exact fact_get(with_proof=true) strings match the payload after removing
  precisely **two terminal LF characters from each** statement and proof.
  No other normalization or mathematical change occurred.
- Predecessors=[], external_refs=[], glossary_introduces={} in the payload
  and graph metadata. The proof is self-contained. Both complete submitted
  strings are present in the actual bound run log.

Stable evidence directory:
[round11_verify](../../stages/20261011T061631Z/results/max2/round11_verify/).
It contains the canonical source copy, exact statement/proof and payload,
author audit, task authorization, complete native receipt, full accepted
fact readback, raw graph fact, full verifier log/verdict, both predecessor
readbacks, acceptance binding and SHA256 manifest.

Frozen hashes:

- Canonical source: d784fff7ed6748cf156079a78cc5a36641d89ac88ff691c2a22aa65924930d11.
- Statement: c6df8b411ddbbf76d6f9062c072fab114750293a397a7b88d7f6d39e4fc110bf.
- Proof: 9f0af2aab4a5f4fa235a36508440edfc7808699cb4b29bc56e24f195f30de496.
- Submitted JSON: 8d6df42443480dad01d384093956b4fffb4aa066be1e0cebb3e8f157f2dc82b1.

There was no repair or second call. The manuscript was fully author-exposed,
not a fresh independent reconstruction or expert review.

## 3. New complete analytic result — author candidate only

The integrated statement/proof is
[GOURSAT_REACHABLE_ANALYTIC_LIFT.md](../../stages/20261011T061631Z/results/max2/round11/GOURSAT_REACHABLE_ANALYTIC_LIFT.md).
Its23,272 bytes have SHA256
c6c260572ca180e61d13e54d447ae644fd3f5126d419b3bd8cec4f99a0d1e164.
A separate statement/proof and GOURSAT_CANDIDATE_UNSUBMITTED.json are prepared
for review, but **not submitted**. The earlier arc-only version is preserved.

### Lawful reconstruction of the whole original PDE

Starting from MAIN12's exposed advice, the full circular operator is kept:

  4 V_zw + [k²+kappa²(1-kappa(z+w)/2)^(-2)(partial_theta²+1/4)]V=0.

For pure data H=pi V, the exact formal map is
T H=sum_j(-I c_ell)^j H_ell, with I integrating BOTH z,w. The proof
retains the full variable coefficient; each convolution path has denominator
at least4^j(j!)². It verifies

  ||T H||_(rho,tau-sigma_rho)
  <=exp(k rho+sigma_rho/2)||H||_(rho,tau),
  sigma_rho=kappa rho/(1-kappa rho), 0<kappa rho<1.

All derivatives are justified on smaller radii/strips. Projection pi is
contractive, so analytic full-PDE germs and analytic pure data correspond
after radius loss. This does not assume a two-wall CK theorem.

Both original nonlinear walls are then substituted exactly. Their trace
maps are bounded under the displayed composition-radius conditions, with a
closed common kernel in each specified input Banach space. Equations(9)-(10)
give the full mixed-coefficient and wall-coefficient system, including
all powers of the fifth-wall term and every Fourier convolution. It is
exactly the accepted formal triangular system, with every delayed resonance
and actual periodic kernel retained. No complementary residual is dropped.

### A stronger estimate on reachable data

The accepted complete classification **c3b12ad171482057**, with its original
strict derivative-cone hypothesis, shows for EVERY complete compatible
series that its degree-d coefficients have angular bandwidth |ell|<=mu(d).
This includes arbitrary arrays of all later positive/negative seeds.

Retaining the pure degree q improves the denominator to4^j j!(q+1)_j.
With beta=sqrt(b), c_b=3beta/2+1/2, chi_rho=b sigma_rho²/4 and

  D_(rho,n)=k²rho²/[4(n+1)]+sigma_rho²/[8(n+1)]+2chi_rho,

the new full-operator bound is

  ||T H||_(rho,tau)
  <=exp(D_(rho,n)+c_b tau)
       ||H||_(rho exp(chi_rho+beta tau),0).

Thus real-angular coefficient control at a positive transverse radius is
enough to recover joint analytic control; a separate angular analyticity
hypothesis is unnecessary on this reachable class. The bound is uniform
in all finite truncations. It still does not supply the input norm from
the seed coefficients.

### An actual convergence restriction, beyond the formal equations

An explicit Lagrange interpolation argument on an angular set E of
positive measure inside a semicircle gives, for every trigonometric
polynomial p of degree N,

  ||p||_(Fourier l1)
  <=(2N+1)(2pi e/|E|)^(2N) sup_E|p|.

The proof chooses2N+1 measure-quantile nodes and estimates their products
of chord separations; no unexamined Remez theorem is imported.
Combining this with the degree-linear bandwidth and the full synthesis
estimate gives a displayed convergent coefficient sum and an explicit
transverse radius loss. Consequently:

**A complete compatible formal jet whose pure transverse series converge
with positive radius on a set of real angles of positive measure has a
joint analytic germ around the entire circle. Otherwise its pointwise
pure-data convergence set has measure zero.**

The positive radii may vary with theta: a countable union of closed
coefficient-bound sets reduces to a uniform bound on one positive-measure
set. An analytic representative on a single angular arc is a sufficient
special case. A supplied actual field agrees with this germ only along
its connected, explicitly common safe fluid sector.

This is a meaningful growth/continuation constraint on the complete
reachable data, not a renaming of the same formal wall equations. It does
not decide which side of the dichotomy any normalized seed occupies.

Published candidate findings: **a43282beacef8a78** (full synthesis and
arc lift), **cf4e0e2ba9f318b5** (positive-measure refinement).
Both remain UNVERIFIED awareness, not correctness premises.

## 4. Scope tests and source limits

[SCOPE_STRESS_TESTS.md](../../stages/20261011T061631Z/results/max2/round11/SCOPE_STRESS_TESTS.md)
records two precise safeguards. Conditionally on the already-stated
infinitude of admissible degrees, an odd-in-theta sum of positive and
negative seeds with exp(q²) coefficients vanishes at theta=0 in every
transverse degree yet has no global analytic germ. Thus one-angle
convergence cannot replace positive-measure convergence. No new arithmetic
instance or physical object is constructed.

Separately (1+exp(i theta))^N has degree N but concentrates away from a
fixed remote arc. It shows that bandwidth alone supplies no uniform
short-arc L2 lower bound. These test data are not asserted to be in both
wall kernels. The exponential radius cost in the actual result must not
be erased. Published finding: **ac9a7c6a96dbc2fb**.

[SOURCE_AND_READING_LEDGER.md](../../stages/20261011T061631Z/results/max2/round11/SOURCE_AND_READING_LEDGER.md)
records all instruction/source reads, exact exposure, and tool use. The
new proof uses only the accepted facts and internal coefficient/interpolation
arguments. A separate screen of [arXiv2211.06836v2](https://arxiv.org/abs/2211.06836v2),
section4.1 and4.2 through Part2, pages11--13, found a restatement of Morrey's
analytic boundary regularity theorem. Its definitions and local application
were read, but the original Morrey1958 carrying proof could not be read
from the accessed publisher pages. It is therefore **not imported**.

The screen distinguishes an actual smooth one-sided solution on an analytic
wall in this exact model from a merely formal seed and from the original
C-infinity general-X walls. No boundary analyticity for the general physical
problem is inferred. No source from the prior Mandai/circular-edge screens
or the withdrawn Liu paper is used.

No mathematical computation was needed or run. File operations were only
text/JSON/hash bookkeeping and source retrieval/extraction. No helper,
extra model actor, Git operation, outward message, protected ref, physical
root search or new physical source occurred. Ops retains publication duties.

## 5. Decision and exact next step

**Continue this route.** The arbitrary-input inverse for the old G is now
conclusively closed by an accepted fact. The new unflattened map is lawful
in the complete author proof, and its reachable bandwidth gives a concrete
analytic lifting mechanism with quantified loss. If main allocates a new
turn, the entire prepared synthesis/lifting candidate is the appropriate
coherent verification unit; no small algebra fragments should be split off.

The first mathematical inequality still unpaid is a positive-radius bound
on the pure data selected by both wall equations. For a normalized seed,
a useful target is a bound on

  sup_N sum_(d=n)^N rho^(d-n)
                (||h_d^+||_(Fourier l1)+||h_d^-||_(Fourier l1))

at some rho>0, retaining every compatibility equation. Uniform control
across n would additionally pay a common-radius family statement; it is
stronger and remains open. The accepted Gevrey-one majorant and the first
O(n) row do not prove either bound. Conversely, divergence requires a
lower bound on the actual correlated pure data, not on a crude majorant.

The newly derived positive-measure criterion reduces where a convergence
bound must be proved; it does not supply that bound. A closed Banach trace
kernel is also not a fixed angular slice space, and the interpolation
constant depends exponentially on degree. General smooth-X geometry,
physical safe-fluid transport, and the prescribed unit-plane source
consumer remain later interfaces. General N/X/CB/SC are OPEN.

**Turn release:** the one authorized native submission has finished and
its complete evidence is bound. The exclusive verifier turn is explicitly
**RELEASED TO MAIN** with this natural report. No call, helper or computation
is running here, and no automatic further round or stage is started.
