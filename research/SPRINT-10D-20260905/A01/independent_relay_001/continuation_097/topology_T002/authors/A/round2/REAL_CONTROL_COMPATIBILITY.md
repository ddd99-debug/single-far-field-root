# Exact finite-amplitude real-control compatibility

This is a nonlinear test for the actual six-parameter P2/P4 family. It supplies neither a root nor a derivative right inverse. All fields below are actual original-plane inner-obstacle fields, with every angular order retained.

## Real displacement and the exact complex equation

Fix any allowed inner parameters (a,alpha,beta), and put rho=16/k. This sphere is outside every inner material and strictly inside every outer material. Define

    f(eta)=U_D1(rho omega),
    H(eta)=r2(eta)-rho,
    Q_H(eta)=integral_0^1 partial_r U_D1((rho+tH(eta))omega)dt.

The physical radial segment stays in the inner exterior, and H>=0.5/k. The fundamental theorem of calculus gives the EXACT finite-amplitude equation

    F(eta)=f(eta)+H(eta)Q_H(eta).                         (R1)

In particular, wherever Q_H is nonzero, F=0 is equivalent to both

    Im(conjugate(Q_H) f)=0,
    H=-Re(conjugate(Q_H) f)/|Q_H|^2.                     (R2)

The second condition forces Re(conjugate(Q_H) f)<0. At a zero of Q_H, the correct condition is f=0; division by Q_H is not legal there. This is full nonlinear real phase and magnitude compatibility. Q_H depends on H along the entire physical segment, not just on a derivative at a proposed base. Changing any inner parameter changes the actual U_D1 in both f and Q_H.

## The complete geometric tail constraint

In the advertised outer-control family H must have the exact form

    H=(b-rho)+b gamma P2+b delta P4.                     (R3)

If H_l=(2l+1)/2 integral_(-1)^1 H(eta)P_l(eta)d_eta, the full constraints are

    H_l=0 for l not in {0,2,4},
    30/k<=H_0+rho<=31/k,
    -3/10<=H_2/(H_0+rho)<=-1/5,
    -3/20<=H_4/(H_0+rho)<=-1/10.                        (R4)

Thus even if the pointwise phase equation were solved, the real displacement recovered in(R2) must have ZERO complete Legendre tail and the stated coefficient ranges. It is not permissible to truncate that recovered function to P0/P2/P4 and keep calling it a root. Conditions(R1),(R3),(R4), including the nondivision rule at Q_H=0, are necessary and sufficient for the outer wall to be an actual zero wall for this fixed actual inner solve. They are not independently selectable equations for complex Green loads.

A real radial displacement is a legal real shape displacement: on a positive smooth radial graph, omega.nu>0, so its normal component is real and nonzero wherever the radial displacement is nonzero. No independent complex normal control is being hidden in this parameterization. No infinite analytic shape tail has been introduced; doing so would change(R4) and require a separate nonlinear range theorem that is not available here.

## Full response and radial-integral tail

The plane part of f and Q_H is kept exact. Set R1=13.05/k, R3=44.95/k and q=R1/rho=261/320<1, and define

    C_r=A_max Q_max/(4pi rho) exp[(kR1)^2/6+kR3].

These are the same actual compact-family area and conormal bounds justified in PROOF Section3. Each scattered term in the all-order expansion is bounded by C_r q^l throughout rho<=r<=R3. The exact recurrence

    (h_l^(1))'(z)=(l/z)h_l^(1)(z)-h_(l+1)^(1)(z)

and the finite-polynomial estimate in PROOF Section3 yield

    |partial_r h_l^(1)(kr)|
       <=[(3l+1)/r] (2l-1)!! (kr)^(-l-1) exp(kr).

After the same double-factorial cancellation with the actual B_l, the radial derivative's l-th scattered term is at most

    (C_r/rho)(3l+1)q^l.

Integration over t in Q_H preserves this bound. Therefore the omitted scattered terms l>N obey

    ||tail_N Q_H||_infinity
      <=(C_r/rho) q^(N+1)
           [(3N+4)/(1-q)+3q/(1-q)^2].                  (R5)

Also ||tail_N f||_infinity<=C_r q^(N+1)/(1-q). The recurrence follows by differentiating the exact finite Hankel polynomials already supplied, so it introduces no unexamined theorem. Angular derivatives on a smaller fluid collar follow from the convergent series and interior estimates, as in PROOF Section3.

These are genuine complete forward bounds at the chosen finite amplitudes. They make(R1)-(R4) mathematically defined and control their evaluation. There is no established positive lower bound on |Q_H| for the full family, no solved phase equation, and no proved zero-tail displacement. The bounds therefore do not establish a real-control inverse, a nonlinear degree, a near-root, or an actual matched seed. The failed analytic-start step and the subsequent centered-sphere bypass test are recorded separately.
