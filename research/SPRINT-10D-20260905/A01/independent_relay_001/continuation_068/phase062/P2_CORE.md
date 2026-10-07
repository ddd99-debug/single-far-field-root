# Complete proof of IV-V with exact dependency boundary

The appended dependency D is the complete exact phase061 A-E statement and proof, including the fixed-obstacle scattering foundation, all first/second shape and DtN identities, and the full principal-symbol test. Its statements are used at their given physical hypotheses; an old verdict is never a premise. Its known wording slip that Q is finite rank means I-Q; the needed bound uses only ||Q||<=1. The original bytes remain intact and the correction is stated here. Phase062 req1 I-III is context, not an unchecked dependency: the short kernel algebra needed below is supplied completely again, and the new argument uses only D plus that algebra. No external theorem found by a new search is imported as a black box.

## 1. Actual identities and their local necessary condition

For a real smooth C control rho the actual first response w is outgoing, w|B=0 and w|C=-rho g. Write T rho=partial_nuB w. D's complete shape and bilinear reciprocity proof yields

    Re(gq)=0 on WHOLE C,
    H_C(rho)=||Q T rho||^2+2 Re integral_C rho q Lambda_CC(rho g). (1)

The full outgoing DtN Lambda is symmetric for the bilinear pairing. Its real kernel Rop has off-diagonal leading term 1/(2pi dist(x,y)^3), with remainder bounded by C dist^-2(1+|log dist|) in a fixed chart. Its imaginary kernel Iop is real smooth symmetric and satisfies

    integral_C conjugate(f) Iop f = k ||F_C f||^2.             (2)

The cross kernel K_BC and far-field kernel F_C are smooth. These are the exact fixed-geometry facts proved in D; (2) retains the outgoing radiation, not its bilinear Wronskian.

Where g!=0, stationarity defines smooth real b by q=i b conjugate(g). Locally choose g=R exp(i theta). D's complete principal-symbol test says that nonnegativity of H for all supported real directions requires db=lambda dtheta with lambda>=0 at every point where dtheta!=0. In particular

    db(e) dtheta(e)>=0                                      (3)

for EVERY tangent vector e there. At a point with dtheta=0 the same product is zero, so (3) is valid throughout this nonvanishing-g patch. Conversely failure of the principal-symbol condition at a point supplies a fixed smooth real direction with negative COMPLETE H, including the smoothing positive first-response term; the proof is in D. We do not substitute a principal-only Hessian for (1).

## 2. Critical-point jet necessity

Take an orthonormal coordinate chart centered at x0. At a critical point the coordinate second differential of theta agrees with its surface Hessian. Fix a constant coordinate vector e and consider x=te for both signs of small t. Taylor expansion of the smooth functions gives

    db_(te)(e) dtheta_(te)(e)
       =t db_0(e) Hess(theta)_0(e,e)+O(t^2).

Nonnegativity (3) for both signs of t forces db_0(e) Hess(theta)_0(e,e)=0 for every e. If db_0 is nonzero, the quadratic polynomial Hess(theta)_0(e,e) vanishes on the nonempty open dense set db_0(e)!=0, hence identically. If db_0=0 there is nothing further to prove. This proves CP1 without an assumption about a nondegenerate extremum or a global single-valued phase.

## 3. Full real/imaginary kernel form and point concentration

For f=rho R, direct expansion of the second term of (1), followed by the bilinear symmetry in x,y, gives

    H_R=integral_CxC [b(y)-b(x)] sin[theta(y)-theta(x)]
                     f(x)f(y) Rop(x,y)dS_xdS_y,            (4)
    H_I=-integral_CxC [b(x)+b(y)] cos[theta(y)-theta(x)]
                     f(x)f(y) Iop(x,y)dS_xdS_y.            (5)

These formulas are used only on a patch where rho is supported. No other C data are prescribed; the kernels already encode the complete exterior response. In (4) the numerator vanishes to second order on the diagonal. To see that no hidden diagonal term is lost, write g=u+i v locally. The real symmetric operator is exactly

    M_v[M_b,Rop]M_u-M_u[M_b,Rop]M_v.

Its order is -1: the order-zero terms of the two first commutators cancel, leaving the two commutations used in D. Its off-diagonal kernel is precisely (4)'s coefficient, which is locally integrable with order dist^-1. Any remaining operator supported on the diagonal would be differential, hence cannot have strictly negative order unless zero. This also shows why no unspecified multiplication term may be discarded. Formula (5) is a usual smooth-kernel integral, so all its radiation contribution survives.

Assume CP1 and dtheta_0=0. If db_0=0, both |db| and |dtheta| are O(delta) on a support of radius O(delta); hence the numerator of (4) is bounded by C delta^2 |x-y|^2. If instead Hess(theta)_0=0, Taylor's theorem gives |dtheta|=O(delta^2) and |db|=O(1), giving exactly the same bound. These estimates are coordinate invariant up to uniformly bounded chart metrics.

Take f_delta(xi)=delta^-2 chi(xi/delta). The chart's area density equals 1 at xi=0, so f_delta dS converges to the unit point mass at x0. The bound just proved and the leading dist^-3 kernel imply

    |H_R(rho_delta)| <= C delta^2
       integral |f_delta(x)f_delta(y)|/|x-y| dS_xdS_y
       + o(1)=O(delta)+o(1).

The double integral is O(delta^-1), by scaling x=delta X,y=delta Y; |X-Y|^-1 is locally integrable in two dimensions and chi is bounded/compactly supported. The stated order-zero kernel remainder contributes O(delta^2(1+|log delta|)); it therefore also vanishes. Thus no real DtN lower term survives this particular concentration.

The smooth cross kernel gives, in every output smooth norm,

    T rho_delta -> -exp(i theta0)K_BC(.,x0),

so its complete positive term tends to ||QK_BC(.,x0)||^2. Formula (5), smoothness of Iop and (2) give

    H_I(rho_delta) -> -2 b(x0) Iop(x0,x0)
                      =-2 k b(x0)||F_C(.,x0)||^2.

For the last equality one may first apply (2) to the same smooth point-mass approximations; smoothness of Iop and of the far-field kernel permits both limits. A point source is only a way of recording a kernel value; every actual control in the argument has positive delta and is smooth. This proves the precise limit and CP2.

If CP1 fails, no neighborhood can have nonnegative H on all supported real directions by section2. If CP2 is negative, either the principal test already gives a negative direction, or nonnegativity on a chosen neighborhood would imply CP1 and then the negative limit, a contradiction. Since the chosen neighborhood was arbitrary, every neighborhood admits a negative real direction. This is a logical consequence for the complete quadratic form, not just for its symbol.

Finally actual bilinear reciprocity gives, for every smooth h on C,

    integral_B conjugate(z) K_BC h=integral_C h q.

Both sides have smooth C kernels. Thus q(x0)=integral_B conjugate(z(y))K_BC(y,x0)dS_y. Since Qz=z and Q is an orthogonal complex projection, Cauchy-Schwarz gives |q(x0)|^2<=||z||^2||QK_BC(.,x0)||^2. With q=i b conjugate(g), this is SC. It is deliberately not reversed to force a negative CP2. This proves all of IV.

## 4. The attempted outgoing adjoint is actual and keeps B matching

Let ell,V,L,gamma be as in V. The Euclidean rotation generator commutes with Delta+k^2. Because d dot V=0, Lp=0 exactly, with the ORIGINAL coefficient-one p. Therefore gamma L U=gamma Ls is a homogeneous outgoing solution on the actual connected exterior G_(B union C). To check radiation, use the complete exterior representation on a large sphere centered at a; applying the angular vector field L differentiates its smooth far-field amplitude and all outgoing remainders. It remains O(1/r) with the outgoing Sommerfeld condition. No field has been evaluated at a rotated point inside a solid; L is a local differential operator.

On every C wall, L is tangential because C is rotationally invariant, and U's whole zero trace gives LU=0. On B, tangential derivatives of its zero trace vanish, so LU=(V dot nu_B)G. Consequently (RS), together with exterior Dirichlet uniqueness, gives

    v=gamma LU on the actual exterior.                      (6)

This condition has not been obtained by freely choosing z or N. If RS fails, this construction does not supply the residual adjoint and no conclusion is drawn about that geometry from V.

The normal to a rotationally invariant smooth C transforms under the same rotation. If Omega_0 is its constant infinitesimal skew matrix, partial_nu V=Omega_0 nu and Lnu=Omega_0 nu. Direct differentiation gives

    partial_nu(LU)-L(partial_nu U)
       =(partial_nu V-Lnu) dot grad U=0 on C.

Hence q=gamma Lg on ALL C. Multiple components are retained. The connected rotation group preserves each component of the finite smooth compact boundary decomposition, and every nonfixed orbit has the complete period 2pi. Even without naming individual components, invariance of the whole boundary supplies those same closed orbits.

## 5. Periodic multiplier obstruction to semistability

Suppose for contradiction that the complete Hessian is nonnegative in every real C direction. Full stationarity and (6) give

    L Re(gamma g^2)=2 Re(g gamma Lg)=2 Re(gq)=0.              (7)

The function H0=Re(gamma g^2) cannot be identically zero on all C. First g cannot vanish on an open patch: U would have both zero value and normal data there, and local Cauchy continuation in the actual connected exterior would contradict its unit incident plane. If H0 were identically zero, pick a connected patch where g!=0. The value g on that patch lies on the finite union of rays solving Re(gamma w^2)=0. Continuity and nonvanishing force a single constant phase. But an actual unit-plane total field cannot have constant normal phase on a nonempty zero-wall patch. Indeed if g=e^{i theta0}r with r real, U-e^{2i theta0}conjugate(U) has zero Cauchy data there, hence vanishes in the exterior. At infinity this would force p-e^{2i theta0}conjugate(p)=O(1/r); choose rays/sequences for which exp(2ik x dot d) does not converge to exp(2i theta0), a contradiction. Both Cauchy uses are local distributional extensions with zero jumps; they are not continuation through an entire solid. This is the same physical constant-phase argument supplied in D.

There is consequently a nonempty invariant open part W of C on which H0!=0. It contains nonfixed rotation orbits: a two-dimensional open surface patch cannot be contained in the one-dimensional axis. Restrict W to those orbits. Along any one write its angular parameter as phi and

    gamma g(phi)^2=H0+i Y(phi),

where H0 is a nonzero real constant and Y is a real smooth 2pi-periodic function. The field g is nonzero along this entire orbit. Stationarity defines a globally single-valued real periodic b there by q=i b conjugate(g). Differentiating the displayed identity and using q=gamma g' gives

    b=Y'/(2|g|^2),
    theta'=H0 Y'/(2|gamma|^2 |g|^4)
           =H0 b/(|gamma|^2 |g|^2).                        (8)

Here theta' is the locally defined phase differential applied to L. No global choice of theta or winding-number assumption is used. It is well-defined all along the nonzero orbit.

By the full-Hessian necessary condition (3) applied to the tangent L,

    b' theta'>=0.

Equation (8) and positivity of its denominator give H0 (b^2)'>=0. Thus b^2 is monotone on the complete periodic orbit and must be constant. The real periodic Y has some point with Y'=0. At that point (8) gives b=0, hence b=0 throughout the orbit and q=0 there. The same argument holds for every nonfixed orbit in W, so q=0 on a nonempty open C patch.

But v=0 on C and now partial_nu v=0 on that patch. Its legitimate local zero extension has no layer source; analytic unique continuation in the actual connected exterior gives v=0. Its whole B trace conjugate(z) is therefore zero, contradicting z!=0. This proves V's negative-direction conclusion. It neither constructs RS nor rules out an adjoint not of form (6).

## 6. Actual descent and lack of a terminal iteration

For a fixed real smooth direction with H=-h<0, extend rho nu_C smoothly into a compact tube separated from A,B and zero near infinity. If |t| ||DV||<1/2, Id+tV is a proper global diffeomorphism; it preserves every required topology and connected exterior, with positive separation after shrinking the interval. The pulled-back complete exterior boundary operator remains invertible by ||A_0^-1(A_t-A_0)||<1/2. The fixed-direction response is C3. If |J'''|<=M on that interval, stationarity gives

    J(t)<=J(0)-h t^2/2+M|t|^3/6<=J(0)-h t^2/4

for |t|<=3h/(2M), with the evident interpretation when M=0. All constants are actual background/direction dependent, not certified uniform along an unconstructed path.

The point packets of IV cost O(delta^-m-2) in C^m, so normalizing their cost diminishes the quadratic gain and may force small admissible/Taylor steps. V supplies existence of a finite negative direction via the full symbol obstruction but no geometry-uniform step size. Neither result controls curvature, reach, separation, component volume, a moving resolvent or the total length of a descent sequence. Thus no exact endpoint or original counterpair follows. The first remaining issue is the general self-consistent stationary system outside these explicit tests; even a general instability theorem would leave the separate controlled endpoint obligation.
