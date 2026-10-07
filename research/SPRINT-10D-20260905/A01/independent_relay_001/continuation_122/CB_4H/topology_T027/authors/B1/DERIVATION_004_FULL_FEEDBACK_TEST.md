# B1-SHELL-TEST/v1 — one finite nondiagonal feedback attempt

Author candidate, requiring independent reconstruction. Exact object: B1-SHELL/v1 in DERIVATION_003_FROZEN_SHELL.md, with no subsequent geometry changes. This is a scoped failure of that realization attempt; it is not a CB terminal result.

## Claims and hypotheses

Claim B1-SHELL-TEST/v1: the two specified smooth solid-torus materials cannot have the same complete complex far field for the original coefficient-one plane p. Equivalently their two complete systems (SHELL-1), with their actual fixed loads b_1,b_2 and whole chamber relations, cannot reconstruct R=0 on Sigma.

The calculation uses the actual finite tunnel interval 2<z<3, not a diagonal derivative, a thin-connection limit, a finitely truncated resonator or prescribed complex loads. All return feedback, lips, caps and outside geometry stay inside the actual U_j. No sphere eigenvalue is tuned. The full transverse tail is the point of the argument.

Supporting lemmas are given first. No public-paper result is imported: the required Bessel phase estimate is derived below from its integral and ODE. Public searches were background only and are logged separately. The only reused PDE principles are exterior uniqueness and interior continuation, with their elementary harmonic-expansion/harmonic-lift proofs present in the fully read C033 source and C096 P3.

## Lemma 1: a phase bound for every positive J0 zero

Define J0(x)=sum_(r>=0)(-1)^r (x^2/4)^r/(r!)^2. Its ODE is x^2 J0''+x J0'+x^2 J0=0. Termwise integration of exp(i x cos t), with odd powers cancelling and integral cos^(2r)t dt=pi (2r)!/(2^(2r)(r!)^2), gives

    J0(x)=(1/pi) integral_0^pi exp(i x cos t) dt.      (B1)

For 0<x<=2 put z=x^2/4<=1. Alternating decreasing terms give

    J0(x)>=1-z+z^2/4-z^3/36
          >=1-z+(2/9)z^2 >0.

Thus every positive zero x exceeds 2.

For completeness the leading phase at infinity follows directly from (B1). Split the integral by smooth cutoffs near t=0, t=pi and their complement. On the complement integration by parts using (d/dt)exp(i x cos t)=-i x sin(t) exp(i x cos t) gives O(x^-1). At t=0 put u=2sin(t/2); then cos t=1-u^2/2 and dt=(1-u^2/4)^(-1/2)du. Rescale v=sqrt(x)u. The amplitude tends to one on every bounded v interval. The remaining oscillatory tail is uniformly small after first taking that interval large, by integration by parts against exp(-i v^2/2); the cutoff amplitude and its derivative are bounded and supported before u=2. The Fresnel integral is

    integral_0^infinity exp(-i v^2/2)dv
      =sqrt(pi/2) exp(-i pi/4).

One elementary evaluation is to insert exp(-epsilon v^2/2), use the Gaussian integral sqrt(pi/(2(epsilon+i))), and let epsilon decrease to zero; the same tail integration by parts identifies the oscillatory limit. The endpoint t=pi is the conjugate contribution. Applying the identical argument to the differentiated integral, whose endpoint amplitudes are +i and -i, gives

    sqrt(x) J0(x)=sqrt(2/pi) cos(x-pi/4)+o(1),
    (sqrt(x) J0(x))'=-sqrt(2/pi) sin(x-pi/4)+o(1).   (B2)

Let w=sqrt(x)J0(x), so w''+(1+1/(4x^2))w=0. The vector (w,w') never vanishes, by ODE uniqueness. Choose continuous polar coordinates w=A sin(theta), w'=A cos(theta). Direct differentiation gives

    theta'=1+sin^2(theta)/(4x^2).

By (B2), theta(x)-x tends to pi/4 modulo 2pi. Since the derivative difference is integrable away from zero, there is one integer N such that

    theta(x)=x+pi/4+2Npi
                -integral_x^infinity sin^2(theta(t))/(4t^2)dt.

At any zero x, theta(x) is an integer multiple of pi. Therefore for an integer m,

    x=pi(m-1/4)+epsilon_x,
    0<epsilon_x<1/(4x).                              (B3)

Strict inequalities follow because sin(theta) is neither identically zero nor identically of absolute value one on a tail. This derivation does not assume or need a disputed zero-index convention. Monotonic theta and (B2) also imply that the positive zeros are simple and grow linearly with their index.

## Lemma 2: the two radii have no common axisymmetric transverse eigenvalue

There is no lambda>0 with J0(lambda)=J0(3lambda/2)=0.

Indeed write x=lambda>2, y=3x/2 and apply (B3). Subtraction gives

    pi(n-3m/2+1/8)=(3/2)epsilon_x-epsilon_y.

Since n-3m/2 is a half-integer, the left side has absolute value at least pi/8. The right side has absolute value less than max(3/(8x),1/(4y))<3/16. But pi/8>3/8>3/16. Contradiction. No floating Bessel roots or finite range of eigenvalues were used.

## Lemma 3: complete two-cylinder exclusion on a finite open interval

Let U be a smooth axisymmetric solution of (Delta+1)U=0 on the finite solid fluid cylinder 0<=rho<3/2, z in I, smooth to its lateral boundary. Suppose it has zero trace on BOTH rho=1 and rho=3/2 for z in a nonempty open interval I. Then U is identically zero there.

Proof. Set b=3/2. Use the complete radial Dirichlet basis

    phi_n(rho)=J0(j_n rho/b)/(sqrt(pi) b |J1(j_n)|),
    lambda_n=(j_n/b)^2, kappa_n=sqrt(lambda_n-1)>0,

where j_n ranges over all positive J0 zeros. The normalization follows by multiplying the radial ODE by its parameter derivative and integrating, giving integral_disk J0(j_n rho/b)^2=pi b^2 J1(j_n)^2. Completeness can be obtained directly from the compact positive inverse of the radial disk Dirichlet Laplacian: the energy variational inverse is compact in radial L2, its orthonormal eigenvectors are complete, and regularity at rho=0 identifies each eigenvector with J0. No angular mode is suppressed unless axisymmetry has already been proved. Positivity kappa_n>0 follows even from j_1>2 and b=3/2.

Fix z0 and h>0 with [z0-h,z0+h] inside I. Project the actual U on every phi_n. Radial integration by parts has no lateral boundary term because U and phi_n both vanish at rho=b. Hence each coefficient solves u_n''-kappa_n^2 u_n=0. With t=z-z0,

    U(rho,z0+t)=sum_n [A_n exp(kappa_n t)
                              +B_n exp(-kappa_n t)] phi_n(rho). (B4)

Let f_n^+,f_n^- be the L2 coefficients of the actual traces at z0+h,z0-h. Solving the two scalar endpoint equations gives a constant C_h, independent of n, such that

    |A_n|+|B_n| <= C_h exp(-kappa_n h)(|f_n^+|+|f_n^-|).

The endpoint sequences are square summable. Formula (B2) at the simple zeros gives |J1(j_n)| comparable to j_n^-1/2 for large n, and the finitely many other normalizations are nonzero. Also |J0(r)|<=1 for real r by (B1). Consequently phi_n(1) grows at most polynomially while kappa_n grows linearly. Thus

    F(t)=sum_n [A_n exp(kappa_n t)+B_n exp(-kappa_n t)]phi_n(1)

converges locally uniformly on the full complex strip |Re t|<h. It represents the actual zero trace at rho=1 on a real interval; holomorphic identity implies F=0 on that strip. This complex-strip series is an auxiliary analytic expression, not an evaluation of a physical field in another material.

At t=i y it is an absolutely convergent Fourier series with distinct frequencies +kappa_n,-kappa_n and absolutely summable coefficients. Each coefficient is zero: multiply by exp(-i kappa_m y), average over -T<y<T, and let T tend to infinity. Each different frequency has zero limiting average; absolute summability justifies dominated passage through the series. The same argument extracts the negative frequency.

By Lemma 2, phi_n(1)=J0(2j_n/3)/(sqrt(pi)b|J1(j_n)|) is never zero: otherwise x=2j_n/3 and 3x/2=j_n would be simultaneous J0 zeros. Hence all A_n,B_n vanish. Completeness proves U=0 throughout a smaller cylinder, and interior continuation gives the assertion. This proof retains the entire transverse tail; a finite sum is never substituted for it.

## Short finite-support screen (not the carrying argument)

If both Cauchy traces on a tunnel disk had finite transverse support, the corresponding finitely many separated cylindrical modes extend to entire Helmholtz functions of R^3. The actual U equals that entire function V on an open tube and therefore throughout its connected exterior. V-p is entire and outgoing. Its imaginary Green flux on spheres is zero (there is no interior source), hence its full far field is zero, and Rellich plus continuation gives V=p. But V has zero trace on the tube cylinder whereas p never vanishes. Contradiction.

This makes precise why a finite-channel feedback model cannot be EXACT for this original source. Lemma 3 is stronger and supplies the actual infinite-tail test needed below.

## The finite nondiagonal device conclusion

Assume the actual complete responses of B1-SHELL/v1 satisfy R=0. Outgoing exterior uniqueness and connected continuation imply U1=U2 on the common unbounded fluid. DERIVATION_003 proves that, for this specific pair, the whole common fluid is that component, including the axis and the common disk rho<1 at 2<z<3.

The first actual total field has zero trace on its true cylindrical wall rho=1, 2<z<3. The second total field is defined and analytic on its OWN fluid cylinder rho<3/2 over the same interval. Taking the limit from the common rho<1 region therefore gives

    U2(1,z)=0, and independently U2(3/2,z)=0,
    for every 2<z<3.

Only U2 is used in 1<rho<3/2, which is its own fluid. U1 is never evaluated there. Both traces are actual zero walls or limits justified by equality in accessible common fluid.

The source and geometry are invariant under rotations around z. Rotate U2 and use exterior uniqueness to obtain exact axisymmetry. Lemma 3 now gives U2=0 on an open piece of its own finite tunnel. Unique continuation in its connected complete exterior gives U2=0 everywhere there. This contradicts U2=exp(i z)+O(1/r) at infinity.

Thus the full original-p chamber/tunnel/exterior feedback cannot close at R=0 for this exact pair, regardless of every chamber resonance, all multiple interactions and arbitrary algebraic elimination of the true port variables. An actual local pressure mismatch is forced somewhere; no lower bound on ||R|| is derived. After scaling/rotation this conclusion holds for the original fixed k,d and coefficient one.

## What this pays, and what remains open

The material is whole-connected, positive-thickness, genus one, has connected whole boundary and own exterior, is nondiagonal/nonnested, has no common exposed wall, and its exposed crossing angles pass the old C033 screen. It uses no C095 section, degree, analytic input neighborhood or finite-core inverse. The obstruction is a concrete complete-spectrum calculation on the chosen finite device, not a universal prohibition of handles or ports.

First unsupported extension: replacing the exact simultaneous straight cylindrical wall portions by jointly curved or staggered true tunnel walls while maintaining all physical feedback equations. Lemma 3 no longer applies because there is no one radial Dirichlet basis diagonalizing the common actual field. Whether such real wall changes produce a useful matching mechanism is open; no estimate or existence assertion is made.

Status: complete AUTHOR candidate for this scoped device exclusion. Its correctness and relationship to prior literature/project proofs need independent reconstruction, especially the strip/Fourier extraction and the physical common-fluid access. It is NOT_SUBMITTED to the denied verification endpoint and NOT_FORMALIZED. It neither proves nor refutes the whole CB problem.

## Reproduction

Read the exact radii in 003, check the two cylinder portions and common-fluid paths, then independently reconstruct (B1)-(B4) and the field-equality implication. There is no numerical program, parameter scan or interval computation. All inequalities are symbolic and apply to the infinite spectrum. Public-query transcripts are in PUBLIC_RETRIEVAL_001/002.json; neither is a mathematical premise.
