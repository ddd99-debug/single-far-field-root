Run_id: 20260908T161237Z_7ea38c097988. Statement: Fix k>0, d in S^2 and the coefficient-one incident wave exp(ik d dot x).
Let alpha,beta be the first and second positive zeros of spherical j_1,
r_*=alpha/k and R_*=beta/k. Fix nonparallel omega_1,omega_2 in S^2 such that
the exterior normal load g_* of the physical closed sphere S_(R_*) obeys

    Im(conjugate(g_*(R_*omega_1)) g_*(R_*omega_2)) != 0.

For R near R_* and epsilon>0, remove the two open geodesic disks of physical
radius epsilon, centered at R omega_i, from S_R. Let U_(R,epsilon) be its
exact finite-energy Dirichlet-screen total field with that incident wave
and an outgoing scattered part.

There exist h>0, rho>0 and epsilon_0>0 such that

    0 < r_*-h < r_*+h < R_*-rho,

and, for every real R with |R-R_*|<rho and every 0<epsilon<epsilon_0, some
direction theta_(R,epsilon) satisfies

    U_(R,epsilon)(r theta_(R,epsilon)) != 0
    for every r in [r_*-h,r_*+h].                         (1.1)

Consequently there is no nonempty open Omega with

    B_(r_*-h) subset Omega,
    closure(Omega) subset B_(r_*+h),
    U_(R,epsilon)=0 on the whole boundary of Omega.       (1.2)

No regularity or radial graph property of Omega is assumed. R may equal
R_* exactly; there is no prescribed relation between R-R_* and epsilon,
nor any bound assumed on the effective resonant amplitude. For each fixed
(R,epsilon) in this neighborhood, sufficiently thin smooth physical
thickening preserves (1.1)-(1.2), with thickness chosen last. No uniform
thickness rate is claimed.

This theorem concerns this two-window family and concentric sandwich. It
does not quantify over arbitrary original obstacles or arbitrary closed
zero components. A screen itself is not an admissible smooth obstacle;
the last assertion uses the complete physical thickening proof.. Proof:
# Uniform two-parameter neighborhood of the second radial pole

Root author candidate, 2026-09-09. Not yet independently verified. This text
combines complete mathematical inputs, not their status labels. The original
unrestricted obstacle uniqueness problem remains unresolved.

## 1. Exact proposed statement

Fix k>0, d in S^2 and the coefficient-one incident wave exp(ik d dot x).
Let alpha,beta be the first and second positive zeros of spherical j_1,
r_*=alpha/k and R_*=beta/k. Fix nonparallel omega_1,omega_2 in S^2 such that
the exterior normal load g_* of the physical closed sphere S_(R_*) obeys

    Im(conjugate(g_*(R_*omega_1)) g_*(R_*omega_2)) != 0.

For R near R_* and epsilon>0, remove the two open geodesic disks of physical
radius epsilon, centered at R omega_i, from S_R. Let U_(R,epsilon) be its
exact finite-energy Dirichlet-screen total field with that incident wave
and an outgoing scattered part.

There exist h>0, rho>0 and epsilon_0>0 such that

    0 < r_*-h < r_*+h < R_*-rho,

and, for every real R with |R-R_*|<rho and every 0<epsilon<epsilon_0, some
direction theta_(R,epsilon) satisfies

    U_(R,epsilon)(r theta_(R,epsilon)) != 0
    for every r in [r_*-h,r_*+h].                         (1.1)

Consequently there is no nonempty open Omega with

    B_(r_*-h) subset Omega,
    closure(Omega) subset B_(r_*+h),
    U_(R,epsilon)=0 on the whole boundary of Omega.       (1.2)

No regularity or radial graph property of Omega is assumed. R may equal
R_* exactly; there is no prescribed relation between R-R_* and epsilon,
nor any bound assumed on the effective resonant amplitude. For each fixed
(R,epsilon) in this neighborhood, sufficiently thin smooth physical
thickening preserves (1.1)-(1.2), with thickness chosen last. No uniform
thickness rate is claimed.

This theorem concerns this two-window family and concentric sandwich. It
does not quantify over arbitrary original obstacles or arbitrary closed
zero components. A screen itself is not an admissible smooth obstacle;
the last assertion uses the complete physical thickening proof.

## 2. Complete inputs needed by this synthesis

The full following proofs must accompany any native submission:

1. Exact pole-removed screen equation, uniform small-support coercivity,
   disk moment limit, noncritical finite epsilon^3 detuning exclusion,
   and fixed-screen smooth physical thickening (M16 and its full appendix).
2. Complete finite-point-jet phase-kernel classification for the reduced
   spherical transfer T, including the polar exceptions (M19).
3. Actual bounded dark moment bridge when detuning=o(epsilon^3) (M20).
4. Unbounded dark bridge under the same detuning with |t_n| tending to
   infinity (new unbounded-dark proof).
5. Complete critical bright bridge, including q=0 and phase-aligned limits
   (new critical-bright proof).

These inputs prove nonzero radial segments of fixed positive width along
every sequence in their stated regimes. In input 3, the nonzero segment
is the exact phase projection step in its full proof, even though its
main statement emphasizes the resulting exclusion of Omega. Each proof
uses estimates and compactness valid along arbitrary sequences; no
continuity of the detuning family in epsilon is required. Their complete
proofs are to be checked afresh with this statement.

The new argument below supplies the missing large-detuning case and the
two-parameter uniform quantifier; neither is inferred from a list of
nearby verdicts.

## 3. Large detuning relative to epsilon cubed

Take any sequence epsilon_j -> 0, R_j -> R_*, for which

    |R_j-R_*|/epsilon_j^3 -> infinity.                    (3.1)

Write delta=R-R_*, sigma=j_1(kR)/(k j_1'(kR))=delta+O(delta^2).
Let E_R t=sqrt(C_R) theta dot t, C_R=3/(4 pi R^2), and let V have columns
sqrt(C_*) omega_i. In the exact pole-removed notation,

    (sigma I+M)t=b,  h=S(g_R-E_Rt),
    M/epsilon^3 -> kappa V V^T,
    b/epsilon^3 -> kappa Vg,
    U(r theta)=j_1(kr) E_Rt/[k j_1'(kR)] + P_R^reg h.     (3.2)

Here g=(g_1,g_2)^T, g_i=g_*(R_*omega_i), and kappa>0 is the constant-load
disk moment. The uniformity in R follows from removing the l=1 pole
before applying the disk limit. Since M/sigma ->0, finite-dimensional
inversion gives

    t ->0,
    (sigma/epsilon^3)t -> kappa Vg.                      (3.3)

There is no omitted dark contribution: (3.3) is the full three-vector
equation and the inverse tends to the identity in operator norm.
The smooth load g_R-E_Rt tends to g_*. Coercivity and the constant-load
disk limit give a uniformly bounded family of measures

    nu_epsilon=h dS/epsilon^3
        -> mu=kappa(g_1 delta_(omega_1)+g_2 delta_(omega_2))

on the unit sphere. Its total variation is bounded by the same estimate
||S f||_1 <= C epsilon^3 ||f||_infinity. Mixed kernel convergence implies

    W_epsilon=P_R^reg h/epsilon^3 -> W_0

in every fixed inner C^m norm. On r=r_*, W_0=R_*^(-2)T mu, where
T_l=j_l(alpha)/j_l(beta) for l!=1 and T_1=0.

Define the real rescaling of the resonant angular coefficient

    Y_epsilon=(sigma/epsilon^3) E_Rt/[k j_1'(kR)].

It tends to Y_0=kappa E_* Vg/[k j_1'(beta)]. The real and imaginary
coefficient vectors of Y_0 are independent: the real 3-by-2 matrix V
is injective, and the real and imaginary parts of g are independent by
the prescribed imaginary cross product. Moreover, up to a common real
nonzero constant,

    Y_0(omega_1)=g_1+q g_2,
    Y_0(omega_2)=q g_1+g_2,   q=omega_1 dot omega_2 in (-1,1).

Both values are nonzero. If either vanished, the two nonzero g_i would
be real-proportional; for q=0 this is immediate as well. Thus mu is a
nonzero atomic distribution supported away from the zeros of Y_0. The
complete finite-jet classification entails

    Im(conjugate(Y_0) W_0(r_* dot)) is not identically zero. (3.4)

Choose a direction where (3.4) is nonzero. C^1 convergence gives one
fixed positive half-width h along this sequence on which the analogous
residual remains nonzero. The exact equation is

    U = j_1(kr)(epsilon^3/sigma)Y_epsilon + epsilon^3 W_epsilon.

Since epsilon^3/sigma is real, its first term cancels exactly on taking
Im(conjugate(Y_epsilon) U). Thus U has no zero on the whole chosen radial
segment. Both signs of delta are covered; sigma is nonzero eventually
by (3.1). This proves the needed sequential large-detuning assertion.

## 4. Exhaustion of all simultaneous sequences

Let epsilon_j ->0 and R_j ->R_* be arbitrary. After passing to a
subsequence, s_j=(R_j-R_*)/epsilon_j^3 converges in the extended real line.

If |s_j| ->infinity, section 3 gives a nonzero radial segment of a fixed
positive half-width for all sufficiently large j in this subsequence.

If s_j ->s finite and

    s not in {0,-kappa C_*(1+q),-kappa C_*(1-q)},

the full noncritical synchronous proof gives such a segment.

If s is either negative critical bright value, the full critical-bright
proof gives such a segment, including q=0 when these two values coincide.

If s=0, the exact reflection in P=span(omega_1,omega_2) makes M_Pn=0.
The positive definite limiting planar block and sigma/epsilon^3 ->0
give bounded t_P and convergence V^T t_P ->g. The scalar normal amplitude
tau therefore has, on a further subsequence, either a bounded modulus or
modulus tending to infinity. In the bounded case, the full bounded-dark
moment proof gives the segment. In the divergent case, the complete
unbounded-dark proof gives it. These alternatives exhaust arbitrary
oscillations as well; no claim that the entire original amplitude
sequence falls into one alternative is needed.

Hence every simultaneous sequence has a subsequence along which a
radial nonzero segment has a fixed positive half-width, independent of
the selected index. Its direction may vary with that index.

## 5. A single neighborhood and width

Fix initially a positive width h_bar smaller than both r_*/2 and
(R_*-r_*)/4, and a radius interval avoiding all other angular poles.
Suppose the claimed uniform triple (h,rho,epsilon_0) did not exist.
For each integer j choose bounds h_j<=min(h_bar,1/j),
rho_j<=min((R_*-r_*)/4,1/j) within that interval, and epsilon_j^max<=1/j.
The negation then supplies R_j,epsilon_j with

    |R_j-R_*|<rho_j,   0<epsilon_j<epsilon_j^max,

such that every radial segment of half-width h_j about r_* contains a
zero of U_(R_j,epsilon_j). Indeed the desired property is exactly the
existence of at least one direction whose entire closed segment is
nonzero. Thus epsilon_j ->0 and R_j ->R_*.

Section 4 supplies a subsequence and a fixed h'>0 on which a direction
with a nonzero segment of half-width h' exists for every sufficiently
large selected j. Since h_j<h' eventually, its subsegment of half-width
h_j is also nonzero, a contradiction. We obtain some uniform h,rho,
epsilon_0; shrinking these constants as necessary imposes the explicit
inequality in section 1 and disjointness of the windows.

Any Omega in (1.2) has a first exit along the nonzero radial segment:
its inner ball inclusion and outer compact containment force a boundary
point between the two radial bounds. This contradicts the whole-boundary
zero condition and proves the stated consequence without smoothness of
Omega. Finally, for each fixed pair (R,epsilon), continuity gives a
positive minimum of the physical |U| on its compact nonzero segment.
The complete fixed-screen thickening convergence theorem preserves this
minimum for sufficiently small thickness. This proves the last assertion
and completes the candidate's claimed uniform scope.

## 6. Original goal boundary

This candidate fills all relative detuning and amplitude scales of the
specified two-window family near this isolated radial pole. It does not
rule out a zero surface outside the concentric sandwich, a different
window geometry, an independently moving outer wall, a separated zero
component enclosing old obstacle material, or a general rational closed
crossing replacement. None is assumed impossible. No distinct physical
same-far-field pair has been realized, and the original Goal remains
active and unresolved.


# Dependency appendix: Actual bounded-dark moment bridge

# Bounded dark resonances: a finite-moment compactness bridge

FROZEN COMPLETE AUTHOR CANDIDATE. This is new actual screen mathematics, not an
assumed moving-wall expansion. It depends on the separately supplied exact
off-zero finite-jet phase theorem. Original unrestricted Goal unresolved.

## 1. Complete scoped statement

Use the exact fixed k,d coefficient-one plane wave, two nonparallel window
centers omega_1, omega_2, and second j1 radius R_* of the synchronous-pole
theorem. Assume Im(conj(g_1)g_2)!=0 at R_*, with r_* the first j1 radius.
Let R_epsilon tend to R_*, and let the exact effective vector t_epsilon
solve that theorem's pole-removed equation, including at R=R_* itself.
Assume

    (R_epsilon-R_*)/epsilon^3 -> 0,
    sup_(small epsilon) |t_epsilon| < infinity.              (1.1)

Then there exist h>0 and epsilon_0>0, with 0<r_*-h<r_*+h<R_*,
such that for every 0<epsilon<epsilon_0 the field excludes every nonempty open
whole-zero-boundary domain Omega of the exact screen field satisfying

    B_(r_*-h) subset Omega,
    closure(Omega) subset B_(r_*+h).                        (1.2)

No regularity of Omega or rate/series expansion of R_epsilon or t_epsilon
is assumed. For each epsilon the exclusion persists for sufficiently thin
smooth physical thickenings, thickness chosen last. This does not assume
or prove a simultaneous moving-outer-wall expansion. It does not cover an
unbounded effective amplitude t_epsilon or off-center closed domains not
satisfying (1.2).

In particular it applies to every noncritical dark regime
(R_epsilon-R_*)/epsilon^5 -> s_5 != -c_5 from the synchronous-pole theorem,
and to R_epsilon=R_*. It also applies at a more finely tuned detuning if
the explicitly required boundedness actually holds there.

## 2. Exact foundations and the limiting incident constraint

We use the complete synchronous-pole proof's notation and identities:

    h_epsilon=S_(R,epsilon)(g_R-E_R t_epsilon),
    (sigma_R I+M_(R,epsilon))t_epsilon=b_(R,epsilon),
    M/epsilon^3 -> kappa V V^T,
    b/epsilon^3 -> kappa V g,
    U(r theta)=j_1(kr) A_epsilon(theta)+P_R^reg h_epsilon,
    A_epsilon=E_R t_epsilon/[k j_1'(kR)].                  (2.1)

The restricted regular operator A_R is uniformly coercive after removing
the pole. Its rescaled principal form on each disk tends to 2|D|; the
remaining operator is uniformly L2 bounded. These identities and estimates
hold at the pole, by the finite-rank compatible formulation.

By (1.1), sigma_R/epsilon^3 ->0. Along any convergent subsequence of bounded
t_epsilon with limit t_0, the matrix equation gives

    V V^T t_0=Vg, hence V^T t_0=g.                         (2.2)

The last implication uses injectivity of the real 3-by-2 matrix V with
nonparallel columns. Consequently Y(theta)=E_(R_*)(theta)t_0 satisfies
Y(omega_i)=g_i. Its real and imaginary coefficient vectors are independent:
otherwise all its values would lie in one real line in C, contrary to the
assumption on g_1,g_2. Neither source point is a zero of Y. The same is true
after division by the real nonzero constant k j_1'(kR_*), as used for the
limit of A_epsilon.

## 3. A finite nonvanishing jet of the actual screen load

The closed-sphere normal derivative g_R is real analytic in theta, with
uniform smooth dependence on R near R_*. It is never a pure degree-one
function. Here is a direct check, avoiding a genericity assumption. The
incident spherical average is j_0(kr), so the average total field outside
the sphere is

    j_0(kr)-j_0(kR) h_0^(1)(kr)/h_0^(1)(kR).

Its normal derivative at R is

    -ik/[(kR)^2 h_0^(1)(kR)] != 0,                        (3.1)

by the spherical Wronskian. This is a nonzero degree-zero coefficient.
More generally the degree-l coefficient of g_R is proportional to
(2l+1)i^l k/[ (kR)^2 h_l^(1)(kR) ]; the fixed-argument large-order Hankel
asymptotics give faster-than-exponential decay. This proves the asserted
analyticity and uniform derivative bounds on a compact R interval.

Pull each sphere back to the unit sphere, and write

    f_epsilon(theta)=g_R(R theta)-E_R(theta)t_epsilon.

For every t in a fixed compact ball containing all t_epsilon, the analytic
function g_(R_*)-E_(R_*)t is not identically zero by (3.1). It therefore
has a finite nonzero jet at either prescribed center (one center suffices).
Compactness of that t ball and continuity of each fixed derivative give
an integer J and c>0 for which

    max_(i, |alpha|<=J) |c_(epsilon,i,alpha)| >= c,

for all small epsilon. Here c_(epsilon,i,alpha) are the Taylor coefficients
of f_epsilon in physical geodesic normal coordinates at R omega_i; the
choice of local tangent frame is fixed. All higher fixed derivatives are
uniformly bounded. Put

    L_epsilon=max_(i, |alpha|<=J)
                   epsilon^|alpha| |c_(epsilon,i,alpha)|.

For epsilon<1, L_epsilon>=c epsilon^J>0. On the rescaled disk |y|<1,
with Theta_(epsilon,i)(y)=Exp_(omega_i)((epsilon/R)y),

    f_epsilon(Theta_(epsilon,i)(y))/L_epsilon
       =sum_(|alpha|<=J) p_(epsilon,i,alpha)y^alpha + o(1),
    p_(epsilon,i,alpha)=epsilon^|alpha| c_(epsilon,i,alpha)/L_epsilon.
                                                               (3.2)

The error tends to zero in every fixed smooth norm by Taylor's theorem,
the uniform derivative bounds, and L_epsilon>=c epsilon^J. The coefficient
vectors are bounded and have maximum modulus one. Along any sequence a
subsequence converges to a pair of polynomials P_i, degree at most J, not
both zero. This remains true even if the center loads vanish to a rate
without a power-series expansion in epsilon.

## 4. Uniform disk inversion for these normalized polynomial loads

Set, on each window,

    H_(epsilon,i)(y)=h_epsilon(R Theta_(epsilon,i)(y))
                                      /(epsilon L_epsilon).

The regular coercivity and the bound |f_epsilon|<=C L_epsilon on the
windows give q_0(h_epsilon)<=C epsilon^3 L_epsilon^2. Thus the zero-extended
H_(epsilon,i) are uniformly bounded in the flat supported H^(1/2) spaces.
The same rescaled variational proof as for the constant loads applies to
(3.2): the only requirement on the right side is its convergence on the
rescaled disks. The L2-bounded regular remainder contributes O(epsilon)
relative to the principal scale; metric errors and inter-window tails
vanish by the exact fractional form. Hence, along the above subsequence,

    H_(epsilon,i) weakly -> H_i,
    2|D| H_i=P_i on the unit disk, H_i=0 outside it.         (4.1)

In particular every polynomial moment converges, and the L1 norms are
bounded. At least one moment of degree at most J of these limiting fields
is nonzero. Otherwise

    sum_i integral H_i conjugate(P_i)=0,

whereas (4.1) makes this sum the strictly positive real energy of the
nonzero pair H_i. Invertibility of 2|D| and the nonzero polynomial pair
justify strict positivity. A compactness contradiction makes the lower
bound uniform over all the normalized coefficient vectors in (3.2).

## 5. Extract a nonzero finite jet without assuming an aperture expansion

The exact physical area form is epsilon^2 j_(epsilon,i)(y)dy, with
j_(epsilon,i)->1 smoothly. Define

    m_(epsilon,i,alpha)=integral y^alpha H_(epsilon,i)(y)
                                      j_(epsilon,i)(y) dy,
    M_epsilon=max_(i, |alpha|<=J)
                  epsilon^|alpha| |m_(epsilon,i,alpha)|/alpha!.

Section 4 gives M_epsilon>=c' epsilon^J, while all unweighted moments
and L1 norms are uniformly bounded. Put

    a_epsilon=epsilon^3 L_epsilon M_epsilon>0,
    nu_epsilon[psi]=(1/a_epsilon)
              integral_(S_R) h_epsilon(R theta) psi(theta) dS_R.

Taylor-expand the smooth test psi in the same physical normal coordinates.
One obtains

    nu_epsilon[psi]=sum_(i, |alpha|<=J)
       [epsilon^|alpha| m_(epsilon,i,alpha)/(alpha! M_epsilon)]
                        D_(i,R)^alpha psi(omega_i)+Rem_epsilon[psi],
    |Rem_epsilon[psi]|<=C epsilon ||psi||_(C^(J+1)).         (5.1)

Indeed the unnormalized Taylor remainder has size at most
C epsilon^(J+1) sum_i||H_(epsilon,i)||_1, and division by M_epsilon costs
at most C epsilon^-J. The coefficient vector displayed in (5.1) is bounded
with maximum modulus exactly one. The derivative functionals D_(i,R)^alpha
form a jet basis and depend continuously on R; at the distinct fixed
points they are linearly independent. Thus every sequence has a subsequence
for which nu_epsilon converges, in distribution against uniformly bounded
C^(J+1) tests, to a NONZERO finite-order distribution mu supported at the
two omega_i. Its order is at most J. The limits range over a compact set
of nonzero such jets separated from the zero coefficient vector.

In particular nu_epsilon is uniformly bounded as a functional on C^(J+1).
Its total variation need not be bounded. No total-variation assertion is
used when taking limits of the Poisson kernels or their derivatives.

## 6. Apply the exact off-zero finite-jet phase theorem

Let W_epsilon=P_R^reg h_epsilon/a_epsilon. The regular Poisson kernel is
smooth jointly in R and all variables on a fixed compact inner ball and
the source sphere, with every derivative. The distribution bound (5.1)
therefore implies, along a convergent subsequence of t and jet coefficients,

    W_epsilon -> W_0 in every fixed C^m inner norm.

On the inner sphere r=r_*, the exact limit is

    W_0(r_*theta)=(1/R_*^2) T mu(theta),
    T_l=j_l(alpha)/j_l(beta) for l!=1, T_1=0.               (6.1)

The real factor R_*^-2 is due to using physical surface area in nu and
unit-sphere delta distributions in T. Its value does not affect a phase
zero. The multiplier has adjacent ratios tending to rho and rho^-1,
rho=alpha/beta in (0,1).

By section 2, the limit A_0 of A_epsilon is a complex degree-one function
with independent real and imaginary parts, and A_0(omega_i)!=0 at both
points. The exact finite-jet phase theorem applies: a nonzero finite jet
at distinct nonantipodal points away from these two zeros cannot satisfy

    Im(conjugate(A_0) T mu)=0 on the whole sphere.           (6.2)

We require only this off-zero conclusion, not any assertion about jets
at the polar zeros. In fact the phase-matched polar dipole is a genuine
exception and does not occur at these centers, by (2.2).

All possible t limits and normalized jet coefficient limits here form a
compact set. For every member the continuous sphere function in (6.2) is
nonzero. Its sup norm therefore has a uniform positive lower bound. The
same compactness and (5.1) give a uniform bound on the radial derivatives
of Im(conjugate(A_epsilon) W_epsilon) near r_*.

It follows that some gamma>0 and h>0 work for all sufficiently small
epsilon: one can choose theta_epsilon with

    |Im(conjugate(A_epsilon(theta_epsilon))
                  W_epsilon(r theta_epsilon))|>=gamma

for every r in [r_*-h,r_*+h]. To see the fixed h explicitly, first obtain
sup at r_* at least 2gamma; then choose h smaller than gamma divided by
the uniform radial derivative bound, also inside (0,R_*).

## 7. The exact radial phase identity and physical conclusion

There is no estimate of an unknown resonant remainder here. The exact
identity (2.1), with real j_1(kr), gives

    a_epsilon^-1 Im(conjugate(A_epsilon(theta)) U(r theta))
        =Im(conjugate(A_epsilon(theta)) W_epsilon(r theta)).

The whole selected radial segment therefore has U!=0. If Omega obeyed
(1.2), the ray starting in its inner ball would have a first exit on its
topological boundary before leaving the outer ball. This contradicts the
nonzero field on that segment. No boundary regularity of Omega is needed.

For each fixed epsilon the previously supplied fixed-screen convergence
under smooth thickening approximates U uniformly on this compact segment.
Choose thickness sufficiently small compared with its positive minimum
|U|. The same obstruction then holds for that genuine admissible smooth
one-obstacle physical field. Thickness is chosen last and no uniform rate
or new moving-wall assertion is made.

The explicit noncritical epsilon^5 limits of the synchronous-pole proof
give bounded t, establishing the claimed examples of (1.1). For exactly
R=R_*, its planar limit is finite and its normal component tends to b_5/c_5,
also finite because c_5>0. The proof requires no selection of a numerical
radius or a floating-point scattering solution.

## 8. First remaining arrow

The bounded matched-load regimes previously missed by the atomic leading
measure can be attacked by this finite-moment normalization. The complete required finite-jet theorem and the synchronous-screen
foundations are supplied in the appendices for independent checking. An unbounded effective amplitude, a genuinely moving outer
wall, and non-sandwiched/off-axis closed zero domains remain outside the
statement. This proof neither constructs a second obstacle nor establishes
uniqueness for arbitrary original admissible pairs.




# Dependency appendix: Complete unbounded-dark proof

# Unbounded dark resonance: radiation control and a closed-node obstruction

Contract A_INDEPENDENT_RELAY_V1_20260908. A-only bounded independent author
candidate, completed 2026-09-09. No native verification is called by this subtask.
The original unrestricted obstacle problem remains open.

## 1. Exact statement

Fix \(k>0\), \(d\in S^2\), and the incident plane
\(p(x)=e^{ikd\cdot x}\), with coefficient one. Let \(\alpha,\beta\) be the
first and second positive zeros of the spherical Bessel function \(j_1\),
and set \(r_*=\alpha/k,\ R_*=\beta/k\). On the sphere \(S_R\) remove two
open geodesic disks of physical radius \(\varepsilon\), with fixed
nonparallel center directions \(\omega_1,\omega_2\).
The two closed window disks are disjoint for sufficiently small
\(\varepsilon\). Let \(U_\varepsilon\) be the exact finite-energy
Dirichlet screen total field for this screen, with the stated incident
plane and an outgoing scattered part.

Let \(g_R\) be the exterior radial derivative on \(S_R\) of the physical
closed-sphere total field. Assume
\[
 g_i=g_{R_*}(R_*\omega_i),\qquad
 \operatorname{Im}(\overline{g_1}g_2)\ne0.                 \tag{1.1}
\]
Write \(P=\operatorname{span}(\omega_1,\omega_2)\), and fix a unit normal
\(n\) to \(P\). Use the pole-removed effective vector \(t_\varepsilon\)
defined explicitly in Section 2, and write
\(t_\varepsilon=t_{P,\varepsilon}+\tau_\varepsilon n\).
Suppose
\[
 R_\varepsilon\longrightarrow R_*,
 \qquad \frac{R_\varepsilon-R_*}{\varepsilon^3}\longrightarrow0,
 \qquad |\tau_\varepsilon|\longrightarrow\infty.           \tag{1.2}
\]

**Theorem.** There exist \(h>0\) and \(\varepsilon_0>0\), with
\(0<r_*-h<r_*+h<R_*\), such that, for every
\(0<\varepsilon<\varepsilon_0\), there is a direction
\(\theta_\varepsilon\) for which
\[
 U_\varepsilon(r\theta_\varepsilon)\ne0
 \quad(r_*-h\le r\le r_*+h).                              \tag{1.3}
\]
In particular no nonempty open domain \(\Omega\) can satisfy
\[
 B_{r_*-h}\subset\Omega,\qquad
 \overline\Omega\subset B_{r_*+h},\qquad
 U_\varepsilon=0\text{ on all of }\partial\Omega.          \tag{1.4}
\]
No regularity of \(\Omega\), detuning series, or amplitude growth rate is
assumed. For each fixed sufficiently small \(\varepsilon\), (1.3) and
(1.4) persist for sufficiently thin smooth physical thickenings of the
screen, with thickness chosen last.

The proof also gives the explicit universal upper scale
\[
 |\tau_\varepsilon|\le C\varepsilon^{-5}.                 \tag{1.5}
\]
This includes any unbounded dark amplitude lying within its radiative
resonance width; it does not assume a noncritical detuning.

## 2. Exact foundations and notation

The complete pole-removal and uniform disk proofs are in
../resonant_shape_attack/SYNCHRONOUS_POLE_THEOREM.md. The exact finite-jet
classification used below is in
../resonant_shape_attack/derivatives_extension/FINITE_JET_KERNEL_CLASSIFICATION.md.
Their relevant hypotheses and formulas are repeated here; the present
proof supplies the new unbounded-amplitude estimates and normalization.

Choose a small real interval about \(R_*\) in which no other spherical
angular degree is resonant and \(j_1'(kR)\ne0\). With physical area measure
on \(S_R\), define the real orthonormal degree-one basis
\[
 e_j^R(R\theta)=\sqrt{C_R}\,\theta_j,\qquad
 C_R=\frac3{4\pi R^2},\qquad E_Rt=\sqrt{C_R}\,t\cdot\theta.
 \tag{2.1}
\]
The outgoing exterior DtN eigenvalues are
\[
 \tau_l^{\rm ext}(R)=k\frac{h_l^{(1)\prime}(kR)}{h_l^{(1)}(kR)}.
 \tag{2.2}
\]
The regular interface operator \(A_R\) has eigenvalues
\[
 k\frac{j_l'(kR)}{j_l(kR)}-\tau_l^{\rm ext}(R)\quad(l\ne1),
 \qquad -\tau_1^{\rm ext}(R)\quad(l=1).
 \tag{2.3}
\]
It is defined at \(R=R_*\). Decompose it as
\[
 A_R=C_R^{\rm op}-iJ_R,                                  \tag{2.4}
\]
where \(C_R^{\rm op}=\operatorname{Re}A_R\) is a real self-adjoint operator
and \(J_R=\operatorname{Im}T_R^{\rm ext}\) is a real smoothing operator
with strictly positive eigenvalues
\[
 j_l^{\rm rad}(R)
 =\frac1{kR^2|h_l^{(1)}(kR)|^2}>0.                        \tag{2.5}
\]
These eigenvalues and their fixed \(R\)-derivatives decay faster than any
power of \(l\), uniformly on the chosen interval. Thus its kernel and all
derivatives are uniformly smooth there.

The closed-sphere load has the uniformly smooth convergent expansion
\[
 g_R(R\theta)=\frac{-ik}{(kR)^2}
  \sum_{l\ge0}\frac{(2l+1)i^l}{h_l^{(1)}(kR)}
                  P_l(d\cdot\theta).                    \tag{2.5a}
\]
It follows by differentiating the usual closed-sphere radial solution
and using \(j_l'h_l^{(1)}-j_lh_l^{(1)\prime}=-i/(kR)^2\).
For \(kR\) in the fixed positive compact interval, the reciprocal Hankel
coefficients decrease faster than exponentially with \(l\). This proves
all smooth bounds on \(g_R\) and its dependence on \(R\) used below.

Let \(V_{R,\varepsilon}\) be the closure in \(H^{1/2}(S_R)\) of smooth
functions supported in the two open windows, extended by zero. If
\(B_{0,R}\) is the Laplace interface operator, whose eigenvalues are
\((2l+1)/R\), write \(q_{0,R}(v)=\langle B_{0,R}v,v\rangle\).
The following estimates are uniform in the chosen \(R\)-interval:
\[
 \|v\|_2^2\le C\varepsilon q_{0,R}(v),\qquad
 \operatorname{Re}\langle A_Rv,v\rangle
 =\langle C_R^{\rm op}v,v\rangle\ge\tfrac12q_{0,R}(v).
 \tag{2.6}
\]
Both \(A_R-B_{0,R}\) and \(C_R^{\rm op}-B_{0,R}\) are uniformly bounded on
\(L^2(S_R)\). Consequently the restrictions of \(A_R\) and
\(C_R^{\rm op}\) to \(V_{R,\varepsilon}\) have variational inverses.
Denote the first inverse by \(S=S_{R,\varepsilon}\).

Define
\[
 M=E_R^*SE_R,\quad b=E_R^*Sg_R,\quad
 \sigma_R=\frac{j_1(kR)}{k j_1'(kR)}
           =(R-R_*)+O((R-R_*)^2).
 \tag{2.7}
\]
The physical screen problem is exactly equivalent, including at the pole,
to
\[
 (\sigma_R I+M)t=b,\qquad
 h=S(g_R-E_Rt),\qquad E_R^*h=\sigma_Rt.                   \tag{2.8}
\]
Here \(h\) is its window trace, zero-extended to the sphere. The exact
interior field is
\[
 U_\varepsilon(r\theta)
 =j_1(kr)\frac{E_R(\theta)t}{k j_1'(kR)}
       +P_R^{\rm reg}h(r\theta),                          \tag{2.9}
\]
where \(P_R^{\rm reg}\) is the real interior Poisson operator with degree
one omitted. Its kernel is uniformly smooth, with all derivatives, on
fixed compact balls in \(B_{R_*}\), jointly with the source variable
and \(R\).

The matrix \(\sigma_RI+M\) is invertible for every real \(R\) in the
interval and sufficiently small positive \(\varepsilon\). The precise
positivity identity is, for every complex vector \(c\),
\[
 \operatorname{Im}(c^*Mc)=
 \langle J_RSE_Rc,SE_Rc\rangle>0\quad(c\ne0).              \tag{2.10}
\]
The bracket on the right is the real positive Hermitian quadratic form.
This follows by testing the variational equation and using (2.4)-(2.5).

The rescaled principal form for either inverse in (2.6) is \(2|D|\)
on the unit disk. Let \(\Psi_0,\Psi_1,\Psi_2\) be the real supported disk
solutions
\[
 2|D|\Psi_0=1,\qquad 2|D|\Psi_j=y_j\quad(j=1,2).
 \tag{2.11}
\]
Their relevant moments, by rotations and reflection of the disk, are
\[
 \int\Psi_0=\kappa>0,\quad
 \int\Psi_j=0,\quad \int y_j\Psi_0=0,\quad
 \int y_j\Psi_m=\kappa_1\delta_{jm},\quad\kappa_1>0.
 \tag{2.12}
\]
Positivity of \(\kappa,\kappa_1\) follows by pairing each equation with its
nonzero solution. The flat limit holds for convergent polynomial loads,
not only constant loads: rescaling the uniformly coercive exact
fractional form and using the \(L^2\)-bounded remainder gives this directly.

## 3. Reflection and boundedness of the planar amplitude

Reflection in \(P\) preserves each individual window, \(A_R\), and its
inverse \(S\). Degree-one functions with axes in \(P\) are even, whereas
\(e_n^R=\sqrt{C_R}\,n\cdot\theta\) is odd. Therefore
\[
 M_{P,n}=M_{n,P}=0                                       \tag{3.1}
\]
exactly. Write \(V\) for the \(3\)-by-\(2\) real matrix with columns
\(\sqrt{C_*}\omega_i\). The uniform constant-load disk limit gives
\[
 \varepsilon^{-3}M\longrightarrow\kappa VV^T,\qquad
 \varepsilon^{-3}b\longrightarrow\kappa Vg.               \tag{3.2}
\]
The restriction of \(VV^T\) to \(P\) is positive definite. Since
\(\sigma_R/\varepsilon^3\to0\), the exact planar block equation implies
\[
 t_P\longrightarrow t_P^0\in P\otimes\mathbb C,\qquad
 V^Tt_P^0=g.                                             \tag{3.3}
\]
In particular the planar amplitude is bounded independently of the dark
amplitude. No product of the latter with an approximate off-block entry
is being dropped: the off-block entries are exactly zero.

The scalar dark equation is
\[
 \tau=\frac{b_n}{\sigma_R+M_{nn}}.                        \tag{3.4}
\]

## 4. The exact \(\varepsilon^{10}\) dark radiation coefficient

Put \(v_\varepsilon=Se_n^R\). The load has size \(O(\varepsilon)\) on
the windows, since it vanishes at both centers. Equations (2.6) give
\[
 q_{0,R}(v_\varepsilon)=O(\varepsilon^5),\qquad
 \|v_\varepsilon\|_2=O(\varepsilon^3),\qquad
 \|v_\varepsilon\|_1=O(\varepsilon^4).                    \tag{4.1}
\]
For example, the right side of its energy equation is bounded by
\(C\varepsilon^2\|v_\varepsilon\|_2\); combining this with (2.6) proves
the first two estimates, and the window area gives the third.

The function \(v_\varepsilon\) is exactly odd under reflection in \(P\).
Since each window is itself preserved by that reflection,
\[
 \int_{\text{window }i}v_\varepsilon\,dS=0\quad(i=1,2).    \tag{4.2}
\]
In physical geodesic coordinates at \(R\omega_i\), with one tangent axis
chosen as \(n\), the disk limit with the linear load gives
\[
 v_\varepsilon(\operatorname{Exp}_{R\omega_i}(\varepsilon y))
       /\varepsilon^2
 \rightharpoonup (\sqrt{C_*}/R_*)\Psi_n(y).
 \tag{4.3}
\]
Here \(\Psi_n\) is the solution corresponding to the coordinate in
direction \(n\). The weak convergence is in the supported
\(H^{1/2}\) space, and all fixed moments converge.

Pull measures to the unit sphere by testing them on \(\psi(\theta)\).
Equations (4.1)-(4.3) show
\[
 \nu_\varepsilon[\psi]
 =\varepsilon^{-5}\int_{S_R}
          v_\varepsilon(R\theta)\psi(\theta)\,dS_R
 \longrightarrow D[\psi],\qquad
 D=\frac{\kappa_1\sqrt{C_*}}{R_*^2}
          \sum_{i=1}^2 D_n\delta_{\omega_i}.              \tag{4.4}
\]
The source-position convention is
\(\langle D_n\delta_\omega,\psi\rangle=n\cdot\nabla_{S^2}\psi(\omega)\).
There are two factors \(R_*^{-1}\) in (4.4): one from the physical
gradient of \(e_n^R\), the other from that of the unit-sphere test.

The convergence here is strong enough to apply smooth kernels uniformly:
\(\nu_\varepsilon\) is uniformly bounded in the dual of \(C^1(S^2)\),
and converges to \(D\) in the dual of \(C^2(S^2)\).
Indeed subtract the center value of a test on each window using (4.2).
The remaining first-order Taylor term is bounded by
\(\varepsilon\|\psi\|_{C^1}\), which with (4.1) gives the \(C^1\)-dual
bound. The second-order remainder after division by \(\varepsilon^5\)
is \(O(\varepsilon)\|\psi\|_{C^2}\); the first moments converge by (4.3).
This argument uses no bounded total variation for \(\nu_\varepsilon\).

Write \(\mathcal J_R(\theta,\omega)=J_R(R\theta,R\omega)\) for the
physical kernel expressed in unit directions. Its uniform smoothness
and (4.4) imply
\[
 \varepsilon^{-5}(J_Rv_\varepsilon)(R\theta)
 \longrightarrow (\mathcal J_*D)(\theta)
 \quad\text{in every fixed }C^m(S^2).                    \tag{4.5}
\]
Apply the same distribution bound to the second kernel variable. The
identity (2.10) then gives the exact positive limit
\[
 \frac{\operatorname{Im}M_{nn}}{\varepsilon^{10}}
 \longrightarrow c_{10}:=\langle\mathcal J_*D,D\rangle>0.
 \tag{4.6}
\]
To check the strict inequality, in an orthonormal real harmonic basis on
the unit sphere the quadratic form is
\[
 c_{10}=\frac1{R_*^2}
    \sum_{l,m}j_l^{\rm rad}(R_*)\,|D[Y_{lm}]|^2.
 \tag{4.7}
\]
The sum converges by smoothness and every weight is positive. The
distribution \(D\) is nonzero, since its two nonzero dipoles have distinct
supports. Completeness of harmonics for distributions makes at least one
coefficient nonzero. Thus \(c_{10}>0\), rather than merely nonnegative.

The complex bilinear symmetry of \(S\) gives
\(b_n=\int v_\varepsilon g_R\,dS\). The smoothness of \(g_R\), (4.2), and
(4.1) imply \(b_n=O(\varepsilon^5)\). Since \(\sigma_R\) is real,
(3.4) and (4.6) prove
\[
 |\tau|\le\frac{|b_n|}{\operatorname{Im}M_{nn}}
          \le C\varepsilon^{-5}.                         \tag{4.8}
\]
The estimate does not require locating the intervening real pole shifts.

## 5. Uniform control of the radiative load

Decompose the trace exactly as
\[
 h=h^0-\tau v_\varepsilon,\qquad
 h^0=S(g_R-E_Rt_P).                                      \tag{5.1}
\]
The load defining \(h^0\) has uniformly bounded smooth norms by (3.3).
Thus the constant-load energy estimate gives
\(\|h^0\|_1=O(\varepsilon^3)\), and
\[
 \|J_Rh^0\|_{C^m}=O(\varepsilon^3),\qquad
 \|J_Rv_\varepsilon\|_{C^m}=O(\varepsilon^5).              \tag{5.2}
\]
All these norms are for functions pulled back to the unit sphere.
Equations (4.8) and (5.2) yield
\[
 \|J_Rh\|_{C^m}\le C_m\quad\text{for every fixed }m.        \tag{5.3}
\]
The dark part \(J_Rv_\varepsilon\) is odd in \(P\); hence it vanishes
exactly at both window centers. At these centers
\[
 (J_Rh)(R\omega_i)=(J_Rh^0)(R\omega_i)=O(\varepsilon^3).   \tag{5.4}
\]
Only this radiative dark part vanishes exactly at the centers. The later
transformed total load has center values tending to zero, with no rate
asserted or needed.

## 6. A real invertible change of the two field components

Set \(T_\varepsilon=|\tau_\varepsilon|\), so \(T_\varepsilon\to\infty\),
and choose \(\zeta_\varepsilon\in S^1\) so that
\(\zeta_\varepsilon\tau_\varepsilon=T_\varepsilon\).
Define the constant real-linear map on complex numbers
\[
 Q_\varepsilon w
 =T_\varepsilon^{-1}\operatorname{Re}(\zeta_\varepsilon w)
       +i\operatorname{Im}(\zeta_\varepsilon w).           \tag{6.1}
\]
It is invertible with positive real determinant \(T_\varepsilon^{-1}\).
Thus \(Q_\varepsilon U(x)=0\) if and only if \(U(x)=0\).
This map is only used to study the already defined physical field's
zeros. The transformed field is not asserted to have the original
incident plane or an outgoing scattered part.

Since the regular interior Poisson operator and degree-one basis are
real, applying (6.1) to (2.9) gives the exact identity
\[
 U'=Q_\varepsilon U
   =j_1(kr)A'_\varepsilon(\theta)+P_R^{\rm reg}h',
 \quad h'=Q_\varepsilon h,\quad
 A'_\varepsilon=\frac{E_Rt'}{k j_1'(kR)},\quad
 t'=Q_\varepsilon t.                                    \tag{6.2}
\]
In particular
\[
 t'=n+\frac{\operatorname{Re}(\zeta_\varepsilon t_P)}
                    {T_\varepsilon}
           +i\operatorname{Im}(\zeta_\varepsilon t_P).    \tag{6.3}
\]
Along a subsequence with \(\zeta_\varepsilon\to\zeta_0\), its limit is
\[
 t'_0=n+i b_P,\qquad b_P=\operatorname{Im}(\zeta_0t_P^0)\in P.
 \tag{6.4}
\]
The vector \(b_P\) is nonzero. Otherwise (3.3) would make
\(\operatorname{Im}(\zeta_0g_1)=\operatorname{Im}(\zeta_0g_2)=0\),
contrary to (1.1). Compactness of \(S^1\) gives a uniform positive lower
bound for \(|b_P|\). Thus the real and imaginary coefficient vectors of
every limiting degree-one field \(A'_0\) are independent.
At the centers its values are, up to the common real nonzero factor
\([k j_1'(\beta)]^{-1}\),
\[
 E_*t'_0(\omega_i)=i\operatorname{Im}(\zeta_0g_i).
 \tag{6.5}
\]
At least one center is not a zero of this field. Both need not be nonzero.

Applying the real operator \(C_R^{\rm op}\), rather than the complex
operator \(A_R\), is essential. The exact original equation is
\[
 C_R^{\rm op}h=g_R-E_Rt+iJ_Rh.
 \tag{6.6}
\]
Because \(C_R^{\rm op}\) commutes with the real-linear map \(Q_\varepsilon\),
the transformed trace is exactly the real coercive inverse applied to
\[
 F_\varepsilon=Q_\varepsilon(g_R-E_Rt+iJ_Rh),
 \qquad C_R^{\rm op}h'=F_\varepsilon
       \quad\text{on the windows}.                       \tag{6.7}
\]
Its two components, without any omitted coupling, are
\[
 \begin{aligned}
 \operatorname{Re}F_\varepsilon
 &= -e_n^R+
   T_\varepsilon^{-1}\big[
       \operatorname{Re}(\zeta_\varepsilon(g_R-E_Rt_P))
       -\operatorname{Im}(\zeta_\varepsilon J_Rh)\big],\\
 \operatorname{Im}F_\varepsilon
 &=\operatorname{Im}(\zeta_\varepsilon(g_R-E_Rt_P))
       +\operatorname{Re}(\zeta_\varepsilon J_Rh).
 \end{aligned}                                          \tag{6.8}
\]
By (3.3), (5.3), and \(T_\varepsilon\to\infty\), these loads are uniformly
bounded in every \(C^m\) norm and
\[
 \operatorname{Re}F_\varepsilon\longrightarrow-e_n^*
                 \quad\text{in every }C^m,\qquad
 F_\varepsilon(R\omega_i)\longrightarrow0.               \tag{6.9}
\]
The second statement uses (3.3), (5.4), and \(e_n^R(R\omega_i)=0\).

Their smooth precompactness can also be read directly from the formulas.
Along a further subsequence,
\(T_\varepsilon\varepsilon^5\to\ell\in[0,C]\). Then (4.5), (5.1), and
(5.2) show
\[
 \operatorname{Im}F_\varepsilon\longrightarrow
 \operatorname{Im}\big(\zeta_0(g_*-E_*t_P^0)\big)
          -\ell\,\mathcal J_*D
 \quad\text{in every fixed }C^m.                         \tag{6.10}
\]
In particular the limiting real physical gradients at BOTH centers are
\[
 \nabla_{\rm phys}\operatorname{Re}F_\varepsilon
          (R\omega_i)\longrightarrow
          -(\sqrt{C_*}/R_*)n\ne0.                        \tag{6.11}
\]

## 7. First-moment compactness and the support that survives

Fix orthonormal physical tangent frames at the two centers with one axis
equal to \(n\). Let \(c_{\varepsilon i}=F_\varepsilon(R\omega_i)\) and
let \(b_{\varepsilon i}\in\mathbb C^2\) be the two first physical
derivatives there. Define
\[
 L_\varepsilon
 =\max_{i,j}\big\{|c_{\varepsilon i}|,
                      \varepsilon|b_{\varepsilon i,j}|\big\}.
 \tag{7.1}
\]
Equations (6.9)-(6.11) imply
\[
 L_\varepsilon\to0,\qquad
 L_\varepsilon\ge c\varepsilon>0.                        \tag{7.2}
\]
On each rescaled unit disk, Taylor's theorem gives
\[
 \frac{F_\varepsilon(\operatorname{Exp}_{R\omega_i}
                          (\varepsilon y))}{L_\varepsilon}
 =C_{\varepsilon i}+B_{\varepsilon i}\cdot y+O(\varepsilon)
 \tag{7.3}
\]
in each fixed smooth norm, where
\(C_{\varepsilon i}=c_{\varepsilon i}/L_\varepsilon\) and
\(B_{\varepsilon i}=\varepsilon b_{\varepsilon i}/L_\varepsilon\).
These coefficients are bounded with maximum modulus one.
The remainder follows from the uniformly bounded higher derivatives and
the lower bound in (7.2).

Pass to a subsequence on which these coefficients converge to
\(C_i,B_i\), and \(r_\varepsilon=\varepsilon/L_\varepsilon\to r\ge0\).
The limiting polynomial pair \(C_i+B_i\cdot y\) is nonzero, and
\[
 \operatorname{Re}B_i=-r(\sqrt{C_*}/R_*)n_{\rm coord}
       \quad(i=1,2).                                    \tag{7.4}
\]
In particular, if \(r>0\), the real linear coefficient is nonzero at
both centers; if \(r=0\), all \(B_i=0\), because the unnormalized
derivatives are bounded.

Set
\[
 H_{\varepsilon i}(y)
 =\frac{h'(\operatorname{Exp}_{R\omega_i}(\varepsilon y))}
         {\varepsilon L_\varepsilon}.
 \tag{7.5}
\]
The real coercivity of \(C_R^{\rm op}\) and (7.3) give a uniform supported
\(H^{1/2}\) bound. The flat inverse limit, now applied to (6.7), yields
\[
 H_{\varepsilon i}\rightharpoonup
 H_i=C_i\Psi_0+B_{i1}\Psi_1+B_{i2}\Psi_2.                 \tag{7.6}
\]
Consequently the limiting moments are exactly
\[
 m_{i0}=\kappa C_i,\qquad
 m_{ij}=\kappa_1 B_{ij}\quad(j=1,2).                      \tag{7.7}
\]

Use the exact area density \(j_{\varepsilon i}(y)\to1\), and define
\[
 m_{\varepsilon i0}=\int H_{\varepsilon i}j_{\varepsilon i},\qquad
 m_{\varepsilon ij}=\int y_jH_{\varepsilon i}j_{\varepsilon i},
 \quad
 M_\varepsilon=\max_{i,j}
          \{|m_{\varepsilon i0}|,\varepsilon|m_{\varepsilon ij}|\}.
 \tag{7.8}
\]
Then
\[
 c'\varepsilon\le M_\varepsilon\le C.                    \tag{7.9}
\]
For the lower bound, a contrary sequence would make all limiting moments
in (7.7) zero after selection of the normalized coefficient limit.
Positivity of \(\kappa,\kappa_1\) would make all \(C_i,B_i\) zero,
contradicting their maximum-modulus normalization.

Set \(a_\varepsilon=\varepsilon^3L_\varepsilon M_\varepsilon>0\) and
define the unit-sphere distribution
\[
 \mu_\varepsilon[\psi]
 =a_\varepsilon^{-1}
       \int_{S_R}h'(R\theta)\psi(\theta)\,dS_R.             \tag{7.10}
\]
Taylor expansion of this test in physical coordinates gives
\[
 \mu_\varepsilon
 =\sum_i\frac{m_{\varepsilon i0}}{M_\varepsilon}\delta_{\omega_i}
  +\sum_{i,j}\frac{\varepsilon m_{\varepsilon ij}}{M_\varepsilon}
                D_{ij,R}\delta_{\omega_i}
  +\mathcal E_\varepsilon,\qquad
 \|\mathcal E_\varepsilon\|_{(C^2)^*}=O(\varepsilon).       \tag{7.11}
\]
Here \(D_{ij,R}\) is positive evaluation differentiation in the physical
tangent direction, acting on the unit-sphere test; it includes the factor
\(R^{-1}\). The error is bounded by
\(C\varepsilon^2/M_\varepsilon\), which is \(O(\varepsilon)\) by (7.9).
All displayed coefficients are bounded, their maximum modulus is one,
and the point and first-derivative functionals are independent at the
two distinct centers. Every sequence therefore has a subsequence
converging in \((C^2)^*\) to a nonzero distribution \(\mu\) of order at
most one, supported at those centers.

The following dichotomy is stronger than mere nonvanishing:

* If \(\varepsilon/M_\varepsilon\to0\), every dipole coefficient in
  (7.11) tends to zero. The limit is a nonzero purely atomic distribution.
* Otherwise pass to a subsequence with
  \(\varepsilon/M_\varepsilon\to s>0\). Then
  \(M_\varepsilon=O(\varepsilon)\), so all \(C_i=0\) by (7.7).
  The nonzero normalized polynomial pair is therefore linear. This
  forces \(r>0\), because \(r=0\) makes all \(B_i\) zero.
  Equations (7.4), (7.7), and (7.11) show that the limiting real dipole
  coefficient at EACH center has the nonzero component
  \[
    -s\kappa_1 r(\sqrt{C_*}/R_*)n_{\rm coord}.             \tag{7.12}
  \]
  When expressed in unit tangent derivatives a further common
  \(R_*^{-1}\) appears; nonvanishing is unchanged.

Unknown residual center loads are retained throughout this dichotomy.
In particular they may dominate the moments even when they tend to zero.
They do not have to vanish to order \(\varepsilon\), or to any prescribed
order.

## 8. The exact phase obstruction after the transformation

By the uniform distribution bound (7.11), the regular Poisson kernels give,
along every subsequence selected above,
\[
 W_\varepsilon=P_R^{\rm reg}h'/a_\varepsilon
       \longrightarrow W_0
 \quad\text{in every fixed interior }C^m\text{ norm}.     \tag{8.1}
\]
At the first zero sphere,
\[
 W_0(r_*\theta)=R_*^{-2}T\mu(\theta),\qquad
 T_l=\frac{j_l(\alpha)}{j_l(\beta)}\ (l\ne1),\quad T_1=0.  \tag{8.2}
\]
The adjacent multiplier ratios tend to
\(\rho=\alpha/\beta\) and \(\rho^{-1}\), with \(0<\rho<1\).

We use the exact finite-point classification in the following precise
form. If \(Y=a\cdot\theta+i b\cdot\theta\), with real independent \(a,b\),
then a finite-point distribution satisfies
\(\operatorname{Im}(\overline Y\,T\mu)=0\) only if it is supported at the
two zeros of \(Y\), and there is a real polynomial in \(\Delta_{S^2}\)
of the phase-matched dipole at each such zero. Among distributions of
order at most one, the only possibilities are real multiples of those
dipoles; no atomic term is permitted.

Apply this result with \(Y=A'_0\), whose real and imaginary coefficient
vectors are independent by Section 6. In the first case of the dichotomy,
the source is nonzero and purely atomic, so it cannot be in this kernel,
irrespective of its support relative to the zeros. In the second case,
both centers carry a nonzero real dipole. At least one center is not a
zero of \(A'_0\), by (6.5), so this case also cannot be in the kernel.
Thus every possible limiting pair satisfies
\[
 \operatorname{Im}\big(\overline{A'_0(\theta)}
                            W_0(r_*\theta)\big)
 \not\equiv0.                                           \tag{8.3}
\]
This is why using only an off-zero theorem at both centers would have
left a gap. One center may be a polar zero after the real transformation,
but the support dichotomy excludes the polar exception.

All quantities used to select limits lie in compact bounded coefficient
sets: the phases \(\zeta_\varepsilon\), the planar amplitudes, the
radiative amplitudes \(T_\varepsilon\varepsilon^5\), and the two finite
moment normalizations. The smooth kernels and (7.11) give uniform
derivative bounds for the phase residual near \(r_*\). A compactness
contradiction using (8.3) therefore yields a number \(\gamma>0\) with
\[
 \sup_{\theta\in S^2}
   \left|\operatorname{Im}\big(\overline{A'_\varepsilon(\theta)}
                       W_\varepsilon(r_*\theta)\big)\right|
       \ge 2\gamma
 \quad\text{for all sufficiently small }\varepsilon.     \tag{8.4}
\]
Otherwise a sequence with supremum tending to zero would have one of
the limiting pairs just excluded.

Choose \(\theta_\varepsilon\) realizing at least \(2\gamma\) in (8.4).
A uniform bound for the radial derivative of the residual supplies
one \(h>0\), independent of \(\varepsilon\), for which
\[
 \left|\operatorname{Im}\big(\overline{A'_\varepsilon(\theta_\varepsilon)}
                   W_\varepsilon(r\theta_\varepsilon)\big)\right|
       \ge\gamma\quad(r_*-h\le r\le r_*+h).              \tag{8.5}
\]
Shrink \(h\) to stay inside the interval \((0,R_*)\).

The exact identity (6.2), with real \(j_1(kr)\), gives
\[
 a_\varepsilon^{-1}
 \operatorname{Im}\big(\overline{A'_\varepsilon(\theta)}
                      U'(r\theta)\big)
 =\operatorname{Im}\big(\overline{A'_\varepsilon(\theta)}
                      W_\varepsilon(r\theta)\big).       \tag{8.6}
\]
Thus \(U'\), and hence the physical \(U\), is nonzero on the entire
selected radial segment. This proves (1.3). The first exit of that ray
from any domain satisfying (1.4) would be a boundary point on this
segment, contradicting its zero Dirichlet value.

For each fixed \(\varepsilon\), uniform convergence on this compact
segment under sufficiently thin smooth screen thickening preserves its
positive minimum of \(|U_\varepsilon|\). The standard fixed-screen
thickening result is applied only after fixing \(\varepsilon\); no
uniform thickness rate is used. This proves the final assertion.

## 9. Audit conclusions and remaining original scope

The dark imaginary matrix scale is \(\varepsilon^{10}\), because its
outgoing trace begins as an \(\varepsilon^5\) dipole distribution. Oddness
at each individual window, rather than a total-variation estimate at
that scale, is required to justify the smooth quadratic-kernel limit.
Strict positivity of every outgoing DtN harmonic weight makes the
limiting coefficient positive.

The transformed equation must use the real coercive operator
\(C_R^{\rm op}\). Applying the transformation directly through the complex
operator \(A_R\) would be false. Formula (6.8) keeps the radiation terms
exactly and shows their uniform boundedness. The transformed center
loads tend to zero but are not set equal to zero.

The first-moment limit need not be a dipole at every center in every
subsequence. If small residual center constants dominate, it is purely
atomic. If dipoles survive, the transformed real derivative forces them
to survive at both centers. These are the two alternatives needed for
the exact finite-jet theorem.

The underlying total field throughout remains the exact screen solution
with the original fixed coefficient-one plane. The real component change
only preserves and analyzes its zeros. It is not itself a scattering
normalization and is not used to claim new physical data.

This completes a scoped exclusion of annular domains under (1.2).
Together with the separate bounded-amplitude theorem it addresses both
amplitude alternatives in the specified dark scaling, but no result for
arbitrary moving outer walls or arbitrary original obstacle pairs follows
without additional geometry and analytic arguments. No original equal-data
pair is constructed or ruled out in full here.

Status: complete author candidate. No fresh verifier, numerical
experiment, installation, recursive team, B action, or publication was
performed in this subtask.


# Dependency appendix: Complete critical-bright proof, including phase alignment

# Critical bright resonances: radiation control and a real-linear moment bridge

AUTHOR CANDIDATE UNVERIFIED. Date: 2026-09-09.
This is a new bounded original-route subtask. No native request, recursive worker, installation, or modification of earlier frozen files was made. The actual incident field remains the coefficient-one plane wave. The real-linear transformation below is used only to test the two real zero equations of that physical field.

## 1. Complete scoped theorem and dependencies

Use the two equal geodesic disk windows and the notation of the complete synchronous-pole theorem. Thus k>0 and d are fixed, beta is the second positive j_1 zero, alpha is its first, R_*=beta/k, r_*=alpha/k, and omega_1,omega_2 are fixed nonparallel directions. Set

    q = omega_1 dot omega_2 in (-1,1),
    C_* = 3/(4 pi R_*^2),
    g_i = g_(R_*)(R_* omega_i),
    Im(conjugate(g_1) g_2) != 0.

The two windows have common physical geodesic radius epsilon. Let U_epsilon be the exact finite-energy Dirichlet-screen total field with the prescribed incident plane wave. Suppose

    (R_epsilon-R_*)/epsilon^3 -> s_*,
    s_* in { -kappa C_*(1+q), -kappa C_*(1-q) }.             (1.1)

Then there exist h>0 and epsilon_0>0 with

    0 < r_*-h < r_*+h < R_*

such that, for every 0<epsilon<epsilon_0, a direction theta_epsilon has

    U_epsilon(r theta_epsilon) != 0
    for all r in [r_*-h,r_*+h].                            (1.2)

Consequently no nonempty open whole-zero-boundary domain Omega of U_epsilon can satisfy

    B_(r_*-h) subset Omega,
    closure(Omega) subset B_(r_*+h).                       (1.3)

The theorem includes q=0, when both leading bright shifts coincide. No boundedness of the effective vector t_epsilon, no nonalignment assumption on its component phases, and no finer detuning expansion are imposed. The conclusion concerns all sufficiently small epsilon in the stated family. The selected direction may depend on epsilon; h does not.

For each fixed epsilon the same exclusion passes to sufficiently thin smooth physical thickenings, with thickness chosen last, using the full fixed-screen convergence theorem. That imported thickening theorem must be included with any submission claiming the physical-thickening consequence.

The other dependencies to be supplied in full are the synchronous pole-removed screen formulation and its uniform aperture moment/radiation facts, and the complete finite-jet phase classification for the regular spherical transfer. The latter is used for arbitrary finite jet order. No previous PASS label substitutes for these inputs. Sections below prove the additional bridge, including its phase-aligned branch.

## 2. Exact bright denominators and their imaginary scale

Write

    p_+ = (omega_1+omega_2)/sqrt(2(1+q)),
    p_- = (omega_1-omega_2)/sqrt(2(1-q)),
    n   = (omega_1 cross omega_2)/|omega_1 cross omega_2|,
    P   = span(p_+,p_-).

These vectors form a real orthonormal basis. The exact regular inverse is S=A_R^(-1) on the aperture space, and

    M = E_R^* S E_R,    b = E_R^* S g_R,
    (sigma_R I+M)t=b,   E_R^* h=sigma_R t,
    h=S(g_R-E_R t),
    sigma_R=(R-R_*)+O((R-R_*)^2).                          (2.1)

Reflection in P fixes both windows, makes the n basis load odd, and makes the two planar loads even. Reflection in the plane perpendicular to p_- swaps the two windows and makes p_- odd, while p_+ and n are even. Both preserve A_R and its restricted inverse: the underlying spherical multipliers are invariant under the full orthogonal group. These two parities make M exactly diagonal in the basis p_+,p_-,n, at every R and epsilon under consideration.

Put e_±^R=E_R p_± and

    d_± = sqrt(C_*) sqrt((1±q)/2).

The center values of e_+ tend to (d_+,d_+); those of e_- tend to (d_-,-d_-). The uniform aperture moments give

    M_±±/epsilon^3 -> kappa C_*(1±q),
    b_±/epsilon^3  -> kappa d_±(g_1±g_2).                  (2.2)

Both limiting numerators are nonzero. Otherwise g_1=±g_2, contradicting the assumed nonzero imaginary cross product.

Let J_R=Im T_ext,R, using its real smooth physical-surface kernel. Its spherical multipliers are

    j_l^rad(R) = 1/[k R^2 |h_l^(1)(kR)|^2] > 0.            (2.3)

The exact variational identity gives

    Im M_±± = <J_R S e_±^R, S e_±^R>.

The measures epsilon^-3 S e_±^R dS converge to kappa d_±(delta_(q_1)±delta_(q_2)), with bounded total variation. Write

    J_0 = J_(R_*)(R_*omega_1,R_*omega_1),
    J_12= J_(R_*)(R_*omega_1,R_*omega_2).

Then

    Im M_±± / epsilon^6 -> gamma_±,
    gamma_± = kappa^2 C_*(1±q)(J_0±J_12) > 0.             (2.4)

The two-point J matrix is positive definite because all harmonic weights are positive and a nonzero finite atomic distribution has a nonzero harmonic coefficient. Its diagonal entries agree by spherical symmetry, so J_0±J_12>0. Since sigma_R is real, (2.4) is also the actual imaginary part of each exact bright denominator sigma_R+M_±±. It is not an estimate of an unspecified real pole shift.

At a critical sign in (1.1), (sigma_R+M_±±)/epsilon^3 ->0, while b_±/epsilon^3 tends to a nonzero number. Hence that exact component |t_±| tends to infinity. If q=0, this holds for both signs. Also

    |t_±| <= |b_±|/Im M_±± <= C epsilon^-3.                (2.5)

The normal component is harmless on this nonzero detuning scale. The n basis load is O(epsilon) on the windows. The regular inverse estimates give ||S e_n||_1=O(epsilon^4), and hence M_nn=O(epsilon^5). Directly, b_n=integral e_n Sg_R is O(epsilon^4). Since sigma_R/epsilon^3 -> s_*<0, the exact n block gives t_n=O(epsilon). The stronger O(epsilon^2) estimate from odd-load moments is not needed here.

We have therefore proved, uniformly along the critical family,

    |t| <= C epsilon^-3,    |t_P| -> infinity,    t_n ->0.  (2.6)

## 3. Finite exterior forcing and a real coercive operator

Write

    A_R = C_R - i J_R,
    C_R = Re A_R.

C_R has real spherical multipliers. The same small-support estimate as for A_R gives uniform real coercivity, since its quadratic form is precisely Re <A_R h,h>. Also C_R-B_0,R is uniformly L2 bounded. Its inverse S_C on the same aperture space is a real operator.

The standard coercivity calculation gives, for a bounded load f on the windows,

    ||S f||_1 <= C epsilon^3 ||f||_infinity,
    q_0(S f) <= C epsilon^3 ||f||_infinity^2,              (3.1)

and the same estimates hold for S_C. Apply these to h=S(g_R-E_Rt), using (2.6):

    ||h||_1 <= C.                                        (3.2)

Every fixed derivative of J_R h on the whole sphere is uniformly bounded, because J_R has a jointly smooth kernel and its derivatives are bounded for R in a fixed interval around R_*. In fact the kernels are real analytic, with harmonic coefficients decaying faster than every exponential. This is the finite smooth exterior forcing bound needed below; the energy norm of h itself need not remain bounded.

For each epsilon, choose one of p_+,p_- whose component of t has greatest modulus. Denote its index by p, set

    T_epsilon=|t_p| -> infinity,
    eta_epsilon=conjugate(t_p)/|t_p|,
    t^R=Re(eta_epsilon t),    t^I=Im(eta_epsilon t),
    h^R=Re(eta_epsilon h),    h^I=Im(eta_epsilon h).

Thus t_p^R/T_epsilon=1 and t_p^I=0 exactly. The index p has two possible values and can be fixed after taking a subsequence. The vectors t^R/T_epsilon are bounded, and every limit a lies in P with a_p=1.

Separating the exact equation C_R h=g_R-E_Rt+iJ_Rh into real and imaginary parts after this phase rotation gives

    C_R h^R=Re(eta g_R)-E_R t^R-J_R h^I,
    C_R h^I=Im(eta g_R)-E_R t^I+J_R h^R.                  (3.3)

These are identities of the actual physical trace, not a change of incident wave. By (3.2), both radiation terms are uniformly smooth and bounded.

Since the first smooth forcing in the real equation is O(1), division by T_epsilon and the usual real-operator aperture moment limit show that, along a subsequence with t^R/T_epsilon -> a,

    nu_epsilon^R := h^R dS/(epsilon^3 T_epsilon)
        -> mu_R = -kappa sum_i E_*(omega_i)a delta_(omega_i)    (3.4)

on the unit sphere. The measures on the left have uniformly bounded total variation. Here and below the physical surface measure is pulled back to the fixed unit-sphere source coordinates.

The real atomic distribution mu_R is nonzero. V^T is injective on the real plane P, and a is a nonzero vector in that plane. At every source where its atomic coefficient is nonzero, the real degree-one function E_*a is also nonzero.

## 4. A parity lemma for the incident forcing

The following lemma prevents the subleading imaginary load from disappearing into a radiation correction.

**Lemma 4.1.** Let beta=kR_* and let J_*^u denote the outgoing imaginary DtN as a unit-sphere multiplier with the positive eigenvalues (2.3). For every unit complex eta, every distribution nu on S^2, and every degree-one function Z,

    Im(eta g_*) + J_*^u nu != Z                            (4.1)

as distributions. The same conclusion holds after any fixed nonzero real scalar is inserted in front of J_*^u. In particular it holds for radiation corrections produced by finite measures.

**Proof.** Align the spherical polar axis with d. The exact closed-sphere normal derivative has the Legendre expansion

    g_*(theta)=sum_(l>=0) (2l+1) [-i i^l k/(beta^2 h_l^(1)(beta))]
                                      P_l(d dot theta).   (4.2)

This follows by differentiating the exact closed-sphere solution and using j_l h_l' - j_l' h_l=i/beta^2. For l>=2, equation (4.1) would prescribe the l block of nu after division by j_l^rad=k/[beta^2|h_l|^2]. Apart from a fixed nonzero real scalar, its coefficient is

    (2l+1) Im[-i eta i^l conjugate(h_l^(1)(beta))].         (4.3)

Write h_l=j_l+i y_l, both j_l,y_l real. On even l, the absolute real part of -i eta i^l is |Im eta|; on odd l it is |Re eta|. At least one of these two numbers is at least 1/sqrt(2). On that parity subsequence, fixed-argument asymptotics give

    |Im[-i eta i^l conjugate(h_l)]| >= c |y_l(beta)|,
    |y_l(beta)| ~ (2l-1)!! beta^(-l-1).                    (4.4)

The j_l term is negligible compared with y_l. The L2 norm of the prescribed harmonic block is consequently bounded below by c sqrt(l)|y_l(beta)|, since ||P_l||_2^2=4pi/(2l+1). This grows faster than every power of l. Harmonic blocks of a distribution on the compact sphere have at most polynomial growth. This contradiction proves the lemma. The degree-one right side affects none of these large degrees. QED.

The physical-surface J kernel introduces R_*^-2 when acting on unit-sphere measure distributions. That factor is absorbed by the last sentence of the lemma. Both g_* and J_*nu for a finite measure are real analytic; the coefficient estimates just used give uniform analyticity on compact parameter sets.

## 5. Normalize the imaginary load without assuming its size

Let

    D_epsilon=max(1,|t^I|),
    fbar_epsilon=
      [Im(eta g_R)-E_R t^I+J_R h^R]/D_epsilon.             (5.1)

The exact imaginary trace is

    h^I = D_epsilon S_C fbar_epsilon.

The fbar_epsilon have uniformly bounded derivatives of every fixed order. To identify all possible smooth limits, take subsequences with

    D_epsilon^-1 -> d_0 in [0,1],
    t^I/D_epsilon -> b_0,
    eta_epsilon -> eta_0,
    h^R dS -> nu

weakly as finite real measures. Such subsequences exist by (3.2); their source measures are supported at the two limiting centers. Smooth-kernel convergence gives

    fbar_epsilon -> fbar_0
      = d_0[Im(eta_0 g_*)+J_*nu]-E_*b_0                 (5.2)

in every fixed smooth norm. If d_0=0, then |b_0|=1 by the definition of D_epsilon, so fbar_0=-E_*b_0 is a nonzero degree-one function. If d_0>0, its identical vanishing would contradict Lemma 4.1. Thus every cluster limit is nonzero and real analytic.

This is a compact family of smooth limits. At either fixed center, an analytic nonzero function has some nonzero finite jet. A finite-cover/contradiction argument therefore supplies a single J and c>0 such that, for every sufficiently small epsilon, the largest Taylor coefficient of fbar_epsilon of order at most J at the two centers has magnitude at least c. The physical geodesic coordinate frames are fixed; their dependence on R is smooth. All higher fixed derivatives stay bounded. This conclusion also follows by assuming its failure, taking an epsilon sequence whose first n jets tend to zero, and obtaining a nonzero analytic limit with all jets zero at a center.

Write these physical Taylor coefficients as c_(epsilon,i,alpha), and set

    L_epsilon=max_(i,|alpha|<=J)
                    epsilon^|alpha| |c_(epsilon,i,alpha)|.

Then L_epsilon >= c epsilon^J>0. In rescaled physical disk coordinates y,

    fbar_epsilon(Theta_(epsilon,i)(y))/L_epsilon
       =sum_(|alpha|<=J) p_(epsilon,i,alpha)y^alpha+o(1),
    p_(epsilon,i,alpha)=epsilon^|alpha|c_(epsilon,i,alpha)/L_epsilon.
                                                               (5.3)

The error is O(epsilon) in every fixed smooth norm, and the coefficient vector is bounded with maximum magnitude one. Every subsequence has a further limit consisting of a nonzero pair of real polynomials P_i of degree at most J.

## 6. Real disk inversion and a nonzero imaginary finite jet

On window i put

    H_(epsilon,i)(y)
       = h^I(R Theta_(epsilon,i)(y))
                           /(epsilon D_epsilon L_epsilon).

Uniform coercivity gives bounded supported H^(1/2) norms for this pair. The rescaled principal form for C_R converges to 2|D|. Its uniformly L2-bounded remainder has relative size O(epsilon), independently of the sizes of D_epsilon and L_epsilon. The local metric and distant-window errors are the same as for the regular complex operator. Hence along a subsequence

    H_(epsilon,i) weakly -> H_i,
    2|D| H_i=P_i on the unit disk, H_i=0 off the disk.     (6.1)

The functions H_i are real. At least one of their polynomial moments of degree at most J is nonzero. Otherwise sum_i integral H_i P_i would be zero, although (6.1) makes it the strictly positive energy of the nonzero pair. Compactness of normalized polynomial coefficients makes this moment lower bound uniform.

Use the exact area Jacobian j_(epsilon,i), and define

    m_(epsilon,i,alpha)=integral y^alpha H_(epsilon,i)(y)
                                      j_(epsilon,i)(y) dy,
    N_epsilon=max_(i,|alpha|<=J)
                 epsilon^|alpha| |m_(epsilon,i,alpha)|/alpha!,
    zeta_epsilon=epsilon^3 D_epsilon L_epsilon N_epsilon>0.

The unweighted moments and L1 norms are bounded, while N_epsilon>=c' epsilon^J. Taylor expansion of a unit-sphere smooth test psi gives

    nu_epsilon^I[psi]
       :=zeta_epsilon^-1 integral h^I(R theta)psi(theta)dS_R
        =sum_(i,|alpha|<=J)
          [epsilon^|alpha|m_(epsilon,i,alpha)/(alpha!N_epsilon)]
                                     D_(i,R)^alpha psi(omega_i)
          +O(epsilon)||psi||_(C^(J+1)).                   (6.2)

The coefficient vector has maximum magnitude exactly one. The derivative evaluation functionals at the two distinct points form a linearly independent finite jet basis and depend continuously on R. Thus nu_epsilon^I is uniformly bounded in (C^(J+1))*, and every subsequence has a further limit mu_I which is a NONZERO real finite jet distribution of order at most J. Its normalized coefficients belong to a compact set separated from zero. No total-variation bound for nu_epsilon^I is used.

For completeness, the remainder in (6.2) is bounded by C epsilon^(J+1)/N_epsilon, hence by C epsilon. The multiplicative factors D_epsilon and L_epsilon cancel exactly before this estimate. Weak disk convergence gives moment convergence, and the exact Jacobians tend to one; these justify every step of the second normalization.

## 7. Exact compatibility controls the imaginary resonant coefficient

The exact aperture identity E_R^*h=sigma_R t is real-linear after the phase rotation. Therefore

    E_R^* h^I=sigma_R t^I.

Since sigma_R/epsilon^3 -> s_* !=0, (6.2) implies that

    z_epsilon := epsilon^3 t^I/zeta_epsilon
         = (epsilon^3/sigma_R) nu_epsilon^I[E_R]            (7.1)

is bounded. Along a subsequence it has a real limit z. The selected component satisfies (z_epsilon)_p=0 exactly, hence z_p=0. Meanwhile

    a_epsilon=t^R/T_epsilon -> a in P,   a_p=1.            (7.2)

Thus if z!=0, the two real vectors a and z are linearly independent. No assumption about the relative phases of the two original bright components is needed. A possibly tiny imaginary load has been normalized at its own actual moment scale, and its resonant amplitude is bounded by an exact matching identity at that same scale.

## 8. A zero-preserving real-linear transformation

Let U^R=Re(eta U) and U^I=Im(eta U), and define

    F_epsilon=U^R/T_epsilon+i epsilon^3 U^I/zeta_epsilon.

For each fixed epsilon this is an invertible real-linear transformation of the two real components of U. Thus F_epsilon(x)=0 if and only if U_epsilon(x)=0. It is not asserted to be a new physical field with the original incident normalization.

The exact interior formula and the reality of the regular interior Poisson kernel give

    F_epsilon(r theta)
       =j_1(kr) Y_epsilon(theta)+epsilon^3 W_epsilon(r theta),
    Y_epsilon=E_R(a_epsilon+i z_epsilon)/[k j_1'(kR)],
    W_epsilon=P_R^reg(nu_epsilon^R+i nu_epsilon^I).         (8.1)

Here P_R^reg acts on the normalized source distributions through its physical-area kernel. The nu^R measures have bounded total variation by (3.4), and nu^I have the dual bound (6.2). The kernel and its derivatives converge in mixed C_x^m C_source^(J+1) norms on each fixed compact inner ball. Hence, along every selected joint subsequence,

    W_epsilon -> W_0 in every fixed C^m inner norm,
    Y_epsilon -> Y_0=E_*(a+i z)/[k j_1'(beta)].             (8.2)

At r=r_*,

    W_0(r_*theta)=R_*^-2 T(mu_R+i mu_I)(theta),
    T_1=0,   T_l=j_l(alpha)/j_l(beta) for l!=1.             (8.3)

The factor R_*^-2 converts the physical-area source convention to the unit-sphere multiplier convention. All other angular denominators are nonzero, and the large-degree adjacent multiplier ratios tend to alpha/beta and beta/alpha, as required by the finite-jet classification.

## 9. Both rank-two and phase-aligned limits have a nonzero residual

We prove for EVERY possible joint limit that

    Im(conjugate(Y_0) T(mu_R+i mu_I)) is not identically zero.   (9.1)

First suppose z!=0. By (7.2), a and z are independent, so the complete finite-jet phase classification applies to Y_0. If (9.1) failed, the distribution mu_R+i mu_I would have to be supported at the two zeros of Y_0, with the classified polar-jet form.

But mu_R has a nonzero atom at at least one source where E_*a is nonzero, by (3.4). At that source Y_0 is nonzero as well. The imaginary real distribution i mu_I cannot cancel its nonzero real atomic part. Thus the complex source has a nonzero part away from the zeros of Y_0, contradicting the classification. This argument allows another source to be at a polar zero; it does not incorrectly require every source to avoid the zero set.

Now suppose z=0. The limiting degree-one function Y_0 is real and nonzero. The residual in (9.1) is then simply

    Y_0 T mu_I.

It cannot vanish identically. If it did, T mu_I would vanish on the dense open set where Y_0!=0, and then everywhere by continuity. Since T_l is nonzero for all sufficiently large l, a distribution in its kernel is a finite spherical-harmonic sum and is smooth. A smooth distribution supported on a finite set is zero, contradicting the nonzero mu_I obtained in section 6.

This second argument treats the fully phase-aligned limit explicitly. It is the retained subleading imaginary forcing, certified by the parity lemma and moment normalization, that prevents the rank-one limit from losing the second zero equation.

## 10. One fixed annulus and the physical ray obstruction

All relevant limit parameters range over compact sets: p has two choices; a_epsilon and z_epsilon are bounded; the imaginary jet coefficient vector is normalized in a fixed finite-dimensional space; and the real atomic coefficients depend continuously on a. The interpolation constraints a_p=1 and z_p=0 persist under limits. Section 9 proves nonvanishing for every cluster member, including z=0.

The sphere sup norm of the phase residual is a continuous function of these parameters. A subsequence contradiction therefore supplies gamma>0 such that, for all sufficiently small epsilon,

    sup_theta |Im(conjugate(Y_epsilon(theta))
                       W_epsilon(r_*theta))| >= 2 gamma.  (10.1)

The same dual bounds and kernel smoothness give a uniform radial derivative bound for this residual on a fixed annulus about r_*. Choose theta_epsilon achieving (10.1), and then choose one h>0 small enough that the radial variation is at most gamma throughout [r_*-h,r_*+h]. Choose h also to keep that interval strictly inside (0,R_*). The residual has absolute value at least gamma along the entire selected segment.

The resonant term cancels EXACTLY in the phase projection of (8.1), because j_1(kr) is real:

    epsilon^-3 Im(conjugate(Y_epsilon(theta)) F_epsilon(r theta))
       =Im(conjugate(Y_epsilon(theta)) W_epsilon(r theta)).

Thus F_epsilon, and hence the original physical U_epsilon, is nonzero on that whole segment. This proves (1.2). A domain satisfying (1.3) would have a first boundary exit on that ray between the two radial bounds, contradicting its complete zero trace. No boundary regularity is used.

For each fixed epsilon, the continuous original field has a positive minimum of |U_epsilon| on its nonzero compact segment. The supplied fixed-screen convergence under thin smooth thickening preserves this minimum once the thickness is chosen sufficiently small. No uniform thickness rate follows and none is asserted.

## 11. Scope and first remaining arrows

This candidate closes the critical bright epsilon^3 scales for the stated two-equal-window spherical screen family, conditional on the full declared dependencies. It derives the epsilon^-3 amplitude ceiling from actual outgoing radiation and handles both the q=0 double-bright case and phase-aligned limits by a separate imaginary moment scale. It does not locate a resonance using only its leading real shift.

The result is an annular whole-zero-boundary exclusion, not unrestricted obstacle uniqueness. It does not cover arbitrary moving outer walls, domains lacking the concentric sandwich, other source geometries, or all dark unbounded regimes. The latter are being treated independently by the parent team. No second obstacle or equal-far-field counterexample has been constructed here.

Before acceptance, this complete bridge and all declared dependencies require independent review. No native verification result is claimed by this file.


# Dependency appendix: Complete finite-point-jet classification, including all polar exceptions

# Exact finite-jet kernel of a spherical phase-transfer operator

Contract: A_INDEPENDENT_RELAY_V1_20260908. Bounded independent A-only author
candidate, 2026-09-08. No native verifier is called by this packet. No original
sound-soft uniqueness or counterexample claim is made.

## 1. Statement and conventions

Let \(S^2\) be the unit sphere with area measure, and let \(\Pi_l\) be the
orthogonal projector onto spherical harmonics of degree \(l\). Let \(T\) be
the real spherical multiplier
\[
 T=\sum_{l\geq0}a_l\Pi_l,\qquad a_l\in\mathbb R,
 \tag{1.1}
\]
where, for some \(0<\rho<1\), the multipliers are nonzero for all sufficiently
large \(l\) and
\[
 \frac{a_{l-1}}{a_l}\longrightarrow\rho^{-1},
 \qquad
 \frac{a_{l+1}}{a_l}\longrightarrow\rho.
 \tag{1.2}
\]
The finitely many initial multipliers may vanish. These assumptions imply
exponential decay of \(|a_l|\), so \(T\) has a real smooth zonal kernel
\[
 K(\theta\cdot q)
 =\sum_{l\geq0}a_l\,\frac{2l+1}{4\pi}P_l(\theta\cdot q).
 \tag{1.3}
\]
The series and every fixed number of derivatives converge uniformly.

Fix linearly independent vectors \(a,b\in\mathbb R^3\), and put
\[
 u(\theta)=a\cdot\theta,\quad v(\theta)=b\cdot\theta,\quad
 Y=u+iv,\quad
 q_\pm=\pm\frac{a\times b}{|a\times b|}.
 \tag{1.4}
\]
Thus the zero set of \(Y\) on the sphere is exactly \(\{q_+,q_-\}\).
For a complex distribution \(\mu=\mu_R+i\mu_I\), with real distributions
\(\mu_R,\mu_I\), define
\[
 \mathcal R_T\mu
 =\operatorname{Im}(\overline Y\,T\mu)
 =u\,T\mu_I-v\,T\mu_R.
 \tag{1.5}
\]
All point-supported distributions below are finite sums of finite jets.
This includes every distribution supported on a finite set.

For a tangent vector \(w\in T_qS^2\), use the source-position derivative
convention
\[
 \langle D_w\delta_q,\phi\rangle=w\cdot\nabla_{S^2}\phi(q).
 \tag{1.6}
\]
In ordinary distribution-derivative notation this has the opposite sign
from a coordinate derivative of \(\delta_q\). Set
\[
 \eta_q=D_a\delta_q+iD_b\delta_q
 \quad(q=q_+\text{ or }q_-).
 \tag{1.7}
\]
The vectors \(a,b\) are tangent at these two points. The spherical Laplacian
has eigenvalues \(-l(l+1)\), and its action on distributions is defined by
duality with the same differential operator on test functions.

**Theorem 1 (complete finite-jet classification).**
For a complex distribution \(\mu\) supported on a finite subset of \(S^2\),
the following statements are equivalent:

1. There is a complex \(z\in C^\infty(S^2)\) such that
   \(\mathcal R_T(\mu-z)=0\).
2. \(\mathcal R_T\mu=0\).
3. There are real polynomials \(p_+,p_-\) such that
   \[
   \mu=p_+(\Delta_{S^2})\eta_{q_+}
       +p_-(\Delta_{S^2})\eta_{q_-}.
   \tag{1.8}
   \]

In particular, if the support of \(\mu\) avoids \(\{q_+,q_-\}\), the existence
of such a smooth \(z\) forces \(\mu=0\). No separation from antipodal points
is assumed, and the orders of the finite jets are arbitrary.

This is a stronger off-zero result than the atomic obstruction, but an
extension excluding all nonzero finite jets is false. Formula (1.7) is an
explicit nonzero dipole exception.

## 2. Exact harmonic reduction for distributions

Define two real point-supported distributions
\[
 F=u\mu_I-v\mu_R,\qquad
 W=-\operatorname{div}_{S^2}
       \big(\nabla u\,\mu_I-\nabla v\,\mu_R\big).
 \tag{2.1}
\]
The sign of \(W\) means explicitly that
\[
 \langle W,\psi\rangle
 =\langle\mu_I,\nabla u\cdot\nabla\psi\rangle
  -\langle\mu_R,\nabla v\cdot\nabla\psi\rangle.
 \tag{2.2}
\]
For \(l\geq1\), set
\[
 A_l=\frac{l a_{l-1}+(l+1)a_{l+1}}{2l+1},
 \qquad B_l=\frac{a_{l-1}-a_{l+1}}{2l+1}.
 \tag{2.3}
\]
Then
\[
 \Pi_l\mathcal R_T\mu=A_l\Pi_lF+B_l\Pi_lW.
 \tag{2.4}
\]

To verify (2.4), let \(\psi_l\) be a real degree-\(l\) harmonic, represented
by a homogeneous harmonic polynomial \(H_l\). Multiplication by \(u\) has
only degrees \(l-1\) and \(l+1\). Its two projections are
\[
 \Pi_{l-1}(u\psi_l)
 =\frac{\nabla u\cdot\nabla\psi_l+l u\psi_l}{2l+1},
 \quad
 \Pi_{l+1}(u\psi_l)
 =\frac{(l+1)u\psi_l-\nabla u\cdot\nabla\psi_l}{2l+1}.
 \tag{2.5}
\]
Indeed the first numerator is \(a\cdot\nabla_{\mathbb R^3}H_l\) on the
sphere; subtracting its multiple of \(|x|^2\) from
\((a\cdot x)H_l(x)\) gives the homogeneous harmonic part of degree \(l+1\).
Consequently
\[
 T(u\psi_l)=A_l u\psi_l+B_l\nabla u\cdot\nabla\psi_l.
 \tag{2.6}
\]
The same formula holds for \(v\). Pairing with the distributions and using
the real self-adjoint kernel of \(T\) proves (2.4). At degree zero,
\[
 \Pi_0\mathcal R_T\mu=a_1\Pi_0F,\qquad \Pi_0W=0.
 \tag{2.7}
\]
Thus \(F=W=0\) implies \(\mathcal R_T\mu=0\) at every degree, including any
degrees for which a multiplier vanishes.

The asymptotic constants needed below are
\[
 \frac{A_l}{a_l}\longrightarrow c=\frac{\rho^{-1}+\rho}{2}>0,
 \qquad
 \frac{l B_l}{a_l}\longrightarrow d=\frac{\rho^{-1}-\rho}{2}>0.
 \tag{2.8}
\]

For every smooth complex \(z\), the normalized blocks of
\(\mathcal R_Tz\) decrease faster than every inverse power:
\[
 \left\|\frac{\Pi_l\mathcal R_Tz}{a_l}\right\|_{L^2}
 =O_N(l^{-N})\quad\text{for every }N.
 \tag{2.9}
\]
To see this without treating \(T^{-1}\) as an operator on arbitrary smooth
functions, observe that multiplication by \(u\) or \(v\) connects only
adjacent harmonic degrees. The left side is bounded by a fixed constant
times
\[
 \left|\frac{a_{l-1}}{a_l}\right|\|\Pi_{l-1}z\|_2
 +\left|\frac{a_{l+1}}{a_l}\right|\|\Pi_{l+1}z\|_2.
\]
The two ratios are bounded for large \(l\), and the harmonic coefficients
of a smooth function have the asserted rapid decay.

## 3. Separation lemma for two finite-jet distributions

**Lemma 2.**
Let \(F,W\) be real distributions supported on a finite subset of \(S^2\).
Suppose
\[
 \left\|
 \frac{A_l\Pi_lF+B_l\Pi_lW}{a_l}
 \right\|_2=O_N(l^{-N})\quad\text{for every }N.
 \tag{3.1}
\]
Then \(F=W=0\).

We give the local and off-diagonal estimates used in this lemma, so that
the possible cancellation of derivative principal symbols is resolved
explicitly.

### 3.1 Diagonal jet asymptotics

The degree-\(l\) reproducing kernel is
\[
 \mathcal K_l(x,y)=C_lP_l(x\cdot y),\qquad C_l=\frac{2l+1}{4\pi}.
 \tag{3.2}
\]
Use geodesic normal coordinates at a fixed point \(q\), identified with
\(\mathbb R^2\). For every finite Taylor order at \((x,y)=(0,0)\),
\[
 \frac{\mathcal K_l(\exp_q(x/l),\exp_q(y/l))}{C_l}
 \longrightarrow
 J_0(|x-y|)
 =\frac1{2\pi}\int_{S^1}e^{i\omega\cdot(x-y)}\,d\omega.
 \tag{3.3}
\]
Here the integral uses angular measure of total mass \(2\pi\).

For completeness, finite Taylor convergence follows directly from
\[
 P_l^{(r)}(1)=\frac{(l+r)!}{2^r r!(l-r)!},
 \qquad
 \exp_q(x/l)\cdot\exp_q(y/l)
 =1-\frac{|x-y|^2}{2l^2}+O(l^{-4})
 \tag{3.4}
\]
as a finite Taylor expansion in \(x,y\). For any chosen total Taylor
degree only finitely many \(r\) contribute. The limiting sum is
\(\sum_{r\geq0}(-1)^r|x-y|^{2r}/(4^r(r!)^2)\), which equals the integral
in (3.3) by expansion under that integral.

Represent a jet of exact order \(N\) at \(q\) by a sum of evaluation
derivatives in these coordinates, and let \(P_N(\xi)\) be its nonzero top
homogeneous polynomial. Differentiating (3.3) gives
\[
 \frac{\|\Pi_l J\|_2^2}{C_l l^{2N}}
 \longrightarrow
 \frac1{2\pi}\int_{S^1}|P_N(i\omega)|^2\,d\omega>0.
 \tag{3.5}
\]
Positivity holds because a nonzero homogeneous polynomial cannot vanish
on all of the real unit circle: homogeneity would make it vanish on all
of \(\mathbb R^2\). A mixed pairing of top jets of degrees \(N\) and \(N+1\),
normalized by \(C_l l^{2N+1}\), tends to zero. The integrand is a polynomial
of odd total degree in \(\omega\), so its integral is zero. This parity
fact is what prevents cancellation between the two principal symbols.

### 3.2 Off-diagonal jet estimates

If \(q\ne r\) and \(q\ne-r\), applying coordinate derivatives of total
order \(D\) in the two variables of the reproducing kernel gives
\[
 \partial^D\mathcal K_l(q,r)=O_D(l^{D+1/2}).
 \tag{3.6}
\]
One direct proof uses, for \(0<\vartheta<\pi\),
\[
 P_l(\cos\vartheta)
 =\frac1\pi\int_0^\pi
      (\cos\vartheta+i\sin\vartheta\cos\phi)^l\,d\phi.
 \tag{3.7}
\]
In a fixed neighborhood of the given two points,
\[
 |\cos\vartheta+i\sin\vartheta\cos\phi|^2
 =1-\sin^2\vartheta\sin^2\phi.
\]
After \(D\) derivatives, the absolute value of the integrand is bounded
by a constant times \(l^D\) times this base to a power at least \(l-D\).
The two endpoint Gaussian bounds give an integral \(O(l^{-1/2})\).
Multiplication by \(C_l=O(l)\) proves (3.6).

### 3.3 Proof first without antipodal pairs

Take the order of the zero distribution to be \(-\infty\). If \(F,W\)
are not both zero, put
\[
 n=\max(\operatorname{ord}F,\operatorname{ord}W-1)\geq-1.
 \tag{3.8}
\]
At each support point \(q\), let \(P_q\) denote the top polynomial of
degree \(n\) of \(F\), or zero if no such term exists; let \(Q_q\) denote
the top polynomial of degree \(n+1\) of \(W\), or zero if absent.
When \(n=-1\), all \(P_q\) are zero and the \(Q_q\) are constants.

Equations (2.8), (3.3), and the odd-degree cancellation imply that the
diagonal contribution to the squared norm in (3.1), divided by
\(C_l l^{2n}\), tends to
\[
 \sum_q\frac1{2\pi}\int_{S^1}
       \big(c^2|P_q(i\omega)|^2+d^2|Q_q(i\omega)|^2\big)\,d\omega.
 \tag{3.9}
\]
Every lower-order term contributes \(o(1)\) after this normalization.
For distinct nonantipodal support points, (3.6) shows that the
off-diagonal terms are \(O(l^{-1/2})\) after normalization. This includes
the \(W,W\) terms, since their two coefficients \(B_l/a_l\) contribute
\(O(l^{-2})\), and the mixed terms, whose one coefficient contributes
\(O(l^{-1})\).

At least one polynomial \(P_q\) or \(Q_q\) is nonzero by the definition
of \(n\), so (3.9) is strictly positive. This contradicts (3.1). Even
when \(n=-1\), the norm has positive leading squared size proportional
to \(C_l l^{-2}\), which is of order \(l^{-1}\), rather than rapid decay.

### 3.4 Antipodal pairs

Let \(\iota(\theta)=-\theta\), and use distribution pushforward
\(\langle\iota_*J,\phi\rangle=\langle J,\phi\circ\iota\rangle\).
The parity of degree-\(l\) harmonics gives the exact identity
\[
 \Pi_l(\iota_*J)=(-1)^l\Pi_lJ.
 \tag{3.10}
\]
Choose one representative from each antipodal class of the support.
Write \(F=F_q+F_{-q}\) in each such pair, allowing zero terms, and
move the latter distribution to \(q\) by \(\iota_*\). On even degrees,
its contribution is represented at \(q\) by
\(F_q+\iota_*F_{-q}\); on odd degrees it is represented by
\(F_q-\iota_*F_{-q}\). Do the same for \(W\).

The chosen representatives are pairwise nonantipodal. The preceding
proof works along either parity subsequence, since (2.8), (3.3), and
(3.6) hold on both. It therefore makes both the plus and minus
distributions vanish at each representative. Adding and subtracting
shows that the original \(F\) and \(W\) vanish. This proves Lemma 2.

## 4. Solving the exact distributional equations away from the poles

Suppose \(F=W=0\). Near a point where \(u\ne0\), division by the smooth
nonzero function \(u\) gives a real distribution
\(\lambda=\mu_R/u\). The equation \(F=0\) gives
\(\mu_I=v\lambda\), hence
\[
 \mu=Y\lambda.
 \tag{4.1}
\]
The same representation follows using \(v\) wherever \(v\ne0\).
Substituting into \(W\) yields
\[
 W=\operatorname{div}_{S^2}(X\lambda),\qquad
 X=u\nabla v-v\nabla u=(a\times b)\times\theta.
 \tag{4.2}
\]
The vector field \(X\) vanishes exactly at \(q_\pm\).

A nonzero finite jet \(\lambda\) supported at a point where \(X(q)\ne0\)
cannot satisfy \(\operatorname{div}(X\lambda)=0\). In any local chart,
if its top polynomial is \(P_N\), the top polynomial of that divergence
is, up to the distribution sign convention,
\[
 (X(q)\cdot\xi)P_N(\xi).
 \tag{4.3}
\]
This is a nonzero polynomial of degree \(N+1\), since the real polynomial
ring has no zero divisors. Lower-order terms cannot cancel it.
Because distinct support points can be tested in disjoint neighborhoods,
this excludes every part of \(\mu\) supported away from \(q_\pm\).

This argument is local. It does not assume that the original source
points, the screen, or any physical domain are rotationally invariant.

## 5. Exact solution at a polar point

Fix \(q=q_+\) or \(q_-\). Choose an orthonormal basis \(e_1,e_2\) of the
plane spanned by \(a,b\). In an orthographic chart around \(q\), set
\[
 x=e_1\cdot\theta,\qquad y=e_2\cdot\theta.
 \tag{5.1}
\]
The remaining coordinate is either \(+\sqrt{1-x^2-y^2}\) or its negative.
There is an invertible real matrix \(A\) such that
\[
 \binom u v=A\binom x y,\qquad
 \binom{\mu_R}{\mu_I}=A\binom{\nu_R}{\nu_I}.
 \tag{5.2}
\]
Substitution shows that \(F=W=0\) is equivalent to the same two equations
for \(x,y,\nu_R,\nu_I\), each multiplied by the nonzero number \(\det A\).

Represent the two real distributions at the chart origin as
\[
 \nu_R=P(D_x,D_y)\delta,\qquad
 \nu_I=Q(D_x,D_y)\delta,\qquad P,Q\in\mathbb R[\xi,\eta],
 \tag{5.3}
\]
where \(D_x,D_y\) mean positive evaluation derivatives, as in (1.6).
Multiplication of a jet by \(x\) or \(y\) corresponds to differentiation
of its polynomial with respect to \(\xi\) or \(\eta\). Thus
\[
 x\nu_I-y\nu_R=0
 \quad\Longleftrightarrow\quad
 Q_\xi-P_\eta=0.
 \tag{5.4}
\]
The spherical gradient formulas in this chart are
\[
 \nabla x\cdot\nabla\phi
 =(1-x^2)\phi_x-xy\phi_y,\qquad
 \nabla y\cdot\nabla\phi
 =-xy\phi_x+(1-y^2)\phi_y.
 \tag{5.5}
\]
Using (5.4), the terms with \(x^2,xy,y^2\) cancel as distributions:
\[
 \langle W/\det A,\phi\rangle
 =\langle\nu_I,\phi_x\rangle-\langle\nu_R,\phi_y\rangle.
 \tag{5.6}
\]
More explicitly, the removed terms equal the pairing of
\(-x\nu_I+y\nu_R\) with \(x\phi_x+y\phi_y\).
Therefore the second equation is precisely
\[
 \xi Q-\eta P=0.
 \tag{5.7}
\]
Since \(\xi,\eta\) are relatively prime, (5.7) gives
\[
 P=\xi H,\qquad Q=\eta H
 \tag{5.8}
\]
for a real polynomial \(H\). Equation (5.4) then reduces to
\[
 \eta H_\xi-\xi H_\eta=0.
 \tag{5.9}
\]
Its polynomial solutions are exactly \(H=h(\xi^2+\eta^2)\), with
\(h\in\mathbb R[t]\). For example, in the independent complex polynomial
coordinates \(\zeta=\xi+i\eta,\ \bar\zeta=\xi-i\eta\), the rotation
generator in (5.9) is diagonal on the monomials
\(\zeta^j\bar\zeta^k\), and its kernel consists of \(j=k\). Reality gives
real coefficients in \(h\).

Returning through (5.2), the complete kernel at this point consists of
real linear combinations of the jets
\[
 J_m=(D_a+iD_b)(D_x^2+D_y^2)^m\delta_q,\qquad m=0,1,2,\ldots.
 \tag{5.10}
\]
The directional operators in this formula are the constant coefficient
operators in the orthographic chart. In particular \(J_0=\eta_q\).

To express the answer intrinsically, the spherical Laplacian in this chart is
\[
 \Delta_{S^2}\phi
 =(\delta_{ij}-x_i x_j)\phi_{ij}-2x_i\phi_i,
 \qquad (x_1,x_2)=(x,y).
 \tag{5.11}
\]
For every homogeneous constant coefficient derivative polynomial of degree
\(N\), evaluating its action on \(x_i\phi_i\) at the origin multiplies its
action on \(\phi\) by \(N\); the summed expression \(x_i x_j\phi_{ij}\)
multiplies it by \(N(N-1)\). Applying this to (5.10), where \(N=2m+1\),
gives the exact distributional recurrence
\[
 \Delta_{S^2}J_m=J_{m+1}-(2m+1)(2m+2)J_m.
 \tag{5.12}
\]
Thus
\[
 J_m=
 \prod_{r=0}^{m-1}
   \big(\Delta_{S^2}+(2r+1)(2r+2)\big)\eta_q.
 \tag{5.13}
\]
The polynomials in this product are monic and have distinct degrees as
\(m\) varies. Their real span is the set of all real polynomials in
\(\Delta_{S^2}\). This proves exactly (1.8) as the solution set of \(F=W=0\).

## 6. Completion of Theorem 1 and explicit countertests

If \(\mathcal R_T(\mu-z)=0\) with smooth \(z\), (2.4) and (2.9) meet the
hypothesis of Lemma 2. Hence \(F=W=0\). Sections 4 and 5 prove (1.8).
Conversely, the calculation in Section 5 shows \(F=W=0\) for every
distribution in (1.8), and (2.4), (2.7) imply \(\mathcal R_T\mu=0\).
Taking \(z=0\) gives the remaining implication. Theorem 1 is proved.

The basic nonzero polar countertest also has a direct kernel calculation:
\[
 T\eta_q(\theta)
 =(a\cdot\theta+i b\cdot\theta)K'(\theta\cdot q)
 =Y(\theta)K'(\theta\cdot q).
 \tag{6.1}
\]
This sign is positive under convention (1.6). If the symbol
\(\nabla_q\delta_q\) is instead used for ordinary negative evaluation
derivatives, then \(\eta_q=-(a+i b)\cdot\nabla_q\delta_q\).
Since \(K'\) is real,
\(\operatorname{Im}(\overline Y T\eta_q)=0\) identically.
The source is nonzero: its evaluation on \(\phi(\theta)=a\cdot\theta\)
is \(|a|^2+i(a\cdot b)\), whose real part is positive.
The transferred field is also nonzero. Otherwise its degree-\(l\)
coefficients would vanish wherever \(a_l\ne0\), making \(\eta_q\) a
finite harmonic sum, hence a smooth distribution. A smooth distribution
supported at one point is zero, contradicting the preceding test.
Equivalently \(K'\) is not identically zero because infinitely many
nonconstant Legendre coefficients of \(K\) are nonzero.

Real polynomial Laplacians of this example remain in the exact kernel.
At the level of functions, if \(t=\theta\cdot q\), then
\[
 \Delta_{S^2}\big(YH(t)\big)
 =Y\big((1-t^2)H''(t)-4tH'(t)-2H(t)\big),
 \tag{6.2}
\]
which preserves a real scalar factor \(H\). This also checks the
classification's sufficiency directly, since \(T\) commutes with the
spherical Laplacian.

There are no nonzero atomic terms in this kernel. Among sources of order
at most two, the only possibilities are real multiples of \(\eta_{q_+}\)
and \(\eta_{q_-}\); a genuine quadrupole cannot occur. Higher exceptions
have odd top order \(1,3,5,\ldots\), with the lower-order terms fixed by
(5.12). Thus an arbitrary complex tangential dipole at a polar point
does not automatically escape the obstruction: its two real vector
coefficients must be the same real multiple of \(a\) and \(b\).

## 7. Application to the resonant spherical transfer and exact scope

For the synchronous radial construction, let \(\alpha\) and \(\beta\)
be the first and second positive zeros of \(j_1\), and use the regular
inner-sphere transfer
\[
 a_1=0,\qquad
 a_l=\frac{j_l(\alpha)}{j_l(\beta)}\quad(l\ne1).
 \tag{7.1}
\]
The parent pole theorem establishes that the denominators in (7.1)
are nonzero. For fixed positive \(x\), the power series for spherical
Bessel functions gives
\[
 j_l(x)=\frac{x^l}{(2l+1)!!}
       \left(1-\frac{x^2}{2(2l+3)}+O(l^{-2})\right).
 \tag{7.2}
\]
The remainder follows by bounding the terms of order at least two in
the fixed-\(x\) series by a constant times \(l^{-2}\). Consequently
(1.2) holds with \(\rho=\alpha/\beta\in(0,1)\). Theorem 1 therefore
applies to this exact regular transfer. Its proof did not require any
information about the exceptional finite degrees.

In particular, suppose two fixed window centers \(q_1,q_2\) satisfy
\[
 Y(q_i)=g_i\ne0,\quad i=1,2,
 \qquad \operatorname{Im}(\overline{g_1}g_2)\ne0.
 \tag{7.3}
\]
The independence of these two complex values also guarantees that the
real vectors defining the degree-one function \(Y\) are independent.
For every nonzero finite-jet distribution \(\mu\) supported at these
centers and every smooth complex correction \(z\),
\[
 \operatorname{Im}\big(\overline Y\,T(\mu-z)\big)
 \not\equiv0.
 \tag{7.4}
\]
In particular \(z=hY\), for any real smooth wall correction \(h\), cannot
compensate such a finite-jet source in the phase equation. The support
points need not satisfy a nonantipodality hypothesis for this theorem.

The sole new conclusion about the original window problem in this
packet is the exact implication (7.4), conditional on obtaining a
nonzero finite-jet limit and the stated degree-one limiting field.
This packet does not prove a distributional aperture moment expansion,
the normalization or nonvanishing of its limit, uniform control of a
moving-wall remainder, or a closed-zero-domain exclusion for every dark
or critical family. Those are separate analytic arrows. The controller
is developing the actual dark-layer moment bridge independently.

For audit clarity, no physical counterexample is contained here:
(6.1) is a counterexample to an overextended finite-jet phase lemma.
It is supported exactly where \(Y=0\), while (7.3) places the relevant
matched-load window centers away from those two exceptional points.

## 8. Dependency and verification record

The new proof uses the exact adjacent-degree product formula, elementary
Legendre reproducing kernels and parity, their finite diagonal Taylor
limit, the off-diagonal integral estimate (3.7), and explicit polynomial
algebra for point-supported distributions. Their load-bearing steps are
expanded above. No numerical experiment or numerical quadrature is used.

The application (7.1) additionally uses the already frozen pole theorem
only to identify its operator and exclude other vanishing denominators.
The abstract Theorem 1 is independent of that pole theorem and independent
of the unverified physical moving-window bridge.

Status: complete bounded author candidate, awaiting any fresh independent
verification arranged by the controller. Original A remains open; B is
untouched.


# Complete denominator-isolation appendix

Here alpha and beta are the first and second positive j1 zeros; r_*=alpha/k, R_*=beta/k.


The positive j_1 zeros solve tan z=z and are simple. At either root z,

    j_0(z)=cos z!=0,       j_1'(z)=j_0(z).

At beta, recurrence gives

    j_2(beta)=-cos beta,
    j_3(beta)=-5 cos beta/beta,
    j_4(beta)=cos beta(1-35/beta^2)>0.                           (2.1)

Here cos beta>0 and beta>2pi>6.

For angular degree l, the squared radial Dirichlet zeros are the eigenvalues on (0,1) of

    -w''+l(l+1)w/r^2,

with the regular Dirichlet condition at zero and Dirichlet condition at one. The forms have common H^1_0 domain by Hardy's inequality. Min-max and the strictly larger centrifugal potential show that each fixed-index zero increases strictly with l.

In particular the second zero of j_4 is larger than beta. Since j_4 is positive near zero and at beta, and its zeros are simple, its first zero cannot be below beta: that would require two sign changes before beta. Hence its first zero is above beta. Every degree l>=4 has its first zero still larger. Together with (2.1) and j_0(beta)!=0, only degree one is resonant at beta.

Choose a small closed interval I about R_* on which j_1'(kR)!=0, all other angular denominators stay nonzero, and the only degree-one zero is R_*. The same reasoning shows j_l(alpha)!=0 for l!=1: for l>=2 the first zero is larger than alpha, and j_0(alpha)!=0.



# Dependency appendix: Complete exact pole removal, disk limit and physical screen/thickening foundations

# Synchronous second-radial resonance: exact reduction and a closed-node exclusion

RH_MODE: AUDIT_RH. Contract: A_INDEPENDENT_RELAY_V1_20260908. This is a new author-side candidate, not a fresh native result. The original k>0, d in S^2 and coefficient-one incident wave p(x)=exp(ik d dot x) are fixed. No B activity, recursive team, installation, or native submission was used.

## 1. Precise result

Let alpha and beta be the first and second positive zeros of j_1:

    pi<alpha<3pi/2,       2pi<beta<5pi/2.

Put r_*=alpha/k and R_*=beta/k. Choose two nonparallel directions omega_1,omega_2, and two geodesic disk windows of physical radius epsilon centered at R omega_i on S_R. Let U_(R,epsilon) be the exact finite-energy Dirichlet screen total field for the sphere with these windows removed. Its incident wave is exactly p.

Let g_R be the exterior normal derivative of the physical closed-sphere total field on S_R. Assume

    Im(conjugate(g_(R_*)(R_*omega_1)) g_(R_*)(R_*omega_2))!=0.       (1.1)

Such pairs exist at R_*; the fixed-incident exterior Cauchy/constant-phase argument proves that g_(R_*) cannot take values in one real line, and a small perturbation makes the two axes nonparallel.

Let kappa>0 be the disk constant defined by

    2|D| psi_0=1 on the unit disk,  psi_0=0 off that disk,
    kappa=integral psi_0.

Set C_*=3/(4pi R_*^2), q=omega_1 dot omega_2, and suppose

    [R(epsilon)-R_*]/epsilon^3 -> s,
    s not in {0,-kappa C_*(1+q),-kappa C_*(1-q)}.                  (1.2)

Then there are a direction theta_0 and h>0, with

    0<r_*-h<r_*+h<R_*,

such that, for every sufficiently small epsilon,

    U_(R(epsilon),epsilon)(r theta_0)!=0
        for all r in [r_*-h,r_*+h].                             (1.3)

Consequently no nonempty open zero-boundary domain Omega can satisfy

    B_(r_*-h) subset Omega,       closure(Omega) subset B_(r_*+h),
    U_(R(epsilon),epsilon)=0 on the entire boundary(Omega).       (1.4)

No smoothness or radial-graph condition is imposed on Omega. Thus a closed zero surface surrounding the origin and remaining in this fixed thin annulus around the first j_1 zero sphere is excluded in the stated synchronous regime.

For each such epsilon, the same exclusion holds for sufficiently thin smooth physical thickenings of the screen. The thickness must be chosen last, depending on epsilon. This is an application of the previously proved fixed-screen thickening theorem; no uniform thickness rate is asserted here.

The exceptional scales in (1.2) are not discarded as nonexistent. The exact reduction below remains valid there, but the stated limiting inversion and the ensuing exclusion do not.

## 2. The second j_1 pole is isolated from every other angular degree

The positive j_1 zeros solve tan z=z and are simple. At either root z,

    j_0(z)=cos z!=0,       j_1'(z)=j_0(z).

At beta, recurrence gives

    j_2(beta)=-cos beta,
    j_3(beta)=-5 cos beta/beta,
    j_4(beta)=cos beta(1-35/beta^2)>0.                           (2.1)

Here cos beta>0 and beta>2pi>6.

For angular degree l, the squared radial Dirichlet zeros are the eigenvalues on (0,1) of

    -w''+l(l+1)w/r^2,

with the regular Dirichlet condition at zero and Dirichlet condition at one. The forms have common H^1_0 domain by Hardy's inequality. Min-max and the strictly larger centrifugal potential show that each fixed-index zero increases strictly with l.

In particular the second zero of j_4 is larger than beta. Since j_4 is positive near zero and at beta, and its zeros are simple, its first zero cannot be below beta: that would require two sign changes before beta. Hence its first zero is above beta. Every degree l>=4 has its first zero still larger. Together with (2.1) and j_0(beta)!=0, only degree one is resonant at beta.

Choose a small closed interval I about R_* on which j_1'(kR)!=0, all other angular denominators stay nonzero, and the only degree-one zero is R_*. The same reasoning shows j_l(alpha)!=0 for l!=1: for l>=2 the first zero is larger than alpha, and j_0(alpha)!=0.

## 3. Remove the pole before taking the aperture limit

Use a real orthonormal degree-one basis on S_R:

    e_j^R(R theta)=sqrt(C_R) theta_j,
    C_R=3/(4pi R^2),       j=1,2,3.

Write E_R t=sum_j t_j e_j^R and E_R^* h=(integral h e_j^R dS)_j, so Pi_1=E_R E_R^* is the degree-one projection.

The interior-minus-outgoing-exterior interface operator has multipliers

    b_l(R)=k j_l'(kR)/j_l(kR)-tau_l(R),
    tau_l(R)=k h_l^(1)'(kR)/h_l^(1)(kR).

For R!=R_* set gamma_R=k j_1'(kR)/j_1(kR). Define the pole-removed operator A_R at ALL R in I by

    A_R on l!=1: multiplier b_l(R);
    A_R on l=1: multiplier -tau_1(R).

Then the exact identity away from the pole is

    B_R=A_R+gamma_R Pi_1.                                  (3.1)

The A_R are continuous through R_*. Relative to the Laplace interface operator B_0,R with multipliers (2l+1)/R, the difference A_R-B_0,R is uniformly bounded on L^2(S_R), for R in I. For large l this follows from the fixed-positive-argument recurrences

    b_l(R)=(2l+1)/R-k j_(l+1)(kR)/j_l(kR)
                         -k h_(l-1)^(1)(kR)/h_l^(1)(kR),

whose last ratios are O(1/l), uniformly on the compact kR interval. The finite remaining modes are bounded after the degree-one pole is removed. The leading fixed-argument power series

    j_l(z)=z^l/(2l+1)!![1+O(1/l)],
    y_l(z)=-(2l-1)!!z^(-l-1)[1+O(1/l)]

and their recurrences give precisely these uniform bounds.

Let V_(R,epsilon) be the closure in H^(1/2)(S_R) of smooth functions compactly supported in the two open windows, extended by zero elsewhere. The Laplace form is

    q_0,R(h)=1/(2pi) double_integral
                   |h(x)-h(y)|^2/|x-y|^3 dS_x dS_y
                +(1/R) integral |h|^2.                     (3.2)

The constant follows from the ball's Laplace Poisson kernel and Kelvin transform: B_0,R=2 Lambda_int,0+1/R. On functions supported in the two windows, integrating against an exterior annulus of size epsilon gives uniformly

    ||h||_2^2<=C epsilon q_0,R(h).

Therefore, for all sufficiently small epsilon uniformly in R in I,

    Re <A_R h,h> >= q_0,R(h)/2.                            (3.3)

Let S_(R,epsilon) be the inverse of this restricted variational operator: S f is the unique h in V with <A_R h,v>=integral f conjugate(v) for all v in V.

The singular degree has been removed BEFORE asserting uniform coercivity. Applying the fixed-R estimate to B_R itself would be invalid in this regime.

## 4. Exact three-dimensional effective equation, including the pole

Define

    M=E_R^* S E_R,       b=E_R^* S g_R,
    sigma_R=j_1(kR)/(k j_1'(kR)).                            (4.1)

All these quantities are defined at R=R_*, and sigma_(R_*)=0. The exact screen equation is equivalent to

    (sigma_R I+M)t=b,                                      (4.2)
    h=S(g_R-E_R t),       E_R^*h=sigma_R t.                 (4.3)

For R!=R_* this is simply finite-rank elimination in (3.1), with t=gamma_R E_R^*h. At the pole it is the Fredholm-compatible continuation, not an assignment of a value to a divergent logarithmic derivative.

The interior solution is exactly

    U_in(x)= [j_1(k|x|)/(k j_1'(kR))] E_R(xhat)t
                        +P_R^reg h(x),                    (4.4)

where P_R^reg uses all interior Poisson modes except l=1. Its trace is

    sigma_R E_R t+(I-Pi_1)h=h.

Its normal derivative has resonant part E_R t. Thus A_R h+E_R t=g_R is precisely the weak normal matching on the open windows, including when R=R_*. The exterior field is the closed-sphere physical field plus the outgoing exterior Poisson extension of h. The traces match and vanish on the screen, so the resulting field is the exact connected-complement finite-energy screen solution with incident p.

The matrix in (4.2) is invertible for every real R in I and every sufficiently small positive epsilon. Here is a direct proof. The imaginary part of A_R is minus the imaginary part of the outgoing exterior DtN. Its eigenvalues satisfy

    Im tau_l=1/[k R^2 |h_l^(1)(kR)|^2]>0.

For c!=0 let v=S E_R c. The load E_R c cannot vanish on an open window unless c=0, so v!=0. The variational identity gives

    a_R(v,v)=conjugate(c^* M c),
    Im(c^* M c)=Im<T_ext v,v>>0.                            (4.5)

Since sigma_R is real, sigma_R I+M has strictly positive Hermitian imaginary part and no kernel.

Finally, the Bessel equation at beta gives

    sigma_R=(R-R_*)+O((R-R_*)^2).                           (4.6)

Thus sigma, not an uncontrolled infinite pole coefficient, is the natural detuning variable.

## 5. Uniform aperture moments for the regular operator

For a smooth load f with uniformly bounded derivatives, (3.3) gives

    q_0,R(S f)=O(epsilon^3),   ||S f||_2=O(epsilon^2),
    ||S f||_1=O(epsilon^3).                                 (5.1)

The constants are uniform for R in I. On a window centered at q_i=R omega_i, rescale physical geodesic coordinates by x=exp_(q_i)(epsilon y) and h(x)=epsilon H_i(y). The normalized weak equation converges to

    2|D| H_i=f(q_i) on the unit disk,
    H_i=0 off the disk.                                    (5.2)

For clarity, the proof uses the exact kernel (3.2). Its local distances and area measures converge to the planar ones uniformly relative to the fractional kernel. The H^(1/2) energy bound controls the local errors by Cauchy--Schwarz. Tails beyond rescaled radius M are bounded by C/M and then removed. The other window stays a fixed distance away. The uniformly L^2-bounded A_R-B_0,R contributes O(epsilon^4) to the bilinear equation, whereas its principal scale is epsilon^3. These errors vanish uniformly even when R depends on epsilon.

The limiting disk space is the closure of C_c^infinity of the disk in H^(1/2)(R^2). A supported function can be contracted into the disk and then mollified, so no edge trace identification is presumed. The flat form is coercive by interaction with the zero exterior. Uniqueness identifies every weak limit in (5.2), and the integral moments converge.

Consequently, along any R(epsilon)->R_*,

    epsilon^-3 S f dS  -> kappa sum_i f(R_*omega_i) delta_(R_*omega_i)
                                                               (5.3)

weakly against smooth tests, with uniformly bounded total variation. For smooth Poisson kernels on a fixed interior compact set, the same assertion gives convergence of all derivatives of their integrals.

Put v_i=sqrt(C_*) omega_i, let V be the 3 by 2 matrix with columns v_i, and let g=(g_1,g_2)^T with g_i=g_(R_*)(R_*omega_i). Equations (5.1)--(5.3) give

    M/epsilon^3 -> kappa V V^T,
    b/epsilon^3 -> kappa V g.                              (5.4)

This is a uniform regular-part argument; it does not exchange a fixed-R singular estimate with R->R_*.

## 6. The bright epsilon^3 scale and the next interior field

Under (1.2), the limiting matrix

    s I+kappa V V^T

is invertible. Its eigenvalues are s on the direction perpendicular to the two window centers, and s+kappa C_*(1+q), s+kappa C_*(1-q) on their plane. From (4.2) and (5.4),

    t->t_0=kappa(s I+kappa V V^T)^-1 Vg.

Define the effective window loads

    f=g-V^T t_0=s(s I_2+kappa V^T V)^-1 g.                  (6.1)

The matrix multiplying g is real and invertible. Assumption (1.1) therefore implies Im(conjugate(f_1)f_2)!=0. Moreover,

    t_0=(kappa/s)V f.                                      (6.2)

Let

    A_epsilon(theta)=E_R(theta)t/[k j_1'(kR)].

Its limit is

    A_0(theta)=D [f_1(theta dot omega_1)+f_2(theta dot omega_2)],
    D=kappa C_* /[s k j_1'(beta)] !=0,                    (6.3)

where D is real. Formula (4.4) gives the exact decomposition

    U_(R,epsilon)(r theta)
        =j_1(kr) A_epsilon(theta)+epsilon^3 W_epsilon(r theta),
    W_epsilon=epsilon^-3 P_R^reg h.                        (6.4)

The forcing g_R-E_R t converges smoothly to the loads in (6.1), so (5.3) yields, on every fixed compact ball inside B_(R_*),

    W_epsilon -> W_0
       =kappa sum_i f_i K_*^reg(.,R_*omega_i)               (6.5)

in every C^m norm. Here

    K_*^reg(r theta,R_*omega)
      =1/(4pi R_*^2) sum_(l!=1)(2l+1)
                  j_l(kr)/j_l(beta) P_l(theta dot omega).

All remaining denominators are nonzero, and the series converges with every derivative on compact interior balls.

## 7. A nonzero phase residual on the first radial zero sphere

At r=r_*, write

    tau(mu)=1/(4pi R_*^2) sum_(l!=1)(2l+1)
                         j_l(alpha)/j_l(beta) P_l(mu).

It is real analytic. Its degree-zero coefficient is

    j_0(alpha)/[4pi R_*^2 j_0(beta)] !=0.                   (7.1)

Let mu_i=theta dot omega_i. From (6.3)--(6.5),

    Im(conjugate(A_0(theta)) W_0(r_*theta))
      =D kappa Im(conjugate(f_1)f_2)
                      [mu_1 tau(mu_2)-mu_2 tau(mu_1)].      (7.2)

The bracket is not identically zero. If it were, the map theta->(mu_1,mu_2) has an image containing a neighborhood of (0,0), because the two directions are nonparallel. Thus

    x tau(y)-y tau(x)=0

for all sufficiently small real x,y. Fixing a small x!=0 shows tau(y)=c y near zero. Analyticity extends that identity throughout (-1,1), contradicting its nonzero degree-zero coefficient (7.1).

Choose theta_0 with the nonzero value in (7.2). Continuity supplies h>0 such that

    Im(conjugate(A_0(theta_0)) W_0(r theta_0))

stays bounded away from zero on [r_*-h,r_*+h]. Importantly, the exact resonant term in (6.4) contributes no phase residual:

    Im(conjugate(A_epsilon(theta_0))
              j_1(kr) A_epsilon(theta_0))=0.

Therefore (6.5) gives, uniformly on that interval,

    epsilon^-3 Im(conjugate(A_epsilon(theta_0))
                          U_(R,epsilon)(r theta_0))
      -> Im(conjugate(A_0(theta_0)) W_0(r theta_0)) !=0.

This proves (1.3). It also shows why merely moving the candidate nodal sphere by a real normal displacement cannot remove this residual.

If an Omega satisfying (1.4) existed, the ray r theta_0 starting in its inner ball would have a first exit before leaving the outer ball. That exit is a boundary point in the interval where (1.3) says the field is nonzero. This proves the announced exclusion.

For a smooth physical thickening, the fixed-screen convergence theorem gives a sufficiently small thickness, depending on epsilon, for which the field difference on this compact radial segment is smaller than the positive minimum in (1.3). The same ray obstruction persists. The inner compact ball is contained in its connected exterior for all such small thicknesses.

## 8. The third mode really has an epsilon^5 scale

The rank deficiency in (5.4) is geometric and cannot be ignored. Let n be a unit normal to the plane P=span(omega_1,omega_2). Reflection in P preserves the sphere, both circular windows, and A_R. The basis function e_n is odd, while every degree-one function with axis in P is even. Thus the exact matrix M is block diagonal between P and R n:

    M_(n,P)=M_(P,n)=0.                                     (8.1)

Let Psi_1 be the unique disk solution 2|D|Psi_1=y_1, zero off the disk, and put

    kappa_1=integral y_1 Psi_1>0.

For a load f vanishing at both window centers, the same uniform argument as in section 5 uses h=epsilon^2 H and the limiting linear load grad_S f(q_i) dot y. The energy is O(epsilon^5), and pairing with another such load gives

    epsilon^-5 integral (S f) g dS
       -> kappa_1 sum_i grad_S f(q_i) dot grad_S g(q_i).     (8.2)

For complex loads this is the bilinear identity; real basis loads give its positive diagonal. Rotational symmetry of the disk makes the two coordinate constants equal and the mixed constant zero.

Since grad_S e_n(q_i)=sqrt(C_*) n/R_*, (8.2) gives

    M_nn/epsilon^5 -> c_5=2 kappa_1 C_*/R_*^2>0.            (8.3)

The restricted operator is symmetric in the complex bilinear pairing, so

    b_n=integral (S e_n) g_R.

The function S e_n is odd under reflection in P; the even part of g_R contributes zero. The odd part vanishes at both centers. Hence

    b_n/epsilon^5 -> b_5
       =kappa_1 sum_i grad_S e_n(q_i) dot grad_S g_(R_*)(q_i).
                                                               (8.4)

In particular, if [R-R_*]/epsilon^5->s_5 with s_5!=-c_5,

    t_n -> b_5/(s_5+c_5),                                  (8.5)

while the planar component has the leading limit determined by

    kappa (V V^T)|_P t_P=kappa Vg.

This exhibits a different synchronous scale. At that scale the leading effective loads at the window centers vanish, so the epsilon^3 residual used in section 7 is zero. Higher aperture moments are genuinely needed; one cannot extend (1.3) to this regime by continuity in s.

## 9. Radiation enters the bright matrix one order of coupling later

For completeness the exact identity (4.5) also identifies the scale of the imaginary matrix part. The imaginary outgoing DtN has a smooth real kernel J_R(x,y), since its positive harmonic multipliers 1/[kR^2|h_l^(1)(kR)|^2] decay faster than every power of l.

The measures epsilon^-3 S E_R c dS have uniformly bounded total variation and converge to kappa sum_i (v_i dot c) delta_(q_i). Applying this to the smooth quadratic kernel gives

    epsilon^-6 Im(c^* M c)
       -> kappa^2 sum_(i,j)
           conjugate(v_i dot c) J_(R_*)(q_i,q_j)(v_j dot c).
                                                               (9.1)

The two-point kernel matrix is positive definite: all its harmonic weights are positive, and a nonzero finite combination of distinct point masses has a nonzero spherical-harmonic coefficient. Thus the limit is strictly positive for nonzero c in P.

The bright radiative imaginary part is therefore of order epsilon^6, whereas its leading real shift is epsilon^3. Locating a resonance within its epsilon^6 width requires the intervening real corrections to M. The leading matrix (5.4) alone does not locate that resonance accurately enough.

## 10. Scope and unresolved cases

The new result covers a true simultaneous limit and gives a complete exclusion for the nondegenerate bright epsilon^3 scale (1.2). It neither applies a fixed-R theorem uniformly through the pole nor mistakes the leading spherical zero set for an exact boundary.

It does not resolve s=0, the two bright singular values, the dark resonance s_5=-c_5, or an arbitrary nonaxisymmetric moving outer wall. The latter requires its own shape expansion. The companion REAL_SHAPE_PHASE_OBSTRUCTION.md proves that the natural first-order smooth-shape phase equation has no solution when its aperture term contains a nonzero finite point source and the leading degree-one mode has independent real and imaginary parts. That is an exact linearized obstruction; transferring it to all moving-wall families requires a proved remainder statement.

The first unclosed condition for the untouched degenerate synchronous regimes is the next nonzero aperture-moment and pole-shift expansion together with the actual real boundary-phase equation. No original equal-far-field obstacle pair has been constructed or excluded in full.


# Complete dependency appendix: physical screen and fixed-screen thickening

# Complete candidate proof: physical exterior phase vortex

Status: AUTHOR_CANDIDATE_UNVERIFIED. This file is the complete mathematical input, including the window and thickening limits. No numerical root, native verification, or original-goal completion is asserted.

Throughout, k>0 and d in S^2 are the originally fixed values, p(x)=exp(ik x dot d) has coefficient one, and outgoing spherical waves use exp(ikr)/r. All surfaces and auxiliary parameters below are chosen in these physical coordinates. Standard variational pairings are linear in the first entry and conjugate-linear in the second.

## 1. The spherical interface operator

Write S_R={|x|=R}. Initially fix R such that k^2 is not a Dirichlet eigenvalue of B_R. If h in H^(1/2)(S_R), denote by P_int h the regular interior Helmholtz solution with trace h, and by P_ext h the outgoing exterior Helmholtz solution with trace h. Both maps and their normal traces are defined by spherical harmonic expansion and extend continuously to the usual trace spaces. Normals in both normal traces point in the increasing-r direction. Set

    B_k h = partial_r P_int h - partial_r P_ext h.

On a degree-l spherical harmonic this operator has eigenvalue

    b_l(k,R)=k[j_l'(kR)/j_l(kR)-h_l^(1)'(kR)/h_l^(1)(kR)].       (1.1)

The real positive argument has h_l^(1)!=0: its real and imaginary parts j_l,y_l cannot vanish together, by their nonzero Wronskian. Nonresonance supplies j_l(kR)!=0.

At zero frequency the interior and decaying exterior eigenvalues are l/R and -(l+1)/R. Consequently

    B_0 Y_lm=(2l+1)Y_lm/R.

The fixed-positive-argument large-order expansions give

    j_l'(z)/j_l(z)=l/z+O(1/l),
    h_l^(1)'(z)/h_l^(1)(z)=-(l+1)/z+O(1/l).                    (1.2)

For clarity, these follow by inserting the leading fixed-z power series for j_l and y_l into their logarithmic derivatives; equivalently use their order recurrences and the ratios j_(l+1)/j_l=O(1/l), h_(l-1)^(1)/h_l^(1)=O(1/l). In particular the exact recurrence gives

    b_l(k,R)=(2l+1)/R-k j_(l+1)(kR)/j_l(kR)
                         -k h_(l-1)^(1)(kR)/h_l^(1)(kR)

for l>=1. The leading terms are j_l(z)=z^l/(2l+1)!![1+O(1/l)] and y_l(z)=-(2l-1)!!z^(-l-1)[1+O(1/l)]. The power-series remainders are uniform on each compact positive z interval, so the two displayed ratios are O(1/l); the finite remaining l are covered by nonresonance and the Hankel Wronskian. These are the ordinary fixed-argument, large-order expansions, not a high-frequency approximation.

Thus, for this fixed nonresonant R,

    B_k=B_0+E_R,      ||E_R||_(L2 -> L2) < infinity.            (1.3)

The constant may diverge as R approaches an interior resonance; we never assume otherwise.

The exact Laplace interface quadratic form is

    q_0(h,h)=<B_0 h,h>
      = (1/(2pi)) integral_(S_R) integral_(S_R)
            |h(x)-h(y)|^2/|x-y|^3 dS_x dS_y
        +(1/R) integral_(S_R)|h|^2 dS.                         (1.4)

One way to verify the constant is to differentiate the ball's Poisson kernel: the interior Laplace normal map is

    Lambda_int,0 h(x)=(1/(2pi)) PV integral_(S_R)
                       (h(x)-h(y))/|x-y|^3 dS_y.

The Kelvin transform gives Lambda_ext,0=-Lambda_int,0-1/R. Symmetrizing the displayed integral proves (1.4). This also proves the equivalence of q_0 with the H^(1/2)(S_R) norm. All formulas first hold for smooth h and extend by completion.

## 2. Two small windows: exact equation and uniform estimates

Fix two different, non-antipodal directions omega_1,omega_2, and let q_j=R omega_j. Let W_(epsilon,j) be the geodesic disk of radius epsilon around q_j; epsilon is sufficiently small that their closures are disjoint. Let W_epsilon be their union and

    Sigma_(R,epsilon)=S_R\W_epsilon.

This auxiliary screen is compact and has two smooth boundary circles. Its complement is connected. Let V_epsilon be the closure of C_c^infinity(W_epsilon) in H^(1/2)(S_R), extended by zero outside W_epsilon.

Let U_R^closed be the physical field for the solid closed sphere B_R, and put g_R=partial_r U_R^closed on S_R. The two-window screen solution is given exactly by

    U_in=P_int h_epsilon,
    U_out=U_R^closed+P_ext h_epsilon,                           (2.1)

where h_epsilon in V_epsilon solves

    <B_k h_epsilon,v>=integral_(W_epsilon) g_R conjugate(v)dS
                         for every v in V_epsilon.            (2.2)

Indeed, the traces from the two sides coincide with h_epsilon, both vanish on the screen, and (2.2) imposes equality of the normal derivatives across the open windows. The resulting global H1_loc field is a weak Helmholtz solution off the screen. It has exactly incident p and an outgoing remainder. Uniqueness follows from Green's identity, the outgoing flux identity, Rellich and continuation on the connected screen complement. The variational formulation below proves existence at sufficiently small epsilon.

For h supported in W_epsilon,

    ||h||_L2^2 <= C epsilon q_0(h,h).                          (2.3)

This estimate follows directly from (1.4): for x in a window take y outside both windows in a fixed-multiple-epsilon annular region around that window. It has area bounded below by c epsilon^2, its distances to x are bounded above by C epsilon, and h(y)=0. Integrating this portion of the nonnegative double integral gives q_0>=c epsilon^(-1)||h||_L2^2. The constants depend on the fixed sphere and separated window centers, not epsilon.

By (1.3) and (2.3), for sufficiently small epsilon (with R fixed),

    Re <B_k h,h> >= (1-C_R C epsilon)q_0(h,h)
                  >= q_0(h,h)/2.                             (2.4)

Lax--Milgram on V_epsilon therefore gives the unique h_epsilon. Since g_R is smooth, its L2 norm on the windows is O(epsilon). Testing by h_epsilon and using (2.3) proves

    q_0(h_epsilon,h_epsilon)<=C epsilon^3,
    ||h_epsilon||_L2^2<=C epsilon^4.                          (2.5)

These are estimates for the exact solution of (2.2). No point-interaction model is substituted for the windows.

## 3. The epsilon^3 transmission limit

Use geodesic coordinates x_(epsilon,j)(y)=exp_(q_j)(epsilon y) for |y|<1, with orthonormal tangent coordinates, and define

    H_(epsilon,j)(y)=h_epsilon(x_(epsilon,j)(y))/epsilon,

extended by zero outside the unit disk D in R^2. The estimates (2.5), the exact kernel (1.4), and the uniformly smooth coordinate maps give boundedness of H_(epsilon,j) in H^(1/2)(R^2). The zero extension has support in closure(D).

Here is a detailed account of this localization, including the tails. In a fixed coordinate neighborhood of q_j the metric and distance are uniformly comparable to their planar counterparts. Rescaling its double integral in (1.4) divides q_0 by epsilon^3 and bounds the planar seminorm on every fixed disk |y|<M. The omitted planar tail outside a fixed M>2 is bounded by C||H_(epsilon,j)||_L2^2/M, because H is supported in D and the kernel is |x-y|^(-3). The rescaled L2 norm is bounded by epsilon^(-4)||h_epsilon||_L2^2. These facts give the full uniform H^(1/2) bound.

The space of H^(1/2)(R^2) functions supported in closure(D) equals the closure of C_c^infinity(D). For this disk, no delicate edge trace assertion is needed: first contract a supported function by H(y)->H(y/rho), rho<1, which converges in H^(1/2) as rho increases to one; then mollify while keeping support inside D. Thus each weak limit belongs to this closed space, denoted V_D.

Take a weakly convergent subsequence H_(epsilon,j) -> H_j. In (2.2) test with a function supported in one window and equal to epsilon psi(y) in its coordinates, with psi in C_c^infinity(D). After dividing by epsilon^3, (1.4) converges to

    a_flat(H_j,psi)
      = (1/(2pi)) integral_(R2) integral_(R2)
           (H_j(x)-H_j(y)) conjugate(psi(x)-psi(y))
                           /|x-y|^3 dxdy
      = g_R(q_j) integral_D conjugate(psi).                    (3.1)

The bilinear limit can be justified without postulating convergence of an unknown strong profile. On every fixed rescaled disk the metric coefficients and the rescaled kernel approach the flat ones uniformly relative to |x-y|^(-3). Cauchy--Schwarz in the uniformly bounded fractional seminorm controls the resulting error. Pairing the limiting flat form with the fixed smooth psi then passes through weak H^(1/2) convergence. For points outside radius M the preceding tail bound, applied bilinearly, is uniform and tends to zero as M tends to infinity. Contributions from the other window are O(epsilon^6) before normalization (the centers remain a positive distance apart and each L1 trace is O(epsilon^3)); the remaining far-sphere and (1/R)L2 terms are O(epsilon^4). Finally the E_R term in (1.3) is bounded by C_R||h_epsilon||_L2||v_epsilon||_L2=O(epsilon^4). All vanish after division by epsilon^3. The right side converges by smoothness of g_R and the area Jacobian. This proves (3.1).

The form a_flat is exactly the form of 2|D| and is coercive on V_D, by the same outside-support argument used in (2.3). Let psi_0 in V_D solve

    a_flat(psi_0,psi)=integral_D conjugate(psi),   psi in V_D.

It is real, by uniqueness, and

    kappa:=integral_D psi_0=a_flat(psi_0,psi_0)>0.              (3.2)

Strict positivity follows because the right-hand-side functional is nonzero and hence psi_0!=0. Therefore H_j=g_R(q_j)psi_0. Uniqueness of each weak limit gives convergence of the whole family, and in particular convergence of its integral moments.

For x in a fixed compact subset K of B_R the interior Poisson representation is

    U_in(x)=sum_j integral_(W_(epsilon,j)) K_R(x,y)h_epsilon(y)dS_y.

Every x derivative of K_R is smooth as a function of y in these windows. Also ||h_epsilon||_L1=O(epsilon^3). Replacing y by q_j in any fixed x derivative thus has O(epsilon^4) error, uniformly on K. Using the weak integral-moment convergence proves, for every finite m,

    epsilon^(-3) U_(R,epsilon)|_K
      -> kappa sum_j g_R(q_j)K_R(.,q_j) in C^m(K).             (3.3)

R has been fixed throughout sections 1--3. No estimate uniform through an interior pole was invoked.

## 4. A resonant pole with two independent complex coefficients

Let alpha be the first positive zero of j_1, equivalently the unique root of tan alpha=alpha in (pi,3pi/2), and put R_0=alpha/k. This zero is simple: j_1'(alpha)=j_0(alpha)!=0. No other angular degree has a zero at alpha. For l=0 its zeros are positive multiples of pi. For l>=2 the first radial Dirichlet eigenvalue is strictly larger than that for l=1, by the one-dimensional Rayleigh quotient with centrifugal potential l(l+1)/r^2; subsequent zeros are larger still. Thus the degree-one pole is isolated, with its three angular modes.

Although the interior ball is resonant at R_0, the exterior physical closed-sphere field and g_R are regular there. In fact its normal derivative has the convergent spherical expansion

    g_R(R omega) = -i/(kR^2) sum_(l>=0)
                       (2l+1)i^l P_l(omega dot d)/h_l^(1)(kR), (4.1)

obtained from the spherical Bessel Wronskian. The reciprocal Hankel coefficients decay faster than exponentially in l, uniformly for R near R_0; all angular derivatives and R derivatives therefore converge locally uniformly.

There are directions omega_1,omega_2, not parallel to one another, for which

    Im(conjugate(g_(R_0)(R_0 omega_1))
                         g_(R_0)(R_0 omega_2)) !=0.           (4.2)

To prove existence, suppose all values of g_(R_0) lay in a single real line in C. For a suitable phase beta, Im(exp(-i beta)U_(R_0)^closed) would have zero Dirichlet and normal data on the sphere. Extend it by zero across the sphere. The zero Cauchy data give a weak Helmholtz solution across it; its harmonic lift exp(kt) times that solution is real analytic. Continuation would force the imaginary part to vanish throughout the connected exterior. But along x=t_l d with kt_l=beta+pi/2+2pi l, its value is 1+O(1/t_l), a contradiction. The identically zero g case has the same contradiction. Hence a pair with (4.2) exists. By continuity, its directions can also be chosen nonparallel; (4.2) persists under small directional perturbations.

Fix such directions. Write c_j=g_(R_0)(R_0 omega_j). The interior Poisson kernel is

    K_R(x,R omega)= (1/(4pi R^2)) sum_(l>=0)
       (2l+1) j_l(kr)/j_l(kR) P_l((x/r) dot omega).            (4.3)

For R approaching R_0 through nonresonant radii,

    j_1(kR) K_R(x,R omega)
      -> (3/(4pi R_0^2)) j_1(kr) (x/r) dot omega              (4.4)

in every C^m norm on compact interior sets, uniformly in omega. At x=0 the right side has its smooth limiting value. To justify (4.4), separate the l=1 terms. The other finite-degree denominators stay nonzero. The remaining large-degree series and each of its derivatives converge geometrically on any ball strictly smaller than B_(R_0), since j_l(kr)/j_l(kR)=(r/R)^l[1+O(1/l)] uniformly there. This proves a uniformly bounded remainder after removing the pole, not a formal mode truncation.

Combining (4.1) and (4.4), define the exact limit

    F(x)= (3 kappa/(4pi R_0^2))
                 [j_1(kr)/r] (c_1 omega_1+c_2 omega_2) dot x. (4.5)

The real and imaginary parts of A=c_1 omega_1+c_2 omega_2 are linearly independent over R by (4.2) and independence of omega_1,omega_2. On the plane P spanned by these directions, the map x -> A dot x is an invertible real-linear map from P to C. Since j_1(kr)/r -> k/3 as r->0, F has a regular complex zero at the origin. On a sufficiently small oriented circle gamma_0 in P, F is nonzero and its winding is +1 after choosing the orientation. Its transverse real Jacobian remains invertible on a sufficiently small disk bounded by that circle.

## 5. Sequential choices produce an exact screen vortex

Choose a closed ball K centered at the origin, strictly inside B_(R_0), containing the preceding disk and a neighborhood of it. Choose a C1 tolerance tau>0 so small that every complex C1 field within tau of F on K is nonzero on gamma_0, has winding +1 there, and has rank-two real derivative at every zero in that disk. Such a tolerance exists by the positive boundary minimum and the positive minimum transverse singular value of F on a sufficiently small disk. Winding gives a zero in the disk; the derivative condition makes it regular.

First choose a nonresonant R sufficiently close to R_0 that

    j_1(kR) kappa sum_j g_R(R omega_j)K_R(.,R omega_j)

is within tau/3 of F in C1(K). This follows from section 4. Now hold that R fixed and choose epsilon sufficiently small that (3.3), multiplied by the fixed nonzero j_1(kR), has error less than tau/3. The normalized exact screen field

    F_screen = j_1(kR) epsilon^(-3) U_(R,epsilon)

is then within 2tau/3 of F. Thus it has a regular interior vortex near the origin and winding +1 on gamma_0. Its normalization is a nonzero spatial constant used only to compare fields; it does not change zero sets or phase circulation. The underlying screen scattering problem still has exactly incident p.

The screen itself is not an admissible open obstacle. The remaining section supplies an actual smooth thickening and proves persistence, rather than declaring screen realizability by assumption.

## 6. Smooth thickenings and density of the limiting energy space

For this now fixed R and epsilon, write Sigma for the compact two-window screen. It is a smooth sphere with two disks removed, hence a compact smooth annulus with two boundary circles E. Here is an explicit smooth solid thickening; no regular-neighborhood theorem is required.

Put a_w=epsilon/R and, on the unit sphere, set

    f_j(theta)=cos(a_w)-theta dot omega_j,    F(theta)=f_1(theta)f_2(theta).

The windows have disjoint closures. Thus F>=0 precisely on the screen directions, F<0 inside either window, and grad_(S2)F is nonzero at F=0. Define the C-infinity real function

    q(s)=0 for s<=0,      q(s)=s exp(-1/s) for s>0.

It is strictly increasing on positive s and tends to infinity. Let b>0 be its unique value with q(b)=1. For small dimensionless eta>0 define

    D_eta={x!=0:
       (|x|-R)^2+(R eta)^2 q(-F(x/|x|)/eta)^2 < (R eta)^2}.   (6.1)

This set lies in R(1-eta)<|x|<R(1+eta), so the missing coordinate at x=0 causes no issue. It contains every point of Sigma. Its boundary is smooth and one-sided: at a boundary point with r!=R the radial derivative of the defining function is 2(r-R)!=0; at r=R its equation is F=-b eta and its angular derivative is a nonzero multiple of grad F. This gradient stays nonzero on that small negative level, since grad F!=0 on the compact zero level. Hence the implicit function theorem applies everywhere on the compact boundary.

Only directions with F>-b eta occur in D_eta. Directions newly entering a window are therefore within O(eta) of its edge, by the nonzero angular gradient. Consequently

    Sigma subset D_eta subset {dist(x,Sigma)<C eta}.          (6.2)

The constant may depend on this fixed R and epsilon. For each direction the intersection with D_eta is either empty or one open radial interval centered at R. A point in the exterior of its closure can move radially either to the inner ball r<R(1-eta) or to the outer region r>R(1+eta), without crossing the obstacle. Each window center has F<0 fixed, so for sufficiently small eta its entire radial cone misses closure(D_eta). The inner ball connects to infinity through either such cone. This proves connectedness of the full exterior, not merely connectedness of the two named regions. All sufficiently small eta leave K and gamma_0 in this exterior. Thus (6.1) supplies actual bounded open C-infinity admissible geometries.

Fix an outer ball B_L containing all these neighborhoods. Work in H1(B_L), with fields extended by zero through the solid obstacles. Set

    V_eta={v in H1(B_L):v=0 almost everywhere in D_eta},
    V_0={v in H1(B_L):the trace of v on Sigma is zero}.

The spaces converge in the following two precise senses:

    (i) if v_eta in V_eta is weakly convergent in H1, its limit is in V_0;
    (ii) every v in V_0 has approximants v_eta in V_eta converging in H1.

For (i), trace on the fixed smooth sphere is continuous, and every v_eta has zero trace on Sigma because Sigma is contained in D_eta.

Here is a proof of (ii) including the screen edges. A finite union of smooth curves in R3 has zero H1 capacity. In a tube around each curve, a cutoff rising logarithmically from zero at transverse distance delta^2 to one at distance delta has gradient-square integral O(1/|log delta|) and is supported in a shrinking tube. First truncate v in modulus to a bounded H1 function (this converges in H1 and preserves its zero trace). Multiplying this bounded function by the edge cutoffs changes its H1 norm by a quantity tending to zero: the v times cutoff-gradient term is controlled by the capacity estimate, and the remaining derivative term by absolute continuity of the gradient integral. Thus it suffices to approximate functions vanishing near the edges.

Away from the edges, Sigma is a complete smooth surface in each local chart. Zero trace on it gives the one-dimensional Hardy estimate on each side in the normal coordinate t:

    integral |v|^2/t^2 <= C integral (|grad v|^2+|v|^2)

after localization. Remove a shrinking strip |t|<eta by a normal cutoff. Its derivative error is bounded by the integral of |v|^2/t^2 on that shrinking strip and hence tends to zero. The remaining H1 error also tends to zero. A finite chart cover and partition of unity therefore approximate v by H1 functions vanishing in an open neighborhood of the entire screen. Such a function belongs to V_eta for all sufficiently small eta. A diagonal choice proves (ii). Mollification away from the screen, if desired, preserves this construction. No unproved trace regularity of an edge domain is used.

## 7. Scattering convergence for the thickenings

Let T be the exact outgoing exterior Dirichlet-to-Neumann operator on the outer sphere S_L, with outward radial normal. Define on H1(B_L)

    a(u,v)= integral_(B_L)(grad u dot conjugate(grad v)-k^2 u conjugate(v))
                         -<T trace(u),trace(v)>,
    f(v)=<partial_r p-Tp,trace(v)>_(S_L).                     (7.1)

This is the same bounded form and forcing for every eta. It satisfies a uniform Garding inequality, for which an exact sphere calculation suffices. Write z=kL and

    |h_l^(1)(z)|^2=z^(-2)Q_l(z),
    Q_l(z)=sum_(j=0)^l A_lj z^(-2j),
    A_lj=(l+j)!/(l-j)! * (2j)!/[2^(2j)(j!)^2] >0.

For completeness, the exact finite expression (obtained from h_0=-i exp(iz)/z and the order recurrence) is

    h_l^(1)(z)=(-i)^(l+1) exp(iz)/z
          * sum_(m=0)^l i^m (l+m)!/[m!(l-m)!(2z)^m].

Its product with its complex conjugate shows that Q_l is a real even polynomial in 1/z with constant term one. If w=z h_l^(1)(z), its ODE is w''+[1-l(l+1)/z^2]w=0. Differentiating |w|^2 gives

    Q_l'''+4[1-l(l+1)/z^2]Q_l'+4l(l+1)Q_l/z^3=0.

Matching its coefficients yields

    A_(l,j+1)=[(2j+1)(l-j)(l+j+1)/(2(j+1))] A_lj,

which proves the displayed positive formula from A_l0=1. The Wronskian and logarithmic derivative then give, for the eigenvalue t_l=k h_l^(1)'(kL)/h_l^(1)(kL),

    Re t_l=-(1/L)(1+ sum_j j A_lj z^(-2j)/Q_l(z))
                       in [-(l+1)/L,-1/L],
    Im t_l=k/Q_l(z) in (0,k].

In particular T is bounded from H^(1/2) to H^(-1/2), and Re<Tphi,phi><=0. Thus directly

    Re a(v,v)+(k^2+1)||v||_L2^2 >= ||v||_H1^2.               (7.2)

There is no hidden obstacle-dependent resolvent constant in this inequality.

On V_eta, (7.1) is precisely the physical sound-soft scattering problem with incident p, after zero extension; on V_0 it is the finite-energy two-window screen problem already constructed in (2.1). The latter equivalence can also be checked from the matching traces and normal derivatives across each open window. Smooth test functions supported away from the screen are dense among the admissible energy tests after the cutoffs of section 6, so no extra condition at an edge is imposed. All homogeneous problems are unique by the outgoing flux identity, Rellich and continuation on the relevant connected complements.

The Garding inequality and compact embedding H1(B_L) into L2(B_L) give the Fredholm alternative on these closed subspaces, hence existence as well as uniqueness. Their solution norms are uniformly bounded for small eta. To prove this assertion rather than assume it, if they were unbounded, normalize solutions to norm one. A weak H1 and strong L2 subsequence has limit w in V_0 by (i). Approximate each test v in V_0 by v_eta in V_eta using (ii). Passing to the equation gives a(w,v)=0, so w=0 by uniqueness. The normalized equations tested with themselves and (7.2) then force their H1 norms to zero, a contradiction.

The same argument shows convergence of the actual solutions U_eta to U_screen. A weak H1 subsequential limit solves the unique V_0 problem, so it is U_screen, and compactness gives strong L2 convergence. To obtain strong H1 convergence, select v_eta in V_eta converging strongly to U_screen. The difference e_eta=U_eta-v_eta is in V_eta and satisfies

    a(e_eta,e_eta)=f(e_eta)-a(v_eta,e_eta).

The right side tends to zero by weak convergence of e_eta to zero and strong convergence of v_eta. Since e_eta tends to zero in L2, (7.2) gives e_eta->0 in H1. Therefore U_eta->U_screen in H1(B_L).

On every compact set away from Sigma the fields solve the same homogeneous Helmholtz equation for all small eta. The outer sphere may initially be chosen large enough to contain any such compact set and its neighborhood. Interior elliptic estimates and Sobolev embedding then upgrade the convergence to every C^m norm there. This proves the asserted exact physical thickening limit. It does not exchange eta with the previously chosen epsilon or R.

## 8. Final physical field and scope

Choose eta so small that the C1 difference between

    j_1(kR)epsilon^(-3) U_eta

and F_screen on K is below tau/3. The resulting field is within tau of F, and therefore has a regular complex zero x_* in the disk and phase winding +1 on gamma_0. For a nonzero smooth complex field along a loop, the integral of Im(conjugate(U)dU)/|U|^2 equals 2pi times that winding. Multiplication by the fixed nonzero comparison constant leaves this one-form unchanged. Thus the actual unnormalized physical U_eta has the claimed period +2pi and a local smooth vortex curve by the real implicit function theorem.

Take D=D_eta. It is bounded, open, has a C-infinity one-sided boundary and connected exterior. Its full physical total field obeys the Helmholtz equation everywhere in the exterior, zero Dirichlet data on every boundary component, the same fixed coefficient-one p, and an outgoing scattered part. The vortex disk lies inside the cavity but is connected to infinity through the two apertures; it is in the exterior as defined in the original problem.

The comparison limits establish existence for sequentially sufficiently small exact geometric parameters. They are not residual-based numerical certificates and do not provide an explicit numerical threshold. The construction yields one admissible obstacle with a phase vortex. It supplies no second equal-data obstacle and no entire additional closed zero surface. In particular it does not contradict single-far-field uniqueness, and it does not eliminate the narrower pair-level obstruction involving a bounded domain whose entire boundary is a zero set.


# Primary-source and dependency audit

This candidate is a quantified existence construction. It has no numerical-root premise. The two-window transmission estimate and the smooth-thickening argument are proved in PROOF.md rather than imported from a narrow-neck asymptotic theorem.

## Spherical functions and the exact interface spectrum

The [NIST DLMF definitions, Section 10.47](https://dlmf.nist.gov/10.47), equations 10.47.1 and 10.47.3–10.47.5, fix the spherical ODE and its regular and outgoing solutions. [Section 10.51](https://dlmf.nist.gov/10.51) supplies the derivative/order recurrences used to express b_l-(2l+1)/R through adjacent-order ratios. [Section 10.19(i)](https://dlmf.nist.gov/10.19) gives the fixed-argument, large-order Bessel/Hankel behavior; translating the half-integer order yields the ratios O(1/l). These pages were opened in this subtask. No large-k uniform approximation is inferred from them.

The Wronskian sign and the closed-sphere derivative can also be checked directly from j_l y_l'-j_l' y_l=1/z^2. This yields j_l' h_l-j_l h_l'=-i/z^2, hence the minus-i sign in equation (4.1). The ball Poisson kernel, its spherical addition formula, and the Kelvin transform produce the exact Laplace quadratic form in section 1. The surface measure is dS on S_R, explaining the 1/(4pi R^2) factor in the interior Helmholtz Poisson kernel.

The isolated l=1 pole is justified by the radial variational problem and the explicit j_0,j_1 formulas in the proof. No source asserting generic multiplicity or accidental spectral simplicity is used.

## Sobolev spaces, energy and regularity

[Hunter, Notes on Partial Differential Equations](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), Theorem 2.10 and Corollary 2.11, printed pp.24–25, provide harmonic analyticity and continuation. The lift H(x,t)=e^(kt)U(x) converts our constant-coefficient Helmholtz equation into a harmonic equation in four dimensions. The same author-hosted notes' Chapter 3 provides trace/compactness facts, and Theorems 4.30–4.31 provide the smooth-boundary and interior elliptic regularity used after the variational limits. No rough-domain regularity theorem is applied to the window edges.

The Garding inequality in (7.2) has an exact proof from the positive finite polynomial for |h_l^(1)|^2; its coefficient recurrence is derived from the radial ODE in the proof. The compact embedding H1(B_L) into L2(B_L), complex Lax--Milgram, and the compact-perturbation Fredholm alternative are the classical bounded-domain versions. Their domains and closed subspaces are stated explicitly.

The relevant edge density is not presumed from general screen terminology. For the flat disk it is proved by contraction and mollification. For the curved screen it is proved using a logarithmic cutoff around its finite edge circles, bounded H1 truncation, and a localized one-dimensional Hardy inequality. Thus the critical trace index 1/2 and the codimension-two edge both have explicit arguments. Formula (6.1) supplies a global C-infinity defining function for the solid obstacles and an explicit radial-path proof of exterior connectedness.

## Screen literature checked without substituting a different problem

[Chandler-Wilde and Hewett, arXiv:1407.6863](https://arxiv.org/pdf/1407.6863) was opened as a primary account of finite-energy Dirichlet screen formulations and Sobolev layer-potential spaces. Its setting and estimates are not used as a shortcut to the curved two-window transmission limit or to three-dimensional smooth-obstacle thickening; those are established directly here.

The [author-hosted Gadyl'shin publication list](https://gadylshin.narod.ru/publications.html) and the [Duyckaerts–Martinez resonator manuscript](https://cris.unibo.it/retrieve/e1dcb338-9216-7715-e053-1705fe0a6cc9/DuMa2016-165.pdf) identified rigorous resonator literature during route selection. Their resonance-width statements do not directly furnish the two independent complex driving coefficients required here. No theorem from those references is imported as an accepted missing bridge. The proof instead keeps R nonresonant during each window limit.

## Scattering and topological conventions

Every exact finite-parameter field has incident e^(ik x dot d) with coefficient one. The auxiliary normalization j_1(kR)epsilon^(-3) multiplies an already defined field only to compare it with the limiting profile; it is removed when identifying the physical field and has no effect on zeros or the phase one-form.

The outer DtN formulation imposes the ordinary outgoing solution for the difference from this plane. Homogeneous uniqueness follows from the imaginary boundary-flux identity and Rellich on the exterior sphere, followed by continuation through the connected complement. The [Stefanov–Uhlmann author manuscript, proof of Proposition 1, p.3](https://www.math.purdue.edu/~stefanov/publications/obst.pdf) is one direct primary instance of precisely that Rellich/continuation implication for the fixed-plane sound-soft problem. Its local-volume uniqueness theorem is not used.

On the transverse disk, nonzero boundary winding forces an interior zero because a zero-free field on a disk has a real phase lift. The rank-two Jacobian gives a local smooth zero curve by the real implicit function theorem. This is a local vortex; no assertion about a globally closed vortex curve or an additional two-dimensional zero boundary is made.

## Unresolved original step

Even a verified physical one-obstacle vortex does not furnish the second obstacle required for an exact equal-data counterexample. The bounded discrepancy domain in the pair-level theorem has zero field on its entire boundary. The perforated cavity here does not: its windows transmit the field. Confusing these two statements would falsely complete the original goal. The present result only defeats an unrestricted physical no-vortex assertion.


# Independent verification scope

Verify this exact scoped statement and the complete appended mathematical dependencies, independently of any earlier verdict. Historical status labels are not premises. The invertible real component transformations are used only to preserve zeros of the same original physical field. This submission does not assert unrestricted obstacle uniqueness or an exact equal-far-field pair.


Use AGENTS.md to verify the above proof for the statement.