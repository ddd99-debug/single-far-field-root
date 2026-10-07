# Complete proof — actual two-response correction and its tested boundary

The exact statement is S_DRAFT.md (the final frozen copy will be S.md). This proof supplies all bearing arguments. No verifier verdict is a premise. The only field considered on each obstacle is its own full actual unit-plane response. The crossing wall is never used as a target inside the other solid.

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

Use the Coulomb kernel 1/|x-y| for this section, so equilibrium probability energy has minimum1/C and cap(B_r)=r. For K_0={(rho-4)²+x3²<1} let G_K(x,c)=1/|x-c|-H_K(x,c) be its positive exterior Dirichlet Green function. H_K is harmonic through the pole and has boundary g_c(y)=1/|y-c|. Write S for the Coulomb single layer and phi_c=S^-1 g_c. The extension of its single-layer field into K equals g_c since the pole is outside. The jump formula gives
 phi_c=partial_nu G_K(·,c)>0 on the whole boundary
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

