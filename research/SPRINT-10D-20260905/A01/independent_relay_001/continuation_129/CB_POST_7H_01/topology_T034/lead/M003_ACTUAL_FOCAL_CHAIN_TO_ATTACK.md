# M003 — sharpened actual-source support chain, not yet a theorem

Same J034/v1, normalized f=2. This is a concrete direct-proof plan with some exact source calculations and identified missing analytic lemmas. It is NOT a carrying proof, accepted result or demand to assume the lemmas.

Write eta_n=I_n(1)/S_n(1), epsilon_n=(-1)^n, and B_n for the logarithmic coefficient of H_n at xi=1 (not the nonlinear budget). From the old exact Wronskian,

    eta_n B_n=-epsilon_n,
    H_n-epsilon_n conjugate(H_n)=i f eta_n P_n,
    eta_n^*=epsilon_n eta_n.

The old proof supplies |B_n/H_n(a)|<=poly(n)exp(C_a n), |P_n(a)|<=poly(n)exp(C_a n), and eta_n decays faster than every fixed exponential. These are FULL fixed-body statements, not new real inverse bounds.

For Q_a=M_a q_a with Q_an=2 epsilon_n S_n(1)/[(a^2-1)H_n(a)], set E_a=Q_a^*-Q_a,-. For the actual adjoint A_a=M_a a_a, A_an=4pi g_n/[(a^2-1)H_n(a)]. Exact coefficient algebra gives

    (A_an/eta_n)=-4pi epsilon_n g_n (B_n/H_n(a))/(a^2-1),
    (E_an/eta_n)=2i f epsilon_n S_n(1)P_n(a)
                       /[(a^2-1)|H_n(a)|^2].                 (M3.1)

Both sequences decay faster than every fixed exponential for the SAME actual g of the pair: the complete prolate source representation supplies that property for g_n, and 1/H_n=eta_n (B_n/H_n)/(-epsilon_n). No two incident densities were selected freely.

Through int exp(if z t)S_n(t)dt=eta_n S_n(z), (M3.1) suggests E_a and A_a are Fourier transforms of analytic densities supported on[-1,1]. Interior analyticity follows by the exact old angular ODE and exponential-in-n bounds on fixed complex interior neighborhoods. Uniform analyticity THROUGH BOTH endpoints must be proved, not inferred from C-infinity: the Taylor recurrence at z=1 for S=sum c_r(z-1)^r is

    2(r+1)^2 c_(r+1)
      =[lambda_n-f^2-r(r+1)]c_r-2f^2 c_(r-1)-f^2 c_(r-2).

A suitable exponential-in-n majorant on a fixed disk, then propagation, would pay the endpoint premise. It is currently a proof obligation.

If real whole-wall stationarity holds, Q A+Q^* A^*=0 without dividing at zeros. With E=Q^*-Q_- the same exact elimination as M001 yields

    Q [A A_- - A^* A_-^*]
       =-E A^* A_- + E_- A^* A_-^*.                        (M3.2)

Under the proposed analytic-density conclusion, the bracket is a Fourier transform of a continuous, even, piecewise analytic convolution density with possible interior knot0 and endpoints +/-2. If it is nonzero, analyticity on each open half interval would force its support to be exactly[-2,2]. The right side is supported in[-3,3] in the same scaled Fourier variable. This is an actual-source improvement over a mere order bound ONLY IF all following steps close.

1. Entire division: Q=F/bracket has finite exponential type (a Jensen/Poisson quotient bound is available). To conclude Q is the Fourier transform of a compactly supported DISTRIBUTION also requires polynomial real-axis growth. A possible direct proof uses finite-order nonflat endpoint/knot asymptotics of the analytic bracket density: on two suitably chosen horizontal lines its leading finite exponential polynomial has a dominant term, giving a polynomial lower bound. Then a strip maximum principle bounds Q polynomially on the real axis. Every cancellation and common zero must be checked.
2. Support subtraction: compact convolution with a nonflat analytic kernel endpoint cannot erase the first/last support of a distribution. This may be proved locally by differentiating the finite-order kernel to an invertible Volterra operator, rather than importing an unchecked general Titchmarsh theorem. It would force Q's density support inside[-1,1].
3. Contradict that support for the ACTUAL Q_a: any compact finite-order distribution there has spheroidal coefficients Q_an/eta_n of at most polynomial growth, because all endpoint derivatives of S_n have polynomial n bounds. But Q_an/eta_n=-2 S_n(1)(B_n/H_n(a))/(a^2-1). A lower exponential bound for |B_n/H_n(a)| is needed; the old upper bound alone does NOT give it.

A promising real fixed-body way to pay step3 is the ordinary exterior DtN Gårding estimate. In the exact separated trace pairing it would yield Re[H_n'(a)/H_n(a)]<=-c_a n+C_a. With positive high-n P_n and P_n' on[1,a], the Wronskian

    B_n/H_n(a)=(a^2-1)[P_n(a)H_n'(a)/H_n(a)-P_n'(a)]/2

then gives exponential growth, using the already proved Legendre comparison for P_n(a). This is a REAL high-frequency forward estimate on this fixed actual body; no critical analytic-width or real matching inverse is claimed. Its full proof/hypotheses must be supplied.

If the bracket instead vanishes, elimination gives Q Q_-=Q^* Q_-^*. Unlike the sphere proof, a strict signed moment for this actual prolate normal is NOT already available. Thus even success of steps1–3 leaves this distinct branch to analyze by an actual source-specific sign or support argument; do not conceal it. A geometric or flux identity alone might be automatic. This last branch is especially important for C to attack.

This plan must not be frozen as a conditional theorem. Its value is an exact sequence of nonautomatic tests on the same actual source, with a named failure point if any premise fails. No arbitrary Fourier density is a physical counterexample. No new near-root, protected range or CB exclusion follows yet.
