# All-order actual-source tests for smooth lifting at degenerate outer zeros

Status: OPERATOR DERIVATION, UNVERIFIED. This is exposed synthesis after reading
MAIN_09 and the actual source passages below. It is neither a native fact nor a
fresh independent reconstruction. Same project, same original absolute stop.

Dependency tags:
- CONDITIONAL_ON_ACTUAL_STRICT_N_ANALYTIC_OUTER_TRACE (historical C055(B),
  original proof sections 2--6 inspected, not a new native fact).
- CONDITIONAL_ON_EXTERNAL_THEOREM_MALGRANGE_VI_1_1_PRIME.
- CONDITIONAL_ON_COMPLETE_INNER_GREEN_TRACE (the actual cross-wall formula,
  currently included in the N round7 native submission; that submission is
  not yet accepted at this note's creation).
No generic-position, simple-zero, shell-multiplicity, or missing-source premise.

## 1. The actual map, with every source retained

Let Gamma be the complete outer wall of the hypothetical original strict-N
pair. Put r=a+i b=partial_nu+ U, q=partial_nu- U, and

  w_h(x)=Vh(x)=-integral_Gamma- h(y) q(y) P(x,y) dS_y,

where P(x,y)=partial_nu_y G(x,y) is the full outgoing inner-Dirichlet Green
kernel and h is real smooth. We seek a REAL smooth g with w_h+r g=0.
The separated walls make P and all its x derivatives smooth on their product.
The full outer neighborhood makes w_h analytic there and, after C055(B),
in analytic outer-wall charts. The inner source has not been replaced by an
arbitrary outer function.

The precise analytic input for this note is that r is real analytic and
a=Re r has a nonzero germ at every point. In this physical setting the latter
follows as in MAIN_09: vanishing on an outer-wall open patch would give zero
Cauchy data for Re U, hence Re U=0 in the connected inner exterior, contrary
to cos(k d.x)+O(1/|x|) on an unbounded sequence with cosine one. Equivalently
one may use a locally fixed real phase component with nonzero germ.
No nonvanishing-gradient assumption is used.

## 2. A finite real matrix for each jet order

Fix an analytic chart centered at p in Gamma. Let J_p^N denote the Taylor
polynomial of total degree at most N, including factorial denominators, and
let R_N be the real polynomial algebra modulo monomials of degree N+1.
Define the REAL linear finite-dimensional map

  M_(p,N): R_N -> R_N+i R_N,
  M_(p,N)(c)=(J_p^N r)c mod degree>N.                    (1)

Let Q_(p,N) be the quotient map onto the real cokernel of M_(p,N). The
following exact criterion holds:

  w_h lies in r C-infinity(Gamma;R)
  iff Q_(p,N) J_p^N w_h=0 for EVERY p and EVERY N>=0.    (2)

This includes singular real factors, arbitrary analytic degeneracies and
intersections of zero strata. It is an all-orders condition, not a claim
that a uniformly bounded finite list suffices. Changing analytic coordinates
conjugates the jet multiplication maps and does not change the condition.

### Proof of the only nontrivial implication

Fix p and let e be the order of the nonzero real analytic germ a. A solution
of (1) through order e+j uniquely determines its real quotient coefficients
through degree j from the real part: multiplication by the nonzero leading
homogeneous polynomial a_e is injective on homogeneous real polynomials.
The coefficient of degree e+j determines the next quotient term after the
lower terms have been fixed. Any solution at a larger truncation has the
same already determined terms. Existence at EVERY truncation therefore
constructs one compatible real formal power series c_p with

  T_p w_h=(T_p r)c_p.                                  (3)

This argument pays compatibility of the truncations; it does not choose
independent incompatible finite jets. In particular Re w_h is formally
divisible by a at every point of the chart.

The stated Malgrange theorem now gives a REAL smooth c on the chart with
Re w_h=a c. The order-zero condition in (2), at every point, gives the
pointwise phase identity a Im w_h=b Re w_h. Consequently
a(Im w_h-b c)=0. A nonzero analytic germ cannot vanish on an open set, so
a is nonzero on a dense set; continuity gives Im w_h=b c everywhere.
Thus w_h=r c. Local quotients agree on chart overlaps because r is nonzero
on a dense set, and glue to a unique global real smooth c. Set g=-c.

The converse in (2) is the Taylor product rule. This completes the proof,
conditional exactly on the printed analytic-input and Malgrange theorem.

If A h=Im(conjugate(r)w_h)=0 is already known, it suffices to test (2) only
at Z={r=0}: outside Z the real smooth quotient is
Re(conjugate(r)w_h)/|r|^2. Therefore this system locates the genuinely unpaid
conditions at the actual degenerate zeros. A previously proved transverse
zero lemma may make them automatic on rank-two strata; it is not needed
to establish (2).

## 3. The conditions are explicit full-inner-source moments

Choose any real linear functional ell on R_N+i R_N annihilating the image
of M_(p,N), and define the smooth REAL kernel on the complete inner wall by

  K_(p,N,ell)(y)
    =ell( J_(p,x)^N [ q(y) P(x,y) ] ).                  (4)

Real linearity is essential: q is inside ell and is not illegally pulled
out as a complex scalar. Differentiation under the separated-wall integral
and the fact h is real give exactly

  ell(J_p^N w_h)
      =-integral_Gamma- h(y) K_(p,N,ell)(y) dS_y.        (5)

Equations (2) and (5) show that smooth lifting is equivalent to the
vanishing of ALL these concrete source moments. Given A h=0, only points
in Z need be tested. Finite-jet left nullspaces in (1), not ad hoc selected
Taylor components, generate the complete necessary linear equations.

This supplies a general version of the earlier monomial-stratum jet tests.
It DOES NOT show that phase-compatible actual h satisfy those equations.
The first unpaid local implication is now the precise assertion

  ker A subset intersection_(p in Z,N,ell) ker
       [ h -> integral_Gamma- h K_(p,N,ell) ].           (6)

The old phase condition, even with all of its derivatives, has not been
proved to imply (6). This note does not mistake restating (6) for proving it.

## 4. Closed lifting domain and the limited compactness consequence

For completeness the topological step can be proved without claiming
surjectivity of any compact boundary control operator. If c_j r converges
smoothly to w, its N-jet at each p belongs to the limit of the finite
dimensional image of M_(p,N); that image is closed. Criterion (2) makes
w=r c with c real smooth. Hence M_r=r C-infinity(Gamma;R) is a closed real
Frechet subspace. Multiplication by r is continuous and injective, so the
Frechet open mapping theorem gives a continuous inverse on M_r. This last
standard theorem is explicitly an additional functional-analytic dependency.

The separated kernel extends V continuously from real L2(Gamma-) into
C-infinity(Gamma;C): every finite x-derivative seminorm is bounded by
Cauchy--Schwarz in y. Accordingly

  H_smooth_lift^(2)={h in L2_R(Gamma-): Vh in M_r}        (7)

is a CLOSED real Hilbert subspace. The unique smooth quotient
h -> -r^(-1)Vh on this subspace is continuous into C-infinity. For every
m there is a fixed-geometry constant C_m such that

  ||g_h||_(C^m(Gamma)) <= C_m ||h||_(L2(Gamma-)).        (8)

Indeed continuity of the inverse uses finitely many smooth seminorms of
Vh, each controlled by its separated kernel. No uniform derivative count
or constant across obstacle pairs is asserted. Bounded sets of (7) map
to bounded C^1 sets of g_h, hence to relatively compact L2 sets on the
compact wall (finite-chart Arzela--Ascoli suffices).

This is a compact lifting map on its ALREADY COMPATIBLE domain. It is not
a right inverse on all outer data, not Fredholmness of B, and not a claim
that the entire L2 matching kernel has smooth outer multipliers. A merely
L2 quotient may be nonsmooth at an analytic zero and is not included in
(7) merely because B(h,g)=0 in L2. No physical deformations are assigned
to general L2 speeds; this is only the kernel's continuous extension.

## 5. Actual reading and remaining original-pair question

Original historical source actually read in this operator check:
single-far-field-root@35219379611d7b9d278a77239e939e99072511fc/
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_055/
phase045/native_phase_045/S.md (complete) and P.md sections 1--6.
Those sections include the monic-root contour construction, one-dimensional
branch proof, Baire/Chebyshev convergence proof, and strict-N application.
Sections 7 onward were not newly re-read for this inference. The historical
acceptance/scope ledger is the loaded continuation packet's history/C001_C064.md;
no C055 native fact_id is invented.

Additional primary source inspected:
B. Malgrange, Ideals of Differentiable Functions, TIFR Studies 3 (1966),
Chapter VI Theorems 1.1 and 1.1-prime, printed marginal p82 / PDF foot p86,
and the immediately following reduction to Theorem 1.2.
Theorem 1.1-prime is the all-points analytic-ideal/smooth-division theorem.
Its full proof is NOT independently re-proved or newly read here.
The local text extraction renders the prime as an extra 1 and has the
same phi/psi display typo recorded by main. The quantifier is every point,
not one Taylor expansion at one selected zero.
Primary URL:
https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf
Local original: literature/analytic_outer_wall/Malgrange_1966.pdf.

MAIN_09 was read before this derivation, so closedness is credited to that
main note; the added calculation is the compatible finite-jet cokernel
system and its exact full-inner-source kernels (4)--(5), plus the limited
L2-domain consequence (7)--(8). These remain unverified operator work.

Even a proof of (6) would only give a local lifting statement. The separate
global task is to derive an additional necessary restriction on the
hypothetical original pair itself and combine it with the prescribed
incident wave and full radiation condition. Neither the zero detector
expectation (already retired) nor fixed-data derivative injectivity gives
that exclusion. General N/X/CB/SC are unchanged and OPEN.
