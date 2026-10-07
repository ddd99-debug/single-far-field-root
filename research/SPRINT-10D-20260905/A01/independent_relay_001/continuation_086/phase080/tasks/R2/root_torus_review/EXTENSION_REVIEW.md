# R2 bounded check of the nonzero-scatter/common-background extension

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. This is author-side reconstruction, not fresh verification. Exact input: ROOT_TWO_PHASE_NONZERO_BACKGROUND_EXTENSION.md, SHA256 4e1cf4e3b6908144ee993196db257c287e777ff0755270e49ed5eaebcf317e57. The entire file was read after completing the base torus report. No mathematical blocker was found in its stated auxiliary scope.

## 1. Algebra, analyticity, and the small complete common wall

Fix an already valid finite epsilon with epsilon<2/3. Then the entire field W from the torus construction has

    W=(x+iy) f(rho,z),
    f(0,0)=-c,   c=k(1/3-epsilon/2)>0.

The cylindrical series shows f is an analytic function of rho^2 and z^2, so f(x)=-c+O(|x|^2), with all differentiated expansions justified. The notation y_1,j_1,h_1 here is SPHERICAL; it must not be confused with the cylindrical J_1 used to make the torus.

For x!=0 define Y(theta)=theta_1+i theta_2 and

    U_eta=W-eta y_1(kr)Y,
    v_eta=W-i eta j_1(kr)Y,
    s_eta=i eta h_1^(1)(kr)Y.

The sign is correct:
i eta(j_1+i y_1)-i eta j_1=-eta y_1.
The incident v_eta is entire: j_1(kr)Y=(x+iy)j_1(kr)/r has an entire Cartesian power series. The scattered s_eta is outgoing and singular only at the origin. The total field solves Helmholtz everywhere except that point.

Factor U_eta=(x+iy)H_eta, with

    H_eta=f-eta y_1(kr)/r.

The exact spherical formula y_1(t)=-cos(t)/t^2-sin(t)/t gives

    y_1(kr)/r=-1/(k^2 r^3)-1/(2r)+k^2 r/8+O(r^3).

Put eta=c k^2 R^3 and r=Rs. Then, uniformly for s near one and theta on S2,

    H_eta(Rs theta)/c
       =-1+s^-3+R^2[s^2 f_2(theta)/c+k^2/(2s)]+O(R^4),

where f_2 is the quadratic Taylor term on the unit sphere. This independently verifies the leading expression and its derivative -3 in s at R=0,s=1. The rescaled expression is real analytic in R^2,s and local sphere coordinates after cancellation, so the compact-parameter implicit-function theorem gives one positive analytic s_R(theta)=1+O(R^2). Local roots agree by uniqueness.

Consequently C_R={r<Rs_R(theta)} is a complete, bounded, one-sided analytic star-shaped obstacle, and U_eta=0 on its entire boundary. Its origin is strictly inside material. At the two axial poles, U_eta's normal derivative may vanish because x+iy=0; this does not damage the physical boundary or the implicit construction, which uses the nonzero radial derivative of H_eta. There is no hidden source in actual fluid.

## 2. The entire toroidal wall persists in the same field

On a closed tubular collar of the fixed original meridian curve, rho is bounded away from zero and r is bounded away from zero. Therefore the perturbation

    -eta (rho/r)y_1(kr)

is real analytic and O(eta) in each fixed derivative norm. The old meridian gradient is nonzero everywhere on the compact curve, hence its signed normal derivative has a fixed sign and a positive absolute lower bound.

The scalar normal-coordinate implicit-function theorem gives a unique analytic displacement n_eta=O(eta) over the WHOLE curve. Uniqueness on overlapping charts glues a single closed curve. For sufficiently small eta its displacement remains within the tubular radius and its first derivative is small, so it is embedded and isotopic to the original boundary.

The positivity claim inside the new disk is justified with two fixed regions: an inner compact core has a positive old minimum; a thin boundary collar has a fixed signed normal derivative, and the new zero lies on its unique normal fiber. Small eta preserves the positive core and the inward sign on every collar fiber. The normal-graph isotopy ensures the new interior is covered by these two regions; there is no unrecorded interior zero.

Rotation yields a complete analytic solid torus T_eta. It remains away from the axis and the origin, and for sufficiently small R it is disjoint from C_R. Its complex field is e^(i phi) times a strictly positive REAL meridian factor in the interior.

The exterior of the union is connected. A small centered ball and the original solid torus have connected complement: in the meridian half-plane the small ball occupies an axis-attached half-disk and the torus occupies a separated interior disk, leaving a path to infinity from every fluid point. For small R, disjoint tubular ambient diffeomorphisms map those two components to C_R and T_eta. This preserves connectedness and all physical components. The construction is at finite positive parameters, with strict clearance; it does not rely on a channel closing at a limit.

## 3. Actual scattering, retained C, full defect spectrum, and source sign

Take D_1=C_R and D_2=C_R union T_eta. On each TRUE entire exterior,

    U_eta=v_eta+s_eta

solves Helmholtz, vanishes on every physical wall, and has outgoing scattered part s_eta. Exterior uniqueness identifies these as the actual forward responses to the same fixed entire auxiliary incident v_eta. Thus the retained C-only response has actually been solved.

The spherical Hankel formula h_1^(1)(t)=-exp(it)(1+i/t)/t gives

    f_infinity(theta)=-(i eta/k)Y(theta),

which is nonzero and identical for both obstacles. No far-field truncation or floating residual is involved.

The sole active filled component is closure(T_eta); for D_1 the corresponding true fluid defect is exactly T_eta, while for D_2 it is empty. Re U_eta and Im U_eta are complete-zero-trace eigenfunctions in the full finite space E_k(T_eta). Write its real positive meridian factor as F_eta. Then

    integral_T Re U_eta Im U_eta=0,
    ||Re U_eta||_2^2=||Im U_eta||_2^2
       =pi integral_(meridian disk) F_eta(rho,z)^2 rho d rho dz >0.

This checks genuine two-phase independence. No claim that the complete eigenspace has dimension exactly two is needed or made.

The stated source sign also checks. If nu_T points outward from T and U is smooth through its zero wall, then testing against a compact smooth test function gives

    (Delta+k^2)(U 1_T)=-(partial_nu_T U) delta_(boundary T).

Therefore the difference w=-U_eta 1_T has the positive source claimed in the root text. Every common-wall source cancels because the two actual fields agree near C_R. The toroidal q is nonzero on every wall point: rho>0, exp(i phi) never vanishes, and the scalar normal derivative stays nonzero. Zero entire-Helmholtz source moments remain automatic and do not imply q=0.

## 4. Exact angular measure and what remains special about the original plane

For the degree-one harmonic Y, the plane-wave identity is

    integral_S2 exp(ik omega dot x)Y(omega)dS(omega)
       =4pi i j_1(kr)Y(theta).

Thus the added smooth measure in v_eta is exactly

    -(eta/(4pi))Y(omega)dS(omega).

It is added to the three nonzero, mutually disjoint singular latitude-circle measures of W. It cannot cancel their singular parts.

There cannot be an alternative L2 density giving the same entire v_eta. Equality of Herglotz transforms on an open set implies equality everywhere by analyticity. Derivatives at zero give equality of every polynomial moment of the difference finite measure. Polynomials in the real coordinate functions are uniformly dense in C(S2), so that difference measure is zero. An L2 density defines an absolutely continuous finite measure, contradicting the surviving singular circles. This checks the representation-uniqueness point rather than merely displaying one singular formula.

Accordingly this extension closes the zero-scatter and empty-background weaknesses of the base torus diagnostic. It defeats an INCIDENCE-INDEPENDENT angular-regularity or static nonexistence assertion even when it assumes all whole physical walls, finite complete true-defect spectra, two actual independent phases, nonempty retained C and nonzero outgoing response.

It still does NOT give the original delta_d illumination, or even a finite atomic two-phase illumination. The input is a specific singular latitude measure plus a smooth correction. The original forcing b_p is replaced by the exactly stated b_v; full Cauchy equality does not identify those forcings.

## 5. First original limitation

The far-axis return failure is correct and remains the old kind of entire/meromorphic-germ obstruction. Both W and Y vanish on the z axis away from the origin, so U_eta=0 there. Any original-plane field agreeing with this full germ on an open set, with continuation to the unbounded true common component, would have zero far-axis values, contradicting p+s with |p|=1 and s=O(1/r). In the actual nested domains used here the required exterior connection is established explicitly.

No failure was found in the auxiliary extension. The first unsupported original implication is still the transfer from this auxiliary incident measure to the prescribed coefficient-one plane while maintaining complete physical walls and the full exterior relation. The exact displayed germ cannot make that transfer. This report does not recommend a new repair portfolio or claim an original solution.

All assertions above are tied to the stated source hash and the accepted-for-this-check base torus derivation. This is author/cross-review scope only; no fresh service acceptance is claimed.

