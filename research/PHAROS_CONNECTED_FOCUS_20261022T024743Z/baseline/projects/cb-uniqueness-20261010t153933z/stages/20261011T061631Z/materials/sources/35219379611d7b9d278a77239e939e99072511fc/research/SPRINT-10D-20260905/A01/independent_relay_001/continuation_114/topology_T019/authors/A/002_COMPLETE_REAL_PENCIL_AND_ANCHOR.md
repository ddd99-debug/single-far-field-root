# A002 — complete real pencil, its anchor equivalence, and a constrained actual plane coefficient

Author derivation, not independent acceptance. All claims below have their stated local dependency boundary. The actual C111 attained S(t0), t0=tau_old/4, is fixed throughout. No new choice of tau or anchor is made. RH_MODE=RETHLAS_ONLY; requested Astra/ultra; backend UNKNOWN.

## 1. Definitions and exact scope

Work first in the UNcentered common-meridian representation. All fields are the complete physical outgoing-scattered solutions at the actual nonspherical inner wall. Set W[J]=J+P_A[-J|A], M J=Tr_B W[J], E=Tr_B P_A. The entire regular sources m,h,r1,r2, real u,chi,c1,c2 and original p are precisely packet002 DEFINITIONS, not adjustable complex loads. The source is

    I=(1-t)e^(i chi)(m+zeta h)+t p+e^(i chi)zeta(c1 r1+c2 r2), zeta=u+i v, v=1/10.

The nonlinear residual used here is Fbar=e^(-i chi)Tr_B W[I]/zeta*, with FIXED zeta*=u*+iv. At the actual zero anchor put V*=e^(-i chi*)U*/zeta*, P*=e^(-i chi*)W[p]/zeta*. Denote their normals by a0,b0 and aP,bP and set fP=Tr_B P*. For a fixed-t variation of the exact anchor-wall slice u=u*,chi=chi*,c=0,

    beta=(1-t)/(1-t0), ell=(t-t0)/(1-t),
    Fbar=beta ell fP, a=beta(a0+ell aP), b=beta(b0+ell bP).

Neither field is replaced by a shell eigenfunction or a free Cauchy pair. These identities retain the original outer-sphere forcing. On changed geometry the term W_current[I*]|B is restored and does not vanish by this argument.

## 2. Complete four REAL source columns

At a general state in this fixed-denominator convention, at fixed geometry, the explicit columns are

    C_cj(u,chi,t,c)=(zeta/zeta*) M rj,
    C_u=((1-t)M h+sum c_j M rj)/zeta*,
    C_chi=-i t e^(-i chi)M p/zeta*.

For the last equation differentiate BOTH e^(-i chi) and the incident I. The -i Fbar contribution cancels all phase-covariant incident terms, including controls. For the u column, the terms c_j partial_u(e^(i chi)zeta rj) are included; there is no derivative of the fixed denominator. These equations are real-linear maps from four real coordinates to one complex trace space.

With eta=(eta_c1,eta_c2,eta_u,eta_chi)=(dc1,dc2,beta du,(t/t0)dchi), all columns on the slice are exactly frozen:

    C_* eta=sum (M rj)eta_cj+[(1-t0)M h/zeta*]eta_u-i t0 fP eta_chi.

The physical du and dchi are recovered with their individual factors; neither eta nor either complex field coefficient is an independent complex control. At c=0 no c_j source derivative remains to be dropped. At a changed state its actual derivative must return.

## 3. The whole transport and gauge reconstruction

Set p0=1/4, H=Hc, D=log(1/Q), sigma=H-D. Retain the actually paid Hinf,Hg,Hc,eta from packet002. Write ell_B=sqrt(J1), ell_A=sqrt(JQ). For the REAL physical speeds H_A,H_B put g_A=H_A/(Q ell_A), g_B=H_B/ell_B, with Fourier coefficients A_n,B_n under sum over all integer n. Then

    Qdot=Q(A0-B0), f0=B0,
    f_n=2(B_n-Q^n A_n)/(1-Q^(2n)),
    f_-n=2(Q^n A_n-Q^(2n)B_n)/(1-Q^(2n)), n>=1,
    Xi=w Phi'(w) f(w).

This is the full real-symmetric Laurent gauge. An independent imaginary constant would rotate the annulus and is excluded by the specified real-symmetric gauge. Both real means are retained. Neither is an incidence-control coordinate. The formulas uniquely recover the gauge-fixed tangent and modulus from the two normals.

For Hper cos(n theta)=sin(n theta), n>=1, define C_D(n)=(1+Q^(2n))/(1-Q^(2n)), S_D(n)=2Q^n/(1-Q^(2n)), both zero at n=0. Then

    D_B=sin(theta) Hper C_D M_(1/ell_B),
    D_A=sin(theta) Hper S_D M_(1/(Q ell_A)),
    (Im f)partial_theta Fbar=-Fbar_mu(D_B H_B-D_A H_A).

The exact Q^n propagator, coth/csch parts, multiplier mode mixing, and both removable poles are essential. Their stated boundedness is on A_H^p0 and A_sigma^p0 respectively, as proved in packet002 (59)–(61). It uses no input-tail decay. The map to a meridian tangent with twelve sup derivatives costs a further paid angular loss: the C095 estimate is C delta^-15 and produces a tangent on H-3delta. This is not a bounded inverse into E_H^12 at unchanged H. The normal-coordinate operator below must not be identified with such a stronger inverse.

## 4. The real uneliminated pencil and its domain/codomain

Use h_A=beta H_A,h_B=beta H_B. On real smooth directions, and then by the stated bounded completions,

    B_ell(h_A,h_B,eta)=-E[(a0+ell aP)h_A]+(b0+ell bP)h_B+C_*eta
                         -ell fP_mu(D_B h_B-D_A h_A).                 (A1)

The physical derivative proof is the actual inner zero trace U'|A=-partial_n U H_A, outgoing uniqueness for the Eulerian scattered derivative, evaluation on the moving outer wall, and the displayed complete meridian tangential velocity. No derivative of a frozen projection is inserted in this physical equation.

Define the real normal-coordinate domain

    X=A_sigma^p0(R) x A_H^p0(R) x R^2_c x R_u x R_chi.

The raw output space is

    Yraw=A_H^p0(R)_Im x P_ge1 A_H^p0(R)_Re x R^2.

P_ge1 removes just the real spherical constant. It retains both physical degree1 and degree2 and every degree>=3; Im retains its degree0 as well. Use

    P0 g=(Im g,P_ge1 Re g),
    J_ell x=(P0 B_ell x,eta_c/t0).                              (A2)

For comparison with the old inverse one MAY apply the exact bounded isomorphism N from P_ge1 A_H^p0 to R^2_low x A_sigma^p0: physical rows1,2 retain their exact coefficient convention, row n+3 is divided by D_n(Q,u*)=(Q/qbar)^(n+1)D_n(u*) with the correct Y_l0/P_l conversion. All finite exceptional denominators and finite shifts are included. The normalizer acts at THIS fixed Q. It is not an unbounded Q comparison between two fixed unnormalized spaces.

Every field coefficient in (A1) is an actual multiplier on its indicated space; fP_mu needs its actual derivative multiplier bound, paid from the actual separated-fluid/analytic coefficient regularity on the stipulated smaller domain. Existence of a finite bound is distinct from a favorable bound. The original original-t operator and this completed one satisfy the correct fixed-t identifications R_t=diag(I,t/t0), D_t=diag(beta I_A,beta I_B,I_c,beta I_u,(t/t0)I_chi). Thus J_original^-1=D_t^-1 J_ell^-1 R_t when the latter exists, with any fixed trace/row normalizations restored as well. Only ||D_t^-1||<=2 follows on the full stated t interval. It is not the norm of the physical inverse, and R_t may be large.

At this fixed geometry and gauge, (A2) is exactly J0+ell JP. This is an identity, not a bound, and has no compactness, selfadjointness, normality or finite-rank implication for JP.

## 5. Bounded equivalence to the ACTUAL OLD anchor inverse

This section uses the precise old C105 deformed augmented inverse only at S(t0), inside its original small-input/geometry domain. Its needed hypotheses are the complete inner/outer analytic multipliers, the complex reciprocal b_R^-1 on the whole ellipse, the actual complete transfer and exact normalization, and the full high/low inverse U11. C111 separately supplies the selected section and, at the chosen positive graph, ||(D_lambda d)^-1||_2<=1/5 with c_sec=t d. No inverse at a new ell is assumed.

Let B=Im b0, n0=Re b0/B and T0 g=Re g-n0 Im g. The old raw projection obeys

    R(zeta* g)=-(|zeta*|^2/v)Im g,
    J_b(zeta* g)=T0 g.

Consequently B^-1 is a bounded actual multiplier exactly on the old reciprocal domain. Define c_proj=v alpha/gamma and the signed augmented map

    T(h,c)=N c_proj P_ge1 T0[-E(a0 h)+sum C_cj c_j].          (A3)

It is the negative of the C105 augmented operator and is therefore a bounded isomorphism A_sigma^p0(R) x R^2 -> Z=R^2_low x A_sigma^p0(R). Changing its sign changes no inverse premise. Set A_lambda lambda=N c_proj P_ge1 T0(C_u,* du+C_chi,* dchi).

For arbitrary target (v,w,kappa) in Yraw the imaginary equation of J0 gives

    h_B=B^-1[v+Im E(a0 h_A)-Im(C_*eta)].                     (A4)

Substitution into the full real equation gives

    T(h_A,eta_c)+A_lambda(eta_u,eta_chi)
            =N c_proj P_ge1[w-n0 v]=q.                    (A5)

The map (v,w)->(v,q) and its inverse are bounded triangular maps on exactly the above spaces. Neither mean, low row, nor the old normalization is suppressed.

Let Y_lambda=-T^-1 A_lambda. Differentiating the SAME selected augmented section at fixed t0 and at its FULL ZERO gives its uncentered tangent and dc_sec=pi_c Y_lambda d_lambda. Uniqueness of (A3), the real Laurent gauge and the full zero trace identify this derivative; no derivative of the projector/normalizer survives at that zero. Therefore

    pi_c Y_lambda=D_lambda c_sec=t0 D_lambda d.            (A6)

Now solve explicitly:

    lambda=(D_lambda d)^-1[kappa-pi_c T^-1 q/t0],
    (h_A,eta_c)=T^-1 q+Y_lambda lambda,
    h_B by (A4).                                         (A7)

This proves J0 is a bounded isomorphism on X->Yraw, conditional precisely on the named old-domain premises. Its bound uses T^-1, source columns, n0,B^-1, N, 1/t0 and the true geometry reconstruction costs; a bound1/5 on the two-dimensional factor is not a bound for J0^-1.

Kernel/cokernel accounting: before adding eta_c/t0 the augmented upper map with four source coordinates has the two-dimensional tangent family Y_lambda lambda with its corresponding h_B. The two lower rows restrict that family by the invertible D_lambda d. Thus the completed J0 has zero kernel and zero cokernel in the specified normal-coordinate spaces. The raw full complex upper equation at zero has the flux constraint of section7, not arbitrary complex target surjectivity. At ell!=0 the actual kernel/cokernel is UNKNOWN; failure of B+ell Im bP or an eliminated transport inverse alone determines neither.

## 6. A nonzero actual plane coefficient forced by the old transverse phase column

Define the bounded REAL compatibility map from full complex trace data to R^2

    K(g)=pi_c T^-1 N c_proj P_ge1 T0 g.                    (A8)

It is an actual all-mode map: T^-1 is the whole old augmented inverse. Its definition includes every high-to-low return and both control coordinates. By (A6) and C_chi,*=-i t0 fP,

    D_chi d=K(i fP).                                     (A9)

Since ||(D_lambda d)^-1||_2<=1/5, a unit phase input gives the ACTUAL estimate

    |K(i fP)|_2>=5.                                      (A10)

In particular fP is NOT identically zero on this fixed attained pair. This is a proved algebraic consequence of the exact old section transversality and the complete new source identification, not a new evaluated forward or joint inverse norm. It does not assert the withdrawn VP!=0; VP and fP are different objects.

If L_K=||g->K(i g)||_(A_H^p0(C)->R^2), then

    ||fP||_(H,p0)>=5/L_K,
    ||Fbar(t)||_(H,p0)>=5 beta |ell|/L_K.                  (A11)

L_K is finite under the old-domain assumptions and positive by (A10), but NO numerical upper value has been proved here. This gives a genuine actual response nonvanishing and a bound in an actual compatibility functional. It does not pay the new physical residual norm, nor turn it into a solvable correction.

For further exact binding, differentiate the section in t at fixed lambda. At the anchor M[e^(-i chi*)(p-q0)/zeta*]=fP/(1-t0), because M I*=0. Hence

    K(fP)=-(1-t0)t0 partial_t d
         =t0(1-t0)D_lambda d lambda'(t0).                 (A12)

Its sign or size is not prescribed by (A10). Multiplication by i cannot be moved through the REAL map K. Thus (A10) gives no spurious lower bound for K(fP), no coercivity of JP, and no source-only correction of the residual.

## 7. Weighted constant, exact range and off-zero target compatibility

For every actual inner-zero field the real shell Green identity is

    Im integral_B conjugate(Fbar)bbar dS=0.                (A13)

At a full zero let L0(g)=Im integral_B conjugate(g)b0 dS. Its full physical derivative satisfies L0(g)=0. If Omega0=integral_B Im b0 dS!=0, P0 restricts to a bounded real isomorphism ker L0 -> A_H^p0(R) x P_ge1 A_H^p0(R). Its inverse adds exactly

    g=w+i v+r,
    r=[integral_B v Re b0 dS-integral_B w Im b0 dS]/Omega0. (A14)

The integrals have the ACTUAL area. The old reciprocal/normal margin gives B>0 on the real wall and Omega0>0 in this normalized convention. This assertion is restricted to the old attained domain, not propagated to ell=1.

Off zero the correct linear identity is

    Im integral_B [conjugate(delta Fbar)bbar
                +conjugate(Fbar)(delta bbar+j bbar)]dS=0, (A15)

with the material area rate j=div_B V_B, including the tangential meridian part. Delta bbar includes re-solved field, moving normal, evaluation, source, phase and center changes. For normal speed H_B and tangential velocity T_B in a fixed Cartesian frame, its geometric material contribution is

    delta bbar=partial_n V' + H_B partial_nn V
               -grad_B H_B dot grad_B Fbar
               +T_B dot grad_B bbar,

where V' includes the full source/phase normalization derivative. The analogous inner derivative participates through the complete forward solve. This formula is descriptive on smooth directions; it requires paid derivative widths for norm estimates.

If a projected Newton step has delta Fbar=-Fbar+r, then

    r Omega=-Im integral_B conjugate(Fbar)(delta bbar+j bbar)dS.

Thus nonlinear constant recovery after a re-solve (P0 Fbar=0,Omega!=0 => Fbar=0) does not permit deletion of the right-hand side from an off-zero linear target equation. Actual fixed-slice Omega=beta(Omega0+ell OmegaP), with OmegaP=integral_B Im bP dS, remains subject to a separate quantitative estimate.

## 8. The physical center ONCE, including its off-zero pencil term

Let hats denote the uncentered problem with actual barycenter z, and physical centered fields be U_c(x)=e^(-iz)Uhat(x+ze3). Define tau_i=e3 dot nu_i and on the translated centered A

    s=Vol(A)^-1 integral_A x3 H_A dS.

The integral is over the boundary; x3 is the centered coordinate. Equivalently use (y3-z) on the uncentered boundary. The map

    (H_A,H_B) -> (X_A=H_A-s tau_A,X_B=H_B-s tau_B,s)

is a bounded isomorphism onto the subspace ell_c(X_A)=0, with inverse H_i=X_i+s tau_i. The last scalar is recovered, not a fifth source control. Its norm pays the actual volume, area, position and tau_i multipliers. Both Laurent means shift equally under translation and Qdot is unchanged.

For D=partial3-i the OFF-ZERO translation identity is

    M(DI)=L(tau_A,tau_B)+T_B^tr dot grad_B F-i F,
    L(H_A,H_B)=-E(a H_A)+b H_B,
    T_B^tr=e3-tau_B nu_B.                                (A16)

Proof: D U is an incident DI plus outgoing remainder, has inner trace a tau_A, and outer trace b tau_B+T_B^tr dot grad_B F-iF. Subtract its actual P_A[a tau_A] part. This proof uses only physical fluid points. It shows explicitly why the full-zero identity L(tau)=M(DI) cannot be copied off zero.

The centered source derivative adds s DI exactly once; centered tangential speed subtracts s T_B^tr. The total centered pulled-back residual derivative is therefore

    delta Fbar_c=e^(-iz*)[delta Fbar_hat-i s Fbar_hat].    (A17)

On our slice s=ell_c(h_A)/beta. In a fixed anchor phase identification the COMPLETE centered pencil is

    B_ell^c=B_ell-i ell fP ell_c(h_A),                    (A18)

followed by the fixed unit phase e^(-iz*). This is a finite-rank geometric term; it is neither a freely adjustable center source nor a second insertion of s DI. It vanishes at ell=0 and must remain off zero. Using uncentered equations followed by the exact finite centering is also lawful; then (A1) is precisely the uncentered derivative and (A17) records the physical conversion. A fixed P0 must specify which of these frames it uses. A centered projection differs by the fixed phase at the anchor and by the displayed residual term under motion. None of these observations supplies a new finite-plane inverse.

## 9. Reproduction, dependencies, first open arrow

Reproduce by literal real differentiation, complete outgoing uniqueness and the cited all-degree Laurent reconstruction. Carrying local dependencies: packet002 PartsII–III, C095 central/analytic_foundations an:real-inverse and an:conformal-correction, full infinite_inverse Hilbert completion, C105 PartIII U1–U12 and PartVII, C111 Part5 (8)–(9) and Part8, corrected center repair007. The old numerical certificate itself was not replayed. Its result is a scoped old premise only where that premise is explicitly named. No public theorem is newly imported.

First open arrow remains: the complete actual signed J_ell (or its correctly centered version), with (A18), actual target compatibility and full norm costs -> a favorable full bound at a demonstrably new finite-plane region. (A10) does not close it. No new exact t state or larger protected set is produced.
