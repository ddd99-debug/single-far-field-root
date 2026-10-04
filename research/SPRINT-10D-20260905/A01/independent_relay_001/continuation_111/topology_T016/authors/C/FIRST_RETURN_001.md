# C111 author C: first actual calculation

AUTHOR_RESEARCH, HISTORY_AWARE, RH_MODE=RETHLAS_ONLY. Requested model/effort gpt-6-astra/ultra; actual backend UNKNOWN. Same topology binding 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611. No descendants or Goal operations. This is an author calculation, not independent review.

At the exact frozen seed let T=Dstar^-1 P_high A, with physical row n+3 indexed by n. The target ell0=R22 L_row1-R12 L_row2 has support in degrees 0,...,8. For every n>=0 the unique path contributing to column n+9 of normalized row n is

    T[n,n+9] = beta (u^2+v^2) M[n+3,n+6] Im(E[n+6]) M[n+6,n+9] / Dstar[n].

Both multiplier factors are strictly positive. Im(E_l)=-phi_l(b)/|H_l(a)|^2 is nonzero for every l>=6: degree 6 uses the original finite certificate, and every l>=7 uses the original radial energy proof since b^2<49<l(l+1). Thus this displayed coefficient is nonzero for every u in the actual interval. No surrogate matrix has been used.

If psi0 is finitely supported and m is its last nonzero row, then

    (ell0-psi0 T)[m+9] = -psi0[m] T[m,m+9] != 0.

All earlier rows end strictly before m+9, and m+9>=9 exceeds ell0's support. Therefore a nonzero finite trial NEVER solves the actual adjoint equation exactly. Its real ell-infinity dual residual has norm sum_l |(ell0-psi0 T)[l]|; this last coefficient must be included. This rules out zero-tail finite adjoint closure, not a signed primal/dual certificate with an explicitly paid residual.

The m=0 multiplier product is exactly M[3,6]M[6,9]=2800/46189. The formula above is symbolic; no new radial solve or floating calculation occurred. A tiny exact rational reproduction will be saved separately.

The actual adjoint DOES lie in l1: K=I-P T has full row norm <.289 and P is the original finite-block/identity preconditioner, ||P||<5.623. Since these matrices preserve the l1 predual, ell0 sum_{j>=0} K^j P converges in l1 to ell0 T^-1. Its finite partial sums are legal trials with a controlled nonzero residual. This is an application of the existing complete contraction, not an M1 signed estimate.

The source-specific structural question C_seed(u*)!=0 remains open. The old all-regular-source separation argument does not replace evaluation on the fixed physical plane.

Tool status: lead memory_init denial is user-reported; no author memory attempt or bypass. One sanitized generic theorem search was actually called and returned `MCP tool call requires approval, but approval policy is never`; no retry or alternative-channel bypass. No external theorem is used.

First open arrow: bound an ACTUAL full-inverse source pairing sufficiently to exclude C_seed=0 at a sign-changing root. This calculation supplies a legality obstruction to incomplete adjoint trials, not that bound.

Terminal verdict: CHECKPOINT.
