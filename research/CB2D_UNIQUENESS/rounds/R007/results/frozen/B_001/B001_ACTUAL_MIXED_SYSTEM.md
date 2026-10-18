# R007 B001 — Actual mixed system, conjugacy rank, and the boundary continuation obstruction

RH_MODE = RETHLAS_ONLY. History visibility: history-aware, restricted to the authorized task packet and cataloged originals inside this workspace. Native role B; no child agents, additional model calls, services, Goals, Git publication, or control-state changes. Author mathematical derivation, not an independent audit or whole-problem verification.

Problem ID: `cb2d/CB2D-R001-20261016`. Activation: `01a14f94-82b7-7dd1-b4a7-b0021f40c8bf`. The unique hard end remains `2026-10-18T21:21:40.818543Z`.

## 1. Statement and exact scope

Under the original hypothetical strictly nested equal-data pair, this note reconstructs the complete fixed-end mixed equations from the unchanged R002 N2b original and derives an exact real rank reduction using the fact that the two densities are conjugates. It identifies the residual that a proposed continuation by this reduction would still have to annihilate. It also gives a positive-measure, no-arc countertest to a proposed boundary uniqueness/quasianalyticity bridge. That countertest is explicitly nonphysical and is not a construction of scattering data or obstacles.

No class of actual mixed arrivals is newly excluded here. In particular the differential identities below are not promoted to source exclusion. The useful negative finding is more specific: after using the actual conjugacy, the local endpoint density cancels from the candidate real continuation equation, while it survives in a separate complex compatibility residual. Solving the former, even uniquely, does not solve the full two-phase system. Smooth source regularity supplies no quasianalytic principle for the latter.

The one first unpaid arrow is:

> The complete original source realization and both original walls imply that no same-S fixed-layer mixed collar carrying positive original angular mu can satisfy the residual constraint in Section 5 (with the rank-degenerate alternative retained).

There is no mature full M candidate. M, general N2, X2, and CB2D remain open.

## 2. Hypotheses, originals, and original measure

Fix the originally selected k>0 and d=(cos alpha,sin alpha), and exactly

    p(z,w)=exp(lambda z+eta w),
    lambda=(ik/2)exp(-i alpha), eta=(ik/2)exp(i alpha), lambda eta=-k^2/4.

Assume cl(D_-) is contained in D_+, both original complete walls are smooth Jordan curves, and their full complex far fields agree. Set G=C\cl(D_-), Gamma=Gamma_-, and q=q_-. Keep q_+ as the different actual outer-wall normal. The physical identities remain

    S_- q_-=p in D_-,       S_+ q_+=p in D_+,
    U_-=S_+q_+-S_-q_- in D_+\cl(D_-).

The annular eigenspace is the full one; no resonant vector is removed. Outside nesting this note makes no new assertion about hidden fluid or X2.

The complete R005 C proof was read, including its fixed-extension high-sheet escape, finite critical-set reduction, weighted means, and finite-set polynomial contradiction. Its precise imported conclusion is only

    mu(Mixed)>0

on its same actual normalized component S, same canonical logarithm R, and same disk cover pi with the prescribed physical base point. This is the prior audited scope, not a new independent reconstruction of every historical prerequisite. C does not say that every corner is absent.

The same-measure localization is reconstructed from the complete R003 angular-arrival and mixed-collar bodies and the R004 localization argument. Remove the null exceptional set in the collar theorem; cover the regular mixed arrivals by countably many product charts, compact subarcs away from the parameter cut, compact sets in the other fluid coordinate, and actual integer labels. One member has positive ORIGINAL mu mass. On its z-source face the SAME branch is

    w=phi(z), z in Z_e subset G,

where phi is holomorphic on the genuine exterior collar, smooth up to its source arc, phi' is nonzero, phi stays in a compact subset of G*, and both phases vanish throughout this collar on one actual fixed integer n. A face exchange gives the corresponding w-source statement. The identities on the whole collar follow from the original collar theorem and identity continuation from an arriving tail, NOT from declaring the positive-measure arrival set an arc.

Neither mu conditioned on this set nor a local harmonic measure is substituted for mu. Marginal harmonic domination does not give a joint density on Gamma x Gamma*, an arc inside the arrival set, or a bound on artificial exits. No coordinate projection is called proper.

## 3. Complete kernel and fixed-cut source reconstruction

Use one counterclockwise unit-speed gamma:[0,P]->Gamma with fixed cut gamma(0)=gamma(P)=a_*. Write b=gamma(t), tau=gamma'(t), with 0<t<P. For f=q and f=bar(q), use respectively

    p_f=p, E_f=E;             p_f=p^(-1), E_f=E^c,
    E^c(s)=overline(E(overline(s)))=E(s)-i J(s)/2,
    J(s)=sum_{j>=0}(-k^2 s/4)^j/(j!)^2,
    E(s)=[i/4-(log(k/2)+EulerGamma)/(2pi)]J(s)
       -(1/(2pi))sum_{j>=1}(-1)^(j+1) H_j(k^2 s/4)^j/(j!)^2.

Here H_j is the harmonic number. Let r_s(z,w)=(z-gamma(s))(w-bar(gamma(s))). The fixed source logarithms are

    ell_z(s;z)=log(z-a_*)+integral_0^s gamma'(v)/(gamma(v)-z) dv,
    ell_w(s;w)=log(w-bar(a_*))
                  +integral_0^s bar(gamma'(v))/(bar(gamma(v))-w) dv.

Their branches in D/G and D*/G* are the unchanged N2b branches. Define the complete source fields

    U_f^(sigma rho)=p_f-integral_0^P E_f(r_s)f(s)ds
           +(1/(4pi))integral_0^P J(r_s)
                       [ell_z^sigma(s;z)+ell_w^rho(s;w)]f(s)ds.

The physical identity S_-q=p and its conjugate imply U_q^ii=U_barq^ii=0 on D_- x D_-*. The proof is the real-diagonal uniqueness argument: after z=x+iy,w=x-iy, the convergent holomorphic Taylor expansion vanishes on a real open disk, hence identically. It does not identify ii with an ee continuation.

On a chart away from a_* the original winding calculation gives

    ell_z^e(s;b)-ell_z^i(s;b)=-2pi i 1_{s>t}.

The sign follows from the positive source orientation and interior-minus-exterior Cauchy jump. The corresponding w jump has the opposite sign because the conjugated source curve is negatively oriented. Log singularities are integrable, so this may be integrated in the FULL kernel for both densities.

Put

    A_f(t;z,w)=integral_t^P J(r_s(z,w))f(s)ds,
    B_f(z,w)=integral_0^P J(r_s(z,w))f(s)ds,
    V_f(z,w)=U_f,0^ie(z,w).

V_f is the complete fixed-cut reference field, with its p_f, E_f, and both source logs. It is holomorphic in D_- x G* on its stated branch and has the required smooth one-sided traces; the formulas below use those traces at z=b. Then the actual fixed-layer boundary value is

    Z_f(t,w)=V_f(b,w)-(i/2)A_f(t;b,w)+(in/2)B_f(b,w).       (3.1)

The sign of the last term also follows directly from H_f=-B_f and U -> U-inH_f/2. Both phases use the SAME n. The actual mixed graph satisfies

    Z_q(t,phi(b))=Z_barq(t,phi(b))=0.                       (3.2)

This derivation does not use SOURCE_ENDPOINT_ERRATUM as a premise. No variable upper endpoint is introduced. A different parameter cut requires changing its reference logarithms and reference field as well as its arc term; it is not a new equation or a new choice of n.

## 4. Derivatives and the actual mixed conormal

For each f define, with all field derivatives taken before evaluation at z=b,

    P_f(t,w)=V_f,z(b,w)-(i/2)integral_t^P J_z(r_s(b,w))f(s)ds
                                +(in/2)B_f,z(b,w),
    Q_f(t,w)=V_f,w(b,w)-(i/2)integral_t^P J_w(r_s(b,w))f(s)ds
                                +(in/2)B_f,w(b,w).          (4.1)

Subscripts z,w denote actual derivatives on the chosen logarithmic branch, not derivatives with its logarithmic coordinate artificially frozen. J_z means derivative of the full composed kernel J(r_s).

### Lemma 4.1: fixed-w and along-graph derivatives

At the source trace, the actual derivatives are

    (U_f^ee)_z=P_f+i f(t)/(2tau),
    (U_f^ee)_w=Q_f.                                       (4.2)

For any smooth g(t) in the chosen w chart,

    d/dt Z_f(t,g(t))=tau P_f+Q_f g'(t)+i f(t)/2.           (4.3)

In particular g(t)=phi(gamma(t)) has g'=tau phi', and (3.2) gives

    f(t)=2i tau(P_f+phi' Q_f).                            (4.4)

**Proof.** Differentiate the lower limit of A_f: its contribution is -J(r_t)f(t)=-f(t), because r_t(b,w)=0 and J(0)=1. All other t derivatives differentiate b while holding w fixed. Thus Z_f,t=tau P_f+i f/2; division by tau gives the first relation in (4.2). Differentiation in w does not move the source endpoint and gives Q_f. The ordinary chain rule proves (4.3)-(4.4). No derivative of the reference field or of the full-turn term vanishes. This also reconstructs the R002 fixed-end formulas independently of the recovery response.

On S the conormal form is omega_f=-i(U_f,z dz-U_f,w dw). Since d(U_f|S)=0, its boundary trace is

    omega_f=m_f(t)dt,
    m_f=f-2i tau P_f=2i tau phi' Q_f.                     (4.5)

For f=q this expands to

    m_q=q-tau integral_t^P J_z q-2i tau V_q,z+n tau B_q,z. (4.6)

The last term is essential in a fixed reference chart. Applying # means f=bar(q) with the conjugate kernel E^c in V; it is not pointwise conjugation of m_q at the mixed point. These are exact necessary identities, not a new exclusion theorem.

## 5. A different attack: exact conjugacy reduction and its unpaid residual

The following real reduction works on the actual fixed source rather than on a free-density Volterra problem. It is useful for identifying exactly what a continuation argument would have to prove.

Define a complex-valued, real-smooth function of (t,w) by

    W(t,w)=Z_barq(t,w)+overline(Z_q(t,w)).                  (5.1)

The conjugation in (5.1) conjugates the entire value at the SAME (t,w). It is deliberately different from #. As a map of the two real coordinates of w,

    W_w=Q_barq,              W_barw=overline(Q_q),
    det_R D_w W = d(t,w):=|Q_barq|^2-|Q_q|^2.              (5.2)

The identity det_R(a v+b bar(v))=|a|^2-|b|^2 follows by writing v=x+iy. The t derivative at fixed w is

    W_t=tau P_barq+bar(tau)overline(P_q).                  (5.3)

The local density has canceled: +i bar(q)/2 from Z_barq,t and -i bar(q)/2 from overline(Z_q,t) add to zero. Thus using the ACTUAL density conjugacy does not leave a positive local density term in this equation.

### Proposition 5.1: local exact reduction on the rank-nondegenerate part

Suppose W(t0,w0)=0 and d(t0,w0) is nonzero. In a small neighborhood, W=0 has a unique real-smooth graph w=chi(t). It remains in the fixed compact w chart and the same fixed n. Define

    C=-tau P_barq-bar(tau)overline(P_q),
    Psi=[overline(Q_barq) C-overline(Q_q)overline(C)]/d,
    R_q=tau P_q+Q_q Psi+i q(t)/2.                         (5.4)

All quantities in (5.4) are evaluated at (t,chi(t)). Then

    chi'=Psi,
    d/dt Z_q(t,chi(t))=R_q.                               (5.5)

If both original Z equations vanish at t0, they vanish on a connected interval of this graph if and only if R_q vanishes identically on that interval.

**Proof.** The real implicit-function theorem applies to (5.2). Differentiating W(t,chi(t))=0 gives

    Q_barq chi'+overline(Q_q)overline(chi')=C.             (5.6)

Solve (5.6) together with its conjugate. The determinant is d and the solution is (5.4). Equation (4.3) gives the residual derivative in (5.5). W=0 says Z_barq=-overline(Z_q), so one complex residual plus the two initial zero values is necessary and sufficient. Integration of (5.5) proves both directions.

This is a differential-algebraic reduction of the exact solution set, not an existence theorem for actual mixed branches. An arbitrary trajectory of chi'=Psi preserves W only when it starts on W=0, and still need not preserve Z_q=0. In particular:

    initial common zero + unique real ODE continuation
        does NOT imply continued common zero.

The omitted term in that proposed implication is precisely R_q. The original fixed p, the full E/log reference field, the actual q and bar(q), and n remain in (5.4). They are not selectable right-hand sides. The equation S_-q=p is still imposed separately; it supplies no proven vanishing of R_q for a newly continued graph. On the already existing actual collar R_q=0 is true, but using that fact to prove new continuation would be circular.

For a purely algebraic countercheck of the discarded inference, take t real,

    Z_q(t,w)=w+t,       Z_barq(t,w)=2w-t.

Then W=2w+bar(w), d=3, and the unique W=0 path through the initial common zero is chi(t)=0. But Z_q(t,chi(t))=t and Z_barq(t,chi(t))=-t. This even has the derivative form (4.3) with tau=1, P_q=P_barq=0, q=-2i, bar(q)=2i, Q_q=1 and Q_barq=2. Its residual is R_q=1. This is a test of the real-rank/ODE inference ONLY: these affine functions are not the original Helmholtz fields, and the displayed constants are not a physical density construction. It proves why the remaining full-source equation cannot be erased by the formal conjugacy reduction.

### Rank-degenerate part

If d=0 and (Q_q,Q_barq) is not (0,0), (5.6) has real rank one. A necessary and sufficient consistency condition is

    overline(Q_barq) C-overline(Q_q)overline(C)=0.          (5.7)

When (5.7) holds, the equation leaves one real direction undetermined; the full residual equations must still be imposed. If both Q's vanish, one instead needs C=0 and returns to the full fixed-end system. No such set is discarded to prove M. The earlier genericity results can remove their explicitly proved null sets, but d=0 is a modulus-level relation, not the zero set of a nonzero holomorphic function.

The symbol defect q Q_barq-bar(q)Q_q in the R005/R006 ratio work is different from d. Neither is substituted for the other. There is no inference that d=0 or d!=0 has zero original mu mass.

### Why this does not give quasianalytic continuation

The t dependence in (5.1)-(5.4) includes gamma(t), q(t), both one-sided reference traces, and the moving lower limit. The paid regularity is C-infinity, with constants for each finite derivative order; no common factorial or Denjoy-Carleman bound has been established. Smooth implicit functions and smooth ODE uniqueness do not upgrade these coefficients to analytic ones. Even an analytic graph on an already available chart would not supply a global compact side or remove the physical source jump.

This attack therefore changes the prospective continuation target: it must control the source-dependent R_q, not merely invert the real matrix in (5.2), invert a truncated Volterra operator, or solve (5.6).

## 6. Boundary uniqueness/quasianalyticity route: exact failure test

### Attempt and source-regularity audit

A natural proposed route is to use the original density phase bar(q)/q and the holomorphic common-zero normal ratio h=Q_barq/Q_q on good collars. Both have substantial regularity; the historical phase work gives noncriticality at the stated generic points. If a matching set had positive original mu mass, one might try to turn it into an interval identity, or into a holomorphic identity on the original disk, and then invoke boundary uniqueness.

The actual R003 Privalov lemma is precise: a holomorphic function on the disk with nontangential limit zero on a positive angular-measure set is identically zero. It applies to ONE globally holomorphic function. The expression h-bar(q)/q is not such a function: q is a physical source trace supplied on a source face. Smooth boundary regularity and the full interior identity have not supplied its holomorphic extension on the original cover. Likewise d is a modulus difference, not a holomorphic function. Artificial crosscuts in a local collar do not acquire zero data from the original arrival set.

The following countertest strengthens a single-point flatness test to a positive angular-measure set while keeping local phase noncriticality. It only tests this proposed regularity-to-uniqueness implication. It does NOT satisfy the scattering source equations.

### Proposition 6.1: nonphysical positive-measure phase matching without an arc

There exist a holomorphic h on the unit disk, C-infinity up to its boundary, with h' nowhere zero on the closed disk; a smooth nonzero complex trace q0 on a boundary interval, whose projective phase is strictly monotone; and a compact nowhere-dense set E in that interval of positive angular measure, such that

    h(e^{it})=overline(q0(t))/q0(t)  iff  t belongs to E,

locally on the interval. In particular the matching set contains no interval.

**Construction and proof.** Choose a positive-length fat Cantor set E in a proper interval of the circle. A nonnegative periodic C-infinity function g exists with zero set exactly E: write the open complement as countably many intervals, choose a positive flat bump on each interval, and choose its positive multiplier so that every derivative up to order j on the j-th interval is at most 2^(-j). For each fixed derivative order the tail then converges uniformly; the finitely many remaining bumps are flat at their endpoints. The resulting function is smooth, zero on E, and positive off E. Equivalently choose multipliers diagonal in all the derivative seminorms; this also proves smoothness at accumulating endpoints.

Write its Fourier coefficients as g_m. Smoothness gives faster-than-every-power decay by repeated integration by parts. Therefore

    H(z)=g_0+2 sum_(m>=1) g_m z^m

is holomorphic and C-infinity on the closed disk, and Re H(e^{it})=g(t). Put v(t)=Im H(e^{it}) and

    h(z)=z exp(epsilon H(z)),
    theta(t)=t+epsilon v(t),
    q0(t)=exp(-i theta(t)/2)

on the chosen proper interval. Choose positive epsilon so small that

    epsilon ||H'||_infinity<1/2,
    epsilon ||v'||_infinity<1/2.

Then h'=exp(epsilon H)(1+epsilon z H') is nowhere zero, theta'>1/2, and

    h(e^{it})=exp(epsilon g(t))exp(i theta(t)),
    overline(q0)/q0=exp(i theta(t)).

Their equality holds exactly where g=0, namely E. Every zero of each fixed real phase of q0 in this interval is simple because theta' is nonzero. Normalized Lebesgue angular measure on THIS MODEL DISK gives E positive mass; no measure-transfer device is involved. This is not the original problem's S or mu.

At every point of the perfect set E all derivatives of g vanish: take difference quotients along E to obtain g'=0 there and iterate. Thus all jets of the phase mismatch vanish on E, although it is nonzero arbitrarily close to every point of E. The holomorphic function h is not being asserted zero on E. The mismatch uses a second smooth trace, exactly the distinction that prevents the Privalov argument.

**Scope.** q0 is NOT the actual source q, no Jordan obstacle or radiation experiment is constructed, and neither Z nor S_-q=p is imposed. This refutes only the proposed conclusion from smooth/noncritical phases and positive angular mass. It does not refute M. The full source constraint is precisely the additional information that a valid replacement argument must use.

This is the first mechanism's failure, not a reason to stop at indexing: Section 5 is the separate exact-source attack, which exposed its own surviving compatibility residual.

## 7. Full source periods and why local continuation does not supply global coverage

The complete R006 B002 primitive argument was read. On the original logarithm cover X of G x G*, for an ENTIRE Helmholtz test T with T_zw=-(k^2/4)T, define

    alpha(U,T)=T(U_z dz-U_w dw)-U(T_z dz-T_w dw),
    I_T=integral_Gamma q(a)T(a,bar(a))ds.

Direct differentiation gives d alpha=-2(T U_zw-U T_zw)dz wedge dw=0. A physical generator has coordinate windings (1,-1) and gives integral alpha=i I_T, using the actual zero-wall Cauchy trace. Subtracting (I_T/(2pi)) dz/(z-a0) removes that period on X. Its primitive K_T exists there, and with W_T=-iK_T, on S

    T omega=dW_T-(i I_T/(2pi))dz/(z-a0).                  (7.1)

For a continued OPEN path c with finite fixed-sheet endpoints,

    integral_c T omega=W_T(c(1))-W_T(c(0))
             -(i I_T/(2pi))Delta_c log(z-a0).             (7.2)

Bounded one-sided source derivatives make W_T locally Lipschitz on a finite source chart. This pays endpoint evaluation there, not a global bound at infinite coordinates or unbounded sheet labels. For a closed actual cycle, (7.2) becomes m I_T. Positive mu of a localized arrival set does not construct that cycle, identify its winding, or permit jumps between different normalized branches at a collision.

For T_theta=exp[-(ik/2)(exp(-i theta)z+exp(i theta)w)], I_Ttheta=-F(theta). The same I_T is obtained from the actual q_+ on the outer wall by Green's identity on the annulus. This preserves the full source signal and also shows why subtracting the two equal-data wall values gives zero. It supplies no new positive mixed-source density.

If the Section 5 flow exits an artificial chart, its W_T endpoint term and logarithm increment remain in (7.2). A local Hardy/Smirnov estimate would have to include the artificial exit as well as prove its transfer to the ORIGINAL mu. Two source-face marginal bounds would still not control their joint conditional correlations. None of these debts is paid by the real-rank reduction.

The forbidden forcing shortcuts remain excluded: V_h=U#-hU satisfies (partial_z partial_w+k^2/4)V_h=-h'U_w, and (Delta+k^2)(ph)=4 eta p h'. Restriction of a two-form to S does not remove ambient volume terms. No such deletion appears in (7.1), which is used only for an entire homogeneous Helmholtz test.

## 8. Dependencies, reproduction, and evidence level

Read scopes and SHA256 bindings are in READ_LEDGER.json. Main bearing originals are R005 PROOF; R003 angular arrivals, generic source arrivals and mixed collar; R004 localized angular action (only its localization and explicit path accounting); R002 N2b fixed-end source jumps, full product source, and source-interface proof; R006 same-measure entrance and B002. R005 phase/symbol and R006 ratio work were read to avoid presenting their prior results as new. Their stronger genericity facts are not needed to prove Propositions 5.1 or 6.1.

The original R002 global logarithmic lift was also read completely for the same-S and actual-log identification, and the complete R002 diagonal-barrier body was read for its one-sided smooth-source proof only. Its diagonal exclusion is not transferred to a mixed point. The higher derivatives are obtained by transferring Cauchy-kernel derivatives to the smooth density; this establishes each finite smooth norm, not a uniform analytic derivative bound.

No new external result is used as a black box. Native theorem retrieval and web fallback supplied no theorem applying to the exact fixed-source coupled system. The positive-measure countertest and the real rank reduction are proved here directly. No numerical claim, source optimization, additional illumination, formal certificate, or whole-problem verification is asserted.

Reproduce by: (1) integrating the original fixed-cut log jump; (2) differentiating the lower endpoint BEFORE forming an along-graph derivative; (3) retaining both n derivatives; (4) conjugating the complete Z_q value in W; (5) checking the cancellation of the two local endpoint terms; (6) solving the real 2x2 system and retaining R_q; (7) constructing the smooth fat-Cantor bump and checking the Fourier series and phase derivative; (8) retaining both endpoints in the original source primitive identity.

Terminal verdict: CHECKPOINT.
