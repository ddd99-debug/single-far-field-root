# Fixed deep analytic continuation near one prolate reference

execution_backend: PHAROS. Worker stage11a, continuation round 23.
AUTHOR_UNVERIFIED complete candidate. No fact_submit is authorized or made.
This is a forward extension theorem, not a uniqueness theorem.

Fix k>0, d in the real unit sphere S², c in R³, a_f>0, and xi_0>1.
For omega in S² put eta=omega·d, omega_perp=omega-eta d, and

    X(xi,omega)=c+a_f(sqrt(xi²-1) omega_perp+xi eta d), xi>1.

The square root here is positive. Let E be the bounded interior of the
complete ellipsoid X(xi_0,S²), and let

    Sigma={c+s d: |s|<=a_f}.

Fix, before any perturbation, 1<xi_*<xi_0<L, and the entire compact real shell

    K={X(xi,omega): xi_*<=xi<=L, omega in S²}.

For S>0 define the complex quadric neighborhood and its norm by

    Q_S={omega in C³: omega·omega=1, |Im omega|<S},
    ||g||_S=sup_(Q_S)|g|.

The dot in the equation of the quadric is bilinear; the norm of the imaginary
part is Euclidean. Define

    T_tau(K)={z in C³: inf_(x in K)|z-x|<tau}.

For a legal smooth obstacle D, write U_D=p+s_D for its sound-soft total
field in its own complete exterior G_D=R³\closure(D), with
p(x)=exp(ik d·x), coefficient exactly one, and outgoing s_D. The complete
far-field convention, where needed to identify the physical problem, is
s_D(r theta)=exp(ikr)F_D(theta;d,k)/(4 pi r)+O(r^-2).

Let H_0 denote the actual-reference continuation from the originally
reviewed C140: it is the continuation of U_E off Sigma. On the small complex
tube used below it is obtained with the positive real focal-distance
branches. Its identity is fixed by its equality to U_E on the exterior.

**Proposed theorem.** There exist finite S>0, tau>0, epsilon>0, and C<infinity,
depending only on the fixed data above, with the following property. Every
g holomorphic on a neighborhood of closure(Q_S), real on the real S²,
and satisfying ||g||_S<epsilon defines a legal known obstacle D_g whose
whole boundary is

    Gamma_g={X(xi_0+g(omega),omega): omega in S²}.

Here D_g is its bounded interior. Its material, entire boundary, and own
exterior are connected, and the boundary is smooth, embedded, and one-sided.
The actual total field for the same original p has a single-valued
holomorphic continuation H_g on the ENTIRE T_tau(K), satisfying

    (sum_(j=1)^3 partial_(z_j)^2+k²)H_g=0,
    sup_(T_tau(K)) |H_g-H_0| <= C ||g||_S.

Moreover H_g(x)=U_(D_g)(x) for every real x in G_(D_g) intersect T_tau(K).
Thus the conclusion is an actual field extension through the material
portion of a whole fixed shell, with a quantitative modulus.

All input domains and constants precede g and any unknown competitor.
No matching-data assertion, response analyticity norm, continuation premise,
capacity restriction, spectral nonresonance, auxiliary illumination, or
finite angular cutoff is assumed. No parameter-uniform bound over different
k, ellipsoids, or inner levels is asserted. The topology on g is the stated
strong confocal embedding norm, not merely analytic C¹ smallness of a
Euclidean normal graph.

The proof retains the full real joint basis of -Delta_(S²)+(ka_f)² eta²
and axial rotation, including all |m|<=n and every degeneracy. The precise
same-weight inverse and perturbation estimates are proved inside P.md.
They are internal steps of this one candidate, not separately verified facts.

Historical C137 supplies the real outgoing foundation at its exact reviewed
scope; C140 supplies the identity of H_0 and the spectral/propagation proof
methods. The full-m weighted estimates and perturbed extension here are new
author obligations and have no inherited verdict. The fixed-sphere
candidate from round 21 is methodological context only. No compact-core,
common-zero, inner-wall, full-fiber, or general CB conclusion is included.
