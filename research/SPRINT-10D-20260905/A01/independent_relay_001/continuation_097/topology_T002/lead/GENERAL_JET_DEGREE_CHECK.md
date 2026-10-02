# Independent lead reconstruction of the four-step harmonic recurrence

This records the denominator and finite-degree boundary of the all-order identity. It is a direct reconstruction of the recurrence, not a separate physical mode truncation. The author C's exact identity and this reconstruction remain subject to independent review.

Write H_m=Re(T+iX)^m, S=T^2+X^2, h=H_(N-1)(1,1), N=2mod4. Let c=g2=b-1, d0=g3=1-3b, e=g4=-11/8+15b/2-2b^2, f=g5=15/8-35b/2+15b^2. Let D=partial_psi^2+1/4 and E=lambda+D, with each operator acting on the full coefficient to its right. Multiplication by b and psi differentiation must not be commuted.

The first harmonic coefficient and second-order decomposition are

    B1=N*c*A/2,
    W_(N+2)=q2*S*H_N+B2*H_(N+2),
    q2=-E A/[4(N+1)],
    B2=N[d0+(N-1)c^2/2]A/4.

At the next order the particular part is

    Q_(N+3)=alpha*S*H_(N+1)+beta*S^2*H_(N-1),
    alpha=(D A-E B1)/[4(N+2)], beta=D A/[8(N+1)].

The zero-wall coefficient determines

    B3=1/4{ A[N e+N(N-1)c d0+N(N-1)(N-2)c^3/12]
       +B1*N(N+1)c^2/2-2(N+2)c B2+2N c q2-4alpha+4beta }.

At order N+4 the trace of the particular solution, divided by h, is

    q4trace=-8[-E B2+D B1-3D A/4]/[4(N+3)]
                   +8[-3D A/4]/[12(N+1)].

The S^2*H_N term has zero trace on T=X; it is retained in the PDE but disappears from this trace. This explains cancellation of the fourth psi derivative, without setting that derivative to zero. The full order-N+4 wall residual divided by h is

    q4trace
    +A[N f+N(N-1)(c e+d0^2/2)+N(N-1)(N-2)c^2*d0/4]
    +B1[N(N+1)c d0+N(N+1)(N-1)c^3/6]
    -2(N+2)d0 B2+q2[2N d0+N(N+1)c^2]
    -4(N+3)c B3+c[-4alpha+4(N+1)beta].

These formulas follow from Delta(S^(s+1)H_m)=4(s+1)(m+s+1)S^s H_m, T H_m=(H_(m+1)+S H_(m-1))/2 and the actual wall Taylor substitution. For example the H_(N+s)(1,1)/h ratios for s=-4,...,4 are 0,1/2,1,1,0,-2,-4,-4,0. The coefficient at N+4 has an undetermined harmonic multiple of H_(N+4), but its wall trace is zero, so it cannot change the displayed residual.

Only factors N+1,N+2,N+3 occur in the denominators. After multiplication by their product, every coefficient of A and its psi derivatives is polynomial in N of degree at most7: the geometry Taylor contribution has degree at most4, and denominator clearing adds at most3. Psi derivatives introduce derivatives of b, but not new N denominators or higher N degrees. The proposed closed differential operator multiplied by N/[(N+1)(N+3)] has the same property. Thus exact agreement at13 distinct admissible N, together with this degree bound, proves the full coefficient identity; it does not bound the physical N or discard an angular tail.

Alternatively substitute the displayed c,d0,e,f and collect A'',A',A directly. The claimed result is N/[(N+1)(N+3)] times the general-b operator displayed in SHIFTED_CURVATURE_SIGN.md. This provides a short symbolic route independent of the Cartesian elimination used in the initial computation. All b',b'' must remain independent until the actual shifted b is inserted.
