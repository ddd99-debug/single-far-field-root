# R007 MAIN005 — actual source factorization, its functional domain, and the decision boundary

Date: 2026-10-18. Same main 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf; same problem cb2d/CB2D-R001-20261016; RH_MODE=RETHLAS_ONLY. The unchanged hard end is 2026-10-18T21:21:40.818543Z. This is a new numbered mathematical synthesis; no old proof, status or review is edited.

## 1. Statement of what is established and what remains conditional

Assume the original hypothetical strictly nested equal-data pair and a specified actual regular mixed collar, with its original source and arriving lift. This paper reconstructs the following local source relationship:

    K_src=-i(q_-,bar q_-)/(2bar tau),   L=Q K_src,
    Q=bar tau/tau,
    delta=j K_src,2-K_src,1,
    N=jL2-L1=delta L1/K_src,1  whenever q_-!=0.             (1.1)

The scalar chart also requires A=F_1,2(X)!=0, equivalently C_1,2(Y)!=0. No division by P=F_1,1(X), by delta, or by the old entire two-wall transition is used. In particular the qualified cubic P=0 sector remains.

This is an actual-trace factorization, including at delta=0, not just a vanishing numerator at a single point. It supersedes any blanket reading of MAIN004 saying that no actual-source factorization had been found. It does not yet define Q as a controlled holomorphic function on a neighborhood of the evolving constrained histories. Sections 6-8 identify that domain/closure debt without declaring it impossible for the original source.

The independently frozen C005 report reconstructs the exact final MAIN004 and B003 local statements at AUDIT_FINDING_ONLY scope. This new MAIN005 reconstruction and its source-jet synthesis are author work; the old report is not a review of new text written after its freeze. No complete M/N2 or original CB2D proof is claimed.

### Notation and fixed invariants

Use D=D_-, G=C minus cl(D), the positively oriented original arclength wall b(t), fixed cut b(0)=b(T)=a_*, tau=b_t with |tau|=1, and material-to-fluid normal -i tau. Let

    z=b(t), s=bar b(t), g=phi(b(t)), y=bar g,
    X=(z,g), Y=(s,y), v=phi'(z),
    f=(q_-,bar q_-)^T,  kappa=k^2/4,
    p=exp(lambda z+eta w), lambda eta=-kappa.

Only the original scattered field is outgoing. The companion phase is the conjugate of that same experiment and has incident p^{-1}; it is not a second illumination. The distinct q_+ and its full wall remain in their original source representation and the genuine common-exterior comparison.

Write B_wall for the complete vector wall potential, B_m=F_2,2(X) for a local scalar derivative, and K_tr for MAIN003's entire two-wall transition. The vector K_src below is a source-boundary derivative. Nonvanishing of K_src,1 on q_-!=0 says nothing about zeros of K_tr.

A dot means tau^{-1}d/dt along the actual real source trace until a holomorphic evolution has been proved. It must not be read as evidence that the endpoint-indexed histories are already holomorphic in z.

The canonical actual S and ORIGINAL disk angular mu are unchanged. R005 C is inherited only in its previously audited conditional scope: hypothetical N2 forces positive Mixed mass for this same source/S/mu. It proves neither corner nullity nor M/N2. All full E/Ec/J/log terms, original walls, actual integers/endpoints, resonance kernels and hidden fluid stay in scope.

## 2. Rebuild the complete characteristic trace before normalizing it

### 2.1 Exact source and domains

For f=q or bar q use the full source

    U_f=Core_f+Z_f+W_f,
    Core_f=p_f-integral_0^T E_f((z-b(r))(w-bar b(r)))f(r)dr,
    Z_f=(1/(4pi))integral_0^T J((z-b(r))(w-bar b(r)))ell_z(r;z)f(r)dr,
    W_f=(1/(4pi))integral_0^T J((z-b(r))(w-bar b(r)))ell_w(r;w)f(r)dr,

    J(a)=sum_m (-kappa a)^m/(m!)^2,
    ell_z(r;z)=log(z-a_*)+integral_0^r b'(u)/(b(u)-z)du,
    ell_w(r;w)=log(w-bar a_*)+integral_0^r bar b'(u)/(bar b(u)-w)du.
                                                               (2.1)

E is the exact original two-dimensional regular kernel. Ec=E-iJ/2 for the companion; replacing Ec by E would change the source. The logarithms have their prescribed initial branches and source windings. The actual Sq=p implies U^{ii}=0 on D x D*: on the physical interior diagonal it is the given source identity; in local complexified real coordinates every Taylor coefficient then vanishes, followed by connected-domain uniqueness. This does not identify the interior integral with an exterior continuation.

Core+Z^i on D x C and -W^i on C x D* agree. Their common Taylor coefficients at an interior pair of centers obey, for fixed interior r and arbitrary finite R,

    |a_mn| <= min(M1(R) r^{-m}R^{-n}, M2(R) R^{-m}r^{-n})
            <= sqrt(M1(R)M2(R))(rR)^(-(m+n)/2).              (2.2)

Choosing R large for each desired compact polydisk constructs an entire T_f. The actual reference components therefore are

    Xcal_0=T_f+W_f^e on C x lifted G*,
    Ycal_0=Core_f+Z_f^e-T_f on lifted G x C,
    U0=Xcal_0+Ycal_0 on matched refined exterior lifts.         (2.3)

These are characteristic source-component extensions, not an extension of the total field across the source wall. Both phases are carried componentwise through this proof.

### 2.2 One-sided full-wall trace and actual integer

Set

    A_t(xi)=integral_t^T J((xi1-b(r))(xi2-bar b(r)))f(r)dr,
    B_wall=A_0,
    F_t=Xcal_0-i A_t/2+i nu B_wall/2.                          (2.4)

If Xcal_arr=Xcal_0+im B_wall/2 and the original arriving formula uses n, then nu=n+m. The comparison m is fixed by actual continuation; neither integer can be selected to make a trace zero. F_t(X(t))=0 is the actual two-phase equation.

The N2b fixed-cut w jump is +i A_u/2. Initially for zeta in D it gives

    Xcal_0(zeta,bar b(u))|G*=i A_u(zeta,bar b(u))/2.

The logarithmic source trace is locally uniform for zeta on compact entire-coordinate sets. Subtraction of the smooth source Taylor values in its Cauchy derivative parts gives the finite one-sided derivative traces; the remaining logarithmic terms are integrable. The trace is entire in zeta by Cauchy's formula. The equality consequently extends to every finite zeta. Substitution yields the FULL identity

    F_t(zeta,bar b(u))|G*
       =i/2 integral_u^t
         J((zeta-b(r))(bar b(u)-bar b(r)))f(r)dr
        +i nu B_wall(zeta,bar b(u))/2.                        (2.5)

The integral is oriented, and is the difference of the two complete arcs. No distant-source remainder has been omitted. The regular kernels and planes were used in (2.1)-(2.3) to obtain it, not suppressed by introducing a free density.

Define only the normalization

    Fhat_t=F_t-i nu B_wall/2.                                (2.6)

For the actual history, F_t(X)=0 whereas generally Fhat_t(X)=-i nu B_wall(X)/2, not zero. At the physical source trace u=t,

    Fhat_t(zeta,s)=0,   Fhat_t,1(zeta,s)=0,
    K_src:=Fhat_t,2(zeta,s)|G*=-i f/(2bar tau).                (2.7)

Indeed differentiation of (2.5) with respect to u, holding t,zeta fixed, leaves -if/2 at the collapsed endpoint, with d bar b/du=bar tau. The derivative is independent of zeta. For F itself the corresponding traces retain i nu B_wall/2, i nu B_wall,1/2 and K_src+i nu B_wall,2/2.

The sign agrees with the original physical normal. At a physical zero wall,

    tau U_z+bar tau U_w=0,
    q=-i tau U_z+i bar tau U_w,
    U_z=iq/(2tau),  U_w=-iq/(2bar tau).

Thus the value of K_src at the physical diagonal has the stated normal interpretation. Its extension in the OTHER coordinate is a characteristic trace, not a new physical source.

### 2.3 Cut and sheet bookkeeping

The equality in (2.7) refers to the specified physically normalized reference for the cut. Fhat is not a sheet-independent field and cannot replace F as the zero history.

For two charts representing the same arriving germ the exact required overlap relation is

    (Xcal'_0-Xcal_0)-i(A'_{t'}-A_t)/2
                    +i(nu'-nu)B_wall/2=0.                   (2.8)

On a local cut displacement write D_cut=A'_{t'}-A_t for the actual added terminal arc, using an oriented unwrapped parametrization. If the compatible reference is transported without a deck crossing, its integer comparison stays constant and (2.8) requires Xcal'_0-Xcal_0=i D_cut/2. This is a same-germ transition rule, not an assertion that arbitrary newly chosen reference branches already agree. If that transport crosses a complete wrap or changes a refined logarithm, keep the determined integer difference in (2.8) instead. For example adding +B_wall to A with Xcal_0 fixed requires nu'=nu+1; changing Xcal_0 by ia B_wall/2 with the arc fixed requires nu'=nu-a to keep the SAME F. These are comparison rules, not permission to choose a different arriving lift. At a cut crossing the actual arc increment is integrated before reducing it by complete wall turns; no endpoint integral is silently set to zero.

A purely changed reference that is no longer physically normalized cannot retain (2.7) without its reference correction. Reestablish the normalized source trace on each chart, and carry all corrections by (2.8). No moving upper endpoint has been hidden in a fixed-cut formula.

## 3. Coefficientwise reflection and its true overlap

Let Pi swap phase components and sigma swap field coordinates. Define C_t(eta)=overline(F_t(bar eta1,bar eta2)). This is coefficientwise reflection, not physical # at a mixed point. With conjugacy-compatible initial logs and actual reflected/exchanged paths,

    overline(Xcal_0(bar eta))=Pi Ycal_0(sigma eta),
    overline(A_t(bar eta))=Pi A_t(sigma eta),
    overline(B_wall(bar eta))=Pi B_wall(sigma eta).             (3.1)

The first identity uses both original phases, including Ec; the other two use J's real coefficients. Hence

    C_t=Pi[Ycal_0+i A_t/2-i nu B_wall/2] o sigma
       =Pi[U0-F_t] o sigma.                                 (3.2)

The second expression initially lives on eta1 in lifted G*, eta2 in lifted G. The first extends the DIFFERENCE holomorphically in eta1 to C while eta2 stays exterior. Neither U0 nor F is separately extended through the second source coordinate by this subtraction.

For U_ell=U0+i ell B_wall/2 the same identity is

    C_t=Pi[U_ell-F_t-i ell B_wall/2] o sigma.                 (3.3)

In particular ell=nu still requires the negative period. All full-turn comparisons change with conjugated signs and exchanged paths. There is no same-point positivity.

At fixed fields, with L=DF_t(X)(1,v),

    partial_t F_t=iJ_xi f/2,  L=-if/(2tau),
    dot F=-J_xi L,  dot C=+J_eta Pi L,  DC(Y)dot Y=-Pi L.      (3.4)

On the actual overlap the defect F+Pi C o sigma-U0 differentiates to

    -J((xi1-z)(xi2-Y1))L
      +J((xi2-Y1)(xi1-z))L=0.                               (3.5)

This holds before choosing dot Y. Thus the strong reflected global source constraint is an invariant of the existing two history equations; it does not add an independent velocity equation at rank one. The initial complete source remains indispensable, but this proposed use of its reflection supplies no additional row.

## 4. Actual-source columns and the repaired numerator statement

Differentiate Fhat_t(zeta,s(t))=0. On this horizontal slice J=1, so

    0=-L+K_src dot s,  dot s=bar tau/tau=:Q.
    L=Q K_src.                                             (4.1)

Do not write K_src,2=overline(K_src,1): both components in (2.7) have the SAME bar tau denominator.

Use the opposite comparison sheet

    Utilde=U0-i nu B_wall/2=U_{-nu}.

Then (3.2) becomes C=Pi(Utilde-Fhat) o sigma. The actual zero graph of U_nu reflects to the one-sided zero graph

    Utilde(phi^c(w),w)=0,
    phi^c(w)=overline(phi(bar w)),  w in conjugate exterior.

At the boundary let v_c=(phi^c)'(s)=bar v and R=Pi Utilde_z(y,s). The one-sided derivatives of this identity and (2.7) give

    DC(Y)e2=R,
    DC(Y)e1=-v_c R-Pi K_src.                                (4.2)

The left side is evaluated in C's legitimate analytic bidisk. On the right Utilde is used only from its genuine exterior side. We have not substituted the zero interior integral for it.

Let j=C_2,2/C_1,2=R2/R1, requiring R1=C_1,2!=0. Subtract the columns:

    delta=C_2,1-jC_1,1
         =(-v_c R2-K_src,1)-j(-v_c R1-K_src,2)
         =j K_src,2-K_src,1.                               (4.3)

The v_c terms cancel with their actual signs. Therefore

    N=jL2-L1=Q(j K_src,2-K_src,1)=Q delta.
    q!=0 => Q=L1/K_src,1,   K_src,1=-iq/(2bar tau)!=0.        (4.4)

This is valid as a value identity at delta=0 without dividing by delta, without a singular interval, and without P!=0. The linear identity N=Q delta has its meaning whenever the scalar chart is valid; the displayed quotient specifically requires q!=0. No excluded denominator set is declared null.

On the actual trace j=bar h, delta=bar V, V=L2-hL1 and Q has modulus one. Thus |N|=|delta|. It is a norm equality of two actual values, not a distance estimate between two nearby histories.

### Precise update of MAIN004

MAIN004 derived delta dot Y1=N and located an unproved analytic division in a neighborhood of full states. B003 now pays more than pointwise numerator vanishing: (4.4) gives an explicit nonzero actual-source denominator and smooth actual factor on the qualified source trace. It would be wrong to keep an unqualified statement that no such factorization exists.

The neighborhood statement itself remains unpaid. The new factor K_src,1 is a one-sided source-boundary functional, not yet a holomorphic state functional on the mixed-point Banach ball. This is a narrower, concretely identified debt. C005 confirms exactly this improvement and limit; it does not supply a new repair.

## 5. Connection to the fold and cubic calculations, with the full history kept

For the scalar first-zero reduction C1(a,psi_C(a))=0, E(C;a)=C2(a,psi_C(a)), write j(C;a)=C2,2/C1,2 on that curve. At fixed a,

    dot E(C;a)=J((a-Y1)(psi_C(a)-z))[L1-j(C;a)L2].             (5.1)

This retains the full J, both histories and all initial remainders. At the actual root a=Y1, (4.4) gives dot E=-Q delta, exactly the differentiation of E(C;Y1)=0. No arbitrary normalization changes this root.

At a good flat fold let c(C) solve E_a(c)=0 and Dcal=E(C;c). MAIN004 gave

    Dcal=delta^2 U(C,Y1), U!=0 on local incidence,
    dot Dcal=J_c[L1-j(c)L2],  dot c=Q at the singular point.  (5.2)

Insert the NEW source factorization before drawing an inference:

    dot Dcal=Q J_c[K_src,1-j(c)K_src,2]
            =Q J_c[-delta+(j(Y1)-j(c))K_src,2].             (5.3)

This retains a distinct critical-point evaluation j(c); one cannot replace it by its root value j(Y1). Near the fold, Y1-c and delta have the same order with a nonzero factor, but the first-order cancellation at the central flat point is precisely the already computed tangency. Formula (5.3) is not a bound by Dcal of order delta^2 on neighboring actual histories.

For delta!=0, differentiating the exact incidence unit still gives

    dot Dcal/Dcal=2 dot delta/delta+dot U/U.                  (5.4)

The actual equality |N|=|delta| does not control dot delta/delta. It controls the value of dot Y1, which was already a unit-modulus boundary tangent, not a difference of two histories.

At the qualified cubic point retain

    Delta=Delta_t=Delta_tt=0, P=P_t=0,
    Sc=overline(i kappa(g-bar b)q/(2tau))!=0.

The reduced polynomial is y0^3+a y0+b. The checked MAIN004 calculation gives dot a=dot b=0 and dot c=Q at that central point, while on the actual incidence

    (3y0^2+a)(dot Y1-dot c)+(dot a)y0+dot b=0.                (5.5)

Substitution of the actual dot Y1=Q from (4.4) is legitimate ON THE TRACE. It does not construct Q as a nearby holomorphic state function, or prove division in the polynomial coefficient space. The full kappa(g-bar b) term that pays the cubic derivative is retained. No P denominator is introduced.

Equations (5.3)-(5.5) are the actual synthesis with the new input. They refine the former unrestricted-state test; they do not reject the source relationship by a nonphysical DAE. Conversely no new source small-value or original-mu estimate is claimed from them.

## 6. Test the desired coefficient's domain rather than just its value

In the established R007 B002 proof F belongs to H-infinity on a fixed bidisk centered at (b,g), with its second coordinate disk compactly inside G*. C's fixed bidisk is centered at (s,y), with y strictly in G. Interior derivative evaluations there are holomorphic and bounded by Cauchy estimates.

K_src=Fhat_2(zeta,s)|G* is evaluated instead at s on the physical source boundary of the SECOND field coordinate. Entire continuation of the first coordinate does not create a disk through this boundary. A norm including smooth traces may bound evaluation at a fixed source point, but does not define variable complex evaluation at Y1 on both sides with holomorphic state dependence.

The FIRST unpaid local line is consequently:

    construct a specified invariant actual-source family and a controlled
    holomorphic evaluation K_src,1(state,Y1) near the singular state,
    or prove an adequate actual-source difference uniqueness estimate,
    before using Q=L1/K_src,1 in a boundary-initial analytic ODE.       (6.1)

The formal differential of this quotient still contains dK_src,1. The nonzero actual denominator pays its algebraic value, not the existence of that differential on the required domain. Calling the set of actual histories an analytic manifold would assume what is missing: its supplied parameter is only the original smooth source parameter.

### 6.1 Reflected-graph substitution

From (4.2),

    K_src,1=-C_2,1(Y)-v_c(Y1)C_2,2(Y),
    K_src,2=-C_1,1(Y)-v_c(Y1)C_1,2(Y).                       (6.2)

The C terms are legitimate local analytic state evaluations. The remaining v_c=(phi^c)' is known on the conjugate exterior only. If the sought holomorphic lift existed, its boundary derivative would be Q=bar tau/tau. For an outward normal displacement epsilon(-i tau) in z, its Y1 differential is epsilon(-i bar tau); conjugating gives epsilon(i tau), the inward physical normal. Hence Y1 sends the exterior base into the CONJUGATE INTERIOR near this fixed boundary point. That is outside the known domain of v_c. Choosing the opposite base side makes phi in L unavailable instead.

This is the decisive first domain test, not an abstract surrogate. Supplying v_c there would already supply the graph continuation under study.

Replace v_c by dot Y2/dot Y1 on the actual trace (dot Y1=Q!=0). Combining (6.2) with L1=K_src,1 dot Y1 gives

    C_2,1 dot Y1+C_2,2 dot Y2=-L1,                           (6.3)

exactly the second existing reflected-root equation. No independent velocity row survives.

### 6.2 Correlated global reflection

Equation (3.5) was computed with the original full U0 and both complete histories before any choice of root velocity. Thus this particular attempt to use the complete reflection as an extra constraint also supplies no new row. This does not say that the full two-wall source or fixed plane is irrelevant; it identifies the cancellation in this proposed use.

## 7. Main's explicit source-jet closure test

Adding K_src to the state would make its reciprocal an algebraic expression. Its actual evolution still must be closed.

The PDE and the horizontal zero trace give, at fixed t,

    Fhat_22(zeta,s)=H2-kappa K_src(zeta-z),
    H2=Fhat_22(z,s)|G*.

The complete source history contributes

    (dot Fhat)_2(zeta,s)=kappa(zeta-z)L.

Consequently

    dot K_src=kappa(zeta-z)L+
                [H2-kappa K_src(zeta-z)]Q
             =Q H2,                                      (7.1)

using exactly L=QK_src. This reproduces B's next-jet cancellation with all kernel terms.

To make the residual datum explicit, differentiate the actual value K_src=-if/(2bar tau):

    H2=(1/bar tau)dK_src/dt
       =-i f_t/(2bar tau^2)
          +i f bar tau_t/(2bar tau^3).                      (7.2)

Thus H2 carries the actual density derivative AND the actual source tangent derivative. Neither is an adjustable variable; both come from the original solution and wall. Formula (7.2) does not provide their missing analytic growth estimate. Original smoothness gives each finite derivative, not a common analytic-radius bound.

There is an exact full hierarchy, useful here only to test whether adding the next jet closes anything. For m>=0 set

    H_m(t)=partial_2^m Fhat_t(z(t),s(t))|G*,
    H_0=0, H_1=K_src.

For m>=1 the endpoint-history contribution to partial_2^m dot Fhat at xi1=z is zero because it contains (xi1-z)^m. The two field chain terms, with the PDE, therefore give

    dot H_m=-kappa H_{m-1}+Q H_{m+1},  m>=1.                (7.3)

For m=0, the full equation is 0=-L+QH1, so no endpoint forcing was erased. In particular dot H2=-kappa K_src+QH3. A finite extension by K_src,H2 has not closed.

If one merely names the formal series H(a)=sum H_m a^m/m!, (7.3) becomes formally

    dot H(a)=-kappa integral_0^a H(r)dr+Q partial_a H(a)-L.   (7.4)

No convergence is asserted. For the actual source, the represented field is given only on the one-sided moving a-domain for which s+a stays in G*. A positive full disk of convergence, analytically controlled in the state, is precisely additional source-boundary regularity that has not been proved. A fixed derivative order, finite root multiplicity, or smooth trace norm does not supply a bounded analytic shift operator or a convergent infinite-state Picard construction.

Equations (7.2)-(7.4) are this main's additional closure diagnostic. They are elementary consequences of the full actual source, not a new source-exclusion theorem and not independently reviewed by C005. No freedom in f, no replacement incident wave and no surrogate obstacle is used to claim failure. The conclusion is only that the proposed finite closure has an explicit unpaid next jet, and an infinite closure has an explicit unpaid function-space/estimate requirement.

The original unit p is fully present in the initial source, Sq=p, the opposite phase and the unchanged two-wall transition. The cancellations and hierarchy themselves use the Helmholtz/jump structure rather than a newly extracted coefficient-one-plane asymptotic bound. A new such estimate has not appeared in the exact inputs.

## 8. Independent global debt and the single decision

Even a successful proof of (6.1) would continue specified local germs outside the ORIGINAL exterior product. It does not delete their ends from the original S or change its original disk mu.

The checked MAIN004 cap identity is

    omega_disk^x =
      integral_diameter omega_disk^y d omega_half^x(y)
      +omega_half^x|upper semicircle.

For an unnormalized submeasure nu_in of original arrivals on this specified collar, the local exit kernel has total mass nu_in(diameter). This is an auxiliary local comparison, not a global stopping law. It preserves rather than annuls the old contribution.

The full continued source still contains Xcal_f-iA_f(t(z);z,w)/2+i nB_f/2. Comparing endpoints retains integral_t1^t2 Jf and actual full turns for both phases. The paid homogeneous-test open-path formula retains

    integral_c T omega =
      W_T(c(1))-W_T(c(0))-(iI_T/(2pi))Delta_c log(z-a0).

Neither the new quotient nor the jet hierarchy controls primitive endpoints, returns, other source faces, actual layers, corners, nonregular contacts or infinity exits in ORIGINAL mu. No summability or sign has been produced. Equal-data radiation quantities on the two walls remain the same quantity, with zero difference. The ambient forcing -h'U_w, L(ph)=4 eta p h', and d alpha(U,ph)=2 eta p h'U dz wedge dw remain; ph is not a homogeneous test and a zero pullback does not remove a volume term.

The old K_tr remains the entire two-wall transition represented by the genuine annular connector and its scattered remainder. K_src,1!=0 on q!=0 supplies no global nonvanishing for K_tr. All full resonance kernels and hidden fluid remain.

### One first open arrow toward the target

The complete ORIGINAL two-wall fixed-source system excludes the SAME-S, ORIGINAL-mu positive mixed witness, retaining all source, sheet, corner and other end contributions.

The specific local unpaid line (6.1) is one attempted way toward that arrow, not the only logically possible intermediate theorem. Even paying it would leave the global source-exit implication above.

### One next decision

Boundedly freeze the examined source-factorization-to-regular-lift and continuation-to-original-mass mechanisms at these precise limits, and deliver this checkpoint for coordinator closure. This decision follows the executed full-source column calculation, opposite-sheet reflection test, side-of-domain calculation, source-jet closure test, fold/cubic comparison and the newly supplied nonleading C005 challenge. It is not inherited unexamined from C004, nor based on an author returning, review completion, file count, missing web formula or consuming the clock.

C005 supplies no repaired analytic source-state domain, difference estimate, global original-disk source-exit comparison, or other concrete new mechanism to test. The supplied inputs now identify the required datum and the exact existing-equation cancellations, but do not provide it. Repeating these representations would not be a new attack. This is not a universal no-go theorem, a claim that the original source cannot regularize, or authorization for another round.

There is no complete M/N2 candidate to trigger two full-chain rebuilds and no full original blueprint to open the whole verifier gate. The coordinator alone performs actual Goal/process/publication controls; none is claimed completed here.

## 9. Provenance, review limits and reproduction

B003 is bound to e1b800c05e1d31de7f75836e4a1180452966b66c48de6b7e520c7259fa7f96e0. Its actual input was an INCOMPLETE MAIN004 snapshot 4e5050eae44080a6da54e15617ab87e8e914e437c65d785596d9318d730992e7, not the later final proof. That historical limit remains.

C FIRST_REPORT_005, 08a156fb299064096347f1d460adeb5d9668d4f2d19d9b79990753bc83051ade, froze at 2026-10-18T17:53:47.6385159Z. It independently reconstructed B003 and FINAL MAIN004 707a755834287d7b28b44f31a20f40581faa19319d5b7a2315df7847343fe75c plus final confluence 20dd01bc0bedb5f518efeca6e4562c90c816d9d67161828b649d50822d4634ee. Its separate NONLEADING_ROUTE_CHALLENGE_005 followed that freeze. No new repair or strengthening is supplied by the reviewer; no self-certification of C's earlier anchored-K work occurs.

The report supports the exact local formulas and limitations at AUDIT_FINDING_ONLY scope, including MAIN004's fold/cubic and local cap calculations. It is not two fresh M/N2 full-chain reviews and does not re-audit the R005 C chain. MAIN004's earlier AUTHOR_RESEARCH label was correct when written; the new report is recorded prospectively here.

R007/B002 is the full-history nondegenerate local continuation proof. R007/A004 is the qualified singular finite-type/open-arc proof. They are NOT R006/B002_SOURCE_PERIOD_PRIMITIVES_AND_COLLISIONS or an older forcing/primitive object labelled A004. R006/R005 period representations retain their postmortem coverage qualifications, and no smooth-label improvement or homogeneous ph test is resurrected by a shared short label.

Reproduce by: retaining the exact N2b logs and full interior source identity; proving (2.2)-(2.5) on their domains; differentiating before setting u=t; correcting only the determined period; reflecting on the true overlap; computing the two columns (4.2); and testing the functional domain (6.1) before using Picard. For the main synthesis differentiate the exact source jet at the physical source coordinate, keeping the endpoint forcing at m=0 and the PDE term at every m>=1.

All newly bearing bodies were read in full. Previously read bodies are reused only with exact hashes and named clauses in READ_LEDGER_005.json. Native retrieval is diagnostic only; no unseen external proof is imported. No new model, agent, physical experiment, Goal, service, Git, whole-target verification or Lean operation was performed.
