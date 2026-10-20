# P_002: simultaneous incoming coefficients and an explicit full-source defect

Terminal verdict: **CHECKPOINT**. RH_MODE=RETHLAS_ONLY. Author P, CB2D-R015.
Requested gpt-6-astra/ultra; backend weights UNKNOWN. The hard end remains
2026-10-21T01:14:23Z. This stage does not end the round.

P_001 is preserved. This continuation uses the supplied R_001 author draft,
read completely, including its carrying sections 5--8. No current C draft
has been received or read. The results below are new author derivations,
not independent acceptance of R or a whole-problem verification.

## 1. Original object, actual scope, and outcome

Fix the original k>0, d in S1, and p(x)=exp(ik d.x), with coefficient ONE.
Both materials, when used, are arbitrary legal C-infinity Jordan interiors.
All their walls, both real phases, actual normal sources, all resonant
eigenfunctions, and hidden common fluid remain. The normalization is

    s(r theta)=exp(i pi/4) exp(ikr) F(theta)/sqrt(8 pi k r)+O(r^(-3/2)),
    Phi(x,y)=(i/4)H_0^(1)(k|x-y|),   (Delta+k^2)Phi=-delta_y.

The first calculation applies to EVERY original actual field, and hence
to either member of any hypothetical equal-data pair. Its result is

    lim_N [Gram_N(in Re U,in Im U)-diag(e_N,o_N)/4]
       = (1/16) [ -Im F(-d)   Re F(-d)
                    Re F(-d)   Im F(-d) ].                 (1.1)

Here e_N,o_N count the even/odd integers in [-N,N]; neither incoming
column is assumed square summable. Section 3 proves the exact finite-N
identity, including its optical remainder and all cross terms. The
limiting matrix has eigenvalues +/-|F(-d)|/16. It cannot supply the hoped
for positive finite part. This is a concrete failed sign mechanism.

The second calculation uses both complete walls. It converts their
entire real comparison kernels into an explicit interior layer operator
H, without an unknown actual outer q or an inverse outgoing DtN. With
a real basis of the COMPLETE kernel space, put h_j=H psi_j on a protected
open disk B_rho in the common material core, and

    G_ij=integral_B conj(h_i) h_j,
    b_i=integral_B conj(h_i) p,
    delta=pi rho^2-b^*G^(-1)b.                            (1.2)

The case of a zero-dimensional kernel has delta=pi rho^2. Otherwise G is
strictly positive definite, including exterior-nonradiating modes. For
each fixed admissible pair geometry described below,

    delta=0  <=>  the two ORIGINAL actual far fields agree. (1.3)

This is an exact physical realization criterion, not an assertion that
delta is positive. Unlike a bare range condition, its ingredients are
explicit full-boundary kernel integrals with the prescribed unit plane;
sections 7--9 compute their full mode equations, real cross blocks, a
finite-mode dual certificate, and an honest tail bound.

The nested version holds for every strictly nested pair of legal smooth
walls. The nonnested version holds for the complete filled-cell geometry
proved necessary in the supplied R001 boundary-order/geometry/active-cell
chain. Thus every hypothetical original distinct equal-data pair is
covered by a necessary instance of (1.2)--(1.3); hidden fluid is included
separately in both fields. No complete N2 or X2 exclusion is obtained.

The single first open arrow for uniqueness remains: show that delta
cannot vanish for a distinct legal pair in those general geometries.
Neither (1.1), positivity of G, nor finite dimensionality does this.

## 2. Dependencies read and used, with their precise scope

The original problem and current authorization packet fix the physics.
The old UNIQUENESS_ONLY direction restriction is superseded by the user's
TERMINAL_DUAL_TRACK instruction; its geometric and physical hypotheses
are unchanged.

P_001 section 7 supplies the all-mode Hankel normalization and incoming
coefficient extraction. Those formulas are rederived below. Its separate
scope clarification forbids assigning distribution growth or l2 incoming
regularity to an arbitrary continued shell mode. Its zero-period result,
gauge balance, and dilation matrix are NOT used as an exclusion premise.

R_001 TARGETED_CHALLENGE_001, read in full, supplies the context for the
exact shell Schur reconstruction and the complete outer Cauchy condition.
Sections 5--8 preserve all resonances and real controls. I use the displayed
Schur equations only for the cross-connection in section 10, and prove the
source and gluing assertions here. R's numerical constants, linear seed
certificates, and section 10 far-field remainder are not premises.

R001_BOUNDARY_ORDER was read in full, including its weighted harmonic
frequency proof and Helmholtz lift. R001_GEOMETRY and R001_ACTIVE_CELLS
were read in full. Their exact carrying conclusions are: distinct actual
equal-data pairs are strictly nested, or have a single finite piecewise
smooth filled hull; in the latter case the complete Q_j have finitely
many bounded Lipschitz Jordan components, all corner angles in (0,pi),
and actual U_j belongs to H0^1 on every component. Every hidden common
fluid component is contained in both Q_j; the two fields there are not
identified. R001_ERRATA was read: old BO-missing wording is historical,
and no complex rescaling of a real-phase order argument is imported.
These supplied proofs retain author status; historical acceptance labels
are not substituted for their arguments.

R001_FULL_SOURCE, read in full, gives the original optical constant

    Im F(d)=||F||_L2(S1)^2/(8 pi).                         (2.1)

For clarity, its Green identity is

    integral_Gamma f conj(q)
      =F_v(d)-i/(4 pi) integral_S1 F_v conj(F)

for an outgoing v with boundary value f. Taking v=s and f=-p gives
(2.1). The constant follows directly from the stated outgoing amplitude:
the large-circle outgoing/outgoing Hermitian flux is
i/(4 pi) integral F_v conj(F). No three-dimensional constant is used.

Other elementary ingredients used below are Green's formula, the Bessel
ODE and Wronskian, compactness H0^1(V)->L2(V) on bounded Lipschitz sets,
and real Helmholtz unique continuation. The latter follows from harmonic
lifting and local analyticity. Exterior outgoing uniqueness follows from
positive large-circle flux, Rellich, and connectedness. No interior
Dirichlet inverse at k^2 is assumed. The normal-trace fact needed at
comparison corners is proved in section 5, rather than deleting modes
whose traces were not checked. No new external theorem is imported.

## 3. First attack: compute the complete paired incoming Gram

Take coordinates centered at 0, and write d=(cos alpha,sin alpha). On a
circle enclosing the material, the exact expansions are

    p=sum_n c_n J_|n|(kr) exp(in theta),
    c_n=i^|n| exp(-in alpha),
    s=sum_n a_n H_|n|^(1)(kr) exp(in theta),
    a_n=(i/4)i^|n| F_n,                                  (3.1)

where F_n=(2pi)^(-1) integral F(theta)exp(-in theta)dtheta.
The last constant follows by comparing the Hankel asymptotic with the
ORIGINAL F normalization. Smoothness of F follows from its compact smooth
source integral, so a_n has rapid decay. The incoming coefficient of U
is c_n/2, since J=(H^(1)+H^(2))/2. The total outgoing coefficient is
A_n=c_n/2+a_n.

Reality conjugates an outgoing mode of order -n into an incoming mode
of order n. Consequently, with u=Re U and v=Im U,

    b_n^u=(c_n/2+conj(A_-n))/2,
    b_n^v=(c_n/2-conj(A_-n))/(2i).                        (3.2)

Because conj(c_-n)=(-1)^n c_n, these become

    b_n^u=1_(n even)c_n/2 + conj(a_-n)/2,
    b_n^v=-i 1_(n odd)c_n/2 + i conj(a_-n)/2.             (3.3)

Thus the same outgoing correction enters BOTH phases, with different
signs. It is not an independently chosen smooth error for either phase.

Define F_N=sum_|n|<=N F_n exp(in theta), E_N=||F_N||_2^2,
Z_N=F_N(-d), and

    eta_N=( E_N/(8pi)-Im F_N(d) )/16,
    Q(z)=[ -Im z  Re z ; Re z  Im z ],
    Jc=[ 1 i ; -i 1 ].

For the Hermitian Gram convention
Gamma_N,ab=sum_|n|<=N conj(b_n^a)b_n^b, exact multiplication gives

    Gamma_N=diag(e_N,o_N)/4 + Q(Z_N)/16 + eta_N Jc.       (3.4)

Here the cutoff energy is E_N, not the full energy silently inserted
into a finite sum. In particular the imaginary off-diagonal entry is
eta_N. Deleting it before the optical limit is an error.

To check the constants explicitly, let t_n=conj(a_-n)/2. Then

    sum |t_n|^2=E_N/(128pi),
    sum_(even) conj(c_n)conj(a_-n)
       =-i[conj F_N(d)+conj F_N(-d)]/8,
    sum_(odd) conj(c_n)conj(a_-n)
       =-i[conj F_N(-d)-conj F_N(d)]/8.

Substitution in |1_even c/2+t|^2, |-i1_odd c/2+it|^2,
and their Hermitian cross product proves (3.4). In particular the
diagonal corrections are eta_N-/+Im Z_N/16 and the upper cross entry is
Re Z_N/16+i eta_N. These equations include the entire retained outgoing
correction and every cross term.

By (2.1), eta_N tends to zero. Thus (1.1) follows. An explicit error bound is

    ||Gamma_N-diag(e_N,o_N)/4-Q(F(-d))/16||
       <= |F_N(-d)-F(-d)|/16 + 2|eta_N|,

    |eta_N| <= ||F-F_N||_2^2/(128pi)
                    + |F_N(d)-F(d)|/16.                 (3.5)

The energy tail is a squared norm because Fourier truncation is
orthogonal. Pointwise tails are retained; an unweighted L2 bound alone
would not justify them. Smoothness gives convergence, not a fabricated
candidate-specific numerical bound.

### The actual failed implication

Gamma_N is positive semidefinite. The renormalized limit need not be:
Q(z) has trace zero and eigenvalues +/-|z|. Therefore strict positivity
of a finite incoming correction is impossible, even though both raw
incoming columns have positive divergent energy. No contradiction is
obtained from a negative eigenvalue of the finite part. The original
outgoing correction is precisely what produces this trace-free matrix.

This is an executed consequence of both phases and the same original
source, but it is an identity for every actual obstacle. It does not by
itself distinguish one complete wall from two. Calling it a new general
exclusion would repeat the error of promoting a balanced identity.

### Complete-kernel consequence without a false l2 assumption

For a nested shell, let K_ext be the real subspace of its ENTIRE Dirichlet
kernel whose members have a single-valued real Helmholtz continuation to
the inner obstacle's connected exterior. Do not assume K_ext is the
whole kernel, or that its incoming sequences have any prescribed growth.
Use a real basis chi_l and compute B_nl from actual exterior circle
Cauchy data:

    B_nl=(i pi R/4)[H_|n|^(1)(kR) chi_l,n'(R)
                      -k(H_|n|^(1))'(kR) chi_l,n(R)].    (3.6)

For each finite N the matrix G_N^in=sum B_n^*B_n is well defined.
If the actual two phases have real coefficient columns C=(a,b), then

    C^T G_N^in C=diag(e_N,o_N)/4+Q(F_N(-d))/16+eta_N Jc,
    (2N+1)^(-1) C^T G_N^in C -> I_2/8.                 (3.7)

This yields a rank-two atomic growth condition and the exact finite
correction, rather than merely asking for an unspecified incoming range.
The stronger coefficient equation B a+i B b=c/2 remains necessary;
(3.7) is not sufficient to replace it. No arbitrary basis member is
called a tempered incoming distribution, and no resonant direction is
discarded for having zero radiation.

### Common translations

For a translation z,

    U_(D+z)(x)=exp(ikd.z) U_D(x-z),
    F_(D+z)(theta)=exp(ik(d-theta).z)F_D(theta).

In particular F(-d) changes by exp(2ikd.z). For a real phase rotation
R_phi=[cos phi -sin phi;sin phi cos phi],

    Q(exp(2i phi)z)=R_phi Q(z)R_phi^T.                   (3.8)

If the enclosing-circle center moves with the material and the total
field is dephased by exp(-ikd.o), all quantities are unchanged. Thus the
two eigenvalues in (1.1) have the required translation behavior. A
universal sign argument cannot be rescued by choosing a center.

## 4. Second attack: assemble the complete comparison source

The failed Gram sign suggests using the actual incident plane inside a
material core, where it is an ordinary smooth function, without imposing
l2 regularity on its incoming angular atom.

### Strictly nested case

Let closure(D) be strictly inside Omega, Gamma=boundary D,
Sigma=boundary Omega, and A=Omega\closure(D). Let K be the FULL real
Dirichlet kernel of -Delta_A-k^2. Define

    T w=partial_nuSigma w on Sigma,   w in K.

Both shell walls have zero trace. T is injective: zero outer Cauchy data
on any open outer patch and unique continuation give w=0. No inverse
at a resonant eigenvalue is used.

### Nonnested case, including hidden fluid

Use the necessary R001 geometry for a hypothetical distinct equal-data
pair. Let E be the common unbounded fluid, Omega=R2\closure(E),
Sigma=boundary Omega, and Q_j=G_j\closure(E). Let Sigma_j be the open
exposed arcs of Gamma_j in Sigma. Apart from finitely many vertices,
Sigma is the disjoint union of Sigma_1 and Sigma_2.

Let

    K = direct_sum_(j=1,2) direct_sum_(V component of Q_j) K_V,
    K_V=ker_R(-Delta_V-k^2) in H0^1(V).                  (4.1)

Every eigenspace is complete. In particular the two copies of a hidden
common fluid region are NOT identified: w_1 is defined on its complete
Q_1 component and w_2 independently on its complete Q_2 component.
The hidden portion of the other original wall is an interior curve of
that cell, and receives no extra zero condition.

For a tuple w=(w_1,w_2), assemble ONE outer source by

    (T w)|Sigma_1=partial_nuSigma w_2,
    (T w)|Sigma_2=partial_nuSigma w_1.                   (4.2)

On each such arc the indicated Q component occupies the interior side
of Sigma, so its outward normal is nuSigma. This fixes the sign. Section
5 proves these full conormal traces are L2, including all kernel modes.
The values at finitely many vertices do not change an L2 density.

Each Q_j component meets an open outer arc of the other wall. Indeed,
otherwise its entire Jordan boundary would lie on Gamma_j. A closed
Jordan subcurve of the single original Jordan curve must be all of
Gamma_j, but Gamma_j has an exposed open arc which is NOT in boundary
Q_j. This is a contradiction. Therefore T is injective: T w=0 gives zero
Cauchy data on an outer arc of every component, hence each mode is zero.

This assembly uses the complete cells. Assembling from symmetric
differences alone, or setting w_1=w_2 on hidden fluid, would be a different
and unauthorized problem.

## 5. Normal traces of the whole corner kernel

**Lemma.** On a bounded piecewise C-infinity Jordan domain V with finitely
many interior angles in (0,pi), a real H0^1 Dirichlet eigenfunction has
an L2 weak normal derivative on its entire boundary. Green's formula has
no additional point terms at the vertices.

**Proof.** At a corner the two outward normals make angle pi-beta<pi.
A constant vector has positive dot product with both; after shrinking
the chart it has uniformly positive dot product with the curved side
normals. On a smooth boundary patch use its nearby normal. A finite
partition of unity supplies a smooth vector field Y with Y.nu>=c>0 on
all boundary pieces. This is a variable multiplier, not a star-shaped
domain assumption.

Round the convex corners from inside to obtain nested smooth domains
V_epsilon exhausting V. The short rounding normals lie in the cone
between the adjacent normals, so Y.nu_epsilon>=c/2 uniformly. Put
f=(k^2+1)w and solve (-Delta+1)w_epsilon=f on V_epsilon with zero trace.
Zero extensions converge strongly in H0^1(V): the coercive variational
solutions are projections onto increasing subspaces whose union is
dense, since every compactly supported smooth test eventually belongs.

For a smooth approximation of f, integrate the Rellich vector

    2(Y.grad w_epsilon)grad w_epsilon-Y|grad w_epsilon|^2.

Its boundary flux is (Y.nu_epsilon)|partial_nu w_epsilon|^2. Its
divergence is

    2(DY grad w_epsilon).grad w_epsilon
       -(div Y)|grad w_epsilon|^2
       +2(Y.grad w_epsilon)(w_epsilon-f).

Thus the complete normal L2 norm is bounded by
C(||w_epsilon||_H1^2+||f||_2^2), independently of the rounding. The body
term w_epsilon-f is retained. Approximation in f gives the same estimate
for L2 forcing. On every fixed open side arc, weak convergence and
Green's formula identify the limiting normal derivative. The L2 bounds
pass to the complete sides. A rounded arc has length tending to zero,
and its pairing with a fixed smooth test is bounded by its square-root
length times the uniform normal L2 bound; hence it contributes no point
term. Passing Green's formula to the limit proves the assertion. QED.

The same assertion on the two smooth nested walls is the simpler smooth
case. No entire eigenspace is removed on regularity grounds. The spectral
spaces in (4.1) are finite dimensional by the compact inverse of
-Delta+1; this is a representation of the full kernel, not a physical
finite outgoing ansatz or a fixed-fiber injectivity argument.

## 6. Eliminate the unknown actual source using an interior layer

For either case of section 4, choose a disk B=B_rho(o) compactly inside
the common material core. Such a disk exists in strict nesting and in
the transverse nonnested case: a crossing has an open sector belonging
to both material interiors. Define for w in K_C

    H w(x)=S_Sigma(Tw)(x)=integral_Sigma Phi(x,y)(Tw)(y)ds_y,
                 x in Omega.                            (6.1)

This uses the whole outer boundary and the true conormal of the kernel
field. Until physical closure is proved, Tw is a representation density,
not automatically the actual source of an original material.

**Theorem (full physical criterion).** For either fixed pair geometry of
section 4,

    the original far fields agree
       <=> there is w in K_C with H w=p on B.            (6.2)

**Necessity.** In strict nesting take w=U_D|A. Its outer derivative is
the actual q_Omega. The exact zero-extension identity
W_Omega=p-S_Sigma q_Omega gives H w=p throughout Omega.
In the nonnested case take w_j=U_j|Q_j. The R001 actual source on the
filled hull equals the common outer normal derivative. Formula (4.2)
therefore gives precisely that source, and the same zero-extension
identity for the hull gives H w=p in Omega. This use of the hull does
not call it an original smooth material.

**Sufficiency.** H w-p solves homogeneous Helmholtz throughout connected
Omega. Its vanishing on B gives its vanishing throughout Omega by UCP.
Put q=Tw and W_*=p-S_Sigma q. Then W_* is zero in Omega, belongs to
H1_loc, and satisfies

    (Delta+k^2)W_*=q delta_Sigma.                        (6.3)

Consequently U_*=W_*|E has zero Dirichlet trace and exterior weak normal
q. Its scattered part is outgoing with the original incident p. These
facts follow from the layer potential and its distributional jump; no
interior resonance is inverted.

In strict nesting, add the zero extension of w on A to W_*. On the outer
wall its source is -partial_nuSigma w=-q, which cancels (6.3). Thus the
sum is homogeneous throughout G_D, has zero trace on Gamma, and is p plus
an outgoing field at infinity. Exterior uniqueness identifies it with
the actual U_D. On E it equals U_*, the actual U_Omega. All wall values
and normal matching have therefore been checked.

In the nonnested case, for each j separately add to W_* the zero
extensions of w_j from ALL components of Q_j. On every Sigma arc inside
G_j, (4.2) gives exactly the cancelling normal source. The remaining
source supports lie on the ORIGINAL Gamma_j, outside the open G_j.
The sum belongs to H1_loc, is homogeneous on G_j, and has zero trace on
all of Gamma_j. It is p plus an outgoing field and hence is the actual
U_j. Hidden common fluid is still represented by w_1 and w_2 separately;
no equality there was used. Each original boundary is smooth, so actual
boundary regularity follows after gluing. In particular the required
endpoint compatibility and vanishing physical normal at accessible
crossings follow from the resulting actual fields, rather than being
discarded in (4.2). The two fields coincide on E and have equal F. QED.

**Injectivity.** H:K_C->L2(B) is injective. If H w=0 on B, the layer is
zero throughout Omega. Its exterior is outgoing with zero Dirichlet
trace, so exterior uniqueness makes it zero there too. Equation
L(Sq)=-q delta_Sigma gives q=0; injectivity of T gives w=0. This proof
also covers outer interior resonances and exterior-nonradiating sources.

The weak layer facts here require only a compact Lipschitz curve and L2
density: the surface distribution is in H^-1_loc by the H1 trace bound,
the potential is H1_loc, and its continuous trace and normal jump follow
from its distributional equation. No arbitrary gluing through an original
material wall has been assumed. Each gluing was on a verified zero-value,
matched-normal interface.

## 7. The real two-phase matrix, including the cross block

Choose any real basis psi_1,...,psi_m of the COMPLETE K. Let n_j=T psi_j,
h_j=S_Sigma n_j, and write

    h_j=A_j+i B_j,
    A_j=-(1/4)integral_Sigma Y_0(k|x-y|)n_j(y)ds_y,
    B_j= (1/4)integral_Sigma J_0(k|x-y|)n_j(y)ds_y.       (7.1)

For z=a+ib with REAL a,b, the full source equations on B are exactly

    A a-B b=cos(kd.x),
    B a+A b=sin(kd.x).                                  (7.2)

In particular B is not deleted as an alleged outgoing error. It is the
entire real regular-wave part of the SAME fundamental solution.

Use L2(B) inner products of real functions and define

    H0=A^T A+B^T B,       K0=A^T B-B^T A,
    G=H0+i K0.

K0 is real skew-symmetric. The REAL normal matrix for (7.2) is

    M_R=[ H0 -K0 ; K0 H0 ],                             (7.3)

with right-hand side

    f_R=[ A^T cos+B^T sin ; A^T sin-B^T cos ].

These cross blocks are generally nonzero. Setting them to zero would
replace the two simultaneous physical equations by a different problem.
Injectivity in section 6 makes G, and equivalently M_R, positive definite.
The complete least-square solution and defect are

    z_*=G^(-1)b,  b_j=integral_B conj(h_j)p,
    delta=||p-Hz_*||_2^2=pi rho^2-b^*G^(-1)b.           (7.4)

This proves (1.2)--(1.3). The unit-source term pi rho^2 comes from |p|=1;
no freely chosen input or amplitude is optimized. A zero defect would
be a full physical endpoint by section 6. A small positive defect is
NOT a certified near-root in the far-field norm.

### Complete shell-kernel countercheck

Take a diagnostic concentric shell a<r<b for which J_m(ka)=J_m(kb)=0,
m>=1, with two distinct positive zeros. The real modes
psi_c=J_m(kr)cos(mtheta), psi_s=J_m(kr)sin(mtheta) lie in the full shell
kernel. They also extend as regular Dirichlet eigenfunctions throughout
the outer disk. If n=partial_r psi on r=b, Green's formula gives

    S_(r=b)n=psi inside the outer disk, and 0 outside it. (7.5)

The sign follows from L(1_Omega psi)=-n delta_boundary and L Phi=-delta.
Thus these nonzero modes have zero outgoing radiation, and B_j in (7.1)
vanishes identically. Nevertheless their interior h_j=psi_j are nonzero,
and their contribution to G is strictly positive. There may be other
resonant modes; none is removed or claimed absent. This example refutes
coercivity of a radiation Gram on the WHOLE shell kernel, while verifying
the distinction between that false assertion and the proved interior
injectivity. It is not an original-plane counterpair or a radius scan.

### Translation calibration of the full-source defect

Translate the complete geometry and probe disk by z, translating the
real basis without changing its normalization. Then h_j'(x+z)=h_j(x),
G'=G, b'=exp(ikd.z)b, z_*'=exp(ikd.z)z_*, and delta'=delta.
The real coefficient columns rotate together. This applies to the full
nonnested tuple as well as the shell. No false sign is created by fixing
the incident coefficient to one after translation.

## 8. A concrete all-mode evaluation, without an atomic l2 assumption

Choose rho<rho_1<dist(o,Sigma), with B_rho1 inside the common material
core. For x=o+r(cos theta,sin theta), the layer's exact separated expansion
is

    h_j(x)=sum_n C_nj J_|n|(kr)exp(in theta),
    C_nj=(i/4)integral_Sigma H_|n|^(1)(k|y-o|)
                           exp(-in arg(y-o)) n_j(y)ds_y,
    c_n=exp(ikd.o)i^|n|exp(-in alpha).                   (8.1)

The kernel expansion follows by separating the Fourier modes of the
fundamental solution: the radial solution is regular on the inner side,
outgoing on the outer side, and their coefficient is fixed by the
Bessel Wronskian and L Phi=-delta. Equivalently it is the full addition
formula; both negative and positive angular orders occur. Uniform
convergence on compact smaller disks justifies integrating the L2
boundary densities. No truncation defines a replacement physical field.

Put

    gamma_n(rho)=2pi integral_0^rho J_|n|(kr)^2 r dr>0.

Then

    G_ij=sum_n gamma_n conj(C_ni)C_nj,
    b_i=sum_n gamma_n conj(C_ni)c_n,
    delta=min_z sum_n gamma_n |(Cz)_n-c_n|^2.            (8.2)

In particular sum_n gamma_n |c_n|^2=pi rho^2, even though |c_n|=1 and
c is NOT in unweighted l2. The weights come from a full volume norm,
not from an assertion that the incoming atom has become an L2 density.

For a finite cutoff N, use ALL m columns and define

    G_N=C_N^* diag(gamma_n) C_N,
    b_N=C_N^* diag(gamma_n)c_N,
    delta_N=sum_|n|<=N gamma_n |c_n|^2-b_N^*G_N^dagger b_N. (8.3)

The dagger is the finite Hermitian Moore--Penrose inverse; no resonant
column is omitted when a finite row set has a nullspace. Equivalently
delta_N is the exact weighted least-square minimum, avoiding that notation.
For each fixed geometry,

    0<=delta_N<=delta_(N+1)<=delta,
    delta_N -> delta.                                  (8.4)

For the convergence proof, G_N converges to the positive definite G, so
it is invertible eventually and its least-square minimizers converge to
G^(-1)b. Substitution gives (8.4). Therefore a strictly positive exact
delta_N excludes the full original endpoint for that geometry, with no
omitted-tail loophole: it is already a lower bound for the FULL defect.
Conversely every fixed geometry with delta>0 has such a finite witness.
This is a certificate construction, not proof that every distinct pair
has a positive witness. It is not finite-fiber injectivity.

These coefficients concern the whole interior layer potential and its
volume norm. They are not a boundary Taylor-jet argument and impose no
analytic-wall, simple-spectrum, or finite-source ansatz hypothesis.

## 9. The finite witness has an explicit test field and body forcing

Let z_N minimize the finite problem, and let P_N be the L2(B)-orthogonal
projection onto the regular modes J_|n|(kr)exp(in theta), |n|<=N. Set

    r_N=P_N(p-H z_N),
    v_N(y)=integral_B conj(Phi(x,y)) r_N(x) dx.          (9.1)

The normal equations give

    integral_Sigma n_j v_N=integral_B conj(h_j)r_N=0
                    for EVERY complete-kernel column j,
    integral_B conj(p)r_N=||r_N||_2^2=delta_N,
    (Delta+k^2)v_N=-1_B r_N.                            (9.2)

Thus v_N is an incoming mathematical volume-potential test, with its
nonzero body forcing stated explicitly. It is not another physical
illumination and is never used as a homogeneous multiplier on its body.

For the actual original source q_* of the outer obstacle or filled hull,
S_Sigma q_*=p in Omega. Consequently

    integral_Sigma conj(q_*) v_N=delta_N.               (9.3)

If q_* were T w, the left side would be zero by the first equation in
(9.2). A positive delta_N is therefore an explicit full-source
annihilator certificate, including both real phases and all kernel
modes. It is computed from (8.1)--(8.3) and the FIXED p, rather than
postulating an unspecified source theorem. Also, when delta_N>0,

    dist_L2(Sigma)(q_*,T K_C)>=delta_N/||v_N||_L2(Sigma). (9.4)

This is a one-sided direct bound; it does not invert analytic continuation
or convert an interior small residual into a small far-field residual.

For a paid upper tail estimate, shrink rho_1 if necessary so k rho_1<=1.
This shrinks only the mathematical probe disk inside the protected core;
it is not a smallness hypothesis on either original material.
The alternating Bessel series gives, for every m>=0 and 0<=t<=1,

    (3/4)(t/2)^m/m! <= J_m(t) <= (t/2)^m/m!.

The terms decrease and the first correction is at most 1/4, which proves
these inequalities directly. Integrating their squares yields

    gamma_n(rho)/gamma_n(rho_1)
       <= (16/9)(rho/rho_1)^(2|n|+2).

For R_N=p-H z_N this proves the complete bound

    delta_N <= delta
       <= delta_N+(16/9)(rho/rho_1)^(2N+4)
                                  ||R_N||_L2(B_rho1)^2. (9.5)

The final norm can be bounded directly, for example by

    ||R_N||_L2(B_rho1)^2
       <=pi rho_1^2[1+sum_j |z_N,j| M_j]^2,
    M_j=(1/4)||n_j||_L1(Sigma)
        sup_(x in B_rho1,y in Sigma)|H_0^(1)(k|x-y|)|.

The supremum is finite by the positive core-to-wall separation. This
pays the entire tail in the SAME interior output norm. It does not
claim a far-field contraction, a nonlinear neighborhood, or a near-root.
No candidate-specific delta_N, spectral kernel, or interval quadrature
has been numerically certified in this stage.

## 10. Concrete connection to R's exact Schur complement

In R_001's smooth nested chart, Theta=id+V, J=det(I+DV),
A_V=J(I+DV)^(-1)(I+DV)^(-T), and

    M(V)=P T0 P+P E P-P E Q C_V Q E P,
    w_a=a-C_V Q E a,
    C_V=(Q T0 Q+Q E Q)^(-1).

P retains every resonance and the entire complementary inverse remains
in C_V. R's smallness/gap assumptions are needed for this representation;
they are not imposed on the original problem outside this optional chart.

The physical normal on the transformed outer wall is
nu.A_V grad w_a / J_Sigma, and ds_new=J_Sigma ds. Consequently the
FULL source condition in this chart becomes the explicit integral

    M(V)a=0,
    H_V a(x):=integral_Sigma Phi(x,Theta(y))
                         nu.A_V grad w_a(y) ds_y=p(x), x in B. (10.1)

The surface Jacobian cancels against the normal conversion, not against
the volume metric or its nonlinear remainder. Formula (10.1) retains
R's body coefficients and all complementary modes. It eliminates the
unknown q_(Theta(Omega)) from the right-hand side by using the known p.

For any finite cutoff, integrate (10.1) with the coefficients in (8.1)
to obtain the simultaneous necessary equations

    M(V)a=0,       C_N(V)a=c_N.                          (10.2)

The whole source equation is recovered only with ALL rows (or a proved
zero full defect). One must constrain the least-square minimization to
ker M(V); arbitrary PH coefficients are not shell solutions. Conversely
the all-row equation plus M(V)a=0 closes the original physics by section
6. A linear decrease, det M=0, or two-dimensional shell resonance alone
does not do so. This is a full-source cross-connection, not a new claim
that standard Schur reduction excludes a branch.

## 11. What failed, what is actually new, and the next executable attack

The first attack was to extract a positive residual constraint from the
simultaneous incoming columns. The exact calculation (3.4) instead gives
the trace-free backscatter matrix (1.1). This disposes of that sign route
by algebra, with the physical outgoing correction retained. Its leading
rank-two growth and finite correction remain necessary checks on any
claimed full continuation. They are automatic for an actual single
obstacle and therefore supply no double-wall contradiction by themselves.

The materially different second attack uses the interior layer field.
Its substantive outputs are the explicit two-phase real cross block,
the all-source defect with known unit-plane right side, the all-kernel
dual certificate (9.2)--(9.3), and its full norm tail bound. The assembly
(4.2) and weak gluing in section 6 also cover nonnested filled cells
without equating the fields in hidden fluid. This does not rerun a
fixed-fiber proof, audit a D seed, or assert atomic square summability.

The source defect is exactly equivalent to physical closure on each fixed
legal comparison geometry. That equivalence is useful but is NOT itself
incompatibility. The first unsupported promotion would be

    G>0 and finite-dimensional K  ==>  delta>0.          (11.1)

It is false as a linear-algebra implication: a prescribed vector can
belong to an injective finite-dimensional range. No original-p pair
realizing equality has been found, and no general theorem forbidding it
has been proved. A radiation Gram cannot fix this gap, because (7.5)
exhibits a nonzero kernel that it would delete.

**One first open arrow:** exclude delta=0 for every distinct legal
comparison geometry, or realize one such zero with the complete source
and protected geometry. All U/B/general-branch statuses remain open.

**Next executable proof attack:** use the complete kernel assembly, not
an outgoing ansatz, to form the finite source rows (8.1) and constrained
equations (10.2) when R's chart is applicable. Construct r_N and the
explicit volume test v_N by (9.1); look for a geometry-independent dual
estimate making its prescribed plane pairing strictly positive while
its whole-kernel pairing is zero. This estimate must keep the displayed
body forcing and, in a nonnested calculation, both hidden-fluid fields.
If a specific full nonlinear geometry is supplied, a positive exact
delta_N is immediately an executable exclusion certificate; a vanishing
finite delta_N is inconclusive and requires the complete tail. This is
more specific than asking again for an unknown positive-matrix/source
incompatibility, but the universal positive estimate is NOT supplied.

## 12. Status and reproducibility

| Item | Exact status at this freeze |
|---|---|
| U | Not proved |
| B | No exact original-plane counterpair constructed |
| N | No certified continuable non-diagonal near-root |
| P: complete general branch | None completed |
| General N2 | Open; full-source defect criterion covers arbitrary strict nesting |
| General X2 | Open; full-source assembly retains complete cells and hidden fluid |
| X0 | No new completion or promotion; prior scope unchanged |
| M | No new completion or promotion; prior scope unchanged |
| D | Author incoming sum rule; explicit all-kernel source defect, dual test, and tail bound |
| Independent terminal rebuild / whole verifier / Lean | Not invoked and not claimed |

Analytic reproduction: verify the Hankel constants in (3.1), expand (3.3)
without deleting cross terms, then apply only the original optical theorem
at the limit. For the second route, reconstruct T on every complete cell,
check the corner normal lemma, and verify source cancellation on EACH
interface in (6.3). Check the real block (7.3), full addition expansion,
finite least-square normal equations, and the body term in (9.2).

ALGEBRA_REPLAY_002.mjs uses exact integer polynomials to verify (3.4)
for symbolic Fourier inputs at N=0,...,4 and a rational phase-rotation
calibration. Its 24 predicates all passed. This is a limited algebra
replay, not 24 independent results, a PDE proof, a certified numerical
endpoint, or a nonauthor review. Its source and raw output are preserved.

No new external search or download was needed. The P_001 failed download
was not retried. No memory/search-service call, nested role, Git, Goal,
control write, service operation, permission change, or old-file edit
was performed. P_001 byte preservation is checked separately in the
stage manifest. Stage completion does not authorize stopping R015.
