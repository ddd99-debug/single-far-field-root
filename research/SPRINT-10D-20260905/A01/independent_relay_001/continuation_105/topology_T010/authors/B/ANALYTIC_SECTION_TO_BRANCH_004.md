# Actual analytic section to the finite-parameter zero-control branch

AUTHOR B dependency reconstruction and proof, 2026-10-03. This is a combined
AUTHOR CANDIDATE for the G1 mechanism, conditional on the carrying analytic
section established in A's author proof. It is not independent acceptance.
No simple root is asserted. The unresolved seed derivative analysis and its
failed unsigned curvature bound remain in COMPLETE_SEED_AND_DERIVATIVE.md
and SHARP_CHORD_COMPARISON_002.md without alteration.

## Exact source binding and role

The version of A/UNIFORM_COMPLEX_INVERSE_AND_ANALYTICITY_003.md read in full
has SHA256 af871155f205524144fa4371422e3fb912a847f66c5d2d18494771895f8cebbc.
Its definitions and recovery in A/PARAMETER_REGULARITY_PROOF_001.md, also
read in full, have SHA256
e151485d34feb42c08d112495df57aedd15c469f6f9d95e797b63a0e35fc67a2.
The earlier B/CONDITIONAL_ARC_FROM_PRIMARY_003.md has SHA256
9b8b8a118486461106ac37d684845ba1c5e2e2c8532458e56aa4f83f9775e5d9.
Later edits of those author proofs do not inherit this binding.

A/TECHNICAL_CLOSURE_004.md was subsequently read in full before B closed;
SHA256 9006d4b4119397a2acbb7ee68b4dd43c33cb8265c1b674bb2b250e3759005630.
It explicitly supplies both boundary-normal endpoint bounds, both low-row
normalizers, and holomorphic patching at complex centers. In normalized
Y_l0 coordinates the high n+3 to n shift has the additional fixed bounded
factor sqrt((2n+7)/(2n+1)); the exact identities below use the original
P_l coefficient convention, as does B's complete seed matrix. This fixed
basis conversion changes neither the small perturbation estimate nor the
arc. Its fixed-space overlap uniqueness retains both d_j and the Laurent
gauge, identifying the same selected section rather than only its zeros.

The primary public BM1988 text has SHA256
d0b3da02cf4fd502718cc696ef7b8e9af127a59716157a72b01671e6ad3de088;
its PDF has SHA256
86068c3ac3705b112ceae30e5bad401cc9bd02affa18eade7de4286231407c38.
Both remain in T010.refs/.public_local_only. The mathematical reading used
the complete relevant extracted statement, definitions and proof, not a
visual PDF audit. No private candidate was submitted to public search.

## 1. The precise analytic premise needed from A

Let I_u=[.08,.09], v=1/10, lambda=(u,chi), and theta=(t,u,chi).
All sources, controls, seed radii and operators are exactly those defined
in B's complete seed reconstruction and A's first proof: normalized k=1,
p=exp(i x3), g=(1-t)q0(lambda)+t p. The complex sources Q1,Q2 have REAL
coefficients c1,c2 on the real slice. The actual outgoing field is
w=P_A[-q|partial A], q=g+sum c_j Q_j, on the entire exterior of A.
The total field is not asserted to be outgoing.

The necessary premise is the following specific package, denoted AP.

* On a genuine open finite-dimensional neighborhood of
  {0} x I_u x S1, the SAME selected old section has real analytic
  (Phi,Q,c_sec), valued in E_Hinfty x R^3, where E_Hinfty retains twelve
  map derivatives and H_infty-log(1/Q) has a uniform positive margin.
  Equivalently, it has the actual holomorphic extension on the common
  complex domain proved in A003, rather than merely separately shrinking
  finite-step extensions.
* Its actual full equations hold on both complete walls, with the complete
  outgoing solver, all degrees, true normal/area factors and weighted
  constant mode. On the real slice c_sec is real and the two materials
  remain strictly nested, ball-like, and have connected full exteriors.
* At t=0 the exact state is (bw,qbar,0) for every lambda; hence the physical
  wall embeddings, modulus and true barycenter have the same seed value.
  The coefficient expansion is uniformly
  c_sec=t C_seed(u)e(chi)+O(t^2), with e=(cos chi,sin chi), where C_seed is
  the complete high-row inverse compatibility matrix, not the C104 core.
* On each fixed smaller permitted width, physical embeddings, actual
  radial charts, true barycenter, input sources and the full pulled-back
  outgoing field are analytic in theta in fixed strong norms. The field
  norms may be H1 on a fixed pulled-back truncated exterior, C^k on fixed
  separated fluid compacts, and full Cauchy norms on an enclosing sphere.
  No evaluation of a field in moving solid is needed.

This is more than C2. It is exactly the author theorem claimed in A003;
the C2 fallback alone does not prove AP. B uses A003 as an explicit
carrying proof dependency, not its title or a verdict. The unchanged old
premises include the directed seed inverse and full tail, corrected
conormal signatures only at r=0,4, complete physical propagation,
complete projected inverse, actual conformal reconstruction, and original
selected iteration. Editorial_scope.tex is now supplied and was read.

## 2. Reconstruction of A003's carrying implications

These checks identify what the combined proof relies on. They are an
author dependency reconstruction, not the two fresh nonauthor reviews.

### Full inverse, without loss-dependent smallness

Complexification reflects FIXED coefficients and uses the same moving
(Phi,Q,c,t,u,chi) in both slots. The plus transfer is outgoing; the minus
transfer is incoming. They are not two independent physical controls.
In particular zeta^+=u+iv and zeta^-=u-iv are holomorphic functions of the
same u; the moving Q is not conjugated in the minus slot.

For sigma=H-Re log(1/Q), multiplication by Q^N is an isometric bijection
from A_sigma^p to A_H^p: coefficientwise,

    exp(2H l)|Q^l f_l|^2=exp(2sigma l)|f_l|^2.

Thus for any bounded full multiplier B on A_H^p,

    ||Q^-N B Q^N||_(A_sigma^p)=||B||_(A_H^p).

This is a norm identity, not a claim that Re log Q is holomorphic.
For the actual high row l=n+3,

    F_(n+3)/D_n(Q,u)
      =Q^2 [qbar^(n+1)/D_n(u)] (Q^-N F)_(n+3).

The shift and Q^2 factor cannot be dropped. In the product

    Q^-N M_out E^+- M_in
      =(Q^-N M_out M_1^-1/2 Q^N)
         K^+- Q^1/2 M_Q^1/2 M_in,

the full deformed multiplier remainder is controlled by the norm identity;
only the exact spherical seed polynomial has finite bandwidth. The
complex radial derivative cancellation

    partial_Q log[Q^-l H_l^+-(b)/H_l^+-(bQ)]=1/Q+O(1/l)

is needed for the complete spherical diagonal comparison. It does not
replace the actual normal, multiplier, source-column and low-row bounds.
A003 U2-U10 together supply each of these pieces and telescope them to

    ||Ltilde(S)-Ltilde_seed(u)|| <= C eps,             (AP1)

with C independent of the loss delta and with all backward feedback.
The corrected old conormal estimate retains its differentiated input,
A_H^(r+1/4) -> A_H^(r-3/4), r=0,4. No arbitrary-r statement is needed.
Uniform complex seed inversion and M C eps<1/2 then give inverse norm
at most 2M. AP1, including the full complex Green and normal estimates,
is the carrying analytic estimate that independent reconstruction must
check. A bound C delta^-1 eps would not suffice for the common-domain
induction.

### Weighted constant, with the same complex geometry

The exact paired projection solves R V=0 and P_ge1 S V=0, so the updated
traces before their quadratic remainders have the SAME scalar defect:

    F_new^+=zeta^+ c_*+R^+, F_new^-=zeta^- c_*+R^-.

The two total fields solve the same symmetric bilinear pulled-back PDE.
Green's identity and BOTH zero inner traces give the exact outer identity

    c_* int_B(zeta^- b_new^+-zeta^+ b_new^-)dS
      =-int_B(R^- b_new^+-R^+ b_new^-)dS.

At the seed b^+-=alpha+beta zeta^+- P3, so the integrand on the left is
-2iv alpha, and the integral is -8pi i b^2 v alpha, nonzero. The true
area and normal estimates keep its modulus bounded below in the same
complex neighborhood. This proves the missing constant estimate from
the quadratic remainder. Neither real positivity nor a conjugated moving
geometry was used. This algebra is consistent with the complete seed
constant-row redundancy; it also recovers the deformed weighted constant.

### Why the common domain really differs from shrinking disks

Let delta_n=delta0 2^(-n-1), H_n=H0-8 sum_(j<n)delta_j. AP1 and the paired
flux give, on every complex iterate in the fixed neighborhood,

    e_(n+1)<=C delta_n^-40 e_n^2,
    ||Delta Phi_n||_(12,H_(n+1))<=C delta_n^-15 e_n,
    |Delta Q_n|+|Delta c_n|<=C e_n.

Taking A>=C delta0^-40 2^80 verifies directly the majorant

    e_n<=A^-1 2^-40n eta^(2^n), eta=A sup e0<1/2.

Indeed substitution in the quadratic recurrence gives precisely the
next right side. Since e0<=C tau on the FIXED |t|<tau complex domain,
one reduction of tau makes all sums small and makes
e_n<=c delta_n^16 for every n: the ratio is bounded by a constant times
2^-24n eta^(2^n). The Q disk, source compact and positive sigma margin
therefore persist simultaneously for all parameters in that one domain.
Local holomorphic correction maps agree by uniqueness of the COMPLETE
inverse and Laurent reconstruction; they need not have uniform local
state Cauchy radii. Their uniform summable limit in E_Hinfty is
holomorphic by passing Banach Cauchy integrals through the series.
This establishes AP if all the carrying estimates in A003 are upheld.

Recovery is also part of AP, rather than an unspoken appeal to forward
smoothness. The M,J,Z embeddings are analytic with removable axis
quotients on smaller widths; the radial chart is obtained by a uniformly
invertible local analytic coordinate map. The real center is the actual
moment/volume quotient

    V_A=(1/3)int R_A^3 dOmega,
    z=(1/(4V_A))int omega3 R_A^4 dOmega.

Its denominator stays positive. The same full holomorphic variational
inverse on a fixed pullback gives the outgoing field. Differentiating
the boundary datum includes its composition with the moving embedding.
These observations reconstruct the analytic strengthening of A001
Lemma5; they do not require the discarded arbitrary-order conormal bound.

## 3. The imported primary theorem and its applicability

paper_id=doi:10.1007/BF02699126; Edward Bierstone and Pierre D. Milman,
Semianalytic and subanalytic sets, Publ. Math. IHES 67 (1988), 5-42.
theorem_id=Theorem0.2; arXiv id: not applicable. Theorem0.2 is
RECTILINEARIZATION, not literally a theorem named curve selection.

Its complete used statement: if M is a real analytic manifold of pure
dimension m and X is a subanalytic subset of M, then for each compact
K subset M there are finitely many real analytic maps phi_i:R^m->M and
compact L_i subset R^m such that union_i phi_i(L_i) is a neighborhood
of K in M and each phi_i^-1(X) is a union of quadrants.

Definition2.1: semianalytic means locally a finite Boolean combination
of strict analytic inequalities, equivalently a finite union of sets
specified by finitely many analytic equalities and strict inequalities.
Definition3.1: subanalytic means locally a projection of a relatively
compact semianalytic subset in a product with a real analytic manifold.
Definition5.4: a quadrant is specified by a partition of coordinate
indices into zero, strictly positive and strictly negative coordinates.
The finite family includes lower-dimensional quadrants.

The complete primary proof on printed pp.32-33 and the supporting
definitions/proofs were read, as recorded in B003. Its mechanism is
finite differences of closed subanalytic sets, their subanalytic distance
functions, uniformization of the graphs to make those functions analytic,
and normal crossings after a proper analytic modification. Compactness
gives finitely many charts; the coordinate diffeomorphism
x -> epsilon x/sqrt(1+x^2) makes each chart an R^m map without changing
coordinate signs. The compact lift sets persist. It is those compact
lifts and quadrants, not an unstated infinite-dimensional theorem, which
are used in the proof below. The relevant extra assumption is AP's real
analyticity in exactly three finite coordinates. C1 d from a C2 section
does not make this zero set semianalytic by these definitions.

## 4. The actual normalized zero set and complete arc proof

By AP, c_sec(0,lambda)=0 identically. Its convergent local power series
has zero t^0 coefficient. Division by t therefore defines the ACTUAL
analytic map

    d(t,lambda)=c_sec(t,lambda)/t,
    d(0,lambda)=C_seed(u)e(chi).

There is no new control and no change to its positive-t zero set.
The old local section provides exact zeros for every sufficiently small
positive t. Choose such t_n down to zero and their lambda_n in the
compact I_u x S1. A subsequence has limit lambda*. The uniform expansion
gives C_seed(u*)e(chi*)=0. The old endpoint determinants, positive at
.08 and negative at .09 with strict rational enclosures, are nonzero,
so u* lies in the OPEN interval. A local real phase chart at chi* gives
an accumulation point theta* in an open three-dimensional real manifold M.
Shrink M within AP's domain and the old small-input section.

The exact set Z={theta in M:d1(theta)=d2(theta)=0,t>0} is semianalytic
and locally subanalytic by the definitions just stated. Apply BM0.2 to
X=Z and K={theta*}. For all large n choose a compact lift y_n in some L_i
with phi_i(y_n)=theta_n. Pass to a subsequence with one i, then by
compactness to y_n->y0 in L_i. Continuity gives phi_i(y0)=theta*.
There are finitely many quadrants; a further subsequence belongs to one
Q in phi_i^-1(Z), with y0 in its closure. Choose one of its points y1.
Set

    gamma(s)=phi_i(y0+s(y1-y0)).

For s near zero this map is analytic. For 0<s<=1 each zero coordinate
remains zero and each sign coordinate has its required strict sign,
because y0 has the weak sign and y1 has the strict sign. Thus the segment
lies in Q and gamma(s) lies in Z. The lift y0 need not be the origin.

Write gamma(s)=(t(s),u(s),chi(s)). Since t(0)=0 and t(s)>0 for small
positive s, its analytic series has a finite first nonzero term

    t(s)=s^m a(s), m>=1, a(0)=a_m>0.

Then t'(s)>0 after shrinking the arc. Its inverse parametrizes ALL
0<t<tau1=t(s1), not merely a discrete subsequence. The coefficients
c_sec vanish exactly there. Nothing proves m=1 or an actual simple
zero of det C_seed. The graph lambda(t) can be ramified at zero and is
only asserted continuous there, analytic for positive t.

## 5. Actual recovery, geometry and source budgets

Let Gamma(theta) collect both physical embeddings, Q and the true center
z in one fixed strong Banach space controlling C3 embeddings, with a
fixed smaller positive angular width. Its seed value is independent of
lambda. AP therefore gives analytic divisibility in that SAME norm:

    Gamma(theta)-Gamma_seed=t Xi(theta).

Set Psi(s)=Xi(gamma(s)). For positive s,

    Gamma_t=Psi(s)+(t/t')Psi'(s).

Choose s1 so a_m/2<=a(s)<=3a_m/2 and |s a'(s)|<=m a_m/4.
Then t'>=m a_m s^(m-1)/4 and 0<=t/t'<=6s/m. The derivative extends
continuously to t=0 with value Psi(0), also the value obtained directly
from (Gamma-Gamma_seed)/t. If Psi is bounded by M on an arc disk of
radius R and s1<=R/2, Cauchy's formula gives

    ||Gamma_t||<=7M,
    ||Gamma(t1)-Gamma(t0)||<=7M(t1-t0), 0<=t0<t1<=tau1.       (B1)

The disk here is the disk of the actual analytic composition after AP
has been proved, not a postulated disk for the old iteration. Physical
normal speeds h_i=partial_t X_i dot nu_i use actual normals and area.
Their fixed C2 and L2 norms are bounded by C_geom 7M. Centering subtracts
z_t(e3 dot nu_i) from each normal speed. Since z is included in Gamma,
these centered speeds are also bounded with explicit fixed norm constants.

Let Y(theta) instead denote lambda, the full incident in X_L, the two
source modes, or the full recovered outgoing field in any of AP's fixed
field norms. Its seed can depend on lambda, so the geometry divisibility
cannot be reused. Analytic composition gives a finite L_Y with

    int_0^tau1 ||Y_t|| dt = int_0^s1 ||(Y o gamma)'(s)|| ds
                          <=L_Y s1.                       (B2)

The improper integral is finite. A permissible pointwise upper bound
has order t^(1/m-1); bounded speed at zero is not claimed for Y.
For the full outgoing field this includes its actual complete exterior
Cauchy data. A finite harmonic surrogate is never substituted.

Choose one fixed smaller angular width below H_infty and below all
available H-log(1/Q) margins. There is then zero further width spending
along this arc in that fixed norm. If epsilon_geom is a radius in the
old embedding neighborhood preserving positive radii, strict gap,
positive volume, injectivity and the central source-interior margin,
shrink tau1 so M tau1<epsilon_geom (with norm conversion constants).
This makes every wall a positive radial graph, hence gives an explicit
radial isotopy to a ball. Each material is ball-like, nested and has
connected full exterior. The minimum gap is at least its seed gap minus
the sum of actual sup displacements, and remains positive. The same
O(t) bounds retain the singular-source/center margin, if such a source
representation is used; the stipulated q0 and Q_j themselves are entire.

At every parameter on the arc the full identity is

    (1-t)q0(lambda(t))+t exp(i x3)+w(t)=0

on BOTH complete walls. It follows from the same actual section with
c_sec=0, including the weighted constant, all high rows, and all outgoing
modes. The synchronized recentering is

    q_z(y)=exp(-iz)q(y+z e3), w_z(y)=exp(-iz)w(y+z e3).

It leaves exp(i y3) exactly invariant and includes the source derivative
z_t(partial_3-i)q. The two walls are translated together. Restoring
x=O y/k with Oe3=d recovers the original fixed k,d and its coefficient-one
plane direction; the actual affine input still has coefficient t<1.

For completeness, the arc does change physical geometry. Were its two
walls the seed spheres at some t>0, uniqueness of the full inner exterior
Dirichlet solution would give the outer mismatch t f, since every
q0(lambda) has zero seed mismatch. But

    f1=3i[j1(b)-E1 j1(a)],
    j1(b)-E1 j1(a)=i phi1(b)/H1(a),
    phi1(b)=(b-a)/(a^2 b^2)>0,

so that mismatch cannot vanish. Therefore the embedding family is not
identically the seed geometry. Nor can its physical geometry be constant
on every sufficiently small positive interval, since its continuous
limit is the seed. Selecting two positive parameters with different
physical walls gives a real nonlinear change subject to (B1)-(B2).
This is still wholly inside the old SECTION and is not a new protected
region or a G2 conclusion.

## Main author candidate: exact branch consequence

Under the unchanged complete C095 local-section premises and the AP
analytic-section conclusion of the hash-bound A003 proof, there exist
lambda* in (.08,.09) x S1, an integer m>=1, and a real analytic arc
gamma(s) through (0,lambda*) with t(s)=a_m s^m+O(s^(m+1)), a_m>0,
such that for every sufficiently small positive t the inverse arc gives
an ACTUAL zero-control state of that same selected section. All real
control coefficients are zero, both complete physical walls are zero
walls of the full total field, and only its scattered part is outgoing
on the full inner exterior. Both ball-like materials remain strictly
nested with connected exteriors and fixed positive analytic margin.
The physical walls and true center are C1 at t=0 and have the bounded
local budget (B1); parameters, sources and full field data have (B2).
No simple seed root or unramified parameter graph is asserted.

Proof: sections1-2 specify the exact carrying analytic dependency;
sections3-4 prove applicability and construct the finite-parameter arc;
section5 recovers the entire state and proves the budgets, geometry and
source bookkeeping. No other root or regularity premise is used.

## Evidence limit and first open arrow

This supplies B's full branch consequence for the combined author G1
candidate. Independent acceptance of that candidate remains open. The
first carrying arrow for that acceptance is the hash-bound A003 complete
uniform complex operator/flux/common-domain proof -> the actual analytic
section AP. B reconstructed its terms above but is not a fresh nonauthor
and has not called a review or verification service.

The actual simple-root question remains separately unresolved; its
precise signed certificate inequality is preserved in B002. It is not
needed for the ramified arc. No new state region, t=1/2, t=1, G2/G3 or
original-plane CB/SC conclusion follows. The combined candidate's scope
is G1 with NO_NEW_TERMINAL_BRIDGE if its carrying proof survives the
required independent reconstruction. B alone does not promote it.

Reproduction is mathematical: reconstruct AP1 using every factor and
both slots, check the nonzero weighted paired flux coefficient and the
common-domain induction, then apply the fully stated primary BM theorem
via the compact-lift segment proof and the actual analytic divisibility.
No new scan, large certificate, replay, numerical root or service call
is part of this proof.
