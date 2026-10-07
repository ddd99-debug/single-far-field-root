# Complete proof — actual two-response correction and its tested boundary

The exact statement is supplied in full alongside this proof. This proof supplies all bearing arguments. No verifier verdict is a premise. The only field considered on each obstacle is its own full actual unit-plane response. The crossing wall is never used as a target inside the other solid.

## 1. Normalizations and the full low-frequency inverse

For a smooth bounded solid D with connected exterior, use the Laplace single layer
 S_0 phi(x)=integral_(Gamma) phi(y)/(4pi|x-y|) dS_y.
It is an isomorphism H^(-1/2)(Gamma)->H^(1/2)(Gamma) in three dimensions. Here is the precise foundation needed. The harmonic single layer is continuous across Gamma, its normal derivative jump (interior minus exterior, with normal out of the solid) is phi, and its energy on the two sides is <phi,S_0 phi>. The energy is positive unless phi=0, including all components. Surjectivity can also be seen without an interior spectral assumption: solve the harmonic interior and decaying exterior Dirichlet problems with a given H^(1/2) trace; glue their values and take the derivative jump. Green's identity reconstructs their union as the single layer of that H^(-1/2) jump. Variational Dirichlet solutions follow by a trace extension and energy minimization; the exterior decaying energy space in dimension3 has the Sobolev inequality, so constants at infinity are excluded. The trace/jump maps are bounded, and the inverse is bounded by the bounded inverse theorem. For smooth data on a smooth surface the densities are smooth by local elliptic regularity. These facts do not require a connected boundary.

For real small t define S_t by replacing 1/(4pi r) with exp(itr)/(4pi r). As operators between the same spaces,
 S_t=S_0+it L/(4pi)+t² B_t,   L phi=integral phi,
where B_t is analytic in complex t near0 in operator norm. To check the regularity behind this assertion, expand the kernel:
 sum_(n>=1) (it)^n |x-y|^(n-1)/(4pi n!).
The first term is a smooth constant kernel. In a finite collection of smooth surface charts the next kernel |x-y| and its tangential derivatives have at worst the integrable weak singularities of an operator of order-3. Its map H^(-1/2)->H^(1/2) is bounded; this also follows by differentiating once, applying the weakly singular integral bound and interpolating its adjoint bounds. Higher terms are smoother, and their norm bounds on a fixed compact surface grow at most by a polynomial in n times its diameter to the n; the factorial gives normal convergence on bounded t disks. This proves the stated operator analyticity with the complete kernel, not a finite angular approximation.

Write N=||S_0^-1|| and
 D_1=sup_(0<|t|<=1) ||S_t-S_0||/|t| < infinity.
One may decrease the radius1 if using a particular finite atlas; this changes only a fixed finite constant. For |t|<=r_D:=min{1,1/(4ND_1)}, with the second term omitted if D_1=0, the inverse is the norm-convergent Neumann series
 S_t^-1=[Id+S_0^-1(S_t-S_0)]^-1 S_0^-1,
of norm at most2N. This is an inverse for the actual direct boundary equation, NOT a shape or far-field inverse.

Let sigma=S_0^-1 1, Q=integral sigma, C=Q/(4pi), z=Q^-1 integral y sigma(y)dS. The equilibrium potential S_0 sigma is1 inside the solid and on its whole boundary, harmonic outside, and decays. Maximum principle and Hopf's lemma give sigma=-partial_nu(S_0 sigma)>0 on the whole smooth boundary; hence Q>0. Its normalized surface measure is the equilibrium probability measure, and cap(B_a)=a in this normalization.

The outgoing layer s_t=S_t phi_t with phi_t=-S_t^-1 exp(it d·x) has exactly the sound-soft trace -exp(it d·x). For real t>0 it is outgoing and therefore equals the unique actual scattered field. The outgoing Dirichlet uniqueness proof is the imaginary part of Green's identity followed by the full spherical-harmonic expansion outside a surrounding sphere: the imaginary outward flux is t||f||², zero far field forces every outgoing Hankel coefficient to vanish, then interior unique continuation in the true exterior gives zero. This uses all modes. Boundary smoothness follows from elliptic regularity. At zero, the harmonic inverse just established provides the analytic continuation in the parameter, not an outgoing total field.

Differentiate the complete equation, writing phi_t=phi_0+it phi_1+O(t²):
 phi_0=-sigma,
 S_0 phi_1-C=-d·x,
 phi_1=-S_0^-1(d·x)+C sigma.
Symmetry of the real Laplace layer gives
 integral phi_1=-Q d·z+4pi C².
The actual far field, with s_t(x)=exp(it|x|)F_D(t,hat x)/|x|+O(|x|^-2), is
 F_D(t,omega)=(1/(4pi)) integral exp(-it omega·y)phi_t(y)dS_y
 =-C+it[C²+C(omega-d)·z]+t² R_D(t,omega).                 (1)
This is holomorphic with values in C^m(S²) for every finite m on a fixed smaller disk. In particular R_D is bounded in the complete L²(S²), without any harmonic cutoff. Kernel and inverse differentiation give its parameter derivatives as well. The whole original incidence generated phi_1; neither its constant nor its directional term is independently prescribed.

For later use every constant can be prescribed from these full operators. Take a common positive radius r smaller than both r_(D_+) and r_(D_-), and let M be1 plus the maximum of the complete L² norms of F_(D_j)(zeta) on |zeta|<=r/2. This is finite by the inverse and analytic kernel bounds above. For real s in[1/2,3/2] and translations v in the closed ball of radius100, all required similarity fields are given EXACTLY by
 F_(q+s(D-q)+v)(t,omega)
 =s exp(it(d-omega)·[(1-s)q+v]) F_D(st,omega).            (2)
The identity follows by applying the original unit-plane boundary problem after the change of variables x=(1-s)q+v+s y; its incident factor is exp(it d·[(1-s)q+v]), and its outgoing far-field factor is the opposite observation phase. Thus it is the actual full response, not a frozen-load ansatz.

Choose tau<=min{r/16,1/16}. Formula(2) is analytic for complex s in a fixed disk-neighborhood of[1/2,3/2] of radius1/8 and complex |t|<=4tau. All its norms are bounded by a finite explicit multiple of M exp(8tau(3 max|q_j|+100)); the exact harmless multiplier can be enlarged. Cauchy's integral formula, on smaller s and t disks, bounds every derivative in s up to2 and the Taylor remainder in t up to order2. In what follows A is1 plus the maximum of:
- the L² norms of the real polynomial B_s in (7) below and its first two s derivatives;
- the L² norms of the remainders R_s and their first two s derivatives for 0<=t<=tau,lambda<=s<=1;
- the sum of the two L² order-t² remainder bounds for every similarity in(2) with lambda<=s<=1,|v|<=100.
All maxima are over compact parameter sets and are finite by the just-proved full inverse and Cauchy bounds; alternatively the displayed Neumann/Cauchy upper bounds prescribe an A at least this large. This definition is not circular: the domains, their Laplace inverses, kernels and equilibrium data determine it, before the positive t or any correction is chosen. It is not an assumption of convergence or a missing inverse for -Delta.

## 2. Complete finite geometry and quantitative bounds

Let H(x1,x2,x3)=(x1,x2,-x3), Z=10^12, c=(7,0,Z), J(x)=Z²[(x-c)/|x-c|²+c/|c|²]. Both old tori and the balls used below lie in B_6. Their single exteriors and common exterior are connected. A direct meridian proof is included in the reused geometry appendix: the two meridian disks both contain(4,0), their union is star-shaped there, its half-plane complement joins the axis and infinity, and fixed-azimuth paths lift. Inversion is a diffeomorphism away from c; deleting a fluid point from a connected open subset of R³ preserves path connectedness by small detours. Compact solids avoid c; after inversion c itself is fluid. This proves connectedness of each image exterior. Similarities preserve it. The old entire non-C3 geometry and its proof, not just a verdict, are reproduced in the appendix. Its curvature calculation is not claimed anew.

For x,y in B_6,
 |Jx-Jy|/|x-y|=Z²/(|x-c||y-c|),
and Z-6<=|x-c|<=Z+7. Consequently this ratio is in[1-e,1+e], e=30/Z. Also
 sup_(B_6)|Jx-Hx|<=1200/Z.                              (3)
For completeness a generous elementary derivative estimate suffices: DJ=Z²|x-c|^-2(Id-2u tensor u), u=(x-c)/|x-c|. At0 its difference from H is at most30/Z; on B_6 the change of the scalar factor is at most30/Z and the change of the reflection factor at most80/Z, using |x-c|>=Z-6. Thus ||DJ-H||<=200/Z, and J0=0 proves(3). All numbers here are loose at Z=10^12. The same formula shows C^m closeness for every fixed m; all actual surfaces remain analytic embedded one-sided tori. No Helmholtz field is inverted in this proof.

The old closed balls B_(1/4)(p_±), p_±=(4,0,±1), lie strictly in their respective K_± and outside the other closed torus: distance to the appropriate circular centerline is1/2 and to the other is3/2, and this distance is1-Lipschitz. The spare clearance is at least1/4. Their J images are exact balls with
 q_±=Z²[(p_±-c)/(|p_±-c|²-1/16)+c/|c|²],
 r_±=Z²/[4(|p_±-c|²-1/16)].
We have r_±>1/5 and
 |q_±-Hp_±|<=1201/Z<10^-8.                              (4)
Indeed the ball-center correction to Jp has length at most1/Z, and(3) bounds the rest. Therefore P_±=B_(1/10)(q_±) has clearance at least1/10 from its own wall and the other solid: the larger image ball is contained in its own solid and disjoint from the other closed solid. In particular the image pair is mutually noncontained. A corresponding image of a small ball around(4,0,0) is inside both, so the initial pair intersects. The tiny similarity displacement used later also preserves an interior common ball if desired; no whole opposite-wall trace is evaluated.

## 3. Strict capacity gap from the actual electrostatic Green kernel

This section is a real Laplace calculation, used only to control coefficients of the actual Helmholtz solutions in(1). It is not an auxiliary incident wave replacing p.

Use the Coulomb kernel 1/|x-y| for this section, so equilibrium probability energy has minimum1/C and cap(B_r)=r. For K_0={(rho-4)²+x3²<1} let G_K(x,c)=1/|x-c|-H_K(x,c) be its positive exterior Dirichlet Green function. H_K is harmonic through the pole and has boundary g_c(y)=1/|y-c|. Write S for the Coulomb single layer and phi_c=S^-1 g_c. The extension of its single-layer field into K equals g_c since the pole is outside. With this Coulomb normalization the exact jump is partial_nu^int(S phi)-partial_nu^ext(S phi)=4pi phi. Consequently the jump formula gives
 phi_c=(1/(4pi))partial_nu G_K(·,c)>0 on the whole boundary
by positivity of G and Hopf's lemma. In particular it is NOT being asserted that S^-1 preserves every arbitrary positive datum.

By symmetry of S,
 H_K(c,c)=<g_c,S^-1g_c>,
 partial_(c3) H_K(c,c)=2<partial_(c3)g_c,phi_c>.          (5)
The first identity evaluates the induced single layer at c. Parameter differentiation is legitimate because c is a positive distance from the compact wall and S^-1 is fixed. Whenever c3>1, partial_(c3)g_c(y)=-(c3-y3)/|y-c|³<0. Hence the derivative in(5) is strictly negative.

The capacity of I(K) is H_K(c,c). To check rather than import this formula, at y in its true exterior put x=I(y). The harmonic function
 v(y)=1-|y-c|^-1 G_K(x,c)=|y-c|^-1 H_K(x,c)
has boundary1 and decays at infinity, and is regular at y=c because that point corresponds to infinity of the decaying Green field with its correct leading term. Equivalently verify this at the removable point using the harmonic expansion at infinity. Its leading term at infinity is H_K(c,c)/|y|. Thus it is precisely the equilibrium potential and has the asserted capacity. This uses the Laplace Kelvin identity, not a constant-k Helmholtz transport. Translation leaves capacity unchanged and multiplication by Z² multiplies it by Z².

Since K_±=K_0±(1/2)e3,
 C_+=Z² H_K((7,0,Z-1/2),(7,0,Z-1/2)),
 C_-=Z² H_K((7,0,Z+1/2),(7,0,Z+1/2)).
Strict decrease proves C_+>C_-. A quantitative ratio requires no guessed capacity values. On Gamma_(K_0) the corresponding g_+,g_- satisfy g_+<=q g_-, q=1+1/(Z-3/2)<=1+2/Z. Positivity of phi_+ and energy Cauchy-Schwarz give
 H_+=<phi_+,g_+> <=q<phi_+,g_-> <=q sqrt(H_+H_-).
Thus H_+/H_-<=q² and lambda=H_-/H_+>=q^-2>=1-4/Z.

## 4. Capacitary-center bounds, including their quantitative proof

Let mu_0 be the equilibrium probability measure of HK_j. Rotational and horizontal reflection symmetry of K_0 imply its center is0; translation and reflection give centers -(1/2)e3 and +(1/2)e3. The capacities of these reference tori are between1 and6: each contains a unit ball and lies in B_6. These capacity bounds follow immediately by the variational energy characterization and monotonicity under inclusion.

Pull the equilibrium probability measure of D_j back by J to K_j (or by JH to HK_j), calling it nu. By(3)'s metric estimate, Coulomb energies satisfy
 I(nu)<=((1+e)/(1-e)) I(mu_0) <=(1+4e)/C_0.
The equilibrium potential of mu_0 is exactly1/C_0 throughout the whole reference solid, not just almost everywhere on its boundary. Therefore the signed measure eta=nu-mu_0 has mass0 and
 I(eta)=I(nu)-1/C_0 <=4e/C_0 <=4e.
Its support lies in B_6. Positivity and the moment bound used here can be proved directly from the Coulomb energy:
 I(eta)=(1/(4pi)) integral_R³ |grad V_eta|².
The exterior dipole term is m·omega/r², m=integral x d eta. Orthogonality of all spherical harmonics in the exterior energy gives
 I(eta)>=2|m|²/(3·6³).
This uses a lower bound from one term of a NONNEGATIVE complete energy, not an unbounded tail deletion. Approximate finite-energy measures smoothly if needed and pass by energy continuity. Consequently |m|<=36 sqrt(e). Pushing forward adds at most1200/Z by(3), so
 |z_j-H(center K_j)| <=1200/Z+36sqrt(30/Z)<1/1000.        (6)
The last strict inequality follows on squaring the positive margin; geometry_bounds.py repeats it using exact rational comparisons only. There is no acoustic numerical certificate in that file.

The same energy comparison gives (1-e)C_0<=C_j<=(1+e)C_0, hence C_j>0.99. The similarity lambda<=s<=1 about q_j has capacity sC_j and center q_j+s(z_j-q_j). Its surface remains within B_7, since q_j and D_j lie there and this is a convex combination of their points. Its maximal displacement from D_j is at most14(1-lambda)<=56/Z<10^-8. Thus every P_j remains strictly inside its own moved solid and outside the other throughout the one-wall path: each originally had clearance at least1/10, and the ambient similarity and its inverse move these compact sets by less than10^-7. This also proves the claimed finite support and uniform positive self-access; the fixed analytic tori are being scaled by s>=lambda>0.999, with no topology change or closing hole.

The numerical labels in this paragraph are deliberately generous proven rational bounds, not fitted geometric samples.


## 5. The actual complete residual and a finite real correction

Set d=e3 in the dimensionless problem only. Denote F_+(s,t)=F_(D_+(s))(t), F_-(t)=F_(D_-)(t). The original physical fields at fixed k,d are obtained below by exact scaling/rotation. From(1)-(2),
 F_+(s,t)-F_-(t)
 =-[sC_+-C_-]1+it B_s+t² R_s,                          (7)
 B_s(omega)=(sC_+)²-C_-²
 +(omega-e3)·[sC_+ z_+(s)-C_- z_-],
 z_+(s)=q_++s(z_+-q_+).
The bounded full remainders R_s and their two s derivatives are those included in A in section1. Formula(7) is an expansion of two separate actual exterior solves, with all self-interactions through their full single-layer inverses. These are not two obstacles scattering simultaneously off each other; the original inverse problem compares two direct problems. No cross-wall evaluation through either solid is used.

Let g=C_+-C_->0, rho=1-lambda=g/C_+<1. For t<=tau, t<=1, all the bounds built into A give
 ||F_+(1,t)-F_-(t)|| >=sqrt(4pi)g-2At,
 ||F_+(lambda,t)-F_-(t)|| <=2At,
 ||[F_+(1,t)-F_-(t)]-rho partial_s F_+(1,t)|| <=4At.      (8)
In the last line the constant term cancels exactly because rho C_+=g; no first-order phase term was discarded. Taylor's theorem along the real s interval, applied to the complete Banach-valued function, gives
 ||F_+(lambda,t)-F_+(1,t)+rho partial_s F_+(1,t)||
 <=(rho²/2) sup_s ||partial_s² F_+(s,t)||
 <=At rho².                                             (9)
The improvement from a generic O(rho²) estimate to O(t rho²) is justified: the entire order-zero term -sC_+ is exactly linear in s, while both the actual imaginary first-order term and the complete remainder were differentiated and retained.

The t prescribed in the statement is strictly positive and finite because g>0 and tau,A are finite positive constants of the fixed fully specified surfaces. It satisfies 4At<=sqrt(4pi)g/8 and 2At<=sqrt(4pi)g/16. Hence(8) implies both claimed contraction factors1/4, with room to spare, and the initial nonzero lower bound. These are exact function-space inequalities, not numeric enclosures at an unspecified frequency. No limiting zero-sized geometry is used as an endpoint: THIS t is fixed once before the path.

For epsilon=t/k and Re3=d define
 U_phys(x)=U_dimensionless(R^-1 x/epsilon;t,e3).
Its incident term is exp(it e3·R^-1x/epsilon)=exp(ik d·x), coefficient exactly one. Its scattered part is outgoing at k, its whole boundary value is zero, and
 f_phys(hat x)=epsilon F_dimensionless(t,R^-1hat x).     (10)
The surface geometry is a similarity, preserving smoothness, one-sidedness, connected exterior and distinctness. Rotations preserve the sphere area measure. Multiplying(8)-(9) by epsilon proves A and B, including the nonlinear remainder (A/k)t²rho².

To verify the real-control identification, parameterize the plus wall by
 x(u)=epsilon R[q_++(1-rho u)(y-q_+)], y in Gamma_(D_+).
Its velocity is -epsilon rho R(y-q_+), and its current normal is R nu(y). Thus its actual normal velocity is the REAL scalar -epsilon rho(y-q_+)·nu(y). Differentiating the TRUE zero trace gives, on the whole current wall,
 w=-h partial_nu U.
The derivative w is outgoing because the same fixed plane is independent of u. It solves the homogeneous Helmholtz equation in the actual current exterior and hence is the actual Eulerian response. Existence and differentiation also follow directly from(2) and the already controlled analytic inverse; uniqueness identifies the fields. At u=0 its far field is -epsilon rho partial_s F_+(1,t), exactly the derivative used in(8). The fixed minus obstacle contributes zero. No independent complex boundary control has been introduced.

The material velocity norm of order m is exactly epsilon rho times the C^m norm of R(y-q_+) on the chosen fixed embedding charts; its normal version is epsilon rho||(y-q_+)·nu||_(C^m). Its integrated C0 displacement is at most14 epsilon rho. It is analytic in space and smooth on the full finite time interval, so all finite regularity bounds are actual. The fixed balls epsilon R P_j have positive radius epsilon/10 throughout and remain exclusive by section4. The field may change strongly in a relative asymptotic coefficient even though no ball, surface area or channel disappears.

## 6. The complete next direction and the protected-similarity floor

First, at s=lambda the capacitary terms agree exactly and(7) reads
 F_+(lambda,t)-F_-(t)
 =it C_-(omega-e3)·[z_+(lambda)-z_-]+t²R_lambda.         (11)
By(4),(6), z_+(lambda) has third coordinate less than-0.499 up to the negligible displacement56/Z, while z_- has third coordinate greater than0.499. Thus this leading term is nonzero. Its degree-one projection has L² norm
 t C_- sqrt(4pi/3)|z_+(lambda)-z_-|.
This is why capacity matching is not a full match. Formula(11) is not an auxiliary dipole source: it is a coefficient of the actual two full solutions, with the full O(t²) remainder controlled.

Now let both dimensionless obstacles be
 E_j=q_j+s_j(D_j-q_j)+v_j, lambda<=s_j<=1,
and retain the closed ball P_j inside E_j (the additional exclusivity requirement can only restrict the family). From the inclusion of its center q_j, |v_j|<=14: there is a point y in the closure of D_j such that q_j=q_j+s_j(y-q_j)+v_j, and |y-q_j|<=14. These are therefore in the compact similarity parameter box used to define A.

Put m_+=min_(D_+) x3 and M_-=max_(D_-) x3. From(3)-(4),
 q_+,3-m_+ <=1/2+2 eta_b,
 M_- -q_-,3 <=1/2+2 eta_b,
 eta_b=1201/Z.
The entire vertical diameter of the retained ball, not just its center, must lie within the corresponding body's vertical extent. Therefore
 v_+,3 <= -1/10+s_+(q_+,3-m_+) <=2/5+2eta_b,
 v_-,3 >=  1/10-s_-(M_- -q_-,3) >=-2/5-2eta_b.         (12)
These inequalities do not assume star-shapedness of the torus or radial access through its hole.

Let z_j^*=q_j+s_j(z_j-q_j)+v_j be the ACTUAL capacitary centers of E_j. The third coordinate z_+,3-q_+,3 is positive, and z_-,3-q_-,3 negative, by(4),(6). Since s_j<=1, (12) gives
 z_-^*·e3-z_+^*·e3
 >=0.998-0.8-4eta_b >0.19.                              (13)
Their capacities are C_j^*=s_j C_j>0.99lambda>0.98.

Translate BOTH obstacles by -z_-^*, only as an exact comparison identity. The norm of their full far-field difference is unchanged because both far fields are multiplied by exp[-it(e3-omega)·z_-^*], whose modulus is1 for real t. This does not change either original incident amplitude: it is the exact coefficient-one translation law(2), not a physically chosen extra phase for one field. In the translated pair the minus capacitary center is0, and the plus center is z_+^*-z_-^*. The new translations relative to D_j have magnitude at most100: |v_j|<=14, each center has magnitude at most21, and even the looser bound35 suffices. Thus the full remainder estimate included in A applies.

Projecting(1) for this pair onto degree-one spherical harmonics gives
 Pi_1(Delta_translated)
 =it C_+^* omega·(z_+^*-z_-^*)+t² Pi_1 R,
 ||R||<=A.
The degree-zero real capacity difference, the imaginary capacity-square term and the term involving e3 all project to zero; they have not been assumed equal. All OTHER angular modes are controlled by the same full remainder. By(13),
 ||Delta|| >=sqrt(4pi/3) t C_+^* |z_+^*-z_-^*|-At²
 >=b0 t-At² >=(b0/2)t.                                 (14)
The weaker b0=sqrt(4pi/3)/10 is valid since0.98·0.19>0.1. The chosen t ensures At<=b0/2. Scaling by epsilon proves C.

This covers the whole finite nonlinear parameter family, not just its tangent, a second-order test or a frozen adjoint. It rules out repeatedly using these similarities to reach zero with the protected balls. In particular the most natural next correction—translate the two capacitance-matched centers together—is incompatible with(12)-(13). It does not rule out changing the shapes themselves beyond similarities. It supplies no uniform lower bound across arbitrary original geometries. The small physical scale is also in the domain of the classical small-support uniqueness mechanism; that is an independent reason not to call this a counterpair neighborhood. No new proof of that classical uniqueness result is needed for any part above.

## 7. Complementary finite-frequency test: the FULL real range for disjoint obstacles

We now abandon the low-frequency parameter expansion for this test. Let two nonempty smooth bounded obstacles have disjoint closures and connected common exterior. For EACH obstacle separately, U_j=p+s_j is its actual physical field, and w_j is the outgoing solution with whole trace -h_j g_j, g_j=partial_nu U_j, for any real smooth h_j. There is no restriction on its size or angular content.

Suppose w_1^infinity-w_2^infinity=-(f_1-f_2). Put V_j=U_j+w_j. Their difference is outgoing on the common exterior and has zero COMPLETE far field. Rellich and unique continuation give V_1=V_2 on that connected actual domain. Since the closures are disjoint, G_1 union G_2=R³. The V_j therefore glue to a globally smooth Helmholtz solution V, with incoming plane p and outgoing remainder. This gluing is legitimate: at every point inside one solid the OTHER original exterior is available; on overlaps the actual fields agree. No field is independently extended through its own solid, no boundary source is discarded, and no missing bounded overlap component is silently crossed.

An entire outgoing Helmholtz field is zero. Indeed Green's identity on a ball has zero imaginary boundary flux for an entire solution; sending the radius to infinity gives k times its full far-field norm squared zero, followed by the complete outgoing harmonic expansion and unique continuation. Thus V=p and, on each actual whole wall,
 p=-h_j g_j.                                           (15)
No division is needed at possible zeros: (15) directly implies
 conjugate(p) g_j=-h_j|g_j|² is real.

Apply Green's identity to the ACTUAL outgoing scattered field s_j. Its boundary value is -p and its outward-from-solid derivative is g_j-partial_nu p. The full outward flux at infinity is
 k||f_j||²
 =Im integral_Gamma conjugate(s_j)partial_nu s_j
 =-Im integral_Gamma conjugate(p)g_j
   +k integral_Gamma nu·d
 =0.                                                   (16)
The last geometric integral vanishes on all components by the divergence theorem, and the other term vanishes by(15). Hence f_j=0, s_j=0 in its connected true exterior, and p would vanish on its boundary. But |p|=1. This contradiction proves the unbounded-control range exclusion in D. The proof is a domain-gluing application of the old real tangent/chord and flux mechanism, not a new optical identity. It uses no approximate range closure or numerical certificate.

The same argument with w_j absent proves that their two actual far fields cannot already be equal. A nonlinear same-data endpoint is likewise impossible AS LONG AS the stated disjointness and common-exterior hypotheses hold at that endpoint. It does not follow that a nonlinear path cannot leave that class.

For the explicit finite-frequency example take K_0 as in section3, with unit frequency and e3 incidence, and translate it by ±20e1. Each lies in a ball of radius6 centered at±20e1. Their exterior intersection is connected: within either of these disjoint enclosing balls its own torus exterior can reach its enclosing sphere, and outside both balls the exterior is connected. Their solid distance is at least28. Applying(2) gives
 Delta(omega)=-2i sin(20 omega1)F_(K_0)(1,omega).
Here F_(K_0)(1) is the complete ACTUAL field at frequency1, not the low-frequency Taylor polynomial; direct solvability is the original physical direct problem, not an assertion that S_1 is invertible. Its far field is real analytic on S² by a surrounding-sphere Green representation. It cannot be identically zero, by the last argument after(16). The sine is nonzero on an open dense subset, so its product has strictly positive L² norm. Scaling by1/k and rotating gives exactly the formula in D. Both finite tori and all their boundary interactions are retained, and explicit exclusive interior balls are available in each.

Finally, for a given smooth moving-boundary path the Hausdorff displacement of a compact solid is at most the time integral of the maximum absolute normal speed. One may remove tangential reparametrization and integrate the normal motion; the same bound follows from the first-contact comparison with parallel sets. Applying the triangle inequality to the distance of two moving compact solids proves that bringing their initial distance of at least28/k to zero costs at least28/k in the sum of these two integrals. This is an actual necessary geometric travel cost if solid contact is reached, not a claim that the original problem forbids contact or a path exists. Protected interior balls do not, by themselves, exclude such a legal departure from disjointness.

## 8. What has and has not been proved

The complete same-plane far-field residual at the specified scaled crossing pair is nonzero with an analytic full-data lower bound, then genuinely contracted by a finite real wall motion with all-mode error, exact nonlinear remainder and preserved exclusive balls. Its next actual residual is not removed by any tested protected two-sided similarity, even with translations and higher-order paths. A separate finite-frequency disjoint geometry has a full, unbounded-real-control negative-residual nonmembership theorem and an exact nonzero actual residual formula. These are scoped physical statements.

No part proves nonmembership for all real deformations of the crossing pair. No norm enclosure at a decimal parameter value, controlled Newton neighborhood, all-residual inverse, or exact distinct same-data endpoint has been obtained. The operator-norm choice of a finite positive t is exact but not numerical. Scaling toward zero is NOT a trajectory or endpoint in the construction; t is fixed before the finite motion. A successful finite contraction does not imply enough accumulated correction. Neither the original arbitrary topology nor its comparison geometry has been reduced to these two tests.

The classical complete layer/energy/flux foundations are given above so that the statement is independently checkable. The appendixed old geometry proof is explicit reuse only. The old phase058 ball certificate is not invoked, rerun, or generalized by its verdict. The original target remains UNRESOLVED.


# Appendix: exact reused phase072 geometry argument

This is the complete old geometric section only, reproduced as a dependency; the new capacity and physical correction arguments are above. The general a,R,b,c_z,L in this appendix specialize to a=1,R=4,b=7,c_z=10^12,L=1, followed by the stated similarity J. No old field-transform theorem, F040, or verdict is a premise.

## 2. Entire finite geometry and genuine absence of C3

The meridian disks for K_± have centers (R,±h), radius a, and lie strictly in rho>0. Their rotations are embedded solid tori with analytic one-sided boundaries. Each disk contains (R,0), because h=a/2<a. Their union is star-shaped about that point. The complement in the meridian half-plane rho>=0 is path connected to infinity: from an exterior point extend a ray from (R,0) away from the disks; convexity of each disk containing the center ensures that it is not reentered. If that ray reaches the axis, continue on the obstacle-free axis; otherwise it reaches the exterior of a large disk. The outer region and axis can be joined without meeting the two disks. Lifting these meridian paths in a fixed azimuth proves connectedness of the three-dimensional single and common exteriors. This argument does not assert that their cornered union is a smooth original obstacle; each separate torus is smooth, which is what the original pair requires.

The two circles of intersection have z=0, rho=t_±=R±sqrt(3)a/2. Their outward normals have meridian components ((t_±-R)/a,∓h/a). Their scalar product is (3/4)-(1/4)=1/2, so the angle is pi/3. Both contacts border the local exterior sector of the union of disks, and the connected common exterior just proved gives full exposure. No extra contact is omitted: subtracting the two disk boundary equations forces z=0, then the two listed radii.

The inversion point c is in the common exterior, with positive distance from both closures because b>R+2a. The map I is an involutive analytic diffeomorphism of R^3 minus {c};
 DI=lambda O_x, lambda=L^2/r^2, O_x=Id-2ee^T, e=(x-c)/r.
It multiplies lengths by lambda, areas by lambda^2, and absolute volumes by lambda^3. Compact obstacle closures away from c therefore map to compact closures away from c. The image boundaries are analytic, embedded and one-sided. Distinctness is preserved by injectivity.

The identity
 G_(D_j) minus {c}=I(G_(K_j) minus {c})
(and its common-exterior counterpart) proves connectedness after deleting c by the elementary point-removal fact in section1. The point c is an interior fluid point in the images, since the original solids are bounded. Adding it back preserves connectedness. Inversion takes each contact circle to a circle, not a line because c is not on it, preserves its transverse angle, and takes the actual common exterior sector into the image common exterior. Thus exposure also persists.

We verify genuinely non-C3 geometrically, rather than by referring to a finite Taylor perturbation. For an oriented surface let its normal curvature in a unit tangent v mean v dot D_v n, where n is its outward normal. The image outward normal is n'=O_x n. Differentiating O_x along v gives
 (D_v O_x)n=-(2/r)(n dot e)O_x v
when n dot v=0. Therefore the image normal curvature in tangent O_x v is
 k'=lambda^-1[k-2(n dot e)/r]
    =[r^2 k-2n dot(x-c)]/L^2.                         (2)
This computation uses the outward normal of the mapped solid, independent of the orientation reversal of I as a map of ambient space.

On either contact circle of either old torus the tangent within that wall perpendicular to the contact circle is its meridian principal direction, with curvature 1/a. Put t=rho on that circle and u=t-R=±sqrt(3)a/2. At z=0,
 r^2=t^2+b^2+c_z^2-2bt cos theta,
 n dot(x-c)=[u(t-b cos theta)±h c_z]/a,
where the sign distinguishes the walls. Substitution in (2) gives
 k'(theta)=C_(wall,circle)-[2bR/(aL^2)]cos theta.        (3)
It has a unique maximum and a unique minimum as a function on that image contact circle, since theta parametrizes it bijectively. The distinguished tangent used is still the tangent within the image wall orthogonal to its contact circle, by conformality. Any nonidentity rotation about the axis of that image circle preserving the contact system would preserve this geometric curvature function on each wall. An order-three rotation cannot interchange two walls or two contact circles, so it preserves each; more directly the assertion in (A) is about rotations preserving both walls and the selected circle. Its unique maximum would have to be fixed. A nonidentity rotation of a circle about its perpendicular central axis fixes no point of the circle. Contradiction. In fact this proves the stronger no-nonidentity assertion stated in (A). Taking c_z!=0 avoids simply retaining the old horizontal Euclidean reflection. No absence of every conceivable other symmetry is needed or claimed.


# Complete proof of E

The full A-D statement is included in the exact submitted statement, and its complete repaired proof precedes this new argument, so every carrying geometric, physical, capacity and remainder fact is present. The new proof is not a reuse of a verdict and does not import the author-only follow-through as a premise.

## E.1 The actual dual margin at the corrected pair

The corrected capacities are exactly C. Write v=z_(E_+)-z_(E_-). From the complete geometry/energy bounds in A-D,
 |v+e3|<0.003, C>0.99.
The complete actual expansion gives
 delta_0=it C(omega-e3)·v+t² R_0, ||R_0||<=A.
With q=i omega3 and a0=||q||=sqrt(4pi/3),
 |Re<delta_0,q>| >=t a0² C|v3|-t² a0 A,
 ||delta_0|| <=2a0 C|v| t+A t².
All functions and scalar products here use the full sphere and actual responses. The bound on the first term follows from integral omega_i omega_j=(4pi/3)delta_ij and integral omega_i=0. It is not a finite-mode identification of delta_0.

As |v3|>0.997, |v|<1.003,
 beta >= (0.997-0.5015)a0² C t -(5/4)a0 A t².
The SAME t from A-D satisfies At<=a0/40 (indeed the prescribed half-minimum is stronger). Thus the last loss is at most a0²t/32. Since C>0.99, the right side is greater than (2/5)a0² C t. This proves(E1), with the actual nonzero remainder included. No sign is inferred from just a leading coefficient at an unspecified scale.

## E.2 The full geometry-dependent direct inverse, with no free loads

Fix alpha in(0,1), for example1/2. On each fixed smooth wall Gamma_j let Phi_h(x)=x+h_j(x)nu_j(x). The original geometries have a positive tubular radius, fixed exclusive balls with positive clearance, and finite smooth atlases. There is an explicit positive geometric radius r_geom, obtained by bounding ||D(Phi_h-Id)|| below1/2 in those atlases and using a fixed compactly supported extension in the tubular neighborhood, such that ||h||_(C^(2,alpha))<=r_geom gives an ambient diffeomorphism and retains the two exclusive balls. This is a finite perturbation of each ACTUAL obstacle, not a change in the original target assumptions. The deformation is the identity near each protected ball and outside a fixed support ball when extended through the tubular neighborhood; such an extension exists because the balls have positive distance from the walls. The surfaces considered in the theorem are C-infinity; the C^(2,alpha) norm only bounds them.

Use a density including the area factor: psi_h(t,y)=phi_physical(t,Phi_h(y)) J_h(y), where J_h is the complete surface Jacobian. The exact pulled-back boundary equation is
 T_(h,t) psi_h = -exp(it e3·Phi_h(x)),
 T_(h,t) psi(x)=integral_Gamma exp(it|Phi_h(x)-Phi_h(y)|)
                    psi(y)/(4pi|Phi_h(x)-Phi_h(y)|) dS_y.       (17)
Every individual wall component and all same-obstacle interaction blocks are in this one operator. No other obstacle's field is evaluated inside a solid. The Jacobian has not been set to1; it is explicitly in psi. The incident field has the actual current evaluation point, not a frozen load.

These operators are twice continuously Frechet differentiable (indeed real analytic locally) in h in C^(2,alpha), as maps H^(-1/2)->H^(1/2), uniformly for |t|<=2tau. Here is the kernel justification needed for the bounds. Write a=Phi_h(x)-Phi_h(y); for a variation b=v(x)nu(x)-v(y)nu(y),
 D_h |a|=a·b/|a|,
 D_h [exp(it|a|)/|a|]=(it-|a|^-1) exp(it|a|)|a|^-1 D_h|a|.
Since |b|<=C||v||_(C^1)|x-y| and the deformation is uniformly bilipschitz, the first and second h derivatives have the same 1/|x-y| weak singularity as the original layer, with controlled C^(1,alpha) chart coefficients. Expanding |a|/|x-y| by the normally convergent square-root/binomial series around the undeformed positive metric, and using the weak singular chart bounds from A-D section1, gives operator bounds
 ||T_(h,t)-T_(0,t)||<=B_1||h||_X,
 ||D T_(h,t)v||<=B_1||v||_X,
 ||D²T_(h,t)[v,w]||<=B_2||v||_X||w||_X.
The B_i are finite constants from the fixed atlases, metric lower bound and kernel series on the stated compact t disk. Between distinct boundary components the kernels are smooth with positive separation and satisfy these same bounds. Thus no omitted boundary block or volume source is hidden in the regularity assertion.

The unperturbed inverse at every |t|<=2tau is uniformly bounded by the complete A-D inverse and the exact similarity formula. Let N_* be an upper bound for these inverse norms on both current walls. Choose
 0<r<=min{r_geom,1/(4N_* B_1)}.
The new inverse is the actual convergent Neumann inverse of T_(h,t) around T_(0,t), bounded by2N_*. Its first and second derivatives are
 D(T^-1)=-T^-1(DT)T^-1,
 D²(T^-1)=T^-1(DT)T^-1(DT)T^-1
          +T^-1(DT)T^-1(DT)T^-1-T^-1(D²T)T^-1,
with the two ordered first-derivative terms. These formulas, the full derivative of the transformed incident exponential in(17), and the full far-field formula
 F_h(t,omega)=(1/(4pi)) integral_Gamma
                 exp(-it omega·Phi_h(y))psi_h(t,y)dS_y          (18)
give uniform first/second h derivative bounds, and holomorphic t dependence, on a smaller fixed disk still containing |t|<=tau. We may decrease r, not the actual physical t, to obtain the desired uniform inverse. This is possible because A-D left a fixed disk margin tau<=r_base/16.

For real h, the zero-frequency equilibrium data C_j(h) and M_j(h)=C_j(h)z_j(h) are REAL and are differentiable functions of h by exactly these operators. Expanding(17)-(18), with both the load and observation exponential differentiated, gives the complete actual identity
 delta(h)=-(C_+(h)-C_-(h))
 +it{C_+(h)²-C_-(h)²+(omega-e3)·[M_+(h)-M_-(h)]}
 +t² R(h,t).                                                (19)
It has the correct Jacobians and normals because it is the physical single-layer solution on Phi_h(Gamma), not an independent Cauchy prescription. There are finite constants L_M,L_R,K_N, independent of 0<t<=t_A, such that
 |[M_+(h)-M_-(h)]_3-[M_+(0)-M_-(0)]_3| <=L_M||h||_X,
 ||R(h,t)-R(0,t)||<=L_R||h||_X,
 ||delta(h)-delta(0)-Ddelta(0)h||<=K_N||h||_X².              (20)
For an exact prescription, take L_M and L_R as the suprema of the respective first derivative norms on the closed radius-r ball, bounded by the preceding Neumann derivative estimates, and K_N as half the corresponding second derivative upper bound. No compactness of that infinite-dimensional ball is required: the explicit uniform kernel/inverse estimates bound these suprema. These constants are direct-response constants, not unproved inverse constants for the target correction.

## E.3 The actual real linear and nonlinear control floor

For REAL h, pairing(19) with q=i omega3 kills the real constant capacity term and the entire imaginary constant term. Consequently(20) gives
 |Re<delta(h)-delta_0,q>|
 <=t[a0² L_M+t a0 L_R]||h||_X.
Choose L=1+a0²L_M+tau a0 L_R, proving(E4). This factor t applies to the full nonlinear phase-sensitive functional, not only to a truncated polynomial. It remains valid when capacity changes: the vanished terms are constants under the exact full-sphere integration.

If ||delta(h)||<=||delta_0||/4, Cauchy-Schwarz and the reverse triangle inequality give
 |Re<delta(h)-delta_0,q>|
 >=|Re<delta_0,q>|-||q|| ||delta_0||/4=beta.
Combining with(E1),(E4) proves ||h||_X>=h_*. The same proof with the derivative at0 gives the linear statement for ALL real v. The derivative estimate is homogeneous and hence has no restriction ||v||<=r. By differentiating the exact zero trace of each physical field, this derivative is the Eulerian outgoing solution with WHOLE wall value -v_j partial_nu U_j; at a nonzero graph h its normal speed is v_j nu_j·nu_h rather than a falsely frozen normal. The complete operator derivation in(17)-(18) automatically retains that factor and both current backgrounds.

Taylor's theorem with the second derivative bound in(20) proves(E3). It is only an upper bound on the remainder. A large value of this upper bound is not evidence that the actual remainder is large; in particular no necessary global impossibility is inferred from a failed sufficient Newton estimate. The nonzero displacement floor is proved instead by the exact functional inequality(E4). Arbitrary second-order or non-Lipschitz parameterizations staying in this chart still have endpoints satisfying it.

For every C1 normal-graph path h:[0,1]->X in this chart, the Banach-space fundamental theorem of calculus gives h(1)-h(0)=integral_0^1 h'(s) ds, hence integral_0^1 ||h'(s)||_X ds >= ||h(1)-h(0)||_X. For a path STARTING AT THE CURRENT PAIR, explicitly h(0)=0, a quarter-contraction endpoint therefore requires accumulated material graph cost at least ||h(1)||_X >= h_*. No cost from zero is asserted for a path starting at a nonzero graph. For a path with an independently bounded higher spatial norm, conversion to Eulerian real normal speed follows from h'=rho/(nu_0·nu_h); the angle factor is bounded away from0 in the chart, with its required derivatives controlled by that higher norm. No uniform conversion in unavailable higher norms is asserted. This records the actual regularity needed for a physical cost integral, rather than silently identifying two norms.

Scaling by epsilon and rotating gives the original physical statement, preserving coefficient-one incidence, all walls and radiation exactly. No graph limit is taken; only actual smooth obstacles in a finite legal chart occur.

## E.4 Tested continuation boundary

At the preceding uncorrected pair, a small real homothety removed a real capacity difference and contracted the complete data. At the CURRENT corrected pair the actual phase-sensitive residual survives, and a further factor-four contraction has a positive full-real-control size floor independent of the small wave parameter. The response and derivative have been updated at this current pair, so the old initial dual is not transported unchanged.

This does not rule out a finite larger non-similarity repair preserving the balls. The constants have not been numerically enclosed, nor has a direction above the threshold been realized. Local direct solvability and the displayed complete remainder are not a joint inverse, a near-root certificate or an accumulated exact endpoint. This is the precise researched next-direction boundary, not a claim that all approaches are exhausted.

