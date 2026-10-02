# Real normal cost versus source-coordinate cost

## Exact source-independent geometric launch lower bound at the inspected seed

Use P_l coefficients and the analytic norms A_sigma^(1/4) on the inner wall and A_T^(1/4) on the outer wall, T=sigma+log(b/a), sigma>0. The complex norm is the real norm on real velocities. If h=sum h_j P_j, coefficient Cauchy-Schwarz gives

    |h_j| <= w_j(tau)||h||_(tau,1/4),
    w_j(tau)=sqrt((2j+1)/(4pi)) exp(-tau j)(j+1)^(-1/4).

Let N>4 and N(N+1)>b^2. Define the exact finite constants

    K_A=|gamma E_N|[w_N(sigma)+|zeta| sum_j |m_Nj| w_j(sigma)],
    K_B=|alpha|w_N(T)+|beta zeta| sum_j |m_Nj|w_j(T),

where m_Nj is the complete coefficient of P_N in P3 P_j. Only j=N-3,N-1,N+1,N+3 occur, with all admissible indices retained. These constants are exact expressions, not evaluated floating-point estimates.

At the actual seed, M partial_lambda q0=0; MR has no degree above4; and MQ1,MQ2 have degrees1,2. For ANY real solution of the full launch equation, even allowing those source-column speeds, its degree N equation is therefore

    -exp(i chi)gamma E_N[(1+zeta P3)h_A]_N
    +exp(i chi)[(alpha+beta zeta P3)h_B]_N = -f_N.

Taking absolute values gives the physical normal-cost bound

    sqrt(||h_A||_(sigma,1/4)^2+||h_B||_(T,1/4)^2)
       >= |f_N|/sqrt(K_A^2+K_B^2)>0.                         (G1)

This holds a fortiori for centered h_A. No inverse, smoothness gain, phase division or certificate is used. It is an exact lower bound for the COMPLETE actual forcing, with one coefficient as a witness. It proves real geometry is required at launch. It does not prove a launch solution exists or that its total later cost diverges; at deformed positive-t states the parameter responses generally contain infinitely many modes, so this same finite witness cannot silently be reused.

## The source-centre variable is not a wall speed

In centered coordinates the exact unknowns satisfy

    L^0 h+s MR_z+epsilon M(partial_lambda q_z)dot lambda=e,
    dot z=s/epsilon.

Costs are separately ||h|| in physical normal spaces, |s|, |dot lambda|, and any actual scaled control speeds. A bound for |dot z| alone is not a bound for ||h||. The SOURCE_SPECIFIC_ESTIMATE calculation shows why: the leading real source-centre column is a quadrature of e, and its next coefficient includes M V_+, not just a scalar amplitude derivative. No real geometry lower bound follows from a large centre coordinate without estimating the full geometric adjoint.

## The tested parameter prescription and its limit

The leading u/chi correction of SOURCE_SPECIFIC_ESTIMATE has h=s=0, dot u=1/(epsilon t Re c), dot chi=-Im c/(epsilon t Re c). Its O(z^-2) remainder is unsolved and its u budget diverges. This rejects that prescription, not all lambda selections. A parameter zero supplied by a degree argument need not admit a simple or continuous differentiable selection. A change of clock would not alter an already determined geometric variation integral; no time reparameterization is used to hide a cost.

No summable geometric upper estimate or geometric divergence theorem on a positive-t exact family has been proved by this role.
