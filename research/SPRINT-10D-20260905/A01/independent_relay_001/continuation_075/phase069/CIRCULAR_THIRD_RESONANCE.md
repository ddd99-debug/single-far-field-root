# A new complete periodic obstruction from the same recurrence

AUTHOR_RESEARCH pending fresh review. This is one nonorthogonal application of the unified contact mechanism, not a new construction route.

Suppose an actual exposed whole contact circle has radius R, arclength s mod 2pi R, inward radial e1 and fixed axial e2. Then kappa=1/R, kappa1=kappa, kappa2=tau=0. Assume the actual common-fluid angle is alpha=p*pi/3, p=1 or2, and both normal-plane wall graphs have f_i,2=f_i,3=0. Let a4=f_1,4, b4=f_2,4 and D4=b4-(-1)^p a4. All higher jets and all geometry away from this circle are unrestricted. This does not assert rotational symmetry of whole obstacles.

Use a=1-kappa X and V=a^(1/2) U, a real positive local multiplier. An exact product-rule calculation, not a surrogate PDE, gives

 (Delta+k^2)U=a^-1/2 [Delta_perp V+k^2 V+a^-2 L V],
 L=partial_s^2+kappa^2/4.

Let n be the first nonidentically zero transverse degree of V; 3 divides n. Write V_n=A H_n. The whole-wall traces through degree n+2 are zero on the two rays because graph coefficients2,3 vanish. The complete intermediate equations give

 V_(n+1)=0,
 V_(n+2)=-[(k^2+L)A]/[4(n+1)] * (X^2+Y^2) H_n.

There is no hidden harmonic freedom at these nonresonant degrees. At degree n+1 of the PDE,

 Delta_perp V_(n+3)=-2 kappa (L A) X H_n.

Write H_j=Im(X+iY)^j and r^2=X^2+Y^2. Since X H_n=(H_(n+1)+r^2 H_(n-1))/2, a particular solution is

 W=-kappa (L A)[r^2 H_(n+1)/(4(n+2))+r^4 H_(n-1)/(8(n+1))].

Its value at ray1 is0 and at ray2 is

 W(v2)=-kappa (L A) cos(n alpha) sin(alpha) n/[8(n+1)(n+2)].

The actual degree n+3 wall values are -n a4 A and -n cos(n alpha)b4 A. Adding the two harmonic terms of degree n+3, and using sin((n+3)alpha)=0, yields EXACTLY

 L A = c_n D4 A, c_n=8(n+1)(n+2)/(kappa sin alpha)>0.       (C)

Thus (-partial_s^2+c_n D4-kappa^2/4)A=0 periodically. Every k^2 term was retained; it cancels from this first resonant condition because the preceding radial term already has zero ray traces.

## Two-phase consequence for D4>=0

If D4 is identically zero, C gives A''+kappa^2 A/4=0. Its nonzero solutions are antiperiodic over2pi/kappa, hence none is periodic.

If D4>=0 and not identically zero, every nontrivial REAL periodic solution of C is nowhere zero. Otherwise its simple zeros divide the circle into at least two nodal intervals. One has length ell<=pi/kappa. On it integration by parts gives integral |A'|^2 <=kappa^2 integral A^2/4, whereas the Dirichlet interval inequality gives integral |A'|^2 >=pi^2/ell^2 integral A^2 >=kappa^2 integral A^2, a contradiction. Zeros are simple by elementary ODE uniqueness, and cannot accumulate without a zero Cauchy datum. The interval inequality follows by the sine expansion or the elementary ground-state identity for sin(pi x/ell).

The real periodic kernel for each n is at most one dimensional: two independent solutions would have a nontrivial linear combination zero at a chosen point. For different degrees n,m, choose positive periodic solutions A_n,A_m if they exist. Subtract their equations after cross-multiplication and integrate. It gives (c_n-c_m) integral D4 A_n A_m=0, impossible because c_n is strictly increasing and D4 is nonzero nonnegative. Hence across ALL multiples n of3 there is at most ONE degree with a nontrivial periodic kernel, and it has real dimension1.

For an actual unit-plane field, Re U and Im U are linearly independent over R on its connected true exterior: a nontrivial real combination has a nonzero sinusoidal incident part at infinity and an O(1/r) scattered remainder. It cannot vanish on an open set by unique continuation. Each combination is a nonzero real Helmholtz field with whole old-wall zero trace, hence has finite boundary order by C033.

Apply the preceding first-degree argument to each real component. If they have different first degrees, the at-most-one-degree conclusion is contradicted. If they have the same degree, their leading periodic profiles are real proportional. Subtract that multiple of one real component from the other. This is still a nonzero physical real combination, has finite boundary order, and has a strictly higher first nonidentically zero transverse degree. That again contradicts the at-most-one-degree conclusion. Full flatness along the circle is excluded by finite boundary order. Therefore NO actual original same-data pair can have this entire exposed contact circle and D4>=0.

This does not infer whole-field phase locking merely from one leading coefficient. It excludes every possible higher leading degree needed after cancellation. The old two-phase helicoid counterexample retains such higher degrees and is not contradicted. No whole obstacle symmetry, analytic wall, connected boundary, fixed vanishing order, or extension into solids is assumed.
