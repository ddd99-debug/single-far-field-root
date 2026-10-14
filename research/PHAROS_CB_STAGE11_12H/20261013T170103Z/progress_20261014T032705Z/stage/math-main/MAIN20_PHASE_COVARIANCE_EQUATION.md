# Main20 — an actual phase-covariance equation for the separator response

Same Stage11 personal derivation, AUTHOR_UNVERIFIED. All required phase-measure/domain statements below are reconstructed in N05 but not yet accepted as a whole; this note does not use them as verified predecessors. It consumes the extra phase-specific structure rather than the arbitrary-load logical test.

Use N05's notation dA=w_phase dx, phase pushforward a(theta)dtheta, and its bounded canonical separator density psi. Thus Fsep(v)=integral psi conjugate(v)dA, and conditional expectation E_A[psi|theta]=0. Let w in H1_0(Omega) solve Lw=-Fsep using the ENTIRE eigenspace compatibility. No outer-conormal vanishing is assumed. If D Fsep=0, its forced outgoing solution supplies a particular such w, but the following identities hold for every such solution.

For any smooth ODD phase function h(theta+pi)=-h(theta), the complete zero-wall test V_h=rho h(theta) belongs to H1_0. Its nodal-sheet jump cancels by odd parity. The complete volume identity is L V_h=(h+h'')w_phase; physical wall distributions do not act on zero-trace w. Hence the two legitimate weak equations give

    Fsep(V_h)=Q(w,V_h)
             =-integral w conjugate(h+h'')dA,
    integral rho psi conjugate(h)dA
             =-integral w conjugate(h+h'')dA.             (20.1)

The integrals are well-defined: N05 pays integral|w|dA<=C||w||H1 and psi,rho are bounded. It would NOT be lawful to substitute h(theta) itself into a spatial Green formula without proving its H1 regularity. Its gradient is h' beta and may be singular at zeros. The extra rho in V_h is essential.

Define finite phase densities by disintegration, or equivalently their pushforward measures,

    b(theta)=a(theta) E_A[w|theta],
    c(theta)=a(theta) E_A[rho psi|theta].

Conditional expectation exists since the displayed functions are integrable. Equation(20.1) means, on the odd Fourier sector,

    -(b+b'')=c,
    (m^2-1)b_m=c_m,  m odd,                            (20.2)
    b_m=integral w exp(-im theta)dA,
    c_m=integral rho psi exp(-im theta)dA.

The m=+1,-1 equations are compatibility c_m=0, not denominators to invert: rho exp(±i theta)=e,conjugate(e) belong to the entire shell eigenspace annihilated by Fsep. For |m|>=3 the inverse is genuinely positive in the Fourier variable, while its complete coefficients remain correlated.

In particular E_A[psi|theta]=0 does NOT make c zero. Its exact value is the conditional covariance

    c=a Cov_A(rho,psi|theta)
     =a{E_A[rho(p-e_*)|theta]
                       -E_A[rho|theta]E_A[p-e_*|theta]},       (20.3)

where e_* is the canonical minimizing eigenfunction and covariance here is bilinear (no added conjugation). This is an explicit retained amplitude-phase correlation, not a wall term silently omitted. If a new actual-source argument made this covariance vanish, only the odd phase projection of w above modes±1 would vanish; that alone would still not force w=0 or its complete inner conormal to vanish. The remaining transverse component and both resonant modes must be retained.

For a finite odd high-mode set, (20.2) also gives the exact positive identity

    sum c_m conjugate(b_m)=sum (m^2-1)|b_m|^2.

Passing to the full high odd sector is justified when using the resulting H2 angular regularity: c is bounded because a,rho,psi are bounded, so c is L2 and b_m=c_m/(m²-1). This signs a phase projection of the response, not the entire Helmholtz energy or the physical inner return. It provides no opposite source bound by itself.

The concrete next arrow is whether the original physical source imposes a relation on the complete covariance(20.3) and the transverse response that conflicts with <K†Fsep,p>=delta_A². Merely setting the conditional mean of psi to zero, or replacing a spatial phase test by an H1 test without rho, would produce a false shortcut. No original q,r, wall, frequency or incident field has been changed.
