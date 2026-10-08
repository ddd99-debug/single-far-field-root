# Direct endpoint test for the distribution step in005

This supplement removes any need to invoke an implicit extension-of-jets theorem in005 section7. It does NOT prove the uniform fixed-disk analyticity obligation in M003; the endpoint neighborhoods here shrink with n. The argument is only for the polynomial test-function bound needed against a fixed finite-order distribution supported on [-1,1].

Let N=n+1. S_n is regular analytic at t=1, with Taylor coefficients c_r, and its exact recurrence is

    2(r+1)^2 c_(r+1)=[lambda_n-c^2-r(r+1)]c_r
                        -2c^2c_(r-1)-c^2c_(r-2),

with negative subscripts zero and c=2. Put u_r=c_r/N^(2r). The min-max bound lambda_n<=n(n+1)+4<=5N^2 gives, by direct division,

    |u_(r+1)| <=5|u_r|+4|u_(r-1)|+2|u_(r-2)|.

This intentionally loose bound is valid for every r>=0,N>=1: the r(r+1) contribution divided by 2(r+1)^2N^2 is at most1/2, and all remaining displayed factors are bounded by the indicated constants. Induction yields |u_r|<=11^r|S_n(1)| (the first two steps use the zero negative coefficients). Therefore, on |t-1|<=1/(44N^2), termwise differentiation gives, for each fixed j,

    |S_n^(j)(t)|<=C_j N^(2j)|S_n(1)|,

where one may take C_j=11^j j!(4/3)^(j+1). The same estimate at -1 follows by parity. The ordinary global endpoint upper bound |S_n(1)|<=C N^2 follows from the fixed angular elliptic H2 estimate already stated in005, with unit spherical normalization. On the real interval the differentiated regular ODE gives the polynomial derivative bounds in005 directly.

Choose a smooth real cutoff chi_n equal to1 on [-1-1/(88N^2),1+1/(88N^2)] and supported in [-1-1/(44N^2),1+1/(44N^2)]. A fixed rescaled cutoff gives ||chi_n^(j)||infinity<=C_j' N^(2j). Thus

    ||chi_n S_n||_C^r(R)<=C_r'' N^(2r+2)

for every fixed r. All supports lie in one fixed compact neighborhood of [-1,1]. If rho is a compact distribution supported on [-1,1] of finite order r, then chi_n=1 near its support for each n, so

    <rho,S_n>=<rho,chi_n S_n>,
    |<rho,S_n>|<=C_rho C_r'' N^(2r+2).

This is the exact polynomial estimate used to contradict005 equation(7.1). It works for endpoint delta derivatives and general finite-order distributions alike; no uncontrolled evaluation of S_n on a FIXED exterior neighborhood is made. In particular it avoids confusing the polynomial real endpoint jets with exponential growth on a fixed complex neighborhood.

Every constant is independent of n at fixed derivative/distribution order. No physical source is prescribed by this distribution test. The preceding compact-source representation remains a hypothesis to be obtained from M003's earlier arrows, and the vanishing-bracket branch remains separate.
