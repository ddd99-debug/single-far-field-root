# Independent analytic audit

Run: `20260917T170524Z_e73f5c11d6f8`  
RH_MODE: `AUDIT_RH`  
Visibility: supplied `prompt.md`, current repository agent contract, and the three verification skills only. No other run outputs or project history were read.  
Scope: Lemma 1 and the implications from the exact formal statement (A) through sections 4–7. This is neither an independent audit of the certificate establishing (A) nor an original-class uniqueness verdict.

## Audited theorem and hypotheses

Lemma 1 asserts finite boundary vanishing order for a real, nonzero Helmholtz solution on a connected one-sided smooth boundary neighborhood, smooth to and zero on that boundary. The later audited theorem is the conditional implication: assuming the exact formal conclusion (A), the hypotheses explicitly stated in (B) imply its actual modal conclusions, and the complete-circle spherical-band, accessibility, connected-exterior, common-incidence and outgoing assumptions of (C) imply unequal complete complex far fields.

## Findings

No critical errors and no gaps were found in this analytic scope. The formal identity and formal classification in (A) remain an explicit dependency allocated to the separate algebraic audit.

### Lemma 1, in written order

1. The harmonic version uses a real harmonic function, so the squared integrands are nonnegative. Interior analyticity and nontriviality ensure positive `H_y(s)` on every sufficiently small nonempty ball intersection. All artificial chart boundaries are excluded as specified.
2. Since `v=0` on the graph and the weights vanish on the spherical boundary, integrating `div(v grad(v) w²)` gives `I=4∫v(X·grad(v))w` with no unaccounted boundary term.
3. Integrating `div(X v² w)` gives `2s²∫v²=(n+2)H+I/2`. Differentiating the weighted integral gives `H′=2s∫v²`, hence equation (1).
4. For the displayed Rellich vector `F=|grad(v)|²X−2(X·grad(v))grad(v)`, direct differentiation gives `div F=(n−2)|grad(v)|²`. Multiplication by `w²` yields the volume integral `(n+2)I−sI′+8J`. The outward graph flux is `−B`, because the boundary gradient is normal. Equating these expressions gives `sI′=(n+2)I+8J+B`. The sign in equation (2) is correct.
5. Substitution in the quotient derivative gives `N′=B/(sH)+8J/(sH)−I²/(2sH²)`. Cauchy–Schwarz gives `I²≤16HJ`. Thus the claimed monotonicity follows when the graph sign is nonnegative. The logarithmic convexity and the three-radius inequality have the correct direction.
6. For the upper graph the outward normal is `(Df,−1)/sqrt(1+|Df|²)`. Thus `(x−ae_n)·nu=(x′·Df−f+a)/sqrt(1+|Df|²)`. The bound `|x′·Df−f|≤M|x′|²/2` follows by differentiating along `t x′`; `a=Ar²`, `A>M+1` gives the required sign on graph points in `B_r(0)`. The containment `B_{r−a}(ae_n)⊂B_r(0)` makes the sign valid for the entire radius interval actually used.
7. The positive-part weight comparisons follow from `|x|²−|x−y|²≤2as+a²` on `B_s(y)`, and from the same inequality with centers reversed. In particular `H(s1)≤G(r/4)`, `H(s2)≥G(r/2)`, `H(s3)≤G(r)` are correct. The first ratio on the left of the three-radius inequality is bounded below by `G(r/2)/G(r/4)`; its right ratio is bounded above by `G(r)/G(r/2)`. This proves (5), without reversing an inequality.
8. For `r_j=2^(−j)r0`, (5) says `F_{j+1}≤L(Ar_j)F_j`. Smoothness of `L` near zero gives `L(Ar_j)≤1+CAr_j`; the geometric sum of the radii bounds the product uniformly. Summing the logarithmic ratios gives the stated finite-power lower bound. Monotonicity supplies the interpolation between dyadic radii.
9. A flat smooth boundary jet gives arbitrarily high one-sided power bounds, using a smooth boundary chart (equivalently a smooth local extension). Its weighted integral is `O(r^(2N+n+2))`, contradicting the fixed lower power for large `N`. This closes the harmonic proof.
10. The lift `v(x,t)=exp(kt)u(x)` is harmonic because `Delta_x u=−k²u` and `partial_tt exp(kt)=k²exp(kt)`. The product boundary is a smooth graph in four dimensions with the same Hessian bound, after relabeling the coordinates. Connectedness and interior analyticity prevent open zero sets. A flat jet of `u` induces a flat jet of `v`, so the harmonic conclusion proves the stated Helmholtz lemma.

### Section 1: reduction used by the analytic dependency

The full rotation-invariant local side allows differentiation of the azimuthal Fourier integral and periodic integration by parts. The resulting modal equation contains the necessary `−m²/rho²` term. Because `rho>0`, cylindrical and ambient derivatives are related by smooth invertible coordinate changes. Shared ambient jets along the whole circle therefore give shared meridian jets after integration. Each individual zero spherical trace gives its corresponding formal trace constraint, without requiring an actual solution on a common extension. The real positive gauge `g=sqrt(rho)f` and the nonsingular real coordinate transformation preserve flatness and the property of a jet being real after multiplication by a fixed phase. Their potential agrees with the exact statement (A); in particular the transformed inverse-square coefficient is `1−4m²`.

### Section 4: actual mode and phase conclusions conditional on (A)

The set `F_K` is finite because relation (R) bounds both `|m|` and positive `n`. For an excluded mode the shared formal jet is zero by (A). The complex lift `f(rho,z)exp(im phi)` is a Helmholtz solution, vanishes on the corresponding sphere, and has every ambient derivative zero at a circle point. If it were nonzero, one real component would be a nonzero real Helmholtz solution. It cannot be identically zero on a smaller boundary chart, by interior analyticity on the connected local side. Lemma 1 therefore applies and rules out the lift. This reasoning does not assume convergence of a formal Taylor series.

For an allowed mode with a nonzero jet, (A) gives a constant phase making the entire jet real. The imaginary part `h` of the phase-adjusted modal function is flat and solves the real modal equation with zero trace. The real lift `h(rho,z)cos(m phi)` solves Helmholtz, is flat at the circle, and is nonzero if `h` is nonzero, including the case `m=0`. Lemma 1 again applies. Consequently the phase conclusion holds for the actual function. Fourier completeness gives equality to the finite Fourier sum pointwise, since the original periodic function is smooth. Differentiation of that finite expression is legitimate.

### Section 5: physical equality and full-circle jets

The outgoing spherical-harmonic expansion gives the stated far-field uniqueness: every outgoing radial harmonic coefficient is a multiple of `h_l^(1)(kr)`, whose leading far-field coefficient is nonzero. Zero complete complex far field annihilates every coefficient. Equality then extends only through the connected unbounded common exterior by interior analyticity. The local smooth-boundary regularity used for the sound-soft fields is the standard elliptic regularity consequence for smooth boundary and homogeneous smooth trace; the proof does not incorrectly demand analytic obstacle boundaries.

For either consistent side choice, the transverse meridian curves give a single connected local quadrant, after the permitted shrinking of the meridian disk. With the full circle this is a connected set of the form quadrant times `S1`. The absence of any other obstacle boundary in `T` ensures that it is exactly the local common exterior. Accessibility implies that this set meets `E`; its connectedness then puts the entire set in the same common-exterior component `E`. Every point of the circle is approached from this quadrant. Equality of all interior derivatives passes to their one-sided boundary limits and supplies precisely the jets required in (B). No equality in a bounded inaccessible component is used.

### Section 6: differential continuation and the incident plane

The rotation generator has skew-linear coefficients and satisfies `[Delta,L]=0` as a differential-operator identity; domain invariance under finite rotations is unnecessary. The finite local Fourier expression gives `P(L)U1=0` locally. The differentiated function solves Helmholtz throughout the connected exterior, so interior analyticity gives its global vanishing. Symmetry of `F_K` makes `P` real, although the first continuation would also be valid for complex coefficients. If `F_K` is empty, the same continuation applied directly to `U1` contradicts its unit-amplitude incident plane and outgoing decay.

The exterior Green representation uses smooth Cauchy data on one fixed enclosing sphere. Write `x=o+r omega` and `D=|x−y|=r|omega−(y−o)/r|`. All positive fixed-order angular derivatives of `D` are `O(1)`, uniformly for bounded `y`; the leading `r` is angularly constant. Mixed fixed-order angular and `y` derivatives are also bounded. Product and chain rules therefore make every required angular derivative of `exp(ikD)/D`, and of its `y` normal derivative, `O(1/r)`. Integration on the fixed sphere proves the claimed `L^j s=O(1/r)` estimate. This avoids an erroneous loss caused by the linear coefficients of `L`.

For a monic polynomial of degree `N`, write `L^j p=q_j p`. Then `q_{j+1}=Lq_j+ik b q_j`. The degree-preserving first term and degree-increasing second term show that the degree-`N` part of `P(L)p/p` is exactly `(ik b)^N`. For `d` not parallel to the axis, `b` is a nonzero real linear form, and a fixed exterior ray contradicts the required `O(1/r)` decay. For parallel incidence `Lp=0`, and decay forces `P(0)=0`, so zero is an allowed mode.

The real polynomial `Q` has value one at zero and zero at every nonzero allowed angular eigenvalue. Thus `V=Q(L)U1` is Helmholtz globally, equals `p+O(1/r)` at infinity, and equals the local zeroth mode. If that mode is zero, continuation contradicts the incident plane. Otherwise its constant phase makes `Im(exp(−i beta)V)` vanish on an open set and hence on the connected exterior. On `x=o+r d`, the imaginary part is `sin(kr+k o·d−beta)+O(1/r)`; since `k>0`, radii tending to infinity with sine equal to one give a contradiction. No extra boundary condition on `V` is assumed.

### Section 7: scope

The argument retains the exact incident plane, frequency, both actual boundary traces, and arbitrary admissible geometry outside the stated tube. The full-circle and accessibility assumptions are used essentially. The conclusion is confined to (C), conditional here on the separate verification of (A). No transfer to arbitrary exposed contacts, inaccessible cavities, merely short arcs, or separated nested configurations is justified or asserted.

## Dependencies and first unproved line

Within the audited analytic implication there is no first false or unsupported deduction. Exact formal statement (A), including its algebraic certificate, is the explicit external-to-this-lane dependency; this report does not certify it. The first prospective transfer outside the declared theorem would be the assertion that an arbitrary same-data pair supplies the specified complete spherical bands. That assertion is absent from the proof and is not a finding against the scoped theorem.

## Reproducibility

Read the supplied `prompt.md` in its written order and repeat the symbolic integration-by-parts computations and operator calculations displayed above. No runtime, package, numerical computation, downloaded source, or external-paper theorem was used in this analytic lane. The sole certificate computation in the supplied proof belongs to the separate algebraic audit. All outputs of this lane are local supplementary audit artifacts; no canonical control file, branch, source input, or final `verification.json` was modified.

Terminal verdict for the conditional analytic scope: `PROVED`.
