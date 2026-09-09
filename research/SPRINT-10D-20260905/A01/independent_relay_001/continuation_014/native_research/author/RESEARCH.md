# C014 research record

RH_MODE = RETHLAS_ONLY. Allowed history: the full current input, initially empty supplied reference directory, public primary literature, and fresh work in this lane. Requested model/effort: gpt-6-astra / ultra; effective backend unverified. The preliminary judgment was appended to native memory before public proofs were read. No prior project proof or other task memory was read.

## Independently chosen method

The initial alternatives were boundary-current continuation, paired real/imaginary eigenfunctions, and exact source synthesis. The first was selected. The work was conducted directly on complete physical Dirichlet boundaries; no upper-halfspace angular-spectrum test was performed.

The current proof route is:

1. Equal far fields give a common physical field in the unbounded common exterior.
2. A distinct pair creates a bounded discrepancy with zero boundary trace.
3. On a bounded nonzero component, a global phase lift forces constant phase, by the amplitude-cutoff energy proof.
4. Constant phase on an exterior open region contradicts the coefficient-one plane wave.
5. Hence every bounded nonzero discrepancy component must have a nonzero integer phase period.

Steps 1–5 are fully derived in PROOF.md. The proposed next step, excluding these periods using the complete physical boundary and radiation conditions together, has not been justified.

## Why the initial shape-derivative route was insufficient

Formally, for a real normal speed \(h\), the outgoing first variation has trace
\[
u'[h]=-h\,q,\qquad q=\partial_\nu U.
\]
If its far field is zero, outgoing uniqueness gives \(h q=0\). The normal derivative cannot vanish on an open boundary patch: otherwise both Cauchy data would be zero there, zero-extension gives a local Helmholtz solution, and continuation contradicts the plane wave. Thus a continuous normal speed in the derivative kernel is zero. Kirsch's domain-derivative proof supplies the standard rigorous setting for this observation; its scope and assumptions are recorded in PUBLIC_SOURCES.md.

This does not prove global injectivity. The elementary map \(t\mapsto(\cos t,\sin t)\) has injective derivative everywhere and repeats its values. This example tests the abstract inference only; it is not an obstacle example. No Banach-space inverse theorem has been invoked from derivative injectivity alone.

## The phase proof was strengthened during the attempt

An initial version would have assumed a nonzero boundary derivative, a nonvanishing normalized field, and a bounded phase. Those assumptions were unnecessary. Testing \(\operatorname{div}J=0\) with
\[
\chi(|u|/\varepsilon)\arctan\theta
\]
uses compact interior support, a bounded function of the phase, and the finite total Dirichlet energy. It establishes the final lemma without regularity assumptions on the discrepancy boundary or bounds on the phase. This is why the original-class reduction does not insert obstacle topology or spectral simplicity.

## Counterexample attacks on the critical implications

The outgoing monopole in M1 has exactly the prescribed plane-wave incidence and real outgoing behavior, yet has a simple vortex ring. It falsifies the claim that those asymptotics alone imply zero phase winding. Its zero set has no complete obstacle boundary.

The standing dipole in M2 has two full analytic zero spheres, independent real and imaginary parts, and zero boundary current, yet has nonzero phase winding. It falsifies the claim that the bounded Dirichlet PDE and boundary current alone provide a phase lift. Its incidence is not the target plane wave.

These examples satisfy different proper subsets of the necessary conditions. Neither has been promoted to an obstacle counterpair. They identify the need for a theorem using the complete boundary and physical infinity conditions jointly.

## Attempted repair by a positive supersolution

Write \(U=\rho e^{i\theta}\) locally away from zeros. The real part of the Helmholtz equation gives the exact identity
\[
\Delta\rho+k^2\rho=\rho|\nabla\theta|^2\ge0.
\]
The positive-supersolution uniqueness method needs a positive real function with the opposite inequality. Substituting the physical amplitude therefore has the wrong sign, even before the zeros and the global phase obstruction are considered. The precise external lemma and the reason it needs its extra hypothesis are recorded in PUBLIC_SOURCES.md. No ambient size bound or positive supersolution is part of the original target.

## Attempted counterpair repair by moving the two zero spheres

The real standing wave \(w_0=\sin(kr)/(kr)\) has zero scattering from both \(B_{\pi/k}\) and \(B_{2\pi/k}\) for incidence \(w_0\). To try to reach the exact plane wave, use \(p_t=(1-t)w_0+t p_d\) and allow both boundaries to move.

The first boundary variations are real multiples of the real radial derivatives of \(w_0\). Hence the imaginary common field variation would have zero trace on both original spheres, but asymptotic \(\sin(kx\cdot d)+O(1/r)\). The radial energy identity kills all sufficiently large angular degrees on the shell; the remaining finite sum decays as \(1/r\). This contradicts the required asymptotic. M3 supplies the complete argument and its differentiability boundary.

Thus a natural exact auxiliary pair cannot be lifted by this smooth incidence-and-shape continuation. This is a failed construction mechanism, not a proof that all original pairs are impossible.

As a counterexample attack on overextending that conclusion, replace the target plane wave by its real part. The entire real field \((1-t)w_0+t\cos(kx\cdot d)\) has two analytic zero radial graphs by the implicit-function theorem, since \(w_0'\) is nonzero on both original spheres. The two enclosed obstacles have exactly zero scattered fields for this auxiliary incidence. M4 gives all details. Thus real perturbations really do deform the pair; the imaginary plane-wave condition is decisive in the failed original-target attempt.

## Single bounded helper

The helper independently attacked sphere normal-derivative zeros and local axial-current negativity for the actual physical plane-wave solution. Its exact result is
\[
|\partial_\nu U|\ge \frac4{31R}>0\quad(0<kR\le1/4).
\]
The report contains its full derivation, imported special-function identities and scope checks. Its finite scans found no diagnostic counterexample. All scan values remain heuristic; no rounding or truncation certificate was produced.

That helper result is not needed for the phase theorem, and neither current positivity nor normal-derivative nonvanishing has been assumed in the original-class argument. The helper was not an independent final verifier.

## First open arrow

> The physical coefficient-one incident wave, outgoing condition, and complete admissible zero boundaries exclude the bounded phase-winding discrepancy configuration in STATEMENT.md.

This is missing proof, not a demonstrated false original claim. The three exact auxiliary failures do not settle it. A physical vortex field without a complete zero boundary, a standing-wave counterpair, a local sphere estimate, and a favorable scan all leave this same original-class arrow open.
