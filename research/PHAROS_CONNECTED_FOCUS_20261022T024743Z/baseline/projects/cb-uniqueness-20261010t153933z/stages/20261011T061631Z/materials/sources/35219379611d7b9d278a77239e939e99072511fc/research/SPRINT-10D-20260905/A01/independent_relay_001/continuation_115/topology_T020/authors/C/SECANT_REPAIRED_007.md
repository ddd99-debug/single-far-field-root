# Complete mathematical repair of the same-wall secant calculation

AUTHOR_RESEARCH; C115 author C; unchanged anchor, role and deadlines.
This is a NEW complete derivation. Files005/006, DERIVATION.md and RESULT.md
are preserved unchanged and their affected claims are not adopted literally.
Lead004 found the error: the printed eps/(eps+q) is 1-t, whereas the raw
residual multiplier is beta=(1-t)/eps=1/(eps+q). No acceptance is inherited.

## 1. Objects, physical source and exact normalization

Let 0<t0<1/4, eps=1-t0, a_path=1/eps, U=u'(t0), C=chi'(t0) at the SAME
actual old C111 state. Here tau_old=4t0<1 is the frozen old coverage. Do not
assume U or C nonzero. The old complete real geometry tangent is v_xi. Define

 w_-(z)=t0+(a_path-i t0 C)z,
 w_+(z)=t0+(a_path+i t0 C)z,
 D=sqrt(a_path^2+t0^2 C^2), q(z)=|w_-(z)| for real z>=0,
 t(z)=q/(eps+q), beta(z)=1/(eps+q),
 u(z)=u_star+Uz, phi(z)=-arg w_-(z), chi=chi_star+phi. (R1)

The geometry is exactly xi(z)=xi_star+z v_xi, when lawful, with the full
common meridian, both means, Q and fixed gauge. The path parameter z is NOT
the true material barycenter b_ctr. The physical input is precisely

 I(z)=(1-t)exp(i chi)(m+(u+iv)h)+t p, v=1/10, c=0,  (R2)

where m=-i H0(a_seed)j0 and h=-i H3(a_seed)j3 P3 are the actual old entire
templates and p=exp(i x3). Only the scattered response is outgoing. Every
own-exterior solve and current outer evaluation is kept; no field in a solid
or arbitrary complex source is introduced.

Set the two FIXED entire functions

 J0=[eps(m+zeta_star h)+t0 exp(-i chi_star)p]/zeta_star,
 J1=[eps U h+(a_path-i t0 C)exp(-i chi_star)p]/zeta_star.

The raw fixed-denominator residual and whole normalized field satisfy

 R(z)=beta M_xi(z)[J0+z J1],
 exp(-i chi)U_A[I(z)]=zeta_star beta U_A[J0+z J1].    (R3)

Proof: 1-t=eps beta and t exp(-i phi)=beta w_-. Hence
exp(-i chi)I/zeta_star=beta(J0+zJ1). Apply the SAME complex-linear physical
inner response and current whole trace. In particular beta(0)=1. The old
beta_old right-hand side was eps times R, not R. No t-dependent diagnostic
rescaling is made in R3.

## 2. Real path, finite phase and graph-jet calibration

Since Re w_-=t0+a_path z>0, the real phase is single-valued and

 q'=(a_path t0+D^2 z)/q>0,
 t'=eps q'/(eps+q)^2>0,
 phi'=t0^2 C/q^2,
 |phi(z)|<=arctan(t0 eps |C|).                       (R4)

At zero, t'=1, phi'=C, u'=U and beta'=-1/eps. The complete second jets are

 q''(0)=t0 C^2,
 t''(0)=eps t0 C^2-2/eps,
 phi''(0)=-2C/(eps t0), u''(0)=0,
 beta''(0)=2/eps^2-t0 C^2.                          (R5)

They follow by twice differentiating q^2=t0^2+2a_path t0 z+D^2 z^2, then
the rational formulas R1. C=0 gives phi identically0 and causes no singular
phase jet. A large formal phase acceleration is not a finite phase-cost
lower bound, because the exact phase in R4 is bounded.

Let Z(z)=M_xi(z)J0 and L(z)=M_xi(z)J1. At the anchor Z(0)=0 and
Z'(0)+L(0)=0 from the actual full first graph derivative. Under the precise
OLD K,G hypotheses of C114 packet002, K D_xi R_star=0 and
K D_lambda R_star=-t0 G, whence K L(0)=0. Therefore on frozen walls
R_frozen=beta z L(0) and K R_frozen=0. This does not make the raw trace zero.

On current walls, the EXACT finite identity on a paid common C2 domain is

 R(z)=beta z^2 integral_0^1[(1-r)Z''(rz)+L'(rz)]dr.   (R6)

Its quadratic coefficient is Z''(0)/2+L'(0), with factor beta(0)=1. The
entire changed old-source and second-source geometry responses remain.
For additional independent calibration let lambda_old'' be the old t-graph
acceleration, and use the fixed K, not its derivative. Applying the old
chain rule and R5 gives

 K[Z''(0)/2+L'(0)]
  =(t0/2)G[lambda_old''+t''(0)lambda_old'
                                  -phi''(0)e_chi]. (R7)

Indeed the secant has the same full first jet (v,1), but second state jet
(0_xi,0_u,phi'') and external t second jet t''. Since R_tt=0,
Rsec''=2Q2+J_star(0,0,phi'')+R_t t'', and
KQ2=(t0/2)G lambda_old'', K R_t=t0 G lambda_old'. This proves R7 with no
complex-linearity assumption on K. It is OLD calibration, not a useful
finite estimate for R6.

## 3. Real physical source bounds, repaired coefficients

Direct differentiation shows

 0<beta<=1,
 (beta z)'=[eps+(t0^2+a_path t0 z)/q]/(eps+q)^2>0,
 0<=beta z<1/D.                                    (R8)

The second inequality beta<=1 uses eps+q>=eps+t0=1. The limit in R8 is
1/D, not eps/D. All these statements concern the corrected beta.

For the actual source templates define A0=|H0(a_seed)|, A3=|H3(a_seed)|.
For a complex spatial ball B_R^C and the maximum norm over individual fixed
Cartesian derivatives through order k, the entire solid-wave formula is

 j_l(r)P_l(x3/r)=(4pi i^l)^-1 int_S2 exp(i x.omega)P_l(omega3)dOmega.

It follows first from the exact plane expansion on real x and then from
entire continuation. Since |P_l|<=1 on the real sphere and every derivative
introduces factors of omega of modulus<=1, the respective template norms
are at most A0 exp(R), A3 exp(R), exp(R). No mode of the plane or scattered
field has been truncated. A sum norm adds its stated multi-index count.

Consequently for ALL real z>=0,

 ||I(z)||_(C^k(B_R^C))
 <=exp(R)[eps A0+(eps|zeta_star|+eps|U|/D)A3+1].     (R9)

The old coefficient eps^2|U|/D was wrong. With
Bm=|t-t0|+2(1-t)|sin(phi/2)|, the exact finite variation upper test is

 ||I(z)-I(0)||<=exp(R)[Bm(A0+|zeta_star|A3)
                         +eps beta z |U|A3+|t-t0|]. (R10)

This follows by comparing the monopole coefficients (1-t)exp(i phi) and eps,
then retaining the additional eps beta z U coefficient of h. It is not
claimed small until evaluated against an actual source compact. Source
coordinate clearances |Uz|<d_u and |phi|<d_chi remain separate conditions.

The physical real source rate is also explicit. q'<=D, t'<=eps D,
|beta'|<=D, |phi'|<=|C|, and 0<(beta z)'<=beta<=1. For
A=beta exp(i phi), B=beta z exp(i phi), this gives
|A'|<=D+|C| and |B'|<=1+|C|/D. Since
I=eps exp(i chi_star)[A(m+zeta_star h)+B U h]+t p,

 ||I'(z)||<=exp(R){eps(D+|C|)(A0+|zeta_star|A3)
                 +eps|U|(1+|C|/D)A3+eps D}.         (R11)

The old rate bounds used beta'=-t', which was false: the correct relation
is t'=-eps beta'. R11 makes that cost explicit.

## 4. Complete complex source tube and C=0 exception

Suppose C!=0. The zeros -t0/(a_path+/-i t0 C) of w_+/w_- are distinct
and simple, a distance t0/D from the nonnegative real axis. Fix 0<theta<1
and rho=theta t0/D. On the simply connected tube dist(z,[0,Zend])<rho,
choose q=sqrt(w_+ w_-) with q(0)=t0. For a real r>=0 within rho of z,
the relative perturbation of each w factor has modulus<theta. Thus

 Re q(z)>=c_theta q(r)>0,
 c_theta=(1-theta)sqrt(1-theta^2),
 |exp(+/-i phi)|<=c_phi=sqrt((1+theta)/(1-theta)),
 |t|<=c_t=1/sqrt(1-theta^2).                         (R12)

This uses the argument bound arcsin(theta) on each factor and the branch
continuous from positive real q. It proves eps+q!=0. The CORRECT beta bounds
are

 |beta|<=B_beta=1/(eps+c_theta t0),
 |beta z|<=B_z=max(rho/eps,1/(c_theta D)).            (R13)

For the second, q(r)>=D r and |z|<=r+rho give
(r+rho)/(eps+c_theta D r); its maximum on r>=0 is the maximum of its
endpoint values. In particular |beta|<=1 on the COMPLEX tube is not asserted.

The complete complex physical source is therefore bounded by

 ||I(z)||_(C^k(B_R^C))
 <=exp(R){eps c_phi B_beta(A0+|zeta_star|A3)
                          +eps c_phi|U|B_z A3+c_t}. (R14)

This is a real finite-source path with an explicitly bounded holomorphic
continuation, not independent complex physical control. It pays only the
source input of C095 an:source; its rotated-geometry inverse premises remain.

If C=0, take q=t0+a_path z, phi=0. Then
beta=1/(1+a_path z), t=(t0+a_path z)/(1+a_path z).
The radicand zero -t0/a_path is REMOVABLE; the remaining possible pole is
-eps. On an open tube of radius 0<rho<=eps/2 about [0,Zend],

 |beta|<=2, |beta z|<=eps, |t|<=1+2eps,
 ||I(z)||<=exp(R)[2eps A0
              +(2eps|zeta_star|+eps^2|U|)A3+1+2eps]. (R15)

The beta-z bound follows by maximizing (r+rho)/(1+a_path r-a_path rho),
whose endpoint values are <=eps and eps. This proof includes U=0.

For C!=0, each radicand zero is simple. The high-degree physical source
component is exactly t(z)p_(>=4), so no m/h/degree1,2 controls can remove
the branch of t there. This does not assert that every particular resulting
wall residual has a nonremovable singularity. For C=0 there is no such branch.

## 5. Current walls, analytic output, geometry and actual coverage

Z(z) and L(z) in R6 are responses to the FIXED J0,J1. Their complex geometry
parameter domain can be wider than the physical coordinate source tube R12;
they need not inherit its phase-coordinate singularities. But every such
domain must be derived from the actual rotated embeddings, CFIE/variational
inverse, complete transfer and nonvanishing complex outer-evaluation kernels,
with both poles and the paid angular width. Merely defining these maps does
not give a same-Banach C2 estimate.

If such a complex GEOMETRY tube of radius rho_g about [0,Zend] supplies
full A_H^(1/4) bounds M0,M1 for Z,L, Cauchy at a strictly smaller common
radius yields the corrected real estimate

 ||R(z)||<=beta z^2(M0/rho_g^2+M1/rho_g),
 |G^-1 K R(z)|/t0<=beta z^2 ||G^-1 K||/t0
                                      *(M0/rho_g^2+M1/rho_g). (R16)

Here beta is R1, so old R16-type bounds using beta_old undercounted by eps.
Signed K bounds on the whole integrand in R6 may improve this triangle bound;
none has been silently supplied. M0,M1/rho_g are NOT established by R9/R14.

The t,u,phi path is unchanged by the repair. Therefore the exact crossing
of t=tau_old=4t0 remains q_old=4t0 eps/(1-4t0),

 Z_old=(q_old^2-t0^2)/
              [sqrt(D^2 q_old^2-t0^4 C^2)+a_path t0],
 3t0/[D(1-4t0)]<=Z_old<=3t0 eps/(1-4t0).            (R17)

This follows by solving the quadratic for q and using
t0+a_path z<=q(z)<=t0+D z. A new proposed endpoint must satisfy Zend>Z_old.
The frozen tau is not replaced by another old subinterval.

Let r_rot be a genuinely PAID old-anchor radius in the strong meridian/Q
norm such that its entire complex ball preserves the chosen rotation width,
forward inverse, pole/log/M/J branches and outer-evaluation domain. Set
V=||v_xi|| in that same norm, and let r_xi be the correction radius. An actual
old-ball reuse sufficient comparison is

       (Z_old+rho_g)V+r_xi < r_rot.                  (OPEN-R)

If V>0 this permits Zend=Z_old+Delta Z for any positive Delta Z below the
slack divided by V. If V=0 it is just r_xi<r_rot. The read sources do not
establish this comparison for the unchanged anchor. This is the FIRST
unpaid quantitative inequality for this route; no arbitrary new inverse or
numerical old radius is introduced. It is sufficient for this forward-domain
route, not a necessary condition for every possible physical continuation.

Even after OPEN-R, a full zero-control solve still needs all high/low/core
and tail returns, both means/Q and actual normal/area response, an affordable
strong residual R6, current flux, true center and nonlinear budget. The old
delta^-15 reconstruction and delta^-40 remainder scope cannot be moved to
that joint real solve without its actual hypotheses. The retained width
must satisfy Hstart-8 sum delta_n-sup log(1/Q)>0. Gap loses the total actual
wall displacement; reach/embedding needs the separate C2/ambient-map bound.
Source input bounds R10/R14 and source coordinate margins are checked on the
SAME tube, with no reset of old reserves.

## 6. Physical input restoration, constant flux and center

The C114 input identification at this actual t uses beta_true=R1:
normal and u corrections divide by beta_true; phase correction multiplies by
t0/t; c corrections remain real and obey the joint lower equation c/t=0.
Using beta_old would overstate that input scaling by 1/eps, whereas using
beta_old on the raw residual would understate it by eps. These errors cannot
be licensed to cancel unless the ENTIRE system is converted consistently;
the original drafts did not do so. No off-zero output frame is frozen.

File004 M1 remains the correct raw finite correction identity because it was
derived directly from R, with beta=(1-t)/(1-t0), and did not use beta_old.
Its physical source input must be evaluated with R2. Normal reconstruction
still retains R_x r_chart before the complete Hessian or M1 remainder.

Write Fphys=exp(-i chi)Tr_B U_A[I]=zeta_star R and
btilde=exp(-i chi)partial_nuB U_A[I]. Shell Green identity is exactly
int_B Im(conj(Fphys)btilde)dS=0, with CURRENT area and material normal.
For raw R=(zeta/zeta_star)k+E, real k, the actual reserve
Omega=int_B Im(conj(zeta)btilde)dS gives

 |k|<=||btilde||_L1 |zeta_star| ||E||_C0/|Omega|.     (R18)

If instead the numerator Z+zL is temporarily used, its omitted line is
zeta/(zeta_star beta), not zeta/zeta_star. In R3 both the physical trace and
normal contain zeta_star beta; the actual flux is not protected by dividing
that scalar away. The C112 integrated flux-rate formula must still be paid
using actual W, normals and area. R11 only bounds W's incident component;
the inner shape datum and whole outgoing response remain.

Finally recover b_ctr from the actual inner volume moment, translate BOTH
walls/source/field by -b_ctr e3, and multiply by exp(-i b_ctr) once. This
preserves p exactly. No source-center control is added. The C110 quotient,
normal/area and tangential acceleration formulas remain unchanged. On a
complex centered spatial compact enlarge its radius and bound that phase
using the actual center map; the uncentered source estimates alone do not
pay that complex displacement.

## 7. Endpoint, scope and reproducibility

As real z tends to infinity, beta z ->1/D and
(1-t)u ->eps U/D. The exact auxiliary h coefficient tends to
exp(i(chi_star+arg(a_path+i t0 C))) eps U/D.
If U!=0 it persists, so THIS source path does not approach p. If U=0 its
auxiliary input vanishes and I tends to p; legal geometry and R=0 remain
unproved. The physical entire input can stay bounded while u leaves its
allowed chart. Neither source-coordinate divergence nor this endpoint
qualification is a theorem excluding a finite step or another path.

R1-R18 and OPEN-R replace every beta-dependent claim in C005/C006 and their
summary. All old drafts remain rejected as literal complete secant statements.
The repaired source bound is an author result, not a verified carrying full
correction. New states/ranges remain zero. Reproduce by direct substitution
into the full physical incident before applying M, then check scalar bounds
and the exact whole response integrals. No executable mathematical script,
PASS output, model test, verifier or independent review was used here.
