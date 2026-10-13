# A2: first actual two-source complex-direction test

AUTHOR_UNVERIFIED; FRESH_NOT_SUBMITTED; RH_MODE=RETHLAS_ONLY; UNIQUENESS_ONLY.
Role: fresh AUTHOR/hostile, not a final cold reviewer. Requested gpt-6-astra/ultra,
fork=false; actual backend/tier UNKNOWN. No descendants or new requests.

## Statement and hypotheses

Fix the original k>0, real unit d, p(x)=exp(ik d.x), coefficient exactly one.
Assume only for this nested test that cl(D1) is contained in D2 and that the
two actual sound-soft fields have equal full farfields. Write
Omega=D2\cl(D1), e=U1|Omega, q=partial_nu1 e, r=partial_nu2 e, with material
outward normals on both walls. The entire full Dirichlet kernel is retained;
e may be complex and have arbitrary interior nodal sets. No positivity of
q or r is asserted. Neither wall is shared. Both own exteriors are connected.

For zero extension e0 of the shell field to R3, define the compact sources
mu1=q delta_Gamma1 and mu2=r delta_Gamma2. Then

    (Delta+k^2)e0 = mu1-mu2.                                  (1)

For every complex vector zeta, using the bilinear dot product, put

    Q(zeta)=int_Gamma1 q(y) exp(-i zeta.y) dS,
    R(zeta)=int_Gamma2 r(y) exp(-i zeta.y) dS,
    E(zeta)=int_Omega e(y) exp(-i zeta.y) dy.

These are entire functions of all three complex variables and satisfy

    R(zeta)-Q(zeta)=(zeta.zeta-k^2) E(zeta).                    (2)

Thus on the complete complex characteristic quadric zeta.zeta=k^2,

    R(zeta)=Q(zeta).                                          (3)

This identity uses BOTH correlated actual wall sources and the complete shell,
not independently adjustable densities. It holds for each real component of
e as well. It is not an incompatibility with p.

## Proof, signs, and all exponential factors

For a smooth test function v, Green's formula and e=0 on both complete walls
give int_Omega e(Delta+k^2)v = -int_boundaryOmega v partial_nOmega e.
The two derivatives are -q on Gamma1 and r on Gamma2. This proves (1).
Use v=exp(-i zeta.x) on a neighborhood of the compact shell to get (2).
No expansion into eigenmodes or truncation is made.

Choose real orthonormal theta,eta and any tau>0. The exact test vector is

    zeta_tau=sqrt(tau^2+k^2) eta+i tau theta.

It is characteristic, and its wall factor is exactly

    exp(tau theta.y) exp(-i sqrt(tau^2+k^2) eta.y).              (4)

For h_j(theta)=max_cl(Dj) theta.y, (3) and the triangle inequality imply

    |R(zeta_tau)|=|Q(zeta_tau)|
       <= ||q||_L1(Gamma1) exp(tau h1(theta)).                 (5)

Strict compact containment supplies delta=dist(cl(D1),R3\D2)>0.
For a maximizer y of theta.y on cl(D1), y+t theta belongs to D2 for
0<t<delta, so h2(theta)>=h1(theta)+delta. Consequently (5) is an
exponential deficit relative to the outer support upper bound:

    exp(-tau h2(theta)) |R(zeta_tau)|
       <= ||q||_L1 exp(-tau delta).                            (6)

This is an exact necessary cancellation of the OUTER actual source at every
complex characteristic vector, caused by the INNER source. The source norm
has not been discarded and k has not been replaced by zero in the oscillation.

## First unsupported implication in this test

The tempting next line is a lower bound of outer support type, for example

    |R(zeta_tau)| >= c tau^(-N) exp(tau h2(theta))              (BAD/UNPROVED)

on an unbounded sequence, with c>0. Such a bound would contradict (6), but
neither C-infinity regularity nor a real density proves it. At an outer support
point with normal theta, eta is tangent, and the tangential phase gradient in
(4) has magnitude sqrt(tau^2+k^2), rather than zero. Ordinary nonoscillatory
Laplace lower bounds therefore do not apply, even if a density has one sign
on a small patch. No sign assumption is available in the original problem.

Moreover, (2) already proves that every complete shell eigenfunction, before
any original-plane selection, has exactly the exponential cancellation (6).
Therefore a proposed lower bound inferred solely from the shell PDE, real
normal traces, wall separation, and support extrema would have to eliminate
ordinary shell resonance itself. It cannot simply be called a consequence
of smoothness. This is a failure of the proposed inference, not a physical
counterexample or a proof that the desired plane-specific estimate is false.

The plane-specific condition S2 r=p in D2 has not yet entered (2)-(6).
Any contradiction must use that condition to supply an additional estimate;
repeating (3) on more complex directions adds no such input.

## Scope, dependencies, and next input

Scope: strict nesting only. Omega is the entire actual difference fluid;
no hidden common-fluid component is discarded. There is no claim for X/CB.
Dependencies: shared actual-object source convention, direct Green identity,
compact containment. A1 record 003 is read in full as the interface, with
its exact prescribed-germ criterion reconstructed here as the next input.

Next input: quantify the entire continuation of the SAME paired source germs,
using S2r=p in D2 and S1q=p in D1, in a way that excludes a directional atomic
growth term. In particular an estimate forcing

    exp(-kt) f_e(x0-i t d) -> 0,  x0 in D1,                    (OPEN)

would contradict f_e=p, for which the left side is exp(ik d.x0), of modulus
one. Its derivation must retain singular-kernel continuation contributions;
pointwise large-complex-distance estimates of the original real-wall kernel
cannot be assumed to represent the interior germ after analytic continuation.

Reproduce (1)-(6) by the displayed integral identities. No computation,
external search, physical construction, or acceptance label is used.

Terminal verdict: CHECKPOINT.
