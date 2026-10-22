# B2 continuation02 — all even degrees now evaluated

AUTHOR/UNVERIFIED; no native submission. Same orthogonal closed-curve scope,
tau nowhere zero, no vanishing assumption on second, third or fourth wall
jets. Cubic period psi(L)=0 is retained. Put w=exp(2psi) and
N_n=(n+1)(n+3), n in 2*N.

The complete four-step row, INCLUDING W_(n+3)'s quadratic-wall boundary
terms, gives the closed degree dependence

    O_n/[n(n+3)/(n+2)] = J5 + Z + K/(2N_n),
    lambda_n = -Z-K/(2N_n).

Here J5=int w(f_(1,5)-f_(2,5))/tau. Z and K are explicit degree-independent
integrals of curve/frame, k, and all wall jets through four, printed in
PROOF(1.3)--(1.6); K here is Knew there. K includes k, both quadratic wall coefficients and the
cubic difference; it is not the old jet-zero invariant silently reused.

Carrying cancellation: the unintegrated expression is

    n L + C + R/(n+1) + (tau V'+2d V-R)/(n+3),
    L=tau[(a^2-e^2)/2]'+d(a^2-e^2), d=f_(1,3)+f_(2,3).

Multiplication by w/tau makes the n term and the residue sum full periodic
derivatives, since w'=2d w/tau. Thus Z=int w(C-f5diff)/tau,
K=4 int w R/tau, and no unevaluated R_n remains.

The complete author derivation proves: if K!=0, lambda_n is
strictly monotone for ALL even n, so at most one origin survives. If K=0,
two origins require J5+Z=0. Thus failure of EITHER scalar identity

    K=0, J5+Z=0

forces the whole compatible periodic tower to have real dimension <=1 and
excludes the physical pair. Accepted e134fee5ad2d6fa8 supplies the two actual
distinct real-phase origins; the pending finite-source packet is unused.

First unpaid implication: exclude the simultaneous zero K=J5+Z=0 for
arbitrary original orthogonal geometry, or use the NEXT forced row there.
Concrete unused next input: degree n+6 with wall jets six/seven, after the
degree n+4 inhomogeneous row is solved periodically with its free constant
retained. General X/CB remain open. No physical existence/root search.

Exact rational checks of the full all-n identity and weighted derivatives
passed under pharos compute. A separate Cartesian implementation agreed at
n=2,4,6 after detecting and correcting a missing V0 W_(n+1) contribution
to W_(n+3). That contribution cancels the apparent -ae V0 in Z's integrand;
the corrected integrand contains -ae tau^2. All carrying formulas and the
correction are in PROOF. Computation supports the written algebra and is
not native acceptance. Previous bodies and max2/34 were untouched.
