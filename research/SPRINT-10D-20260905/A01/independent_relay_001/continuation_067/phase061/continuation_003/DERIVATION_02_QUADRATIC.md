# Second-order physical response: a new attempted control input

Status at creation: AUTHOR_RESEARCH, unverified. This is mechanism P, not a fourth mechanism. No exact endpoint is asserted.

Keep B fixed. Set C_t={x+t rho(x)nu(x):x on C} as a normal graph, rho real smooth supported in any chosen nonempty open patch Xi. Complete actual fields U_t exist for small t, with the SAME unit plane. Let w=U'_0 and a=U''_0 be Eulerian derivatives. Then B traces are zero and outgoing corrections satisfy

    w|C=-rho g,
    a|C=-2rho partial_nu w-rho^2 partial_nu^2 U
        =-2rho partial_nu w+H rho^2 g,

where g=partial_nu U and H=div_Gamma nu. This includes the full old response, not a prescribed local load. For the full outgoing DtN block Lambda_CC with zero Dirichlet data on B, partial_nu w=-Lambda_CC(rho g).

For a first-order real annihilator z, put q=partial_nu v_z, so Re(gq)=0 on Xi. Exact Green reciprocity gives the paired SECOND derivative

    Q_z(rho)=2 Re integral_Xi rho q Lambda_CC(rho g).

The curvature term vanishes only AFTER using the exact annihilator condition. It must not be omitted before that step. A second-order normal acceleration eta adds the first-order term T eta and is invisible to this z.

## Proposed decisive implication

No nonzero dual z can annihilate BOTH all first and all second actual shape responses, even if controls are confined to Xi. This would imply density of their REAL LINEAR SPAN in L2(Gamma_B;C), and the same after any finite-dimensional projection. It would NOT prove density of the attainable nonlinear set, a positive cone condition, an inverse, or exact shell matching.

## Direct argument to be checked

On any small g-nonzero patch write q=i a conjugate(g), a real smooth. The full DtN kernel is bilinearly symmetric. Off the diagonal near x=y its real part has nonzero universal leading kernel (2pi)^-1 distance^-3; the imaginary part is smooth (radiating versus incoming resolvents differ smoothly, equivalently the radiation Gram identity).

If Q_z(rho)=0 for every real rho supported in Xi, polarization and disjoint bump functions force

    Re[(q(x)g(y)+q(y)g(x)) Lambda_CC(x,y)]=0, x != y.

Writing g=R exp(i theta), this is, up to an overall sign,

    (a(x)-a(y)) Im(conjugate(g(x))g(y)) Re Lambda(x,y)
    +(a(x)+a(y)) Re(conjugate(g(x))g(y)) Im Lambda(x,y)=0.

For y=exp_x(t e), multiply by t and take t down to zero. The smooth imaginary kernel disappears and the leading real singularity gives

    (gradient a dot e)(gradient theta dot e)=0 for every tangent e.

Hence either gradient a=0 or gradient theta=0 at each point. The latter cannot hold on any open patch: constant normal phase, together with the zero Dirichlet trace, forces a real linear component of U to have zero Cauchy data; unique continuation then contradicts the nonzero unit incoming plane. Thus gradient theta is nonzero on a dense set, and gradient a=0 everywhere on this small patch. The constant-multiplier Cauchy test from DERIVATION_01 then forces z=0.

The normal trace g has no open zero patch by the same Cauchy argument, so some such small patch exists in every Xi. For rough L2 dual z, v_z is smooth near C by positive separation from B; its outgoing field is legitimate, and zero Cauchy continuation still forces z=0. This extension and the exact DtN kernel need full checking.

## Downstream test, not assumed conclusion

The real span statement permits negative coefficients multiplying second derivatives. A single physical normal graph has a nonnegative t^2 coefficient; exact nonlinear attainability therefore does not follow. Next inspect the sign of Q_z. Near a point, its order-minus-one symbol appears proportional to

    (gradient a dot tau)(gradient theta dot tau)/|xi|,

with tau perpendicular to xi. Nonparallel gradients would give BOTH signs through actual localized high-frequency real shapes. If gradients are everywhere parallel, a variable phase-locked multiplier can remain. This sign claim is unverified at creation and must be derived, not imported as a theorem or numerical guess.
