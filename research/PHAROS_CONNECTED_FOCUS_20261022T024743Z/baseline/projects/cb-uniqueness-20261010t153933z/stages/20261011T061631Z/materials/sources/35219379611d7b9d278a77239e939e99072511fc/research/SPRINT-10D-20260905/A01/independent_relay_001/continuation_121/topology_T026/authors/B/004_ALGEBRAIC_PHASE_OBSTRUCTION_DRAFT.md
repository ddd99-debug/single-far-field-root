# B004 — an actual original-plane field has no rational demodulated phase law

AUTHOR_RESEARCH: complete local candidate argument, not independent review/service acceptance, not a new geometric uniqueness range. This is a source-specific nonlocal constraint on a proposed complete shell field; it permits complex zeros and arbitrary eigenspace multiplicity.

## Candidate statement and exact hypotheses

Let A be any nonempty bounded smooth material with connected exterior G_A. Fix the original k>0,d in S2 and coefficient-one p=exp(ik d.x). Let U=p+s be A's actual sound-soft total field, with only s outgoing. There is NO nonzero complex polynomial P on R3 such that

    Im( exp(-ik d.x) U(x) conjugate(P(x)) )=0            (4.1)

on any nonempty open subset of G_A. In particular U/p cannot have the phase of any nonzero complex rational function on a fluid open set, even multiplied by an arbitrary real amplitude that may vanish or change sign. All denominators may be cleared before continuation. This says nothing about arbitrary smooth or transcendental phase templates.

## Complete analytic proof attempt

1. The expression in (4.1) is real analytic on the connected actual fluid G_A. Helmholtz solutions are analytic in every fluid ball; polynomials, p, and their conjugates on real space are real analytic. Thus an identity on one open fluid patch holds on all of G_A. No unknown physical field is continued through A, and no source support is inferred.

2. Write P=sum_{j=0}^N P_j with homogeneous complex polynomials P_j and nonzero leading P_N. In the containing-sphere exterior, the actual outgoing asymptotic is

    U(r omega)/p(r omega)
      =1+r^(-1) exp(i a(omega) r)[f(omega)+O(r^(-1))],
    a(omega)=k(1-d.omega),

where f is the actual full farfield (no angular truncation). This is the standard smooth-obstacle radiation expansion; every omega is retained. Its error suffices pointwise for the argument, and is uniform on S2 in the usual farfield expansion.

3. Divide (4.1) along a fixed ray by r^N and let r tend to infinity. It follows that Im(P_N(omega))=0 for every omega. Homogeneity makes P_N a real polynomial. It is nonzero on an open dense subset of S2.

4. On every direction omega with P_N(omega)!=0 and omega!=d, take the next order. With P_{-1}=0 if N=0, the exact identity gives

    0=-Im(P_{N-1}(omega))
       +P_N(omega) Im( exp(i a(omega)r) f(omega))
       +O(r^(-1)).                                      (4.2)

Here a(omega)>0. A nonzero sinusoid cannot converge to a constant. Explicitly set r_n=(2pi n+t)/a for t=0,pi/2,pi,3pi/2 and take limits. The t=0,pi limits force Im f=0 and Im P_{N-1}=0; the t=pi/2,3pi/2 limits force Re f=0. Thus f(omega)=0.

5. These directions are dense in S2, so continuity gives f=0 everywhere. Outgoing Rellich uniqueness and continuation in G_A give s=0. But U=p never vanishes at a real point, contradicting the complete sound-soft boundary of the nonempty material A. This closes the candidate argument.

For a rational template R=P/Q, clear its denominator: Im((U/p) conjugate(R))=0 implies Im((U/p) conjugate(P) Q)=0 where Q!=0. The polynomial T=P conjugate(Q) is nonzero, with conjugation taken coefficientwise on real x, and satisfies (4.1). A nonzero polynomial Q cannot vanish on an open fluid set. Thus the polynomial result applies without excluding zeros of the template or of U.

## Substitution into the SAME complete shell C/P problem

Keep A compactly in B and v in the ENTIRE E_k(B\cl A), q=partial_nuB v, t=partial_nuA v. If BOTH components C_B(q)=0 (equivalently the complete phase moment target, with all l,m), full Cauchy gluing identifies v=U_A[p] on the actual shell. Therefore (4.1) cannot hold with v in place of U on any shell open patch for ANY nonzero polynomial P.

This excludes, simultaneously for every finite separated radial geometry and every shell eigenspace multiplicity, generators

    v(x)=exp(ik d.x) P(x) R(x),   R real on a shell open patch,

and their rational-phase versions. R need not be polynomial, positive, nonvanishing, or globally phase-lifted. P may have arbitrary nodal curves, singular zeros, phase winding, degree and coefficients. Hidden shell modes are not discarded: the identity is tested on the actual entire v after all coefficients have been chosen. If a hidden mode destroys (4.1), the obstruction simply does not apply.

This directly tests a stronger construction class than the already rejected H exp(alpha+i theta) with bounded lifted theta, and also rejects fixed algebraic vortex factors. It does NOT exclude A's unrestricted complex-factor alternatives or all radial pairs. It gives no estimate from small phase defect or small Cauchy residual.

## Dependencies, first open arrow, reproduction

Dependencies: analyticity/identity principle for real-analytic functions on a connected open set; standard full outgoing farfield expansion; Rellich uniqueness and fluid-domain continuation; both-component shell gluing reconstructed in C002. No internal single-layer inverse, simple spectrum, positivity/flux family, numerical computation, or C120 prolate source representation.

The proof never evaluates U in solid. The shell's positive gap is the actual shared inf(b-a)>0, not a limiting parameter. Topology beyond connected exterior is unnecessary for the phase obstruction; the selected A/B remain radial ball-like SC/CB materials.

First open arrow: obtain an actual nodal shell field outside every such finite rational phase law that satisfies ALL complex source moments / both Cauchy components for the fixed original p. No new geometric uniqueness coverage or matched state is claimed.

Reproduce by homogeneous polynomial expansion and the four explicit radial phase subsequences in step 4. No finite angular sample is substituted for an all-mode equation.
