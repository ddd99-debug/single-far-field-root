# Independent audit of the frozen finite multi-window candidate

Date: 2026-09-08. Independent author-side audit; no native verifier or publication.

Reviewed frozen v1: continuation_004/multi_window_attack/STATEMENT_PROOF.md, triangle_axis_certificate.py, and triangle_axis_certificate.json. The source files were not modified. The scope is the auxiliary Poisson model, not a physical equal-far-field counterexample.

## Disposition and pre-submission definition repair

No substantive counterexample or mathematical failure was found in the four-point construction, finite-source exclusions, or regular-triangle axis-intersection obstruction. The certificate replays successfully and reproduces every saved JSON field exactly.

One literal definition should be repaired before submission: section 5.2 writes S_2 as a sum over all l at R = R_*. Its l = 1 term formally contains j_1(a)/j_1(R_*) = 0/0 multiplied by P_1''(0) = 0. The intended value is unambiguous from the preceding parity discussion and from the code, but the all-degree expression itself is undefined at the pole. Define S_2 explicitly by the sum over even l >= 2, or as the removable limit from nonresonant R. Restricting the displayed B_R sum to even l >= 2 as well keeps the pole removal explicit. Parent has been informed and plans a new version; this audit does not alter the frozen source.

A minor wording distinction: the program evaluates an exact rational formula for the geometric tail using outward-rounded Arb arithmetic. It does not execute that whole tail calculation in exact Fraction arithmetic. This has no adverse effect on enclosure validity. An independent exact-Fraction evaluation of the same tail formula was also performed in this audit and agreed with the reported bound.

## 1. Complete scopes

The coefficient phases are free in the four-point and triangle examples. The candidate correctly declines to infer physical aperture realizability from them. The finite-source spherical and centered-axis exclusions do hold for all complex coefficients with at least one active source and require no non-co-phase condition.

The four-point odd-reflection field is nonzero by distributional-trace independence and vanishes on the complete equatorial disk. Each half-ball contains nonzero points, since otherwise analyticity would make the field identically zero. The complement of its zero set is therefore disconnected. This is a counterexample to a blanket no-patch or connected-complement extension, not a compact closed-surface construction.

The spherical exclusion permits any center p with the closed inner ball contained in B_R. A zero trace on that sphere leaves only finitely many regular spherical-wave degrees. Each corresponding wave extends to an entire Helmholtz solution; continuation would identify the finite atomic outer trace with a smooth trace, which is impossible. The centrifugal energy inequality is sufficient to bound the allowed degrees. No claim about nonspherical surfaces follows.

The triangle theorem excludes C2 zero-surface patches meeting a fixed interior segment of the specified axis. Its consequence for a bounded smooth domain intersecting that axis follows by taking an endpoint of an interval in the domain's intersection with the axis. A nearby positive radial graph around S_a necessarily meets the axis and is covered. Off-axis domains and arbitrary coefficient choices remain outside this argument, as stated.

## 2. Finite-N distribution-trace obstruction

The kernel normalization gives delta_(q_j) with respect to surface measure on S_R. For a radial trace, the fixed-l ratios tend to one. The large-l power series gives a uniform bound in an inner collar, and smooth test-function harmonic coefficients decay faster than powers. Thus dominated summation proves the stated distributional trace. Distinct atoms are linearly independent, so the field cannot vanish identically.

The rough-domain H1_0 step in section 4 is valid. Since closure(Omega) is compact in B_R, the field and its gradient are bounded on a neighborhood of that closure. For x in Omega, a nearest complement point belongs to the boundary, so the zero trace yields |F(x)| <= L dist(x,Omega^c). A Lipschitz distance cutoff, zero at distance <= h and one at distance >= 2h, gives compactly supported H1 functions in Omega. The extra derivative is bounded by 2L in the inner strip. That strip has volume tending to zero: every interior point has positive distance from the complement. This is true even if the boundary has positive measure. The approximants consequently converge in H1 and can be mollified inside Omega. No smoothness or connectedness of Omega is needed.

Testing the weak equation by F proves the Dirichlet energy identity. Rotational invariance preserves H1_0(Omega), the Laplacian, and the energy. Its m-th angular component satisfies

    k^2 ||F_m||_2^2 = ||grad F_m||_2^2
                     >= m^2 integral |F_m|^2/rho^2
                     >= (m^2/R^2) ||F_m||_2^2.

Thus all |m| > kR vanish. Fourier reconstruction gives P(L)F = 0 on Omega; analyticity extends this identity to B_R. Since the axis passes through the outer center, the same angular operator acts on every radial trace, and it commutes with the distributional limit. Hence P(L)mu = 0 on S_R.

At an off-axis atom, an orbit chart has L = partial_s. The leading term of the monic polynomial P(L) applied to that atom is a nonzero derivative of order deg P. Test with a cutoff times s^(deg P), centered at the atom: every lower-order derivative vanishes and the highest one does not. A chart containing no other source prevents cancellation by other atoms. Therefore every active atom must be a fixed point of the rotation, and there are only two such points on S_R.

This establishes exactly the centered-axis theorem. The proof does not extend to offset axes, since they do not preserve S_R and their generator does not commute with this radial trace. The source explicitly retains that limitation.

## 3. Triangle transverse coefficients and the analytic bridge

With c_j = exp(i phi_j), the linear angular sum is (3/2)(x+i y), and the quadratic angular sum is (3/4)(x-i y)^2. Multiplying the latter by the Taylor factor 1/2 gives the displayed coefficient 3/(32 pi R^2 z^2). The constant angular term and its radial variation cancel because sum c_j = 0. Hence

    F_R = A_R(z) w + B_R(z) conjugate(w)^2 + O(|w|^3)

has the stated coefficients and real A_R, B_R. Odd degrees contribute to A_R; even degrees at least two contribute to B_R. These expressions extend evenly across z = 0 using the regular spherical-Bessel power series.

The degree-one term in A_R is exactly

    [9/(8 pi R^2)] j_1(z)/[z j_1(R)].

Removing it leaves a series smooth jointly in R and z on a neighborhood of every fixed compact |z| <= s < R_*. Only finitely many low-degree denominators need separation from zero; the certified checks supply this at R_*, and continuity supplies a neighborhood. For high degrees, the spherical-Bessel power series bounds give a geometric ratio on that compact set. Derivatives introduce only polynomial factors in the degree, still summable geometrically. This proves the claimed C1 convergence, and indeed convergence of any fixed derivative order, after multiplication by j_1(R).

The normalized limit j_1(z)/z is nonzero at zero and has only the two simple zeros +/-a in (-R_*,R_*). Compactness excludes zeros of A_R outside chosen small neighborhoods of these points. Inside those neighborhoods, C1 convergence keeps the derivative nonzero, so every remaining zero is simple. The even-degree B_R series has no degree-one pole and extends continuously, with derivatives, through R = R_*. Its certified nonzero value at (R_*,a), and evenness at -a, therefore imply B_R != 0 at all the nearby A_R zeros. No numerical estimate uniform over all R or all z is required; ordinary compactness and continuity supply a sufficiently small neighborhood for each fixed s.

At a zero of A_R, the full three-variable second-order Taylor polynomial is

    P = A' t x + B(x^2-y^2),
    Q = A' t y - 2Bxy,

with nonzero real A' and B. Q has precisely the two real linear factors y and A't-2Bx. Neither divides P: setting y=0 leaves x(A't+Bx), and setting t=2Bx/A' leaves B(3x^2-y^2). Thus P and Q have no common real linear factor.

An embedded C2 zero surface would make both quadratic forms vanish on its tangent plane. Each polynomial vanishing on that plane is divisible by its defining real linear form, yielding the excluded common factor. At points where A_R != 0, the real derivative already has rank two, which excludes a two-dimensional tangent plane. These arguments make no symmetry assumption on the hypothetical surface.

## 4. Certificate audit and actual replay

The frozen hashes match FREEZE_MANIFEST.json:

- STATEMENT_PROOF.md: 766a241c098b24d605574acd7a1e67c27fa2ecd7a8638b7c4b244945850e7e90
- triangle_axis_certificate.py: 003412aaddef21feae055bf4b5b4b78deb47ee4be75cc291c2d57dfcbbce548a
- triangle_axis_certificate.json: cc171181efbfb7380b35571444c92176a0d6e881ec9eb4a5b67f74ca6356cdeb

The script's computation was replayed in memory using the already installed executable

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe

with its JSON-writing suffix omitted. No frozen file was overwritten. All assertions passed, and every report field, including versions and interval strings, matched the saved JSON exactly.

The root brackets are exact rational bisection brackets. Their widths independently check as (1/5) 2^-180 and (1/10) 2^-180. The monotonicity checks for sin z - z cos z give unique enclosed roots. The even finite terms use exact rational Legendre coefficients and rigorous Arb Bessel enclosures, with every denominator checked away from zero. Low-degree nonresonance and 72 > R_*^2 are explicitly verified.

For l >= 101, the alternating spherical-Bessel series has decreasing term magnitudes. Its factor S_l(z) lies between 1-z^2/[2(2l+3)] and 1. Consequently the ratio is positive and bounded by C q^l, with the stated rational endpoint choices. The Legendre identity P_l''(0) = -l(l+1)P_l(0) and |P_l(0)| <= 1 give the absolute tail majorant.

Expanding (2l+1)l(l+1) at l=M+t gives coefficients

    2M^3+3M^2+M,  6M^2+6M+1,  6M+3,  2,

exactly as in the code. The geometric moments are correct. An independent exact-Fraction evaluation from the JSON endpoints produced

    1.03833296800833866077380407452485404539951280081782959280293e-17,

which is strictly below 1.039e-17 and lies in the reported Arb enclosure. Adding a symmetric interval with an outward upper radius therefore bounds the entire omitted tail. The reproduced enclosures are

    S_2: [-204.1374041079744528 +/- 1.61e-17],
    B:   [-0.005055530203761867638 +/- 4.43e-22].

Both exclude zero by a large margin. This verifies an exact infinite-series coefficient conditional on the documented Arb enclosure semantics; it is not a floating-point small-residual inference.

## Final scope

After the explicit even-degree definition repair, the complete auxiliary-model statements are suitable for fresh independent verification. The original unrestricted obstacle-uniqueness goal remains unresolved. The free-coefficient constructions are not physical screen solutions, and the general nonspherical closed-zero-surface problem with neither the centered rotation condition nor the tested axis intersection remains open.
