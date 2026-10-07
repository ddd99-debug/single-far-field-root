# Independent PHYSICS review: critical axisymmetric nodal return

RH_MODE=RETHLAS_ONLY. NONAUTHOR independent physical and analytic audit. This began as a hostile inspection of mutable new code, then became a complete bound review after root explicitly authorized the needed full dependencies. Earlier review verdicts and other reviewers' conclusions are not mathematical premises. No author source was edited, and no child, verifier, model session, Git, Goal, or service operation was used.

## Exact binding and selected statement

The author froze `tasks/R3/critical_cutoff/CRITICAL_AXISYMMETRIC_NODAL_PROOF.md` at SHA256 `4bdbbcf4369179582c7dbc841bb0b813567ad218830fb39bc5aff7c55c3d1be2`. I read the complete final version after the additions concerning the uniform third derivative, true nodal displacement, pinned radial row, and logarithmic-derivative sixth-order term. The following complete carrying dependencies were independently read, hash-checked, and copied into `CRITICAL_FROZEN_INPUT/`:

- R4 `NODAL_MOVING_CUTOFF_RETURN_PROOF.md`: `da26baa5e0289963fb6394a28496fcc5b8642602b2118d38f949fdc6c9282747`.
- R3 `RESONANT_SCHUR_ADDENDUM.md`: `409a03b181f0b798b91ea292cf9c0bc90dd051f0232b46cbb507c431c68b982a`.
- R6 `NODAL_FULL_TAIL_RETURN_PROOF.md`: `f58cc4ddfec017dcf1f9802e360da4ec9307513ba4d4020f6100831278e71ecf`.
- R3 exact interval script: `eb3ed2cba31b7852bcc763258c94ab0061a4c32d6a1002f03436a77cd54b2daf`.

The selected statement concerns the specified actual nested nodal obstacles for w0+epsilon W_N, with the exact degree-zero/degree-three resonant seed, positive epsilon, and the complete incidence (1-epsilon)c j0+epsilon exp(ik X dot d), c=sqrt(4pi). At the minimal cutoff D_N>=(epsilon)^(-1/2), the complete real axisymmetric shell eigenspace at k^2 is one-dimensional. The actual restored full far fields are consequently unequal, while their residual norm obeys the independent R6 upper estimate epsilon^(2-o(1)). The spectral/nonmatching conclusion is also claimed for positive sequences with N tending to infinity and epsilon D_N K_*^N tending to zero for a sufficiently large fixed K_*.

Assessment: no unsupported physical or analytic implication was found in this complete scoped theorem. It is an independently audited route exclusion, not original arbitrary-obstacle uniqueness, a full-space simplicity theorem, a quantitative lower residual bound, or proof-service verification.

## Complete reference space and the first sign

I inspected the complete Schur proof and its exact interval implementation, including outward dyadic rounding, reciprocal sign guards, integer square-root enclosures, Machin alternating-series bounds, and exact Gaunt integration. Replaying an unchanged copy in the review directory succeeded. The finite certificate excludes degrees 1,2,4,5,6; the exact degree-three determinant vanishes by the stated polynomial relation in xy and y-x. The independently checked radial energy bound excludes every degree at least 7 because y^2<56. Spherical-harmonic completeness then gives the full real reference dimension eight, with exactly two axisymmetric modes. This is not inferred from numerical eigenvalues.

The radial row of the two-wall first form vanishes by the derivative Wronskian. For m=0 in degree three, the actual Hadamard slope is minus the physical block coefficient divided by the positive radial norm G3. The certified normalized block coefficient is positive, in (165903,165904). Restoring its stated positive normalization factor preserves this sign. Hence mu0<0; the displayed normalized number is not being mistaken for an unnormalized eigenvalue derivative.

## Fixed energy and mass operators, axisymmetry, and cubic uniformity

The R4 construction retains both the energy form and the mass form on fixed H0^1. Its compact selfadjoint operator is C_f=A_f^(-1/2) B_f A_f^(-1/2), whose nonzero eigenvalues are the reciprocals of the physical Dirichlet eigenvalues. The fixed contour encloses the entire reference cluster, and the isometric transport followed by matrix inversion produces actual eigenvalues rather than reciprocal ones. The normalization E(phi)=phi/k is consistent with the fixed energy inner product. Differentiating the mass form is essential and is included.

For axisymmetric graphs, the radial collar map and all these full operators commute with rotations about d. Restricting them to the closed invariant subspace therefore retains the whole axisymmetric operator and its whole complement. The reference contour has rank two there. It is not a two-mode truncation of the deformed operator. Uniform resolvent bounds prevent another axisymmetric eigenvalue from entering the window.

All coefficient maps and inverse/contour series are analytic on one fixed C1 graph ball. On a smaller ball their third derivatives are uniformly bounded, independently of N. Taking the trace gives the stated cubic graph remainder. One physical eigenvalue remains exactly k^2 because the real nodal field is a nonzero actual shell eigenfunction; the trace excess is exactly the second axisymmetric eigenvalue's excess.

For the nodal path f(t)=t h+t^2 z+..., direct differentiation of the zero trace gives

    h=-v/q0,
    z=-h v_r/q0+h^2/r.

Here z is the coefficient of t^2, not the second derivative itself. Differentiating the nodal equation three times and once angularly uses at most four collar derivatives of v. In particular an angular chain rule also produces v_rrrr f_theta, as well as v_rrrtheta; both lie within the stipulated C4 norm. Thus the explanatory shorthand in section 3 does not weaken the bound. The denominator remains separated from zero, and the C1 third derivative is bounded by C M^3 when |t|M is small. Composing with the fixed trace expansion gives a genuine uniform error C epsilon^3 K^(3N)D_N^3. No fixed-N little-o estimate is used at a moving cutoff.

## Genuine second boundary data and both shell signs

For a high input v_n P_n, n>=10, the first spectral matrix on the full reference E vanishes by the angular degree bound six. The first physical correction of psi=f3 Y30 has boundary value rho_j v_n(r_j)P_nY30 and solves the homogeneous equation in the entire shell. Its four angular degrees n-3,n-1,n+1,n+3 are nonresonant and outside E. Solving their two-endpoint radial problems retains every radial complementary mode.

The second boundary coefficient is

    psi2=-h psi1_r-z f3'Y30-(h^2/2)f3''Y30
         =-h[psi1_r-rho_j v_n' P_nY30].

This equality uses the actual nodal z and the identities w0''=-2q0/r, f3''=-2f3'/r on each zero wall. The curvature terms cancel exactly. A straight first-order displacement with z set to zero would give the wrong leading spectral expression.

Green's identity for (-Delta-k^2)psi2=lambda2 psi gives lambda2 G3=integral psi2 partial_nu psi. The shell normal is negative radial at a and positive radial at b. The weighted two-endpoint map is therefore S_l=diag(-a^2,b^2)D_l. Its off-diagonal entries agree because r^2(j y_r-j_r y)=1/k at both endpoints. The exact numerator is

    zvec^T S_l zvec
       -sum_j sigma_j r_j^2 rho_j^2 v_n(r_j)v_n'(r_j),

summed with the actual angular weights. Independent rational Wronskian data reproduce both the weighted symmetry and this Green sign. In particular the dominant inner difference is rho_a^2 A_n^2[Lambda_l-Lambda_n], with Lambda_l=-a^2 k y_l'(x)/y_l(x). This fixes the negative sign of the eventual shift.

The radial row is not silently dropped. For a high direction, K1=0 on the entire reference E. Expanding the exact pinned eigenvector equation gives K2 e0=0, and symmetry gives the entire corresponding row zero. Polarization preserves this for all high-high coefficients. In rank two, the remaining diagonal coefficient is consequently the full trace coefficient.

## Full shell complement and asymptotics

The exact two-wall Bessel inverse is well-defined in every high angular degree. Comparing its inner unit-data solution to the decaying y_l solution introduces a reflected regular solution whose relative size is O(q^(2l)), q=a/b<1. Differentiation contributes only a fixed polynomial factor. The resulting estimates S_aa=Lambda_l+O(l q^(2l)), S_ab=O(l q^l), S_bb=O(l) are consistent with the exact Wronskian symmetry. Since the actual outer input is A_n q^(n+1)(1+O(1/n)), all omitted outer and cross-wall terms are exponentially small relative to the displayed inverse-power terms. They have been bounded, not replaced by zero.

Both physical parity factors are bounded away from zero: the relevant absolute sines are sin x and cos x with 0<x<1. Thus the actual plane coefficients yield |A_n| comparable to n D_n x^(-n-1), and |A_(n-1)/A_n|<=C/n for both parities. No favorable parity subsequence is being substituted for the source.

I checked the logarithmic derivative through the z^6 coefficient. Its exact value is 2/[(2l-1)^3(2l-3)(2l-5)], of order l^(-5), so there is no hidden l^(-3) term. The displayed z^4 term changes by O(l^(-4)) under bounded shifts; the remaining error is also O(l^(-4)). Multiplication by angular weights O(1/n) makes the total neglected contribution O(n^(-5)). The order-n^(-4) Bessel correction must be kept, as the candidate does.

## Independent exact angular computation and all source terms

My script uses full reduced rational functions of N and polynomial Euclidean gcd. It does not import the author's code or use its truncated Laurent-series algorithm. It independently obtains

    sum s g_s^2 = -2709/(512 N^4)+O(N^-5),
    sum s^2 g_s^2 = 819/(128 N)+O(N^-2),
    sum [1/(2N-1)-1/(2N+2s-1)]g_s^2
        =-819/(256 N^4)+O(N^-5).

It also reproduces every mixed coefficient for gaps 2,4,6, including the exactly zero entire principal rational function at gap 6. The reduced numerator and denominator coefficients are preserved in `CRITICAL_EXACT_OUTPUT.json`. Their degrees directly establish the cancellations through N^-3; no finite numerical samples are being extrapolated. This proves the asserted isolated high-mode bracket and supports the uniform mixed bound.

I attacked the passage to the full input separately. A high input has first correction only in degrees n+-1,n+-3. The low first-eigenvalue forcing is degree three and cannot couple to such a correction for n>6. The reference reduced resolvent is diagonal in angular degree. Boundary products paired against the degree-three mode require |n-m|<=6 and even difference. Hence high-high coefficients are banded, and a fixed low mode has only finitely many interacting neighbors.

Normalization does not introduce a hidden long-range coupling. Differentiating the physical L2 normalization pairs psi1 with psi, which vanishes for the high angular support. Orthogonality to the exact pinned radial eigenfunction gives at first order

    integral psi1 w0 + integral psi v = 0;

the moving-domain boundary term is zero because both reference functions vanish on the boundary. The second integral can be nonzero only for input degree three. Thus pinned-radial mixing is also confined to finitely many low degrees. The trace remains defined if a low first splitting happens to vanish; the same angular identities apply to its derivatives. No first-order eigenvalue source, mass normalization term, or complementary radial mode creates unbounded high-low interaction.

The top omitted diagonal n=N-1 has squared amplitude ratio O(N^-2); the first possible off-diagonal pair N,N-2 has amplitude ratio O(N^-2). Both coefficient bounds are O(N^-4). All lower terms obey the factorial ratio and fixed-band estimates. The complete rest is therefore O(A_N^2/N^6)+O(1). This justifies Q_N=-C_* A_N^2/N^4(1+O(1/N))<0 for the actual entire finite source W_N, with the stated positive C_*.

## Moving-cutoff comparison and actual full-incidence contradiction

At the minimal cutoff D_N>=epsilon^(-1/2), factorial spacing gives D_N<(2N-1)epsilon^(-1/2), and N=o(log(1/epsilon)). The uniform remainder divided by epsilon^2 A_N^2/N^4 is bounded by C epsilon^(1/2)N^3(K^3 x^2)^N, which tends to zero. The linear term is negative for positive epsilon, and the complete quadratic term is negative. Exactly one of the two axisymmetric eigenvalues remains at k^2. The optional condition epsilon D_N K_*^N tending to zero, with K_* sufficiently large to absorb all fixed polynomial and exponential constants, also makes the ratio and graph size tend to zero. Its positive-parameter restriction matters and is retained.

The geometry and the complete restored incidence are genuinely axisymmetric, so uniqueness makes the actual physical total fields axisymmetric as well. Equal full far fields would make the inner total field vanish on both whole walls. Its real and imaginary parts would then lie in the complete one-dimensional real axisymmetric eigenspace. It would have one constant real phase on the shell, hence throughout the connected inner exterior by unique continuation. But along X=r d its normalized imaginary part is epsilon sin(kr-theta)+O(1/r). The radial incidence and the outgoing scattered field contribute only O(1/r). This contradicts epsilon>0. Nonaxisymmetric shell modes need not be excluded to make this argument.

Consequently the same nodal obstacles have strictly unequal complete restored far fields. R6 independently supplies the upper rate at the critical cutoff. Neither a lower residual rate nor original arbitrary-obstacle uniqueness is established.

## Evidence, limitations, and first open arrow

All exact checks passed, and the complete reference interval certificate was replayed in `CRITICAL_REPLAY/`. An initial snapshot-write failure was a Windows long-path error before the mathematical test body; the original script and failure record are preserved. The repair used extended absolute syntax for the same workspace destination, without changing runtime or settings. The successful script, output, raw log, frozen inputs, and checksums are included in the review packet.

The actual native theorem search is preserved in `CRITICAL_SEARCH_RAW.json`. One returned second-shape formula assumes a simple eigenvalue, whereas the reference cluster here is multiple; no returned theorem was imported to bypass that difference. The mass-and-energy Riesz construction and physical second boundary calculation were independently reconstructed from the complete supplied arguments.

No correction is required by this physical audit of the bound theorem. First open original arrow: exclude or realize an arbitrary admissible coefficient-one-plane equal-data pair without the radial seed, axisymmetry, and specified nodal construction. The original target remains unresolved. No proof-service verification is claimed.

Terminal verdict: CHECKPOINT.
