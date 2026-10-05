# Complete joint operator: exact identities and the unresolved U certificate

AUTHOR_RESEARCH. Same candidate U and positive old S*. This is not a
certificate of protection. It distinguishes a physical linearized row
elimination from the derivative of a state-dependent projected residual.

## 1. Physical derivative, source, center and constant

Before centering, fixed t and arbitrary real (H_A,H_B,dc,du,dchi) give

    f=(1-t)(q0,u du+i q0 dchi)
         +sum_j[dc_j Q_j+c_j(Q_j,u du+i Q_j dchi)],
    V=e^(-i chi)[M f-P_A_to_B(partial_nA U H_A)]
                         +b H_B-i dchi F+T_B . grad_B F. (23)

Here P_A_to_B=Tr_B P_A is the complete A-exterior transfer E, not a
shell Dirichlet inverse; M f=f|B-E(f|A). In (23) the -i dchi F term
belongs to the diagnostic phase normalization. T_B is the actual
tangential velocity of the chosen chart. In normal-graph coordinates
at the current surface it is zero; in common meridian coordinates it
is generally not zero. A's tangential term is zero because its exact
inner value trace is zero. The entire source remains the shared one.

For centering, first solve uncentered velocities and take
s=Vol(A)^-1 integral_(centered boundary A) x3 H_A dS. Set
X_i=H_i-s nu_i,3 and add s(partial3-i)I ONCE to the source.
The actual coordinate transport contributes -s T_3.grad F and the
phase contributes -isF; the identity
L(tau_A,tau_B)=M((partial3-i)I)-T_3.grad F+iF verifies the signs.
Both Laurent means and Qdot=Q(A0-B0) remain. No independent center
loading or x3-z moment on the centered body is introduced.

The exact physical residual class obeys

    Im integral_B conjugate(F)b dS=0.                 (24)

If F=zeta kappa+R2 after an ACTUAL full re-solve, then
kappa beta=-Im integral conjugate(R2)b, with
beta=integral Im(conjugate(zeta)b)dS=-v integral bR dS.
It follows that |kappa|<=||b||_L1 ||R2||_C0/|beta| only with
the actual nonzero beta. This treats the constant without treating
an arbitrary complex trial forcing as a physical residual. Both
physical low rows 1,2 are retained separately.

## 2. Ordered high operator for FROZEN physical row elimination

For the normal portion of (23) with a fixed source load, solving its
R row for H_B uses bR^-1, and its remaining row has h-block

    A_S h=c0 J_b E(a h),
    G_j=c0 J_b F_j, F_j=e^(-i chi)M Q_j.             (25)

The sign convention in the augmented equations is
P_ge1(A_S h-sum dc_j G_j)=P_ge1 c0 J_b f_load.
The physical high row n+3 is divided by
D_n(Q,u)=(Q/qbar)^(n+1)D_n(u); rows1,2 are unchanged.

Let U_g=M_1^(-1/2), V_g=M_Q^(1/2),
C_Q(f)=Q^-N M_f Q^N, aR=Ra, aI=Sa. The exact ordered product is

 Q^-N A_S = c0 sqrt(Q)/(2iv) [
   C_Q((1+m conjugate(zeta))U_g) K^+ M_(V_g a)
  -C_Q((1+m zeta)U_g) K^- M_(V_g a#)].             (26)

This identity uses no F=0; it is algebra of the physical row operation.
K^+- are the actual normalized outgoing transfer and its analytic
reflection. If the critical forward short-collar hypotheses are paid
at S, K^+-=sqrt(Q)I+R^+-, with R^+- gaining one polynomial order.
The exact principal product, before taking its coefficient symbol, is

    c0 Q[C_Q(U_g)M_(V_g aI)-C_Q(m U_g)M_(V_g aR)]. (27)

The corresponding ordered symbol, on fixed weighted coefficient space,
is

 Lambda_S(z)=Q^2 exp(-3sigma)/d_inf z^-3 c0 Q
    U_g(mu_H(z))V_g(mu_sigma(z))
     [aI(mu_sigma(z))-m(mu_H(z))aR(mu_sigma(z))],   (28)
 mu_tau(z)=(exp(tau)z+exp(-tau)/z)/2,
 d_inf=(5v/16)(alpha qbar^3-beta).

The exact shifted diagonal is
r_n=Q^2 exp(-3sigma)d_n(u)^-1 sqrt((2n+7)/(2n+1))
[(n+1)/(n+4)]^(1/4). It includes every fixed-head exception.
Replacing m(mu_H) by m(mu_sigma) fails even at S*, by the actual
nonconstant-phase coefficient test in C108 H003. No complex a^-1
or b^-1 is substituted for the true real reciprocal bR^-1.

At S* the C112 full proof, including A003 and A004, supplies the
coefficient H0-to-H1 remainder bound. Its ingredients are the actual
short fluid collar, complete Green bounds, whole reciprocal ellipse,
Legendre-Jacobi resolvent boundary correction, complete Toeplitz
product defect, exact r_n-r_inf and both actual control-column bounds.
Those proofs make the same estimate CONDITIONAL at any S satisfying
all the same forward/multiplier hypotheses. They do not establish
those hypotheses uniformly on the shared candidate U.

## 3. Why (26) is not by itself the joint derivative requested

For the MOVING residual G=c0 J_b F one must add exactly

    -c0 (RF/bR)J_b db+c0 du m J_b F                (29)

to c0 J_b dF, plus the differentiated high-row coordinates.
Equation (22) of file002 gives the complete latter derivative when
H is fixed and sigma follows Q; it cancels a spurious n dQ/Q term.
Equation (29) contains the true first-order term of file001, which
does not cancel by that diagonal normalization. The finite source,
parameter and c/t rows vanish on its outer-only test directions.
Thus one cannot assert the C112 smoothing bound for THIS full dynamic
map on the old normal coefficient spaces just by inserting new a,b.

For the physical wall map itself, (29) is absent: J_b is then a
state-dependent ROW OPERATION applied AFTER differentiating F. This
is lawful as a correction scheme, but is not D(J_b F). To turn it
into a genuine equivalent coordinate derivative use, for example,
the lead's fixed R_* graph-root construction, with all its missing
complex majorants and finite chart equivalence paid. We have not
proved those majorants or their norm preservation on U.

The exact conformal tangential operator is also visible directly.
If gA=H_A/(Q sqrt J_Q), gB=H_B/sqrt J_1 have even Fourier coefficients
A_n,B_n, then the Laurent reconstruction gives

    Im f(e^(i theta))=
      sum_(n>=1)[2(1+Q^(2n))B_n-4Q^n A_n]
                                  sin(n theta)/(1-Q^(2n)). (30)

Its contribution to (23) is (Im f)partial_theta F. It is not zero on
U and is not automatically an H0-to-H1 remainder. Both means enter
the modulus/meridian recovery although they disappear from (30).
The old C095 proof bounds (30) on a smaller width as part of its
quadratic correction cost; it never asserted a same-strong-Banach
inverse. Converting (30) to a fixed-width coefficient principal part
or to a bounded fixed-normal chart remains a real obligation.

## 4. Complete joint finite coordinates and source columns

Whenever an equivalent full map mathfrak F has actually been built,
set mathfrak Z=(mathfrak F,c/t), fixed ORIGINAL t>0. The exact joint
derivative in all real coordinates is

    J=[[A,B],[Pi_c/t,0]],
    A=D_(x,c) mathfrak F, B=D_(u,chi) mathfrak F.    (31)

The low rows of B are the actual projected physical responses of the
source in (23), plus any chosen coordinate/projection derivatives;
its high rows use (21) and (22). At fixed geometry the source rates
obey the exact identities

    I_chi=iI-itp,
    I_u=[I-tp-(1-t)q_m]/zeta.                      (32)

They INCLUDE c_j DQ_j, since every Q_j is proportional to
exp(i chi)zeta. For the diagnostic residual and normal,

    F_chi=-it f_p, b_chi=-it b_p,
    F_u=[F-t f_p-(1-t)f_m]/zeta,

where f_p=e^(-i chi)Mp, f_m=e^(-i chi)Mq_m, and analogous
normal formulas use the complete normal responses. For dynamic
projection the additional terms (29) and the u normalizer derivative
remain. Complex division is BEFORE the real projection/inverse.
File002 pays both actual geometric contributions to f_m/t.

At an exact full-zero section point where A is invertible,
S_lambda=-(Pi_c/t)A^-1 B=D_lambda(c_sec/t). The complete inverse is
obtained by solving

    d_lambda=S_lambda^-1[g-(Pi_c/t)A^-1 f],
    (dx,dc)=A^-1(f-B d_lambda).                    (33)

This lawfully constructs J*^-1 from the old full augmented inverse
and C111's parameter inverse on their exact common domain. It is not
an inverse on a new U. No high kernel or cokernel is discarded; if
A is singular (33) is not used. At t=1 and c=0 the physical source
parameter directions vanish; (31) is not required to remain invertible
there. The present auxiliary t1<1 does not solve that endpoint.

## 5. One-sided output-tail finite feedback, correctly right-normalized

IF an actual bounded J on fixed identified full real spaces has a
proved decomposition J=P+K with P a paid automorphism, and
||Q_N K||<=C/(N+1), use E=K P^-1 so J=(I+E)P. Pi_N retains EVERY
finite control/parameter/low/gauge coordinate and high indices<n=N.
Then ||Q_N E||<=epsilon_N=C||P^-1||/(N+1). No input-tail estimate
is used. Put

    A_N=I_head+Pi_N E i_N, F_N=I+Pi_N E.

For a paid finite inverse, multiplication verifies

    F_N^-1=I-i_N A_N^-1 Pi_N E,
    I+E=(I+Q_N E F_N^-1)F_N.                       (34)

The formula retains Pi_N E Q_N in full. If M_N>=||A_N^-1||,
m_N>=||Pi_N E||, and

    theta=epsilon_N(1+M_N m_N)<1,

then

    ||J^-1||<=||P^-1||(1+M_N m_N)/(1-theta).        (35)

Neither (34) nor (35) establishes that J, P, C, M_N or m_N have
the required U-wide bounds. For a Toeplitz principal from (28),
P additionally needs actual zero-free symbol and winding zero on
the declared domains, or a retained kernel/cokernel completion;
an arbitrary finite reference block is not the physical finite head.
No N, finite trial matrix, or theta<1 has been certified here.

The competing lawful old-anchor route is the full bound
||J*^-1[J(S)-J*]||<1 on the SAME U. Formula (33) supplies only
the old inverse. File001 shows why comparing the moving-projection
map to the zero-state order-zero operator on unchanged normal norms
cannot furnish that bound. A different equivalent chart may do so;
the required actual forward/root/transport estimates remain open.

## 6. Lead comparison, novelty and first open arrow

Read the lead's LEAD_SOURCE_AND_PROJECTION_TEST_001.md in full after
files001--002 were saved. Its S2--S3 and our (10)--(15) agree; our
(13) retains the sharper denominator. Our (18)--(20) explicitly pay
the spare-ellipse coefficient conversion. S1 is a valid whole X_L
source bound and does not remove the critical forward constant.
P1--P2 agree with (2)--(3). File001 adds an actual same-U family with
nonzero order-one coefficient, while keeping its conclusion restricted
to the moving coordinate, NOT the properly reduced general J.
P3--P4 are a plausible conditional alternative, not a new range.

First open arrow: SAME U -> a bounded physically equivalent complete
joint derivative on paid common analytic scales, with actual forward,
source u/t, projection/recovery/transport and flux constants sufficient
for either (35) or the old-anchor perturbation test. The work here
does not establish a new exact point, protected interval, or M3.
Auxiliary source persists; no original-p conclusion follows.
