# Complete actual pressure in the forward cone below the creeping scale

Status: author candidate, **unverified**. No native submission is authorized.
This is a growing-weight transfer theorem, not a new fixed-S construction.
It applies to every physical parameter family specified below. During this
round W9 was accepted as fact_id 459d8bd60c5aab79, whose authoritative full
statement was freshly fetched. That fact supplies the EXACT balanced family
in the corollary below; the new pressure estimate here remains unverified.
The general statement also retains a bounded physical translation and its
full phase response. The native predecessor for the balanced-family
existence assertion is 459d8bd60c5aab79.

## Statement

Fix the original physical frequency k>0, a unit incidence d, and its
counterclockwise quarter-turn e. For real theta put C=cos(theta), Y=sin(theta),

    n=-C d+Y e, t=Y d+C e,
    h=1+(89/24)C^4-(81/40)C^6,
    p=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    epsilon=1/1000,
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' t, rho_j=H_j+H_j'', j=+,-.

Fix 0<delta<min(1/192,3epsilon/32). These support curves bound strictly
convex analytic bodies B_+,B_- with positive curvature and strict nesting.
Set r_+=1+epsilon and r_-=1. Fix finite constants C_*,V_*>=0.

For every sufficiently large real K let L=K/k and E_K=log(2+K)/K.
Choose arbitrary real parameters s_K>0, phi_K,psi_K and a physical vector
v_K satisfying

    |s_K-1|+|phi_K|+|psi_K|<=C_*E_K, |v_K|<=V_*.

No continuity in K is required. Let

    A_-(K)=L R_(psi_K) B_-,
    A_+(K)=Ls_K R_(phi_K) B_+ +v_K,

where R_omega is counterclockwise rotation. The bodies are strictly nested
for all sufficiently large K. For each body independently solve the
actual outgoing exterior Dirichlet problem for the SAME coefficient-one
plane wave exp(ik d.x). Write its total field as U_j, its material-to-fluid
normal derivative as q_j, and Q_j=(Re q_j,Im q_j)^T. Define the COMPLETE
real pressure matrix by

    P_j(tau,a)=integral_boundary(A_j)
        exp(2tau a.x)(a.nu_j) Q_j Q_j^T ds,
    Pi_j(sigma,a)=P_j(sigma/L,a)/(k^2 L).

Fix 0<eta<1/3 and 0<=Z<infinity. For sigma>=2Z+1 and |z|<=Z set

    a_(sigma,z)=sqrt(1-z^2/sigma^2)d+(z/sigma)e,
    F_r(z)=z sinh(2rz)/(2r^2)-3 cosh(2rz)/(4r^3).

For every function S(K) tending to infinity, the following convergence is
uniform over all allowed parameters, |z|<=Z, and the nonempty intervals
S(K)<=sigma<=K^(1/3-eta):

    sigma^4 Pi_j(sigma,a_(sigma,z)) -> 2F_(r_j)(z) I_2.       (1)

Consequently there are constants S_*,K_* such that for every K>=K_*,
every S_*<=sigma<=K^(1/3-eta), and every |z|<=Z,

    P_+(sigma/L,a_(sigma,z))-P_-(sigma/L,a_(sigma,z))
       >= c_epsilon k^2 L sigma^(-4) I_2,
    c_epsilon=(11/16)epsilon/(1+epsilon)^4>0.                 (2)

All physical sources, both real phase directions, and every boundary arc
are included. If these same physical parameters also satisfy the four
zero-row observables, (1)-(2) apply without any additional condition.
Those four equations are neither assumed to imply a source estimate nor
solved by this theorem. No equality of complete far fields is asserted.

In particular, select ONCE any sequence of exact balanced pairs supplied
by fact_id 459d8bd60c5aab79 for these fixed k,d,epsilon,delta. It has v_K=0
and the stated parameter bounds along K=K_m. The SAME sequence, selected
without reference to eta,Z or a weight interval, has conclusion (2) for
each eta,Z after increasing the thresholds. It continues to satisfy all
four exact zero-row observables at those same members. This application
uses the accepted existence theorem, not an unverified root selection.

The restriction to a forward cone of angular width O(1/sigma), and the
strict exponent loss eta>0, are part of the conclusion. Neither may be
removed using this proof.

## 1. Geometry and the size of every physical correction

Direct differentiation gives

    rho_+=1+epsilon[1+(89/2)C^2-(931/8)C^4+(567/8)C^6],
    rho_-=1+delta[5sin(2theta)-28sin(4theta)-63sin(6theta)].

The bounds h>=1, |p|<=16/3, |rho_--1|<=96delta, and
|rho_+-1|<=931epsilon/4 imply positive radii and a support gap >epsilon/2.
For any theta_0,

    d/dtheta [n(theta_0).(X_j(theta)-X_j(theta_0))]
       =-rho_j(theta)sin(theta-theta_0).

It is negative on the following half-circle and positive on the next.
Thus every tangent is a strict supporting line and the analytic closed
curve is embedded and strictly convex. Support ordering gives nesting.
The transformed curves keep a fixed positive gap for large K.

Parametrize the actual RESCALED walls in laboratory normal angle by

    Y_(K,-)(theta)=R_(psi_K)X_-(theta+psi_K),
    Y_(K,+)(theta)=s_K R_(phi_K)X_+(theta+phi_K)+v_K/L.

Then their normal is n(theta), and Y'_(K,j)=rho_(K,j)t, with

    rho_(K,-)=rho_-(theta+psi_K),
    rho_(K,+)=s_K rho_+(theta+phi_K).

Put theta_top=pi/2 and theta_bottom=-pi/2. The identity

    p=(32/15)sin(theta)cos(theta)^3[27cos(theta)^2-20]

gives, at either glancing point, p=p'=p''=0. Also h=1 and
h'=h''=h'''=0 there. More precisely near the top, with u=theta-pi/2,

    h=1+(89/24)u^4+O(u^6), p=(128/3)u^3+O(u^5).

Using the support identity d.X=-H cos(theta)+H' sin(theta) proves

    d.Y_(K,j)(theta_top/bottom)=O(E_K^2+K^(-1)),
    e.Y_(K,j)(theta_top)=r_j+O(E_K+K^(-1)),
    e.Y_(K,j)(theta_bottom)=-r_j+O(E_K+K^(-1)),
    rho_(K,j)(theta_top/bottom)=r_j+O(E_K).                   (3)

All fixed finite geometry derivatives are uniformly bounded. In the
weight range of the statement,

    sigma(E_K^2+K^(-1))=o(1).                               (4)

No smallness of K times a general support displacement is asserted.
The incident phases elsewhere on the wall can change by O(log K).

## 2. Actual source inputs, with their exact scope

For one FIXED reference B, incidence alpha, and reference frequency
kappa, write the actual total-field normal derivative as

    q_B(kappa,alpha,x)=kappa exp(i kappa alpha.x)V_B(kappa,alpha,x).

Here V is the physical current envelope, not a freely chosen layer density.
The following are the two distinct external inputs used.

**Algebraic glancing input.** Ecevit--Reitich, MPI-MiS preprint 137/2006,
Theorem 2.1 (2.12), retains alpha explicitly and gives the current expansion
with constants uniform in alpha. The published source is *Analysis of
multiple scattering iterations for high-frequency scattering problems. I:
The two-dimensional case*, Numer. Math. 114 (2009), 271-354, DOI
10.1007/s00211-009-0249-z, Theorem 2.1/Corollary 2.1. In our normalization
the portion used is

    kappa V_B = sum_(p=0)^P sum_(q=0)^Q
       kappa^(2/3-2p/3-q)b_pq(alpha,x)
       Psi^(p)(kappa^(1/3)Z(alpha,x))+R_PQ,
    |partial_s^m R_PQ|
       <=C_PQm(1+kappa)^[-min(2P/3,Q+1/3)+m/3].             (5)

The coefficients are smooth on the fixed incidence/boundary parameter
set. Z is positive in illumination, negative in shadow, and has simple
zeros at the two tangencies. Psi is entire,

    Psi(t)=a_0 t+O(t^(-2)) as t->+infinity, a_0!=0,

with differentiable asymptotics, and decreases faster than every power
with its derivatives as t->-infinity. The illuminated coefficient is
a_0 b_00 Z=2i alpha.nu. The normalization and global extension are in
Dominguez--Graham--Smyshlyaev (DGS07), *A hybrid numerical-asymptotic
boundary integral method for high-frequency acoustic scattering*, Numer.
Math.106 (2007),471-510, DOI10.1007/s00211-007-0071-4, Section5,
Theorem5.1, Corollary5.3 and its full proof, especially (5.13)-(5.15).
The papers' current definitions and actual exterior/combined-field setup
were read; no interior nonresonance is required.

Let ell be arclength distance to the nearest tangency, and set
V_0=2i min(alpha.nu,0). The simple zeros and smooth coefficient bounds,
together with P=1,Q=0 in (5), give

    |V_B-V_0|<=C[kappa^(-1)
            +kappa^(-1/3)(1+kappa^(1/3)ell)^(-2)],
    |V_B|<=C.                                             (6)

Indeed |Psi(t)-a_0 max(t,0)|<=C(1+|t|)^(-2); the p=1 term
after division by kappa is O(kappa^(-1)), and its remainder is
O(kappa^(-4/3)). Off fixed tangency charts the same inequality follows
from the illuminated expansion and shadow symbol decay.

**Exponential SHADOW UPPER input.** DGS07 Theorem6.5/Remark6.6,
pp.503-504, equation(6.11), gives for each fixed 0<b<1/3, outside
the shadow transition strips of arclength C_b kappa^(-1/3+b),

    |V_B(kappa,alpha,x)|
       <=C_b kappa^(-1/3)exp[-c_b kappa^(1/3)ell].          (7)

The reference contour is fixed. The incident-location uniformity used
here is precisely the source-location-uniform upper result invoked in
Remark6.6 when extending [44,Theorem2] to plane-wave incidence. A remote
source ranges over -R alpha; its angular location is part of its location.
Restricting alpha to a fixed small closed neighborhood of d uses that
uniformity. This is not an inference of moving-SHAPE uniformity from
compactness. It imports only the established upper bound, not a complex
normalized two-path remainder or differentiated exponential errors.

The uniform-in-incidence interpretation of this cited upper input is
explicit here, so it can be checked at the eventual native gate. If only
a single-incidence version were supplied, the unrotated assertion would
still follow; the varying-rotation assertion would then need this exact
additional source estimate. It must not be silently replaced by pointwise
fixed-incidence bounds with uncontrolled constants.

For the two transformed bodies there is no arbitrary shape family. The
exact scale/rotation/translation formula is

    q_(LsRB+v)(LsRx+v)/k
       =exp(ik d.v) exp(i sK (R^(-1)d).x)
          V_B(sK,R^(-1)d,x).                              (8)

Thus (6)-(7) apply to precisely B_+ and B_-; s stays in a fixed positive
interval, and alpha=R^(-1)d stays near d. On the actual rescaled walls
define w_j(theta)=q_j(LY_(K,j)(theta))/k. Equations (6)-(8), with
uniformly comparable arclength and angular distance, apply in laboratory
theta with kappa replaced by comparable K. In particular

    w_j(theta)=exp(iK d.Y_(K,j)(theta))V_(K,j)(theta).

The physical translation phase is retained in this identity.

## 3. Weighted errors on the illuminated boundary

Suppress j and write nu=n(theta), rho=rho_(K,j), and Y_K=Y_(K,j).
At the top use inward illuminated distance v=pi/2-theta>=0; at the
bottom use v=theta+pi/2>=0. On a fixed small endpoint neighborhood,
(3)-(4) give, uniformly for |z|<=Z,

    exp(2sigma a.Y_K)<=C_Z exp(-c sigma v),
    |a.nu|<=C_Z(v+sigma^(-1)), |V_0|<=Cv.                  (9)

The complement of the two endpoint neighborhoods in illumination has
d.Y_K<=-c_0<0 for K large. Its entire pressure, trace and chi, after
multiplication by sigma^4 is bounded by C_Z sigma^4 exp(-c sigma).

Let R=V_(K,j)-V_0 and N=K^(1/3). From (6),

    ||V_(K,j)|^2-|V_0|^2|, |V_(K,j)^2-V_0^2|
       <=C[vK^(-1)+vN^(-1)(1+Nv)^(-2)
                       +K^(-2)+N^(-2)(1+Nv)^(-4)].         (10)

Both expressions are controlled because |u^2-v^2|<=|u-v|(|u|+|v|).
Multiplying (10) by (9) and integrating proves an error bound

    C_Z[K^(-1)sigma^(-1)log(2+N/sigma)
                       +N^(-4)+K^(-2)sigma^(-2)]          (11)

when 1<=sigma<=N. To check the largest term, put u=Nv in

    N^(-1)integral_0^infinity
      exp(-c sigma v)(v+sigma^(-1))v(1+Nv)^(-2)dv.

Its v^2 part is at most C/(K sigma). Its v/sigma part is
at most C log(2+N/sigma)/(K sigma), by splitting the u integral
at 1 and N/sigma. The square term has integrable u(1+u)^(-4)
and (1+u)^(-4), giving N^(-4)+C/(K sigma). The constant K^(-1)
cross term is O(K^(-1)sigma^(-3)), and the constant square term is
O(K^(-2)sigma^(-2)). This gives (11).

After multiplication by sigma^4, (11) is o(1) uniformly for
sigma<=K^(1/3-eta); its largest possible factor is
O(K^(-3eta)log K). This controls the trace AND the complex-square error,
without identifying their signs or deleting a physical phase.

## 4. Every shadow contribution is controlled

Choose b=eta/2 and a sufficiently large fixed D, and put

    d_K=D K^(-1/3+b).

On the two shadow transition pieces v<=d_K, (3)-(4) and sigma d_K=o(1)
give a uniformly bounded spatial weight. Here V_0=0, and (6) gives

    |w|^2<=C[K^(-2)+N^(-2)(1+Nv)^(-4)].

Using |a.nu|<=C_Z(v+sigma^(-1)) and bounded rho, their total absolute
matrix norm is at most

    C_Z[K^(-2)(d_K^2+d_K/sigma)+N^(-4)+(K sigma)^(-1)].    (12)

Multiplying by sigma^4 makes every term tend to zero in the stated
range. No sign of the shadow pressure factor is assumed.

On the rest of the shadow, take ell as distance along the rescaled wall
to its nearer tangency. Since |Y'|=1 in arclength,

    d.Y_K(x)<=max_glancing d.Y_K+ell.

The transverse factor exp(2sigma (z/sigma)e.Y_K) is uniformly bounded
for |z|<=Z. Equation (7), valid here by the choice of D, therefore gives

    exp(2sigma a.Y_K)|w|^2
       <=C_Z N^(-2)exp[-(2c_b N-C sigma)ell]
       <=C_Z N^(-2)exp(-c_b N ell)                         (13)

for all large K, because sigma/N<=K^(-eta). As ell>=c d_K,
its complete integral, even multiplied by sigma^4, is bounded by a
polynomial in K times exp(-c K^b), and tends to zero.

This is the reason for eta>0. At sigma=t K^(1/3), the weight on the
uncovered transition strip can be exp(Ct K^b); the algebraic remainder
in (6) then ceases to be negligible. No conclusion at that scale is
obtained by sending eta to zero after K has been chosen.

## 5. The full real-phase matrix, not just its trace

For a complex number w, the real matrix from (Re w,Im w) has trace
|w|^2 and chi=w^2, where chi(M)=M_11-M_22+2iM_12. Let

    J_(K,j)(sigma,a)=integral_(-pi/2)^(pi/2)
       exp(2sigma a.Y_(K,j))(a.n)cos(theta)^2rho_(K,j)dtheta.

The preceding estimates give

    tr Pi_j=4J_(K,j)+o(sigma^(-4)),                         (14)

uniformly on intervals whose lower endpoint tends to infinity.
For chi they reduce the problem to the geometric-optics oscillation

    -4 integral_illuminated
       exp(2sigma a.Y_K)(a.n)cos(theta)^2rho
       exp(2iK d.Y_K)dtheta.                              (15)

On either endpoint chart set u=sigma v. After multiplication by sigma^4
the nonoscillatory amplitude in (15) and its u derivative are bounded by
C_Z(1+u)^m exp(-cu) for a fixed integer m. Insert a fixed smooth angular
cutoff that is one on a smaller endpoint chart; its derivatives in u
have the same uniform integrable bound. The oscillatory phase derivative
has modulus

    (2K/sigma)rho|sin(theta)| >= c K/sigma.

Its second u derivative is O(K/sigma^2). Integration by parts therefore
bounds the scaled endpoint integrals by C_Z sigma/K. The endpoint u=0
boundary term is zero because cos(theta)^2 vanishes there. The cutoff
eliminates the other boundary term. The remaining illuminated part has
the exponentially small bound from Section3. Hence

    chi(Pi_j)=o(sigma^(-4)).                               (16)

This estimate is uniform under every allowed physical phase translation.
It uses its exact multiplier exp(2ik d.v_K), of modulus one, rather than
setting it to one. The proof does not apply at sigma comparable to K;
the W6 phase-anisotropy mechanism is not contradicted.

## 6. Endpoint limits and a strict matrix margin

At the upper endpoint put theta=pi/2-u/sigma. Equations (3)-(4) give

    sigma d.Y_K=-r_j u+o(1), e.Y_K=r_j+o(1),
    sigma(a.n)=z-u+o(1), sigma^2 cos(theta)^2=u^2+o(1),
    rho=r_j+o(1).

Thus the upper contribution to sigma^4 J_(K,j) tends to

    r_j exp(2r_j z)integral_0^infinity
                    (z-u)u^2 exp(-2r_j u)du
       =exp(2r_j z)[z/(4r_j^2)-3/(8r_j^3)].               (17)

At the lower endpoint z is replaced by -z. Their sum is F_(r_j)(z).
The bound C_Z(1+u)^m exp(-cu) in Section5 justifies convergence and its
uniformity for |z|<=Z. The omitted illuminated compact part is bounded
by C_Z sigma^4 exp(-c sigma). Combining (14),(16),(17) and the eigenvalue
identity (tr M +/- |chi M|)/2 proves (1).

For w=rz, direct differentiation gives

    partial_r F_r(z)
     =r^(-4)[(9/4+w^2)cosh(2w)-(5/2)w sinh(2w)]
     >=r^(-4)cosh(2w)[w^2-(5/2)|w|+9/4]
     >=(11/16)r^(-4).

The last quadratic has minimum 11/16. Hence

    F_(1+epsilon)(z)-F_1(z)
       >=(11/16)epsilon/(1+epsilon)^4=c_epsilon.           (18)

The estimates above have a uniform error bounded by a quantity tending
to zero as first the lower weight cutoff S_* tends to infinity and then
K tends to infinity; the source errors are O(K^(-3eta)log K) or smaller.
Choose S_*>=2Z+1 so the geometric and compact-arc errors are less than
c_epsilon/4 for each body, then choose K_* so all remaining errors have
the same bound. The limiting difference is at least 2c_epsilon I_2 by
(18), and its total matrix error is at most c_epsilon. This proves (2).

## What remains unpaid

The theorem tests the full actual source in the old dangerous forward
cone on a growing interval; it is not a substitute for an all-direction,
all-weight pressure theorem. It does not prove positivity at sigma=tK^(1/3),
at intervening directions not in the stated cone, or up to the already
accepted tail sigma>=AK (fact_id 51d952a7eaff5c6e).

The companion W10 two-path note isolates a sufficient normalized complex
source estimate for an improved K^(1/3) cap tail, without differentiated
remainders or relative errors after cancellation. Even if that input is
proved, the complete signed-pressure bridge at the intervening Airy scale
remains a separate obligation. The present band approaches that scale
from below with a fixed power loss; it does not overlap a fixed positive
multiple of K^(1/3).

W9's exact joint balance theorem is now fact_id 459d8bd60c5aab79. Its
geometry rates satisfy the explicit hypotheses here, so it supplies the
balanced-family corollary. No root is varied or differentiated in this
proof. The new growing-band conclusion still needs its own native gate
before it can be used downstream as a fact.
