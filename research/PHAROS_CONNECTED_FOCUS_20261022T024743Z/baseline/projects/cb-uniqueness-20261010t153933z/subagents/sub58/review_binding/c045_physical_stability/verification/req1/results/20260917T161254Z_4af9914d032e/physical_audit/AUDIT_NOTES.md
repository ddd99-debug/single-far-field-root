# Independent audit: physical reconstruction and local zero set

Run: `20260917T161254Z_4af9914d032e`

`RH_MODE = AUDIT_RH`. Allowed visibility: the current user statement/proof and supplied artifacts, plus the required local verification skills. No prior author result, repository history, canonical state, or model consensus was used. This is a conditional subaudit, not the run's final adjudication.

## Hypotheses and dependency boundary

The target fixes every `k > 0` and every unit direction `d`; the exact decimal centers are `C = 7.898134241737266`, `M = 0.858404163805996`, and the permitted real parameter square has half-width `10^-13`. The scattered field must correspond to a coefficient-one incident plane and one obstacle consisting of two disjoint whole balls. The conclusion requires an actual zero of the full normal trace, a nonzero first latitude derivative, phase curvature greater than `3.87`, and a neighborhood of the entire critical latitude circle having no real zero off the original sphere.

This audit checks Sections 3, 4, 5 and 7 in their stated order. It assumes Sections 1 and 2 only conditionally: specifically the correct translation phases, the exact full boundary equations, full weighted-space invertibility and holomorphy, and the rigorously enclosed coefficient residuals. The arithmetic implementation and the externally cited addition theorem are being checked separately by the root lane. All consequences below are conditional on those earlier dependencies passing.

## Section 3: actual physical reconstruction

1. The weighted coefficient estimate with `tau = 1.1` is sufficient for smooth convergence on both complete real boundary spheres. For `r >= 3`, identity (4) implies `|h_l(r)/h_l(3)| <= 3/r`. It also implies `|h_(l-1)(3)| <= |h_l(3)|`: each shared positive polynomial coefficient increases with `l`, and the last coefficient is positive. Therefore the derivative recurrence `h_l' = h_(l-1) - (l+1)h_l/r` bounds one derivative by a polynomial in `l` times `3/r`; iterating gives the same property at every fixed derivative order. Legendre derivatives have polynomial growth in `l` on `[-1,1]`. Since `mu = z/r` is smooth for `r >= 3`, this includes Cartesian derivatives at the poles. Exponential coefficient decay dominates every such polynomial.

2. Consequently termwise Helmholtz differentiation is legitimate, and the exact modal boundary equations imply the whole trace is zero, including the poles. The other-center expansion is usable here conditional on the earlier translation and convergence estimates.

3. The outgoing condition is justified, not merely asserted for each finite truncation. For each fixed mode the finite Hankel formula is outgoing. Uniformly for real `r >= 3`, the derivative recurrence supplies a summable polynomial-in-`l` majorant for `r (partial_r - i) h_l(r)/h_l(3)`. Dominated convergence gives the radiation limit. Passing from a center radius to the enclosing radius produces only the usual vanishing shifted-center geometric errors, also bounded by fixed polynomials in `l`. Similarly `r exp(-ir) h_l(r)/h_l(3)` has a summable majorant for its far-field limit. The factorial decay of `1/h_l(3)` supplies the still stronger angular convergence stated in the proof.

4. The uniqueness argument has the necessary hypotheses: the exterior is connected, the Dirichlet data for a difference vanish, Green's imaginary flux annihilates its outgoing far-field norm, and its enclosing-sphere outgoing spherical expansion then vanishes term by term. Analytic continuation propagates this through the connected exterior. If the constructed scattered far field were zero, the same implication would make its scattered field zero, contradicting a nowhere-zero incident plane and the two zero boundary traces. Thus the scattered far field is nonzero, not just the scattered field.

5. For `l >= 2`, the alternating `j_l(3)` series decreases because the first ratio is `9/(4l+6) < 1` and subsequent ratios are smaller. The stated positive lower bound is valid. The low-mode enclosures are a separate arithmetic dependency. The Wronskian gives, from the exact relation `f_l j_l(3) + b_l = 0`,

   `alpha_l = b_l [h_l'(3)/h_l(3) - j_l'(3)/j_l(3)] = i b_l / [9 j_l(3) h_l(3)]`.

   This validates (15), including its sign, conditional on the upstream parity coefficients in (8).

6. The high-mode estimate is valid:

   `|kappa_l| <= (2l+1)/[3(1-9/(4l+6))] <= 2(l+1)` for `l >= 2`.

7. The complex latitude disk estimate is sound. Write `s0 = sqrt(1-M^2) > .51`. The perturbation of `mu^2-1` is at most `.005(2M+.005) < .00861`, and this disk stays in the left half-plane. The branch with positive imaginary part therefore has `|sqrt(mu^2-1)+i s0| >= s0`, giving the asserted root-variation bound `< .018`. Each endpoint `mu +/- sqrt(mu^2-1)` differs from its unit-modulus real-center endpoint by less than `.023`, which is safely below `.05`. The integral integrand is a convex combination of those endpoints, and hence `|P_l(mu)| <= 1.05^l`.

8. The weighted functional norm is at most `44` as a Euclidean-valued functional on the complex `l1` coefficient space: `2(l+1)(21/22)^l <= 44`. The low-mode `l1` bounds 16 and 8 are smaller. The total coefficient error is the sum of the even and odd weighted errors, because the combination `x_l - i y_l` and parity signs preserve these norms.

9. The subsequent error constants correctly distinguish norms. A weighted error `epsilon` gives Euclidean error at most `44 epsilon`; using complex `l1 <= 2 modulus` gives `88 epsilon`. Cauchy's first and second derivative estimates on the radius-`.005` latitude disk then give `88 epsilon/eta` and `176 epsilon/eta^2`, respectively. No missing factorial occurs in the second derivative.

10. Let `S` be the sum of the two uniform coefficient norm bounds. In fact the scalar Euclidean bound proved by the functional estimate is `|alpha| <= 44 S`, while the program sets `MF = 88 S`. Thus the stronger relation `M_true <= MF/2` is available. This slack is relevant to the finite-difference estimate in Section 4.

## Section 4: root and derivative certificate

11. The real symmetric difference approximation to `alpha_c` has Euclidean remainder at most

   `(M_true h^2/eta^3) / (1-(h/eta)^2)`.

   Complex `l1` introduces at most a factor 2. With `M_true <= MF/2` from the preceding item and `(h/eta)^2 = 4e-12`, this is less than `2 MF h^2/eta^3`, exactly the conservative quantity added by the program. Merely using the weaker written inequality `|alpha| <= MF` without its explicitly stated extra factor would leave an infinitesimal geometric-series factor unaccounted for; the proof explicitly supplies the required slack, so this is not an error or gap.

12. The normalized degree map is the real two-vector `(Re alpha, Im alpha)` multiplied by the exact inverse of the stored central real Jacobian. For `||(c-C,mu-M)||_infinity <= delta`, the constant contribution is bounded by `bn * alpha(C,M).size()`. Each Jacobian column error has componentwise bound given by its complex `l1` radius, so `bn * 2 max(dc.r,am.r) delta` is valid.

13. The total-degree-at-least-two bivariate Cauchy sum is

   `(1-s)^(-2) - 1 - 2s = 3s^2 + 4s^3 + ...`, with `s = delta/eta = 2e-11`.

   Conversion to the real-vector norm costs at most the stated factor 2. Hence `10 MF s^2` is conservative. The stored total `1.94166733955268...e-14` is strictly below `delta = 1e-13`. On the square boundary the identity displacement has infinity norm exactly `delta`, so the homotopy is zero-free there and degree 1 gives a real interior root. The negative determinant of the original central Jacobian is harmless because the normalized map uses its inverse.

14. The first-derivative variation on the square is bounded by the exact positive Cauchy majorant

   `(2 M_true/eta) [(1-s)^(-3)-1]`.

   Its leading coefficient is `6 M_true delta/eta^2`; the proof's `12 MF delta/eta^2` is conservative. For the second derivative the majorant is

   `(2 M_true/eta^2) [2(1-s)^(-4)-2]`,

   with leading coefficient `16 M_true delta/eta^3`; the proof's `64 MF delta/eta^3` is conservative. Thus the derivative balls at every root in the square are justified, provided the arithmetic balls at the center pass.

15. The supplied radius of the first-derivative ball is far smaller than its center modulus, so it excludes zero. The supplied quotient ball has imaginary lower endpoint `3.87850139355... > 3.87`. The source checks only `lower > 1`; this is weaker than the theorem's threshold but does not negate the reported stronger bound, which can be compared directly and is reproduced by the root computational lane. Tightening the source assertion to `lower > D('3.87')` would improve maintenance but is not needed for this instance.

16. Whole-sphere zero trace forces every tangential derivative to vanish. Together with `alpha(c*,mu*) = 0` this forces the full gradient to vanish. Axisymmetry supplies every point on the latitude circle. The exact parameter square gives `c* > 3` and `-1 < mu* < 1`, hence separated balls and positive latitude radius. The circle is a boundary critical circle, not an exterior regular vortex circle.

## Section 5: analytic collar and failed second wall

17. The analytic collar follows quantitatively from (3): near `r = 3`,

   `|h_l(r)/h_l(3)| <= exp(|Im r|+|r|) (3/|r|)^(l+1)`.

   Near the real latitude `mu*`, the Legendre bound has an exponential factor arbitrarily close to 1. A sufficiently small product neighborhood therefore satisfies `(3/|r|) q_leg < tau`, and the weighted coefficient estimate gives locally normal convergence. Local holomorphic choices of `r = sqrt(y dot y)` and `mu = y_z/r` are available because `r` is near 3. The other center remains away from its singularity. This constructs a real-analytic extension in genuine spatial coordinates, not just a formal radial jet. Rotation invariance makes the same neighborhood available around the entire latitude circle.

18. Division `U = (r-a) V` is legitimate since the real-analytic trace vanishes identically at `r = a` on a latitude interval. Inserting the trace into the zonal Helmholtz equation gives `U_rr = -2 alpha/a` and `V_r = -alpha/a` on the sphere.

19. Differentiating the PDE once gives on the sphere

   `U_rrr = (6/a^2 - 1) alpha - L_mu alpha/a^2`.

   At the root the first term vanishes. Since `U_rrr(a,mu*) = 3 V_rr(a,mu*)`, formula (18), including the factor `1/6` and sign, is correct.

20. With `A = alpha_mu(mu*) != 0`, the real function `Re(V/A)` has latitude derivative exactly 1 at the root. Its real-analytic implicit curve contains every nearby zero of its real part. The radial derivative is zero, so `phi'(0) = 0` and `phi(n)-mu* = O(n^2)`.

21. Along that curve, its order-`n^2` latitude-displacement contribution is real because `(V/A)_mu = 1` at the root. The mixed derivative enters only at order `n^3`. The imaginary quadratic coefficient is consequently exactly

   `-(1-mu*^2) Im(alpha_mumu/alpha_mu)/(6a^2)`.

   It is strictly negative, so the analytic imaginary part is nonzero for every sufficiently small nonzero real `n`, on either side of the sphere. This excludes all off-sphere zeros of `V`, and hence all off-sphere zeros of `U`, in a neighborhood. The sphere itself remains the complete zero set there.

22. An explicit neighborhood can be taken by sufficiently narrowing both `|r-3|` and `|mu-mu*|`, with all azimuths included. Since `mu*` is separated from +/-1, this is an open spatial neighborhood of the whole compact latitude circle. Every zero `C1` surface patch in it lies on the sphere and therefore cannot have a transverse tangent plane. Thus (C) follows for the same actual field.

23. Rotation and `y = kx` preserve the coefficient-one plane, zero traces, gradient vanishing, positive circle radius, outgoing character and nonzero far field. The dimensionless normal-trace statement remains the one established at `k = 1`; no unannounced physical-unit derivative is substituted.

## Section 7: scope

24. For a complex field vanishing on two transverse real surface patches, each of its real and imaginary gradients is normal to both surfaces. The intersection of two distinct normal lines is {0}, so its full complex gradient vanishes on the transverse contact curve. This necessary condition is valid.

25. Conditional on the full upstream certificate, one genuine critical boundary circle disproves a universal prohibition of such circles. The local zero-set result rejects a second wall through this particular circle, and supplies neither two distinct obstacles with common data nor a uniqueness theorem. The statement's narrow consequence and explicit exclusions are consistent with the constructed geometry and proof.

## Findings and limits

No critical error or proof gap was found within Sections 3–5 and 7, conditional on the separately audited earlier analytic and arithmetic premises. The first unresolved dependency for this subaudit is the independent validation of the complete infinite inverse and the numerical certificate; it is not a newly detected false line. No mathematical promotion is made here, and the parent verifier must combine this audit with all other checks before issuing the required final verdict.

The two observations about the finite-difference slack and the weaker source assertion are explanatory and maintenance notes, not failures of this supplied instance. No external-paper theorem is invoked newly inside this assigned scope; the actual cited addition theorem belongs to the separate reference audit.

Reproducibility: the derivations above use only the formulas and exact constants in the submitted proof. No numerical replay was performed by this subagent. The raw submitted programs and their independent execution are handled by the root computational lane. This note does not certify those outputs solely because they were supplied.
