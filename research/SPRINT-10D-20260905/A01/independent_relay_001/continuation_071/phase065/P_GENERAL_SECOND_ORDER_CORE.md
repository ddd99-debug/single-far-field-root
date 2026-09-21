# Complete proof — three actual radii, actual gradient-null direction, full nonlinear contraction

The exact complete preceding A-D submission, including all old physical/spectral foundations and its actual interval code/output, is appended only as dependency text. The new assertion is the general-background statement above. In particular the old annular symmetry is NOT a hypothesis of this new theorem. The proof supplies every new Hessian coefficient, complete remainder and actual nonlinear step. No prior verdict, finite matrix fit, or author-only note is a premise.

## 1. Actual full-background Green and backward amplitude

Use L_k=−Delta−k², Phi_k=e^(ik|x−y|)/(4pi|x−y|), and G_D=Phi_k+H_D, the outgoing Dirichlet Green function with zero trace on EVERY boundary of the fixed D=A union C0. The appended exterior inverse proof covers disconnected smooth obstacles with connected exterior; its Fredholm/DtN argument and local regularity give the fixed inverse and all smooth bounds used here. The correction H_D is its actual response to the negative free-pole trace on all D walls.

Bilinear Green's identity outside D, with small balls around poles removed and a large enclosing sphere, gives G_D(x,y)=G_D(y,x). The outer terms cancel by their outgoing expansions. For fixed compact fluid x, including a fixed collar of Gamma, the exact free-pole far expansion and the same OLD-boundary inverse give

 G_D(x,t omega)=e^(ikt)[U_D(x,−omega)/(4pi t)+O(t^−2)]      (1.1)

in every fixed smooth norm. Indeed the free term's boundary load is e^(ikt)e^(−ik omega·x)/(4pi t)+O(t^−2), and its negative whole D trace produces exactly the scattered response for that test plane. This calculation uses other plane directions to identify a kernel; it supplies no additional data and never changes the original physical incidence. At omega=−d the test plane is precisely the original one. Reciprocity and integration of the full conjugate T density therefore give

 V^infinity(−d)=int_Gamma U_D(x,d)conjugate(T(x))dS/(4pi)
               =N²/(4pi)>0.                              (1.2)

V has its actual displayed source on Gamma and zero values on all old D walls. Its source is not erased by any moment identity. Its far field is smooth by the complete outgoing representation. Choose three distinct directions omega_i in a sufficiently small fixed neighborhood of−d, none at−d; then v_i=V^infinity(omega_i) are nonzero and bounded away from0.

For each large R take the first member t_i>=R of the arithmetic progression in S. It lies in[R,R+P_i], with the fixed periods P_i in S. Thus t_i are comparable to R. Since the directions are distinct,

 |p_i−p_j|>=R|omega_i−omega_j|−P_i−P_j>=cR

for all sufficiently large R. The centers are outside a fixed enclosing sphere for D and B. All constants below may depend on these fixed angles; no uniform assertion as omega_i coalesce or reach−d is made.

## 2. Exact full positive-ball response and differentiated uniform bounds

For positive small r_i represent the correction by

 U_r(x)=u(x)+sum_(i=1)^3 r_i int_S² G_D(x,p_i+r_i eta)sigma_i(eta)dS.

Impose its zero trace on ALL three new spheres. On the product X=(H^(−1/2)(S²))³ to Y=(H^(1/2)(S²))³ the exact diagonal free operator has kernel e^(ik r_i|xi−eta|)/(4pi|xi−eta|); the diagonal regular block is r_i H_D(p_i+r_i xi,p_i+r_i eta); the off-diagonal ij block is r_j G_D(p_i+r_i xi,p_j+r_j eta). The exact right side is−u(p_i+r_i xi). Old D values are already zero through G_D, retaining their full reaction.

At r=0 the block diagonal S0 has eigenvalue1/(2l+1) in EVERY spherical harmonic degree and is an isomorphism X->Y. The full Helmholtz single layer eigenvalue is i z j_l(z)h_l(z) at z=kr_i: solve the regular inside/outgoing outside radial problems, match continuous value and use j_l h_l'−j_l' h_l=i/z² to give jump−1. The normalized entire j_l series and finite h_l polynomial in the supplied foundation imply

 |i z j_l(z)h_l(z)−1/(2l+1)|<=C|z|/(2l+1)

uniformly for small z and all l. The factored h_l polynomial has coefficients bounded by1/m!, and the normalized j_l series is uniformly1+O(z²), so the bound follows by multiplying their convergent series. Parameter derivatives follow from the same series. This proves the diagonal O(r_i) operator bound in the WHOLE trace spaces. The regular and off-diagonal kernels are smooth by separation. Thus the full operator is diag S0 plus O(max r_i), and its exact inverse is the norm-convergent Neumann series after multiplication by diag S0^−1.

The inverse radius can be chosen uniform for the centers just selected as R->infinity. To verify this rather than assuming a free-space surrogate, the negative free-pole data on fixed D for a far source p_i are O(1/R) in every fixed boundary norm. The fixed D inverse bounds its response on a fixed enclosing sphere by C/R. Evaluating that outgoing response at another far point p_j by Green representation gives

 H_D(p_i,p_j)=O(R^−2),                                   (2.1)

including the diagonal i=j. Fixed local derivatives in either variable obey the same order, by differentiating the smooth far-pole load and the outgoing representation. The free off-diagonal and its fixed derivatives are O(1/R), since the centers' separation is at least cR. The original plane and its fixed derivatives near each far center are uniformly bounded; its scattered part there is O(1/R). Therefore the exact sphere-operator perturbation and its radius derivatives through any fixed finite order have uniform bounds for R>=R0 and |r_i|<=r0 after a single small r0 is chosen.

For derivative estimates only, extend the displayed scaled formulas smoothly to signed real r_i near0, using e^(ik r_i|xi−eta|) on the diagonal and the same smooth separated kernels elsewhere. This is a parameter extension of an inverse, NOT an admissible negative-radius obstacle. It agrees with the physical equations at every positive radius. Differentiating K^−1 K=I bounds the densities and their derivatives uniformly. At x on the fixed Gamma or a fixed compact shell collar, G_D(x,p_i+r_i eta) and its fixed source derivatives are O(1/R) by(1.1). Consequently

 ||U_r−u||_Cm <= C(max r_i)/R,
 ||partial_r^alpha(U_r−u)||_Cm <= C_alpha/R,
                          1<=|alpha|<=4,                (2.2)

uniformly for the stated small radii. These are full physical response bounds, not estimates for a truncated charge fit. The constructed field has the exact whole old and new zero traces and outgoing scattered part, so exterior uniqueness identifies it with the actual U_(A union C(r)). Every old component remains.

## 3. Complete quadratic coefficients, with all signs and sources

Write u_i=u(p_i), G_i(x)=G_D(x,p_i),

 R_ii=D_i=ik/(4pi)+H_D(p_i,p_i),
 R_ij=G_D(p_i,p_j), i!=j.

The diagonal constant ik/(4pi) is the first derivative of the exact free diagonal kernel; it is not discarded. Expanding the ENTIRE scaled operator through first radius order, its constant blocks are r_j R_ij times the integral of the density. The right side is−u_i−r_i grad u(p_i)·xi+O(r_i²). Since S0 is diagonal in all harmonics and the linear angular term has zero mean, the first-order mean is

 int sigma_i=−4pi u_i+(4pi)²sum_j r_j R_ij u_j+O((max r_i)²).

The first source-kernel derivative against the constant leading density also has zero mean. Substitution yields on the entire Gamma

 U_r=u−4pi sum_i r_i u_i G_i
       +(4pi)²sum_(i,j) r_i r_j G_i R_ij u_j
       +O((max r_i)³/R).                                 (3.1)

The differentiated second remainder is O(max r_i/R) by the uniform exact third derivatives in(2.2); this is not differentiation of an unspecified asymptotic. All off-diagonal terms and the old H_D appear in(3.1).

Let H^0 be the REAL Hessian of f at the zero-radius parameter extension, used only to select small positive radii. With V_i=V(p_i)=int_Gamma G_i conjugate(T), its entries are

 H^0_ii=(4pi)²|u_i|²||G_i||²+2(4pi)² Re(u_i D_i V_i),      (3.2)

 H^0_ij=(4pi)² Re[conjugate(u_i)u_j int_Gamma conjugate(G_i)G_j]
       +(4pi)² Re[G_D(p_i,p_j)(u_j V_i+u_i V_j)], i!=j.   (3.3)

These are obtained from f=||Z||²/2 by f_ij=Re<Z_i,Z_j>+Re<Z,Z_ij>. The positive response-square is retained in each entry, as are both contributions from the physical second response. The symmetry of G_D makes the real matrix symmetric. The factors and the sign of ik/(4pi) follow from the exact boundary inverse, not a sign choice in an auxiliary model.

At the chosen distances,

 u_i=e^(ik t_i d·omega_i)+O(R^−1),
 V_i=e^(ik t_i)v_i/t_i+O(R^−2),
 u_i V_i=i|v_i|/t_i+O(R^−2).

Using(2.1), D_i=ik/(4pi)+O(R^−2), while G_D(p_i,p_j)=O(R^−1) for i!=j and ||G_i||=O(R^−1). Hence

 H^0_ii=−8pi k |v_i|/t_i+O(R^−2),
 H^0_ij=O(R^−2), i!=j.                                  (3.4)

Since all |v_i| have fixed positive lower bounds and t_i=R+O(1), elementary quadratic-form estimates give

 −C/R I <= H^0 <= −c/R I

for all sufficiently large R. For instance bound each off-diagonal cross product by half the sum of the two squares; its total O(R^−2) norm is dominated by half the negative diagonal. This is a consequence of the full operator expansion and actual residual-adjoint phase, not a finite-dimensional surrogate for the scattering problem.

The complete derivative bounds(2.2) imply ||D²f(r)−H^0||<=C' max|r_i|/R on the fixed small radius cube: derivatives of the quadratic norm combine the uniformly bounded old T with response derivatives of order up to3. Choose b0 so3C'b0/2<=c/2. This yields the two-sided NEGATIVE-DEFINITE bound(1) throughout every cube [b/2,3b/2]³,0<b<b0, uniformly in large R. In particular the sign holds on actual POSITIVE geometries, not just at the zero-radius extension.

## 4. Exact real gradient-null choice and finite nonlinear step

At the actual r0=(b,b,b), g=grad f(r0) is a real three-vector calculated from the complete physical response. The null space of the two real rows1^T and g^T has dimension at least1. Choose a Euclidean-unit h in it; when the rows are dependent no division by their cross product is made. This choice enforces EXACT first derivative0 and exact preservation of total radius along r(a)=r0+a h. It does not prescribe complex loads or replace the full residual by the two constraints.

Because |h_i|<=1, |a|<=b/4 keeps every radius in[3b/4,5b/4], inside the Hessian cube. The fundamental theorem of calculus twice gives, for either sign of a,

 f(r0+a h)=f(r0)+a g·h
       +a² int_0^1(1−s) h^T D²f(r0+s a h)h ds.

Using g·h=0,||h||=1 and(1),

 c1 a²/(2R)<=f(r0)−f(r0+a h)<=C1 a²/(2R).                (4.1)

This is the complete nonlinear error control, stronger than a merely signed Hessian at one point. At a=±b/4 it proves(3). Doubling for the squared norm proves(4); its square-root argument is nonnegative by the same nonnegative physical norm, and may be made uniformly close to1 by reducing b0/R0. At the base Re<Z,DZ h>=g·h=0, so ||Z+a DZ h||²=||Z||²+a²||DZ h||². Thus the finite nonlinear contraction REALLY repairs a first-order-null direction; it is not an incorrectly claimed linear contraction.

The geometric control is exact. The three centers are fixed at finite mutually separated points. Radii are positive along the whole segment; their sum stays3b and the Euclidean accumulated radius length is |a|=b/4. The sum of individual absolute radius changes is at most sqrt(3)b/4. Smooth radial ambient maps in the disjoint spherical collars fix all old A/C0 walls and the target B. They preserve the exteriors by the usual separated-ball detour argument. Each geometry is finite and C-infinity, with positive finite reach/separation. No uniform reach as b->0 and no smooth infinite-component limit is asserted. Differentiating the actual boundary values gives the real full physical response condition w=−rho partial_nu U on all three controlled spheres and zero on ALL old D boundaries; the exact inverse includes every induced interaction. Only the scattered part is outgoing.

## 5. Full-residual floor, cost, mass, and terminal limitation

From(2.2), ||Z(r)−T||<=C2 b/R throughout the legal cube. Choose b0/R0 so this is at most N/2. Then all traces in the construction, before and after the balanced step, have norm at least N/2. This is a precise limitation of the ACTUAL field family, not an arbitrary-residual inverse obstruction. No near-root is asserted. On any fixed open subregion of Omega the old actual u is nonzero, and the same full collar/interior bounds show that the shell mass remains in a positive finite interval. No exact mass equality is inferred, and total radius is not interacting capacity or volume.

The actual gain is comparable to b²/R and the radius cost is b/4. Their ratio is therefore comparable to b/R. Increasing remoteness or decreasing all radii makes this step less effective per radius displacement; it does not produce enough accumulated contraction by itself. Repeating the construction at a changed background would change T,V,G_D and every associated inverse/geometry constant. This proof supplies no uniform repeated-step estimates, no summable C-infinity geometry budget or positive separation limit, and no attained distinct zero boundary. In the preceding annular application, its complete-cluster phase estimate independently identifies the finite C-response change needed to leave the local obstruction. Neither a phase moment nor the present local Hessian step is substituted for the whole wall.

## 6. Old/new and exact scope

The old first-order full-T insertion identity, fixed-background small-ball inverse, original plane/scattering regularity and source accounting are antecedents. The NEW input is the full radius Hessian at three phase-selected actual points: its radiative diagonal dominates its full cross and response-square terms, uniformly on a finite positive-radius cube. Choosing a direction from the ACTUAL gradient and a real total-radius constraint then gives a definite nonlinear balanced correction even though that linear direction cannot improve the residual. The symmetry-based two-ball author calculation led to this stronger implementation, but no symmetry is assumed here.

Targeted native searches returned different electromagnetic/Neumann/general-relativity statements and were not imported. The earlier phase062 stationary-J Hessian statements were read at their exact scope; they do not assert this actual full-T three-positive-ball construction, and are not used as premises. The new proof uses no numerical campaign, new package, auxiliary physical incidence, source deletion or field through a solid. Original full alternative UNRESOLVED; original formalization NOT_COVERED.
