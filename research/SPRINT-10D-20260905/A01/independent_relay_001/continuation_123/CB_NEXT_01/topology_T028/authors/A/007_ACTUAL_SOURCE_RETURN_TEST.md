# A004: actual complete sphere response and the nonlinear return test

AUTHOR_RESEARCH. This is a concrete test of the existing common object, not a new general source interface or an exhibited pair. The source/first-wall part has predecessor coverage, corrected explicitly in008.

## Exact actual source and first wall

Let K=kR=7 and t=d.x/|x|. Write h_l=j_l+i y_l, with the real spherical Bessel convention. The full plane expansion is p=sum_l (2l+1)i^l j_l(kr)P_l(t). Define

a_l(r)=(2l+1)i^l [j_l(kr)-j_l(K)h_l(kr)/h_l(K)].

Then U_R=sum_l a_l(r)P_l(t). Since j_l,y_l are real and their Wronskian j_l y_l'-j_l' y_l=1/x^2, h_l(K)!=0. Every coefficient a_l(R) vanishes. This pays the WHOLE first wall and makes the scattered coefficient exactly

s_l(r)=-(2l+1)i^l j_l(K)h_l(kr)/h_l(K),

not an independently chosen normal loading or artificial incident component. Each h_l is outgoing, and its full summed scattered field has the same radiation property on the exterior sphere. Thus fixed-obstacle exterior uniqueness identifies this as the actual original-p field there.

Differentiating at R and using j_l'h_l-j_l h_l'=-i/K^2 gives

q_R(t)=-i/(kR^2) sum_l (2l+1)i^l P_l(t)/h_l(K).

EVERY degree of q_R is nonzero. Symmetry makes all nonzonal coefficients vanish in axes aligned with d, exactly because the actual incident/material pair is rotationally invariant. No nonzero sector has been truncated.

## Complete analytic continuation and retained source

For x>0 and D_l=(2l-1)!!, D_0=1, the elementary power series/finite Hankel polynomial give

|j_l(x)| <= x^l exp(x^2/[2(2l+3)])/(2l+1)!!,
D_l x^(-l-1) <= |h_l(x)| <= D_l x^(-l-1) exp(x).

Their derivation and complete finite coefficient identities were read FULL in T026/authors/C/006_EXACT_ATTAINED_SOURCE_SUPPORT_OBSTRUCTION.md. The first follows by bounding each successive Bessel-series denominator by2l+3. For the Hankel upper bound reverse its finite polynomial and bound the reversed coefficient by1/n!; for the lower bound use the exact positive sum

|h_l(x)|^2=sum_(m=0)^l [(2m)!(l+m)!/(2^(2m)(m!)^2(l-m)!)] x^(-2m-2),

whose last term is D_l^2 x^(-2l-2). This follows by coefficient multiplication or the coefficient recurrence printed in that FULL predecessor. These are elementary formulas, not a new all-tail theorem.

On any0<r_-<=r<=r_+ the scattered degree is bounded, since |P_l(t)|<=1, by

C(r_-,r_+,K) (2l+1) K^(2l+1)/[(2l+1)!! (k r_-)^(l+1)].

The ratio tends to zero. All differentiated series converge on a slightly smaller annulus: the explicit radial recurrences and angular polynomial derivatives add only powers of l and fixed positive-radius denominators. This supplies an actual analytic Helmholtz continuation on real punctured space. It is AUXILIARY inside B until a legal second wall is found.

The l=0 scattered projection is nonzero because j_0(7)=sin(7)/7!=0 (otherwise7 would be an integer multiple of the irrational number pi). It is a nonzero multiple of h_0(kr)=-i exp(ikr)/(kr), so the field has no regular extension through0. Other degrees cannot cancel its spherical projection. This exact nonremovable singularity prevents the entire-local-calibration cancellation described by M002.

Fix any smooth radial cutoff chi=0 for r<=rho0 and chi=1 for r>=rho1,0<rho0<rho1<R. Then s_tilde=chi s is globally smooth and outgoing and sigma=-(Delta+k^2)s_tilde has compact support in rho0<r<rho1. Since (Delta+k^2)Phi_k=-delta, Phi_k*sigma and s_tilde solve the same equation; their difference is entire outgoing homogeneous and hence zero. Thus the retained source is exact and entirely determined by this B and chi. It is nonzero because s_tilde is nonzero. Both actual real source components can be recovered uniquely as h1=Im(exp(-ik d.y)sigma), h2=-Re(exp(-ik d.y)sigma). No density adjustment remains free after this choice.

## Legal geometry required before physical gluing

Seek a smooth embedded connected zero boundary Gamma_A enclosing0, bounding one ball-like material A with connected own exterior, cl(A) inside B and U_R=0 on ALL Gamma_A. Choose rho1 below dist(0,Gamma_A), so the retained source lies in A. Then the explicit field solves Helmholtz in the WHOLE G_A and is p plus outgoing scatter. Its complete wall is zero, so it is U_A[p]. On G_B it is U_B[p] with the SAME value and normal; there is no interface source. This would give the desired nested same-data pair. These implications are conditional; no Gamma_A has been found.

## Geometry forced by the exact response

The rotational vector field X(x)=d cross x annihilates U_R. On a regular zero-wall point, q_A!=0, differentiating U_R along the wall says grad U_R=q_A nu_A. Thus0=X.U_R=q_A X.nu_A and X.nu_A=0 directly. Regular points are dense: an open patch with zero trace and zero normal would give zero Cauchy data for a homogeneous analytic elliptic equation, forcing U_R to vanish in its connected punctured domain, contrary to its original plane at infinity. Continuity gives X.nu_A=0 also at critical points. The rotational flow is tangent to the entire compact smooth wall and therefore preserves it. This proves that every such complete second wall is a surface of revolution. It is not an assumption that the original CB problem has axial symmetry.

For a regular meridional chart Gamma_A:(r(theta),theta),0<theta<pi, set V(r,theta)=U_R(r,cos(theta)). A required zero curve must satisfy V=0 and

r' V_r+V_theta=0.

Where V_r!=0 this requires the exact, actual-source conditions

Im(V_theta conjugate(V_r))=0,
r'=-Re(V_theta conjugate(V_r))/|V_r|^2.              (A7.1)

Every term is given by the full convergent series above, not by an arbitrary two-phase eigenfunction. If V_r=0 but V_theta!=0 use the reciprocal chart; if both vanish, a critical nodal branching test is required and not divided out. No star-shapedness of every possible A is assumed: multiple charts are necessary for an overhanging surface of revolution.

This is the first exact actual-source generation term after the paid first wall. Starting the real ODE at an arbitrary point does NOT generate a zero wall: initial V=0 and preservation of the transverse condition are both nonautomatic. At the known r=R wall they hold identically and only reproduce B. At any new initial zero, they must hold to all necessary orders, and the resulting curve must close with smooth poles and enclose the retained source. No such starting point/arc with continuation has been established.

## Direct rejection of the spherical subcase, and why it stops there

For an inner concentric sphere r=a, angular orthogonality forces every a_l(a)=0. The l=0 equation gives k(R-a)=n pi with n>=1. For l=1, using j1=sin(x)/x^2-cos(x)/x and y1=-cos(x)/x^2-sin(x)/x, the radial determinant is nonzero at any such positive a<R: its sine term vanishes, while its remaining cosine term is proportional to k(R-a), with nonzero denominators. Equivalently its exact zero condition is

(1+k^2 a R) sin(k(R-a))-k(R-a) cos(k(R-a))=0,

which fails when k(R-a)=n pi. This is an exact two-sector NECESSARY rejection of the concentric subcase of a complete field, not a finite-mode approximation or an exclusion of general second walls.

For a nonspherical r(theta), angular orthogonality no longer separates the pointwise equations: r varies inside each radial factor and EVERY l couples. Using the previous two equations to reject all such shapes would be false logic. Equation(A7.1), with its all-degree source coefficients, remains unclosed. The actual response contains no exhibited return arc, no near-root, and no paid phase-changing correction.

## Mechanism boundary

Paid: one complete actual original-p field; exact nonzero retained compact source; the whole first wall and actual q_B; a derived rotational restriction on any regular/critical complete return wall; and the exact meridional all-tail return test. The source construction and standard interface have predecessor coverage and are not the outcome of this stage.

First unproved arrow: this specific ACTUAL field has (or cannot have) a second complete smooth meridional complex-zero curve enclosing0 inside R=7/k. Neither the source cutoff, local Cauchy solvability, the ODE normalization, nor the concentric rejection pays that arrow. No finite parameter scan, scattering/MFS computation, source-moment interpolation, or unproved inverse was used.
