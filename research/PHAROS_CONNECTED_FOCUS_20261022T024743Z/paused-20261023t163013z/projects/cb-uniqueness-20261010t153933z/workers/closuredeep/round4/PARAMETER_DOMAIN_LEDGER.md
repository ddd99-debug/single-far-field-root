# Parameter and domain ledger

execution_backend: PHAROS. AUTHOR_UNVERIFIED.

| Quantity | Fixed before | Definition, dependence and role |
|---|---|---|
| k,d,p | geometry | Original fixed k>0, unit d, coefficient-one plane exp(ik d dot x). |
| B | a,n | Original torus, major radius 32/k, minor radius 8/k. |
| f | this round | EXACT once-selected real finite Fourier profile from accepted ac6. No reselection. |
| M | a,n | Largest azimuthal Fourier index of f; finite, >=1. |
| L,T | every derivative order | L=log(7/4), T=log(400/237), T<L. |
| sigma | a,n,j | (T+L)/2. This is a fixed substantial complex poloidal strip. |
| b_* | a,n,j | 237/(50k). Every finite coefficient continues to all G_C_b*. |
| b_h,r_h | a,n,j | 19/(4k), 1/(400k). Complete housing neighborhood, not nodewise continuation. |
| K_h | a,n,j | Dimensionless minor radius in [1899/400,3201/400]; strictly inside the continued domain. |
| D_c,E_c | n,m | Lifted rectangles |Re alpha|<L, |Im alpha-theta_c|<1/4 and D_c x (-D_c). |
| M_m | mode m | 49[1+(1+4m^2)/1296], bounds the exact scalar-gauged mode potential. |
| d_0 | mode m | 2sqrt(L^2+1/16), fixed rectangle diameter. |
| Lambda | n,m | 8d_0(7/18)=28d_0/9; deliberately nonoptimal sharp-type exponent. |
| C_j,p_j | order j | Finite full fixed-Poisson/atlas/Cauchy constants and polynomial mode powers. No uniformity in j needed. |
| u_n,g_n | actual family | Normalized Eulerian derivatives and their actual complete-wall traces. g_n satisfies S1. |
| H_n(sigma) | coefficient n | Sum of whole fixed-strip sup norms of the true azimuthal trace coefficients. Finite for each n. |
| R_trace | all n | limsup H_n(sigma)^(1/n); finiteness is OPEN for actual f. |
| a_geom | n,j | Fixed ambient graph radius, inverse bound and C_b* containment, from f and reference geometry. |
| a_ext | n,j | Fixed small complex disk for the actual complete outgoing weak inverse, preserving the original load. |
| a_* | only conditionally | Any positive value below half min(a_geom,a_ext,exp(-Lambda M)/A), if H_n<=C_A A^n is proved. |

No parameter n here is a quadrature design index or a thin-channel
scale: n is Taylor order only. No physical h or design is selected,
changed, retuned, or sent to zero. No source or routing cost is inferred.

The conditional mixed-derivative majorant is a fixed geometric-series
moment, sum n^(p_j+l) q^n with q=a_*Aexp(Lambda M)<1. It is NOT an
unconditional bound on the actual nonlinear family. A smaller a pays
the finite azimuthal bandwidth M only AFTER R_trace is finite.

Product-domain scope: the finite-jet Carleton construction is global
on E_c; the SHARP exponential-in-|m| estimate is restricted to the
aligned reflection path, its ordered triangles, first field derivatives,
and a common complex neighborhood in the two aligned parameters.
The prior exp(Cm^2) arbitrary-product majorant is not falsely promoted.

Source dependence: g_1=-f q_B is the actual shape datum. Auxiliary
Dirichlet lifts are analytical devices, removed and restored exactly.
No auxiliary conormal, new incident field, affine field transport or
free physical source is substituted for the original solve.
