# R1 continuation02: exposed Gram, scalar-repair, and wall-fee reconstruction

Author-unverified helper derivation. No native submission or acceptance is
claimed. The original Stage08, T0, account/model and quota-only continuation
are retained. All older bodies are preserved. The current max2 packet is
outside this review. This body is being expanded after explicit MAIN03--05
exposure; it is not a blind review.

## First carrying calculations

Write R=U conjugate(U), L=Delta+k^2, and choose an odd M not smaller than
every |m| in the finite family. For n=|m|, V=U when m>0 and V=conjugate(U)
when m<0, the exact denominator-cleared expression is

    rho^(M+4) L(V^n R^(-n/2))
      = R^((M-n+4)/2) L(V^n)
        -n R^((M-n+2)/2) grad(V^n).grad R
        -(n/2) V^n R^((M-n+2)/2) Delta R
        +n(n+2)/4 V^n R^((M-n)/2)|grad R|^2.             (R2.1)

Every exponent is a nonnegative integer. Thus a finite relation among
L(exp(im arg U)) on one nonzero open set yields an analytic identity on
the entire connected original exterior, including U=0. No shell
eigenfunction is continued across its wall in this argument.

For the actual rank-two zero curve and fixed angular scalar repair
a=A(s,phi)/(kr^2), the transverse leading strain eigenvalues are

    (A+Lphi)/(kr^2), (A-Lphi)/(kr^2),
    Lphi=c sqrt(h''^2+4h'^2)>0.

The complete scalar coefficient is

    V=k^2(div X-a)-Delta a/2
      =-(A''+4A)/(2kr^4)+O(r^-3)+O(r^-2).

With Q(phi)>=m>0, its negative budget has leading coefficient
Q(A''+4A)_+/(2k r^2). Consequently, writing ell=int Lphi and a0=int A,

    int [m(Lphi-A)_+ + Q(A''+4A)_+/2]
       >=m[(ell-a0)_+ +2(a0)_+]>=m ell>0.              (R2.2)

These signs agree with MAIN05 section 4. The completed checks, including
the subsequent 04:25 expansion to E2 sections 12--14, are given below.

## Current first unpaid implication

None of these necessary inequalities or lower connection costs supplies
the independent actual-source upper bound needed to contradict the
original pair. Section 7 identifies the complete conormal that pays the
new positive separator value.

## 1. Exact original-field and accepted-source entrances

Sections 1--7 concern the hypothetical ORIGINAL strictly nested CB pair
of ccec61f8b1a236b2: fixed k>0, unit d, coefficient-one p=exp(ik d.x),
closure(D_-) compactly contained in D_+, complete smooth original walls,
connected own exteriors, and equal full complex FF4 far fields. Put
Omega=D_+ minus closure(D_-), U=U_- and L=Delta+k^2. Equality outside
D_+ and the zero outer wall are the accepted nested entrance; no
material continuation of a physical field is introduced. The actual
sources are q=partial_nu- U and r=partial_nu+ U. The shell-outward
normal is -nu_- on the inner wall and +nu_+ on the outer wall.

Use the ENTIRE complex Dirichlet eigenspace

    E={e in H_0^1(Omega): Le=0}.

It is finite dimensional and smooth up to the full boundary, at every
actual resonant k. These exact assertions are in ccec proof sections
0.2 and 6. The proof of analyticity in its section 0.2 uses the
harmonic lift exp(kt)e(x) and Hunter's Theorem 2.10, pp.24--25; the
connected-domain identity principle is also proved there. We use that
accepted limited input for U and for each shell eigenfunction only in
its own open domain. We do not claim a new read of Hunter's original.

The accepted amplitude entrance is a47c11bc04d476f2, statement 5 and
proof sections 9.1--9.3, 9.6. With rho=|U|, Z={U=0} in Omega and
J=Im(bar U grad U), it gives, for the zero extension of rho,

    nu=L rho
      =w dx+2|a_R| H^2|R+|q|dS_Gamma-+|r|dS_Gamma+ >=0,
    w=1_(Omega minus Z)|J|^2/rho^3,
    nu(R^3)=k^2 int_Omega rho.                           (1.1)

Here R is the regular interior nodal-sheet locus, with normal
derivative a_R and either sheet orientation. The leftover interior
zeros are locally H^2-null and have no nu mass; the wall-critical
sets also have no nu mass. The zero extension rho is Lipschitz and
compactly supported H^1. Those are precisely the geometric and
measure conclusions used below. This is not a statement removing
singularities of the degree-zero phase differential.

Write alpha=J/rho^2 where rho>0 and dA_x=w dx. Its total mass A0 is
finite. On a nonzero fluid ball, alpha=0 would make U have constant
phase. If such a constant-phase ball exists, the real Helmholtz
field Im(exp(-i beta)U) vanishes on it and hence on connected G_-.
Along x=t d this would say sin(kt-beta)+O(1/t)=0 for every large t,
which is impossible. In particular each shell component contains
an open ball with rho>0 and alpha!=0. Thus A0>0.

The same argument at a wall uses zero Dirichlet and zero normal data
for that real field. Its local zero extension has no interface source,
so the accepted ccec section 0.2 continuation applies. Consequently
neither q nor r vanishes on an open wall patch, and its phase is not
constant on any nonzero open patch. The own-fluid argument applies
at Gamma_-; Gamma_+ already lies inside the open actual G_-.

The fixed-order far-field derivative entrance is edce6d1507222d53,
proof section 2, especially (2.2)--(2.3): differentiating its complete
original-wall representation gives partial^beta s=O(1/|x|) for each
fixed |beta|. The coefficient-one plane remains in every use.

All subsequent weighted inner products in this report are

    <f,g>_A=int bar f g dA_x,

antilinear in the first slot. E2 uses the opposite printed convention.
The conversion is tracked explicitly in Section 5.

## 2. Full angular-amplitude distribution, including H^-1

For a smooth periodic complex h define V_h=rho h(arg U), extended
by zero at U=0 and outside Omega. No global argument is chosen.
The degree-one map z -> |z|h(arg z) is Lipschitz on C. One can verify
the composition rule by smoothing this map with a symmetric target
mollifier: its derivatives remain bounded by a constant depending on
||h||_infinity+||h'||_infinity, and converge away from z=0. The zero
set has zero volume by the accepted amplitude entrance. Dominated
convergence then gives the weak gradient and H^1 regularity. Vanishing
on both walls gives the zero extension and V_h in H_0^1(Omega).

Where U!=0 the two polar equations are

    Delta rho+k^2 rho=rho|alpha|^2,
    2 grad rho.alpha+rho div alpha=0.

Differentiating V_h cancels its h' terms. At an interior regular
sheet U=t B with B nonzero, its two normal derivatives have jump
|a_R|[h(theta_R)+h(theta_R+pi)]. The inward shell derivatives at
the two physical walls are q and -r. Therefore the complete formula is

    L V_h=(h+h'')(arg U)w dx
       +|a_R|[h(theta_R)+h(theta_R+pi)]H^2|R
       +|q|h(theta_q)dS_Gamma-
       +|r|h(theta_r+pi)dS_Gamma+.                      (2.1)

For clarity, this formula holds as a distribution on R^3, not just
on nonzero sets. Its candidate right side is a finite measure whose
total variation is at most C_h nu. The difference between the two
sides is supported on the exceptional zero sets. For a compact
interior exceptional set choose balls with arbitrarily small sum
of squared radii and cutoffs with integral|grad cutoff| bounded by
that sum. The gradient of V_h is bounded. The derivative error,
the zeroth-order volume error and the nu measure of the shrinking
neighborhood tend to zero. This proves removal there.

Near a wall-critical set, |grad U| can be made smaller than any
given delta. A finite smooth wall cover by O(t^-2) balls of radius
O(t) yields cutoffs of uniformly bounded integral|grad cutoff| and
vanishing support volume. The derivative error is O(delta); the
candidate measure gives that set zero mass by (1.1). Let t go to
zero and then delta go to zero. This pays every remaining boundary
distribution. It is exactly the bounded-gradient amplitude argument,
not an analogous assertion for the singular alpha itself.

For odd m with |m|>=3 put

    g_m=exp(im arg U), V_m=rho g_m, f_m=w g_m,
    q_m=|q|exp(im arg q), r_m=|r|exp(im arg r),
    a_m=m^2-1.

All zero quotients are assigned zero. Odd parity cancels the entire
regular-sheet term, and (2.1) becomes

    L V_m=-a_m f_m+q_m delta_Gamma- -r_m delta_Gamma+ .  (2.2)

Inside Omega the symmetric weak Dirichlet form against ANY e in E
therefore gives

    int_Omega bar e f_m=0.                              (2.3)

The dual pairing is the ordinary integral: e is smooth and bounded,
and zero-trace distance cutoffs converge to e in H_0^1 while staying
uniformly bounded. Dominated convergence against f_m in L^1 then
identifies the two pairings.

There are two consistent ways to see the stronger full-space H^-1
entrance. In (2.2), L V_m is H^-1 and both bounded surface densities
are H^-1 by the smooth-wall trace inequality. Alternatively, (1.1)
already gives nu in H^-1. For a smooth compact complex test phi use

    phi_eta=sqrt(|phi|^2+eta^2)-eta.

It is smooth, compactly supported, increases to |phi|, and its H^1
norm is at most ||phi||_H1. Positivity of nu gives

    int |phi| dnu <= ||nu||_H-1 ||phi||_H1,
    |int phi f_m| <= ||nu||_H-1 ||phi||_H1.              (2.4)

Thus the ZERO EXTENSION of every f_m lies in L^1 intersect H^-1,
with this H^-1 bound independent of m. No L^2 assertion follows.
The second argument will also handle the bounded separator in
Section 7 without differentiating its measurable phase projection.

Test (2.2) with the original smooth bar p, using a compact cutoff
equal to one near closure(Omega). Since L bar p=0 there, the exact
whole-source moment is

    B_m=int_Gamma- bar p q_m-int_Gamma+ bar p r_m
       =a_m int_Omega bar p f_m.                        (2.5)

This reconstructs the E2/A1 entrance, including negative odd modes,
all source terms, the full resonance annihilation and both normal
signs.

## 3. MAIN03: finite Gram and analytic strictness through U=0

The weighted norm restricts to a genuine norm on the entire E.
Indeed a weighted-zero eigenfunction vanishes on a positive-density
open ball in every component where it could be nonzero, then vanishes
on that component by analyticity. E is finite dimensional, so its
image in L^2(A_x) is closed. Let

    p0=p-P_E^A p, C_p^A=||p0||_A^2.

If C_p^A=0, p equals an E vector on a positive-density open set.
Continuation within its shell component and the complete zero
Dirichlet trace would contradict |p|=1 at its boundary. Thus C_p^A>0.

For a nonempty finite family I of distinct odd |m|>=3 define

    H_mn=<g_m,g_n>_A,
    b_m=<p,g_m>_A=B_m/a_m.

By (2.3), <P_E^A p,g_m>_A=0. Direct expansion gives

    ||z p0+sum c_m g_m||_A^2
      =|z|^2 C_p^A+2 Re(bar z b c)+c* H c.              (3.1)

The full non-diagonal H is positive definite. On a ball with
rho>0 and alpha!=0, the local phase is a submersion and its image
contains an interval. A vanishing finite linear combination of g_m
then gives a Laurent polynomial zero on a circle interval, so every
coefficient vanishes. Minimizing (3.1) at z=1 gives

    b H^-1 b* <= C_p^A,                                 (3.2)

with minimizing coefficient column -H^-1 b*. This also fixes all
conjugations in MAIN03.

If equality holds, p=e+sum c_m g_m on a nonempty nonzero open ball,
for some e in E, after renaming coefficients. Apply L on THAT ball:

    sum c_m Lg_m=0.                                     (3.3)

Neither p=e+sum c_m g_m nor e itself is continued outside the shell.
Put S=|U|^2, K=Re(bar U grad U). Direct phase differentiation gives

    Lg_m=g_m[k^2-m^2|J|^2/S^2-2im K.J/S^2].             (3.4)

For M=max |m|, multiply (3.3) by rho^(M+4). Its exact expression is

    sum c_m N_m S^((M-|m|)/2)
       [k^2 S^2-m^2|J|^2-2im K.J]=0,                  (3.5)

where N_m=U^m for m>0 and N_m=bar U^|m| for m<0.
Every power of S is a nonnegative integer. Formula (3.5) is real
analytic in the ACTUAL U and its derivatives on connected G_-,
including all zeros. It agrees with (R2.1) after differentiating
S and using LU=0. Analytic continuation therefore propagates (3.5)
through every actual zero, without assigning a phase value there.

For large |x| one has rho>=1/2 and can divide back. The full original
layer derivative estimates through order two imply

    Lg_m=k^2(1-m^2)p^m+O(1/|x|).

On x=t d choose t tending to infinity with kt fixed modulo 2pi.
Then the finite Laurent polynomial
sum c_m(1-m^2)exp(im theta) vanishes for every theta. Its coefficients
are zero, and |m|>=3 implies c_m=0. Equality in (3.2) would then give
C_p^A=0, already excluded. Thus MAIN03 finite strictness is correct.
This argument alone gives no uniform finite-family gap; the new
physical closure proof in the next section is what supplies one.

## 4. E2 sections 12.1--12.2: measurable phase rigidity

Let mu be the pushforward of A_x under U/rho and define

    T={F(U/rho): F in L^2(S^1,mu)}.

Pullback is an isometry from the complete L^2(mu) space, so T is
closed in L^2(A_x). The odd span in Section 3 lies in T and is
orthogonal to E. T itself is NOT asserted orthogonal to E.

On every shell component choose a physical-wall patch where its
inward source a (q or -r) is nonzero and its phase has a nonzero
tangential derivative. Such a patch exists by Section 1's complete
Cauchy/source argument. Each component has nonempty boundary, and
the separated smooth one-sided walls make its boundary a union of
complete compact wall components: the adjacent shell-component
label is locally constant along each connected wall. Write
U=n A(y,n), with n>=0 inward and
A(y,0)=a. A local phase theta=arg A is smooth up to n=0. On a
smaller patch partial_y1 theta is bounded away from zero, so
(theta,y2,n) gives a product box I times J times [0,n0).
For n>0, w=rho|grad theta|^2 is strictly positive.

Suppose V is smooth to this wall and analytic inside, and V=F(theta)
in L^2(A_x). This equality holds Lebesgue almost everywhere in the
open product box. Average the smooth coordinate expression of V
over a fixed compact interior rectangle in (y2,n), using a smooth
weight of integral one. The result f(theta) is smooth. Fubini gives
f=F for Lebesgue almost every theta in I. The positivity of w on
that rectangle also shows that mu dominates a positive multiple
of Lebesgue measure on a smaller I, so null representatives cause
no ambiguity. Continuity of V-f(theta) makes it zero at EVERY
interior point. The identity extends to n=0 by continuity.

Thus no measurable phase function has been differentiated before a
genuine smooth representative was obtained. Applying this to e in
E intersect T gives f=0 at the wall and then e=0 on an open collar.
Continuation within each shell component proves

    E intersect T={0}.                                  (4.1)

Now suppose p=e+F(theta), e in E. Apply the same argument to V=p-e.
Its trace is p, so |f(theta)|=1 on I. Hence |V|=1 on an OPEN shell
collar. The real-analytic function |V|^2-1 vanishes throughout that
connected component. Repeating covers every component.

On a local phase chart V=exp(i psi), LV=0 gives

    Delta psi=0, |grad psi|^2=k^2.

Differentiation gives Delta|grad psi|^2=2|Hess psi|^2=0.
Thus grad psi is constant locally, and agrees on phase overlaps.
On each connected component V=c exp(i xi.x), with |c|=1, xi real
and |xi|=k. Its FULL boundary trace agrees with p. If xi!=kd,
continuity forces each connected compact boundary component into
one plane (xi-kd).x+arg c in 2pi Z. A nonempty compact embedded
closed smooth surface cannot lie in a plane: its local projection
onto that plane is a local diffeomorphism, whose image is both
open and compact in R^2. Therefore xi=kd, c=1 and e=0.

This step is necessary because E and T are not orthogonal in
general; one may not replace it by a sum of their projections.

The remaining relation p=F(theta) is also impossible. On the
regular collar it is p=f(theta), hence dp wedge dtheta=0. Since
dp=ik p d.dx is nonzero,

    J cross d=0

on an actual-fluid open set. This identity is real analytic in U,
so it propagates throughout connected G_-. It involves no shell
eigenfunction.

Choose R enclosing D_- and large enough that, for |y|>R,
W=U/p satisfies |W-1|<1/2 uniformly in z=d.x, with y=x-zd.
Its principal phase beta is smooth there, and J cross d=0 gives
grad_y beta=0. For each fixed z the transverse exterior |y|>R
is connected. Its limit as |y| tends to infinity is beta=0, so
Im W=0 on this cylinder exterior. Analytic continuation makes
W real on all G_-.

Finally Delta W+2ik partial_d W=0 gives Delta W=0 and partial_d W=0.
In a sufficiently high half-space, every forward d-ray stays in
G_-; W is constant along the ray and tends to one. Thus W=1 on
that half-space and then on G_-. This contradicts the nonempty
complete zero inner wall. We have proved the needed fixed-pair
rigidity:

    p notin E+T.                                        (4.2)

Only actual-field expressions J cross d and Im(U/p) were continued
outside Omega. No analytic wall or simply connected shell was used.

## 5. Positive closure gap, finite regressions, and conventions

Let P_T denote orthogonal projection onto T. Since E is finite
dimensional,

    E+T=T orthogonal-sum (I-P_T)E

is closed. By (4.2) its distance from the actual p is positive:

    delta_A^2=dist_A(p,E+T)^2>0.                         (5.1)

For a complete basis phi_i of E set

    u=(I-P_T)p, v_i=(I-P_T)phi_i,
    K_ij=<v_i,v_j>_A, h_i=<v_i,u>_A.

By (4.1), K is positive definite. The elementary least-squares
normal equations give alpha=K^-1 h and

    e_*=sum alpha_i phi_i,
    psi=(I-P_T)(p-e_*),
    delta_A^2=||u||_A^2-h* K^-1 h.                      (5.2)

E2's inner product is linear in its first slot. Its printed
Gtilde_ij=<v_j,v_i> and c_i=<u,v_i> are exactly our K_ij and h_i.
Its coefficients Gtilde^-1 c therefore have the correct signs and
conjugations. In particular there is no transpose correction needed.

Because E is orthogonal to each of the odd modes, for every finite I
as in Section 3,

    C_p^A-b_I H_I^-1 b_I*
      =dist_A(p,E+span{g_m:m in I})^2
      >=delta_A^2>0.                                   (5.3)

This is stronger than MAIN03 alone: it is uniform over all finite
mode sets for THIS fixed actual pair. No lower bound independent of
the geometry/field has been obtained. Its proof depends on the whole
compact-wall argument in Section 4, not on finite polynomial clearing.

## 6. Complete angular density and the true infinite Gram scope

Let M be the pushforward of rho dx and define the positive circle
measure W_wall by

    int h dW_wall
      =int_R |a_R|[h(theta_R)+h(theta_R+pi)]
        +int_Gamma- |q|h(theta_q)
        +int_Gamma+ |r|h(theta_r+pi).

Pair (2.1) with a spatial cutoff equal to one near the shell. The
complete circle distribution equation is

    (1+partial_theta^2)mu=k^2 M-W_wall.                 (6.1)

Let M0=int rho and W0=||q||_1+||r||_1+2int_R|a_R|.
Then A0+W0=k^2 M0. With A_m=int exp(im theta)dmu,

    |A_m|<=(k^2 M0+W0)/(m^2-1), |m|>=2,
    |A_1|,|A_-1|<=A0.

Thus a(theta)=(2pi)^-1 sum_m A_m exp(-im theta)
converges absolutely and uniformly. It has the same moments as mu;
trigonometric polynomials uniformly approximate continuous circle
functions, so mu=a(theta)dtheta. It is real, continuous and
nonnegative. The telescoping sum
sum_(m=2)^infinity 1/(m^2-1)=3/4 gives exactly

    2pi||a||_infinity
      <=3A0+(3/2)(k^2 M0+W0)
       =(3/2)A0+3k^2 M0=:Lambda_+.                    (6.2)

Every interior-sheet and wall contribution remains in this estimate.

For the lower bound put

    P2=int_(Omega minus Z) rho^2|alpha|^2,
    Rmax=max_closureOmega rho.

Both are finite and positive. Finiteness follows from
rho^2|alpha|^2<=|grad U|^2; positivity follows already from the
positive-density ball in Section 1. Equivalently
P2=k^2 int rho^2-int|grad rho|^2, using the full Dirichlet energy.

The conserved current obeys div J=0. Fix a smooth periodic real g
and a smooth cutoff chi(S/epsilon^2), zero for S<=epsilon^2 and
one for S>=4epsilon^2, where S=rho^2. Its product with g(arg U)
is a smooth compact test in Omega because U=0 on the full boundary.
Integration against J gives

    0=int chi(S/epsilon^2)g'(arg U)rho^2|alpha|^2
       +int epsilon^-2 chi'(S/epsilon^2)
                                      g(arg U) J.grad S.

The second integrand has modulus at most
C 1_(epsilon<=rho<=2epsilon)|grad U|^2, since
|J|<=rho|grad U| and |grad S|<=2rho|grad U|. Its integral tends
to zero by dominated convergence. The first integrand is dominated
by C|grad U|^2 and converges off Z. Hence

    int g'(arg U)rho^2|alpha|^2=0.                       (6.3)

No nodal flux or vortex charge was silently dropped: the displayed
cutoff error tends to zero for this conserved-current test. Equation
(6.3) says all nonzero Fourier moments of its positive pushforward
vanish, so

    phase_*(rho^2|alpha|^2 dx)=P2 dtheta/(2pi).

Since rho<=Rmax, comparison with mu gives

    a(theta)>=P2/(2pi Rmax) for EVERY theta.             (6.4)

The measure inequality first holds almost everywhere; continuity
of a upgrades it pointwise. Thus the exact E2 density constants
and Haar normalization are correct.

For every finite Fourier polynomial P(theta)=sum c_m exp(im theta),
the elementary circle L^2 norm identity and (6.2)--(6.4) yield

    Lambda_- sum|c_m|^2
      <=int|P|^2dmu<=Lambda_+ sum|c_m|^2,
    Lambda_-=P2/Rmax>0.                                 (6.5)

Restrict to the countable odd family I_infty={m odd:|m|>=3}.
The synthesis S c=sum c_m g_m extends from finite arrays to ell^2
and has closed range H_phase. Its Gram operator has entries
H_mn=A_(n-m) and

    Lambda_- I<=H=S* S<=Lambda_+ I,
    ||H^-1||<=Rmax/P2.                                  (6.6)

Coercivity gives the bounded inverse on THIS coefficient space.
Finite arrays are dense; the inequalities show their synthesis
limits exist and that every Cauchy sequence in the range lifts to
an ell^2 Cauchy sequence. This proves closedness without angular
differentiation of an infinite Fourier series.

The physical source row satisfies

    b_m=B_m/(m^2-1), |B_m|<=||q||_1+||r||_1,

so b is in ell^2. Also S* p0=b*. Solving the normal equations gives
P_Hphase p0=S H^-1 b*, and

    b H^-1 b*=||P_Hphase p0||_A^2
                <=C_p^A-delta_A^2<C_p^A.               (6.7)

Finite Galerkin projections converge because their nested ranges
have dense union in H_phase; equivalently their coefficient errors
converge in the H norm, which is equivalent to ell^2. All off-diagonal
moments remain. In this odd family n-m is even, so the exceptional
circle moments at +/-1 never occur as a difference.

This is a bounded inverse of the angular TEST Gram operator. It
does not bound an exterior matching inverse, a shell PDE inverse
uniformly over geometry, or an infinite reconstruction of physical
incidence data. Its constants depend on the fixed actual U.

## 7. Bounded H^-1 separator and its complete conormal payment

The residual psi in (5.2) is orthogonal to both E and T. Indeed it
lies in T-perp by construction, and the finite normal equations
make it orthogonal to (I-P_T)E, hence to E. Put

    f_sep=psi w in Omega minus Z, zero elsewhere.

Expanding p=psi+e_*+P_T(p-e_*) gives

    ||psi||_A^2=delta_A^2,
    int bar p f_sep=delta_A^2,
    int bar e f_sep=0 for every e in E,
    int bar F(arg U) f_sep=0 for every F in L^2(mu).     (7.1)

The projection P_T contracts L-infinity. A direct check avoids
assuming regularity of its phase function: if |v|<=M and a
phase-measurable set has |P_T v|>M+delta, test the projection
identity with its indicator times the phase of P_T v. The left
side has modulus integral|P_T v| over that set; the original
v bounds it by M times its measure, a contradiction. Therefore

    ||psi||_infinity<=2(1+||e_*||_infinity)<infinity.

The smooth full eigenfunctions make e_* bounded. Since w dx<=nu,
the proof of (2.4) yields

    ||f_sep||_L1<=||psi||_infinity A0,
    ||f_sep||_H-1(R^3)<=||psi||_infinity ||nu||_H-1.     (7.2)

This proves the full-space domain without differentiating psi or
dividing by w. It retains every critical/vortex neighborhood.

For the complementary solution let {phi_j} be a complete real
Dirichlet Laplacian eigenbasis with eigenvalues lambda_j>0.
The H^-1 coefficient norm gives
sum |<f_sep,phi_j>|^2/lambda_j<infinity. Every coefficient with
lambda_j=k^2 is zero by (7.1), including all multiplicities.
The fixed-domain discreteness gives

    sup_(lambda_j!=k^2) lambda_j^2/(k^2-lambda_j)^2<infinity.

Consequently

    z=sum_(lambda_j!=k^2)
          <f_sep,phi_j> phi_j/(k^2-lambda_j)             (7.3)

converges in H_0^1, solves Lz=f_sep weakly, and has zero ordinary
L^2 projection onto E. This spectral complement is distinct from
the weighted projections in Sections 3--5. It has no uniform
geometry-independent estimate and removes no physical resonance.

The full conormal requires a small regularity clarification. The
full-space estimate (7.2), a smooth-domain H^1 extension, and
absolute continuity of f_sep dx give a canonical continuous
functional on H^1(Omega), not just on H_0^1. To check independence
of extension, (2.4) makes H^1 convergence imply convergence in
L^1(w dx). A subsequence converges Lebesgue almost everywhere
and hence w dx almost everywhere. Thus this continuous pairing
agrees with its volume representative and vanishes on differences
that are zero in Omega. No spurious boundary distribution is added.

For a boundary trace xi and any H^1 lift h define, bilinearly,

    Lambda_z(xi)=<f_sep,h>
                  +int grad z.grad h-k^2 int z h.       (7.4)

The weak equation makes this independent of the lift. A bounded
trace lifting therefore places Lambda_z in H^-1/2 of the complete
boundary. Here ccec proof section 0.1 supplies the trace and lifting
theorem on the smooth bounded shell. Its standard normal-trace
theorem requiring Delta z in L^2 is NOT applied to this H^-1
source; (7.4) is the direct generalized construction with the
full H^1 source functional. It is the full shell-outward conormal.
With h=bar p,
the second term in (7.4) is zero because L bar p=0 and z has zero
trace. The exact sign is

    <partial_nu+ z,bar p>_Gamma+
      -<partial_nu- z,bar p>_Gamma-
       =delta_A^2>0.                                   (7.5)

Thus the new positive annihilator DOES have its claimed domain
and positive plane value. That value is exactly paid by a
nonzero two-wall complementary response. An independent restriction
forcing the left side of (7.5) to vanish or be nonpositive is the
first unpaid implication for original-pair exclusion. Neither
orthogonality to E nor the stronger phase orthogonality in (7.1)
provides that restriction.

## 8. MAIN04/C2/MAIN07: full wall matrix and strict nuclear fee

This section concerns any ONE original smooth obstacle, its connected
own exterior, its actual coefficient-one total field U, and its
complete source q. It does not identify fields on hidden common
fluid. On its wall put

    Q=|q|, j=Im(bar q grad_Gamma q), j.nu=0.

Consider X_epsilon=X_base+c H_epsilon with
H_epsilon=Im(bar U grad U)/(k(|U|^2+epsilon^2)), fixed smooth real
base and scalar a, and fixed smooth c>=0. The complete coefficients
of the geometric current, as checked in accepted 84c2 proof part 1,
are

    M=2sym DX+(a-div X)Id,
    W=k^2(div X-a)-Delta a/2.                            (8.1)

The full negative budget uses grad bar U M_- grad U+W_-|U|^2,
as well as its nonnegative complete original-wall term. A wall
layer can be counted only where it lies in the retained budget
domain. This condition is automatic for the intended c=1-eta
when eta=1 near the closure of the excluded collar. The hypothetical
c=1 whole-wall assertion requires retained collars at every wall.

On a compact patch Q>=q0>0 use own-fluid normal distance n>=0.
The zero trace and Helmholtz equation give

    U=nq-(H_Gamma/2)n^2 q+O(n^3).

The second coefficient is a REAL multiple of q. It follows that
the tangential current is n^2 j+O(n^3) and the normal current is
O(n^3). With v=j/Q^2 and b_epsilon=n^2Q^2/(n^2Q^2+epsilon^2),

    (H_epsilon)_T=b_epsilon v/k+O(n b_epsilon),
    partial_n(H_epsilon)_T=b_epsilon' v/k+O(1),
    b_epsilon'=2n Q^2 epsilon^2/(n^2Q^2+epsilon^2)^2.

Tangential derivatives and partial_n(H_epsilon)_nu are uniformly
bounded. In the normal expression differentiate its smooth O(n^3)
numerator divided by n^2Q^2+epsilon^2. All coefficient and denominator
corrections are bounded because n b_epsilon'<=1/2. Hence

    M=(c b_epsilon'/k)(nu tensor v+v tensor nu)+O(1),
    W=O(1).                                            (8.2)

The singular matrix has zero trace, so its normal/tangential mixed
strain does not create a singular divergence or scalar potential.

For a tangential vector b, the matrix nu tensor b+b tensor nu has
eigenvalues |b|,-|b|,0 and nu.M_-nu=|b|/2. Negative parts are
Lipschitz in Frobenius norm: in eigenbases of A and B,

    ||f(A)-f(B)||_F^2
      =sum_ij |f(lambda_i)-f(mu_j)|^2 |u_i.v_j|^2
      <=sum_ij |lambda_i-mu_j|^2 |u_i.v_j|^2
       =||A-B||_F^2

for f(t)=(-t)_+. This is the needed finite-dimensional estimate;
no operator-convexity assertion is used. Since grad U=q nu+O(n),
the complete gradient density, including the collar Jacobian, is

    c b_epsilon' |j|/(2k)+O(n b_epsilon'+1).

Direct integration gives int_0^delta b_epsilon' ->1 and
int_0^delta n b_epsilon'<=pi epsilon/(2q0). The bounded scalar
density has vanishing integral as delta goes to zero. Thus the
double limit on each retained noncritical patch B is exactly

    lim_delta->0 lim_epsilon->0 N_epsilon(layer B)
                    =(1/(2k))int_B c|j|.               (8.3)

Exhaustion of the noncritical set yields a global LOWER bound by
the complete weighted wall integral. At q=0, j=0; uncontrolled
nearby costs are nonnegative. No global equality follows.

We next reconstruct the measured tensor, rather than assuming its
sign from the wall calculation. Let gamma=k/(16pi^2), and for a
real constant vector e use the outgoing mathematical derivative

    v_e=(e.grad-ik e.d)U.

Its wall value and conormal are

    v_e=(e.nu)q,
    partial_nu v_e=e_T.grad_Gamma q
                    -H_Gamma(e.nu)q-ik(e.d)q.

Its far field is ik[e.(omega-d)]F. Outgoing Green energy with the
fluid inner normal -nu gives

    gamma k^2 int_S2 [e.(omega-d)]^2 |F|^2
       =int_Gamma (e.nu)(e.j)
                     -k(e.d)int_Gamma(e.nu)|q|^2.       (8.4)

The curvature term is real. The accepted original-force calibration
edce6d1507222d53 proof (3.7) is

    Q_force=int_Gamma nu|q|^2
       =2gamma k int_S2(omega-d)|F|^2.

Substituting it into (8.4) and polarizing the REAL vector e gives

    C_F=int_Gamma sym(nu tensor j)
       =gamma k^2 int_S2
                    (omega tensor omega-d tensor d)|F|^2. (8.5)

Here sym includes the factor 1/2. This exactly agrees with C2c.41
and MAIN07; it also checks the source term that would otherwise
give the wrong sign.

Write P=Id-d tensor d and a_*=k Fgap>0. Then

    d.C_F.d=-a_*, A_perp=P C_F P>0 on d-perp,
    tr C_F=0, tr A_perp=a_*.

Positivity is strict: nonzero continuous actual F is nonzero on
an open spherical patch, and (e.omega)^2 cannot vanish there for
a nonzero transverse e. Thus C_F has two positive eigenvalues
and precisely one negative eigenvalue -r_F.

For its real unit negative eigenvector e, tangency of j gives

    2r_F=-2int (e.nu)(e.j)
       <=int 2|e.nu|sqrt(1-(e.nu)^2)|j|
       <=int|j|.                                       (8.6)

Equivalently each sym(nu tensor j) has nuclear norm |j| and
||C_F||_*=2r_F. This reconstructs the sharper C2 wall fee.
Already e=d in (8.4) yields int|j|>=2k Fgap, improving
MAIN04's valid but weaker factor-one estimate.

For m=P C_F d, the block form [[A_perp,m],[m^T,-a_*]]
and the negative eigenvalue equation give

    r_F=a_*+m^T(A_perp+r_F Id)^-1 m,
    r_F>=sqrt(a_*^2+|m|^2)>=a_* .                       (8.7)

Indeed lambda_max(A_perp)<=tr A_perp=a_*, so the inverse
quadratic is at least |m|^2/(a_*+r_F). No nonzero m assumption
is needed; the improvement is strict when m!=0.

MAIN07 adds a valid strictness at the compact original wall.
The exact nonnegative deficit is

    Delta_Gamma=int|j|-2r_F
      =int[|j|+2(e.nu)(e_T.j)]
      >=int[1-2|e.nu|sqrt(1-(e.nu)^2)]|j|.              (8.8)

At a maximum of the height e.x on the compact wall, |e.nu|=1.
There is an open patch O where |e.nu|>sqrt(3)/2. The bracket
in (8.8) is then greater than 1-sqrt(3)/2. The current j cannot
vanish on a whole open patch: a smaller patch has q!=0, and
j=0 would make its phase constant, contradicting the full
own-exterior Cauchy/source argument of Section 1. Consequently
int_O|j|>0 and

    Delta_Gamma>0.                                     (8.9)

Combining the layer, tensor and strictness gives exactly

    c=1 on the counted whole wall:
      liminf N_epsilon
         >=r_F/k+Delta_Gamma/(2k)>r_F/k>=Fgap,
    c=1-eta:
      liminf N_epsilon
         >=r_F/k+Delta_Gamma/(2k)
                       -(1/(2k))int_Gamma eta|j|.       (8.10)

The subtraction has no independently established smallness. The
two original walls have the SAME C_F,r_F but different currents
and positive deficits. Their costs have the same sign. None
of (8.3)--(8.10) is an original-pair contradiction or a fee
proved for all other connection architectures.

## 9. MAIN05 section 4: fixed angular scalar repair, with errors

Assume the stated ACTUAL rank-two zero curve has a compact
positive-length subsegment K lying strictly in retained own fluid,
away from walls and the excluded Omega, and c>=c0>0 in a tube.
No such curve is inferred here from CB topology or a source jet.
Use a smooth arclength tube frame on a shorter segment:

    U(s,x,y)=ell_s(x,y)+O(r^2), r=sqrt(x^2+y^2).

The real-linear transverse map ell_s has rank two. Let Sigma_s be
the covariance of its real and imaginary gradients; its least
eigenvalue m(s)>0 is uniformly bounded below on K. Its radial
amplitude Q_s(phi)=|ell_s(cos phi,sin phi)|^2 satisfies Q_s>=m(s).

A pointwise real singular-value decomposition and constant complex
rotation put ell_s=a x+i sigma b y, a,b>0 and sigma=+/-1. This is
only a pointwise calculation; no smoothly diagonalizing SVD frame
is assumed. Its phase is sigma h(phi), with

    h'=ab/(a^2 cos^2 phi+b^2 sin^2 phi)>0,
    Hess h=r^-2 [[0,-h'],[-h',h'']].

For the unregularized vector alpha/k, the principal transverse
block of 2sym DH-(div H)Id is

    sigma/(kr^2) [[-h'',-2h'],[-2h',h'']].

The longitudinal leading entry is -sigma h''/(kr^2). On the
curve the actual gradient has no longitudinal component. This
uses the complete three-dimensional matrix.

Permit precisely the announced singular scalar repair

    a_epsilon=A(s,phi)/(kr^2)

on K epsilon<r<delta, with FIXED smooth real periodic A and any
smooth regularization inside its O(epsilon) core, and a fixed outer
cutoff. Smooth background scalar terms may be added. Put

    L_s(phi)=c(s,0)sqrt(h''^2+4h'^2)>0,
    B_perp=A Id_2+c(s,0)sigma[[-h'',-2h'],[-2h',h'']].

The leading transverse eigenvalues are A+L_s and A-L_s; the
longitudinal one is A-c(s,0)sigma h''. In the polar frame let
Sigma_s(phi) be the rotation of Sigma_s. The exact leading
gradient coefficient is

    tr[Sigma_s(phi)(B_perp)_-]/(kr^2)
       >=m(s)(L_s-A)_+/(kr^2).                          (9.1)

For the scalar part, radial differentiation has the POSITIVE sign

    Delta_perp[A(phi)/(kr^2)]=(A''+4A)/(kr^4).

The full scalar coefficient in (8.1) is therefore
- (A''+4A)/(2kr^4) at highest order, so its NEGATIVE part costs

    Q_s(phi)(A''+4A)_+/(2kr^2).                         (9.2)

The k^2(div X-a) term is only order r^-2 before multiplication
by |U|^2 and cannot cancel this logarithmic coefficient.

Here are integrated error bounds paying this formal expansion.
In a smooth tube,

    |U|^2=r^2 Q_s(phi)+O(r^3),
    covariance(grad Re U,grad Im U)
           =diag(Sigma_s(phi),0)+O(r).

Frame curvature, higher Taylor terms, derivatives of c and
smooth background coefficients contribute O_A(1/r)+O_A(1) to
M. The regularized phase vector differs in strain from the
unregularized actual one by O(epsilon^2/r^4), because rho is
comparable to r. The Frobenius estimate from Section 8 turns
these into the same order errors in the negative density. Their
annular integrals are uniformly bounded:

    int_(K epsilon)^delta r*(1/r)dr=O(1),
    int_(K epsilon)^delta r*epsilon^2/r^4 dr=O(K^-2).

For Delta a, curved-frame and s derivatives have orders O_A(r^-3)
and O_A(r^-2). After multiplication by |U|^2 they cost O_A(1/r)
and O_A(1), also integrable. The phase regularization error in
k^2 div X contributes O(epsilon^2/r^2) after that multiplication;
its integral is bounded and tends to zero. Scalar negative parts
are scalar 1-Lipschitz, so sign-changing A''+4A causes no loss.
The tube Jacobian is r(1+O(r)); its error is likewise integrable.

Consequently the counted annulus has its logarithmic coefficient
given by the integral in s and phi of

    (1/k){tr[Sigma_s(phi)(B_perp)_-]
                   +Q_s(phi)(A''+4A)_+/2},             (9.3)

with an O_A(1) error uniform in epsilon. All arbitrary core and
remaining full-budget costs are nonnegative and need not be
discarded or estimated from above for this lower bound.

At each s write ell_s=int_0^(2pi) L_s(phi)dphi>0 and
a0_s=int_0^(2pi) A(s,phi)dphi. By (9.1), Q_s>=m(s),
periodicity int A''=0, and int f_+>=(int f)_+,

    int [m(s)(L_s-A)_+ +Q_s(A''+4A)_+/2]
      >=m(s)[(ell_s-a0_s)_+ +2(a0_s)_+]
      >=m(s)ell_s>0.                                   (9.4)

The last inequality follows for a0_s<=0, 0<=a0_s<=ell_s,
and a0_s>=ell_s separately. Compactness gives a positive
integrated coefficient on K, independent of the chosen fixed A.
The error constant may depend on A and its fixed derivatives.
Thus

    N_epsilon>=C log(1/epsilon)-C_A, C>0.               (9.5)

This checks MAIN05 section 4 including all matrix/scalar signs.
For the isotropic model U=a(x+i y), fixed c and A=0, (9.3)
integrates to 4pi c a^2/k per unit length, agreeing with MAIN05.
Allowing A to vary with epsilon or with the logarithmic radial
scale is outside (9.5). Changing the vector architecture is
also outside its scope.

The fixed-angular scalar sign repair therefore fails to remove
the logarithmic fee of THIS actual phase-vector implementation:
making its gradient matrix nonnegative transfers cost into
-Delta a/2. This is a scoped sign-method conclusion, not a
general impossibility theorem for legal multipliers.

## 10. Natural proof boundary and concrete remaining input

The new E2 object, at its strict-nested original-pair entrance,
withstands this exposed reconstruction: complete angular
amplitude source, measurable pullback regularity, p notin E+T,
fixed-pair positive closure gap, positive continuous phase
density, bounded infinite ANGULAR Gram inverse, and bounded
H^-1 separator with full conormal. No native acceptance is
claimed by this report.

The first unpaid implication is now especially concrete.
For the constructed psi, f_sep and complementary z, one needs
a NEW actual-two-wall restriction on

    Lambda_sep=<partial_nu+ z,bar p>_Gamma+
                    -<partial_nu- z,bar p>_Gamma-,

strong enough to conflict with its exact value delta_A^2>0.
The full geometric budget version still lacks its independent
upper estimate on the complete signed source remainder K_j;
none of the wall/vortex LOWER costs supplies it.

A concrete next input not consumed by the Gram/closure proof
is the pair of original-q/r Green response equations with the
NEW explicit load g=bar f_sep, retaining the whole inner-wall
outgoing correction and both generalized conormals of (7.3).
The free backward coefficient is then int p g=delta_A^2.
The accepted complete compatible-source mechanism predicts its
payment by the original-wall correction, so this cannot be
reused as a free contradiction. Any useful next step must use
the additional all-phase cancellation P_T psi=0 to constrain
that retained response, rather than deleting it. This names
both the unused concrete test and the new implication it would
have to pay.

No general N/X/CB/SC target closes here. The scalar-repair method
has the precise failure (9.5); the source-separation approach
has the precise unpaid response (7.5). All other architectures
and all actual source/critical/hidden-fluid terms remain in scope.
