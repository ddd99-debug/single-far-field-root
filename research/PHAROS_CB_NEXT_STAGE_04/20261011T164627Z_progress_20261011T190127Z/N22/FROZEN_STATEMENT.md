# Actual-source cap cancellation and the complete bottom/rim obstruction

Fix arbitrary k>0 and d in the unit sphere S^2 before choosing obstacles.
Let D_- and D_+ be nonempty bounded open subsets of R^3 with complete,
one-sided embedded C-infinity boundaries Gamma_- and Gamma_+. Each
material is path connected, its entire boundary is connected, and its
own exterior G_±=R^3 minus closure(D_±) is connected. Assume
closure(D_-) is compactly contained in D_+. For the sole unit incident
plane p(X)=exp(ik d.X), let U_±=p+s_± solve
(Delta+k^2)U_±=0 in G_± and U_±=0 on Gamma_±, with s_± outgoing.
Assume their complete complex far fields agree for every theta in S^2,
in the normalization

    s_±(R theta)=exp(ikR)F_far,±(theta)/(4pi R)+O(R^-2).

Use the common actual field U=U_- furnished by fact ccec61f8b1a236b2:
U=U_+ in G_+, U=0 on both complete walls, and U=p+s with s outgoing.
Write L=Delta+k^2, q=partial_nu- U on Gamma_-, and
r=partial_nu+ U on Gamma_+, where each nu_± points out of its material.
All statements below concern these unchanged complete physical q,r.

Write X=y+t d with y in d-perp, identified isometrically with R^2, and
let h_±=max{d.X:X in closure(D_±)}. One has h_-<h_+, and regular values
of the restriction of t to Gamma_+ exist in (h_-,h_+). Fix ANY such
regular value t0. Define

    z=t-t0, delta=t0-h_->0, c=exp(ik t0),
    K=D_+ intersect {z>0}, Sigma=Gamma_+ intersect {z>0},
    E={y:y+t0 d is in D_+}, C=partial E,
    f(y)=U(y+t0 d), g(y)=partial_t U(y+t0 d), u=1_E f.

The set E is nonempty with compact smooth boundary C, and K is the
complete cap with its piecewise smooth boundary. All components of
K, Sigma, E and C are retained. On C put
nu_y=nu_+-(nu_+.d)d and n=nu_y/|nu_y|, the planar outward normal.
The regular-value condition ensures nu_y!=0 there. Surface measure is
dS, planar Lebesgue measure is dy, and rim arclength is ds. For a planar
integrable function or finite measure a use
hat a(xi)=integral exp(-i xi.y)a(dy), with inverse factor (2pi)^-2.
Let S^1 be the unit circle in d-perp with its usual arclength measure de.
For tau>k, e in S^1, put alpha=sqrt(tau^2-k^2) and

    A_±(tau,e)=integral_Sigma exp(-i tau e.y ± alpha z) r dS,
    S(tau,e)=(A_+(tau,e)-A_-(tau,e))/(2alpha).

Let Phi_k(X)=exp(ik|X|)/(4pi|X|), normalized by L Phi_k=-delta_0.
For a surface Sigma or curve C, delta_Sigma or delta_C denotes its
induced measure as a distribution. In expressions involving z,
delta_0(z) is the one-dimensional Dirac mass and delta'_0(z) its
distributional derivative. Let W=1_K U, extended by zero to R^3.

Then the following four linked conclusions hold.

1. Complete cap distribution and cancellation of the actual sources.

The complete source formula, with no inverse of a boundary layer
operator, is

    U(X)=p(X)-integral_Gamma- Phi_k(X-Y)q(Y)dS_Y,   X in G_-,
    r(X)=partial_nu+ p(X)
              -integral_Gamma- partial_nu+(X)Phi_k(X-Y)q(Y)dS_Y,
                                                        X in Gamma_+.

The planar trace f is analytic on the whole real plane, has
f(y)=c+O(|y|^-1) at infinity, and vanishes on C. The compact zero
extension u is nonzero and belongs to H^1(R^2). In distributions,

    L W=-r delta_Sigma+(1_E g)delta_0(z)+u delta'_0(z),
    A_±(tau,e)=hat(1_E g)(tau e) ∓ alpha hat u(tau e),
    S(tau,e)=-hat u(tau e).

There is no additional codimension-two rim mass in L W; both bottom
terms displayed here are present. These formulas also hold on each
complete cap component with all of its own bottom pieces.

More explicitly, for
v(X)=exp(-i tau e.y)sinh(alpha z)/alpha and any smooth homogeneous
Helmholtz field w near the entire closed cap,

    integral_Sigma v partial_nu+ w
       =integral_Sigma w partial_nu+ v
                          -integral_E w(y+t0 d)exp(-i tau e.y)dy.

Applying this to p and to each separated kernel Phi_k(X-Y), for every
Y in Gamma_-, makes the difference of their outer value terms exactly

    integral_Sigma [p(X)-integral_Gamma- Phi_k(X-Y)q(Y)dS_Y]
                    partial_nu+ v(X)dS_X
       =integral_Sigma U partial_nu+ v=0.

This is cancellation of the entire outer trace, before asymptotics.
It retains every phase of q and r and the coefficient-one plane.
The three-dimensional Fourier transform of L W at a complex frequency
zeta is (k^2-zeta.zeta)hat W(zeta), where the dot product is bilinear.
At zeta=(tau e,i alpha), the growing test lies on zeta.zeta=k^2,
so that transform vanishes exactly.

2. The actual bottom/rim source hierarchy and its quantitative bound.

Define b=partial_n f on C and the full remainder

    R0(xi)=hat(1_E partial_t^2 U|t=t0)(xi)
                       +integral_C b(y)exp(-i xi.y)ds.

Their exact physical source contents and their distributional identity are

    b=r|nu_y|
       =-integral_Gamma- partial_n(y)Phi_k(y+t0 d-Y)q(Y)dS_Y,
    partial_t^2 U(y+t0 d)
       =-k^2 c-integral_Gamma- partial_t^2 Phi_k(y+t0 d-Y)q(Y)dS_Y,
    (Delta_y+k^2)u=-1_E partial_t^2 U|t=t0-b delta_C,
    S(tau,e)=-R0(tau e)/(tau^2-k^2).

Put Q1=integral_Gamma- |q|dS, A_E=area(E), L_C=length(C), and

    C1=(k/delta+1/delta^2)/(4pi),
    C2=(k^2/delta+2k/delta^2+2/delta^3)/(4pi).

Uniformly for every tau>k and e in S^1,

    |S(tau,e)|
       <=[A_E(k^2+C2 Q1)+L_C C1 Q1]/(tau^2-k^2).

In addition A_±(tau,e)=O(tau^-1) as tau tends to infinity, uniformly
in e, with constants depending on this fixed physical pair and slice.

For every integer j>=0 and xi in R^2 define

    w_j(y)=partial_t^(2j)U(y+t0 d)
           =(ik)^(2j)c
                -integral_Gamma- partial_t^(2j)Phi_k(y+t0 d-Y)q(Y)dS_Y,
    F_j(xi)=integral_E w_j(y)exp(-i xi.y)dy,
    B_j(xi)=integral_C [partial_n w_j+i(xi.n)w_j]exp(-i xi.y)ds.

For every integer N>=1 there is the finite exact identity

    hat u(tau e)
       =sum_(j=0)^(N-1)alpha^(-2j-2)B_j(tau e)
                                      +alpha^(-2N)F_N(tau e).

Here B_0 is the full b-rim transform. All higher rim values, including
the i(xi.n)w_j terms and the plane in them, remain. No convergence of
an infinite series in N or derivative bound uniform in N is asserted.

3. Source-gap damping before restriction, non-exponential angular-mean
spectrum after restriction, and the exact Sobolev rim threshold.

For eta in R^2 off |eta|=k let beta(eta)=sqrt(k^2-|eta|^2), positive real
inside the disk and positive imaginary outside it, and set

    a_sc(eta)=-i/(2beta(eta))
         integral_Gamma- q(Y)
           exp[-i eta.Y_y+i beta(eta)(t0-Y_t)]dS_Y,

where Y_y=Y-(d.Y)d and Y_t=d.Y. This is an L1 spectral density, with
its grazing-circle values immaterial to the integral. In tempered
distributions and by ordinary absolutely convergent convolution,

    hat f=(2pi)^2 c delta_0+a_sc,
    hat u(xi)=c hat(1_E)(xi)
                 +(2pi)^-2 integral_R2 hat(1_E)(xi-eta)a_sc(eta)deta.

For |eta|>k put a_eta=sqrt(|eta|^2-k^2). The genuine source-gap estimate is

    |a_sc(eta)|<=Q1 exp(-delta a_eta)/(2a_eta).

The propagating disk, locally integrable grazing singularity, evanescent
spectrum and plane mass are all retained. This estimate is on the uncut
scattered spectrum; it does not pass through the actual multiplication
by 1_E as the same exponential bound.

Precisely, put M(tau)=(integral_S1 |S(tau,e)|^2 de)^(1/2). For every
epsilon>0,

    integral_k^infinity exp(2epsilon tau)M(tau)^2 tau dtau=infinity,
    limsup_(tau->infinity) tau^-1 log M(tau)=0,

with log 0=-infinity. This is an angular-mean statement; it supplies
no pointwise lower bound for each e and no polynomial asymptotic
equivalence.

In planar normal coordinates y=s+v n(s), s in C, let m be the least
integer j>=1 such that partial_v^j f(s+v n(s))|v=0 is not identically
zero on the whole C. Such an integer exists and is finite. For each
real a>=0 define H^a(R^2) by the Fourier condition
integral_R2 (1+|xi|^2)^a |hat u(xi)|^2 dxi<infinity. Then

    u belongs to H^a(R^2) if and only if a<m+1/2.

Equivalently integral_k^infinity (1+tau^2)^a M(tau)^2 tau dtau is
finite exactly when a<m+1/2. The endpoint a=m+1/2 fails. No m=1
assumption or nonzero-r assumption on the whole rim is imposed; all
higher rim multiplicities and critical conormal zeros remain.

4. Exact scope of the method obstruction.

For rho=alpha/tau, phi=rho z-i e.y and
P_T=I-nu_+ tensor nu_+ on Sigma, the surface gradient satisfies

    |grad_Sigma phi|^2
       =rho^2[1-(nu_+.d)^2]+[1-(nu_+.e)^2]>=rho^2>0,

where the norm is Hermitian. With
V=conjugate(grad_Sigma phi)/|grad_Sigma phi|^2 and mu the outward
conormal of closure(Sigma) on its complete rim, each smooth amplitude
a on closure(Sigma) satisfies

    integral_Sigma a exp(tau phi)dS
       =tau^-1 integral_C a(V.mu)exp(-i tau e.y)ds
          -tau^-1 integral_Sigma div_Sigma(aV)exp(tau phi)dS.

For tau>=sqrt(2)k, any fixed finite number N of iterations leaves
the full finite rim sum and a surface remainder bounded by
C_N tau^-N exp(alpha H), where H=h_+-t0 and C_N may depend on
the fixed amplitude, wall and N, but is uniform in e and tau.
This is an upper estimate and does not provide a nonzero leading
complex coefficient or a lower bound from a positive support height.

The elementary identity

    integral_R exp(-tau x^2/2-i tau x)dx
                       =sqrt(2pi/tau)exp(-tau/2),  tau>0,

is only a calculus check that a real nondegenerate height maximum need
not control a complex oscillatory lower bound. It is not a scattering
field or an obstacle construction.

The first surviving original-source pairing is exactly R0, with the
complete physical representations in part 2, followed by its finite
rim-jet successors B_j,F_N. The O(tau^-2) sine-moment estimate is an
UPPER bound. The zero angular-mean exponential rate and the threshold
m+1/2 provide no contradictory physical sign. This proposition supplies
no incompatible lower bound, constructs no matching pair, excludes no
fixed original pair, and proves no general N, X, CB or SC uniqueness
theorem. It screens out the inference that uncut source-gap decay
survives sharp restriction, and the height-alone lower-bound inference.
It does not rule out a different physical estimate exploiting additional
properties of the same actual sources.

The sole established predecessor is ccec61f8b1a236b2. All cap/source,
Fourier, critical-value and regularity calculations are contained in the
proof. Historical references to other author notes or facts in the
preserved proof are comparisons of scope and are not dependencies.

