# C140 coordinator derivation for author attack — not accepted

This is a new concrete estimate proposal, not a historical theorem or review. Check every inequality independently and incorporate only what survives. It addresses P1; it does not prove P2 or T_pro.

Let L be the zonal Legendre operator, V=kappa^2 eta^2, A=L+V, lambda_n in [n(n+1),n(n+1)+kappa^2], and normalized real S_n. Let P_m be orthogonal projection onto polynomials of degree <=m in L2(-1,1). Multiplication V has degree bandwidth 2 and norm <=kappa^2. If lambda_n>m(m+1)+kappa^2, the exact eigen-equation gives

    P_m S_n = -(P_m A P_m-lambda_n)^(-1) P_m V (P_(m+2)-P_m) S_n,
    ||P_m S_n|| <= kappa^2/[lambda_n-m(m+1)-kappa^2] ||P_(m+2)S_n||.

Take n>=max(16,4 kappa), m=floor(n/2), J=floor(n/8). For each iteration index m+2j, 0<=j<J, it is <=3n/4, so the denominator is >=n^2/4 (check the harmless integer rounding). Thus

    ||P_m S_n|| <= (4 kappa^2/n^2)^J.

For h(eta)=exp(i kappa xi0 eta), ||h||=sqrt(2). The degree m Taylor polynomial yields

    ||(1-P_m)h|| <= sqrt(2) exp(t0) t0^(m+1)/(m+1)!,  t0=kappa xi0.

Therefore the ACTUAL I_n(xi0)=integral h S_n obeys

    |I_n(xi0)| <= sqrt(2)(4 kappa^2/n^2)^floor(n/8)
                 +sqrt(2) exp(t0) t0^(floor(n/2)+1)/(floor(n/2)+1)!.

This weaker-than-optimal superexponential estimate already beats exp(C_K n) times every fixed polynomial. It avoids assuming a singular-value ordering for the finite Fourier operator or dividing by I_n.

For the normalized outgoing radial solution Q_n(xi)=R_n^+(xi)/R_n^+(xi0), one route to its initial derivative is the fixed ACTUAL exterior DtN map. The separated field Q_n S_n is the physical outgoing solution with boundary datum S_n, by the radial flux/no-zero assertion, smooth poles and fixed-domain uniqueness. Its physical normal derivative is chi(eta) Q'_n(xi0) S_n, where chi=f^(-1)sqrt((xi0^2-1)/(xi0^2-eta^2)) is positive bounded above/below. Fixed smooth-boundary DtN:H1->L2 and the angular energy bound give

    |Q'_n(xi0)| <= C_(k,f,xi0) sqrt(1+lambda_n) <= C'_(k,f,xi0)(n+1).

The constant here is an independent fixed-domain forward-operator norm and explicit fixed metric factors, not the unknown target full-sum norm or a uniform-over-geometries assertion. Check that the actual foundation supplied in C048 suffices or give a complete fixed-boundary proof. This finite constant can support summability; it cannot by itself supply the later global two-phase growth estimate.

On a fixed finite collection of paths avoiding +/-1, scale the radial first-order state as (Q_n,Q'_n/(n+1)). Its matrix norm is <=C_path(n+1), so propagation costs exp(C_path(n+1)), with initial norm bounded above independently of n. Cauchy estimates add fixed derivative factors. On a simply connected branch domain containing xi>1, this gives an explicit compact exponential-in-n radial bound.

Similarly S_n is regular at both +/-1, and its angular ODE has no other finite singularities. Prove its entire continuation from the regular local solutions, not from smoothness alone. Interior H1/H2 estimates at eta=0 give only polynomial-in-n initial data; the scaled ODE along finite paths away from +/-1 gives exp(C_K n) bounds. Maximum modulus on small circles around the removable regular singularities extends these estimates to every compact angular set, and Cauchy bounds give derivatives.

Combining these bounds with the displayed I_n estimate gives a concrete summable B4 bound on compact product sets. Full physical identification can use convergence of the plane trace in every Sobolev norm plus the fixed exterior Poisson operator: each finite sum is its actual outgoing response, the boundary series converges, and the local normal-convergent sum must equal that physical limit. This also preserves the complete outgoing tail; local PDE convergence alone would not prove radiation.

For real x off Sigma, xi(x),eta(x) are real analytic even on the exterior parts of the axis, because the distance singularities are only the focal endpoints, already excluded. The coordinate PDE extends across the axis by analyticity. This supplies a potential P1 proof without pointwise polar-coordinate division.

Unpaid: single-valued continuation to C\[-1,1] rather than a half-line cut; global normalized outgoing growth uniform as |xi| grows; the exact sharp companion; all phase/end arguments needed for P2. Do not silently promote any of these from the P1 estimate.
