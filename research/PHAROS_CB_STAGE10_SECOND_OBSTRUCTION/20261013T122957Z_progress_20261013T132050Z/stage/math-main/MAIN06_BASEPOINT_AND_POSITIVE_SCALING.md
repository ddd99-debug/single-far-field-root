# Main06 — basepoint normalization of the complete second period

Stage10 main derivation. UNVERIFIED new interface; uses the accepted full first row and Main01's proposed second-row descent. It does not replace the complete B formula.

Change only the marked origin on the same oriented curve from0 to b. Keep the actual frame and walls fixed. Since psi(L)=0, write psi_b(s)=psi(s)-psi(b). Then

    w_b=e^(-2psi(b))w,
    h_j^b=a_j h_j,
    a_j=sqrt(|tau(b)|/|tau(0)|) exp((j+1)psi(b)).

Each a_j is a positive constant in s. The full finite normalized column with origin n and basepoint b has leading a_n h_n H_n. The forced first-row primitive satisfies

    z_n^b(0;s)=a_n z_n^0(0;s)
          +a_n c_n h_(n+2)(s) int_0^b (w/tau)F_n.

The second term is an integration-constant shift with its entire forced descendants; it is not dropped. Main01 shows that its second period vanishes on D0. Further canonical representative changes contribute only L_(n+4)chi, with zero period. Thus, using the NEW denominator a_(n+4)c_(n+4,1)h_(n+4),

    Theta_n^b = (a_n/a_(n+4)) Theta_n^0
               =e^(-4psi(b)) Theta_n^0.

The factor is positive and independent of n. Consequently

    J7^b=e^(-4psi(b))J7^0,
    B_n^(2),b=e^(-4psi(b))B_n^(2),0.

Every denominator-cleared polynomial coefficient scales by the same positive factor. The shifted-coefficient monotonicity H2 is invariant. In H2_dom, sigma and R are unchanged, C scales by that factor, and so does J7; its inequality is invariant too. The prescribed basepoint remains part of each finite formula, but the exclusion conditions are not artifacts of its choice.

This argument also explains why a change in the first forced primitive's lower limit cannot be handled by merely setting its arbitrary constant to zero twice: the resulting nonzero difference must be propagated before its period is removed by the already-paid D0 relation.

Dimensional check: n and all clearing factors are dimensionless; f_(i,7) has length degree -6, while ds/tau has length degree2. Thus J7, B2, every polynomial coefficient and C have length degree -4; the threshold C/d(2) is dimensionally compatible with J7. R uses ratios of same-unit coefficients and is dimensionless. No k-dependent source contribution has been removed to obtain this scaling.
