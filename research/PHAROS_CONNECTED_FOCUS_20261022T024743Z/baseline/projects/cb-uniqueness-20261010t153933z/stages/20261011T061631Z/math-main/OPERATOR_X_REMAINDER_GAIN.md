# One extra transverse degree for the variable remainder

Status: OPERATOR DERIVATION, UNVERIFIED. Exposed to max2 round10 FULL_FIRST_ROW.md and CORRELATED_COMPLEMENT.md; not independent reconstruction. Applies to the exact fourth/fifth-wall circular model in those notes, not general X geometry.

Use the exact flattened operator in CORRELATED_COMPLEMENT C1--C2 and its real polynomial complement G. Put
 J=k^2+kappa^2(partial_theta^2+1/4), E=R-J.
The principal normal coefficient errors vanish to order3, first normal coefficients to order2, the mixed coefficient to order5, and h-1 to order1. The entire k^2 term cancels in E. Consequently E sends order>=n to order>=n+1; GE raises order by at least3, rather than the two-degree gain of GR.

In the stated coefficient/Fourier l1 analytic norm, let hr=rho-rho'>0 and ht=tau-tau'>0. For 0<rho'<rho<=rho0<=1 and 0<=tau'<tau<=tau0, analytic coefficient multiplication and Cauchy derivative bounds give the exact uniform estimate
 ||E F||_(rho',tau')
 <= C rho' [1+ht^(-2)+rho'^2 hr^(-2)+rho'hr^(-1)
                  +rho'^4/(ht hr)] ||F||_(rho,tau).       (X1)
Every term has its stated origin: (h-1)(partial_theta^2+1/4) gives the first two terms, normal principal errors the third, first normal terms the fourth, and mixed angular-normal terms the last. Terms containing B^2 and g'' remain and are absorbed by their higher transverse orders. The constant depends on the fixed geometry and common analytic coefficient domain, not n or the truncation.

If F vanishes below n>=3, EF starts at n+1. The homogeneous estimate ||G_d||<=C_alpha/(d-1) then gives
 ||G E F||_(rho',tau')
 <= C rho'^3/(n+2)
    [1+ht^(-2)+rho'^2 hr^(-2)+rho'hr^(-1)
                     +rho'^4/(ht hr)] ||F||_(rho,tau).     (X2)
Indeed the first target degree is n+3, so every divisor d-1>=n+2; G adds two powers of rho'. Summing all homogeneous terms proves the same inequality for every finite truncation and then for convergent series by absolute summation. This proves the claimed extra transverse degree without suppressing any row or kernel.

The factorization is formally
 (I+GR)^(-1)=[I+(I+GJ)^(-1)GE]^(-1)(I+GJ)^(-1).
Estimate(X2) controls GE alone, with explicit losses; it neither bounds the first factor on fixed analytic radii nor controls its delayed Schur equations. In fact the contemporaneous UNVERIFIED CONSTANT_COMPLEMENT_WORKING.md gives an explicit arbitrary-input obstruction for this chosen G. If that proof is validated, an unrestricted analytic boundedness claim for (I+GJ)^(-1) is false. The meaningful next target is the actual correlated range together with all Schur equations, or a justified alternative complement. No target physical counterexample is involved, and no arbitrary-range inverse is assumed here.

Dependency: the full C2 operator and C3--C6 complement are unverified author derivations (their displayed calculations were read); native9186596065d1c965 supplies only the earlier finite-row geometric context. This note is not an accepted fact and adds no general uniqueness result.
