# Independent author-side audit of the finite-azimuthal-content candidate

Date: 2026-09-08
Reviewer: independent Device A subagent, Astra/ultra
Reviewed source: `../WORKING_PROOF.md`, principally sections 3–7.
Scope: mathematical hostile audit only. No external verification verdict is asserted.

## Disposition

**No fatal mathematical defect or counterexample was located in sections 3–7.** Subject to the standard scattering facts explicitly listed in section 2, the finite-azimuthal-content theorem appears valid as stated. In particular, the three requested pressure points—zero one-sided degrees, global continuation of the resultant, and the transverse exterior flow tube—survive independent examination.

This is an author-side audit, not the requested fresh full verifier. It gives no conclusion about unrestricted single-incidence three-dimensional obstacle uniqueness. The theorem requires genuinely finite azimuthal content about an axis parallel to the incident direction; the audit supplies no reason that arbitrary physical data satisfy that hypothesis. Section 8 is outside this disposition, including its claims imported from a previous document.

## 1. The global differential decomposition is legitimate

For an enclosing ball centered at a, every rotation orbit outside the ball remains in the exterior. The Fourier projection there has the stated rotation eigenvalue: substitution in the integral gives

    U_m(Phi_t x) = exp(i m t) U_m(x),

where Phi_t is rotation about a + R d. The centered far field is indeed exp(i k omega dot a) A(omega): translating the observation point from r omega to a + r omega adds the outgoing phase exp(i k omega dot a). Thus projecting this centered far field, followed by Rellich uniqueness, eliminates every absent exterior mode.

Ordinary uniqueness of the Fourier series of the smooth periodic orbit function yields the finite identity for the actual field, not merely for its far field. Including zero is necessary because the incident plane is rotation invariant. The field U_0 cannot vanish identically: outside the ball it is the nonzero incident plane plus an outgoing O(1/r) correction.

The passage from this identity outside the ball to P(X)U = 0 throughout G uses analytic continuation of an explicitly defined analytic function. All coefficients of X are analytic and X commutes with the Helmholtz operator. The projectors Q_m(X) are local differential operators on G, so they require no globally defined action of rotations on G. Their eigenfunction identities follow either from polynomial interpolation modulo P or from analyticity and their already established exterior identities.

After removing the axis, the integer gauges are globally single valued and real analytic. If transverse coordinates are y_1, y_2 and rho = (y_1^2 + y_2^2)^(1/2), exp(i phi) = (y_1 + i y_2)/rho is globally defined there. Integer powers and their reciprocals give every needed gauge. No single-valued real angle is being asserted. Consequently b_m = exp(-i m phi) U_m is a global real-analytic function and X b_m = 0.

**Finding:** no domain-invariance assumption is smuggled into section 3.

## 2. Noninvariance does force a transverse exterior flow tube

Suppose X were tangent to every point of the compact smooth boundary. Its restriction is a smooth vector field on that boundary. Its complete boundary flow agrees with the ambient rotation flow by ordinary differential equation uniqueness. Hence the boundary is invariant under every rotation.

Boundary invariance implies D invariance. For x in D, if Phi_t x ever met the boundary, applying the inverse boundary-preserving rotation would put x on the boundary, a contradiction. The continuous orbit cannot change from D to its complement without meeting the boundary. This argument does not require D or its boundary to be connected. Therefore a noninvariant D has a boundary point q with X(q) transverse to the boundary. Such q is automatically off the axis, where X would vanish.

Here is an explicit construction of the tube, which also resolves possible concerns about merely smooth boundary regularity. Choose a small smooth boundary patch Sigma around q, still transverse to X and disjoint from the axis. The map

    F : Sigma x (-delta, delta) -> R^3,
    F(y,t) = Phi_t(y)

has invertible derivative after shrinking the patch and delta. The two tangent directions to Sigma together with X(y) span R^3. The local flow-box/inverse-function theorem therefore makes F a diffeomorphism onto an open neighborhood. Local one-sidedness and a choice of sign for t ensure that

    O = F(Sigma x (0,delta))

lies in G. Shrinking within the one-sided boundary neighborhood prevents other obstacle components from intruding. O is a nonempty three-dimensional open set, and every x = F(y,t_0) has the connected arc F(y,t), 0 < t <= t_0, in G, ending at y on the physical boundary.

For each such arc, X b_m = 0 implies that every b_m is exactly constant along it. The argument does not require derivatives of U, or the individual U_m, to extend continuously to the boundary: take the limit of the finite expression for U along the arc. Boundary continuity of U alone gives

    0 = sum_m b_m(x) exp(i m phi(y)).

The phase z = exp(i phi(y)) is a nonzero unit-circle root of L_x. Angle branches play no role, since the integer phases transform exactly under rotation.

**Finding:** every noninvariant one-sided smooth obstacle in the stated class yields the required tube. No boundary analyticity or individual mode trace assumption is missing.

## 3. The resultant continuation is global and has the needed meaning

Set K = N + M and write

    H_x(z) = sum_{m=-N}^M b_m(x) z^(N+m),
    H_x#(z) = sum_{m=-N}^M conjugate(b_m(x)) z^(M-m).

These are polynomials with fixed formal degree K for the determinant construction, even at points where their actual degree drops. For z != 0,

    H_x#(z) = z^K conjugate(H_x(1/conjugate(z))).

A unit-circle root of H_x is consequently a common root of H_x and H_x#. Its existence forces the fixed-size Sylvester determinant to vanish. This implication remains true at points of degree drop; no converse at those points is needed.

Each entry of the determinant is a b_m or its conjugate. Real analyticity, unlike complex holomorphicity, is preserved by conjugation. The determinant is thus a globally defined complex-valued real-analytic function on G minus the axis. Both its real and imaginary parts vanish on the tube O.

The claimed connectedness of G minus the axis is valid for every connected open G in R^3. Cover a path/ball chain between two off-axis points by finitely many overlapping open balls in G. Every nonempty ball intersection has off-axis points. Inside one ball, two off-axis points can be joined by two segments through a generic intermediate point: the intermediate points that make either segment meet the axis lie in at most two affine planes (or lower-dimensional subsets), so they cannot exhaust the ball. Convexity keeps the segments in the ball. Concatenating gives an off-axis path.

The real-analytic identity theorem therefore gives R = 0 throughout this domain. This is continuation of one scalar determinant and makes no assertion that roots, branches, or a meridional quotient continue globally.

At the later far points, b_-N and b_M are nonzero. When N = 0 or M = 0, one of these is b_0, which is nonzero for sufficiently large r. Hence H and H# both really have degree K and both have nonzero constant term there. At precisely those points, R = 0 implies a finite common root z != 0 by the usual resultant criterion. Its reciprocal conjugate is another root of H.

**Finding:** neither the punctured-domain topology nor possible intermediate degree drops invalidates (4.1) or its use at infinity.

## 4. Reciprocal roots: complete treatment of N = 0 and M = 0

Normalize by b_0 and write c_{m,n} = a_m + eta_{m,n}, with eta_{m,n} -> 0, so that

    L_n(z)/b_0,n = 1 + epsilon_n tau_n sum_{m != 0} c_{m,n} z^m.

This tends uniformly to 1 on every fixed compact annulus bounded away from zero. Thus no roots remain in such an annulus. Given a reciprocal-conjugate root pair, choose its member z_n with modulus at most 1. For large n the pair cannot lie on the unit circle, and the annulus observation gives z_n -> 0. Its partner q_n = 1/conjugate(z_n) tends to infinity. This choice avoids any need for a global root labeling or a further root-continuation theorem.

If N = 0, L_n/b_0,n tends to 1 at the proposed z_n -> 0, because it contains only nonnegative powers and its constant term is 1. That is impossible. Thus N > 0, and the normalized polynomial equation yields

    z_n^N = -epsilon_n tau_n (a_-N + o(1)).                 (A)

Every other term in the epsilon-weighted bracket contains a positive power of z_n, so the asserted o(1) is justified by the finite number and boundedness of the coefficients.

Likewise, put w_n = 1/q_n = conjugate(z_n). The equation for the partner, multiplied by w_n^M, is

    w_n^M + epsilon_n tau_n sum_{m != 0} c_{m,n} w_n^(M-m) = 0.

If M = 0 this equation tends to 1 at w_n -> 0, again impossible. Hence M > 0 and

    conjugate(z_n)^M = -epsilon_n tau_n (a_M + o(1)),
    z_n^M = -epsilon_n conjugate(tau_n) (conjugate(a_M) + o(1)). (B)

The nonzero extreme coefficients imply

    |z_n|^N / epsilon_n -> |a_-N| > 0,
    |z_n|^M / epsilon_n -> |a_M| > 0.

Their quotient says |z_n|^(N-M) tends to a finite nonzero number. Since |z_n| -> 0, this is possible only for N = M = L >= 1. Dividing (A) and (B) by epsilon_n and taking limits then gives

    tau a_-L = conjugate(tau) conjugate(a_L),
    tau^2 a_-L = conjugate(a_L).

This proves exactly the lemma's necessary condition, including all cases with one zero extreme index. The lemma does not assert sufficiency, and the proof does not need it.

**Finding:** the reciprocal-root lemma survives the requested degenerate-degree test. The shorter reversed-polynomial derivation above could be incorporated for clarity, but no correction of the statement is needed.

## 5. The phase contradiction uses genuinely available far points

Every retained nonzero mode is an outgoing Helmholtz solution outside the enclosing ball. If its far field were identically zero, Rellich followed by continuation would make the mode identically zero, contrary to retention. Its rotation eigenvalue writes its centered far field as exp(i m phi) a_m(theta). On 0 < theta < pi, a_m is real analytic. Restriction at phi = 0 cannot be identically zero unless the entire mode far field is zero. Its zeros are therefore isolated in this interval. A theta avoiding the zeros of the one or two nonzero extreme-mode profiles exists.

For x = a + r omega at that theta and phi = 0, the stated expansions imply b_0 != 0 for all sufficiently large r and

    b_m/b_0 = r^(-1) C^(-1) exp(i k r (1-cos(theta)))
               [a_m(theta) + O(r^(-1))],
    C = exp(i k d dot a).

The reciprocal expansion of b_0 introduces only another O(r^(-1)) error inside the brackets; its oscillation causes no difficulty. The central incident phase has modulus one, and the outgoing correction is uniformly small on this fixed ray.

Because theta is strictly between 0 and pi, k(1-cos(theta)) > 0. Its phase visits any prescribed unit tau along an unbounded sequence of positive radii. If N and M are unequal, including either zero case, any choice contradicts the necessary root condition. If N = M = L, the equation

    tau^2 a_-L(theta) = conjugate(a_L(theta))

has at most two unit-circle solutions. Choosing any other tau and taking its exact phase sequence contradicts the same condition. All far points used lie in G off the axis, all relevant extreme coefficients are nonzero there, and all resultant-to-root hypotheses therefore hold simultaneously.

**Finding:** the phase sign, normalization, and choice of polar angle are consistent. No limit exchange or uncontrolled root selection is used.

## 6. Section 7 and the precise scope of the result

With at least one nonzero mode, a noninvariant obstacle would produce the tube and hence the impossible far-point resultant identity. Thus the obstacle must be invariant. Rotating its physical solution then preserves the domain, boundary condition, incident plane, and outgoing condition. Exterior uniqueness makes the total field invariant, contradicting the retained nonzero modes.

In the remaining case XU = 0, a transverse exterior flow tube would make U constant along each boundary-ending arc and hence zero throughout the tube. Analytic continuation on connected G would force U = 0 everywhere, contradicted at infinity by its modulus-one incident plane plus O(1/r) scattering. Therefore X is tangent everywhere and the obstacle is invariant, by the geometric argument already checked.

This settles the initially axisymmetric case without using a zero-degree resultant. The converse follows from the same physical uniqueness argument for an invariant obstacle.

## Recommended action

The standalone theorem in sections 1–7 is suitable for the parent's fresh full mathematical verifier, with the expanded flow-tube and one-sided-degree arguments above available as clarification. No mathematical repair is demanded by this audit. Keep the theorem's finite-mode hypothesis explicit and keep the unrestricted original uniqueness goal marked unresolved. Do not attach section 8 to a verified statement until its imported claims have also been supplied and checked.

Reviewed WORKING_PROOF.md SHA-256: C69A7F2032BBDABD5416A8E8DD325CC1A4BC5F00E3AECE1D309A3C1651180EC8
