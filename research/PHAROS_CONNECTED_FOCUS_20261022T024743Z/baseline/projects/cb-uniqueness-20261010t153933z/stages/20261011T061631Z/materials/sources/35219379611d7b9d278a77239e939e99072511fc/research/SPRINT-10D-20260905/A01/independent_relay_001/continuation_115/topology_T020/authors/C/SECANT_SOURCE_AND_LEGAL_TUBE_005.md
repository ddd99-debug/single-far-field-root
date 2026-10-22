# Actual secant source bounds and the remaining moving-wall tube test

Continuation after root steering002; AUTHOR_RESEARCH, no review inheritance.
The exact B DRAFT_002_FINITE_SOURCE_SECANT.md and lead002 have been read in full.
This is the permitted bounded competitor on the SAME walls
xi(z)=xi_star+z v_xi, not a new seed, arbitrary load or another solution graph.
The parameter z in this file is NOT the true material barycenter, denoted b_ctr.

## 1. Exact real path and original source

Put eps=1-t0, a=1/eps, U=u'(t0), C=chi'(t0),
D=sqrt(a^2+t0^2 C^2)>0. Neither U nor C is assumed nonzero. Define

 w=t0+(a-i t0 C)z, q=|w|,
 beta=eps/(eps+q), t=q/(eps+q),
 u=u_star+Uz, phi=-arg w, chi=chi_star+phi.            (T1)

For real z>=0, Re w=t0+az>0, so this is a single real branch. Direct
differentiation gives

 q'=(a t0+D^2 z)/q>0,
 t'=eps q'/(eps+q)^2>0,
 phi'=t0^2 C/q^2,
 |phi(z)|<=arctan(t0 eps |C|).                       (T2)

At z=0, t=t0,t'=1,u'=U,phi'=C. The raw residual is exactly
beta M_xi(z)[J0+z J1], where the two FIXED whole incidents are

 J0=[eps(m+zeta_star h)+t0 exp(-i chi_star)p]/zeta_star,
 J1=[eps U h+(a-i t0 C)exp(-i chi_star)p]/zeta_star.  (T3)

Indeed t exp(-i phi)=beta w and 1-t=eps beta. The physical incident remains
I=(1-t)exp(i chi)(m+(u+iv)h)+t p, v=1/10, c=0. Thus no freely chosen complex
load has been added. The same current own-exterior operator acts on every term;
the actual inner-soft field and whole outer residual retain all modes.

The variable beta z is increasing, since
(beta z)'=eps[eps+(t0^2+a t0 z)/q]/(eps+q)^2>0. Moreover

    0<beta<=1, 0<=beta z<eps/D.                     (T4)

These inequalities pay a real finite-source bound, not a state or geometric
bound. In particular u can grow while the actual coefficient (1-t)u stays
bounded. Divergence of the coordinate u is not divergence of the entire input.

## 2. Explicit actual entire-source bound

Let B_R^C={x in C^3: |x|<=R}. The solid-wave identity

 j_l(r)P_l(x3/r)=(4pi i^l)^-1
                   integral_S2 exp(i x.omega)P_l(omega3)dOmega

holds first on real x by the plane expansion and extends by its entire power
series. Since |P_l(omega3)|<=1 for real omega, every fixed Cartesian derivative
is bounded by exp(R) on B_R^C. Therefore the ACTUAL old templates obey

 ||m||_(C^k(B_R^C))<=|H0(a_seed)|exp(R),
 ||h||_(C^k(B_R^C))<=|H3(a_seed)|exp(R),
 ||p||_(C^k(B_R^C))<=exp(R),                         (T5)

using the maximum over individual derivatives through order k; a sum norm
adds its explicit number of multi-indices. Here a_seed is the C111 inner seed
radius; it is distinct from a=1/eps in T1. This distinction avoids replacing
the actual source coefficients by a parameter-path number.

Set A0=|H0(a_seed)| and A3=|H3(a_seed)|. For EVERY real z>=0, the complete
incident satisfies the explicit bound

 ||I(z)||_(C^k(B_R^C))
 <=exp(R)[eps A0+(eps|zeta_star|+eps^2 |U|/D)A3+1]. (T6)

This follows from T4 and the exact physical coefficients. It is a bound for
the actual entire source, independent of geometry and of z, with no numerical
root or near-root. It includes the whole plane; the outgoing response has not
been bounded by truncating its modes.

For comparison with the anchor, a sharper finite variation bound uses

 B_m(z)=|t(z)-t0|+2(1-t(z))|sin(phi(z)/2)|,
 ||I(z)-I(0)||_(C^k(B_R^C))
 <=exp(R)[B_m(z)(A0+|zeta_star|A3)
               +eps beta z |U|A3+|t(z)-t0|].       (T7)

This is a triangle upper bound, not a claimed small value. At a finite chosen
z its exact scalar arguments can be compared with the actual source compact.
The physical source coordinate clearance is a DIFFERENT condition:
|Uz|<d_u and |phi(z)|<d_chi in the selected real phase chart.

## 3. A genuine complex source tube; perfect-square exception

For complex z use w_+=t0+(a+i t0 C)z and w_-=t0+(a-i t0 C)z. If C!=0,
the zeros z_+/-=-t0/(a+/-i t0 C) are distinct simple zeros. Their distance
from the nonnegative real axis is t0/D. A uniform complex tube of radius

    rho=theta t0/D, 0<theta<1,
    dist(z,[0,Z])<rho                              (T8)

contains neither zero. On this simply connected tube choose the branch
q=sqrt(w_+ w_-) with q(0)=t0. For z within rho of a real r>=0,
|w_+/-(z)-w_+/-(r)|/|w_+/-(r)|<=theta. Each relative factor has argument
at most arcsin(theta); hence q has argument at most arcsin(theta),

 Re q>=c_theta q(r)>0,
 c_theta=(1-theta)sqrt(1-theta^2),
 |exp(+/-i phi)|=|w_+/-/q|
                  <=c_phi=sqrt((1+theta)/(1-theta)),
 |t|<=c_t=1/sqrt(1-theta^2), |beta|<=1.             (T9)

The expressions agree on overlapping disks by analytic continuation. In
particular eps+q never vanishes. Since q(r)>=D r, also

 |beta z|<=B_z=max(rho,eps/(c_theta D)).             (T10)

To check T10 bound eps(r+rho)/(eps+c_theta D r); a ratio of two affine
positive functions attains its supremum on [0,infinity) at an endpoint.
Thus a COMPLETE complex source bound on T8 is

 ||I(z)||_(C^k(B_R^C))
 <=exp(R)[eps c_phi A0
       +eps c_phi(|zeta_star|+|U| B_z)A3+c_t].       (T11)

This pays the source part of C095 an:source on a demonstrably specified complex
parameter tube. It does NOT pay its rotated geometry/forward-inverse hypotheses.
It is also an upper bound for finite Z; the tube never crosses a radicand zero.

If C=0 the radicand is (t0+az)^2. Select q=t0+az and phi=0. Then
beta=eps/(1+az), t=(t0+az)/(1+az). The radicand zero -t0/a is removable in
these physical formulas; it is NOT a branch singularity. Their potential
pole is instead -1/a=-eps, so a tube dist(z,[0,Z])<rho<eps is lawful, with
|beta|<=eps/(1-a rho), and elementary rational bounds replace T9-T11.
No inverse-t0 branch-radius restriction is asserted in this exceptional case.

For C!=0, the simple square-root branching is genuine for t(z); the high-degree
plane component of I is t(z) p_(>=4), which cannot be canceled by m/h or the
two regular controls. Therefore the PHYSICAL entire incident cannot in general
be holomorphic through either simple radicand zero. This does not imply that
the raw residual on an unknown special geometry has a nonremovable singularity.

## 4. Paying the moving-wall residual without unnecessary source-jet losses

Put Z_geo(z)=M_xi(z)J0 and L_geo(z)=M_xi(z)J1. They are geometry-parametric
responses to the FIXED actual sources T3; they do not depend on the square-root
source coordinates. Hence one may prove their holomorphy on a complex GEOMETRY
tube, possibly wider than T8, without paying the source phase branch radius.
The real residual still has its exact prefactor beta; it is never silently
rescaled into another diagnostic object.

At the anchor Z_geo(0)=0 and Z_geo'(0)+L_geo(0)=0 by the full old tangent.
Integration twice, with the second integral rearranged for z L_geo, gives

 Rpred(z)=beta z^2 integral_0^1
        [(1-r)Z_geo''(rz)+L_geo'(rz)]dr.             (T12)

The integrand is the WHOLE current same-field forcing. K acts on it before
any absolute bound if signed return is sought. No independent source column,
geometry acceleration, pole term or old-source derivative is deleted.

For fixed geometric analyticity radius rho_g around EVERY point of [0,Z],
suppose the actual rotated/collar estimates establish in A_H^(1/4)
sup||Z_geo||<=M0 and sup||L_geo||<=M1 on the complex tube. Cauchy on any
strictly smaller common radius rho_g gives

 ||Rpred(z)||<=beta z^2(M0/rho_g^2+M1/rho_g),
 |G^-1 K Rpred(z)|/t0
 <=(beta z^2/t0)||G^-1 K|| (M0/rho_g^2+M1/rho_g).    (T13)

The bounds can use signed derivative estimates instead of this triangle bound.
This formula separates PAID source T5/T11 from UNPAID actual physical response
M0,M1/rho_g. It is not a supplied analytic output hypothesis in disguise: those
numbers must be derived from the rotated current CFIE/variational inverse,
complete transfer, complex outer evaluation separation and the same poles.
The two-source frozen-wall cancellation K R_frozen=0 does not establish them.

## 5. An exact finite new-coverage and legal-domain test

The old full forward t coverage ends at tau_old=4t0<1. Since T2 is strictly
increasing, its crossing parameter is the positive solution q(Z_old)=q_old,
q_old=4t0 eps/(1-4t0). Explicitly

 Z_old=(q_old^2-t0^2)/
             [sqrt(D^2 q_old^2-t0^4 C^2)+a t0],
 3t0/[D(1-4t0)]<=Z_old<=3t0 eps/(1-4t0).           (T14)

These follow from t0+az<=q(z)<=t0+Dz. Thus a new finite proposal must choose
Z>Z_old, not merely Z>3t0 or another old subinterval. No tau has been shrunk.
The exact real source comparisons T7 and |UZ|<d_u, |phi(Z)|<d_chi now use that
same Z. The chosen geometry is STILL xi_star+z v_xi. In the affine meridian/Q
coordinates its complete strong displacement is exactly z v_xi, but the
physical embeddings and their radial reparametrizations are nonlinear.

For a complex correction radius r_xi and parameter radius rho_g, a sufficient
OLD meridian-ball test, if eps_xi is its ACTUAL frozen radius, is

 d_seed,star+(Z+rho_g)||v_xi||_(12,Hg)+r_xi < eps_xi. (T15)

Here d_seed,star is the actual distance of xi_star to the same seed in that
norm, including Q and the fixed gauge. The actual radial-map derivative bound
L_rad,rot on this ball would then give the rotated C2 estimate

 C_CFIE ||T_sphere^-1|| L_rad,rot
     [d_seed,star+(Z+rho_g)||v_xi||+r_xi] < q_inv<1.  (T16)

One must use the correct wall-dependent constants and common larger rotation
domain, not an unrotated real C2 norm. The full new real joint inverse still
needs its own high/low/core/tail perturbation estimate, including current
normals and both actual source columns. T16 concerns the physical forward
responses needed for T12; it is not that joint inverse.

The real tube additionally uses M9-M12 of file004: cumulative width exceeding
sup log(1/Q), actual gap/reach/embedding reserves, actual outward foliation,
regular poles and M/J/log branches, full source generating-region clearance,
and integrated CURRENT flux reserve. Both Laurent means and Q remain. At each
state the true center b_ctr is recovered from its inner volume moment, and the
same translation/phase acts once on both walls and the complete source/field.
The explicit source bounds above are uncentered; for a centered complex spatial
compact pay its translated radius and exp(-i b_ctr) factor using the actual
complex bound on b_ctr. On the real slice the phase has unit modulus.

## 6. Endpoint check, separated from finite usefulness

As z tends to infinity, beta z ->eps/D and phi ->arg(a+i t0 C). Thus
(1-t)u ->eps^2 U/D. If U!=0 the auxiliary h load tends to a nonzero whole
regular wave with the corresponding phase, so this path's source does NOT
approach p. If U=0 its auxiliary source does tend to zero, so the incident
can approach p. Neither case ensures lawful or bounded affine geometry or
any zero residual. No assumption U!=0 has been made. The real entire input
can remain bounded even when the coordinate u diverges; parameter-chart
clearance and disappearance of the auxiliary load are different requirements.

## 7. Actual result and first unpaid useful inequality

T1-T11 pay exact real and complex source bounds for this concrete moving-wall
competitor, with the perfect-square exception and source/gauge conventions
checked. They are stronger information than a formal source jet or an endpoint
countertest. T12 keeps the complete nonautomatic geometry return; T14 locates
the actual new-coverage comparison without inventing tau.

The FIRST unpaid useful inequality on this route is T16, for a tube satisfying
T15 and a real endpoint Z>Z_old, with the simultaneously required complex
outer-evaluation separation and old width branches. The read old proofs give
the existence and use of these local constants; they do not give a verified
favorable comparison for this extrapolated polynomial tube at its required Z.
Accordingly M0,M1/rho_g in T13 have not been supplied, nor a whole correction
or new state. Failure to instantiate T16 is missing evidence, not a proof
that the tube or a finite step is impossible. The source bounds remain useful
if the lead/another author supplies precisely that current geometry estimate.
