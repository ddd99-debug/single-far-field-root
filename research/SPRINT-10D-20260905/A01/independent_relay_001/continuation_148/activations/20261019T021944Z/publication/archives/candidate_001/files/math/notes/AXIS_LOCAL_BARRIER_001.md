# Axis local composite barrier, including real transverse sources

Evidence: AUTHOR_RESEARCH. This is a scoped geometric proposition, not physical uniqueness, not a new middle arrival, and not a global obstruction to finite Z excursions. No native acceptance is claimed.

## Statement and hypotheses

Keep the original direction t. Assume it is a coordinate direction, t2*t3=0. The orthonormal computational coordinates (x,v,w)=(y1,t2*y2+t3*y3,-t3*y2+t2*y3) give exactly

P=f(x)+f(v)+f(w)-1, f(z)=z^4+z^2.

Put a^2=(sqrt(5)-1)/2, c=2^(-1/4), L=a, |ell0|<a,
psi0=a^2/(a^2-ell0^2), psi(w)=psi0*(1-w^2/a^2),
W=psi(w)*(-f'(v),f'(x),0), Z=(1+x)*(-f'(w),0,f'(x)).
These are the exact original fields; no new direction or leaf weight is selected. Write F=FZ_zeta o FW_tau on the local continuation from real sources. All squares are bilinear. Let s0=s_a(1), h=s0/psi0, where

s_a(E)=(1/2)*integral_0^1 [(1-z^2)^2+4E(1+z^4)]^(-1/2) dz.

There are explicitly specified positive constants eta,cstar below such that, for EVERY complex zeta with 0<|zeta|<=eta, there are distinct actual real sources on Gamma whose F images have a null nonzero chord at a real imaginary-time height

H(zeta) <= h-cstar*|zeta|^2/(64*psi0) < h.

Their common real W phase can be adjusted to any nearby Re tau. Thus a compatible all-source nonvanishing branch cannot cross from below the continuous local zero graphs to Im tau>=h while staying in the specified local product neighborhood. This is not an assertion about general non-axis t, about the first event of the entire wall, or about paths leaving that neighborhood.

## 1. Actual trajectories and energy derivative

For E near 1 define a_E>0 by f(a_E)=E. The imaginary V trajectory from (a_E,0,0) has the form (x,iu,0), with
x'=2u-4u^3, u'=4x^3+2x, f(x)+u^4-u^2=E.
For E=1 and 0<=u<=c, x=sqrt((sqrt(5+4u^2-4u^4)-1)/2)>0. It stays below 1. At u=c, x=c. The swapped initial pair (0,+/-a_E,0) has images +/-(-iu,x,0).

Let Q(E,s)=x(E,s)^2-u(E,s)^2. At its first zero x=u=(E/2)^(1/4), Q_s=-8E. To derive the displayed time integral, set z=u/x. Then
z'=2*sqrt((1-z^2)^2+4E(1+z^4)); the first contact is z=1.
Differentiation under this positive finite integral gives

s_a'(1)=-integral_0^1 (1+z^4)/[(1-z^2)^2+4(1+z^4)]^(3/2) dz <0,
Q_E(1,s0)=8*s_a'(1).

For a real transverse source coordinate m, E(m)=1-m^2-m^4 and the effective V time at the fixed W time ih is s0*(1-m^2/a^2). Therefore

Q(E(m),s0*(1-m^2/a^2))=k0*m^2+O(m^4),
k0=8*(s0/a^2-s_a'(1))>0.

The term s0/a^2 is the transverse time shear from the original W. It must not be omitted. At either central pair q_tau=32i*psi0 and q_Imtau=-32*psi0.

## 2. Three DIFFERENT real source families

All coordinates in this paragraph are (x,v,w). Set a(m)=a_{E(m)}.

X(m): X_+(m)=(a(m),0,m), X_-(m)=(-a(m),0,-m). This is an antipodal pair on opposite leaves.

T(0): T_+=(0,a,0), T_-=(0,-a,0). This is the fixed second central pair.

T_same(m): T_+(m)=(0,a(m),m), T_-(m)=(0,-a(m),m). This pair lies on the SAME leaf and is not antipodal for m!=0.

Their images at (tau,zeta)=(ih,0) have xy components governed by Q above. Consequently q_X=4(Q+m^2), q_Tsame=4Q. Their Hessians are respectively 8(k0+1) and 8k0, both positive and different. In physical coordinates for the original beta=0,t=e3 choice, w=-y2: the user family +/-(x(s),s,0) is X(m) with m=-s, so its mixed derivative has the opposite sign.

## 3. Exact Z jets

At a central point Y=(x,v,0), write p=f'(x). For the antipodal central pair, Delta=2Y, Delta_zeta=(0,0,2p). Direct differentiation of Z gives

q_zeta=0,
(1/2)q_zetazeta=4[p^2-2(1+x^2)xp]=8x^3p.

The last equality uses p=4x^3+2x. Thus at Y=(c,ic,0) the coefficient is K1=8(sqrt(2)+1); at Y=(-ic,c,0) it is -K2=-8(sqrt(2)-1).

For X(m), the two W-image first m derivatives at m=0 are +e_w and -e_w. Hence Delta_m=2e_w and (Delta_zeta)_m=(-4,0,0). It follows that
q_mzeta=2 Delta_m dot Delta_zeta+2 Delta dot (Delta_zeta)_m=8p-16c=32c^3.

For T_same(m), both W-image first m derivatives equal e_w, so Delta_m=0, (Delta_zeta)_m=(-4x,0,0) and
q_mzeta=-16x^2=16c^2.

Thus, at fixed tau=ih,

q_X(m,zeta)=4(k0+1)m^2+32c^3*m*zeta+K1*zeta^2+O((|m|+|zeta|)^3),
q_T(0,zeta)=-K2*zeta^2+O(zeta^4),
q_Tsame(m,zeta)=4k0*m^2+16c^2*m*zeta-K2*zeta^2+O((|m|+|zeta|)^3).

The fourth-order assertion only applies to the fixed central pair: w reflection fixes its initial data and conjugates Z_zeta to Z_-zeta. No such evenness in zeta alone is claimed for m!=0.

These jets include the complete factor (1+x). An exact rational polynomial program checks the pure and mixed derivatives. The independent helper's frozen axis calculation agrees on the two fixed pairs; the coordinator's same-leaf note agrees on T_same. Neither external author calculation contains the opposite-leaf enhancement as an accepted theorem.

## 4. Actual real-source zero graphs and quantitative negative bound

Use normalized time sigma=psi0*tau and epsilon=sigma-i*s0. For each source family, q_epsilon=32i at (0,0,0), and both linear m,zeta derivatives vanish. Holomorphic zero graphs epsilon_j(m,zeta) exist. Their quadratic terms are i/32 times the quadratic q numerators just displayed.

For zeta=u+iv choose the real value m_X=-4c^3*u/(k0+1). Let
M=64c^6/(k0+1), A=K1, D=K2,
cstar=D*M/[2(A+D)-M]>0.
Since 0<M<A+D=16sqrt(2), the maximum on u^2+v^2=1 of
min{A(u^2-v^2)-M*u^2, -D(u^2-v^2)}
is exactly -cstar. Indeed put q=u^2; the increasing first affine function and decreasing second affine function intersect at q=(A+D)/[2(A+D)-M] in (1/2,1). The smaller function has its maximum there. This pays all complex angles, including u^2=v^2.

For clarity a different valid enhancement uses T_same: choose m_T=-2c^2*u/k0. Together with the fixed first central pair its two numerators are A(u^2-v^2) and -D(u^2-v^2)-8u^2/k0. Their maximum minimum is -c0, where c0=A/(4sqrt(2)*k0+1)>0. This is a different source family and is not used to identify the Hessian of X(m). The explicit neighborhood below is proved using X(m) and T(0).

For real m let epsilon_j=r_j+i d_j. At any nearby tau with Im tau=(s0+d_j)/psi0, replace both REAL initial sources of that family by FW_{r_j/psi0-Re tau} of those sources. Real W is a complete diffeomorphism of the compact real Gamma. The compatible flow law makes the composite images precisely the images at the holomorphic zero time. They therefore have q=0. The images remain distinct by continuity from their nonzero Hermitian separation 2sqrt(2)c. This is a zero of a genuine off-diagonal source pair, not merely a fixed-coordinate complex root.

## 5. An explicit, conservative remainder neighborhood

The following powers of two are exact real numbers, not floating-point radii. Set

R=2^(-1024), r_e=R^2/2^16, d=R^2/2^24,
eta=min{d/8, cstar*d^3/(65536*r_e)}.

We justify the holomorphic domains and the constants rather than leaving an unspecified O term. Normalize W to W0=W/psi0. On |x|,|v|,|w|<=2, a^2>1/2 gives
|W0|_infty<=324, ||DW0||_infty<=738<800,
|Z|_infty<=108, ||DZ||_infty<=186.
The central imaginary W0 trajectories up to s0 lie in the unit polydisk and s0<1/4, since the denominator in the time integral is strictly greater than 2 except at an irrelevant endpoint inequality. More explicitly (1-z^2)^2+4(1+z^4)=5-2z^2+5z^4>=24/5>4.

The analytic root a(m)=sqrt((sqrt(5-4m^2-4m^4)-1)/2) continued from a is defined for |m|<=1/16, with |a(m)-a|<=2|m|^2. This follows either by differentiating f(a(m))=1-m^2-m^4 on the positive-root disk or directly by the two displayed square roots; their arguments remain in disks disjoint from the negative real axis and zero.

For |m|<=R, initial perturbations have infinity norm at most 2R. Gronwall along the fixed straight imaginary-time segment bounds their image perturbation by 2R*exp(200)<1/4. This is a bootstrap estimate: while the trajectory remains within the radius-one buffer inside the 2-polydisk the derivative bound applies; the estimate prevents its first exit. Finite-time continuation and local complex ODE uniqueness therefore supply the entire trajectory and analytic dependence. An additional terminal normalized time |epsilon|<=R and Z time |zeta|<=R change coordinates by at most 324R and 108R respectively, with the same bootstrap. All final coordinates remain strictly below 2. This establishes q holomorphic on a neighborhood of the CLOSED three-variable polydisk of radius R with |q|<=48. This argument applies to X(m), T_same(m), and the fixed T(0). It constructs only their neighborhoods, not the whole wall.

Cauchy coefficients satisfy |q_abc|<=48R^(-a-b-c). For |epsilon|<=r_e and |m|,|zeta|<=d, put t=r_e/R<1/10. Summing the differentiated majorant gives
|q_epsilon-32i| <=(48/R)*[(1-t)^(-4)-1] <=768*r_e/R^2 <1.
Because q(0,0,0)=q_m=q_zeta=0,
|q(0,m,zeta)|<=384*d^2/R^2<r_e.
On |epsilon|=r_e the difference from 32i*epsilon is less than 2r_e. Rouché gives exactly one zero in that disk for each (m,zeta) in the d-polydisk, and the derivative estimate makes it simple. It follows by the implicit theorem and uniqueness that epsilon_j is holomorphic there and |epsilon_j|<r_e.

Applying two-variable Cauchy estimates to this zero graph, its remainder after total degree two obeys
|Rem_j(m,zeta)|<=16*r_e*(max(|m|,|zeta|)/d)^3
whenever max(|m|,|zeta|)<=d/2. The bound uses sum_{n>=3}(n+1)t^n<=16t^3 for 0<=t<=1/2.

Since |m_X|<=4|zeta|, both required graphs satisfy
|Rem_j|<=1024*r_e*|zeta|^3/d^3.
For 0<|zeta|<=eta this is at most cstar*|zeta|^2/64. The exact quadratic minimum from section 4 consequently yields

min_j Im tau_j <= h-cstar*|zeta|^2/(64*psi0).

Thus the remainder is uniform over the full complex angular circle, and a definite nonempty real neighborhood has been paid. No numerical usefulness is claimed for its very small size.

One precise local product neighborhood is |Re(psi0*tau)|<r_e, |Im(psi0*tau)-s0|<2r_e, |zeta|<eta. The graph minimum is continuous, lies between h-r_e/psi0 and h+r_e/psi0, and is at most h. Every continuous path in this neighborhood starting below both graphs and reaching Im tau>=h crosses a true source-pair zero graph. Compatible local branch matching is essential. An excursion outside this neighborhood is outside this proposition.

## Dependencies, reproducibility and scope

Only the displayed quartic, the original W,Z, elementary finite-dimensional complex ODE existence/uniqueness and Gronwall, Cauchy estimates, Rouché, and the holomorphic implicit function theorem are used. No C147 transport result or physical boundary operator theorem is consumed. The local zero-graph step can equivalently be obtained by contraction; Rouché here explicitly counts its unique root.

Reproduce the polynomial jets with results/c148/code/geometry_checks_v002.cjs and inspect its raw output. The energy integral, derivative, majorants and negative bound are analytic proof, not certified by floating point. Source hashes and exact requested scope belong to the frozen review packet.

The first unproved arrow for C148 remains construction of a finite path to a predeclared useful same-Q target with common WHOLE-wall existence and all source-pair/diagonal/normal/root margins. This proposition supplies a local obstruction, not that path. It establishes no new actual field, no S3 holomorphy, no Calderon residual propagation, no complete Cauchy germ, no new old-atlas exit, and no physical obstacle-pair exclusion.
