# H-forward complete author proof packet

AUTHOR_RESEARCH; NOT_SUBMITTED by this author. Sources and claim boundaries remain explicit in each module.


# Supporting module: GEOMETRY_CONSTANTS_002.md
# Actual shell metric and non-small Joukowski constants

AUTHOR_RESEARCH; H-forward. This is an author response to the lead's TWO_SIDED_LENS_ATTEMPT_001, not a reviewer acceptance. No new exact zero-control state is supplied.

## Exact physical energy identity

Use r=exp(s), meridian factors M,J of C095, and h=r^(1/2)sqrt(M). In (s,theta,phi) coordinates the physical Euclidean metric has coefficients r^2 J, r^2 J, r^2 sin(theta)^2 M^2. Thus volume is r^3 M J ds dOmega, with the positive real branches. For an axisymmetric field u and y=hu,

    ||u||_(H1(shell))^2
      = integral [ |y_s-a y|^2 + |y_theta-c y|^2
                        +r^2 J |y|^2 ] ds dOmega,
    a=partial_s log h=1/2+M_s/(2M),
    c=partial_theta log h=M_theta/(2M).

This exact identity includes both poles because y is regular zonal and the measure is the spherical measure. There is no 1/sin(theta) division in the axisymmetric energy.

Consequently the cylinder norm integral(|y_s|^2+|grad_S2 y|^2+|y|^2) is bounded by G^2 ||u||_H1^2, where

    G^2=max{2, sup_shell (1+2|a|^2+2|c|^2)/(r^2 J)}.

The reverse bound is E_geom^2=max{2,sup_shell [2|a|^2+2|c|^2+r^2J]}. These are ordinary real geometric constants. If needed a boundary extension can be made with y(a+t)=chi(t)e^(-t(N+1/2))g, supported in a real collar. Its cylinder H1 norm is <=C_chi ||g||_H^(1/2), by a direct all-degree integration. Thus E_geom C_chi is an actual physical lifting bound from the gauged datum.

At a fixed enclosing sphere R, retain the WHOLE outgoing operator T_R with eigenvalues k H_l'(kR)/H_l(kR), all l,m. If K is the ordinary variational inverse norm on zero-inner-trace H1 and L is the corresponding form norm, then

    ||u||_H1(truncated exterior) <= (1+K L) E_geom C_chi ||g||_H^(1/2).

For sigma>0, ||g||_H^(1/2) <= C_sigma ||g||_(A_sigma^(1/4)),

    C_sigma <= exp(sigma) (1/(4 e sigma))^(1/4).

The last bound follows by maximizing x^(1/4)e^(-sigma x), x>0, with x=l+1. It is a coarse valid majorant for every l. Therefore the required ordinary physical constant is explicitly the product of (1+KL), the collar lifting, geometric conversion, and positive-width embedding constants. This does NOT assume an analytic forward inverse.

## Joukowski geometry, all poles and global real fluid

Let Phi(w)=beta(w+gamma/w), beta>0, gamma>0. On |w|>sqrt(gamma) it is univalent: equality of two values gives (w1-w2)(1-gamma/(w1 w2))=0, and the second factor cannot vanish. Its derivative never vanishes there. It maps the upper half of this exterior disk to Im(Phi)>0 since Im(Phi)=beta Im(w)(1-gamma/|w|^2).

At a real r>sqrt(gamma), put c_r=gamma/r^2. Then

    M=beta(1-c_r),
    J=beta^2[(1-c_r)^2+4c_r(1-mu^2)],
    K_potential=c_r/(1-c_r)^2.

The real surfaces have horizontal semiaxis beta(r-gamma/r) and axial semiaxis beta(r+gamma/r). Both increase strictly with r>sqrt(gamma). They are smooth embedded nested spheroids; revolution of the injective upper-half meridian gives a one-to-one fluid shell, not merely locally regular level sets. Their exterior is connected and every larger real level is in the actual exterior of the inner spheroid.

On a complex ellipse of width tau, the two meridian arguments lie in |w|>=r exp(-tau). If r exp(-tau)>sqrt(gamma), both Phi' factors are nonzero. This proves J has no zeros there and fixes the square-root branches. M is a positive scalar at each real s. Hence both pole values and all complex branches needed on the lead's lens are controlled. The exact J zeros occur at mu=+/-cosh(log(r/sqrt(gamma))); this records the sharp available angular domain rather than hiding it.

Take gamma/Q^2=1/2. Then the inner axial ratio is 3. A lens annulus exp(-H-eta)<|w|<exp(b+eta) is lawful whenever sigma+eta<(log 2)/2, because exp(-H-eta)=Q exp(-sigma-eta)>sqrt(gamma). There is no upper radial obstruction. In the real shell r>=Q, 0<c_r<=1/2, a=(1+c_r)/(2(1-c_r))<=3/2, c=0 and r^2J>=beta^2 Q^2/4. Therefore

    G^2 <= max{2,22/(beta^2 Q^2)}.

Also r^2J <= beta^2(r+gamma/r)^2 <= beta^2(exp(b)+gamma exp(-b))^2 on this shell, giving an explicit E_geom bound. This is a genuine non-small geometric example. It is a forward-tool test and is not claimed to satisfy two zero walls for the C105 source or the original plane.

## Scope

K remains an ordinary, separately checkable outgoing physical inverse, not C1 or the normalized shape inverse. C095's spherical Neumann estimate is not used to bound it for this non-small spheroid. The lead's finite-mode physical-norm step can use exactly these constants. Establishing critical C1 from them remains in the lead's unreviewed lens derivation; this file supplies its physical input/domain calculation.


# Supporting module: TRACE_LIFT_CONSTANTS_005.md
# Explicit trace and lifting constants for the ordinary forward input

H-forward AUTHOR_RESEARCH. Additive to GEOMETRY_CONSTANTS_002 and GAUGED_DTN_DERIVATION_004; no prior byte object is overwritten.

Let ell=b-a>0, and use the ordinary cylinder energy

    E(y)=integral_a^b [|y_s|^2+|grad_S2 y|^2+|y|^2] ds dOmega.

For lambda=l+1, a one-dimensional H1 function v, and any s, integrate
|v(s)|^2 <=2|v(t)|^2+2|s-t| integral|v'|^2 over an interval of length d=min(ell,1/lambda) containing s. This gives

    lambda |v(s)|^2 <=2 max(1,1/ell) integral lambda^2|v|^2
                                      +2 integral|v'|^2.

Since (l+1)^2<=2[1+l(l+1)], summing all degrees proves

    sup_s ||y(s)||_H^(1/2) <= C_tr sqrt(E(y)),
    C_tr=2 sqrt(max(1,1/ell)).                               (T1)

The same bound controls H^(1/4), including both endpoints. No angular truncation, assumed analytic trace, or hidden low-mode omission is used.

For a collar length 0<ell0<ell use chi(t)=max(1-t/ell0,0) and the exact lifting y(a+t)=chi(t)exp(-t A)g, A=N+1/2. This Lipschitz cutoff suffices for an H1 trace extension and vanishes before the far surface. Per degree, with A_l=l+1/2,

    integral |d_t(chi e^(-A_l t))|^2
       <=ell0^-2/A_l+A_l,
    integral [1+l(l+1)]chi^2 e^(-2A_l t)
       <=A_l/2+3/(8A_l).

Using A_l<=l+1 and 1/A_l<=2(l+1),

    E(y) <=(9/4+2/ell0^2)||g||_H^(1/2)^2,
    C_chi=sqrt(9/4+2/ell0^2).                              (T2)

Higher smoothness, when needed for dense-domain statements, is obtained with a smooth cutoff; the weak bound above is already sufficient for C1 and the actual physical forward norm.

Let E_geom be the reverse metric constant on this lifting collar from 002, and G the forward metric constant on the entire shell [a,b]. At a fixed enclosing sphere use the exact outgoing variational form with norm L and inverse norm K. Its actual solution to gauged inner datum g then satisfies

    sup_s ||y(s)||_H^(1/4)
      <= C_tr G (1+K L) E_geom C_chi ||g||_H^(1/2).

For tau>0, normalized harmonic coefficients give

    ||g||_H^(1/2) <= C_tau ||g||_A_tau^(1/4),
    C_tau=sup_l (l+1)^(1/4)e^(-tau l)
             <=e^tau(1/(4e tau))^(1/4).

Therefore the F appearing in 004 can be taken explicitly as

    F=C_tr G (1+K L) E_geom C_chi C_tau.                    (T3)

This also bounds the actual h=y(b). The definition of K is the ordinary physical H1 inverse and L its full form norm; both retain ALL outgoing sphere eigenvalues. For example L<=max(1,k^2)+||T_R|| C_outer_trace^2 is a valid coarse bound in the physical norm. The exterior sphere trace constant is an ordinary real-domain constant. Neither K nor T3 encodes critical analytic propagation. K is not the inverse of the phase/shape operator, and no uniform bound for that latter inverse follows.

The non-small Joukowski bounds from 002 give explicit G and E_geom. Thus T3 is an ordinary geometric/physical input formula for the lead lens and D6, rather than an assertion that an unspecified continuity constant is finite.


# Supporting module: sources/LEAD_CRITICAL_COLLAR_DRAFT002_READ_SNAPSHOT.md
# Critical analytic collar from an actual farther fluid level — draft002

AUTHOR_RESEARCH. Lead derivation, not an independent audit or acceptance. Draft001 remains unchanged. This is a non-small geometric forward theorem candidate, not a new zero-control state or a CB/SC construction. All sums below contain every axial degree.

## 1. Declared physical object and assumptions

Fix k>0. Let 0<Q<1, a=log Q, D=-a, sigma>0, delta>0, H=sigma+D, and choose b>H+2delta and eta>0. The symbol b in THIS proof denotes a logarithmic far fluid level, not the old seed's dimensional outer radius. Put T=b-a and p=1/4.

A real-conjugation-symmetric holomorphic meridian Phi is defined on an open neighborhood of the closed annulus exp(-H-eta)<=|w|<=exp(b+eta). For r=e^s define w_±=r exp(±i theta), mu=cos theta,

 M_r=(Phi(w_+)-Phi(w_-))/(w_+-w_-),
 J_r=Phi'(w_+)Phi'(w_-),
 Z_r=(Phi(w_+)+Phi(w_-))/2,
 X_r(theta,phi)=(r M_r sin(theta)cos(phi),r M_r sin(theta)sin(phi),Z_r).

The pole values are defined by removable continuation. Require that these real surfaces for a<=s<=b form a smooth, outward-oriented, nested embedded foliation of a bounded shell in the actual connected exterior of the smooth bounded inner material A. Each level is its whole closed boundary, with the usual smooth pole charts. In particular the far level is REAL FLUID, not an analytic continuation into a solid. Require positive real M,J, uniformly bounded metric and inverse metric in regular pole charts, and their required first derivatives. Require that the symmetric continuations M,J are holomorphic on all closed angular ellipses used below with a common spare eta, that M has no zeros there, and that the positive-real square-root branches and the polar quotient below are regular and bounded there. These are checkable meridian/geometric inputs, not a bound on the field. Nonzero J branches may also be retained for the physical normal factors.

For gauged Dirichlet data g at s=a, let u be the UNIQUE actual outgoing solution of (Delta+k^2)u=0 in the COMPLETE exterior of A with u(X_Q)=Q^(-1/2) M_Q^(-1/2)g. Only u is outgoing; this theorem is a forward datum theorem and imposes no second zero wall. The fixed outer-sphere formulation uses the whole DtN, with every spherical harmonic. Assume a stated ordinary physical bound

 ||u||_{H1(Omega_R)} <= F_phys ||g||_{H^(1/2)(S2)}

on a fixed truncated exterior containing the whole shell. F_phys includes the actual trace lifting, metric factors and the ordinary outgoing variational inverse. It is not an analytic inverse or a normalized shape inverse. The complete exterior is reconstructed with the exact outer DtN. No global unweighted H1 norm is asserted.

Write Y_l for normalized zonal spherical harmonics, N Y_l=l Y_l, A0=N+1/2, and

 ||f||_{A_tau^p}^2=sum_{l>=0} e^(2tau l)(l+1)^(2p)|f_l|^2.

These are complex Hilbert spaces. Physical real/conjugate restrictions will be addressed only when the theorem is subsequently used in the real shape equation.

## 2. Exact gauge, pole regularity and physical norm

Let y=e^(s/2)sqrt(M)y_phys, where y_phys=u(X_(e^s)). To avoid ambiguity all later occurrences of y mean this GAUGED field. It satisfies

 y_ss-A0^2 y+W(s,mu)y=0,
 W=k^2 e^(2s)J+(J/M^2-1)/(4(1-mu^2)).                       (1)

Here is a direct derivation. The meridian's cylindrical radius is Y=Im Phi(e^(s+i theta))=e^s M sin(theta). Conformality gives Y_ss+Y_theta theta=0 and |grad_(s,theta)Y|^2=e^(2s)J. The three-dimensional metric is diag(e^(2s)J,e^(2s)J,e^(2s)M^2 sin^2(theta)). Multiplying the axisymmetric Helmholtz equation by e^(2s)J gives

 u_ss+(1+M_s/M)u_s+u_theta theta+(cot(theta)+M_theta/M)u_theta+k^2e^(2s)J u=0.

With h=e^(s/2)sqrt(M)=sqrt(Y/sin(theta)), direct differentiation gives

 (h_ss+Delta_S2 h)/h=1/4-(J/M^2-1)/(4sin^2(theta)).

Substituting u=y/h proves (1), since A0^2=-Delta_S2+1/4 on zonal functions. Symmetric divided differences are analytic in mu. At mu=±1, J=M^2; hence the numerator has both corresponding zeros and its quotient by 1-mu^2 extends holomorphically. Uniform bounds on a slightly larger closed ellipse control the quotient at the poles as well. The derivative formula, if desired, is K(±1)=-r^2 Schwarzian(Phi)(±r)/6. No omitted axis boundary appears.

The exact physical energy identity is

 ||u||_H1(shell)^2 = integral [|y_s-alpha y|^2+|y_theta-beta y|^2+e^(2s)J |y|^2] ds dOmega,
 alpha=1/2+M_s/(2M), beta=M_theta/(2M).                      (2)

Consequently the ordinary cylinder H1 norm of y is at most G ||u||_H1, for example with
 G^2=max(2,sup[(1+2|alpha|^2+2|beta|^2)/(e^(2s)J)]).

For a scalar v in H1(a,b) and lambda=l+1>=1, choosing a point no larger than its mean square and integrating (|v|^2)' proves

 lambda |v(s)|^2 <= (1+1/T) integral lambda^2 |v|^2 + integral |v'|^2.

Sum in l; (l+1)^2<=2(1+l(l+1)). Thus y is continuous into H^(1/2), and its supremum H^p norm is bounded by C_tr G F_phys ||g||_H^(1/2), with C_tr=sqrt(2(1+1/T)). The positive sigma gives

 ||g||_H^(1/2) <= C_sigma ||g||_A_sigma^p,
 C_sigma=sup_l (l+1)^(1/4)e^(-sigma l)<infinity.

Set F0=C_tr G F_phys C_sigma. Then

 sup_s ||y(s)||_H^p <= F0 ||g||_A_sigma^p.                    (3)

This is an ordinary physical estimate with a fixed positive input width, not the desired varying-width conclusion.

## 3. Uniform truncated multiplier lemma

Define theta(s)=min(H+s,b-s). Then theta>=0, theta(a)=sigma, theta(b)=0, and theta is one-Lipschitz. Its maximum is (b+H)/2. For s<=delta it equals H+s. Moreover s-theta(s)>=-H and s+theta(s)<=b. The eta-wider ellipse therefore uses meridian arguments only in the declared annulus.

Let B_W bound |W(s,mu)| on all ellipses of width theta(s)+eta. This is a coefficient/geometric bound obtained from (1), not from the unknown y. Expand W=sum_j w_j(s)P_j(mu). Chebyshev's Laurent expansion on an ellipse yields a polynomial of degree j-1 with uniform error at most
 2 B_W e^(-(theta+eta)j)/(1-e^(-eta)).
Orthogonality to P_j then gives, including j=0 after increasing the same constant,

 |w_j(s)| <= C_eta B_W (2j+1)e^(-(theta(s)+eta)j),
 C_eta=2/(1-e^(-eta)).                                      (4)

This approximation estimate follows directly by writing mu=(z+z^-1)/2 and bounding the Laurent coefficients on |z|=exp(theta+eta); no analytic regularity theorem about y is used.

For each integer K>=0 define E_K(s)Y_l=e^(theta(s) min(l,K))Y_l. Multiplication by P_j has bandwidth j in normalized zonal coefficients and each matrix entry has absolute value <=1, because |P_j|<=1 on [-1,1]. If that entry from n to l is nonzero, |l-n|<=j. Therefore the ratio of exponential weights is <=e^(theta j), while the polynomial ratio is <=(j+1)^p. There are at most 2j+1 nonzero entries in every row and column. Schur's bound proves

 ||E_K M_W E_K^-1||_{H^p->H^p} <= M_*,
 M_*=C_eta B_W sum_{j>=0}(2j+1)^2(j+1)^p e^(-eta j)<infinity. (5)

This is uniform in K,s. The same M_* bounds unweighted multiplication. Every degree above K is retained; E_K is a bounded invertible weight, not a Galerkin truncation.

## 4. Actual two-sided reference representation

Let g=y(a), h_b=y(b), where h_b is the actual trace of the SAME outgoing solution. For A_l=l+1/2 set

 L_a,l(s)=sinh(A_l(b-s))/sinh(A_l T),
 L_b,l(s)=sinh(A_l(s-a))/sinh(A_l T),
 G_l(s,t)=-sinh(A_l(min(s,t)-a))sinh(A_l(b-max(s,t)))
                          /(A_l sinh(A_l T)).

G has derivative jump +1 and zero endpoint values. The elementary reference operator d_s^2-A0^2, not the physical Helmholtz shell operator, is inverted. Modewise ODE uniqueness gives

 y(s)=L_a(s)g+L_b(s)h_b-integral_a^b G(s,t)W(t)y(t)dt.        (6)

This also holds for the actual energy solution by modewise weak integration and continuity. Let c_T=(1-e^(-T))^-1. Exact exponential expressions give

 |L_a,l(s)|<=c_T e^(-A_l(s-a)),
 |L_b,l(s)|<=c_T e^(-A_l(b-s)),
 |G_l(s,t)|<=c_T/(l+1)e^(-A_l|s-t|).                        (7)

The constant degree is included because A_0=1/2. No shell eigenvalue or hidden mode is deleted.

## 5. Noncircular exact-width estimate

For finite K, Y_K=sup_s||E_K(s)y(s)||_H^p is finite by (3). In (6), the inner lift has weighted norm at most c_T||g||_A_sigma^p because theta(s)<=sigma+s-a. The outer lift has weighted norm at most c_T||h_b||_H^p because theta(s)<=b-s.

For the integral, split OUTPUT degrees at a finite L. Since theta is one-Lipschitz,

 ||P_>L E_K(s)G(s,t)E_K(t)^-1||_{H^p->H^p}
    <=c_T/(L+2).

After (5), its contribution is at most c_T T M_* Y_K/(L+2). Choose any finite L>=0 with L+2>=2c_T T M_*.

For the low output use (3) directly, rather than an unknown weighted norm:

 ||P_<=L E_K(s) integral G(s,t)Wy(t)dt||_H^p
 <=c_T T e^(theta_max L) M_* F0 ||g||_A_sigma^p.

Together,

 Y_K <= c_T(1+F0)||g||+c_T T e^(theta_max L)M_*F0||g||+(1/2)Y_K.

Thus, uniformly in K,

 Y_K <= C_lens ||g||_A_sigma^p,
 C_lens=2c_T[1+F0+T e^(theta_max L)M_*F0].                    (8)

Let K increase. Monotone convergence of the nonnegative squared harmonic sums at each s, followed by the supremum, yields

 sup_(a<=s<=b)||y(s)||_A_theta(s)^p <= C_lens||g||_A_sigma^p.  (9)

In particular theta(s)=sigma+s-a for a<=s<=delta, which is exactly the requested C1 with NO loss of angular width. Geometry and W need not be small. The finite cutoff is chosen in the proof from actual coefficient constants; no physical modes are truncated, and no smallness of the physical residual is assumed.

## 6. Complete normalized outgoing transfer

Let K^+g=Q^-N y(0). Evaluating (6) at zero yields

 K^+=sqrt(Q) I+R^+,
 R^+:A_sigma^p -> A_sigma^(p+1) bounded.                      (10)

To verify every term, Q^-l L_a,l(0)=sqrt(Q)(1-e^(-2A_l b))/(1-e^(-2A_l T)); its difference from sqrt(Q) is exponentially decreasing in l. The actual far-trace term satisfies
 e^(Hl)|L_b,l(0)| <= c_T e^(-b/2)e^(-(b-H)l);
b-H>0 pays any one polynomial power while (3) bounds h_b. For the integral,

 (l+1)e^((H-theta(t))l)|G_l(0,t)| <= c_T e^(-|t|/2),

because theta(0)=H and theta is one-Lipschitz. Equation (5) without truncation and (9) now give the one-order bound by direct Minkowski integration. No conormal boundary term was dropped; the entire actual far trace was retained. The incoming conjugate has the corresponding reflected statement.

The inclusion A_sigma^(p+1)->A_sigma^p is diagonal with singular values (l+1)^-1, hence compact. This proves a compact remainder, not a two-order gain or trace-class assertion.

For THIS PURE TRANSFER there is also physical injectivity: K^+g=0 implies zero Dirichlet trace of the actual outgoing u on X_1. Whole-exterior Dirichlet uniqueness outside X_1 gives u=0 there; unique continuation in the connected exterior of A gives g=0. A scalar nonzero identity plus compact has index zero, so K^+ is a bounded isomorphism at the fixed geometry. One elementary proof factors a norm-small infinite remainder after finite-rank approximation; the remaining finite-dimensional linear map is invertible exactly when its kernel is zero. This argument retains the true outgoing branch. It gives no numerical uniform inverse constant over a noncompact family.

The inverse remainder identity in a safe order is

 (K^+)^-1-Q^-1/2 I=-Q^-1/2 R^+(K^+)^-1.

It has the same one-order mapping property once the base-space inverse is established. This is a forward transfer inverse, NOT the real two-wall shape inverse, NOT a source-control inverse and NOT a new zero-control state.

## 7. Non-small real example and source calibration

Phi(w)=B(w+gamma/w), B,gamma>0, is globally univalent on |w|>sqrt(gamma), since equality at w,z gives (w-z)(1-gamma/(wz))=0. Its derivative is nonzero there. For c=gamma/r^2,

 M=B(1-c), J=B^2[(1-c)^2+4c(1-mu^2)],
 (J/M^2-1)/(4(1-mu^2))=c/(1-c)^2.

The real levels are nested prolate spheroids with semiaxes B(r-gamma/r) and B(r+gamma/r), both strictly increasing for r>sqrt(gamma). All larger levels are in the connected exterior of the inner one. Setting gamma/Q^2=1/2 makes the inner axis ratio exactly three. Every above assumption is compatible with sigma+eta<(log 2)/2 and arbitrary finite b>H+2delta. In particular neither the real nor complex geometry is required to be an infinitesimal spherical perturbation. The ordinary exterior inverse remains the actual smooth-obstacle outgoing inverse, not a transplanted spherical estimate.

The outgoing point-source field at an interior focus has distance
 R=B(r+gamma/r-2sqrt(gamma)mu)
and field exp(ikR)/(4pi R). Its complex pole has angular width log(r/sqrt(gamma)), increasing by exactly log(r/Q). This is a calibration of the actual all-input theorem, not a permitted new load in the original unit-plane construction. It shows why the inner angular margin must not be discarded.

## 8. Exact scope and first downstream test

This draft supplies a geometric forward candidate on a class with a farther embedded fluid level and actual ordinary forward bound. It does NOT prove that a specified C105 actual state has that longer retained meridian domain. The old positive state's short collar alone is insufficient. It also does not give an allowed zero-control core inverse, source-relative cost, a larger attained set, an original-p endpoint, or general CB/SC uniqueness.

Subsequent use in the real shape equation must still retain the ordered outer-width phase multiplier, complete compact remainder, possible finite kernel, both low compatibility rows, weighted constant, barycenter and Q mean. The actual source is t_dot(p-q_z)+(1-t)(q_z,u u_dot+i q_z chi_dot+z_dot Dq_z), with c_sec=dot c_sec=0. Physical injectivity in section 6 must not be transferred to that reflected real operator.

Dependencies: the metric/gauge identities are reconstructed here from the actual C095 definitions. No C095 inverse, finite certificate, SECTION regularity, C108 author verdict, or public-paper theorem is a premise of (9)-(10). Standard physical outgoing uniqueness/unique continuation and the stated ordinary forward inverse are used at their real smooth-exterior scope. The actual C105 downstream state is a separate conditional historical dependency, not an existence conclusion of this theorem. No executable numerical certificate, floating computation, or formalization is used.



# Supporting module: GAUGED_DTN_DERIVATION_004.md
# Actual moving exterior DtN, dense-domain Riccati and complete analytic remainder

H-forward AUTHOR_RESEARCH. Requested gpt-6-astra/ultra, backend UNKNOWN, RH_MODE=RETHLAS_ONLY. No descendants, nonauthor review or verifier call. This file is a proof candidate for a forward tool. It neither constructs a double-zero state nor enlarges the C105 zero-control section.

## 1. Exact object, hypotheses and dependencies

Let k>0 be fixed. Let Phi be a conjugation-real holomorphic meridian map on a specified annulus. At real levels r=e^s in an interval I let X_r be the actual revolved embedding, with M,J,Z exactly as in C095 analytic_foundations, an:meridian-factors. Assume the real levels form nested smooth embedded spheres, bound domains D_s with connected exteriors, and have a regular positive meridian metric. Assume the resulting shell is the actual exterior fluid of the innermost body. These are geometric conditions; no zero-wall property is assumed for the intermediate levels. Both pole extensions and all branches are the continued positive real ones.

For every s, let P_s be the outgoing exterior Helmholtz Dirichlet solver on R^3\D_s. Choose a fixed large sphere S_R containing the levels with positive distance. Its exact boundary operator is T_R Y_lm=k H_l'(kR)/H_l(kR) Y_lm for EVERY l,m. Only the scattered/outgoing field is used in P_s. The original fixed incident p is irrelevant to the definition of this linear forward map and is never changed.

The quantitative ordinary input is the norm K_s of the genuine truncated-exterior variational inverse on zero-inner-trace H1 with this exact T_R. It is not a normalized analytic inverse or C1. Below, ordinary invertibility is reconstructed without requiring closeness to a sphere, and every estimate exposes its dependence on K_s. For a family one must supply bounds for these actual norms or the finite local inverse estimates described below. No arbitrary uniform bound is inferred from real uniqueness.

C095 dependencies used in full: an:radial-asymptotics and its all-degree Hankel/radiation justification; an:variational and its form/normal convention; an:gauge including pole proof; an:propagation including exact reference Green signs. The relevant full proof blocks are read and SHA-bound in SOURCE_INTEGRITY.json. The C095 smallness hypotheses for analytic rotation/inversion are NOT imported to the present non-small setting. The new proof of differentiability is the ordinary real-domain argument below. The analytic conclusion in section 6 depends on the separately derived lead lens estimate on its STRONGER far-level geometry; its proof mechanism and ordinary constants have been author-checked, not independently accepted.

Define H^m_zon(S^2) with coefficients weighted by (l+1)^m. Finite zonal harmonics are dense in H^m_zon and in A_tau^p. Smooth zonal functions form the common dense domain on which all differential identities below are initially taken.

## 2. Moving-domain differentiability from the actual outgoing inverse

Fix s0. Choose a smooth compactly supported real ambient vector field equal to the level velocity d_s X_s on the nearby boundaries and zero near S_R. In a tubular collar this is given in (s,theta,phi) coordinates by a cutoff times d_s X_s; extend by zero. Its local flow Psi_s maps the reference truncated exterior Omega_0 onto Omega_s and equals the identity near S_R. All coefficients and their derivatives are controlled by explicit collar thickness, embedding/inverse Jacobian and C^m bounds. No global smallness to a spherical shape is required. Only |s-s0| is chosen small enough for this ordinary coordinate chart.

On the fixed Omega_0 set F_s=D Psi_s, d_s=det F_s, A_s=d_s F_s^-1 F_s^-T. With V={v in H1(Omega_0): v|inner=0}, use

    a_s(u,v)=integral_Omega0 (A_s grad u . grad conjugate(v)
                             -k^2 d_s u conjugate(v))
                 -integral_SR (T_R u) conjugate(v).

For real s, A_s is positive definite. The exact T_R has leading real part -(l+1)/R and an order-minus-one remainder, including every finite mode. Add a positive mass to the volume principal form and replace -T_R by +(N+1)/R on S_R. This gives a coercive form by positive ellipticity, the H1 mass and the bounded trace. The difference from a_s is compact: interior mass uses compact H1 to L2, and the sphere remainder uses its decaying diagonal and compact trace into lower boundary order. Thus a_s:V->V* is Fredholm of index zero.

For a homogeneous kernel, the imaginary part of the form gives

    sum_lm Im(k H_l'(kR)/H_l(kR)) |u_lm(R)|^2 =0,
    Im(k H_l'/H_l)=1/(k R^2 |H_l(kR)|^2)>0.

The complete outer trace vanishes. The natural exact boundary condition gives its normal derivative zero as well. Glue the complete outgoing series, which is zero outside S_R. Constant-coefficient Helmholtz continuation through overlapping fluid balls propagates zero throughout the connected exterior. One justification uses the convergent regular solid-wave expansion on each ball; zero on a subball kills all its coefficients, and an overlapping chain reaches every point. Hence the kernel is zero. Finite-rank approximation of the compact perturbation then proves surjectivity as in C095. In particular K_s=||a_s^-1|| is finite for each actual real configuration.

Let E be a fixed bounded trace lifting H^(1/2)(inner reference)->H1(Omega_0), zero near S_R; C_E=||E||. Let L_s be the operator norm of a_s on H1 x H1, and L'_s the norm of its coefficient derivative there. All these are ordinary, unweighted constants. The inverse identity

    a_(s+h)^-1-a_s^-1
       =-a_(s+h)^-1 (a_(s+h)-a_s) a_s^-1

and the norm derivative of A_s,d_s prove differentiability of the inverse and

    (a_s^-1)'=-a_s^-1 a'_s a_s^-1.

This is a proof of the derivative, not a formal differentiation of a presumed inverse family. In a chart with ||a_s-a_s0|| K_s0<=1/2, the Neumann estimate gives K_s<=2K_s0; a sufficient radius is determined by 2 K_s0 sup L'_s. A compact real parameter interval can be covered by finitely many such explicit local estimates. This records what quantitative input a uniform family needs.

For fixed transported Dirichlet datum f the actual pulled solution is

    U_s f=Ef-a_s^-1[a_s(Ef,.)],
    ||U_s f||_H1 <= C_E (1+K_s L_s)||f||_H^(1/2),
    U'_s f=-a_s^-1[a'_s(U_s f,.)],
    ||U'_s f||_H1 <= K_s L'_s C_E(1+K_s L_s)||f||_H^(1/2).

The full exterior solution is identified by gluing at S_R with its unchanged exact T_R. Therefore these are derivatives of the ACTUAL outgoing family, not of an arbitrary interior problem.

Let Lambda_s be the conormal in the FIXED angular reference measure. For reference test g,

    <Lambda_s f,g>=-a_s(U_s f,Eg).

The minus sign is the material-outward normal convention: the annulus inner outward normal is the opposite. Its derivative is

    <Lambda'_s f,g>=-a'_s(U_s f,Eg)-a_s(U'_s f,Eg).

In particular

    ||Lambda'_s||_(H^(1/2)->H^(-1/2))
       <= C_E^2 L'_s (1+K_s L_s)^2.                         (D1)

Also ||Lambda_s||<=C_E^2 L_s(1+K_sL_s). Formula D1 accounts for all moving-domain coefficients, not only variation of the boundary normal. Pullback to the transported angular coordinates merely conjugates by the smooth boundary chart and preserves differentiability with its own explicit chart norms.

For completeness, sufficient higher-domain regularity is

    s |-> Lambda_s is C1 as H^(m+2)_zon -> H^m_zon, m>=0,     (D2)

provided the level family and pullbacks have the corresponding smooth spatial bounds. It can be obtained without an analytic estimate: subtract a smooth boundary lifting, flatten a fixed boundary chart, use tangential difference quotients in the positive elliptic form to estimate first tangential derivatives of the gradient, then solve the equation for its second normal derivative using the nonzero normal-normal coefficient. This proves the local H2 estimate. Iterating the same tangential differences, commuting the finitely many coefficient derivatives, and solving successively for the highest normal derivatives proves the H^(m+2) estimate. A partition of unity and interior difference quotients complete the truncated domain; the full outgoing sphere part is handled by its exact diagonal, whose differentiated finite-order bounds are given by the radial series. Apply these estimates to the inverse-difference equation above and its remainder after subtracting h U'_s. The coefficient difference quotient converges in the required C^(m+2) norms and the weak remainder converges in H1; the same higher estimates upgrade it to the required trace norm. The normal trace costs one derivative (then a half trace derivative); taking H^(m+2) boundary input and relaxing to H^m output leaves sufficient slack. Constants depend on ellipticity, charts, coefficient derivatives, R,k and K_s. This argument concerns ordinary Sobolev scales and does not purport to bound an exponential weight.

## 3. Gauged map versus physical maps at every real level

Put h_s=r^(1/2)sqrt(M_r), alpha_s=1/2+M_s/(2M). The actual physical normal operator T_s differentiates P_s in the material-outward normal. The actual area density relative to dOmega is

    j_s=r^2 M_r sqrt(J_r),       Lambda_s=j_s T_s.

Conformal meridian orthogonality gives normal speed r sqrt(J_r), so the gauged trace-to-radial-derivative map is

    B(s)f=alpha_s f+h_s r sqrt(J_r) T_s(h_s^-1 f)
         =alpha_s f+r^-1 M_r^-1/2 Lambda_s M_r^-1/2 f.       (D3)

The r^-1 is indispensable. At r=1 this specializes to the C095 displayed formula. Equation D3 and D2 prove B is C1 on H^(m+2)->H^m and B:H^(m+1)->H^m is bounded. Derivatives of r,M and both multipliers are included. The frozen angular coordinate makes N independent of s. Replacing Lambda by T without area, or deleting the r factor, changes the operator and invalidates the following identities.

## 4. R1 through both poles

In physical meridian coordinates (Z,Y), the axisymmetric equation for u is

    u_ZZ+u_YY+Y^-1 u_Y+k^2u=0.

For Y>0 set v=sqrt(Y)u. Direct differentiation gives

    v_ZZ+v_YY+(k^2+1/(4Y^2))v=0.

Conformal pullback and Y=r sin(theta) M yield, after undoing only the singular sqrt(sin(theta)) intermediate factor, the regular variable y=r^(1/2)sqrt(M)u and

    y_ss-A^2 y+W(s)y=0,  A=N+1/2,
    W=k^2 r^2 J+(J/M^2-1)/(4(1-mu^2)).                   (R1)

Here A^2=-Delta_S2+1/4 on zonal functions. Near a pole let m=r mu and z=i r sqrt(1-mu^2). Symmetric Taylor expansion gives

    M=Phi'(m)+z^2 Phi'''(m)/6+O(z^4),
    J=Phi'(m)^2+z^2[Phi'(m)Phi'''(m)-Phi''(m)^2]+O(z^4).

Consequently (J/M^2-1)/(4(1-mu^2)) extends holomorphically to BOTH poles, with value -r^2 S(Phi)(+/-r)/6, S(Phi)=Phi'''/Phi'-(3/2)(Phi''/Phi')^2. M is nonzero on the stated domain, so the final gauge is regular. Thus R1 holds globally on the real sphere by continuity, not merely away from its axes. The non-small validity of this algebra depends on the geometric map/branch conditions, not the old inverse theorem.

## 5. Actual restriction identity gives R2 and R3

Fix s and smooth zonal f. Solve the ACTUAL outgoing problem outside D_s with gauged trace f. For t>s in the nested fluid region let y_f(t) be this same field's gauged trace on X_exp(t). Outgoing uniqueness in the exterior of D_t implies exactly

    partial_t y_f(t)=B(t)y_f(t).

It is only restriction to a smaller fluid exterior; no value of this field inside D_s is taken. Smooth up-to-boundary regularity and section 2 allow the right derivative at t=s. Differentiating gives

    partial_t^2 y_f(s)=B'(s)f+B(s)^2 f.

R1 evaluates the same left side as (A^2-W(s))f. Therefore, as an identity H^(m+2)_zon->H^m_zon and initially on the common dense C-infinity domain,

    B'(s)+B(s)^2=A^2-W(s).                               (R2)

All low degrees, including l=0, remain. This selects the genuine outgoing B by the physical inverse; R2 is not used to select one of the possible Riccati branches. Let C(s)=B(s)+A. Since A is independent of s, expanding B=-A+C gives

    C'(s)-A C(s)-C(s)A+C(s)^2=-W(s).                    (R3)

These identities alone imply no analytic inverse or collar estimate.

## 6. Complete analytic parametrix under the far-level geometry

This is a non-small consequence of the lead's exact lens estimate, whose additional real geometry is stated here explicitly. Fix a level a, positive width tau, and a farther REAL fluid level b with ell=b-a>tau. Assume regular embedded nested real levels through b and analytic nonzero coefficient branches on a slightly larger annulus containing

    exp(a-tau-eta)<|w|<exp(b+eta), eta>0.

On theta(t)=min(tau+t-a,b-t), assume only the resulting explicit analytic bounds of W, not the desired outgoing estimate. The removed pole formulas above give bounded W on the corresponding wider ellipses. Let M_W bound multiplication by W(t) in the capped and uncapped A_theta(t)^p norms, p=1/4. A concrete bound is obtained from its full Legendre expansion W=sum_j w_j P_j:

    M_W <= sup_t sum_j |w_j(t)|(2j+1)(j+1)^|p| exp(theta(t)j).

The analytic spare margin bounds |w_j(t)| by C_geom (j+1)exp(-(theta(t)+eta/2)j), so this is a convergent, computable majorant from geometry. Both zero and positive theta are included. C_geom includes the pole-disk Cauchy bounds, M^-1 and Phi derivatives; it contains no forward inverse.

Write F for the ordinary bound sup_t ||y(t)||_H^p <= F ||g||_A_tau^p for the same actual solution, obtained from the metric/lifting/physical-inverse estimate in GEOMETRY_CONSTANTS_002 and the one-dimensional trace inequality. Let C_lens be the constant in the lead's lens result, sup_t||y(t)||_A_theta(t)^p<=C_lens||g||_A_tau^p. To avoid an assumption hidden in this symbol, the proof mechanism is as follows. In the DD reference Green equation, use E_K(t)=exp(theta(t)min(N,K)); W multiplication is bounded uniformly in K by the displayed full sum. With c_ell=(1-exp(-ell))^-1, the high-output Green bound is <=c_ell ell M_W/(L+1). Choose L so this is <=1/2. The low-output term is bounded by c_ell ell exp(theta_max L) M_W F ||g||. The two boundary lifts are bounded by c_ell(1+F)||g||. Absorbing gives the valid coarse constant

    C_lens <=2c_ell[1+F+ell exp(theta_max L) M_W F],
    L+1>=2 c_ell ell M_W, theta_max=(tau+ell)/2.            (D4)

Here a harmless enlargement of c_ell may be made to cover the Green coefficient; its exact kernel is bounded by c_ell/(l+1)exp(-(l+1/2)|s-t|). No finite-mode term was inverted or set to zero. For each finite K, the physical H1 solution supplies finiteness of the capped norm. Monotone convergence in K gives the endpoint exponential norm. This is the lead's lens proof, restated to expose constants, not an independent discovery claim. It requires the far-level real fluid and cannot be inferred from a short collar alone.

Now differentiate the exact reference representation at its INNER endpoint. With

    L_a(t)=sinh(A(b-t))/sinh(A ell),
    G(s,t)=-sinh(A(min(s,t)-a))sinh(A(b-max(s,t)))
                                      /(A sinh(A ell)),

one has G_s(a,t)=-L_a(t), and for the same physical outer trace h=y(b),

    (B(a)+A)g=-2A/(exp(2A ell)-1)g
                +A/sinh(A ell)h
                +integral_a^b L_a(t)W(t)y(t)dt.              (D5)

The sign and all factors follow by differentiating both endpoint lifts, not by a principal-symbol argument. Both h and y are the actual outgoing response to g. No physical Helmholtz DD inverse is involved; the reference operator d_s^2-A^2 has strictly positive A_l even at l=0.

Let epsilon=ell-tau>0. The elementary inequalities give

    ||2A/(exp(2Aell)-1)|| <= 1/ell,
    ||[A/sinh(Aell)] : H^p->A_tau^p||
       <=2 c_ell exp(-ell/2) exp(epsilon)/(e epsilon),

using A_l=l+1/2<=l+1 and max_(x>0) x exp(-epsilon x)=1/(e epsilon). For the volume term, theta(t)>=tau-(t-a), so after comparing its two weights,

    exp((tau-theta(t))l)|L_a,l(t)|<=c_ell exp(-(t-a)/2)<=c_ell.

It follows from D4 and D5 that the COMPLETE remainder satisfies

    ||(B(a)+A)g||_A_tau^p <= C_B ||g||_A_tau^p,
    C_B <=1/ell+2c_ell exp(-ell/2)exp(epsilon)/(e epsilon) F
                         +c_ell ell M_W C_lens.             (D6)

This is an actual same-width ORDER-ZERO remainder bound, with no smallness to a sphere. It does not claim order minus one. The old full conormal loses one order; D6 proves its gauged principal cancellation with the actual global branch and a complete remainder estimate. Low modes and possible strong ordinary resolvent amplification are retained through F. No index or invertibility follows for B+A or any real shape operator.

For C109's interval s in [log Q,delta], take a=s, tau=H+s and one fixed farther real level b>H+2delta. Then a-tau=-H, ell-tau=b-H-2s>=b-H-2delta>0. Uniform bounds follow from the same annulus plus ordinary inverse/lifting bounds for the actual exterior family at these levels. The Joukowski family in GEOMETRY_CONSTANTS_002 verifies this geometry nonperturbatively. The required actual K_s bounds are ordinary forward data, and are not supplied by the old small-chart shape inverse.

## 7. Limits and first open arrow

R1-R3 and D1-D3 are ordinary moving-domain results on the actual exterior family. D4-D6 need the stronger far-real-level analytic geometry and the stated ordinary forward constants. The shorter collar hypothesis by itself has not been proved to imply this geometry. The leading local pole-removal algebra alone also does not guarantee global embedding.

The non-small spheroid example is a forward geometry, not an exact two-zero-wall state for the prescribed source. At the actual C105 S0 the old section already supplies local forward estimates; substituting S0 into these formulas does not enlarge its zero-control range. The complete ordered high real operator and the actual source/core equations remain as in the frozen sources, with no Q_j controls added. H-full owns that downstream test.

First open arrow for terminal use: the new geometric forward estimates and complete ordered response must yield a protected source-relative high/core solve on an attained zero-control region beyond the old SECTION. This file does not discharge that arrow. No falsity of that implication's conclusion, original-p endpoint, or full-class exclusion is asserted.

## 8. Reproduction

Reconstruct the pullback form with the exact sphere T_R, apply its inverse-difference identity, and differentiate the extension formula to obtain D1. Compute the metric and gauge factors before changing normal convention; verify D3 including r^-1. Expand the symmetric divided differences at both poles, then restrict the actual outgoing solution to higher real levels to obtain R2/R3. Finally differentiate the displayed DD reference kernel at a, preserving h=y(b), and check the diagonal bounds degree by degree to obtain D5-D6. All steps are analytic exact arguments; no floating scattering, finite physical-mode replacement, numerical continuation or optimization is used.


# Supporting module: BACKWARD_VOLTERRA_INVERSE_007.md
# Constructive inverse of the pure outgoing transfer with an explicit bound

H-forward AUTHOR_RESEARCH, following the lead's bounded Volterra proposal. This is an author derivation, not nonauthor review or acceptance. It uses the SAME actual gauged operator, all angular degrees and both poles. It supplies a forward transfer inverse; it supplies no real shape inverse or zero-control step.

## 1. Exact hypotheses and constants

Use the geometrically admissible non-small class of lead CRITICAL_COLLAR_DRAFT002 and GAUGED_DTN_DERIVATION_004: Q in (0,1), D=log(1/Q), sigma>0, H=sigma+D, positive delta, and a far LOGARITHMIC real fluid level b>H+2delta. The physical C095 dimensional radius is not denoted b here. Every level s in [-D,b] is an actual smooth outward nested embedded closed surface; its shell is fluid in the exterior of the inner body A. Phi, M, J, the regular gauge and both pole quotients have the stipulated analytic margins on exp(-H-eta)<|w|<exp(b+eta).

Let B denote the outer material bounded by X_1, used only to define its OWN ordinary outgoing Dirichlet solver. It may be a fluid interface for the original inner-A problem. Its complete exterior inverse uses the whole sphere DtN. The separate ordinary bound F_phys,B maps the GAUGED datum f at X_1 in H^(1/2) to the physical H1 norm on a fixed truncated exterior containing the far shell [0,b]. This additional physical datum is NOT obtained for free from F_phys,A.

Let A0=N+1/2, p=1/4, and W(s) be the exact potential in R1. Use M_- for a full multiplication bound of W(-x) on A_(H-x)^p, 0<=x<=D. It follows from the full analytic coefficient sum and the common geometric margin. This is not a truncated or freely chosen potential.

From 004 section 6 applied at a=0, tau=H, far level b, define the actual outer gauged remainder

    C_B=B_gauged(0)+A0,
    ||C_B||_(A_H^p->A_H^p) <= c_B.                           (V1)

Here c_B is PROVED from the actual outer-B physical bound and the far-lens geometry, not an independent analytic assumption: with c_b=(1-e^-b)^-1, epsilon=b-H>0, M_+ the wider-lens multiplier bound on [0,b], and

    F_B0=C_tr,B G_B F_phys,B C_H,
    C_H=sup_l (l+1)^(1/4)e^(-Hl),
    C_lens,B=2c_b[1+F_B0+b e^(theta_max,B L_B) M_+ F_B0],
    theta_max,B=(H+b)/2,
    L_B+1>=2c_b b M_+,

a valid explicit majorant is

    c_B=1/b+2c_b e^(-b/2)e^epsilon/(e epsilon) F_B0
                           +c_b b M_+ C_lens,B.              (V2)

The ordinary physical constant F_phys,B can in turn be bounded by (1+K_B L_form,B) E_geom,B C_chi,B using the actual variational inverse K_B, as proved in 005. Normal and area conversions remain those in D3. A uniform family bound requires these ordinary B-forward constants to be uniform; no new normalized inverse has been hidden among them.

## 2. Exact backwards equation and kernel norm

For prescribed f in A_H^p, write v(x)=y(-x), 0<=x<=D. Its intended Cauchy data at x=0 are

    v(0)=f,
    v_x(0)=-B_gauged(0)f=A0 f-C_B f.

The equation is v_xx-A0^2 v=-W(-x)v. Its variation-of-constants formula is exactly

    v(x)=exp(A0 x)f-A0^-1 sinh(A0 x) C_B f
             -integral_0^x A0^-1 sinh(A0(x-t)) W(-t)v(t)dt.   (V3)

A0^-1 and sinh(A0x) commute, but neither is commuted through C_B or W. The sign of the integral is minus. No outgoing Riccati branch is chosen here: C_B comes from the ACTUAL exterior of B.

For d=x-t>=0 and A_l=l+1/2,

    e^(-ld) sinh(A_l d)/A_l
       =e^(d/2)(1-e^(-2A_l d))/(2A_l)
       <=e^(d/2),                                           (V4)

because 2A_l=2l+1>=1. Also it is <=d e^(d/2). This includes l=0. Hence the diagonal kernel maps A_(H-t)^p to A_(H-x)^p with norm at most e^((x-t)/2); exp(A0x) maps A_H^p to A_(H-x)^p with exact norm e^(x/2).

## 3. Existence on the full infinite analytic scale

Let J_x=(N+1)^p exp((H-x)N), an isometry from A_(H-x)^p onto l2. Put z(x)=J_x v(x). Conjugating V3 gives an integral equation on C([0,D],l2): its kernel is the bounded diagonal in V4 followed by J_t W(-t)J_t^-1, whose norm is <=M_-.

The latter is norm-continuous in t: expand W in its full Legendre series. Each polynomial multiplication has finite bandwidth, depends continuously on its coefficients and the weight exp((H-t)(l-n)), and the common spare-width summability gives uniform convergence of those operator series. The diagonal kernel is strongly continuous (indeed norm-continuous away from any harmless identity term) and uniformly bounded on the finite triangle 0<=t<=x<=D. Its value tends to zero in norm as x-t tends to zero by the second bound in V4. The inhomogeneous term is continuous in l2. Thus Picard iteration is justified on the fixed Hilbert space without presupposing an analytic shell solution.

After conjugating by exp(-x/2), the nth iterated Volterra kernel has norm at most M_-^n x^n/n!. The full Picard series therefore converges uniformly on [0,D], with every angular degree retained, and uniqueness follows either from the same factorial estimate for a homogeneous solution or the integral Gronwall inequality. In particular

    ||v(x)||_(A_(H-x)^p)
       <=e^(x/2)(1+c_B)||f||_A_H^p
          +M_- integral_0^x e^((x-t)/2)||v(t)||_(A_(H-t)^p)dt,

so

    ||v(x)||_(A_(H-x)^p)
       <=(1+c_B)e^(x(1/2+M_-))||f||_A_H^p.                  (V5)

The estimate is deliberately coarse. It does not assert physical blowup when a majorant is large.

Since H-x>=sigma>0, the solution is uniformly smooth in real angular variables. Differentiating the modewise integral equation once and twice on weaker polynomial orders yields v_x in A_(H-x)^(p-1), v_xx in A_(H-x)^(p-2), with the stated initial Cauchy values and the exact PDE. Equivalently, fixed positive angular slack converts all polynomial derivative losses to ordinary smooth convergence. The pole-regular W and final gauge imply a smooth axisymmetric physical shell solution through BOTH poles. No separate pole boundary condition is introduced.

## 4. Physical gluing, without evaluation in the outer solid

Solve the ACTUAL outgoing exterior-B problem with physical trace f/M_1^(1/2) on X_1. Its gauged normal derivative is B_gauged(0)f. Independently use V3 to construct the field on the INNER shell -D<=s<=0, then undo the regular gauge.

At s=0 its gauged value is f and its s derivative is -v_x(0)=-A0 f+C_B f=B_gauged(0)f. Therefore both physical value and material-outward normal derivative match, because

    partial_nu u=(r sqrt(J))^-1 r^-1/2 M^-1/2
                     [y_s-(1/2+M_s/(2M))y].

This retains the actual normal and gauge factors, while surface measure is r^2 M sqrt(J)dOmega. Green's identity on the two sides leaves no surface source. The joined field is a genuine Helmholtz solution on the COMPLETE exterior of A, with the outgoing branch inherited from the exterior-B solution. The shell was constructed by its PDE and Cauchy data; an already-defined B-field was never evaluated in its material. It now becomes part of the joined A-exterior solution by this construction.

Put g=v(D) in A_sigma^p. The joined field has exactly the physical inner trace Q^-1/2 M_Q^-1/2 g. Actual exterior-A uniqueness identifies it with P_A of that datum. This establishes the required outgoing transfer relation using both Cauchy datasets and all modes, without a Fredholm-only step.

## 5. Explicit inverse bound in the exact normalization

The pure normalized transfer is

    K g=Q^-N y(0),
    K=Q^-N M_1^1/2 E_A Q^-1/2 M_Q^-1/2,

where E_A is the actual outgoing physical trace from X_Q to X_1. For any z in A_sigma^p take f=Q^N z. Since H=sigma+D, ||f||_A_H^p=||z||_A_sigma^p. The construction gives g=v(D), K g=z, and

    ||K^-1||_(A_sigma^p->A_sigma^p)
       <=(1+c_B) exp(D(1/2+M_-)).                            (V6)

To see that this is the two-sided inverse, Kg=0 for an actual A-outgoing field means its whole trace on X_1 is zero; outgoing uniqueness outside B and connected-exterior continuation force g=0. Alternatively the analytic Cauchy uniqueness in V3 applied to the actual field gives the same conclusion. Thus the constructed right inverse is the actual inverse. No finite kernel is deleted.

The bound uses separately stated A-forward data for the direct forward theorem and B-forward data for V1-V2. It is a genuine quantitative pure-transfer inverse beyond old small perturbation under the far-level geometry. Its constants may be very large; no favorable near-root, scattering number or source parameter is fabricated.

## 6. Scope and comparison

The new content relative to the fixed-geometry Fredholm/uniqueness consequence is V6 with its actual ordinary B-forward dependence and a constructive analytic shell solve. It does not give a lower bound for the source-dependent REFLECTED real shape difference, its full compact perturbation, or the finite compatibility core. Physical injectivity applies to one outgoing field here; there is no corresponding argument for the real phase difference. The ordered outer-width phase multipliers and true normal/source factors cannot be removed.

At a C105 old-section state where the stronger geometry is checked, the formula is a different forward estimate. It is not an enlarged actual zero-control interval and does not remove the auxiliary epsilon q_z. Original k,d,p remain fixed, and normalization returns by x=Oy/k with Oe3=d. No Q1/Q2 source coefficients or new complex controls are granted.

First terminal open arrow: use the quantitative forward bounds to obtain a source-relative full real high/core solve and protected nonlinear region on attained zero-control states beyond old SECTION. V6 is a tool for that arrow, not its solution.

## Reproduction

Verify V3 by twice differentiating in x, check its two initial values, and prove V4 degree by degree including l=0. Conjugate to the fixed l2 space and sum the factorial Picard estimate. Undo the gauge and use the displayed true normal formula to check BOTH traces at X_1. Finally apply the exact Q^N weight identification to V5 at x=D. No numerical computation, source scan, optimization, finite angular solve or new external theorem is used.


# Final declared tool statement
# H-forward candidate tool statement

AUTHOR_RESEARCH. This is the exact limited object offered to the lead for integration, not an accepted CB/SC theorem. Proof files: GAUGED_DTN_DERIVATION_004, GEOMETRY_CONSTANTS_002, TRACE_LIFT_CONSTANTS_005 and BACKWARD_VOLTERRA_INVERSE_007, together with the bound lead lens draft002.

Let k>0, 0<Q<1, D=log(1/Q), sigma>0, H=sigma+D, delta>0, and let b>H+2delta be a LOGARITHMIC level. Let Phi be conjugation-real and holomorphic on a neighborhood of exp(-H-eta)<=|w|<=exp(b+eta), eta>0. Define the C095 symmetric factors M,J,Z and X_r exactly as in the current task. Assume the real surfaces X_(e^s), -D<=s<=b, are smooth embedded complete closed surfaces forming an OUTWARD nested foliation of actual exterior fluid outside the inner material A bounded by X_Q. Require connected complete exteriors, regular pole charts, positive real metric factors, and the analytic nonzero gauge/normal branches and bounded removed quotient W on the used ellipses with the common spare margin. These are concrete geometric inputs; there is no double-zero-wall condition.

Use the ACTUAL outgoing Dirichlet problem for each relevant exterior, truncated only with the whole fixed-sphere outgoing DtN. The gauged variable is y=e^(s/2)sqrt(M)u, and A0=N+1/2. Let ordinary physical variational inverse/lifting constants be supplied for the original exterior A and, for the quantitative inverse conclusion, separately for the exterior of B bounded by X_1. For a uniform family of DtN maps supply the corresponding ordinary family constants. None of these inputs is an analytic or normalized propagation/shape inverse.

Then the following statements are the candidate conclusions.

1. The actual area map Lambda_s=j_s T_s, j_s=r^2 M sqrt(J), is differentiable after transport, and its derivative obeys D1, C_E^2 L'_s(1+K_s L_s)^2, on H^(1/2)->H^(-1/2). With smooth geometry it is C1 on H^(m+2)->H^m. The ACTUAL gauged map is B_gauged(s)=1/2+M_s/(2M)+r^-1 M^-1/2 Lambda_s M^-1/2. On the common dense smooth zonal domain, R1, R2 and R3 hold with the exact W specified by the task and both pole values retained.

2. The lead's non-small lens theorem gives the exact C1 width sigma+s-log Q for s<=delta. The complete endpoint parametrix D5 then proves B_gauged(0)+A0 is bounded A_H^(1/4)->A_H^(1/4), with the explicit majorant V2/D6 in terms of the ordinary exterior-B forward bound, farther-real-level margin, geometry and full W multiplier constants. This is an order-zero analytic remainder; no one-order analytic DtN remainder gain is asserted.

3. The pure normalized outgoing transfer K=Q^-N M_1^(1/2) E_A Q^(-1/2) M_Q^(-1/2) is a bounded isomorphism of A_sigma^(1/4). Besides the lead's one-order compact remainder, it has the constructive inverse bound

       ||K^-1|| <= (1+c_B) exp[D(1/2+M_-)],

   where c_B is the PROVED actual gauged DtN remainder bound in item 2 and M_- is the full multiplier bound of W(-x) at widths H-x, 0<=x<=D. Backward Volterra construction and BOTH Cauchy trace matches identify this inverse with the actual outgoing exterior-A solution. It is not a Fredholm-only assertion.

4. The admissible class includes Phi(w)=beta(w+gamma/w), beta>0, gamma/Q^2=1/2, sigma+eta<(log2)/2, with arbitrary finite allowed far level. These are actual nested prolate spheroids of inner axial ratio three. The energy conversion admits G^2<=max(2,22/(beta^2 Q^2)); all complex pole/branch margins are explicit.

No claim follows here about invertibility of the source-dependent reflected real shape operator, the zero-control finite core, a larger attained state set, a t=1 endpoint, the original fixed-p CB/SC pair or full-class uniqueness. The old C105 S0 remains an auxiliary-incidence state inside its old SECTION. Applying the stronger geometry to that frozen state is a separate check. Original physical coordinates are restored by x=Oy/k, Oe3=d; k,d and coefficient-one p are never altered.

