# Author C first concrete return

Current T035, same J034/v1. AUTHOR_RESEARCH; no review acceptance. Requested dispatch is gpt-6-astra / ultra, fork_context=false; backend UNKNOWN. No descendants.

The exact inner ellipsoid is x^T A x<1, A=diag(4/9,4/9,4/25). Its sphere parametrization is X(omega)=(3 omega1/2,3 omega2/2,5 omega3/2). Put R=25-16 omega3^2. The real rigid transverse normal speed is

    eta=e1.nu=5 omega1/sqrt(R).

At fixed base normal foot, the translated surface's second normal-graph acceleration is

    b=-II(e1-eta nu,e1-eta nu)
     =-(10/3)R^(-1/2)+(250/3)omega1^2 R^(-3/2)
                      +480 omega1^2 omega3^2 R^(-5/2).

In particular -10/9<=b<=0; the lower endpoint is attained at either pole. This is the rigid path's acceleration, not zero as for a straight normal graph.

For a fully specified strong norm, use the six sphere graph charts solving omega_i=+/-sqrt(1-u^2-v^2) on u^2+v^2<=3/4, and their compositions with X. Define the norm as the maximum over charts of the SUM of sup norms of all mixed derivatives of orders 0 through 6 plus the SUM of the order-6 Holder-1/2 seminorms, with Euclidean chart distance. A conservative fully explicit upper bound is

    C_eta = 3 sum_(m=0)^6 (m+1)m!16^m +42*7!*16^7.

Proof: each chart and eta extends holomorphically to every complex coordinate polydisc of radius 1/16 about its real chart domain; all three coordinates have modulus<=9/8, |25-16 omega3^2|>=19/4, hence |eta|<3. Cauchy bounds give 3 alpha!16^|alpha|. The convex chart disc has diameter sqrt(3), so its sixth derivative Holder seminorm is at most twice the largest seventh partial derivative. Full detail and exact integer will follow. This explicit atlas convention resolves an otherwise unspecified C^{6,1/2} norm; no numerical equivalence to another convention is claimed without its definition.

Uniform exact rigid geometry for |tau|<=1: D1+tau e1 is contained in B_(7/2)(0), whereas D2 contains B_(4 sqrt(2))(0). Separation is at least 4 sqrt(2)-7/2>0. Reach of the inner wall is 9/10, preserved by translation. B_(1/2)(5e3) remains inside D2 and outside every translated D1, witnessing differentness. Whole boundaries, own exteriors, and ball topology are unchanged. The finite path is rigid; only its local normal-graph description is used for b.

First unpaid actual-field input: certified ordinary output coefficients a_jl (including both interface rows N-1,N) and an actual numerical full-tail upper bound epsilon_j,N. Neither T025's existential fixed-body constants nor the optional outgoing-series proposal supplies those enclosures. Geometry does not decide the sign of Theta.

An immediate certificate interface is

    K4 <= (3*pi/4) sqrt((sum_(l<=N)|a_1l|^2+epsilon_1,N^2)
                       (sum_(l<=N)|a_2l|^2+epsilon_2,N^2)).

This has no unknown operator constant, but cannot yet be labelled numerically paid. A sharper weighted coefficient interface and normalization-risk audit follow separately.
