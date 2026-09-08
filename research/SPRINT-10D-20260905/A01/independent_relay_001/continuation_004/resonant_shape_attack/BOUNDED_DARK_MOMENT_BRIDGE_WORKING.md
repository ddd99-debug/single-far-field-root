# Bounded dark resonances: a finite-moment compactness bridge

AUTHOR CANDIDATE UNVERIFIED. This is new actual screen mathematics, not an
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

Then some fixed h>0, with 0<r_*-h<r_*+h<R_*, excludes every nonempty open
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
measure can be attacked by this finite-moment normalization. The required
finite-jet theorem must be supplied and checked in full before this bridge
is accepted. An unbounded effective amplitude, a genuinely moving outer
wall, and non-sandwiched/off-axis closed zero domains remain outside the
statement. This proof neither constructs a second obstacle nor establishes
uniqueness for arbitrary original admissible pairs.
