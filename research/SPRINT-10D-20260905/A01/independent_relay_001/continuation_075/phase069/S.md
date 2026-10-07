# Rational-angle contact compatibility, physical twisting-zero restrictions, and a two-phase circular exclusion

Fix the original k>0,d in S^2 and the SAME coefficient-one incident p(x)=exp(ik x dot d). Let D1,D2 be bounded open one-sided C-infinity obstacles in R3, with connected exteriors; their components and boundary components need not be connected. Let U_j=p+u_j^s be their actual sound-soft fields, zero on WHOLE boundaries, with only u_j^s outgoing. Suppose their complete complex far fields agree. Let E be the unbounded common exterior. Every contact below is exposed to E; equality in inaccessible components or inside solids is never assumed.

## A. Complete formal normal compatibility at any fixed rational angle

Let gamma be an entire smooth closed transverse contact curve, with periodic arclength s, and constant common-fluid sector angle alpha=p0*pi/q in (0,pi), gcd(p0,q)=1. If theta is the angle between outward normals n1,n2, alpha=pi-theta. Choose the genuinely orthonormal frame e2=n1, e1=(n2+cos(alpha)n1)/sin(alpha), and t=gamma'. Define kappa_i,tau by t'=kappa1 e1+kappa2 e2, e1'=-kappa1 t+tau e2, e2'=-kappa2 t-tau e1. Put a=1-kappa1 X-kappa2 Y, J=-Y partial_X+X partial_Y, D=partial_s-tau J.

Let v1=(1,0), w1=(0,1), v2=(cos alpha,sin alpha), w2=(-sin alpha,cos alpha). Write the actual wall graphs in the normal tube as r v_i+f_i(s,r)w_i, where f_i has zero constant/linear terms. Write P_j for the homogeneous degree-j transverse Taylor coefficient of the common actual field jet. Then P0=P1=0, a finite first nonidentically zero degree n exists, q divides n, and P_n=A(s) Im(X+iY)^n with smooth periodic A not identically zero.

Every subsequent degree is determined by the following exact finite recursion, which retains all actual wall jets, curvature, twist and tangential derivatives. Given lower P_l, set

 F_(j-2)=[degree j-2]{(kappa dot grad)/a-a^-1 D(a^-1D)-k^2} sum_(l<j)P_l,
 b_ij=-[r^j]sum_(l<j)P_l(s,r v_i+f_i(s,r)w_i).

For F=sum_(l=0)^(j-2)F_l X^(j-2-l)Y^l define R_jF=sum_(l=0)^j c_l X^(j-l)Y^l by c0=c1=0 and

 c_(l+2)=[F_l-(j-l)(j-l-1)c_l]/[(l+2)(l+1)].

Then P_j=R_jF+b_1j Re(X+iY)^j+d_j Im(X+iY)^j. If q does not divide j, d_j=[b_2j-R_jF(v2)-b_1j cos(j alpha)]/sin(j alpha). If q divides j, solvability is exactly

 b_2j-R_jF(v2)-b_1j cos(j alpha)=0;                       (R_j)

d_j is free at that degree, subject to all later conditions. All coefficients must be smooth periodic functions. The same algebra is valid for their formal tangential Taylor series at any fixed point.

At the first subsequent resonance j=n+q, (R_j) is a real linear differential equation in A of order at most 2 floor(q/2). Its dependence on the new highest wall jets is exactly

 L_lower[A]+n cos(n alpha)[(-1)^p0 f_1,q+1-f_2,q+1]A=0,

where L_lower is specified by the preceding finite recursion using only wall orders2 through q and the curvature/twist and their derivatives. No n+2 orthogonal formula is transplanted to another angle.

This is necessary and sufficient for a specified sequence of coefficient functions to be a FORMAL normal jet satisfying all PDE and wall Taylor identities. It does not assert convergence, local PDE realization or global outgoing realization of an arbitrary compatible jet.

## B. Actual orthogonal contact at all types of twist zero

For this part use the orthogonal OUTWARD normal frame (n1,n2) and tau=<n1',n2>, with actual wall graphs

 X=a2 Y^2+a3 Y^3+O(Y^4), Y=b2 X^2+b3 X^3+O(X^4), delta=a3-b3.

No nonzero-twist assumption is made. The globally first nonidentically zero transverse coefficient is A(s) Im(X+iY)^n for an even n>=2, and the exact undivided identity holds at every point:

 tau A'+tau' A/2=(n+1)delta A.                           (B1)

At EACH point s0, choose instead the least transverse coefficient whose full tangential Taylor series is nonzero. Such a coefficient exists by actual finite boundary order. Its degree n0 is even>=2 and its scalar series has a finite order m>=0. If tau has finite zero order ell>=1 at s0, then delta has EXACT order ell-1, and, denoting leading Taylor coefficients by brackets,

 [delta]_(ell-1)/[tau]_ell=(m+ell/2)/(n0+1)>0.             (B2)

If tau is flat at s0, delta is flat there. These are actual same-data necessary conditions; no finite order of the globally first smooth A at higher-order/flat zeros is assumed. In particular a wrong order, wrong sign or ratio outside the displayed integer possibilities excludes the original same-data antecedent for a pair having this exposed contact germ.

If ALL zeros of tau on the closed curve are simple (including the case of no zeros), the globally first A has finite order m_i at each zero s_i, is nonzero elsewhere, and has genuine two-sided smooth matching. The same even n works at every zero and (n+1)delta(s_i)=(m_i+1/2)tau'(s_i). Put L=length(gamma), M=sum_i m_i and on the real arclength lift

 R(s)=product_i[2 sin(pi(s-s_i)/L)]^m_i,
 h=((n+1)delta-tau'/2)/tau-R'/R away from the zeros.

Then h extends smoothly and periodically. Necessarily M is even and integral_0^L h(s) ds=0. Conversely these two conditions and the local integer relations are sufficient ONLY for a nontrivial smooth periodic solution of scalar equation(B1), namely A=c R exp(integral h). They are not sufficient for the complete jet or physical pair.

For arbitrary zero sets, including identically zero twist, the global A obeys

 (tau |A|^2)'=2(n+1)delta |A|^2,
 integral_gamma delta |A|^2 ds=0.                        (B3)

Thus a one-signed delta whose zero set has empty interior excludes the actual same-data pair on this specified curve. If tau is identically zero on an open interval, delta is identically zero there by the pointwise flatness conclusion. No zero set is deleted and no principal value is used.

## C. A genuinely nonorthogonal two-phase physical exclusion

There is no actual original same-data pair possessing an entire exposed contact CIRCLE of radius R with the following jets. Let s mod 2pi R be arclength, e1 the inward radial vector, and e2 a fixed axial unit vector, with the actual common-fluid sector 0<phi<alpha, alpha=p0*pi/3, p0=1 or2. In the graph convention of A suppose

 f_i,2=f_i,3=0 for i=1,2,
 D4(s):=f_2,4(s)-(-1)^p0 f_1,4(s)>=0 everywhere.

Every higher wall jet and the geometry away from the circle is unrestricted; no whole-obstacle rotational symmetry is required. Write kappa=1/R. For any nonzero real physical linear combination of Re U and Im U, its first transverse degree n is divisible by3, and its leading amplitude necessarily solves

 A''+kappa^2 A/4=c_n D4 A,
 c_n=8(n+1)(n+2)/(kappa sin alpha).                       (C1)

If D4=0 there is no nontrivial periodic amplitude. If D4>=0 is not identically zero, across ALL possible n there is at most one degree admitting a nontrivial real periodic amplitude, and that periodic kernel is one dimensional. Cancelling the leading profile of Re U and Im U would then force a prohibited higher degree. The actual unit plane guarantees their real linear independence. This proves the stated physical exclusion, rather than inferring whole-field phase locking from a single leading coefficient.

## D. A full local hostile test at negative quartic defect

For every k>0,R>0 there is an explicitly specified ENTIRE Cartesian Helmholtz field U_*=(x+i y)W(x^2+y^2,z), given by the finite formula in the proof, whose real and imaginary parts are independent on a full circular tube. It vanishes on two complete local analytic sheets meeting along the whole circle rho=R,z=0 with common sector angle pi/3, f_1=0, f_2,2=f_2,3=0 and f_2,4=-3 kappa^3 sin(pi/3)/640<0. Thus its complete convergent local jet and genuine two-phase matching survive the general recursion outside C's sign hypothesis. It is not an actual unit-plane scattering field: agreement on an open exterior set with such a field would propagate to the entire connected exterior and contradict its zero trace on the far part of the plane z=0. This excludes realization of this specified entire field only, not every field sharing finite contact jets.

## Exact scope

These are restrictions on actual pairs with the stated exposed contact geometry, a complete formal compatibility method, and a specified new nonorthogonal exclusion. There is no reduction of arbitrary competitors to these geometries. No original full-class uniqueness or admissible same-plane counterpair is claimed. The original problem remains UNRESOLVED. Finite exact arithmetic diagnostics, author follow-through and later applications are outside this statement.
