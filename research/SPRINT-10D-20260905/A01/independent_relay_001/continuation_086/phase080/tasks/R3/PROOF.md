# Complete scoped proof and executed alternative

This proves exactly STATEMENT.md. It is an author argument; no verifier was invoked. All computations concern full analytic fields, not truncated multipole data. The original problem remains unresolved.

## 1. Physical and geometric foundations

The original scattering problem assigns to each bounded one-sided C∞ obstacle with connected exterior its unique total field U=p+s, where (Delta+k²)U=0 in the exterior, U=0 on the entire boundary, and s is outgoing. We use this exact problem, including the unit incident coefficient. The standard exterior uniqueness and Rellich property are the only scattering foundations required here. Their forms used are: an outgoing homogeneous Helmholtz field with zero full far field is zero outside a ball, hence on any connected domain to which it continues; and the outgoing Dirichlet problem for zero incident and zero boundary data has only the zero solution. For completeness the first follows by expanding outside a ball in spherical harmonics: every mode is a multiple of the outgoing spherical Hankel function and its far-field coefficient is a nonzero constant multiple of that multiplier. Orthogonality sets every multiplier to zero. Constant-coefficient interior unique continuation then propagates the zero. The usual imaginary boundary-flux identity proves homogeneous outgoing Dirichlet uniqueness, followed by this same Rellich argument. No inverse uniqueness theorem is imported.

Since |T(n)|≤1 and n3²+(n1²+n2²)/4 lies in [1/4,1], R is positive C∞ with 0.9≤R≤2.2. Its radial graph is an embedded smooth sphere, bounds a one-sided smooth domain containing the origin, and is strictly star-shaped: each ray crosses the boundary once. Its exterior is connected, since each exterior point can move radially to a common enclosing sphere. The factor T is invariant under rotations by 2pi/3, and on the equator equals cos(3phi), so continuous axial symmetry is absent. At each ring point the boundary radius is 2.2>1. The north pole is exactly (0,0,1). At the north pole the tangent plane is horizontal; this follows either directly from the radial formula or because it is the unique two-dimensional real plane invariant under the nontrivial 2pi/3 rotation. The real scaling and rotation in STATEMENT preserve these properties and transform exp(iy3) exactly to exp(ik d·x), with coefficient one. The obstacle diameter is of order 1/k; no limiting low-frequency argument is used.

## 2. Exact pole independence and physically forced weights

Use k=1, d=e3 coordinates until the final step. Set phi(r)=exp(ir)/r. The far field of b phi(|y-c|) is b exp(−i theta·c), as follows by expanding |r theta-c|=r−theta·c+O(1/r). If a finite sum of these profiles at distinct real centers vanishes on the complete sphere, its outgoing field has zero far field and hence vanishes outside a ball. Its complement of the finitely many centers is connected. Unique continuation makes the sum zero there. Approaching a single center, its coefficient times 1/|y-c| is the only singular term, so that coefficient is zero. This proves linear independence, including the center at zero.

Let Q denote rotation by 2pi/3 about e3. Actual Dirichlet uniqueness gives U_D(Qy)=U_D(y): the obstacle and incident plane are invariant, and rotation preserves radiation. Hence f_D(Qtheta)=f_D(theta). If f_D were a linear combination of the four specified complete pole profiles, rotating and subtracting would give a zero profile whose three ring coefficients are their cyclic differences. Pole independence forces all ring coefficients to be equal. The central coefficient remains free.

Rellich then forces the actual scattered field to equal that complete four-pole outgoing field throughout the true exterior. All poles are strictly inside D. At the north boundary there is therefore an analytic candidate field, defined on both sides of the surface, whose exterior value is the actual total field. The actual boundary condition makes its trace zero on the whole physical boundary patch. It remains to show that no such real patch exists. This reasoning does not assign a passive density or use an approximate source fit.

## 3. The three-ring field: value, quadratic and cubic conditions

Take arbitrary R>0 and common complex b, centers c_j=(R cos(2pi j/3), R sin(2pi j/3),0), and

    V(y)=exp(iz)+b sum_(j=0)^2 phi(|y-c_j|).

At an axial point (0,0,z), set r=sqrt(R²+z²)>0 and t=z/r∈(−1,1). If V=0 there, its summed source value is exactly −exp(iz). Normalize all derivatives at that point by exp(iz). Rotational symmetry gives V_x=V_y=0. Direct differentiation gives

    V_z/exp(iz)=D=t/r+i(1−t),                                  (3.1)
    V_xx/exp(iz)=−Q,
    Q=−(1−t²)/2+(1−3t²)/(2r²)+i(3t²−1)/(2r),                   (3.2)
    (V_xxx−3V_xyy)/exp(iz)=R³ N,
    N=6/r⁴−15/r⁶+i(15/r⁵−1/r³).                               (3.3)

In particular D≠0 because 1−t>0. If V vanished on any embedded real C³ surface through this point, every tangent vector would have zero z component by (3.1), so the surface is locally a real graph z+eta(x,y) with eta(0)=0 and eta_x(0)=eta_y(0)=0.

Differentiating the zero trace twice forces V_xx/V_z real. Its imaginary condition is equivalent to

    r²(1−t)²(1+t)+3t²−1=0.                                  (3.4)

To see the constants without division ambiguity, multiply Q/D by conjugate D. The imaginary numerator is

    [ (1−t²)(1−t)+(3t²−1)/r² ]/2.

For the third derivative conditions, note V_xz=V_yz=0 along the whole axis, since V_x=V_y=0 there. Thus third derivatives of the graph introduce no cross term involving its real second derivatives. The cubic harmonic condition forces (V_xxx−3V_xyy)/V_z real. Since R>0, (3.3) gives

    15+r²(5t−6)=0.                                           (3.5)

Indeed the imaginary numerator of N/D is [15+r²(5t−6)]/r⁶. Eliminating r² from (3.4)–(3.5) gives

    15(1−t)²(1+t)+(3t²−1)(6−5t)
        =3t²−10t+9=0.                                      (3.6)

But 3t²−10t+9=3(t−5/3)²+2/3>0 for every real t. This is an exact contradiction. It excludes a real whole-zero surface germ through the axis at every wavelength and every axial location. It does not rule out all zero curves or all surfaces disjoint from the axis.

## 4. Derivative formulas used to test the central-source repair

Add a central monopole and now fix R=1, z=1. At P=(0,0,1), the ring distance is r=sqrt(2), and the central distance is 1. Define the complete analytic field

    W(y)=exp(iz)+b sum_(j=0)^2 phi(|y-c_j|)+b0 phi(|y|).

Let A=3b exp(i(sqrt(2)−1))/sqrt(2) and B=b0, so the ring and central source values, divided by exp(i), are A and B. Value matching forces B=−1−A.

For a radial source at distance r define the exact normalized tensors

    L(r)=i/r−1/r²,
    M(r)=−1/r²−3i/r³+3/r⁴,
    N(r)=−i/r³+6/r⁴+15i/r⁵−15/r⁶,
    O(r)=1/r⁴+10i/r⁵−45/r⁶−105i/r⁷+105/r⁸.                  (4.1)

They follow by differentiating phi: partial_xx phi/phi=L+v_x² M; partial_xxz phi/phi=v_z M+v_x²v_z N; and partial_xxxx phi/phi=3M+6v_x²N+v_x⁴O, where v=y-c. The third harmonic is (partial_xxx−3partial_xyy)phi/phi=(v_x³−3v_xv_y²)N. The formula for partial_zz is L+v_z²M. These are ordinary exact derivatives of exp(ir)/r.

For the triangle, the averages of c_x², c_x⁴ and c_x³−3c_xc_y² are respectively 1/2, 3/8 and 1. Write L,M,N,O for their values at sqrt(2), and L0,M0 for the values at 1. Normalize every derivative of W at P by exp(i). Then

    D=W_z/exp(i)=1+c A,
    c=1/2+i(1/sqrt(2)−1),
    H=W_xx/exp(i)=1−i+h A,
    h=L+M/2−L0,
    T=(W_xxx−3W_xyy)/exp(i)=−A N,                           (4.2)
    X4=W_xxxx/exp(i)=A(3M+3N+3O/8)+3B M0,
    XXZ=W_xxz/exp(i)=A(M+N/2)+B M0,
    ZZ=W_zz/exp(i)=−1+A(L+M)+B(L0+M0).                     (4.3)

All these constants belong to Q(sqrt(2),i). Reflection in y=0 and C3 symmetry give W_x=W_y=W_xz=W_yz=0 at P. Its third transverse Taylor polynomial is a multiple of x³−3xy², so W_xxx=T exp(i)/4. There is no truncation of W in these derivative identities.

## 5. Solving the lower conditions and testing the next exact equation

First suppose D≠0. A real zero graph through P has z=1+a x²+b3 x³+c4 x⁴+o(x⁴) along y=0. Therefore

    a=−H/(2D)∈R,   b3=−T/(24D)∈R.                         (5.1)

These are the full quadratic/cubic phase requirements. Let v=h−(1−i)c and w=A/D. Then

    H/D=1−i+v w,  T/D=−N w,  1/D=1−c w.                 (5.2)

The cubic condition means w=gamma/N for real gamma. The quadratic condition then gives gamma=1/Im(v/N). Here Im(v/N)=(92−108 sqrt(2))/347 is nonzero. Thus there is exactly one regular candidate A=w/(1−c w). Direct exact arithmetic gives

    A=[−98848−17661 sqrt(2)+i(11416+13968 sqrt(2))]/57193,
    B=−1−A,
    D=[5217−(1141/2)sqrt(2)+i(86895−24779 sqrt(2))]/57193,
    a=−[2675+1363 sqrt(2)]/7432,
    b3=−7981/89184−(3123/29728)sqrt(2).                    (5.3)

Here D≠0, for example its imaginary part is positive: 86895>2*24779 and sqrt(2)<2. Both a and b3 are real, so the added central source ACTUALLY repairs the previous quadratic/cubic mismatch at the derivative level. This repair is not merely proposed.

At degree four in the exact composite trace W(x,0,1+a x²+b3 x³+c4 x⁴+o(x⁴)), all lower coefficients vanish and the remaining condition is

    c4 + Q4=0,
    Q4=[X4/24+a XXZ/2+a² ZZ/2]/D.                         (5.4)

The o(x⁴) remainder cannot change this necessary derivative identity. Substituting (4.1)–(5.3) gives exactly

    Im Q4=2070681/27617312+(4240421/55234624)sqrt(2)>0.     (5.5)

No real c4 can satisfy (5.4). The complete nonzero residual is retained: it is not projected away or replaced by the vanishing lower jets. The script ring_exact.py uses only Fraction arithmetic in the four-dimensional rational algebra Q(sqrt(2),i), verifies (5.1) exactly, and outputs the nonzero exact value (5.5). An independent part of the same script expands the ORIGINAL exp(i distance)/distance kernels along the real graph using formal square-root, exponential and inverse power series; it does not reuse the differentiated tensors. With c4=−Re Q4, its coefficients through degree three vanish exactly and its degree-four coefficient divided by D is exactly i Im Q4. The displayed formulas also make the calculation directly reproducible without software.

This also controls the actual local trace remainder. Every source stays at distance at least 1 from P, so W is analytic on the ball of radius 1/2 about P. For any fixed real C⁴ graph with the matching lower jets, the exact composite trace satisfies

    W(x,0,1+a x²+b3 x³+c4 x⁴+o(x⁴))
       =exp(i) D [c4+Q4] x⁴+o(x⁴).

Since |c4+Q4|≥Im Q4>0, for all sufficiently small nonzero x (with a threshold allowed to depend on this graph), its modulus is at least |D| Im Q4 |x|⁴/2. Thus the obstruction is to the FULL analytic source-field trace on any such real wall; it is not a claim inferred from a finite numerical residual. No uniform C⁴-family neighborhood or full physical source approximation bound is asserted.

If D=0, then A=−1/c. A horizontal real zero graph would require H=0 already at quadratic order. But H=−v/c, and v≠0 since Im(v/N)≠0. This critical case therefore cannot evade the obstruction. In the actual physical application the boundary graph is horizontal independently of whether W has a nonzero derivative, by the explicit geometry from Section 1.

## 6. Concluding the actual full-response constraint

If the actual f_D belonged to the four-source span, Section 2 would force equal ring coefficients and actual exterior equality with W. The complete physical zero boundary at P would then supply a real C∞ horizontal zero graph. Sections 4–5 exclude every coefficient choice, including the critical case. This proves (A). Since the proposed profile space is finite dimensional in L²(S²), it is closed; a point outside a closed set has strictly positive distance from it. No numerical value or uniform bound over arbitrary obstacles is asserted for that distance.

The physical rescaling from Section 1 preserves equality of full profiles: in normalized coordinates f_phys(theta)=k^(−1) f_dimensionless(Oᵀtheta). Nonzero scalar multiplication and this real rotation take the four source span to exactly the span stated in STATEMENT.md. Hence the argument uses the original fixed k,d throughout, not a different incident experiment.

## 7. Dependencies, hostile limits and first unsupported line

Dependencies are only the original well-posed actual Dirichlet scattering problem, outgoing uniqueness/Rellich and interior unique continuation, elementary smooth radial-graph geometry, direct derivatives, and exact rational arithmetic. No C084/C085 hypothetical-pair reduction or added-ball robustness is used. Native theorem search for this precise three-source question returned no relevant theorem, so no search hit is imported as a proof premise. The historical phase027 one-center and two-center pole exclusions were screened for duplication; they do not assert this noncollinear three-ring/four-source axial result and are not needed in the proof.

An arbitrary smooth obstacle need not have C3 symmetry, and a toroidal obstacle can avoid the incident axis. Unequal ring coefficients may then occur. Arbitrary additional source centers or an infinite outgoing expansion are outside this exclusion. The actual field f_D exists and is nonzero (zero scattering would leave a plane with nonzero modulus on a nonempty wall), but it is not computed by this source ansatz. Changing the incident plane to a standing wave or choosing a passive surface density freely would change the tested problem and is not permitted here.

The first unsupported implication would be to infer from failure of these finite source returns that EVERY actual outgoing field fails two-wall matching. We do not make that inference. Original all-class uniqueness/exact admissible counterpair remains UNRESOLVED.
