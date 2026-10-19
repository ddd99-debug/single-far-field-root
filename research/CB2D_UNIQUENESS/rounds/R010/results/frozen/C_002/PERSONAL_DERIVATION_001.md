# R010 C — direct N2 calculations on the original annulus

Terminal verdict: CHECKPOINT. RH_MODE=RETHLAS_ONLY. Author derivation; no independent acceptance.

problem_id: `cb2d/CB2D-R001-20261016`. Activation: `CB2D-R010-20261019T074408Z-a723e674`.
T0: 2026-10-19T07:44:08Z. HARD_END: 2026-10-19T13:44:08Z; neither reset.
Requested model: gpt-6-astra/ultra. Actual backend weights: UNKNOWN.
History visibility: fresh author context, supplied input packet and selected fixed references inside this workspace. This is not a blind audit.

## 0. Exact object and dependency boundary

Fix the original k>0, d in S^1 and coefficient-one p(x)=exp(ik d·x). In the strict N2 branch only, assume closure(D_-) is contained in D_+, and the original complete far fields coincide. Write

    A=D_+\closure(D_-),   U=U_- on A,
    nu_-: D_- -> A,      nu_+: D_+ -> exterior,
    n_A=-nu_- on Gamma_-,  n_A=nu_+ on Gamma_+.

The true inner solution U_- is used throughout A and its own connected exterior. Its two actual boundary derivatives on A are

    partial_(n_A)U=-q_- on Gamma_-,
    partial_(n_A)U= q_+ on Gamma_+.

The second equality follows from equality with U_+ on the common unbounded exterior and smoothness of U_- across Gamma_+. Both wall traces are zero. U is a nonzero member of the FULL complex Dirichlet kernel at k^2. No basis vector or resonant part is removed. No assumption about the two stream-function constants is made.

Equal data are used only on E. No equality of fields on hidden common fluid is available in X2. This annular calculation does not replace an X2 comparison graph by an annulus.

The read R009 C001 and R008 DIRECT_N2X2 drafts already contain the positive-resolvent remainder, phase rank, area and pressure restrictions and failed physical-support indicator. None is claimed as new. R001 ROOT_FULL_SOURCE_RADIATION_001 supplies the exact two-dimensional source convention and displays full proofs of the optical/force identities. Those constants are independently recomputed below where used. R001's geometric dichotomy is background only: the present result is conditional on the stated strict nesting, and does not rely on unread finite-order/contact proofs. Missing historical originals are requested in SOURCE_REQUEST_001.md, not replaced by accepted labels.

Only standard local regularity, interior unique continuation, exterior outgoing expansion and elementary Green identities are used. No new external paper result is imported. The complete Hankel source is kept; taking its difference with its conjugate below is an exact identity, not deletion of a regular remainder.

## 1. First attack: source-generated conjugation closure

### 1.1 Proposed mechanism

Try to turn the one fixed plane and its actual radiation into additional independent double-wall fields. If a repeated construction supplied infinitely many independent elements of the finite-dimensional annular Dirichlet kernel, it would contradict bounded-domain compactness. Merely observing finite dimensionality or a Dirac incident column would not suffice. We compute the actual transformation and its second iterate before making any rank claim.

This is an algebraic construction from the SAME fields and sources. No scattering problem is solved for another physical illumination; no Herglotz density is selected or optimized.

### 1.2 Complete kernel calculation

Let S_j use Phi=(i/4)H_0^(1), and let bar(S_j) denote its conjugated KERNEL, without conjugating its argument. For any original-wall density r,

    (S_j-bar(S_j))r(x)
      = (i/2) integral_Gamma_j J_0(k|x-y|)r(y) ds_y
      = i/(4pi) integral_S1 exp(ik theta·x)
                        [integral_Gamma_j exp(-ik theta·y)r(y)ds_y] dtheta.       (1)

The elementary identity used here is J_0(k|x-y|)=(2pi)^(-1) integral_S1 exp(ik theta·(x-y))dtheta: rotate x-y to the first axis and integrate the exponential series; its even terms give sum_m (-t^2/4)^m/(m!)^2. All integrals are over compact sets and are absolutely convergent. Hence (1) is valid globally and retains both real and imaginary parts of the exact original source.

Let H[g](x)=integral_S1 exp(ik theta·x)g(theta)dtheta, beta=1/(4pi), and let the common original far field be F. Define

    F^dagger(theta)=overline(F(-theta)),
    p^dagger=bar(p)-i beta H[F^dagger].                                         (2)

Since F(theta)=-integral exp(-ik theta·y)q_j(y)ds_y, equation (1) gives, on each original exterior,

    bar(U_j)=p^dagger-S_j bar(q_j),
    s_j^dagger:=-S_j bar(q_j) is outgoing and has far field F^dagger.             (3)

The outgoing quantity in (3) is not bar(s_j). Indeed

    s_j^dagger=bar(s_j)+i beta H[F^dagger].                                     (4)

Thus the full incoming radiation in bar(s_j) has been paid by a specifically determined entire term. Replacing p^dagger by bar(p) would discard that term.

In the true annulus, the double-wall field furnished by this operation is exactly bar(U), with normals bar(q_-), bar(q_+). It is not a third field.

### 1.3 Second iterate, computed rather than presumed to grow rank

For the conjugation operation on any represented pair (a,F), the same algebra reads

    (a,F) -> (bar(a)-i beta H[bar(F(-·))], bar(F(-·))).                           (5)

Conjugation of H[g] is H[bar(g(-·))]. Applying (5) twice gives

    F^(dagger dagger)=F,
    p^(dagger dagger)=p+i beta H[F]-i beta H[F]=p,
    U^(dagger dagger)=U.                                                       (6)

This is an anti-linear involution. For c in C it sends cU to bar(c)bar(U); the orbit of the original U generates at most span_C{U,bar(U)}. The original unit plane makes these two fields independent: a relation aU+b bar(U)=0, continued through the true G_-, evaluated at x=t d+R e with e perpendicular to d and R tending to infinity, would give a exp(ikt)+b exp(-ikt)=0 for every real t. Thus a=b=0. This is precisely the old two-real-phase lower bound, not a higher multiplicity obstruction.

### 1.4 Why the smooth radiation term cannot be detached as another kernel element

At the incident-spectrum level, p has measure delta_d, while p^dagger has measure

    delta_(-d)-i beta F^dagger(theta)dtheta.                                    (7)

The angular representation is injective for these finite measures: restricting the entire wave to sufficiently small circles and taking its n-th Fourier coefficient gives i^n J_n(kr) times the n-th coefficient of the measure; for each n, J_n is not the zero function. All Fourier coefficients therefore determine the measure. The smooth F follows from the complete compact-wall source formula.

Since d and -d are distinct, no nonzero combination of (7) and delta_d is a purely smooth measure. The smooth term in (2) is nonzero: F=0 would give s_j=0 by outgoing uniqueness and then |p|=1 could not have zero trace on the nonempty wall. Nevertheless (2) does NOT give a separately zero-wall field with incident H[F^dagger]. Such a subtraction would require a zero-wall field for bar(p), which has not been obtained from the given physical experiment.

The first failed inference in this attack is:

    nonzero smooth term in p^dagger -> a third independent double-wall field.

Equations (3) and (6) show exactly why it fails. This is a source-specific closure computation, not a claim that an abstract annular eigenfunction has the original plane realization, and not a physical counterexample to N2.

### 1.5 Full external circle source retained

On any physical circle C_R(o) surrounding D_+, the original field still obeys

    (partial_r-Lambda_out)U=(partial_r-Lambda_out)p.                            (8)

The derived field obeys the corresponding identity with p^dagger, whose smooth term is fixed by F; that identity is a consequence of (3), not an extra measured input. Replacing its right side by the source of bar(p) is the same missing-term error as in (4). No incoming coefficient or exterior DtN channel is truncated.

Here is an explicit all-channel check, without solving a circular-obstacle problem. Write d=(cos alpha,sin alpha), and use normalized Fourier coefficients on this ENCLOSING PHYSICAL CIRCLE. Put H_n=H_n^(1)(kR). The original incident-source coefficients in (8) are

    b_n[p]=-2i/(pi R H_n) · i^n exp(ikd·o)exp(-in alpha),  n in Z.            (8a)

They are all nonzero. The Wronskian J_n Y_n'-J_n'Y_n=2/(pi kR) gives both H_n nonzero and k(J_n'-H_n'J_n/H_n)=-2i/(pi R H_n). This is the same all-integer-order Wronskian convention displayed in the fully read R009 C001; it may also be checked by Abel's identity and the standard J/Y normalization at zero. There is no annular nonresonance assumption here.

For the constructed incident field the exact coefficients are

    b_n[p^dagger]=-2i/(pi R H_n) · i^n {
        exp(-ikd·o)exp[-in(alpha+pi)]
        -i beta integral_0^(2pi) exp(ik theta(t)·o)F^dagger(theta(t))exp(-int)dt }.
                                                                            (8b)

The second term is fixed by the original far field. It is not removed when matching the annular field. Its Fourier coefficients decay faster than any inverse power of |n|, while the plane term has modulus one. Thus the opposite-direction Dirac component in (7) is also visible directly in the complete circle source. Nothing in (8a)-(8b) rules out one such vector lying in a finite-dimensional Cauchy-trace image.

## 2. Second attack: outgoing derivative flux and the actual source-phase tensor

### 2.1 Hypotheses, intended contradiction, and the use of p

This calculation uses a different input from conjugation: for any constant real vector e, the EXACT operator

    P_e=e·grad-ik(e·d)

annihilates the original coefficient-one plane. Hence v_e=P_e U_j=P_e s_j is an outgoing homogeneous Helmholtz field in the TRUE G_j, with

    F_(v_e)(theta)=ik[e·(theta-d)]F(theta).                                    (9)

The intended route was to obtain a sign from this outgoing field which two zero walls could not share. Equation (9), not just a definition of U, is where the specific original incident plane enters the proposed contradiction. An arbitrary annular eigenfunction has no reason to give an outgoing v_e or the radiation quadratic form below.

The operator does not add an incident wave, differentiate an unprovided physical input column, or invert the annular Dirichlet operator. The original zero walls are both retained, but v_e itself does NOT have zero trace on them.

### 2.2 Boundary jets and curvature signs

On EACH original smooth wall set tau=J nu, with J(x1,x2)=(-x2,x1), and kappa=div(nu). Let q=partial_nu U and let q_t=partial_tau q. For a positively oriented circle kappa is positive. The zero wall gives, pointwise,

    grad U=q nu,
    Hess U(tau,tau)=kappa q,
    Hess U(nu,tau)=q_t,
    Hess U(nu,nu)=-kappa q.

Indeed differentiate grad U=q nu along tau, using partial_tau nu=kappa tau, and then use Delta U=-k^2 U=0 at the wall. Thus the COMPLETE Cauchy data of the derivative field are

    v_e=(e·nu)q,
    partial_nu v_e=(e·tau)q_t-[kappa(e·nu)+ik(e·d)]q.                         (10)

The curvature contribution has not been dropped from (10). It is real after multiplication by bar(v_e), so it disappears only when taking the imaginary part.

### 2.3 Exact exterior radiation calculation

Put gamma=1/(8pi) and

    Q_j=integral_Gamma_j nu_j |q_j|^2 ds,
    j_q=Im(bar(q)q_t).

Here Q_j is a pressure vector, not the comparison set denoted Q_j in R001.

For an outgoing field v with the problem's far-field normalization,

    lim_R Im integral_C_R bar(v)partial_r v ds = gamma integral_S1 |F_v|^2.

This follows directly from |exp(i pi/4)/sqrt(8pi k)|^2=1/(8pi k) and partial_r v=ikv+O(R^(-3/2)). Green's formula on G_j truncated by C_R uses -nu_j on its inner boundary, giving

    integral_Gamma_j (e·nu_j)(e·tau_j)j_(q_j) ds
      -k(e·d)(e·Q_j)
      =gamma k^2 integral_S1 [e·(theta-d)]^2 |F(theta)|^2 dtheta.             (11)

All normal sources are the actual q_j. No positivity of q_j, no chosen phase, and no nonresonance condition has been imposed.

For clarity the old pressure identity used to simplify (11) is

    Q_j=-2gamma k integral_S1 (d-theta)|F(theta)|^2 dtheta.                    (12)

Its exact proof is in the fully read R001 ROOT_FULL_SOURCE_RADIATION_001, section '二维完整源常数、光学定理与前向费用'. Here is the algebra checking the normalization. The full source Green formula is

    integral_Gamma f bar(q)=F_v(d)-i beta integral F_v bar(F), beta=2gamma.

Taking v=s, f=-p yields Im F(d)=gamma integral |F|^2. Taking v=e·grad s, with f=(e·nu)q-ik(e·d)p and F_v=ik(e·theta)F, gives

    e·Q=ik(e·d)[F(d)-bar(F(d))]+beta k integral(e·theta)|F|^2,

which is exactly (12). This uses the original unit coefficient, not a freely normalized density. The local source is paper_id=R001/ROOT_FULL_SOURCE_RADIATION_001, theorem_id='二维完整源常数、光学定理与前向费用', arXiv_id=not applicable. No claim of rereading its missing second-review reports is made.

### 2.4 The computed tensor and strict signs

For vectors a,b let sym(a tensor b)=(a tensor b+b tensor a)/2. Define the real, globally smooth source expression

    T_j=integral_Gamma_j Im(bar(q_j)partial_(tau_j)q_j)
                              sym(nu_j tensor tau_j) ds.

No division by q occurs; every actual zero of q is retained. Substitution of (12) into (11), for every real e, yields the exact matrix identity

    T_j=gamma k^2 integral_S1 [theta tensor theta-d tensor d]|F(theta)|^2 dtheta.
                                                                            (13)

In particular T_-=T_+ for a hypothetical nested same-data pair. In the orthonormal basis (d,e), with e=Jd, write

    a=gamma k^2 integral (e·theta)^2|F|^2 >0,
    b=gamma k^2 integral (d·theta)(e·theta)|F|^2.

Then

    [T_j]_(d,e) = [[-a,b],[b,a]],       det T_j=-(a^2+b^2)<0.                  (14)

The strict inequality uses F not identically zero and continuity: a nonzero smooth F cannot be supported at the two directions parallel to d. The radiation matrix

    R=gamma k^2 integral (theta-d) tensor (theta-d)|F|^2
      =T_j-k sym(d tensor Q_j)                                               (15)

is positive definite. If a real vector e had zero quadratic form, the nonzero F on an open angular arc would force e·(theta-d)=0 on that arc, hence e=0. The same observation gives positive definiteness of its Hermitian complexification.

Where q is nonzero, write Theta=q/bar(q). The connection to the proposed source phase is exactly

    j_q=(|q|^2/(2i))bar(Theta)partial_tau Theta.                               (16)

Equations (13)-(16) are weighted identities, not the unweighted degree integral. They do not assert phase monotonicity, exclude q zeros, or prove anything about a switching vertex jet.

### 2.5 Actual annulus: the tempting sign contradiction cancels

Apply Green to v_e=P_e U on the WHOLE true A. It is homogeneous there, so its volume Green integral is real and

    Im integral_Gamma_+ bar(v_e)partial_(nu_+)v_e
      -Im integral_Gamma_- bar(v_e)partial_(nu_-)v_e =0.                      (17)

Each of these two terms equals the SAME strictly positive radiation quantity in (11) for e nonzero. They cancel in (17); they do not add. Explicitly, with the annulus normal and its associated tangent at the inner wall,

    n_A=-nu_-,  tau_A=-tau_-,  g_A=-q_-,
    Im(bar(g_A)partial_(tau_A)g_A)=-Im(bar(q_-)partial_(tau_-)q_-).

Although g_A/bar(g_A)=q_-/bar(q_-), the differentiated phase density changes sign with the oriented tangent. This is the sign that a two-positive-boundary argument would lose.

The first false line in that attempted contradiction is therefore to replace the difference in (17) by a sum, or to regard each bounded-domain boundary term as an outward radiation loss. Both original wall integrals use material normals; only the outer wall has the annulus outward normal. No vanishing stream constant or omitted eigenmode repairs this sign.

The usable outcome is the full identity (13) with the orientation check (17). It is not a general N2 exclusion. Historical overlap with the unavailable R006/R005 originals has not been resolved, so it is deliberately reported as D-level calculation/diagnosis, not a new accepted I theorem.

### 2.6 The unused real boundary jet was also tested

Instead of stopping after the imaginary-flux cancellation, retain the curvature term in (10) and integrate its REAL part on the complete closed original wall. Since Re(bar(q)q_t)=(partial_tau |q|^2)/2 and

    partial_tau[(e·nu)(e·tau)]=kappa[(e·tau)^2-(e·nu)^2],

integration by parts gives

    Re integral_Gamma_j bar(v_e)partial_(nu_j)v_e
       =-(|e|^2/2) C_j,       C_j=integral_Gamma_j kappa_j|q_j|^2 ds.          (19)

No sign of kappa_j is assumed. On the true annulus this becomes

    integral_A (|grad(P_e U)|^2-k^2|P_e U|^2)
       =-(|e|^2/2)(C_+-C_-).                                                (20)

For the true exterior define the energy by physical-circle truncation, not by subtracting two divergent integrals. Green's identity and the outgoing asymptotic give

    lim_R integral_(B_R(o)\closure(D_j))
                (|grad v_e|^2-k^2|v_e|^2)=(|e|^2/2)C_j.                     (21)

Indeed the real part of the outer flux tends to zero. The common exterior derivative field cancels when subtracting the two truncated integrals, so (21) reproduces (20) with the correct sign. The volume form in (20) is not a positive-resolvent energy and v_e is not a Dirichlet function on A. No sign of it follows from the Dirichlet equation for U; its trace is (e·nu)q. Replacing it by zero, by a positive radiation flux, or by a full-kernel projection that deletes its boundary data would be an unsupported extra step.

This pays the real-jet alternative using the same actual p and both walls. The complete real and imaginary Green forms leave a stored derivative energy and matching phase-flux tensors; neither furnishes the intended wall incompatibility. The method is distinct from R009's modified-Helmholtz resolvent, and no alternative resolvent is proposed here.

## 3. Non-dominant challenge: even the strict tensor sign does not imply winding

This is an ABSTRACT algebraic pressure test, not a physical scattering instance, not a free-density matching experiment, and not a counterexample to CB2D. It addresses only the proposed implication 'the force and derivative-flux signs force nonzero projected-phase degree'. No Helmholtz field, source representation, or equal-data material pair is claimed for the following loop data.

On a reference unit circle let nu(t)=(cos t,sin t), tau(t)=(-sin t,cos t), d=(1,0), and fix 0<epsilon<1. Set

    c=k epsilon/4,
    z(t)=sqrt(1-epsilon cos t) exp[-i c cos(2t)].

Then z never vanishes and z/bar(z)=exp[-2ic cos(2t)] has degree ZERO, with a globally periodic real argument. Direct differentiation gives

    Im(bar(z)z')=2c(1-epsilon cos t)sin(2t).

The elementary integrals integral sin^2(2t)=pi, integral sin(2t)cos(2t)=0 and cancellation of their products with cos t yield

    Q_z=integral nu |z|^2=(-pi epsilon,0),
    T_z=integral Im(bar(z)z') sym(nu tensor tau)=diag(-pi c,pi c),
    T_z-k sym(d tensor Q_z)=diag(3pi k epsilon/4,pi k epsilon/4)>0.             (18)

Thus negative forward force, nondegenerate trace-free T with the strict longitudinal/transverse signs, and positive derivative-flux matrix still do not imply nonzero degree. This example meets only those explicitly displayed algebraic premises. It does NOT meet, or claim to meet, the complete original Hankel source relation. That missing physical relation is essential; (18) cannot be used to say that an original equal-data pair exists.

For X2, (11)-(15) apply separately on the TWO complete original walls, with the two actual q_j and a shared F. This gives T_1=T_2 without ever setting U_1=U_2 in hidden common fluid. It does not identify the two cell fields, supply vertex phase matching, or turn the equality of whole-wall sums into an exclusion of the complete colored comparison graph. No A/B mature draft is present in this author's packet; this is a non-dominant challenge to a possible inference, not an audit of unseen work.

## 4. Persistence and review boundary

This visible file is the mathematical working record. The prior missing/denied native memory and search records remain missing/denied; no retry, replacement channel, direct memory write or fabricated receipt is made. No nested model, agent, verification service, Git, Goal, control, service, permission or shared-configuration action has been taken. This file is not a whole-problem blueprint and is not submitted for verification.

No T/S/I result is claimed. The annular branch, M, full X2 and the original problem remain open. An author-level stage handoff is not the end of the outer R010 activation.

## 5. Failure synthesis, next physical input, and one first open arrow

The two directly screened mechanisms fail for different exact reasons: the first is an involution, so its nonzero smooth correction cannot be detached to manufacture a third eigenfield; the second has equal exterior radiation on material-normal traces, which becomes a difference on the true annulus. Retaining the real jet gives the derivative energy (20), not a sign-definite missing term. The abstract loop (18) additionally rules out a proposed degree consequence of the computed signs. It rules out that inference only.

The shared failure is not 'the problem is open' or 'the kernel is finite-dimensional'. Both calculations preserve the actual pair but fail to create an INCOMPATIBLE constraint. Neither a repeated conjugation, a repeated flux integral, nor a renamed trace space is proposed as a next proof.

A concrete retained source input not tested here as a pointwise geometrical exclusion is the complete real-kernel interior data. Write q_j=a_j+i b_j, K_j=Re S_j, B_j=Im S_j. On ALL of the ORIGINAL material interior D_j the original source identity requires

    K_j a_j-B_j b_j=cos(kd·x),
    K_j b_j+B_j a_j=sin(kd·x).                                                (22)

All four terms are required; K_j uses the full -Y_0/4 kernel and B_j the full J_0/4 kernel. On A, S_+q_+=p while S_-q_-=p-U, with the actual U retained. Equations (1)-(6) use these source operators through their exact conjugation difference, and (11)-(21) use boundary/radiation pairings. They do not compare the two COMPLETE equations (22) pointwise against the same annular eigenfield. This identifies the unexploited real-kernel content, not a claim that (22) is new, sign-definite, or automatically inconsistent. It is a possible precise input for coordinator synthesis, not an executed third route or a new mandatory M bridge.

The single first open arrow of this C branch is:

**The complete original single-plane source realization on both true walls and all outer-circle source modes excludes a nonzero annular Dirichlet field carrying the specific conjugate pair (2)-(6) and the correctly oriented flux/energy identities (11)-(21).**

No implication from this unpaid arrow to full X2 is assumed. Full X2 would still require its entire colored comparison graph, all vertices and both hidden-fluid fields. No review status from a different local theorem is transferred here.

## 6. Reproduction and author checks

Read the original statement, task and failure boundaries, then the exact fixed R009 C001, R008 DIRECT_N2X2 and R001 full-source proof. The read ledger separates all complete reads from index/hash-only files. Reproduce, in order: the exact Phi-bar(Phi) calculation (1); the two applications of conjugation (6); every enclosing-circle Fourier source in (8a)-(8b); the normal/tangent jet (10); the outgoing flux constant and force normalization (11)-(12); polarization into (13); the inner-normal reversal in (17); the real integration by parts (19); and the elementary trigonometric integrals (18). No numerical approximation, finite-mode experiment or executable mathematical certificate is used.

An author self-check of those signs and constants has been made. It is not a second context, a nonauthor audit, Rethlas verification or Lean verification. No full original blueprint has been assembled, and no verification service has been called. The local checksum/ledger tools only certify files and JSON structure, not mathematical truth.
