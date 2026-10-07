# C005 — B001 fails an actual-source reflection-parity condition at its exposed circle

AUTHOR_RESEARCH. A scoped candidate theorem with a complete author proof. Not a nonauthor review, service acceptance, whole-CB theorem or a claim of worldwide novelty. This is a direct test of the SAME B001 configuration requested by M. No geometry is altered. No hidden equality, free density, extra illumination knob or stronger regularity of V is assumed.

## 1. Exact statement

For every fixed k>0 and every fixed unit d, set a=1/k, c=1/4 and R=a(sqrt(3)-1/2). Fix any unit e and write r=|x|, t=e.x/r, u=(r-R)/a. Let

    D_+={u^2<c+t},    D_-={u^2<c-t}.

Use the entire lawful ball-like smooth materials, own exteriors and hidden cell proved in B001, with original coefficient-one p_d=exp(ik d.x). Then the full complex far fields of their ACTUAL sound-soft responses cannot be equal.

This excludes B001 itself as a same-data pair, for every orientation e relative to the original d. It does not infer equality in the hidden common-fluid H. In particular it does not use the irrational hidden-circle angle or assume continuation through material. The contradiction is at the EXPOSED outer circle and uses the original source via an exactly forced reflection-even component.

## 2. Exact inputs and dependencies

FULL current input: authors/B/001_LAWFUL_EXPOSURE_HIDDEN_CONFIGURATION.md (B001) and lead/002_C084_CONNECTED_PAIR_AND_HIDDEN_CYCLE.md (M002). The geometry is not invented by C. Current previous C001-C004 and M001 fix the actual-domain/source conventions.

FULL exact predecessor: inputs/c107/C033/EXPOSED_COMPONENT_COMPLETE.md, read in exec8f2f41. The only nontrivial imported mathematical lemma is its **Lemma1, finite boundary vanishing order**: a real nonzero solution of (Delta+k^2)v=0 in a connected one-sided neighborhood of a C-infinity graph, smooth up to and zero on that graph, has a nonzero finite-order derivative at every boundary point. Its full proof in that file uses the harmonic lift exp(ks)v, a signed boundary frequency identity, nearby interior centers, and a power lower bound. The lemma assumes nontriviality on the true side, not a pointwise nonzero normal. No old verdict is a premise.

The same file explicitly supplies local smooth boundary regularity, interior Helmholtz analyticity/unique continuation, and the all-mode far-field-to-E argument. We also use its elementary leading harmonic-polynomial argument, reconstructed below with the new even-parity constraint. All source-specific nontriviality is proved here directly from the SAME original p. Source identifier: local C033 EXPOSED_COMPONENT_COMPLETE, Lemma1 and proof of LemmaE; paper_id/arXiv_id: not applicable to this repository proof.

## 3. Reflection is a legal relation between the two actual exterior problems

Let Jx=x-2(e.x)e be reflection across e-perp. Then r(Jx)=r(x), t(Jx)=-t(x), hence

    J(D_+)=D_-, J(G_+)=G_-, J(E)=E.

Assume for contradiction that the original full complex far fields agree. The outgoing expansion and unique continuation then give U_+=U_-=:U on E, and no assertion yet on H.

Define derived fields on their TRUE domains by

    F_+(x)=[U_+(x)+U_-(Jx)]/2, x in G_+,
    F_-(x)=[U_-(x)+U_+(Jx)]/2, x in G_-.

These are not independently selected incident experiments. They are exact linear combinations forced by the hypothetical original pair and its geometric reflection. Every evaluated point belongs to the indicated physical exterior. Each F solves Helmholtz in its own whole exterior, is smooth up to and zero on its own entire wall, and has incident term

    p_ev(x)=[p_d(x)+p_d(Jx)]/2

plus an outgoing O(1/r) part. Reflection preserves the outgoing condition. On E,

    F_+=F_-=:F,
    F(Jx)=F(x).                                          (5.1)

The fixed original p has not been replaced in the task: p_ev appears only as an algebraically forced component of the SAME hypothetical physical pair. No field in an opponent solid is evaluated.

## 4. Actual source forbids the zero even component

Choose a unit v perpendicular to both e and d; such v exists in R^3, also when e and d are parallel. For large s, sv is in E, J(sv)=sv and p_d(sv)=1. Therefore

    Re F_+(sv)=1+O(1/s).

Thus f_+=Re F_+ is not zero in G_+. Since G_+ is connected, interior unique continuation implies f_+ is nonzero in every nonempty true-fluid open chart. In particular the C033 finite boundary-order lemma applies at every point of its whole wall. This is the source-specific step: a freely assigned odd local field could have zero even part; the original coefficient-one plane cannot.

## 5. Common finite jets at the exposed outer circle

Take any x0 on C_out, where e.x0=0 and r0=|x0|=sqrt(3)a. Use orthonormal coordinates centered at x0:

    X along omega=x0/r0 (outward radial),
    Y along e,
    Z along the circle tangent e cross omega.

Reflection J fixes x0 and acts as (X,Y,Z)->(X,-Y,Z). The two defining gradients at x0 are

    grad(u^2-c-t)=a^{-1}omega-r0^{-1}e,
    grad(u^2-c+t)=a^{-1}omega+r0^{-1}e.

Consequently their tangent planes are

    sqrt(3)X-Y=0,    sqrt(3)X+Y=0.                       (5.2)

The local common-fluid wedge on the radially outward side is incident to E and has opening 2pi/3. It is invariant under Y->-Y. This is consistent with B001's normal angle pi/3, but the parity test remembers which bisector is the reflection-fixed exterior direction.

Let f_-=Re F_-. Choose arbitrary smooth extensions of f_+ and f_- across their own smooth zero walls only to name their boundary jets; the extensions are not asserted to solve PDE in the solids. On the open E-side wedge the functions and all derivatives agree by(5.1), so their limiting jets at x0 coincide. By section4 and C033 Lemma1 this common jet has a finite least nonzero homogeneous term P_m.

The true-side Helmholtz equation makes Delta P_m=0. Substitution of a parametrization of each zero wall shows P_m vanishes on BOTH tangent planes(5.2). Finally (5.1) on an open reflection-invariant wedge implies

    P_m(X,-Y,Z)=P_m(X,Y,Z).                              (5.3)

For example expand along rays in that wedge and compare the lowest-order terms; a polynomial identity valid on an open cone holds everywhere. Thus P_m is a nonzero homogeneous harmonic polynomial, even in Y, vanishing on the two planes. The next section proves that no such polynomial exists.

## 6. Exact parity obstruction, retaining the tangential direction

Write

    P_m(X,Y,Z)=sum_b Z^b A_b(X,Y),

and choose the largest b with A_b nonzero. Harmonicity gives Delta_(X,Y)A_b=0 because A_(b+2)=0. Evenness(5.3) makes A_b even in Y. Vanishing on both full planes forces A_b to vanish on the two lines Y=+/-sqrt(3)X. Its homogeneous degree n=m-b cannot be zero, since a nonzero constant cannot vanish on a line.

A homogeneous two-dimensional harmonic polynomial of positive degree n is

    rho^n[A cos(n theta)+B sin(n theta)].

Evenness in Y forces B=0. The line Y=sqrt(3)X has theta=pi/3, so its zero value would require

    A cos(n pi/3)=0.

For integer n, cos(n pi/3) belongs to {1,1/2,-1/2,-1}; it never vanishes. Therefore A=0, contrary to A_b nonzero. This proves the impossibility of P_m and contradicts finite vanishing order.

No axial-mode truncation was used: the highest-Z coefficient argument treats all tangential polynomial terms. The original actual scattering fields keep their full infinite angular spectrum. Nothing in the argument supposes e=d, simple eigenspaces or q_j nonzero pointwise.

## 7. Result, first open arrow and usefulness limit

The assumed equality of the original far fields is impossible for the exact B001 pair. The exposed rational-angle test by itself misses this stronger parity restriction; source-induced reflection evenness supplies it. It is a concrete actual-source exclusion for the requested stress configuration, not just the usual layer identity or a free supported-trace test.

This does not use entire-boundary connectedness beyond B001's lawful scope and does not address arbitrary CB/SC geometry. It does not prove the contested hidden-propagation arrow. The remaining general first open arrow is still whether that arrow or a source-specific substitute can be proved or refuted for arbitrary different lawful CB pairs without this extra reflection geometry.

Correctness evidence: complete AUTHOR proof only. Novelty: refinement of the FULL old C033 harmonic-jet method for this precise B001 application; wider prior/world novelty UNKNOWN. State/coverage: exact B001 is excluded if this candidate passes independent review, not an attained pair or a uniform CB range. Terminal contribution: original CB/SC remain UNRESOLVED. Verifier NOT_SUBMITTED; M decides whether this scoped carrying candidate merits independent review.

## 8. Reproduction

Check J swaps the exact complete B001 materials and preserves E; verify every reflected field argument is in its own exterior; use the fixed ray perpendicular to e,d to prove nonzero even component; compute the two actual gradients at r0=sqrt(3)a; retain finite boundary order and all common jets; then perform the highest-Z coefficient and cos(n pi/3) calculation. No float scattering, symbolic package, scans, modified source, helper role or formalization was used.
