# What the linear radial interpolation does and does not lose

Separate exact diagnostic; it is not a nonlinear convergence theorem. Use the same a<b and the whole radial j/y interpolation of the complete curved-incident proof. Degree-one compatibility is assumed already enforced. The following distinguishes finite analytic collars, global entire angular data, and fixed factorial types.

Write D_l=(2l-1)!!, E_l=(2l+1)!!, and let F_a,lm,F_b,lm be the prescribed boundary coefficients. For l!=1 the uniquely determined regular/singular coefficients of a shell solution are

    alpha=(F_a y_l(b)-F_b y_l(a))/Delta_l,
    beta=(j_l(a)F_b-j_l(b)F_a)/Delta_l,
    Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a).

The complete fixed-radius normalized Bessel limits give

    Delta_l=(b/a)^l/[a(2l+1)](1+O(1/l)),
    j_l(R)=R^l/E_l(1+O(1/l)),
    y_l(R)=-D_l R^(-l-1)(1+O(1/l)).

Substituting these bounds into the exact formulas yields, for all sufficiently large l,

    |alpha_lm|/E_l
      <=C[b^(-l)|F_b,lm|+(a/b^2)^l|F_a,lm|],
    |beta_lm|D_l
      <=C[a^l|F_a,lm|+(a^2/b)^l|F_b,lm|].                 (1)

The factors independent of l are included in C. The nonresonant finite degrees and the explicitly compatible l=1 choice only add finite-dimensional bounded terms.

Define p_T(F)=sup_lm T^l|F_lm| for T>0. The right side of (1) shows continuity between the corresponding all-radius Fréchet sequence spaces, with explicit geometric rescalings:

    p_T(alpha/E)<=C[p_(T/b)(F_b)+p_(Ta/b^2)(F_a)],
    p_T(beta D)<=C[p_(Ta)(F_a)+p_(Ta^2/b)(F_b)],           (2)

apart from the stated finite-dimensional terms, whose constants may depend on T. This is a concrete linear radius loss, not an unexplained factorial loss after proper normalization.

If the boundary coefficients decrease faster than every geometric sequence, then so do alpha/E and beta D. The regular solid-harmonic formula has the denominator E_l, so these estimates already give a globally entire incident field with coefficients alpha+i beta. To check the extra beta/E term, note `|beta|/E_l=|beta|D_l/(D_lE_l)` and D_lE_l>=1.

The outgoing series similarly converges on every compact set of the radial product C* times the complex angular quadric. To justify the complex-radius bound explicitly, the exact finite formula is

    h_l(rho)=(-i)^(l+1)exp(i rho)/rho
                  sum_(m=0)^l i^m(l+m)!/[m!(l-m)!(2rho)^m].        (2a)

It follows from the initial h_0,h_1 and the three-term radial recurrence, by direct substitution of the finite coefficients. Relative to the absolute m=l term `D_l|rho|^(-l-1)`, the term m=l-p is

    (2|rho|)^p/p! product_(j=0)^(p-1)(l-j)/(2l-j)
       <=|rho|^p/p!.

Thus on r_0<=|rho|<=M, (2a) is at most `exp(2M)D_l r_0^(-l-1)`. This is precisely D_l times a geometric factor, as required by the second estimate in (2). The complex angular addition-formula bound from the main proof and its multiplicity contribute only a geometric factor and a polynomial in l, absorbed into a larger T. Local Cauchy estimates then give all derivatives on compact sets. No real-radius estimate has been silently reused at complex rho.

Thus A1 data are sufficient for *geometrically bounded unnormalized regular coefficients*, but A1 is not necessary for the weaker conclusion of a global entire incident field. Properly normalized supergeometric boundary coefficients suffice. This distinction does not supply a nonlinear inverse: the main proof shows that an additive-radius nonlinear trace does not even preserve the all-growth entire angular target, and exponential-radius coordinates require new all-growth estimates.

There is also an exact failure for a merely analytic shell trace. Fix any eta in (0,1) and prescribe

    F_a=0,
    F_b(t)=(1-2eta t+eta^2)^(-1/2)-eta t
          =sum_(l>=0,l!=1) eta^l P_l(t).                 (3)

The positive real branch in (3) is real analytic on a neighborhood of [-1,1], since its first branch point is `(eta+eta^(-1))/2>1`. Both boundary data are real analytic and have zero degree-one coefficients, hence satisfy every shell resonance compatibility. They admit the exact smooth shell solution from radial interpolation.

For l>=2 in the unnormalized P_l basis, F_b,l=eta^l and F_a,l=0. The asymptotic formulas above give

    alpha_l/E_l=(eta/b)^l(1+O(1/l)),

with alpha_l positive for all sufficiently large l; beta_l is real as well. If this shell solution had a decomposition into an incident field entire on R^3 and an outgoing field on r>=a, uniqueness of the outgoing radial h_l mode and the regular j_l mode would force the incident coefficient to be alpha_l+i beta_l. That high-degree coefficient is unaffected by the free resonant l=1 mode.

Choose a fixed real radius r>b/eta. The elementary j_l lower bound gives `j_l(r)>=r^l/(2E_l)` for all sufficiently large l. Hence the magnitude of the incident degree-l coefficient on that sphere is at least

    |alpha_l+i beta_l|j_l(r)
      >=alpha_l j_l(r)>=c(eta r/b)^l.                    (4)

Passing to orthonormal Y_l0 changes this by only a polynomial factor. The coefficients in (4) do not even tend to zero. This contradicts the L2 coefficient decay of a continuous, and in particular of an entire, incident field on that fixed sphere. Therefore these fully analytic and shell-compatible traces have no globally entire-incident plus outgoing realization.

This explicit example is about interpolation of prescribed shell traces, not sound-soft zero boundaries of an actual original pair. It rules out the specific shortcut from a generic analytic shell extension to global entire illumination. It is consistent with (1)--(2): its boundary coefficients are only geometric, not supergeometric. No nonlinear convergence or nonexistence of an exact solution manifold follows from this diagnostic.
