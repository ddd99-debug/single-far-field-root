# AUTHOR C — conditional ramified branch, bounded geometry, integrable sources

AUTHOR_RESEARCH. This is the requested alternative to the simple-root budget. It does NOT assert that the selected section is analytic, that analytic curve selection has been applied correctly, or that an actual arc has been proved. It is a complete physical conversion once those precise premises are supplied. Its scope is G1 within the OLD SECTION only; G2 and original CB/SC remain unresolved.

## 1. Exact premises, including what is not known here

Assume the SAME actual C095 selected section is real analytic in theta=(t,lambda), lambda=(u,chi), near (0,lambda0), with values (Phi,Q,c_sec) in one fixed positive-width geometry space. This is a stronger premise than the C2 candidate established by finite-step interpolation. The whole physical zero is

    (1-t)q0(lambda)+t p+c_sec.Q(lambda)+w=0
                          on BOTH complete selected walls,
    p=exp(ix3), v=1/10, all parameters/controls real.

Assume separately an ACTUAL real analytic parameter arc

    s -> (t(s),lambda(s)), 0<=s<=s_*,
    t(0)=0, lambda(0)=lambda0,
    d(t(s),lambda(s))=0, t(s)>0 for s>0,
    t(s)=kappa s^m+O(s^(m+1)), kappa>0, integer m>=1. (A1)

Here d is the real analytic extension of c_sec/t for THIS section, and the arc stays in its proved old neighborhood. Neither a simple root nor an independent freely chosen two-phase field is assumed. If a finite-dimensional curve-selection theorem is used to obtain (A1), its definitions, hypotheses and proof must be independently supplied by the lead; this file imports no such theorem. At s>0 the original unscaled controls c_sec are exactly zero.

The complete original inverse, certificate, all tails, exterior solver, actual normal/area and source-continuation premises remain. No field is evaluated in the other material. A is strictly inside B and both exterior domains are connected in this chosen local chart.

## 2. Uniform elementary arc bounds and real rates

Reduce s_* so that throughout (0,s_*]

    (kappa/2)s^m<=t(s)<=(3kappa/2)s^m,
    (m kappa/2)s^(m-1)<=t_s(s)<=(3m kappa/2)s^(m-1),
    |lambda_s(s)|<=L.                                (A2)

These inequalities follow directly from the first nonzero Taylor coefficient in (A1). In particular t_s>0, so the arc has an inverse s(t) for t>0 and

    t/t_s<=3s/m,
    |lambda_t|<=2L/(m kappa) s^(1-m),
    integral_0^t |lambda_tau| d tau
        =integral_0^s |lambda_r|dr<=Ls.              (A3)

The possibly unbounded rates are REAL u and chi rates. They do not introduce an extra complex control. No assertion of a bounded lambda_t is made for m>1.

## 3. Geometry factors by t, including the actual center

Let Z=(Phi,Q). The selected construction has Z(0,lambda)=Z0=(bw,Qbar) for every lambda. Analyticity into the fixed geometry Banach space, or just a sufficiently differentiable factorization with the stated bounds, gives the exact identity

    Z(t,lambda)=Z0+t W_Z(t,lambda),
    W_Z(t,lambda)=integral_0^1 partial_t Z(r t,lambda) dr. (A4)

Choose a fixed smaller positive angular width for the actual radial chart. Analytic composition of the meridian embedding, its near-identity radial reparametrization, and the positive-volume barycenter gives the same factorization for the physical geometry vector

    G=(R_A^unc,R_B^unc,R_A^cen,R_B^cen,z),
    G(t,lambda)=G0+t W_G(t,lambda),
    G0=(a,b,a,b,0).                                 (A5)

The norm may include C3 norms of both complete walls, an analytic norm on that fixed smaller ellipse, and |z|. The exact meridian derivative includes Q': d Phi(Q exp(+-i theta))/dt=dot Phi+Phi' Q' exp(+-i theta). The center is the TRUE uncentered inner volume barycenter

    z=[(1/4) integral mu (R_A^unc)^4 dOmega]
         /[(1/3) integral (R_A^unc)^3 dOmega],

with positive denominator and actual material shape derivative

    z'=|A|^-1 integral_boundaryA (x3-z) h_A dS.

Centering means subtracting z e3 from BOTH walls and replacing the source and field by exp(-iz) times their value at x+ze3. Thus p remains exactly invariant. Formula(A5) retains the true center instead of declaring its velocity zero. All these maps are analytic on a smaller fixed spatial domain because their geometric Jacobians and volume denominators are uniformly separated from zero.

Let, on a compact parameter box containing the arc,

    B0=sup ||W_G||, Bt=sup ||partial_t W_G||,
    B_lambda=sup ||D_lambda W_G||.                  (A6)

They are finite actual section bounds under the premise, not estimates obtained from C104. Along the arc, for t>0,

    G_t=W_G+t partial_t W_G
                    +t D_lambda W_G lambda_s/t_s.

Consequently

    ||G_t||<=B0+t Bt+(3/m)B_lambda L s
      <=B0+t Bt+(3/m)B_lambda L(2t/kappa)^(1/m)=:V(t). (A7)

In particular physical geometry and center speeds are bounded. Moreover G_t -> W_G(0,lambda0) as t down to zero, so this physical geometry curve is C1 in t even if lambda(t) is only ramified. This last conclusion uses D_lambda G=t D_lambda W_G; forgetting that factor would give the wrong divergent geometry estimate.

The accumulated bound is explicit:

    integral_(t0)^(t1) V(t)dt
       =B0(t1-t0)+(Bt/2)(t1²-t0²)
        +[3 B_lambda L/(m+1)](2/kappa)^(1/m)
                    (t1^(1+1/m)-t0^(1+1/m)).        (A8)

If the chosen norm carries extra fixed chart constants, multiply all B's by those constants once. The one fixed positive angular width persists, so the local width-loss rate may be chosen W_width=0. This does not extend the old chart or remove its already spent iteration widths.

## 4. Both true source derivatives and the full outgoing field

At centered physical points the complete incident is

    I=(1-t)q_z(lambda)+t p,
    q_z=exp(-iz)q0(lambda;x+ze3), D=partial_3-i.

The actual parameter derivative is

    I_s=t_s(p-q_z)
       +(1-t)[partial_u q_z u_s+i q_z chi_s+z_s Dq_z],
    I_t=p-q_z+(1-t)[partial_u q_z u_t+i q_z chi_t+z_t Dq_z]. (A9)

Every source-center term is retained. The Q_j terms vanish here because both c_sec and its derivative along the arc vanish EXACTLY. Away from this zero arc they would remain as in INTERFACE_001. The original plane still has coefficient t at these auxiliary states; the prescribed original problem is attained only at t=1 with auxiliary source removed.

On the fixed entire-input compact the fields q_z, partial_u q_z, i q_z and Dq_z are uniformly bounded. Hence

    ||I_t||_input<=C(1+|lambda_t|+|z_t|),
    integral_0^t ||I_tau||_input d tau
          <=C[t+Ls+integral_0^t V(tau)d tau].       (A10)

This is integrability of the actual source; it is not a bounded-source-rate assertion.

The physical w is the actual outgoing exterior solution, including all modes. In uncentered Eulerian variables its exact derivative is

    w_t=P_A[-f|A-partial_nuA U h_A],
    f=p-q0+(1-t)(partial_u q0 u_t+i q0 chi_t).      (A11)

In centered variables use the centered speeds X_i=h_i-z_t(e3.nu_i) and the centered source derivative(A9), adding the translation only ONCE. The paired equations and real high inverse are just derivatives of the same exact full zeros. Both core coordinates therefore vanish; their weighted constant is

    C0=-sum_j omega_j Cj=0,
    omega_j=integral_B b_R Pj,S dS/integral_B b_R dS.

Actual normals, all transported profiles and actual surface area are retained. The complete incoming/outgoing interface in RAW_OPERATOR_TEST_006 is an analytic proof device; only the outgoing real family is the physical w.

For a fixed pulled-back exterior norm (H1 on a truncated exterior, or full value/normal data on a fixed enclosing sphere) the actual forward solver is analytic on the chosen parameter box. Write

    w(t,lambda)=w0(lambda)+t W_w(t,lambda).

The seed field w0(lambda) is the exact outgoing finite seed sum; it is not independent of lambda. Thus

    w_t=D_lambda w0 lambda_t+W_w+t partial_t W_w
                                    +t D_lambda W_w lambda_t. (A12)

The first term can be unbounded for m>1. Its dt integral is bounded by C Ls; the other terms have the bound of(A7). Therefore w, its complete enclosing-sphere Cauchy data, and the full far-field map are absolutely continuous with locally finite cumulative variation. No uniform pointwise bound for w_t at zero is asserted. The full outgoing reconstruction follows from its actual exterior inverse and spherical radiation expansion, not a finite-mode field approximation.

## 5. Positive source clearance, gap and topology during a finite step

Choose a fixed source convergence threshold R_conv from the old actual-source lemma and then a fixed representation radius

    R_conv<R_gen<inf_(arc,omega) R_A^unc(omega).

This is possible after reducing the arc, since the old source lemma gives R_conv<a and the radial walls converge to a,b. Values at the open convergence endpoint are unnecessary: the actual full field is smooth on |x|=R_gen and its outgoing Dirichlet representation there reproduces every exterior mode. The closed generating ball is strictly inside A. After centering its center is -z e3, and simultaneous translation preserves its clearance. In particular the explicit Hankel center remains interior.

At any actual t0>0 on this supplied arc let

    rad0=min R_A^unc(t0),
    src0=min R_A^unc(t0)-R_gen,
    gap0=dist(closure A(t0),boundary B(t0)),
    chart0=remaining fixed geometry norm margin.

All are positive on the chosen old neighborhood. Let Vbar=sup_(0<=t<=t_*) max(1,V(t)), where t_*=t(s_*). Select

    0<Delta<=min((t_*-t0)/2,rad0/(2Vbar),src0/(2Vbar),
                               gap0/(4Vbar),chart0/(2Vbar)). (A13)

The actual endpoint is the section state at s(t0+Delta), not a state fabricated by integrating a tangent. Equations(A7)-(A8) give the full finite differences. Hausdorff displacement of each radial boundary and its enclosed material is bounded by the sup radial change, whence

    src(t0+Delta)>=src0-integral_(t0)^(t0+Delta)V,
    gap(t0+Delta)>=gap0-2 integral_(t0)^(t0+Delta)V. (A14)

Nesting cannot change without boundary contact. Centering does not change distances since it translates both bodies together. The fixed angular width stays positive. Both positive small radial graphs are images of their standard balls under the cutoff radial diffeomorphism, giving a true ball topology certificate; their spherical boundaries are connected and radial escape proves the COMPLETE exteriors connected. Thus both lie in the selected SC and CB classes and the positive gap makes the two materials different. The exact full zero and outgoing uniqueness ensure equal scattered fields outside B for this AUXILIARY incidence.

## 6. Nonzero finite motion from the complete seed plane mismatch

One can additionally prove, under the arc premises, that the centered geometry genuinely changes with t near zero, without converting the C104 lower bound into an upper bound.

The limit G_t(0)=W_G(0,lambda0) is the fixed-lambda first derivative of the actual section at the seed. Since d(0,lambda0)=0, c_sec,t(0,lambda0)=0. The whole linear wall equation for its uncentered real normal pair h is therefore

    M0 p+L0 h=0,
    L0(h_A,h_B)=-E0(partial_r U0(a)h_A)
                            +partial_r U0(b)h_B.    (A15)

Here M0 q0=0 and every plane angular mode is retained. Put tau_i=e3.nu_i. The exact differentiated translation identity gives

    L0(tau_A,tau_B)=M0 Dq0.                         (A16)

If the centered normal pair were zero, h=s0(tau_A,tau_B), where s0 is the true barycenter derivative. Equations(A15)-(A16) would imply

    M0 p+s0 M0 Dq0=0.                              (A17)

The source Dq0 contains degrees at most4: differentiation of the regular degree0 and degree3 solid modes raises/lowers degree by one, while -i retains those degrees. Thus M0 Dq0 has no degree7. But the ACTUAL coefficient-one plane has degree7 mismatch

    (M0 p)_7=15 i^8 phi7(b)/H7(a),

which is nonzero. H7(a)!=0 follows from the Wronskian. If phi7(b)=0, radial integration gives

    0=integral_a^b [r²(phi7')²+(56-r²)phi7²]dr>0,

because b²<49 and phi7'(a)=-a^-2!=0. This contradiction proves a nonzero centered seed geometry derivative. This is a bounded coefficient functional of the COMPLETE equation, not a truncated solve or a finite-harmonic assumption on either actual wall.

By(A7), the physical centered radial derivative tends continuously to that nonzero pair v0. Reduce t_* so that its L2-pair distance from v0 is <=||v0||/2. Pairing each finite radial difference with v0/||v0|| shows

    <rho^cen(t1)-rho^cen(t0),v0/||v0||>
                                  >=(t1-t0)||v0||/2>0. (A18)

Thus every two sufficiently small ordered times on this supplied arc give genuinely different centered physical pairs as well as distinct A and B at each time. No C104 lower bound is required for(A18).

## 7. Scope and first missing arrow

The proved implications are: ACTUAL analytic section plus ACTUAL real zero arc(A1) imply a bounded geometry/center speed(A7), an explicit cumulative bound(A8), integrable legal source and full-field rates(A10)-(A12), full nonlinear physical endpoints with positive margins(A13)-(A14), and nonzero finite geometry motion(A18). These are old-local G1 consequences only. They do not enlarge the original SECTION coverage or reach t=1/2 or t=1.

The first missing arrow is to establish the actual section analyticity and legal zero arc(A1) from the full physical equations (or supply an already proved alternative actual branch). This file DOES NOT upgrade the C2 interpolation theorem to analyticity and does not assume a simple seed root. Once those premises are independently reconstructed, its constants are suprema of specified analytic functions on specified compact boxes, and its inequalities can be reproduced directly by differentiation and integration. No numerical solve, scan, certificate replay, external-paper theorem, reviewer/service call, or original-target promotion occurred here.
