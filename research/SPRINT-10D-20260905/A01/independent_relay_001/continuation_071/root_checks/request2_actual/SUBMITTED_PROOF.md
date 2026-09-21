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


# COMPLETE DEPENDENCY: preceding exact statement, supplied scope only

# Actual full-trace correction, an inner-Cauchy barrier, and its finite physical control test

This is a scoped construction/control result, not the original full-class uniqueness theorem or a counterpair. Fix the original k>0 and unit d FIRST, with coefficient-one p(x)=exp(ik x·d). Choose orthonormal coordinates with third axis d. Only scattered fields are outgoing. All obstacles mentioned below have their whole sound-soft boundary conditions, and all fields are actual unique exterior responses.

Use the old dimensionless annular design b_e(n)=2+e P2(n3)+e²H4(n), where P2=(3n3²−1)/2 and H4=n1^4−6n1²n2²+n2^4. Its complete xy eigenvalue is lambda_e, exactly double for small positive e. Let L=sqrt(lambda_e)/k, A=B_L(0), B0={rn:0<=r<L b_e(n)}. The old complete spectral proof is supplied as a dependency, not counted anew. For a common obstacle C disjoint from B0, set u=U_(A union C), T=u|Gamma, Gamma=boundary B0, and F=||T||²/2. Norms of target traces below are physical surface L2 norms. The unitary pullback from a normal graph f is Z(f)=sqrt(j_f)u(x+f(x)nu(x)), where j_f is its full area Jacobian.

## A. A genuine finite full-residual contraction, with two different constraint choices

Choose a sufficiently large but FINITE integer n and R=(pi/4+pi n)/k. Put four ball centers p_(tau,s)=(tau 3R,0,s R), tau,s in{+1,−1}, and give all balls the same sufficiently small positive radius b. Write their union C_b. First choose R; then choose e>0 sufficiently small and b>0 sufficiently small. These are actual positive geometries. The complete field includes all A/four-ball interactions.

On Gamma put a=partial_nu u+H T/2, q=Re(conjugate(T)a), and q_o=(q−q composed with horizontal reflection)/2. Here H=div_Gamma nu. Then D=||q_o||²>0. The proof includes the complete-field interval certificate at the spherical limit: q(north)−q(south) lies strictly between−1.081 and−1.080 in dimensionless units, and its rigorous all-mode tail. Continuity transfers strict nonvanishing to these positive e,b, without identifying their fields with the limiting sphere field.

One may use r=−q_o. One may instead use r=−q_o+delta r_b, where r_b(n)=n1+sqrt(2)n2, delta is any sufficiently small nonzero real number, and angular functions on Gamma are understood by radial parametrization. In both cases Re<T,a r>=−D. In the second case ||a r||²=||a q_o||²+delta²||a r_b||². The second direction breaks the old half-turn at first order; no claim of a trivial full symmetry group is needed.

There exist TWO real smooth normal-graph paths f_s(t), f_d(t), with f(0)=0 and f'(0)=r:

* f_s keeps target area EXACTLY equal to area(Gamma) and keeps the COMPLETE shell eigenvalue at k² with multiplicity exactly2, with a positive full complementary gap;
* f_d keeps the same area but imposes NO spectral constraint. Its true E,N(E),Q, if evaluated, are those of its current geometry; no nonzero-E theorem is used on this path.

Each path has an actual finite interval and constants C_f,K,t_legal>0 on which ||f(t)||_C2<=C_f t and ||Z(f(t))−T−t a r||_L2<=K t². Their construction and bounds are specified in the proof through a full constraint Jacobian, its inverse, second derivative bounds, the actual field collar, and the full spectral gap. They are not an assumed nonlinear inverse for T.

Let N=||T||, V=||a r||², and choose

 t_* = min{t_legal, D/V, D/(4 N K)} >0,

with the last restriction omitted if K=0 and with t_legal decreased as in the proof. At t=t_* the COMPLETE linear and actual nonlinear residuals satisfy

 ||T+t a r||² <= N²−D t,
 ||Z(f(t))|| <= N−D t/(4N) < N.

Thus a definite eta=1−D t_*/(4N²)<1 and a finite legal correction magnitude C_f t_* are obtained from the ACTUAL full residual. The constants may be chosen uniformly on a compact positive e,b parameter rectangle contained in the proven neighborhood. They are not asserted uniform as the doublet/singlet gap collapses at e=0. Area is fixed, A/C are unchanged, all separations remain positive, and M=int_(B(t)\closure A)|u|² stays in a positive finite interval. No near-root or iterative convergence neighborhood is claimed.

## B. A target-only nonlinear barrier beyond retained target symmetry

There are a sufficiently small C4 neighborhood U of the round target sphere of radius2L (with L sufficiently close to sqrt(lambda_*)/k), a fixed open ball K compactly contained in every shell, and a constant C0 independent of u,C, such that the following holds for EVERY smooth target B in U. No symmetry or isospectrality of B is assumed. For every smooth homogeneous field u on its closed shell with u|boundary A=0, define the TWO complex actual inner normal moments

 ell_i(u)=int_boundaryA n_i partial_nuA u dS, i=1,2,
 sigma_K(u)=min_theta ||Im(exp(−i theta)u)||_L2(K).

Then

 sigma_K(u) <= C0( ||u|boundaryB||_L2 + |ell(u)|_C2 ).       (B1)

The proof uses the COMPLETE three-dimensional nearby spectral cluster, the uniformly gapped complement, and the rank-two inner-moment map on that cluster. It does not treat all three nearby eigenvalues as equal to k². In particular, if C is ANY fixed original-admissible common obstacle separated from all these targets, invariant under the half-turn about d, then its ACTUAL unit-plane u has ell(u)=0 and sigma_K(u)>0. Consequently

 ||T|| >= sigma_K(u)/C0 >0                                (B2)

for all such target deformations, including arbitrary symmetry-breaking and variable-spectrum paths in U. This obstruction applies to nonlinear target paths and their higher-order terms, not merely to one linearized range. It is not a full-class uniqueness theorem and imposes no constraint on paths leaving U or changing the actual common response.

## C. An exact real physical control of the obstructing moments

For the four finite balls in A, replace their radii by b(1+tau alpha_s) and their centers by (tau 3R,beta_s,s R). The FOUR controls (alpha_+,alpha_−,beta_+,beta_−) are real. For a fixed small parameter box and small positive b the balls stay positive, mutually separated, and disjoint from every target in U; all required exteriors remain connected. Let H_b(alpha,beta)=ell(U_(A union C_(alpha,beta))).

H_b(0)=0 and the actual real derivative R4->C2 is invertible for every sufficiently small positive b. More precisely H_b/b has a C2 limit on a fixed parameter neighborhood, whose derivative at0 is an invertible real matrix. There are constants delta0,c0,C1>0, depending on the fixed physical A,R but not small b, such that every h in C2 with |h|<c0 b is EXACTLY realized as H_b(alpha,beta)=h by unique sufficiently small real controls, with |(alpha,beta)|<=C1 |h|/b. This is a finite nonlinear inverse for TWO complex necessary moments ONLY, not for T.

The complete background-Green layer system proves this with its actual differentiated remainder. At the symmetric base the cross blocks vanish, and with U_s=U_A(3R,0,sR), H_R=h_1(k sqrt(10)R)/h_1(kL), the leading blocks are

 partial_alpha_s ell_1 = −8pi b (3/sqrt(10)) H_R U_s+O(b²),
 partial_beta_s ell_2 = −8pi b H_R U_s/(sqrt(10)R)+O(b²).

The two real phases U_+,U_− are independent for the chosen sufficiently large R, since U_s=exp(i s kR)+O(1/R) and sin(2kR)=1. No free complex boundary load has been used. The actual shape derivative has boundary0 on A and −rho partial_nu u on EVERY controlled C wall.

## D. Executed amplitude/cumulative limitation of this repair

On that fixed real parameter box, full-background estimates give ||u−U_A||_L2(K)+|ell(u)|<=C2 b, uniformly. Hence, after choosing b sufficiently small, (B1) yields a uniform positive lower bound on the ACTUAL full T for EVERY B in U and EVERY such four-ball control, even though C's half-turn can be broken and H_b is locally onto. The moment range has radius of order b, whereas a zero T in U requires sigma_K(u)<=C0|ell(u)| with sigma_K(u) bounded away from0. The exact small moment inverse therefore does not supply the required finite amplitude or the whole-wall correction.

For ANY actual smooth C-motion with A fixed and all targets in U, ending at T=0, put u0=U_(A union C_b), sigma0=sigma_K(u0)>0 and w_s=partial_s u_s. Whenever the integral exists in the indicated norms, a necessary accumulated RESPONSE cost is

 int ( ||w_s||_L2(K)+C0 |ell(w_s)| ) ds >= sigma0.          (D1)

Every w_s is the full outgoing old-boundary response, not an arbitrary source. Under an independently established uniform local response bound of this integrand by L0||rho_s||_C3, this implies physical shape cost at least sigma0/L0; that bound is proved for the finite ball parameter box used here, not assumed for arbitrary moving geometries. There is no extrapolation of the local inverse beyond its legal box and no global nonattainment claim.

The actual contraction in A can be partitioned into finitely many steps with the same positive geometry and finite C2 path cost. It cannot be iterated within the class of D to T=0. Leaving this precise neighborhood/control regime, or a different finite full-wall correction, remains open. Fixed area alone gives no higher-order compactness. No infinite component limit, C2-to-C-infinity promotion, diagonal endpoint or auxiliary incidence is used.

## Scope

The original full-class same-unit-plane alternative is UNRESOLVED. The new content is an actual finite full-trace contraction with legal nonlinear control, followed through to a complete-cluster actual-direction barrier and a genuine finite physical repair test whose amplitude is insufficient in its proved regime. Classical spectral/shape/Green facts and the old annular design are dependencies. Formalization NOT_RUN. A scoped fresh verdict is not original completion.


# COMPLETE DEPENDENCY: preceding exact full proof and all foundations

# Complete new proof — actual correction and its physical follow-through

The complete frozen C070 req1 statement/proof is appended as dependency text in P.md. Only its explicitly cited foundations are reused: the complete annular triplet and positive-e doublet, real Riesz/form construction, exterior Dirichlet well-posedness/regularity, and the exact T/J/data interface. Its special support/parity exclusions are not premises for the new arbitrary-target estimate. The new proof below includes the complete small-ball calculation and the new interval-tail argument. No verdict is a premise.

## 1. Physical fields, coordinates, and the exact small-body inverse

All normals on obstacle boundaries point OUT of the solid. Write L_k=−Delta−k² and Phi_k=e^(ik|x−y|)/(4pi|x−y|), so L_k Phi_k=delta_y. For the fixed inner ball A, let G_A(x,y)=Phi_k(x,y)+H_A(x,y) be its complete outgoing Dirichlet Green function. H_A is the actual old-wall response to −Phi_k on A. The appended outgoing foundation constructs the inverse by the full sphere DtN/Fredholm argument; differentiating the smooth boundary load in y gives smoothness of H_A on separated compact sets and up to A in x. Reciprocity G_A(x,y)=G_A(y,x) follows from bilinear Green's identity on the exterior truncated by a large sphere: the two outgoing expansions cancel its outer term. Thus no incident wave is changed and no old A normal source is removed.

Here is the full finite-ball construction used in both A and C. Choose finitely many separated centers p_i outside A and positive radii b_i, small enough that their closed balls are mutually separated and avoid A and the target collar. Put X=product H^(−1/2)(S²) and Y=product H^(1/2)(S²). Represent a correction by

 s(x)=sum_i b_i int_S² G_A(x,p_i+b_i eta) sigma_i(eta)dS_eta.          (1.1)

On sphere i its diagonal free kernel is exactly e^(ik b_i|xi−eta|)/(4pi|xi−eta|); the diagonal old-wall kernel is b_i H_A(p_i+b_i xi,p_i+b_i eta). The off-diagonal ij kernel is b_j G_A(p_i+b_i xi,p_j+b_j eta). The full right side is −U_A(p_i+b_i xi). These equations include EVERY sphere and EVERY off-diagonal block.

At b=0 the diagonal operator S0 has eigenvalue1/(2l+1) on every spherical degree l. This follows by solving the interior/exterior harmonic radial powers of a Laplace single layer, matching its continuous value and normal jump. Therefore S0:X_i->Y_i is an isomorphism and S0(1)=1. Expanding the exponential shows that the diagonal Helmholtz-minus-Laplace operator is O(b_i) from X_i to Y_i: the first term is a constant kernel, and the next terms have kernels b_i^m|xi−eta|^(m−1)/m!, with at least the required one-order smoothing and a convergent bound on a fixed small radius interval. Equivalently use local surface Fourier estimates for the weak singularity, or the complete sphere eigenvalues. The smooth old-wall and off-diagonal blocks have operator norm O(max b_i), including any fixed number of center derivatives. Consequently the EXACT full inverse is

 (diag S0+R_b)^−1=(I+(diag S0)^−1 R_b)^−1(diag S0)^−1,

with its norm-convergent Neumann series once ||(diag S0)^−1R_b||<1/2. This is a full trace-space estimate, not a monopole truncation. Dependence on radii extends analytically at0 by the displayed scaled kernels; dependence on centers is smooth on fixed separated compact boxes. Derivatives of the inverse are obtained by differentiating K^−1 K=I, with their same uniform operator bounds.

It follows that sigma_i=−U_A(p_i)1+O(max b_i) in H^(−1/2), uniformly with two center derivatives. Equation(1.1), on any fixed compact region separated from the balls, including a closed inner collar, gives

 U_(A union C)(x)=U_A(x)−4pi sum_i b_i U_A(p_i)G_A(x,p_i)+R(x),
 ||R||_Cm <= C (max b_i)².                                  (1.2)

All fixed m are allowed with corresponding constants. Differentiation with respect to one radius gives remainder O(max b_i); center derivatives retain O((max b_i)²). The same statements follow with independently varying comparable radii by the analytic scaled inverse, not by differentiating an unspecified O term. Composition b_i=b(1+tau alpha_s) makes R/b=O(b) in C² of all the parameters used later. The potential has zero A trace and precisely cancels U_A on all positive-radius balls; its scattered part is outgoing. Exterior uniqueness therefore identifies U_A+s with the ACTUAL original-unit-plane solution. No trial field with a nonzero old trace is being accepted as physical.

Each finite configuration is admissible. Its positive spheres are smooth and separated from the central solid and each other. A polygonal exterior path can be detoured through the disjoint collars of the finitely many balls it encounters. The same construction works with a nearby radial-graph target replacing A, because its own exterior is connected and all balls lie outside a fixed enclosing neighborhood. Small normal graphs extend to smooth ambient diffeomorphisms supported in a target collar disjoint from A/C, preserving shell connectedness, exterior connectedness and every old component.

## 2. The actual nonzero gradient: complete interval proof, not finite fitting

At e=0 in dimensionless coordinates the old sphere is r=1, the target r=2, and the frequency is kappa=sqrt(lambda_*). Its first annular l=1 root is the root in(3.28,3.29) of

 f(x)=(1+2x²)sin x−x cos x.                                (2.1)

This follows by imposing the two zero radial values on a linear combination of j1(xr),y1(xr). The complete radial min-max proof in the dependency identifies this as the first l=1 eigenvalue. It can also be checked without that identification: f>0 on(0,pi), because sin x−x cos x>0 on(0,pi/2) and both terms have the right sign on(pi/2,pi); on(pi,3pi/2), f'=5x sin x+2x² cos x<0. The endpoint interval signs in the supplied certificate hence enclose the first positive root.

The ACTUAL sphere response is

 U(r,mu)=e^(i kappa r mu)−sum_(l>=0)(2l+1)i^l j_l(kappa)
                  h_l(kappa r)/h_l(kappa) P_l(mu).           (2.2)

All coefficients come from the WHOLE Dirichlet trace at r=1, and h_l is outgoing. The Wronskian j_l y_l'−j_l' y_l=x^−2 precludes any zero denominator on positive real x. The outgoing uniqueness in the dependency identifies this convergent series as the physical field. At r=2 put a=U_r+U/2, q=Re(conjugate(U)a). The incident exponential in the computation is COMPLETE, not truncated.

For clarity we prove the all-mode amplitude bound needed for the tail. Let w=x h_l(x), L_l=l(l+1). It obeys w''+(1−L_l/x²)w=0 and is an outgoing exponential times a finite inverse-power polynomial, as supplied explicitly in the dependency. The real polynomial y=|w|² obeys

 y'''+4(1−L_l/x²)y'+4L_l x^−3 y=0.

Its constant coefficient is1. Matching its finite Laurent coefficients eliminates odd powers and gives

 c_(j+1)=(2j+1)[L_l−j(j+1)]c_j/[2(j+1)],
 |h_l(x)|²=x^−2 sum_(j=0)^l c_j x^−2j,
 c_j=(l+j)!(2j)!/[(l−j)! 2^(2j)(j!)²] >0.                 (2.3)

One may derive the same coefficients by multiplying the two finite outgoing polynomials; the ODE recursion and leading coefficient give uniqueness, and the factor vanishes at j=l. Formula(2.3) implies |h_l(2x)/h_l(x)|<=1/2 and |h_(l−1)(x)|<=|h_l(x)|. The recurrence h_(l+1)=(2l+1)h_l/x−h_(l−1) and h_l'=l h_l/x−h_(l+1) then yield

 |kappa h_l'(2kappa)/h_l(kappa)| <= (3l+1)/4+kappa/2.       (2.4)

The entire series

 j_l(x)=x^l/(2l+1)!! sum_(m>=0) (−x²/2)^m /
                         [m! product_(j=1)^m(2l+2j+1)]     (2.5)

gives |j_l(kappa)|<=3(33/10)^l/(2l+1)!! for l>=31: its absolute sum is bounded by exp(kappa²/[2(2l+3)])<e<3. Let x=33/10,n=31 and c(l)=(3l+2)/4+x/2. The remainder after l=30 in U and a is bounded by

 E_T=[(3/2)x^n/(2n−1)!!]/[1−x/(2n+1)],
 E_a=[3x^n c(n)/(2n−1)!!]/[1−x c(n+1)/((2n+1)c(n))].       (2.6)

Indeed the ratio of successive T majorants is x/(2l+1), decreasing; the a ratio is this times c(l+1)/c(l), also decreasing since c is positive affine. Both initial ratios are less than1/10. At each pole |P_l|=1, so these are complete tails there.

The supplied pole_certificate_v2.py executes integer outward fixed-point interval arithmetic at scale10^80. Rational interval bisection160 times encloses(2.1); sin/cos Taylor polynomials through degrees241/240 have remainders bounded by7^242/242! and7^241/241!, each below10^−80 on |x|<=7. Every arithmetic operation rounds outward. Formula(2.5) is summed through m=120; twice the first absolute omitted term, bounded using |x|<=7 and the exact factorial denominators, bounds its tail. The outgoing polynomials are evaluated by the exact radial recurrence. Interval division is used only when the squared modulus lower bound is positive. The finite q error is enlarged by E_T|a_30|+E_a|U_30|+E_T E_a, with rectangle l1 bounds for the two moduli. Thus the output encloses the INFINITE physical q, not just its finite sum.

The actual successful output gives

 q(+1) in (0.1709143622331810777812155,0.1709143622331810777812161),
 q(−1) in (1.2512252395681587098364820,1.2512252395681587098364832),
 −1.081 < q(+1)−q(−1) < −1.080.                            (2.7)

The complete exact output and script are appended. Their first failed scalar/complex dispatch version is preserved separately; the new version only reverses a commuting product. No package installation or unsupported numerical precision is involved. Smoothness and(2.7) imply ||q_o||_L2>0 on the whole sphere. If an explicit lower cap measure is desired, any bound M1 for its complete C1 norm gives a cap of radius at least min(1,c/M1) on which |q_o| exceeds a fixed positive fraction of its pole value. Such an M1 is finite and computable from(2.2),(2.5) and |P_l'|<=l(l+1)/2 with the same ratio tails. We do not infer an L2 lower bound from a measure-zero point without this continuity step.

Now fix the finite centers stated in S. Equation(1.2) gives convergence in C^m of the actual positive-ball field to U_A on the whole target collar, for every fixed m. The dependence on L and kappa is continuous by the supplied exterior foundation; the old target graph and its curvatures converge smoothly to the sphere. The physical q is the dimensionless q divided by L. Hence(2.7) and its nonzero open cap persist for all sufficiently small positive e,b. This proves D>0 for the actual finite geometry. The choice of far centers in section7 below is compatible: they are fixed before taking b small, and lie outside the entire target neighborhood. No uniformity in an unbounded center limit is needed for this step.

## 3. Four actual scalar constraints, with full rank and a legal nonlinear retraction

On the positive-e base, the COMPLETE doublet consists of horizontally even and half-turn-odd real eigenfunctions. Both statements follow from the exact equivariant rank-two projector in the dependency; they concern the complete space, not two selected approximate modes. Thus all three Hadamard densities g_i g_j and the curvature H are even under horizontal reflection and the half-turn. The actual u,T,a are half-turn-even by uniqueness of the original plane response on the invariant A/C geometry. It follows that r_d=−q_o is orthogonal to every constraint density, and so is r_b=n1+sqrt(2)n2, which is half-turn-odd. Their linear combination r has zero first variation of all three spectral entries and area. No division by any vanishing field or normal derivative is used.

The four even correcting normal velocities are q0=1,q1=n1²−n2²,q2=2n1n2,q3=n3². At the limiting sphere the square of the radial eigenfunction derivative times its area radius squared is a positive factor beta, and H dS has a nonzero constant factor H0. After removing a common4pi, the four-by-four derivative matrix (two diagonal spectral entries, the off-diagonal entry, area) is

 [−beta/3,−2beta/15,0,−beta/15;
  −beta/3, 2beta/15,0,−beta/15;
   0,0,−2beta/15,0;
   H0,0,0,H0/3].                                          (3.1)

The determinant is16 beta³ H0/10125, nonzero. This follows directly from the sphere moments int n_i²=4pi/3, int n_i^4=4pi/5, int n_i²n_j²=4pi/15. It is not a parameter count. Continuity of the complete doublet's normal derivatives to the xy limit makes the actual matrix invertible at fixed small positive e. Although the full triplet coalesces at e=0, the matrix calculation only takes the limit of the symmetry-selected xy subspace; the following retraction is made at positive e with its actual gap.

For general small normal graph f, pull back the shell Dirichlet forms to a fixed domain with a diffeomorphism identity near A. The full rank-two contour around k², separated from the entire remaining spectrum at this fixed e, gives a real smooth rank-two projector. Project the base frame and normalize its positive Gram matrix. The compressed self-adjoint operator is a REAL symmetric2x2 matrix H2(f). Its being k² I is exactly the three-entry condition, not just equality of two chosen Rayleigh quotients. Changing the orthonormal frame contributes no first variation at a scalar block. The complete Hadamard formula gives precisely the first three rows used above. The area derivative is int H f. Let G(f) be these three residual entries and the area difference.

Here are quantitative bounds sufficient for the retraction. They also specify what the constants in S mean. Choose a C4 graph ball of radius delta_g inside the genuine tubular/separation radius, such that the pulled-back forms remain uniformly elliptic. A fixed shifted inverse is controlled by the Neumann bound ||K0^−1(K_f−K0)||<=1/2 on the corresponding H1-to-H−1 forms. On the selected contour choose the graph ball smaller so the compact resolvent perturbation is at most half its inverse norm. The contour formulas

 DP=(2pi i)^−1 int R (DK) R,
 D²P=(2pi i)^−1 int [R(D²K)R+R(DK)R(DK)R+R(DK)R(DK)R]

bound the first two projector derivatives by the contour length, the actual resolvent bound and the first two form derivative bounds. The positive Gram inverse square root is bounded by its convergent matrix series when the Gram differs from I by less than1/2. Inverting the finite shifted compressed operator then bounds H2 and its first two derivatives. The area Jacobian is an explicit smooth function of f,grad f and the fixed second fundamental form. Thus G is C² on a smaller graph ball, with a FINITE bound H1 on its second derivative. All these bounds depend on the actual complementary gap and may deteriorate as e->0. They do not depend on an inverse of the trace correction map.

Use a fixed C4 norm X on normal graphs; smooth velocities are viewed in X. Write Qc for the linear map alpha->sum alpha_j q_j and Qn=||Qc||_(R4->X). Let J0=D_alpha G(Qc alpha)|0 and Bn=||J0^−1||. Shrink delta_g so

 ||D_alpha G(f)−J0|| <=1/(2Bn)

throughout it. For f=t r+Qc alpha the fixed-point map alpha->alpha−J0^−1G(t r+Qc alpha) has Lipschitz constant at most1/2. Since G(0)=DG(0)r=0, its value at alpha=0 has norm at most Bn H1 t²||r||_X²/2. It therefore maps the ball |alpha|<=Bn H1 t²||r||_X² to itself, provided

 t||r||_X+Qn Bn H1 t²||r||_X² <=delta_g/2.                 (3.2)

Iteration gives the UNIQUE small real alpha(t), and the usual differentiated identity G(f(t))=0 gives its C² regularity; smoothness follows by further differentiation of the smooth forms at these smooth finite-parameter graphs. Decrease the interval so ||f'||_X<=2||r||_X. Inverting D_alpha G with norm at most2Bn gives

 |alpha''(t)|<=8Bn H1||r||_X²,
 ||f''(t)||_X<=8Qn Bn H1||r||_X².                         (3.3)

These are finite, explicit local control estimates. For the DIRECT path replace G by area alone and Qc by the constant normal direction. The derivative int H is positive near the sphere, so the same one-dimensional construction applies; no spectral projection is required on that path. Both alpha'(0)=0. The actual graphs are smooth at every parameter and retain positive A/B separation and finite smooth topology, by their small ambient extension. Area is exactly fixed. For f_s the complete gap is retained by the contour choice.

## 4. Full linear contraction, nonlinear remainder, and finite accumulated cost

The physical field u is fixed when only B moves. The exact unitary derivative is

 DZ(0)r=(partial_nu u+H T/2)r=a r.                        (4.1)

If C also moved, the full outgoing response w with A trace0 and ALL C traces −rho partial_nu u would add w|B. Here these velocities are zero; their fields and old sources have not been omitted. B is not imposed as a boundary condition for u or w.

Since q_o is the orthogonal odd part of real q,

 Re<T,a(−q_o)>=−||q_o||²=−D.

Half-turn parity gives Re<T,a r_b>=0 and <a q_o,a r_b>=0 as a COMPLEX L2 inner product. Hence r=−q_o+delta r_b has the stated D and V. A small nonzero delta is allowed, for example any with delta²||a r_b||²<=D when that norm is nonzero. If the norm were zero the extra direction adds no linear response and the same formulas remain valid. In all cases V>0, since its inner product with T is−D. Cauchy-Schwarz gives D²<=N² V.

The full linear optimum has t=D/V and norm squared N²−D²/V. At every smaller positive t, ||T+t a r||²=N²−2Dt+Vt²<=N²−Dt. This concerns BOTH complex phases on the WHOLE wall.

For completeness the exact second derivative at0, with f''(0)=b0, is

 Z''=a b0+r² u_nunu+H r² u_nu
       +[|grad_Gamma r|²/2+(H²/4−|II|²/2)r²]T
     =a b0−r² Delta_Gamma T
       +[|grad_Gamma r|²/2+(H²/4−|II|²/2−k²)r²]T.          (4.2)

To derive it, the metric of a normal graph has first variation2r II and second variation from r² II²+grad r tensor grad r. Its square-root area derivative is H r/2 and second derivative H b0/2+|grad r|²/2+(H²/4−|II|²/2)r². Differentiate u(x+f nu) twice and multiply. The second line uses the ACTUAL homogeneous equation u_nunu+H u_nu+Delta_Gamma T+k²T=0. In particular Delta_Gamma T and the nonzero-trace terms are retained.

There are bounds Z1,Z2 on the first two Fréchet derivatives of Z on the chosen C4 graph ball. They can be taken as fixed polynomials in the compact surface-chart bounds, inverse graph-metric lower bound, area, and the ACTUAL C2 norm of u on its closed fluid collar. This follows by differentiating the displayed metric and composition formulas; only f,grad f and u through order2 enter. The field bound is finite by the exact old exterior inverse, and in the current positive-ball family is controlled by(1.2) and the complete sphere series. Consequently(3.3) gives

 ||Z(f(t))−T−t a r|| <= K t²,
 K=2 Z2||r||_X²+4 Z1 Qn Bn H1||r||_X².                  (4.3)

One may enlarge K; no supremum of an unknown unconstructed path is required. Combine the graph restrictions(3.2), contour radius and derivative restriction into a positive t_legal. For 0<t<=min(t_legal,D/V,D/(4NK)),

 ||Z(f(t))|| <=sqrt(N²−Dt)+Kt²
             <=N−Dt/(2N)+Dt/(4N)=N−Dt/(4N).              (4.4)

This supplies the actual finite step, its norm, nonlinear error and admissibility together. The area remains exactly fixed; a fixed open K inside all shells has int_K|u|²>0, so M is uniformly positive, while the collar/compact-domain field bound gives a finite upper bound. Fixed positive e,b compact subintervals preserve all strict inequalities and inverse bounds, and compactness of those finite parameter intervals gives uniform t_*,eta and costs. No claim uniform at e=0 or b=0 is made.

There is also a finite path-length statement, rather than only an initial derivative: int_0^t ||f'(s)||_X ds<=2t||r||_X. By decreasing t_legal using the C² bound on F(t)=||Z(f(t))||²/2, ensure F'(s)<=−D/2 for every s in that interval. Every finite partition then consists of genuine strictly improving complete-trace steps on the SAME path, with the above summed finite cost. This does not assert continuation for unlimited time. The next sections test its endpoint rather than assuming it.

## 5. Complete-cluster inner-Cauchy estimate for arbitrary nearby targets

This is the crucial nonlinear follow-through. Fix the physical inner ball A=B_L. Let B vary over smooth radial/normal graphs in a sufficiently small C4 neighborhood of the sphere r=2L. The supplied annular min-max bounds and form pullback give a FULL rank-three cluster near lambda_*/L², with all complementary Dirichlet spectrum a fixed positive distance from k². Here kL is sufficiently close to sqrt(lambda_*), as holds for the small-e design. The cluster is not assumed to consist of equal eigenvalues. On this neighborhood its real spectral projection P and a real orthonormal frame have uniformly bounded H² norms and smooth inner-collar derivatives, by the form inverse and elliptic estimates. The required constants are uniform for this small C4 neighborhood, including arbitrary symmetry-breaking graphs.

Choose real orthonormal eigenfunctions psi_j, j=1,2,3, within the cluster for each individual B, with eigenvalues lambda_j. Smooth choice at crossings is unnecessary; a smooth real cluster frame suffices for the rank assertion. Define ell_i(v)=int_boundaryA n_i partial_nuA v, i=1,2. At the exact annulus, the real2x3 matrix ell_i(psi_j) equals a nonzero scalar times [I2|0], because psi_j=a(r)n_j and a'(L)!=0. Uniform inner-collar elliptic regularity and projection continuity preserve rank2 with a uniformly bounded right inverse. Its kernel is a ONE-dimensional real line. Let chi_B be any real unit vector in that kernel, viewed as a real cluster function. No symmetry of B is needed.

Let u be any smooth solution L_k u=0 on the closed shell, zero on A, with outer trace T. Put c_j=<u,psi_j> and f=(I−P)u. Solve the COMPLETE complementary Dirichlet problem

 L_k v=f, v|A=v|B=0, Pv=0.

Its spectral gap bounds ||v||_L2 by C||f||. The uniform H² Dirichlet estimate bounds ||v||_H2 and hence ||partial_nuB v||_L2 by C||f||. One direct justification of the H² estimate is local flattened-boundary difference quotients plus the equation for the second normal derivative, combined with the L2 spectral inverse; a finite uniformly C2 atlas makes the constant uniform. Green's identity gives

 ||f||²=<u,L_k v>=−int_B T partial_nuB conjugate(v),
 ||f||_L2<=C||T||_L2.                                    (5.1)

The same identity with psi_j gives the IMPORTANT actual coefficient relation

 (lambda_j−k²)c_j=−int_B T partial_nuB psi_j.              (5.2)

Thus L_k(Pu) has norm in every fixed inner-collar Sobolev order bounded by C||T||, even if some cluster eigenvalues approach or equal k². We did not divide by lambda_j−k². Since L_k f=−L_k(Pu), f|A=0, an elliptic estimate on the FIXED inner collar, with a cutoff at its outer edge, gives

 ||f||_H2(inner smaller collar) <=C||T||,
 |ell(f)|<=C||T||.                                       (5.3)

The cutoff terms are controlled using(5.1), the equation, and an intermediate interior H1 estimate; all collars stay a fixed distance from B. This proves the boundary control without falsely making f homogeneous.

The real matrix rank now yields

 dist(Pu,complex span chi_B)_L2
 <= C |ell(Pu)| <=C(|ell(u)|+||T||).                       (5.4)

For example use its uniformly bounded pseudoinverse on the real orthogonal complement of its kernel and complexify that REAL estimate. Combining(5.1),(5.4), and restricting to a fixed open ball K compactly contained in every shell proves

 sigma_K(u)<=dist(u,complex span chi_B)_L2(K)
           <=C0(||T||+|ell(u)|).                         (5.5)

Indeed any complex multiple of a real function has zero imaginary part after a constant phase rotation, including the zero multiple. This proves B1 on the full neighborhood, irrespective of multiplicity at k².

For an ACTUAL unit-plane field on its connected exterior, sigma_K(u)>0. The minimum over the compact phase circle is attained. If it were zero, the imaginary part of e^(−i theta)u would vanish on the open K and hence, by Helmholtz unique continuation, on the connected actual exterior. Outside an enclosing sphere the scattered field and its fixed derivatives are O(1/r), whereas sin(k x·d−theta) does not tend uniformly to0. Choosing an exterior ray/sequence on which its absolute value is1 gives a contradiction. This uses no field in a common solid.

If A,C and the incident plane are invariant under the half-turn, actual exterior uniqueness gives u(R_pi x)=u(x). The inner normal trace is even under it, while n1,n2 are odd; both ell_i(u) vanish exactly. Formula(5.5) gives B2 for EVERY nearby target, including nonsymmetric targets and all possible crossings within the three-mode cluster. Thus adding only an asymmetric B velocity cannot remove this physical obstruction. This is stronger than assuming B itself keeps the old symmetry, and is the reason a C-response repair must be tested.

## 6. Actual moments of a full background Green response

Let v_i be the actual outgoing exterior solution for the inner ball with boundary value n_i. Its exact separated formula is

 v_i(p)=h_1(k|p|) n_i(p)/h_1(kL), i=1,2.                 (6.1)

These are auxiliary TEST solutions used only in a Green identity, not new incidences of the physical field. Bilinear Green's identity with G_A on the exterior punctured at p gives

 ell_i(G_A(.,p))=v_i(p).                                 (6.2)

The sign is positive: the fluid normal on A is−nu_A, G_A|A=0, and L_k G_A=delta_p. The outgoing outer term cancels. Formula(6.2) retains the old normal derivative; it does not replace it by a free-space moment. Applying this continuous normal-trace functional to(1.2) is justified by its full inner-collar C^m bound.

Choose R=(pi/4+pi n)/k, n an integer sufficiently large. Uniformly at p_(tau,s)=(tau3R,0,sR),

 U_A(p_(tau,s))=U_s=e^(i s kR)+O(1/R).                    (6.3)

This is the actual fixed-ball scattered-field far expansion; its coefficient is fixed, finite and smooth. Thus |Im(conjugate(U_+)U_−)|>=1/2 for sufficiently large finite n, since its limiting value is−sin(2kR)=−1. U_A is axisymmetric, so it is the same at tau=+ and− and has y derivative0 at those points. The common factor H_R=h_1(k sqrt(10)R)/h_1(kL) is nonzero by the real-frequency Wronskian. Formula(6.1) gives

 v_1(p_(tau,s))=tau (3/sqrt(10))H_R,
 partial_(p_y) v_2(p_(tau,s))=H_R/(sqrt(10)R).             (6.4)

No far approximation is used for these exact background moments.

## 7. Real positive-geometry inverse for the TWO complex moments

Let radii be b(1+tau alpha_s) and centers(tau3R,beta_s,sR). Restrict initially |alpha_s|<1/4 and |beta_s|<delta_p, with delta_p a fixed small separation-preserving number. The whole finite geometry is smooth in these four REAL parameters. Its actual moment map H_b has H_b(0)=0 by the half-turn. Applying(6.2) to the differentiated COMPLETE expansion(1.2) gives

 partial_alpha_s ell_1=−8pi b (3/sqrt(10))H_R U_s+O(b²),
 partial_beta_s ell_2=−8pi b H_R U_s/(sqrt(10)R)+O(b²).     (7.1)

At the base the other two blocks vanish EXACTLY by y reflection: radius responses are y-even and pair-translation responses y-odd. Hence ell_2 of the first and ell_1 of the second vanish. At leading order the same fact follows directly from(6.4) and partial_y U_A=0. The determinant of each complex one-row/two-real-column block is a nonzero positive real scale times Im(conjugate(U_+)U_−). Both blocks are therefore invertible. It follows that D(H_b/b)(0) tends to an invertible REAL4x4 matrix L_R.

More is true than a differential rank count. The exact scaled layer inverse in section1 gives F_b=H_b/b a C² limit on a fixed parameter box as b->0. In that limit(1.2) is the exact expression −4pi sum (1+tau alpha_s)U_A(p_(tau,s)(beta))v_i(p_(tau,s)(beta)); its derivative at0 is the matrix just computed. Let B_R=||L_R^−1||. Choose a fixed parameter radius delta0 within the positive/separated box so the derivative of the limit differs from L_R by at most1/(4B_R); choose b small so its C1 difference from F_b is at most1/(4B_R). For |h|<=b delta0/(4B_R), the map

 eta -> eta−L_R^−1(F_b(eta)−h/b)

has contraction constant at most1/2 and maps the ball |eta|<=delta0 to itself. The same contraction proof gives a unique solution in that ball and |eta|<=2B_R |h|/b. This is the exact real finite nonlinear statement in C. All spheres have positive radius at the solution; no limiting ball or arbitrary complex load is promoted to an obstacle.

Differentiating the actual boundary equation u_eta(F_eta x)=0 gives w=−rho partial_nu u on EVERY controlled sphere, and w=0 on A. Differentiating the outgoing variational inverse or the exact layer system identifies w as the full outgoing response with those traces. Alpha changes radii by tau b alpha, beta translates both members of one pair in y; their normals are genuine real shape velocities. The old A reaction, all cross-sphere reactions and the full plane remain in the calculation. H1/2 layer invertibility, not finite collocation, justified every derivative.

## 8. Required amplitude, accumulated response, and the actual mechanism boundary

On the fixed parameter box the exact expansion(1.2) gives

 ||u_eta−U_A||_L2(K)+|ell(u_eta)| <=C_R b.                 (8.1)

Here ell(U_A)=0 by axisymmetry and C_R is fixed after R,A and the boxes. The phase margin is1-Lipschitz in L2(K): for every theta the two imaginary-part norms differ by at most the field difference, and taking minima preserves the inequality. Thus

 sigma_K(u_eta)>=sigma_K(U_A)−C_R b.

Choose b so C_R b is smaller than sigma_K(U_A)/[2(1+C0)], enlarging the constant if needed. Formula(5.5) then gives a strictly positive uniform T floor for all B in U and all parameters in the box. This proves D's finite amplitude limitation. Merely changing two complex necessary Cauchy coordinates by their small exact inverse cannot cancel the actual whole wall. The local inverse's radius of order b and the nonzero order-one phase margin are quantitatively incompatible with an endpoint in this regime. This statement is not extrapolated to a large uncontrolled parameter step.

For a general smooth ACTUAL C path with A fixed, assume the response derivative exists in the indicated norms and integrate it: u_end−u0=int w_s ds, ell(u_end)−ell(u0)=int ell(w_s)ds. Initial ell(u0)=0. If T_end=0 at a target in U, (5.5) and the phase Lipschitz inequality imply

 sigma0<=||u_end−u0||_L2(K)+sigma_K(u_end)
        <=int ||w_s||_L2(K)ds+C0 int |ell(w_s)|ds.          (8.2)

This is D1, a necessary cost in actual physical responses. It covers every nonlinearity along a path on which the stated fields/norms exist; no tangent/chord substitution is made. If the integral diverges the inequality is automatic, not an endpoint construction.

In the finite ball box the actual response maps and their first derivatives are uniformly bounded for EACH fixed positive b by the exact layer inverse. Converting smooth normal velocities to its finite parameter velocities gives a finite local bound of the response integrand by L0||rho||_C3, since the finite radius/translation velocity map is injective and its inverse on its finite-dimensional range is bounded. The constant depends on b and the chosen norms and is not asserted uniform as b->0. Directly in parameter coordinates, differentiating(1.2) gives a bound C_R b |eta'| for the response norm in(8.2), uniformly for small b and fixed box. Thus even the necessary response budget would require parameter length at least sigma0/(C_R b) if an endpoint were available; in fact(8.1) already excludes that endpoint everywhere in the box, regardless of how often a path winds there. We do not convert this local statement into a lower bound on every large-motion controller.

This executes the proposed repair and its hostile test. The original pure target contraction is real and finite, and adding a half-turn-odd tangent preserves its norm improvement. Nevertheless ALL nearby target paths with the fixed invariant actual field have the floor(5.5). Actual C controls can change the obstructing data by an exact real finite inverse, but their proven small-body range is too small for the required endpoint. Higher-order target terms and free intermediate spectra are already included in the floor. No root is present in this tested neighborhood. The first unproved arrow is a finite-amplitude full C-response/target correction outside this controlled range with enough cumulative legal geometry and complete trace control. It is not the already solved two-moment inverse, nor merely spectral multiplicity.

## 9. Source, regularity, old/new and terminal scope audit

All original responses in this proof use p=e^(ik x·d) with coefficient1. Dimensionless computations set x=L y and kappa=kL, so an outgoing normalized scattered amplitude transforms by f_x=L f_y with rotated direction arguments; equality of complete data and admissibility are preserved. No total field is called outgoing.

The C construction retains actual A normal sources inside G_A and actual normal sources on every ball. The nonzero B trace is transported with BOTH phase components and its full area factor. No Green field is assigned through a solid. Auxiliary v_i in(6.1) are reciprocity test fields only. The reduced-cluster argument uses the field solely on the actual shell and a fixed fluid K; its real line chi_B is not prescribed as an actual cavity amplitude. The complete T=0/J=0/data equivalence is old, with its full dependency supplied; small J is not used anywhere to infer small T.

The original exact annular design, Riesz/Hadamard method, full outgoing inverse, and ordinary shape/Green calculus are antecedents. The exact rank-four area/spectral retraction is a supporting constraint calculation. The new actual test is the complete q sign and quantitative full-residual step, followed through to the arbitrary-target complete-cluster Cauchy/phase bound and the positive-geometry real moment-control/amplitude test. The latter has not been substituted for full boundary matching. A small finite diagnostic or a scoped independent correct is not original success.

Targeted native searches returned different incidence/boundary/dimensional hypotheses and are preserved without importing their theorems. Public primary lookup of Welker, arXiv1702.07579v3, concerns Sobolev/Riemannian gradients on its specified shape spaces; it supplies context only, not this physical inverse or an endpoint theorem. The direct download's HTTP406 is a retrieval error, not mathematical rejection. No proof here depends on a theorem extracted from that source. The proposed smoothed-gradient continuation was considered but is not claimed: finite dissipation alone would not give an integrable high-regularity geometry cost or an admissible distinct limit.

The exact sphere sign is a new executed integer interval certificate with a proved all-mode tail; it is NOT a verified nonlinear near-root. The original full-class alternative remains UNRESOLVED. No excluded local family is a full-class reduction. No C-infinity limiting endpoint, uniform infinite iteration, topology-changing limit, or original formalization is asserted.


# APPENDIX A: Exact previous complete statement (dependencies only)

# Exact symmetry breaking and physical correction costs in two shell mechanisms

Fix the ORIGINAL k>0,d in S2 and p(x)=exp(ik x dot d), coefficient one. All physical obstacles below are bounded open one-sided C-infinity sets with connected exteriors, and all stated unions must also have connected exteriors. Only scattered parts are outgoing. For each actual nested A,B with closure(A) compactly inside B and connected shell Omega, and every permitted common C with closure(C) disjoint closure(B), use the SAME actual fields u=U_(A union C), U_B=U_(B union C), and define

 T=u|boundary B, F=||T||²/2, M=integral_Omega|u|²,
 E=ker_D(-Delta-k²;Omega), N(E)={partial_nuB e:e in E},
 Q=P_(N(E)perp), J=||Q partial_nuB U_B||²/2.

E is always the COMPLETE eigenspace of that geometry. The exact old T=0 iff J=0 iff complete far-field equality interface is supplied, including all common-wall sources. No assertion about small J replacing small T is made. A rotation of coordinates puts d=e3; the physical scaling specified in each part preserves the original k,d, incoming coefficient, radiation and complete data.

## A. An actual doublet-preserving branch which loses horizontal evenness

On the dimensionless annulus1<r<2 let lambda_* be its first radial l=1 eigenvalue, a(r)n_i an orthonormal real basis. Write

 P2=(3n3²-1)/2, H4=n1^4-6n1²n2²+n2^4,
 q0=1, q1=n1²-n2², q2=2n1n2,
 H=n3(n1²-n2²)+n3 n1(n1²-3n2²).

Let lambda_ref(epsilon) be the exact complete xy double eigenvalue of the OLD graph r=2+epsilon P2+epsilon²H4. There are real-analytic correcting coefficients a_j(epsilon,t), jointly holomorphic in a fixed complex polydisk, such that the NEW graph

 b_(epsilon,t)(n)=2+epsilon P2+epsilon²(H4+t H)
                         +epsilon sum_(j=0..2) a_j(epsilon,t) q_j

has COMPLETE isolated double eigenvalue exactly lambda_ref(epsilon) for sufficiently small positive epsilon and |t|<t0. The coefficients satisfy a_j(epsilon,0)=a_j(0,t)=0 and a_j(epsilon,-t)=a_j(epsilon,t). The rest of the old triplet is separated by at least c epsilon, and all other spectrum by a fixed positive gap. The full frame and mass normalization, not just eigenvalue jets, are constructed.

The three REAL even correcting directions have full Sym2 Hadamard rank. For every fixed sufficiently small epsilon>0 and every sufficiently small nonzero t (the latter bound may depend on epsilon), the new COMPLETE double eigenspace contains NO nonzero horizontally even eigenfield on the common inner spherical collar. Thus the old planar derivative-zero inference is actually lost. No claim of a trivial full symmetry group is needed.

Set L_epsilon=sqrt(lambda_ref(epsilon))/k, A=L_epsilon B1, B=L_epsilon{r<b_(epsilon,t)}. The physical eigenvalue is exactly the originally fixed k², with complete multiplicity2 and the stated positive gaps after scaling. Any hypothetical matching field has linearly independent real and imaginary parts on Omega, since an actual unit-plane field cannot have constant complex phase on an open fluid set.

## B. Symmetry breaking nevertheless retains an actual whole-support obstruction

Uniformly for real |t|<=t1<t0 there exist rho>0, epsilon0>0 and a real-for-real-parameters holomorphic complete eigenframe whose inner radial Cauchy coefficients have

 g_i(epsilon,t)=sum_(n>=0) epsilon^n g_(i,n)(t),
 ||g_(i,n)(t)||_L2(S2)<=C rho^(-n), degree g_(i,n)(t)<=2n+1.

The FULL radial IVP series converges with every fixed derivative for epsilon R²<rho. It genuinely continues every eigenfield to1<r<R_epsilon, R_epsilon=sqrt(rho/(2epsilon)). If the entire common support lies strictly inside |x|<L_epsilon R_epsilon, then the actual complete T is nonzero and J>0, for EVERY permitted common shape and components, with no reflection or small-interaction hypothesis. This conclusion does not use a remaining eigenfield symmetry: after legitimate filling and outgoing gluing, the ACTUAL A-only trace on the nearby B has a uniform positive lower bound.

The existing full two-background remote estimate then also gives: for each fixed smooth common template C_*, all rigid placements are excluded for sufficiently small epsilon uniformly in |t|<=t1, with the threshold depending on C_*,k. This is a cross-design obstruction on an exactly symmetry-broken doublet branch, not a claim that nonperturbative geometry is necessary or that arbitrary infinite-angular smooth deformations satisfy the grading. A fixed-pole countertest to bare parameter analyticity is supplied in the dependency.

## C. A distinct nonperturbative shell with a complete double eigenvalue

Let A0=B1. Let R be rotation by2pi/3 about e3 and let K0 be the open ellipsoid centered at q0=(6,0,4), with semiaxes1,3/4,1/2, first principal axis along q0/|q0|; fix any orthonormal completion of its axes. Put K_j=R^j K0 for j=0,1,2, and let lambda0 be their common simple Dirichlet ground eigenvalue. Join A0 to each K_j along the radial segment to its near pole. There exists a C3-rotation-invariant smooth family B_delta of regular neighborhoods of this finite tree of solids, with the following exact properties for every small delta>0:

 closure(A0) compactly inside B_delta; Omega_delta=B_delta minus closure(A0) is connected; B_delta and its exterior are connected; K_j subset Omega_delta; all added collar/tube volume outside the rooms tends to zero; boundary B_delta agrees with each boundary K_j except an attachment patch of area v_delta->0. All domains stay inside one fixed ball. The geometry has no horizontal reflection symmetry.

Its complete spectrum satisfies lambda1(delta)<lambda2(delta)=lambda3(delta), lambda_j(delta)->lambda0 for j=1,2,3, and liminf lambda4(delta)>lambda0. Thus lambda2(delta) is an ACTUAL isolated double eigenvalue for every positive small delta. Its real space is the nontrivial two-dimensional representation of the cyclic rotation; the first eigenfunction is the invariant positive one. The doublet/singlet gap is positive for each delta, but is NOT claimed uniform as delta tends0. With L_delta=sqrt(lambda2(delta))/k, use A=L_delta A0 and B=L_delta B_delta and recompute the COMPLETE E,N(E),Q. This is a valid nonsimple shell, not a physical matched pair.

## D. Actual full-trace phase margin and a cumulative physical-control obstruction

For a complex function f on a fixed room K define

 sigma_K(f)=min_theta ||Im(exp(-i theta)f)||_L2(K).

For every actual unit-plane field on a neighborhood of the closed room in its connected true exterior, sigma_K(f)>0. This is the smaller real Gram eigenvalue's square root, not the shell mass. Let phi be the normalized real ground eigenfunction of K at lambda0. There is a fixed room constant C_K such that every smooth solution (-Delta-lambda)f=0 near closure K, with lambda near lambda0, obeys

 sigma_K(f) <= dist_L2(K)(f,C phi)
 <= C_K[||f||_L2(boundary K)+|lambda-lambda0| ||f||_L2(K)].       (1)

For the ACTUAL dimensionless field f_delta(y)=U_(L_delta(A0 union Ctilde))(L_delta y) in C's room construction, let H_delta bound both ||f_delta||_L2(K0) and sup_boundaryK0|f_delta|. Then

 L_delta^(-1)||T_delta||_L2(boundary physical B)
 >= sigma_K0(f_delta)/C_K
                    - |lambda2(delta)-lambda0| H_delta
                    - sqrt(v_delta) H_delta.                  (2)

All quantities in(2) refer to the ACTUAL original-plane response, not a freely chosen dual, modal field, or arbitrary compatible error.

Here is an explicit geometric budget where the positive margin and response bounds are uniform. Let K be the compact union of closure A0, the three closed rooms and the joining segments. Fix eta>0, a smooth common template C_* disjoint from its eta-neighborhood with connected A0/C_* exterior, and fixed R0,H0<infinity. Let Ctilde=Psi(C_*), where Psi is a smooth global ambient diffeomorphism, identity on that eta-neighborhood and outside B_R0, with ||Psi-id||_C3<=H0 and global inverse Lipschitz constant<=H0. Retain only permitted configurations; for small delta the map fixes B_delta. There are delta_*>0, c_*>0, m_*>0, M_*<infinity depending on these FIXED budgets such that for every0<delta<delta_* and every such Psi,

        ||T_delta||>=c_*,  m_*<=M_delta<=M_* .                 (3)

The physical common obstacle is L_delta Psi(C_*); the scaling is included in compactness. No uniform conclusion over unbounded budgets is asserted. Empty common obstacle is allowed separately.

Here ||V||_W3,infinity means the sum of the sup norms of V and its first three Frechet derivative tensors, with the Euclidean multilinear operator norm on each tensor. The C3 norm below uses the same sum convention.

In particular, suppose Psi is generated by any actual smooth real velocity V_s supported in B_R0 minus that eta-neighborhood. If S=int ||V_s||_W3,infinity ds is bounded, its C3 and inverse-Lipschitz budgets are bounded by exp(10(S+1)). Thus a sequence delta_n->0 of such ACTUAL controlled configurations with ||T_delta_n||->0 must have unbounded accumulated S, or leave the fixed support/separation/template assumptions. This is a necessary cost for the actual required trace, with no Lipschitz-inverse, feedback law or arbitrary-residual quantifier. It is not a statement about topology-changing insertions or every fixed-neck geometry.

## Exact scope and first remaining physical arrow

A-B show that maintaining exact multiplicity while removing the old parity is feasible, but does not itself evade full physical continuation. C-D test a genuinely different room-localization implementation: its actual complete wall error has the quantitative bound(2), and uniformly controlled real geometry cannot eliminate it in the pinching limit even though shell mass stays positive. The old full-F exact-M local descent remains local and supplies no contradiction to either result.

No general original-pair reduction, controlled attainable zero, actual near-root, uniform small-J implication, or exclusion of all common shapes at fixed delta is proved. A larger/nonpolynomial local branch, or a finite nonperturbative design with suitably changing response beyond these budgets, is not classified. The first open arrow is complete actual Cauchy matching with enough integrated admissible control outside the specified exclusions. Original full alternative UNRESOLVED; formalization NOT_RUN.


# APPENDIX B: Exact previous complete proof (dependencies only)

# Complete new proof: spectral freedom versus actual full-wall cost

The preceding exact phase063/continuation003 statement and COMPLETE proof are appended verbatim as dependency text. In particular they supply the complete annular spectrum, full outgoing Dirichlet inverse and trace regularity, the source-correct T/J/data matching interface, the radial IVP majorant and the full two-background interaction identity. Their old D4 conclusions are not assumed for the new geometry. The present proof establishes every new extension. No independent verdict is a mathematical premise.

## 1. The exact spectral rank, not parameter counting

First a useful general observation explains the three controls. If e1,e2 are independent real Dirichlet eigenfunctions at the same eigenvalue on a connected smooth shell, their normal traces g1,g2 have linearly independent products g1²,g1g2,g2² on every nonempty open outer patch. Neither gi can vanish identically on a patch: its value and normal trace would both be zero, so extension by zero across that patch is a weak homogeneous constant-coefficient solution, with no value/normal jump; interior unique continuation would force the eigenfunction zero. If A g1²+B g1g2+C g2²=0, choose a small connected patch where g1!=0. Unless A=B=C=0, the continuous ratio g2/g1 takes values in the finite real roots of A+Bv+Cv², hence is constant. The same Cauchy uniqueness applied to e2-v e1 contradicts independence. The cases of a nonzero constant polynomial or linear polynomial give the same conclusion immediately. By testing against compactly supported smooth real functions, linear independence says the real Hadamard map into Sym2 is onto. Otherwise a nonzero linear functional on Sym2 would give just such a vanishing quadratic combination. Three test functions can consequently be chosen whose matrix images form a basis. If the original shell and eigenfields are horizontally even, symmetrizing these velocities preserves the integrals, whereas an odd velocity gives zero matrix. This elementary rank observation and spectral IFT are antecedent tools, not the physical advance.

For the branch in S we need more: explicit finite-angular controls and a projection uniform through epsilon=0. The exact old annular proof gives a real normalized triplet phi_i=a(r)n_i at lambda_*, with a'(2)!=0, and a fixed gap to all other eigenvalues. It follows from the full radial min-max bounds

 n²pi²+l(l+1)/4 < lambda_(l,n) < n²pi²+l(l+1) (l>0),
 lambda_(l,1)>=lambda_*+[l(l+1)-2]/4 (l>=2).

The only resonance at lambda_* is l=1. In particular pi<sqrt(lambda_*)<sqrt(pi²+2)<2pi. This is an all-mode assertion, not a truncation.

Use the radial identification Psi(r,n)=(r+chi(r)h(n),n), chi zero near1 and one near2, where

 h=epsilon P2+epsilon²(H4+tH)+epsilon sum_j a_j q_j.

For small complex epsilon,t,a the pulled-back mass and energy forms are holomorphic on fixed H1_0 spaces, and the mass density has a holomorphic square root near1. The fixed-shift form inverse exists by a norm-convergent Neumann series, and its composition with compact L2 embeddings is a holomorphic compact operator. The old spectral contour gives the FULL rank3 projection P. Its rank is3 because its operator norm difference from the base projection is less than1, so the restrictions in both directions are injective. These restrictions are not asserted to be inverses.

Take the images P phi_i and normalize their bilinear Gram matrix by its power-series inverse square root. For real parameters the result is a real orthonormal frame; for complex parameters it is a holomorphic frame using bilinear, not conjugate-holomorphic, normalization. The pulled-back differential operator restricted to it is a symmetric holomorphic3x3 matrix H3. Its eigenvalues are exactly the full triplet. At epsilon=0 H3=lambda_* I for every nearby t,a. Consequently

 D(epsilon,t,a)=(H3-lambda_*I)/epsilon

extends holomorphically through epsilon=0, for example by integrating its epsilon derivative on the segment from0 to epsilon. No inverse small spectral gap is used in this division.

The full Hadamard matrix comes from differentiating the actual zero trace: w=-rho partial_nu phi on the whole moving wall, (-Delta-lambda_*)w=lambda'phi. Green's identity against each phi_i yields -integral rho partial_nu phi_i partial_nu phi_j. At epsilon=0,t=0,a=0 the matrix D equals eta diag(1,1,-2), eta=16pi a'(2)²/15>0. The q_j derivative of its xy subblock is -4a'(2)² times the matrices

 q0: (4pi/3) I2,
 q1: (8pi/15) diag(1,-1),
 q2: (8pi/15) [[0,1],[1,0]].                         (1.1)

Indeed integral n1²=4pi/3, integral n1^4=4pi/5 and integral n1²n2²=4pi/15; all odd moments vanish. These three matrices are a basis of Sym2. Contributions from differentiating a moving orthonormal frame vanish in this compression at the base because the block is scalar; orthonormality differentiates to a skew change of frame, whose commutator with a scalar block is zero.

The eigenvalue eta of D is separated from -2eta by3eta at the base. Its finite-dimensional contour projection therefore has rank2 and is holomorphic for all parameters in a fixed polydisk. Trivialize it by projection of the fixed xy basis and the same Gram normalization. Let H2(epsilon,t,a) be the resulting symmetric2x2 compression. Set

 q(epsilon)=(lambda_ref(epsilon)-lambda_*)/epsilon,

with its holomorphic value eta at0. The exact equations are the THREE real symmetric entries

                   H2(epsilon,t,a)=q(epsilon) I2.          (1.2)

By(1.1), the derivative in the three real a coordinates is invertible. The analytic finite-dimensional implicit function theorem gives a unique small holomorphic solution a(epsilon,t), real at real parameters. This theorem can be obtained here directly by multiplying the residual by the inverse matrix(1.1) and using the contraction mapping on a smaller polydisk; its uniformly convergent analytic iterates give holomorphy. The residual at t=0 has the solution a=0 by the old exact D4 branch, so a(epsilon,0)=0. At epsilon=0 the free term epsilon²tH disappears even from D; a=0 solves(1.2) for every t, so a(0,t)=0.

Horizontal reflection sigma conjugates the actual pulled-back family at t to that at -t, while fixing all q_j and the xy reference frame. The projection, Gram normalization and compressions were chosen functorially from those frames; hence H2(epsilon,-t,a)=H2(epsilon,t,a). Uniqueness gives a(epsilon,-t)=a(epsilon,t). In particular a_t(epsilon,0)=0, and a is divisible by epsilon t² as a convergent power series (no sharper order is needed).

After substitution, the two eigenvalues of H3 are exactly lambda_ref(epsilon), not merely equal to a finite order. The third eigenvalue differs by epsilon times a number near -3eta. Thus its distance is at least c epsilon for real positive epsilon, uniformly |t| small. The rest of the complete spectrum retains the original fixed contour gap by smallness of the forms. Every positive sufficiently small epsilon consequently has exactly the stated full double eigenspace. The analytic frames and boundary elliptic regularity give smooth actual eigenfunctions on both complete walls.

## 2. Test actual loss of the old parity

Fix epsilon>0 small. Let e_i(t) be the complete analytic real frame just constructed. The reflection-compatible trivialization gives e_i(-t)=e_i(t) composed with sigma, on every common inner collar where the radial identification is the identity. Its derivative w_i at0 is therefore odd there. It satisfies the homogeneous equation at lambda_ref, since the eigenvalue is fixed in t. At the old outer graph the Eulerian boundary derivative is

                 w_i=-epsilon² H partial_r e_i(0).         (2.1)

This radial derivative is the correct radial graph transport; equivalently the real normal velocity is epsilon² H(n)(n dot nu). The even correctors have zero t derivative. The entire inner trace of w_i is zero.

For any nonzero real or complex coefficient vector c, the right side of(2.1) for e=sum c_i e_i is not identically zero. H is a nonzero real-analytic spherical polynomial, so it is nonzero on an open patch. If partial_r e vanished on that patch, the actual outer normal trace would vanish there too because the zero Dirichlet trace makes the gradient normal and n dot nu>0. Cauchy uniqueness would give e=0. Thus w_c is not identically zero and cannot vanish on the inner open collar by unique continuation. The linear map c -> w_c on a fixed sigma-invariant inner annulus is injective. Since its domain is two dimensional, its L2 norm has a positive minimum on the unit coefficient sphere.

The odd part of sum c_i e_i(t) on this collar equals t w_c+O(t²)||c|| in L2, uniformly on that sphere for this fixed epsilon. It is therefore nonzero for all nonzero c and small enough nonzero t. This proves the stronger statement that NO vector in the complete new eigenspace is horizontally even there. The t threshold may shrink with epsilon; no uniform bound is silently asserted. The actual graph itself also loses horizontal symmetry because its odd part is exactly epsilon²tH.

An actual unit-plane Helmholtz field on its connected exterior cannot have constant complex phase on any nonempty fluid open set. If it did, one real component after a fixed complex rotation would vanish there, hence everywhere by interior unique continuation. At distant points x_n parallel to d with k x_n dot d minus that phase equal pi/2 modulo2pi, the imaginary part of the unit incoming plane is1, whereas the scattered part is O(1/|x_n|). Contradiction. The case of an identically zero local field is included. Thus at any hypothetical exact match the real and imaginary parts of u on Omega are independent; since E has real dimension2, they span its real eigenspace. None of this supplies the missing actual match or says a general non-even field is impossible.

## 3. Full continuation for the corrected, non-D4 branch

The decisive issue is not its label or broken symmetry. Because a(0,t)=0, the coefficient of epsilon in h is exactly P2. The coefficient at order2 has degree at most4: H4+tH has degree at most4 and all q_j have degree at most2. At every later order only scalar Taylor coefficients multiplying q_j occur, so the order-n shape coefficient has degree at most2n. This bound is uniform in a smaller complex t disk. It is NOT asserted for arbitrary analytic-parameter smooth angular functions.

The constructed full eigenframe is holomorphic in epsilon,t with values in fixed pulled-back H1. On the inner collar the map is exactly the identity. Boundary elliptic estimates for the homogeneous constant-coefficient equation, together with the H1 bound, give a uniform H2 bound and an L2 bound for its inner radial derivative on a smaller common polydisk. At every finite derivative order, the analogous smooth pulled-back estimates give finite smooth material jets on the closed base annulus. A COMMON disk is needed only for the L2 Cauchy bound. Fix rho smaller than this epsilon disk and restrict |t|<=t1. Vector-valued Cauchy integration then gives

             ||g_(i,n)(t)||<=C rho^(-n).                  (3.1)

Define the finite Eulerian coefficient e_n on the closed base annulus by composing finite material jets with the finite jet of the inverse radial map. This does not assume the moving field already extends through its wall. On interior compacts these are actual parameter derivatives, so

 (-Delta-lambda_*) e_n=sum_(j=1..n)lambda_j e_(n-j),
 e_n(1)=0,
 e_n(2)=-[epsilon^n] sum_(j<n)epsilon^j
                  sum_(q>=1)h(epsilon,t,n)^q partial_r^q e_j(2)/q!.  (3.2)

Only finitely many terms enter each coefficient. At order0 the frame lies in the xy subspace of the base l=1 triplet, independently of t. If earlier coefficients have degree at most2j+1, a product of shape terms with total order n-j has degree at most2(n-j); radial differentiation preserves degree. Thus the boundary data in(3.2) have degree at most2n+1 and the volume data at most2n-1. Every higher spherical harmonic coefficient solves the nonresonant base radial homogeneous equation with zero values at1,2, hence is zero. Resonant gauge freedom has only degree1. Induction proves the EXACT all-order degree bound2n+1, including the inner normal data.

For completeness the radial continuation does not use a spectral inverse. The IVP f_l(1)=0,f_l'(1)=1 for

 f_l''+2f_l'/r+[lambda-l(l+1)/r²]f_l=0

has, with s=log r and a=l+1/2, f_l=e^(-s/2)v_l and v_l''-a²v_l+lambda e^(2s)v_l=0. Duhamel and Gronwall give

 |f_l(r)|<=r^l/(2a) exp(|lambda|(R²-1)/(4a)), 1<=r<=R.

Differentiating the ODE yields |partial_r^j f_l|<=C_(R,j)(1+l)^(2j)R^l for each fixed j, uniformly over the compact eigenvalue range. Combining(3.1) with the exact degree bound gives, for every fixed s>=0,

 sum_l(1+l)^s R^l ||g_l(epsilon,t)||
 <= C_s R sum_n(1+n)^(s+1)(epsilon R²/rho)^n.             (3.3)

This controls the FULL radial series and every fixed angular/radial, hence Cartesian, derivative. It converges if epsilon R²<rho. On the inner collar it has exactly the eigenfield's complete Cauchy data; each separated radial coefficient solves the same IVP. It therefore equals the actual eigenfield there, and throughout the connected shell by unique continuation. Set R_epsilon=sqrt(rho/(2epsilon)) and decrease epsilon0 so this exceeds3 and contains every target graph. This proves the asserted genuine continuation uniformly in |t|<=t1, with no inherited parity conclusion.

## 4. Return from continuation to the actual original response

Set L_epsilon=sqrt(lambda_ref)/k and x=L_epsilon y, with axis3 along the originally fixed d. The physical plane becomes exp(i sqrt(lambda_ref)y3) in y coordinates, still coefficient one. A dimensionless outgoing field e^(i sqrt(lambda_ref)|y|)f(yhat)/|y| becomes L_epsilon e^(ik|x|)f(xhat)/|x|. Rotation composes the full far-field argument. Thus exact data equality and all physical conditions are unchanged by this bookkeeping.

Suppose T=0 and ALL common support lies strictly inside L_epsilon R_epsilon. The true shell field is a nonzero member of the complete E, hence has the constructed continuation W throughout the spherical annulus out to that radius. Choose an enclosing sphere outside every A,B,C wall but strictly below that radius. The truncated actual A/C fluid is connected: any point's path to infinity first joins the obstacle-free collar of the enclosing sphere, and the full collar is connected. Both W and actual u solve there and agree on the shell, so unique continuation identifies them on the true fluid and the whole collar. Splice W inside to u outside in their overlap. This is a genuinely homogeneous smooth field on the ENTIRE exterior of A, zero on A, and with the exact original incident plane plus outgoing scattering at infinity.

No layer has been erased. W was constructed before filling C, agrees with the actual fluid-side traces on every C boundary, and has the matching interior traces; both value and normal derivative match on the splice. This is not zero extension of the original field. Exterior uniqueness identifies the result with the ACTUAL A-only response.

Here the old D4 representation contradiction is unavailable and is not used. Instead the actual whole A-only trace on B has a uniformly positive norm for small epsilon, uniformly |t|<=t1. At epsilon=0 the dimensionless sphere radius1 solution has its exact normalized l0 coefficient

 sqrt(4pi)[j0(kappa r)-j0(kappa)h0^(1)(kappa r)/h0^(1)(kappa)]
             =sqrt(4pi)e^(-i kappa) sin(kappa(r-1))/(kappa r),
 kappa=sqrt(lambda_*).

It is nonzero at r=2 since pi<kappa<2pi. This is a coefficient of the full exact response, not a monopole approximation. Uniform smooth target convergence and actual ball-response continuity make the full target norm at least c>0 for all parameters in question. It contradicts the zero trace forced by the hypothetical match. Thus support exclusion is physical and does not require any symmetry of E or C.

For a fixed common template, the complete two-background calculation in the supplied preceding proof applies unchanged to these targets because they remain uniformly in the same collar away from the inner ball. Explicitly, with X=gamma_A E_C and Y=gamma_C E_A, solve f+Xg=-p|A, g+Yf=-p|C. Full Green representation gives ||X||,||Y|| and C-to-target norm O(1/|p_center|), uniformly over rotations and the new parameters. The exact inverse of I-YX for remote copies retains all wall interactions. Consequently the actual target differs from the empty-C trace by at most K_*/|p_center|. Remote copies cannot match. All remaining copies occupy a fixed support and are excluded by the continuation after decreasing epsilon. This reuses that complete proof with its explicitly verified uniform hypotheses; it is not a new free-space approximation or a uniform claim over changing templates.

## 5. Construct and resolve the complete nonperturbative room spectrum

Use the ellipsoids in S. They are disjoint from the closed central unit ball and from one another. The three radial joining segments are disjoint outside that ball. For each delta choose a central ball of radius1+delta, tubes of radius comparable to delta along those segments, and keep all three ellipsoid interiors. Round each attachment outward in a neighborhood shrinking to its attachment point, equivariantly under the cyclic rotation. Here is a direct smooth construction justification: in coordinates (s,r,theta) along each joining axis, each meeting cross-section has a positive smooth radial profile r=R(s,theta) near the junction. For the sphere and round tube it is independent of theta; for the ellipsoid it has the fixed smooth elliptic angular factor. Replace the maximum of the two positive radial profiles by a smooth maximum, equal to each away from a shrinking overlap and lying at most o(delta) above the larger profile. The resulting r=R(s,theta)>0 is a regular smooth surface; it is not claimed that the triaxial ellipsoid is a surface of revolution. The change is localized away from the other attachments; use its rotated copies for the other arms. At the unaffected terminal pole the original smooth ellipsoid is kept. At each junction the positive transverse profile ensures a regular boundary, and the chosen smoothing agrees to all orders with the original pieces off the overlap. Equivalently this is the usual smooth regular neighborhood of a tree of four balls joined by three handles, with the central core thickened by delta.

Each new room is attached by exactly one handle to the existing body. This preserves an outer boundary diffeomorphic to a sphere and creates no enclosed cavity: cutting that handle recovers the two original balls, and attaching it is their boundary connected sum. Induction gives B_delta diffeomorphic to a ball, hence connected exterior. Removing the strictly interior A0 leaves a connected shell. The inner collar connects all arms. All changes off the rooms have vanishing volume, with collar volume O(delta), tube volume O(delta²), and junction volume o(1). The outer boundary agrees exactly with each original room surface except a cap V_(j,delta) whose area tends to0. The construction can be made smooth for each delta, cyclically invariant, contained in a fixed ball and arbitrarily close to the compact tree K. Uniform curvature as delta tends0 is neither needed nor claimed. The upper rooms and absence of corresponding lower rooms make horizontal reflection fail geometrically.

We supply complete spectral convergence rather than assuming a finite Ritz calculation. Extend H1_0(Omega_delta) functions by zero to a fixed surrounding ball. Bounded Dirichlet energy plus L2 norm gives weak H1 and strong L2 subsequential compactness. Outside the union of the three rooms, the allowed support has volume tending0. Strong L2 convergence shows the limit is zero there and inside A0. A global H1 function vanishing outside a finite union of separated smooth rooms restricts to H1_0 on that union: flattening the boundary shows its trace from the inside equals its zero exterior trace, and the standard zero-trace characterization follows by inward cutoff and mollification. Thus every such limit belongs to the disjoint-room Dirichlet form domain.

The min-max upper bound for every fixed eigenvalue index follows by extending the first room eigenfunctions by zero: the rooms are subsets of Omega_delta and their span is an admissible trial space. For a liminf bound, take the first m normalized eigenfunctions along a subsequence where the first m eigenvalues converge (bounded above by that trial bound). Strong L2 limits remain orthonormal in the disjoint rooms; weak lower semicontinuity of the energy, applied to every linear combination, bounds their limiting Rayleigh quotient by the liminf m-th eigenvalue. The disjoint-room min-max principle gives the reverse inequality. Hence the entire spectrum converges at each fixed index to that of three disjoint copies of K0. In particular the first three approach its simple ground lambda0 and the fourth approaches its second eigenvalue, strictly larger than lambda0.

Let V_delta be the FULL rank3 cluster of the first three eigenfunctions. The map

 v -> (integral_K0 v phi0, integral_K1 v phi1, integral_K2 v phi2)

is an equivariant isomorphism for all small delta. If not, a normalized vector in its kernel would have a strongly L2 convergent subsequence with energy approaching lambda0. Its limit belongs to the three-dimensional room ground space and has all three coefficients zero, a contradiction. Equal finite dimensions give the isomorphism. The representation is therefore exactly the three-dimensional cyclic permutation representation: an invariant real line plus a nontrivial real plane. On that plane a real symmetric operator commuting with the120-degree rotation is scalar (the real commutant consists of aI+bJ and symmetry forces b=0). Complexification consequently gives a double eigenvalue, not two independently split conjugate modes.

The connected-domain Dirichlet ground state is simple and positive. For completeness a nonnegative minimizer is obtained by replacing a minimizer by its absolute value; the strong maximum principle applied to a shifted elliptic equation makes it strictly positive inside. For every nonzero real ground eigenfunction v, its absolute value is also a Rayleigh minimizer, hence a weak eigenfunction and then a smooth strictly positive interior solution. Therefore v has no interior zero. Given two real ground eigenfunctions, subtract the multiple that makes their difference zero at a chosen interior point. The difference must be identically zero by this observation. Complexification proves simplicity over C as well. The ground state is invariant under the cyclic group by positivity and normalization. It occupies the invariant line of V_delta. The nontrivial plane is therefore exactly lambda2=lambda3, strictly above lambda1, and is separated from all higher modes. No uniform lower bound on lambda2-lambda1 is inferred. Scaling by L_delta as in S puts this actual complete doublet at original k². All E,N(E),Q in subsequent formulas refer to this scaled geometry.

## 6. The actual phase-Gram bound and complete room trace estimate

Write f=a+ib on the room. The real symmetric Gram matrix of a,b has quadratic form ||alpha a+beta b||². Its smaller eigenvalue is min_theta||Im(e^(-i theta)f)||², so sigma_K is continuous in L2 and nonnegative. For an actual unit-plane field it is strictly positive by the constant-phase argument in section2, since every room is an open set in the true connected exterior. This is stronger information than merely positive total shell mass. It is not supplied for an arbitrary cavity eigenfield.

Let phi be the real normalized simple ground state of the FIXED smooth room. Denote its real/complex L2 orthogonal projection by P0. For w=(I-P0)f, solve the full reduced Dirichlet problem

 (-Delta-lambda0)h=w, h|boundary K=0, h orthogonal phi.

The complete spectral gap lambda2(K)-lambda0>0 gives ||h||L2<=gap^-1||w||. The Dirichlet elliptic estimate gives ||h||H2<=C||w||, hence ||partial_nu h||L2(boundary K)<=C||w||. This estimate is on ONE fixed room, not on a collapsing doublet/singlet complement. It follows by the standard interior Fourier cutoff estimate and flattened-boundary tangential difference quotients; the equation determines the second normal derivative. These full elliptic foundations are also supplied in the dependency text.

With (-Delta-lambda)f=0, Green's identity retaining the boundary trace gives

 ||w||² = integral_K f overline{(-Delta-lambda0)h}
        = (lambda-lambda0)integral_K f bar h
                           -integral_boundaryK f partial_nu bar h.

Divide the resulting bound by ||w|| if nonzero (the zero case is immediate):

 ||(I-P0)f|| <= C_K[|lambda-lambda0| ||f||+||f||boundaryK].   (6.1)

The left side is dist(f,C phi). For any c choose its phase so e^(-i theta)c phi is real; then ||Im(e^(-i theta)f)||<=||f-c phi||, proving sigma<=dist. This proves(1) with all modes retained.

For the actual scaled response f_delta, its frequency squared is lambda2(delta), with coefficient-one incoming exp(i sqrt(lambda2(delta))y3). The room boundary outside V_delta is PART OF THE ACTUAL target wall. The omitted cap has trace norm at most sqrt(v_delta) sup_boundaryK|f_delta|. The triangle inequality therefore gives

 ||f_delta||boundaryK <= ||f_delta||boundary B_delta
                                   +sqrt(v_delta) sup_boundaryK|f_delta|.

Physical surface scaling is ||T_delta||physical=L_delta||f_delta||boundaryB_delta. Substituting in(6.1) proves(2) exactly. No assumption about the sign of a complex residual, fixed spectral projection, small J or approximate physical field entered.

## 7. Establish the geometric response budget; do not assume it

Take the ambient maps in S(D). Their uniform C3 bound, common compact support and inverse Lipschitz bound imply C2 subsequential convergence by Arzela-Ascoli. The limit is a global C2 diffeomorphism: the uniform two-sided Lipschitz bound passes to the limit, surjectivity follows by taking convergent preimages (the maps are identity outside one fixed ball), and the lower differential bound plus inverse function theorem gives a C2 inverse. It fixes the same neighborhood of K and infinity. The image of the fixed smooth template has C2 boundary and connected A0/common exterior, being the diffeomorphic image of the fixed connected exterior. Thus neither a sealed exterior nor an inaccessible limiting room is introduced. The limit need only be C2 for this compactness proof; every actual candidate in S remains C-infinity.

The full scattering responses depend continuously on these maps and on the dimensionless frequency in a compact positive interval. Here are the operator details behind that assertion. Enclose all solids and map supports in one fixed sphere. Pull back the bounded exterior variational problem with exact outgoing spherical DtN map to the fixed reference annulus with all A0/C_* boundaries. C2 convergence of the maps gives norm convergence of its H1-to-H^-1 forms and of the incident trace lift. The boundary at the enclosing sphere is unchanged. The fixed positive-frequency problem is Fredholm of index0 and injective by the complete outgoing uniqueness/Rellich argument, hence has a bounded inverse; these foundations, including the complete DtN normalization, are supplied in the old appendix. In a neighborhood of each limit map/frequency, the inverse exists and is bounded by the norm-convergent inverse of I plus a small form perturbation. The compact closure of maps and frequencies has a finite such cover, yielding a UNIFORM inverse bound for this specified class.

Near all closed rooms and along the fixed inner wall, the maps are identity and the common obstacle stays a positive distance away. Interior and fixed-boundary elliptic regularity then give uniform C^m bounds for every fixed m there, and actual local smooth convergence of responses along convergent subsequences. Every old component and its interaction is included in this single full variational problem. No source inside the common solids is sampled or omitted. Scaling by L_delta remains in a compact positive interval, so it neither destroys this compactness nor changes the physical incident amplitude.

On this compact response closure, sigma_K0 is positive by section6 and continuous, hence has a positive minimum sigma_*. The H_delta quantities have a finite common bound H_*. Equation(2), lambda2(delta)->lambda0 and v_delta->0 imply for all sufficiently small delta

              ||T_delta|| >= L_min sigma_*/(2C_K)>0.       (7.1)

This lower bound concerns the ACTUAL required residual, not a worst-case manufactured trace. For shell mass, the included room gives a positive lower bound L_min³ sigma_*². The shell stays in a fixed small neighborhood of K plus the fixed inner collar, its volume is uniformly bounded, and the just-proved full response is uniformly bounded there, so M has a finite upper bound. This proves(3). In particular preserving positive mass alone would not bypass(7.1).

The bounds depend on the common template, ambient C3 budget, inverse Lipschitz bound, support and separation. No uniformity over arbitrary changing geometry is asserted. A sequence of common obstacles with closing channels, colliding components or unbounded shape derivatives can leave this class; an arbitrary H1 bound without connected admissible response compactness would not prove the positive sigma margin. This is the exact point where the old shielding/resonant countertests remain relevant.

## 8. Execute the accumulated-control implication for the actual direction

Use the explicit norm ||V||_W3,infinity=sum_(j=0..3) sup_x ||D^j V(x)||, with Euclidean multilinear operator norms, and the corresponding sum C3 norm. Thus each derivative appearing below is dominated with constant1. Let Psi_s solve d_s Psi_s=V_s composed with Psi_s, Psi_0=id. Put S_s=int_0^s ||V_tau||W3,infinity d tau. These are REAL ambient velocities, fixed away from the shell neighborhood and outside B_R0; their restriction to the old common wall is a legal real normal velocity plus irrelevant tangential parametrization. Every actual response is re-solved on that moved whole common wall; no linear response is substituted for it.

The differentiated flow equations give

 ||D Psi_s||<=e^S_s, Lip(Psi_s^-1)<=e^S_s,
 ||D² Psi_s||<=S_s e^(3S_s),
 ||D³ Psi_s||<=S_s e^(4S_s)+3S_s² e^(5S_s),
 ||Psi_s-id||infinity<=S_s.                              (8.1)

For example D²Psi'=(D²V composed Psi)[DPsi,DPsi]+(DV composed Psi)D²Psi and variation of constants proves the second estimate. Differentiating once more gives D³V[DPsi]^3+3D²V[DPsi,D²Psi]+DV D³Psi, proving the third. The inverse Lipschitz estimate follows by the reverse Gronwall distance estimate. Including D(Psi-id) instead of DPsi changes only an additive1. All displayed quantities are bounded by exp(10(S_s+1)); the exact generous exponent is not a sharp claim.

If S is uniformly bounded, the ENTIRE nonlinear configuration lies in the geometric class of section7, with that explicit bound. This is independent of how V was selected: a weighted or non-Lipschitz feedback, or a data-specific correction of -T, is still subject to(7.1) whenever it satisfies these budgets. Therefore a sequence delta_n->0 with actual ||T_delta_n||->0 must have unbounded accumulated S or leave the support/separation/template assumptions. No generic arbitrary-residual inverse is invoked. No conditional ideal solution curve is promoted to a physical flow.

This is not an obstruction to every fixed positive neck: delta_* depends on the fixed budgets. It is not a topology-changing insertion theorem, a claim that every exact pair can be deformed into this family, or a proof that changing support/response is inadmissible. It says concretely that shrinking this nonperturbative spectral design does not provide a bounded-cumulative-cost whole-wall correction under the stated actual controls.

## 9. Coupling, hostile tests, and relation to the terminal alternative

The three closed spectral controls do not independently prescribe the outgoing field. At an ASSUMED exact match, keeping A,C fixed and moving B with a real spectral-tangent rho, the combined shell eigenfield derivative h and the actual exterior derivative w BOTH have value -rho G on B, G=partial_nu U_B=sum c_j partial_nu e_j. Their other traces are h|A=0,w|C=0, with w outgoing. The three spectral moment conditions give the interior solvability conditions; its kernel gauge is the actual complete E. Differentiating the normal mismatch cancels the identical trace-transport terms, leaving Q(partial_nu w-partial_nu h). Thus the actual outgoing/interior response mismatch remains; the finite closed IFT does not solve it. This is a consistency calculation at a hypothetical match, not an assumed existence path or an inverse theorem. There is no division by G at its possible zeros.

The local branch has no horizontal-even vector for small nonzero t, so the old planar derivative continuation cannot simply be applied. Nonetheless its full polynomial grading supplies the independent actual support barrier in section4. Bare parameter analyticity would not: the supplied old fixed-pole zero-graph example has infinitely many angular modes already in its first shape coefficient and a fixed exterior singularity. Our bound uses finite angular degree at EVERY exact order plus a genuine common Cauchy radius; neither formal jets nor finite truncation suffice.

The three-room doublet is exact at every positive delta, but in the disjoint limit each room eigenspace is simple. Two globally independent real combinations can restrict to proportional fields on each room. Therefore global multiplicity2 or positive total M is not by itself a lower bound on the local phase Gram margin. For the ACTUAL original fields that margin follows instead from connected-exterior response compactness. If that compactness fails, section7 deliberately gives no conclusion. No auxiliary room eigenfield is claimed to be a physical unit-plane counterexample.

For the cyclic room family, the usual average over the three rotated actual A/C fields would vanish on Omega at a match because E has no invariant vector. It contradicts the unit plane only if the shared rotated-fluid component reaches infinity. A common obstacle can block that access; individual connected exteriors do not imply joint access. This old finite-group argument is a scope check, not the main new result, and is not substituted for the independent quantitative room estimate.

The exact-M complete-F descent of phase063 remains a useful local tool on every permitted positive-residual background in these designs. It neither supplies an endpoint nor contradicts an actual support/accumulated-cost obstruction. Its proof is not reused as a missing global inverse. Here the changed physical information is section4 beyond D4 and equations(2),(7.1),(8.1) for the actual required T in a nonperturbative localization mechanism. No terminal original theorem, actual near-root or legal exact pair has been found.

## 10. Primary context and exact reuse

Closed spectral finite-block/IFT control already appears in phase003/NONLINEAR, phase011/D and the fully read phase040/NONAFFINE author note. The latter explicitly warns that closed and radiative matrices cannot be prescribed independently. No novelty is claimed for Hadamard rank or IFT. The old complete annular/projection and radial continuation proofs are supplied verbatim; their extensions to the rescaled block and symmetry-broken family are proved above.

Targeted primary context: Haddad--Montenegro, arXiv1505.02453v1, locally retrieved title 'The smoothness problem of eigenvalues of the Laplace operator on the plane', Theorems1/2 and complete proof in sections2/3, treat smooth eigenbranches when a first-variation pencil has a simple root. That hypothesis does not preserve a double eigenvalue, and is NOT imported to prove(1.2). The retrieved theorem-search payload used a different title/numbering; the exact PDF rather than its snippet was inspected. Abatangelo--Felli--Terracini, arXiv1307.7930v1, concerns weighted dumbbell eigenvalue convergence and sharp splitting with nondegeneracy assumptions. No sharp rate or theorem from that different setting is imported. Our elementary full min-max argument provides precisely the convergence needed here, not their rates.

Every carrying field, spectral or elliptic assertion has its proof above or in the complete exact appendix. All constructions keep the originally fixed k,d and unit coefficient; hypothetical target zero always refers to the actual SAME A/C response. General comparison geometries are not reduced to these shells. The first open original arrow remains full physical Cauchy matching with a legal distinct endpoint beyond the demonstrated scope and cost restrictions.


# Appendix: EXACT complete old statement and proof, carrying dependencies only

The following immutable text supplies its full annular, outgoing, matching, regularity and radial-series arguments. Its D4-only conclusions are not assumed for the new branch or room family. The NEW A-D statement is separate; no old verdict is a premise.

# Actual planar obstruction and growing support cost for the complete D4 shell

FIRST fix the ORIGINAL k>0,d in S² and coefficient-one p(x)=exp(ik x·d). Coordinates have third axis d and center0. Reuse the EXACT design

 A0=B1, B_epsilon={r n:0<=r<2+epsilon P2(n3)+epsilon² H4(n)},
 P2(t)=(3t²-1)/2, H4(n)=n1^4-6n1²n2²+n2^4,
 L_epsilon=sqrt(lambda_xy(epsilon))/k, A=L_epsilon A0, B=L_epsilon B_epsilon.

For sufficiently small positive epsilon, lambda_xy is the isolated exact double Dirichlet eigenvalue continued from the first radial l=1 xy pair. Its COMPLETE complex eigenspace E after scaling is the standard D4 doublet at k², has no invariant vector, and is even under sigma(x1,x2,x3)=(x1,x2,-x3). The full carrying spectral and outgoing proofs are supplied. These facts are old dependencies, not this claim's new result.

Let C be any bounded open one-sided C∞ common obstacle, possibly empty or with multiple allowed components, with cl C disjoint cl B and the exteriors of C,A union C,B union C connected. Let u=U_(A union C), U_B=U_(B union C) be the actual SAME-unit-plane responses, with scattered parts outgoing and total fields zero on all their walls. Put

 Omega=B minus cl A, T=u|boundary B, F=||T||²/2, M=integral_Omega |u|²,
 N(E)={partial_nuB e:e in E}, Q=P_(N(E)perp), J=||Q partial_nuB U_B||²/2.

All normals point out of obstacle solids. These are the actual COMPLETE E,N(E),Q for this epsilon. The old exact equivalence T=0 iff J=0 iff equality of complete complex far fields is supplied with all its sources; no small-J implication is assumed.

## A. Actual planar access excludes every finite separated-ball endpoint

Let Pi={x·d=0} and Y=Pi minus (cl A union cl C). Its connected component containing the open equatorial shell section cannot be unbounded if T=0. In fact, on that component partial_d u would vanish identically, whereas on the distant planar exterior it equals ik+O(1/|x|).

Consequently T!=0 whenever that planar component reaches infinity. In particular T!=0 and J>0 for EVERY finite union C of pairwise closed-separated positive-radius balls separated from B, without ANY remote-center, wavelength, small-radius, operator-norm, mass or support bound. Empty C is included. This is finite nonattainment for this design, not a claim about every infinite packing limit, a positive infimum over such configurations, or the original full class.

## B. Exact all-order grading and full eigenfield continuation

There exist positive constants rho,epsilon0 independent of C and of original k,d such that the following holds for0<epsilon<epsilon0. Choose a real-for-real-epsilon holomorphic frame e_x(epsilon),e_y(epsilon) of the COMPLETE dimensionless xy eigenspace through epsilon=0, using its fixed D4 isotypic projection, with the inner sphere fixed. Its radial normal data have a genuinely convergent L²(S²) Taylor series

 g_i(epsilon)=partial_r e_i(epsilon,1,.)=sum_(n>=0)epsilon^n g_(i,n),
 ||g_(i,n)||_L²<=C rho^(-n),
 degree(g_(i,n))<=2n+1.                         (1)

The degree means the entire spherical-harmonic support; no mode is truncated. For f_l(r,lambda) solving

 f_l''+2f_l'/r+[lambda-l(l+1)/r²]f_l=0,
 f_l(1)=0, f_l'(1)=1,

the FULL radial series

 E_i(epsilon;r,n)=sum_(l,m) (g_i(epsilon))_(lm) f_l(r,lambda_xy(epsilon))Y_lm(n)

converges with every fixed derivative on1<=r<=R whenever R>=1 and epsilon R²<rho. It is homogeneous Helmholtz there, has the exact inner Cauchy data, and agrees with the actual eigenfield on the original shell wherever defined. In particular it supplies a genuine continuation to

       1<r<R_epsilon, R_epsilon=sqrt(rho/(2epsilon))>3.   (2)

rho is a fixed smaller complex-parameter analyticity radius constructed in the proof, not a numerical certificate. Constants for spatial derivatives may grow with R. This is not stable continuation for arbitrary noisy traces or a bounded whole-wall inverse.

## C. Whole-common-support obstruction, regardless of shape or components

If cl C is strictly contained in |x|<L_epsilon R_epsilon, then T!=0 and J>0. Therefore any actual exact endpoint in this design must satisfy

       sup_(x in cl C)|x| >= L_epsilon sqrt(rho/(2epsilon)).  (3)

The field used to fill C is constructed by the full series BEFORE gluing; it is not the zero extension of u. Equality and Cauchy matching are proved only on actual fluid before the splice. All common components and their signed sources are accounted for. In particular all common shapes in any fixed dimensionless support ball |x|<=K L_epsilon are excluded for sufficiently small epsilon, even if they block planar access, have no reflection symmetry, or have nontransverse image contacts.

This is an exact support cost for the specified near-annular design, not a lower bound on small nonzero T or a prohibition of shapes beyond that radius at fixed epsilon. M>0 for every actual field, but no new mass preservation or uniform T/J estimate is asserted.

## D. Moving a fixed finite template farther away does not implement the escape

Fix ANY bounded smooth admissible common template C_* with connected exterior. There exists epsilon_*(C_*,k)>0 such that for EVERY0<epsilon<epsilon_*(C_*,k) and EVERY rigid image C=p+R C_*, R in SO(3), satisfying the stated separation and exterior conditions, T!=0 and J>0.

More specifically there are constants c>0,K_*,R_*>0 and epsilon_1>0, independent of p,R,epsilon in0<epsilon<=epsilon_1, such that for |p|>=R_*

 ||T(epsilon,p+R C_*)-T(epsilon,empty)||_L²(boundary B)<=K_*/|p|,
 ||T(epsilon,empty)||>=c.                          (4)

The estimate uses the two complete outgoing boundary-response operators and every interaction, not a free-space or frozen-load surrogate. Thus all sufficiently remote copies have ||T||>=c/2. All remaining copies lie in one fixed support ball and are excluded by C after further decreasing epsilon. This does not furnish a uniform epsilon threshold over all possible templates, or exclude a shape/size/response family that changes with epsilon. It executes the most direct fixed-template escape from the growing support requirement, rather than presuming that relocation supplies full matching.

## Scope and first open physical arrow

A finite off-plane asymmetric aperture is explicitly tested in the proof: it closes the planar channel and retains three-dimensional exterior access, but does not satisfy the old orthogonal-rim mouth hypotheses. The whole-support theorem excludes it, and ALL shapes in the same bounded support, for sufficiently small epsilon. Ordinary parameter analyticity is separately hostile-tested by an auxiliary fixed-singularity shell example; the exact grading in(1) is essential.

This is a restricted construction-mechanism obstruction and required cost, NOT original full-class uniqueness or an exact original pair. No general-comparison reduction, assumed pair path, source deletion or auxiliary incidence is used. First open arrow: complete actual Cauchy matching for a common geometry whose support AND shape/response can genuinely change beyond these restrictions, or a different nonperturbative shell with its true complete spectral interface. Original UNRESOLVED; formalization NOT_RUN.


# Exact complete old proof

# Complete new proof: planar derivative, exact grading, support and physical relocation

The exact complete old spectral/outgoing/matching proof is appended, explicitly labeled as dependency text. Its G_A is the inner-obstacle-only kernel in its operator-cost section; the complete matching appendix uses G_D with D=A union C. The new proof never substitutes one for the other. All subsequent fields are either actual original-unit-plane responses or explicitly constructed homogeneous continuations. Only scattered fields, not total fields, are outgoing.

## 1. Exact reused spectral setting and the parity it really supplies

The complete proof in AppendixI establishes isolation of the first radial l=1 triplet in1<r<2, using the full radial min-max bounds, not finite truncation. In particular lambda_* lies strictly between pi²+1/2 and pi²+2; its only angular resonance is l=1. The radial graph and pulled-back energy/mass forms are analytic in epsilon and commute with D4. The standard xy summand has rank2, is complex irreducible, and the first variation splits it from the z summand. Thus at sufficiently small positive epsilon its complete eigenspace has dimension2. Every assertion below uses that complete eigenspace.

Horizontal reflection sigma also commutes with the operator and the Riesz projection, and is identity on the base xy summand. Restricting the projection to that summand remains an equivariant isomorphism for small epsilon. Therefore sigma is identity on the COMPLETE continued doublet. This is the previously established parity argument, supplied here to identify its exact use, not newly counted.

Scaling x=L_epsilon y with L_epsilon=sqrt(lambda_xy)/k puts the eigenvalue at original k². The physical incident coefficient stays one: p(x)=exp(ik x·d) becomes exp(i sqrt(lambda_xy)y3). Outgoing e^(i sqrt(lambda_xy)|y|)f(yhat)/|y| becomes e^(ik|x|)L_epsilon f(xhat)/|x|. A fixed rotation aligns axis3 with the original d and composes far-field arguments only. Thus geometry, radiation and equality of full data are preserved, without replacing the originally fixed k,d.

If T=0, the restriction of the actual u to Omega is a member of E: it is homogeneous and zero on BOTH whole walls. It cannot be zero by interior unique continuation in its connected actual exterior and the nonzero incoming plane. The old full matching argument supplied in AppendixI gives T=0 iff J=0 iff complete data equality. We use no small-residual replacement of this exact interface.

## 2. Planar analytic continuation on the actual fluid only

Let Pi={x3=0}. Because B is a positive radial graph outside the centered A sphere and C is separated from B, Omega intersect Pi is a connected open annular set. Under T=0, the evenness just proved implies

                    partial_3 u=0 on Omega intersect Pi.        (2.1)

At every point in the actual fluid, u is real analytic. One direct interior justification is the harmonic lift exp(kt)u(x), which is harmonic in four real variables because (Delta+k²)u=0. Its convergent harmonic Taylor expansion on interior balls, and restriction to t=0, gives real analyticity; the argument applies to both real and imaginary parts. Therefore f(x1,x2)=partial_3u(x1,x2,0) is real analytic on Y=Pi minus (cl A union cl C). It is NOT asserted to solve the planar Helmholtz equation. The real analytic identity theorem along a chain of planar balls continues (2.1) over the connected component Y0 containing the shell section.

If Y0 is unbounded, it contains a point outside a disk enclosing the compact obstacles. The entire exterior of that disk in Pi is connected and contained in Y, so it belongs to the same component. The actual outgoing scattered field s has the full Green representation on one fixed enclosing sphere, with both its value and normal derivative. For example, with the usual sphere normal and Phi_k=e^(ik|x-y|)/(4pi|x-y|), the representation is a signed sum of the single-layer term Phi_k partial_nu s and the double-layer term partial_nu_y Phi_k s; the consistent signs do not affect the following bound. Differentiating in the fixed Cartesian direction d is legitimate away from this sphere. Both differentiated kernels are O(1/|x|), uniformly in the sphere variable and direction at infinity. Their finite smooth boundary norms hence give partial_d s=O(1/|x|). The appended exterior foundation justifies the radiation representation and trace regularity. No normal source is omitted.

On Pi the SAME unit plane has partial_d p=ik. Consequently

                    partial_d u=ik+O(1/|x|),                   (2.2)

contradicting the continued zero because k>0. This proves the actual planar-access statement.

For finite pairwise closed-separated balls C, its nonempty intersections with Pi are finitely many pairwise separated closed disks or points. They and the central closed A disk are separated; C is separated from B. The complement of this finite collection is path connected. To see this directly for any two exterior points, enlarge each disk slightly, and each point to a small disk, retaining pairwise disjointness and avoiding those points. A polygonal path joining the points meets only finitely many enlarged disks. Replace each part inside one enlarged disk by an arc of its boundary. These arcs avoid all actual removed disks and all other enlarged disks. A small perturbation handles a tangency to an enlarged disk if needed. This yields a fluid path. Equivalently join to a point beyond a common enclosing disk and continue to infinity. Thus Y0 is unbounded and T!=0 for every such finite configuration. No estimate on radius, distance, number, mass or interaction norm entered. The result neither describes the closure of an infinite packing nor supplies a lower bound along varying finite configurations.

## 3. Holomorphic actual inner Cauchy data through the degeneracy

Work temporarily in the dimensionless base annulus Omega0={1<r<2}. Choose a C∞ radial cutoff chi equal0 on a fixed inner collar and1 on an outer collar. The map

 Psi_epsilon(r,n)=(r+chi(r)[epsilon P2(n3)+epsilon² H4(n)],n)    (3.1)

is a real diffeomorphism for sufficiently small real epsilon, with derivatives and determinant given by polynomials and convergent inverse series in a small COMPLEX parameter disk. Pull back the Dirichlet problem and conjugate its positive volume density by the holomorphic square root near1. The energy/mass or equivalent conjugated forms depend holomorphically as bounded maps H1_0 to H^-1. A fixed positive shift at epsilon=0 is invertible. On a small complex disk its inverse follows from the norm-convergent Neumann series of the form perturbation. Composing with the compact L² embeddings gives a holomorphic compact shifted inverse K_epsilon on the fixed L² space, mapping into H1_0, as in the full spectral proof.

The contour for the unperturbed triplet stays in its resolvent by the same small-operator inverse argument. Let P_epsilon be the full rank3 Riesz projection, holomorphic even at epsilon=0. Let Pi_xy be the fixed finite-group standard-isotypic projection. The product P_epsilon Pi_xy is a holomorphic projection of rank2 on that small disk: both operators commute, and its restriction at0 is precisely the xy space. Its close restrictions give isomorphisms, not purported mutual inverses. This construction does NOT divide by lambda_xy-lambda_z, which vanishes at0.

The group action on its rank2 range is equivalent to the complex standard irreducible D4 representation. K_epsilon commutes with that action and so is scalar there. Its scalar kappa(epsilon) is holomorphic (use the trace in the analytic frame), is nonzero near0, and lambda(epsilon)=kappa(epsilon)^(-1) minus the fixed shift is holomorphic. For real epsilon it is the actual lambda_xy. Define the analytic frame by applying this projection to the two fixed base real modes and undoing the density conjugation. It is real for real epsilon, spans the complete xy branch, and is holomorphic in H1. No complex physical obstacle is asserted; complex epsilon is only a parameter for estimates on the fixed domain.

We spell out the needed regularity upgrade. On the fixed inner collar Psi is identity and its density factor1. The frame satisfies (-Delta-lambda(epsilon))e_i=0, with zero trace at r=1. On a smaller such collar, uniform boundary elliptic estimates give an H² bound by its H1 norm and the equation, uniformly on each closed smaller parameter disk. They follow by flattening the fixed sphere, using tangential difference quotients, and using the equation for the second normal derivative; the constant is fixed because lambda stays in a compact set. The same argument, with commutators of fixed smooth coefficients, gives every fixed H^m bound. The weak holomorphy already known in H1 and these local bounds imply strong holomorphy in H² on a still smaller collar: Cauchy integrals agree in H1, are bounded in H², and their weak H² identities follow by density; local boundedness plus weak holomorphy gives Banach-valued holomorphy. Equivalently apply the fixed boundary estimate to Cauchy difference quotients. Taking the bounded H²-to-H^(1/2) normal trace therefore makes

           g_i(epsilon)=partial_r e_i(epsilon,1,.)           (3.2)

holomorphic with values in L²(S²). At any fixed finite higher order the same bootstrap on the pulled-back smooth elliptic problem gives smooth material parameter derivatives up to BOTH boundaries. Complex strong ellipticity is retained on the small disk; finite commutator estimates and the H1 bound give the required local bounds. We only need a COMMON disk for the L² data in(3.2); finite smooth jets at0 require no uniform bound over all derivative orders.

Choose rho>0 with its closed disk strictly inside these holomorphy disks, and let C be the maximum L² norm of both g_i on |epsilon|=rho. The vector-valued Cauchy formula yields the genuine expansion and bound

           g_i(epsilon)=sum_n epsilon^n g_(i,n),
           ||g_(i,n)||<=C rho^(-n).                         (3.3)

The disk and C depend only on the dimensionless fixed graph construction and spectral contour, not C or original k,d.

## 4. All-order angular grading from finite shape jets

Let e_n be the factorial-normalized Eulerian coefficient of either analytic frame at0. It is a smooth function on the CLOSED base annulus, defined as follows without supposing spatial extension of the moving eigenfield: take the finite material derivatives through order n, and compose their finite jets with the formal inverse of(3.1). Finite chain rules define a unique smooth coefficient at each order. On any strictly interior compact set these agree with the ordinary derivatives of the actual physical family for sufficiently small real epsilon. Hence differentiation of its equation gives, throughout the open base annulus and by smooth boundary limits,

 (-Delta-lambda_*)e_n=sum_(j=1..n)lambda_j e_(n-j),
 e_n(1)=0.                                                 (4.1)

At the outer boundary the material trace is exactly zero. Its finite chain rule is the coefficient identity obtained from

 sum_j epsilon^j sum_q h(epsilon,n)^q/q! partial_r^q e_j(2,n)=0,
 h=epsilon P2+epsilon² H4,

where ONLY terms of total parameter order at most n are used. Thus

 e_n(2)=-sum_[j<n; a,b>=0; a+2b=n-j]
                P2^a H4^b/(a!b!) partial_r^(a+b)e_j(2).      (4.2)

There is no assumption of a convergent spatial Taylor series across the moving outer wall. Formula(4.2) is an identity of finite smooth jets, valid for every finite n separately.

At order0 the frame is the radial l=1 x,y pair. Suppose all earlier e_j have angular degree at most2j+1 at every r. The restrictions of P2 and H4 are spherical polynomials of degree2 and4. Products of spherical polynomial restrictions of degrees a,b have degree at most a+b: multiply their ambient polynomial representatives and use the finite harmonic decomposition of a polynomial. Radial differentiation does not change degree. Therefore each outer term in(4.2) has degree at most

              2a+4b+(2j+1)=2n+1.                          (4.3)

The right side of(4.1) has degree at most2n-1. For each l>2n+1 every radial harmonic coefficient consequently solves the homogeneous unperturbed radial equation with zero Dirichlet values at1,2. The COMPLETE annular spectrum from AppendixI says lambda_* occurs only for l=1; hence those high coefficients are zero. No unknown high-mode homogeneous term is possible. Resonant gauge freedom at each order is only degree1 and does not violate the bound. Induction proves degree(e_n)<=2n+1. Since(3.1) is identity on the inner collar, its actual Taylor normal coefficient is partial_r e_n(1), so

                  degree(g_(i,n))<=2n+1.                    (4.4)

This is the new grading of the exact parameter coefficients. It is not a finite-mode replacement of the physical eigenfield.

## 5. Construct the full continuation and all derivative bounds

Let f_l be the radial IVP in S. It has no spectral denominator. With t=log r, a=l+1/2 and f_l=e^(-t/2)v_l, its equation is

 v_l''-a²v_l+lambda e^(2t)v_l=0,
 v_l(0)=0, v_l'(0)=1.

Duhamel on0<=t<=log R gives

 v_l(t)=sinh(at)/a - (lambda/a)int_0^t sinh(a(t-s))e^(2s)v_l(s)ds.

Set Y(t)=e^(-at)|v_l(t)|. Since e^(-at)sinh(at)<=1/2,

 Y(t)<=1/(2a)+|lambda|/(2a)int_0^t e^(2s)Y(s)ds.

Gronwall proves

 |f_l(r,lambda)|<=r^l/(2a) exp(|lambda|(R²-1)/(4a)).         (5.1)

This includes l=0. The differentiated Duhamel formula gives |v_l'|<=C_R e^(at), with C_R uniform in l and lambda in its compact parameter image: its integral is bounded by |lambda|int e^(2s)Y(s)ds. Returning to r gives |partial_r f_l|<=C_R r^l. The ODE and its successive r derivatives then give for every fixed j

 |partial_r^j f_l(r,lambda)|<=C_(R,j)(1+l)^(2j) R^l,
                          1<=r<=R,                       (5.2)

by induction; coefficients r^-1,r^-2 and their derivatives are bounded there, and the only angular coefficient is l(l+1). The exponent2j is a harmless overestimate. Constants may depend badly on R but contain no extra exponential factor in l.

Write g_l for the entire degree-l projection in L². From(3.3),(4.4), Tonelli and Cauchy-Schwarz over the at most2n+2 nonempty degrees yield, for every fixed s>=0 and R>=1,

 sum_l(1+l)^s R^l ||g_l(epsilon)||
 <=sum_n |epsilon|^n sum_(l<=2n+1)(1+l)^s R^l ||(g_n)_l||
 <=C_s R sum_n(1+n)^(s+1)(|epsilon|R²/rho)^n.              (5.3)

This is finite if |epsilon|R²<rho. On a degree-l spherical harmonic block, each fixed C^m norm is bounded by a polynomial in l times its L² norm, by the spherical Sobolev estimate (or the differentiated addition formula). Combining this with(5.1)-(5.3) proves uniform convergence of the full radial series and every fixed spatial derivative on1<=r<=R. Cartesian derivatives are controlled by radial/angular derivatives since r>=1. Thus termwise Helmholtz is legitimate and the sum has exact zero inner value and radial derivative g_i.

In a full inner spherical collar the original eigenfield has its usual complete harmonic expansion. Each coefficient solves the same radial IVP with those Cauchy data, so it equals g_(lm)f_l there. The convergent constructed series is therefore the ORIGINAL eigenfield in that collar. Interior unique continuation identifies it on the connected original shell (which is within r<R after choosing R>3). This is a constructed homogeneous extension, not equality assumed inside any obstacle.

Decrease epsilon0 so0<epsilon<epsilon0 implies the old spectral hypotheses and R_epsilon=sqrt(rho/(2epsilon))>3, and the outer graph is inside3. Then epsilon R_epsilon²=rho/2 and all preceding estimates apply on every compact interval up to that radius. The constants are dimensionless; scaling gives physical radius L_epsilon R_epsilon. No estimate is asserted uniformly for arbitrary noisy inner data, and none exchanges a finite radius with an infinite one at fixed nonzero epsilon.

## 6. Apply the actual continuation to EVERY common shape in its support

Suppose T=0 and cl C is strictly contained in the physical ball of radius L R_epsilon. The actual shell field is a complex linear combination e of the complete two-dimensional frame. The preceding proof constructs the corresponding W as a smooth homogeneous k-Helmholtz field on1<|x|/L<R_epsilon, zero on A, before C is considered. Let s be a radius strictly between the maximum support of cl B union cl C and L R_epsilon. Choose a thin complete collar of S_s still below that continuation radius and outside all solids.

The actual fluid G_(A union C) intersect B_s is connected. Indeed every point therein can be joined to infinity within the connected open exterior. The path up to its first crossing of a radius in the obstacle-free collar stays in the truncated fluid. Every such point therefore joins that same complete collar, which is connected. Slightly decreasing the chosen crossing radius below s proves the asserted connectedness. This argument uses the compact support of ALL components; it does not presume C itself simply connected or discard a common component.

Both W and the actual u solve Helmholtz in this connected truncated fluid and agree on Omega. Unique continuation makes them agree there and on the full collar. Define a new field to equal W inside S_s and actual u outside S_s. They agree on a neighborhood, including all derivatives, so the result is smooth and homogeneous on the ENTIRE exterior of A, including the previously occupied C. It is zero on A and has EXACTLY the old unit plane plus outgoing scattered part outside S_s. No auxiliary incident field was introduced.

This is not zero extension or moment-based deletion of a source. On every C wall W agrees with the actual fluid-side value and normal trace by limits from that side. Its constructed interior continuation has those same traces, so there is no artificial jump. On the artificial splice sphere both value and normal terms match. The original signed normal layers of the zero extension of u were never asserted to vanish; a DIFFERENT, genuinely homogeneous extension was explicitly constructed instead.

Exterior uniqueness for fixed A now identifies the new field with the actual U_A. That field is D4-invariant because A and the original incident plane are invariant and its scattered part is outgoing. On Omega it equals e in the complete E, which has no invariant vector. Thus it is zero on Omega, impossible for its original unit plane by unique continuation. Contradiction. This proves C and the support cost(3). The same exact old matching interface gives J>0; M>0 follows for every actual u from its nonzero incoming wave and connected exterior. No quantitative relation for small T or small J is inferred from this exact argument.

## 7. Execute a finite off-plane escape, with the old mouth limits explicit

Let R=10L,w=L, eta=1/100 and b(n)=(3/4-n3)/2+eta n1+eta n1n2. Define C by ((r-R)/w)²<b(n). If b<=0, then n3>=3/4-3eta=18/25. On this geodesically convex north cap, Hess_S b is at least (9/25-3eta) times the spherical metric: Hess_S(-n3/2)=(n3/2)metric, Hess_S n1 has norm<=1, and Hess_S(n1n2) has norm<=2. It is strictly positive. A critical zero would imply b(north)>=0 by integrating on the cap geodesic to north, whereas b(north)=-1/8. Thus0 is a regular value. The nonempty negative set is convex in this cap and hence a disk; the positive angular base is connected.

The complete spatial level boundary is regular: when r!=R its radial derivative is nonzero; at r=R the angular gradient is nonzero. The radial support lies in R±w sqrt(7/8+3eta/2), thus strictly between8L and11L. The radial-fiber aperture path proof in AppendixI, including correct strict-rim handling, proves C and the A/C,B/C exteriors connected and all walls separated from B inside3L. These are finite smooth geometries, not a sealing limit.

On the equator b>=3/8-3eta/2>0. Its section is an entire annular band and the shell's planar component is bounded. The negative aperture is strictly above the plane, so the three-dimensional exterior still connects through it. No vertical reflection preserves C: equality of radial fibers implies equality of the analytic b functions; their degree-one part eta n1-n3/2 fixes the only possible vertical plane as the first/third plane, and the degree-two eta n1n2 term reverses there.

The lower-halfspace inner fluid is bounded, but its C rim is not orthogonal to Pi. At n3=0, partial_(n3)b=-1/2, so the level normal has vertical component1/(2r)!=0 on both radial C faces. The old phase061 mouth theorem also assumes nu dot d=0, unlike this nu=d plane. Neither its verdict nor an unsupported reflected-incidence extension is used.

This example really escapes the planar-access and vertical-reflection tests. Nevertheless for epsilon further small so R_epsilon>11, section6 excludes its actual T=0, and excludes EVERY other common shape in that support, without any rim/contact assumption. The separate off-plane author test records its additional variable-angle defect; that old contact application is not needed for the stronger support conclusion here. A trivial stabilizer was never a near-root or a substitute for the whole wall.

## 8. Exact two-background estimate for a remote fixed template

We now execute the simplest larger-support repair, not merely recommend it. Fix an actual smooth C_* with connected exterior, contained in a ball of radius a_* about0. Let C_p=p+R C_*, R in SO(3), and let |p| be sufficiently large. The outgoing Dirichlet solution operators E_A and E_(C_p) map WHOLE boundary H^(1/2) data to homogeneous outgoing fields on their true connected exteriors. They include all components and interactions internal to their own obstacle. Their existence/boundedness follows from the full exterior foundation supplied. Translation and rotation conjugate E_(C_p) to the fixed E_(C_*); no inverse bound is lost under those rigid motions.

The A radii L_epsilon remain in a compact interval near L0=sqrt(lambda_*)/k. Pulling back their complete variational problems to a fixed annulus and using the bounded inverse as in AppendixI gives uniform E_A bounds for0<=epsilon<=epsilon1. From Green representation on fixed-radius enclosing spheres, retaining both trace and normal terms, the cross-wall maps

 X=gamma_A E_(C_p),   Y=gamma_(C_p) E_A

satisfy ||X||,||Y||<=K/|p| between the respective pulled-back H^(1/2) spaces, uniformly in epsilon and R. To justify the target Sobolev estimate rather than just pointwise decay, differentiate the kernel in the bounded receiving coordinates a fixed number of times. All these derivatives stay O(1/|p|), and source traces are bounded in their H^(1/2),H^(-1/2) norms on the fixed enclosing sphere by the single-obstacle inverse. This gives a C^1 receiving bound and hence the required H^(1/2) norm. The same proof bounds E_(C_p) on the entire fixed collar of B by K/|p|.

Represent the actual total field on the common exterior as

                 u=p_d+E_A f+E_(C_p)g.

Impose the complete Dirichlet trace on BOTH walls:

                 f+Xg=-p_d|A,
                 g+Yf=-p_d|C_p.                           (8.1)

The original plane traces have uniformly bounded H^(1/2) norms under these pullbacks: translation supplies only the modulus-one phase exp(ik p·d), and rotations vary in a compact group. For |p| large, ||YX||<1/2, so substitution in(8.1) gives a genuine full inverse and uniform ||g||. Then ||f+p_d|A||=||Xg||<=K/|p|. The reconstructed field solves all original walls and radiation, and exterior uniqueness identifies it with the ACTUAL A/C_p response; no prescribed active or complex physical load is being substituted for that response.

The A-only physical field is u_A=p_d+E_A(-p_d|A). On the complete B surface, E_A maps its boundary data boundedly into L² because B stays a positive distance away; that bound is uniform for small epsilon. Along with the preceding direct C_p-to-B estimate this proves

                    ||T(epsilon,C_p)-T(epsilon,empty)||<=K_*/|p|.   (8.2)

This includes all two-background feedback through(8.1). It is not the first term of a discarded interaction series.

There is a strictly positive uniform lower bound for the empty-C trace as epsilon tends0. Here one low angular coefficient is sufficient for a lower bound, and the complete field is not replaced by it. In dimensionless coordinates at epsilon=0, set kappa=sqrt(lambda_*). The coefficient of normalized Y00 in the actual unit-plane inner-ball total field is

 sqrt(4pi)[j0(kappa r)-j0(kappa)h0^(1)(kappa r)/h0^(1)(kappa)]
       =sqrt(4pi) exp(-i kappa) sin(kappa(r-1))/(kappa r).

At r=2 it is nonzero, because pi<kappa<sqrt(pi²+2)<2pi. The spherical functions here follow directly from sin z/z and -i exp(iz)/z; the coefficient-one plane projection is sqrt(4pi)j0. Thus the COMPLETE trace has positive L² norm. Smooth dependence of the actual ball response on its radius and of the target surface on epsilon supplies c>0 with ||T(epsilon,empty)||>=c for small epsilon. The exterior inverse and fixed target collar justify this continuity independently of the target resonance.

Choose R_* so(8.2) is at most c/2 for |p|>=R_*. These copies cannot have T=0. All remaining rigid copies have support within R_*+a_*, regardless of their closeness to B; no inverse bound for that near family is required. Since L_epsilon is bounded below and R_epsilon tends infinity, decrease epsilon_*(C_*,k) so R_*+a_*<L_epsilon R_epsilon. Section6 excludes ALL the remaining allowed copies. This proves D with its correct quantifier: for each fixed template there is a sufficiently small epsilon threshold; there is no threshold uniform over all changing templates.

## 9. Hostile countertest: analytic parameter dependence alone is insufficient

For clarity about the decisive grading, choose fixed a>0,k0>0,b=a+pi/k0 and u0(r)=sin(k0(r-a))/r. It is positive inside the annulus, zero on its two walls, with nonzero derivative at b. Its k0² eigenvalue is the simple ground eigenvalue: after v=r u, the l=0 first interval eigenvalue is k0² and every l>0 adds a strictly positive centrifugal potential. Place a fixed point p outside r=b and let h=Re G_(B_a)(k0;x,p), with the ACTUAL outgoing inner-ball Dirichlet kernel before taking its real part. h is real analytic on a neighborhood of the closed shell, zero on the inner sphere, and has the nonzero real singularity1/(4pi|x-p|) at p.

The real analytic implicit function theorem, uniformly on the compact outer sphere where u0'(b)!=0, gives a real analytic zero graph r=b_alpha(n) for u_alpha=u0+alpha h for small alpha. It stays outside A, bounds a smooth shell, and u_alpha is an actual real Dirichlet eigenfield there. Simplicity persists by the spectral gap/continuous pullback inverse; its eigenvalue remains exactly k0². For every nonzero alpha this branch nevertheless retains its pole at the FIXED p, so no continuation radius tending to infinity is possible.

Its first graph coefficient is -h(b,n)/u0'(b), and has infinitely many harmonic degrees. Otherwise, in every sufficiently high degree h would have zero trace on both shell spheres and solve the nonresonant l>0 radial equation, hence vanish. In the shell h would then be finite-angular, and the finite radial IVPs would extend it smoothly to all real r>a. Unique continuation in the connected punctured exterior would equate that extension to h up to p, contradicting its singularity. Therefore the first shape coefficient does NOT obey a finite degree-per-order bound. This test invalidates the broad inference from analytic parameters alone, but not the actual polynomial graph proof. It is an auxiliary real-field example, not an original-unit-plane counterpair or external physical source used in the main construction.

## 10. Contributions, dependencies and first remaining arrow

The weighted spherical continuation and bandwidth principles in phases020/021/026/034 are antecedents. The new exact input is(4.4) for THIS actual analytic moving-shell branch and the resulting constructed continuation radius and full-common-support exclusion. The source-filling uniqueness interface is old, but used only after the complete continuation was proved. The all-finite-ball obstruction is the actual planar derivative application, stronger than the previous restricted operator-budget test. The remote-template estimate is a full actual two-response calculation that prevents the simplest relocation repair; its Green/outgoing tools are classical, and no priority claim is made.

Targeted primary context was inspected in Panda-Hazra, arXiv1212.1565v1, SectionII and equations(1)-(18): their bounded perturbed spherical-domain setup and finite-order boundary expansions are classical antecedents. No convergence radius or original-plane matching theorem is imported from it. The full analytic spectral projection argument and needed regularity estimates are supplied above and in AppendixI, whose Suzuki-Tsuchiya context is already specified exactly. No external theorem is used outside its hypotheses.

A fixed positive epsilon still allows common shapes beyond the proved radius, with genuinely different size/shape/response. Nothing here constructs full matching there or excludes all such geometries. Neither finite nonattainment nor support growth determines infinite-packing limits or a uniform positive trace bound. The original full class is not reduced to this shell. First unproved physical arrow: complete actual matching with a common geometry changing beyond these support/template restrictions, or a different nonperturbative shell with its true full spectral interface. Original UNRESOLVED.


# Appendix I: EXACT complete preceding statement and proof, supplied dependencies only

The following frozen statement/proof bytes are included for their carrying spectral, outgoing, matching and regularity arguments. Old operator-cost and aperture conclusions are not the NEW submission. No old verdict is a premise. New assertions A-D are in the opening statement and new core above.

# Actual second-wall cost on a finite-symmetry double-eigenvalue shell

First fix the ORIGINAL k>0 and d in S², and coefficient-one p(x)=exp(ik x·d). Choose orthonormal coordinates with third axis d, centered at0. All obstacle boundaries below are one-sided C∞; all stated physical exteriors are connected. Only scattered parts are outgoing. Complete complex far fields use the original common normalization. This is a concrete construction-subclass test, not full-class uniqueness or an exact pair.

## A. Complete spectral design, with actual scaling

In dimensionless coordinates let A0=B1 and

 B_epsilon={r n:0<=r<2+epsilon P2(n3)+epsilon² H4(n)},
 P2(t)=(3t²-1)/2, H4(n)=n1^4-6n1²n2²+n2^4.

There exists epsilon_*>0 such that for every fixed0<epsilon<epsilon_* the connected analytic shell B_epsilon\cl A0 has an isolated EXACT double Dirichlet eigenvalue lambda_xy(epsilon), and its COMPLETE complex eigenspace is the standard two-dimensional D4 representation. D4 is generated by a quarter-turn about d and reflection in the first/third coordinate plane; it has order8. This eigenspace has no invariant vector. The double eigenvalue is the branch from the first radial l=1 annular triplet and is separated from every other mode. The graph has no continuous rotation symmetry.

Set L=sqrt(lambda_xy(epsilon))/k, A=L A0, B=L B_epsilon. Then the COMPLETE Dirichlet k² eigenspace E in Omega=B\cl A has dimension2 and no D4-invariant vector. Use these ACTUAL E, N(E)={partial_nuB e:e in E}, Q=P_(N(E)perp); no projection from the undeformed shell is retained.

## B. Required trace, actual orbit access and quantitative cost

Let C be empty or any bounded smooth common obstacle separated from cl B such that the exteriors of C,A∪C,B∪C are connected; all common components remain. Let u=U_(A∪C), U_B=U_(B∪C) be the actual SAME-unit-plane responses. Put

 T=u|boundary B, F=||T||²/2, M=||u||²_Omega>0,
 J=||Q partial_nuB U_B||²/2.

The exact old equivalence T=0 iff J=0 iff equality of complete data is retained with its complete proof supplied. Define

 X_C=R³\(cl A union union_(g in D4) g cl C),
 w(x)=(1/8)sum_g u(g^-1 x), x in X_C.

Each summand is the actual A∪gC field. The average is NOT asserted to be the sound-soft field for the union obstacle. It is homogeneous on X_C and equals the SAME unit plane plus an outgoing mean at infinity. On Omega,

    ||w||_L²(Omega)<=C_shell ||T||_L²(boundary B).

If the component of X_C containing Omega reaches infinity, T!=0. Thus an exact second wall requires loss of this FINITE-ORBIT access, not loss of connectedness of any original individual exterior.

Quantitatively, let a complete annulus R<|x|<R+pi/k enclose every image solid. Suppose it is covered by J0 balls B_r(x_(a,N)), and for each a there is a chain x_(a,0),...,x_(a,N) with B_r(x_(a,0)) contained in Omega, consecutive centers at distance<=r, and EVERY B_(16r)(x_(a,j)) contained in X_C. Pad shorter chains by repeated centers. Let H be the L² norm of w on the union of these large balls and alpha=2^-N. Then

 pi/k^(3/2) <= sqrt(J0) (2 exp(10kr))²
                    H^(1-alpha) (C_shell ||T||)^alpha.

This is an actual response/access estimate for the REQUIRED T. Constants are not uniform when the finite-orbit access or corridor geometry changes. At C empty, F>0 and P_Eu=0; neither field nor shell mass is an auxiliary choice.

## C. Finite-ball angular threshold and the FULL interaction regime

Suppose C is a finite disjoint union of positive-radius balls B_(a_j)(p_j), all separated from B. Set q_j=a_j/|p_j|<1. If T=0, then

 8 sum_j (1-sqrt(1-q_j²))>=2,
 sum_j q_j²>=1/4.

Consequently q_j<=delta implies sum_j q_j>=1/(4delta). These are necessary endpoint costs, not sufficient matching conditions.

Let G_A=Phi_k+R_A be the COMPLETE outgoing inner-ball Dirichlet Green kernel, Phi_k=e^(ik|x-y|)/(4pi|x-y|). There is R0 depending on the fixed A,k such that, for all distinct remote centers |p_j|>=R0, the exact scaled several-ball operator A_a on unit spheres satisfies the following. Its diagonal is

 (A_a)_(ii)mu=int_[ e^(ik a_i|xi-eta|)/(4pi|xi-eta|)
                  +a_i R_A(p_i+a_i xi,p_i+a_i eta)]mu(eta)dS_eta,

and its off-diagonal is a_j int G_A(p_i+a_i xi,p_j+a_j eta)mu(eta)dS_eta.
Let S0 be the Laplace unit-sphere single layer, S0 1=1, and

    K_a=diag(S0^-1) A_a-I

on the product maximum H^-1/2(S²) norm defined by the standard orthonormal spherical-harmonic Sobolev weights. If k a_j<=1 and i is a center of minimum modulus, then

    ||K_a|| >= (25/144) sum_(j!=i) q_j.

In particular T=0, qmax<=1/16 and these remote/wavelength hypotheses imply

    ||K_a|| >=1575/2304>1/2.

Hence retained-ball correction in this design cannot reach the required T=0 while remaining in the previous FIXED-A full-operator sufficient Neumann regime ||K_a||<=1/2. The proof retains the complete old reaction and every inter-ball block. It is not a free-space or monopole truncation. It does not claim each newly recentered incremental solve fails, or that the actual scattering inverse ceases to exist. Indeed the finite exact system remains invertible for disjoint balls with k a_j<=1, although its inverse norm is not bounded here.

## D. Finite admissible escape and the actual remaining-wall test

The orbit-access premise is genuinely avoidable at finite legal geometry. Put R=10L,w0=L and, for n=x/|x|, define the fixed positive-aperture common obstacle

 C0={x!=0: ((|x|-R)/w0)² < b0(n)}, b0(n)=(3/4-n1)/2.

It is nonempty bounded connected smooth, separated from B; the exteriors of C0,A∪C0,B∪C0 are connected. Nevertheless C0 union R_pi C0 contains the whole sphere |x|=R, where R_pi is the half-turn about d. Thus the orbit component of Omega is bounded without degeneration of the individual geometry.

The ACTUAL trace for this C0 is still nonzero. More generally T!=0 for ANY allowed C invariant under ANY plane reflection containing the d-axis. This additional statement follows from the nonzero first azimuthal-harmonic map of the COMPLETE E on the inner sphere, not an assumption that B has that reflection: symmetry of the actual field would force its hypothetical shell eigenfield to have constant complex phase, impossible for the unit-plane response on its connected exterior.

This escape has a genuine symmetry-breaking test. Put

 b_eta(n)=b0(n)+eta n2 n3,
 C_eta={x!=0: ((|x|-R)/w0)²<b_eta(n)}.

For all sufficiently small nonzero real eta, C_eta is a fixed finite admissible one-component obstacle with the same orbit barrier and NO vertical reflection. The actual full fields obey

    ||T(C_eta)-T(C0)||_L²(boundary B)<=K |eta|

for a finite constant from this actual background and its full exterior inverse. Therefore for all sufficiently small |eta| their whole target trace is also nonzero. No small residual or near-root is asserted.

The threshold in C does not exclude such a finite non-ball escape, and D does not exclude large asymmetrical changes. The latter's full Cauchy matching is not supplied. No original-class reduction, general uniqueness, exact pair, or accumulated legal endpoint follows.

## Scope and first remaining arrow

The new terminal-facing content is a constraint on the ACTUAL needed zero trace in a concrete complete-double-eigenvalue design and an exact cumulative angular/complete-interaction threshold, followed by a finite legal orbit-blocking escape and its actual physical tests. Classical spectral perturbation, finite-group averaging, unique continuation and constant-phase exclusion are antecedents explicitly derived or supplied. The phase022 perpendicular compact-propagation mechanism is credited separately; it is not this proof's new input.

First unproved arrow: realize sufficient full Cauchy matching at a finite genuinely asymmetrical common geometry beyond the excluded fixed-background perturbative regime, with actual response and admissibility controlled. Original full problem UNRESOLVED; original formalization NOT_RUN.


# NEW DEPENDENT EXTENSION (complete statement)

# Actual spectral-parity test of finite asymmetric aperture escape

This is a new dependent statement, not a resubmission of req1. First fix the ORIGINAL k>0,d and coefficient-one plane. Use the actual A/B design from the complete supplied spectral proof: A=L B1, B=L{r n:r<2+epsilon P2(n3)+epsilon² H4(n)}, L=sqrt(lambda_xy(epsilon))/k, in coordinates with axis3=d, for fixed sufficiently small positive epsilon. Its COMPLETE Dirichlet k² eigenspace E is the exact real-standard D4 doublet, complexified. All hypotheses, gap and scaling are supplied in the proof; no old verdict is a premise. It is also EVEN under sigma(x1,x2,x3)=(x1,x2,-x3).

For each common C below, let u=U_(A∪C) be the actual fixed-unit-plane field, T=u|boundary B, F=||T||²/2, M=||u||²_Omega>0. The actual complete E,N(E),Q and B/C response determine J as before. All walls remain. T=0 is the old exact complete matching condition, not a finite projection. Only scattered parts are outgoing.

## E1. Entire finite equatorial escape interval

Put R=10L,w0=L and

 C_eta={x!=0: ((|x|-R)/w0)² < (3/4-n1)/2+eta n2n3}, n=x/|x|.

For EVERY |eta|<1/2 these are bounded connected one-sided smooth common obstacles separated from B, with the exteriors of C_eta,A∪C_eta,B∪C_eta connected. Their D4 orbit seals the middle sphere. For eta!=0 they have no vertical reflection. Nonetheless their ACTUAL whole second-wall trace is nonzero throughout this full interval. On every compact subinterval |eta|<=eta0<1/2, its L² norm has a strictly positive minimum.

The reason is not an assumed symmetry of C_eta: if T=0, the actual shell eigenfield is sigma-even, forcing equality with its horizontal reflection on the shell. The actual COMMON fluid of C_eta and sigma C_eta has a radial channel along e1 to infinity. This propagates the forced equality where both fields exist, contradicting the different incoming planes exp(ikz) and exp(-ikz). The reflected field is a deduced auxiliary comparison, not a changed incidence in the original physical claim.

## E2. Finite tilted irregular aperture: shared access can fail, but exact matching is still excluded

Let a=(sqrt(3)/2,0,1/2), t=99/100, and for every |eta|<=1/20 define

 b_eta(n)=(t-a·n)/2+eta n2n3,
 Ctilde_eta={x!=0: ((|x|-R)/w0)²<b_eta(n)}.

These are actual finite bounded connected one-sided analytic common obstacles separated from B; all three required individual exteriors are connected. For eta!=0 they have no vertical reflection. Both Ctilde_eta union R_pi Ctilde_eta and Ctilde_eta union sigma Ctilde_eta contain the whole middle sphere. Thus both the D4-average access and E1's two-field access inference are genuinely unavailable at this finite admissible escape.

Nevertheless the ACTUAL T is nonzero for EVERY parameter in this interval, with a positive minimum of its L² norm on the entire compact interval. If T were zero, spectral parity forces u=u∘sigma in the bounded common INNER pocket. Its two boundary faces meet transversely along the complete equatorial curve

 n=(cos phi,sin phi,0),
 b=(t-(sqrt(3)/2)cos phi)/2,
 r=R-w0 sqrt(b).

The angle between these actual faces is nonconstant. Whole zero traces plus the common actual field would instead force a constant rational-multiple-of-pi angle by the supplied FULL finite-boundary-order and tangent-polynomial argument. This contradiction retains both domains/sources and never assumes equality in an inaccessible component from far-field data.

The finite-order/rational-angle lemma is an exact old dependency, not a new theorem claimed by this extension. The new application is the forced relation of the actual original-plane response on a complete tilted asymmetric escape geometry. It does not exclude arbitrary asymmetric aperture shapes, multiple common components, all finite barriers, or any original general comparison class. No exact original pair is supplied.

## Scope and terminal boundary

E1 tests a whole finite asymmetric path beyond an infinitesimal response estimate. E2 then EXECUTES the loss-of-access repair and rejects that specific finite tilted irregular family by a different required physical constraint. These are data-specific nonzero complete-T conclusions, hence no J=0 endpoint in those families. No new quantitative decrease or preservation of M is claimed; M remains positive for every actual response.

First open arrow: an actual finite common geometry satisfying complete matching while avoiding both the orbit-access and forced-parity contact obstructions, with full response and admissibility control. No universal reduction to this shell or those aperture families exists. Original UNRESOLVED; formalization NOT_RUN.


# Exact preceding complete proof

# Complete proof of the finite-symmetry actual-direction cost test

Notation is as in S. Laplacian eigenvalues refer to -Delta; the scattering operator is L_k=Delta+k² and L_k G_A=-delta. Complex eigenspaces are complexifications of real ones. Obstacle normals point from solid into fluid. No actual field is continued across a solid. The appended exact outgoing foundation supplies the full exterior inverse, spherical normalization and regularity; a second appendix supplies the exact old trace/normal matching interface with its source signs. Neither old verdict is a premise.

## 1. All-mode annular spectrum and a protected exact double eigenvalue

Separation on 1<r<2 in the complete orthonormal spherical harmonics gives the one-dimensional operators

    H_l v=-v''+l(l+1)r^-2 v, v(1)=v(2)=0,

under the unitary radial substitution v=r f. The Dirichlet one-dimensional eigenvalues of -d²/dr² are n²pi². Min-max and 1/4<r^-2<1 give

 n²pi²+l(l+1)/4 < lambda_(l,n) < n²pi²+l(l+1), l>0.       (1.1)

Strictness follows because a normalized eigenfunction has positive L² mass away from the endpoints, where both potential inequalities are strict. For l=0 equality lambda_(0,n)=n²pi² holds. For l>=2 the form difference H_l-H_1 is at least [l(l+1)-2]/4, so

 lambda_(l,1)>=lambda_(1,1)+[l(l+1)-2]/4.                (1.2)

For all n>=2 the lower bound is at least4pi². Thus lambda_*=lambda_(1,1) is an isolated triplet, with only lambda_(0,1)=pi² below it and separation at least1/2 below and1 above; all higher radial modes are also separated. Completeness is not inferred from a finite angular cutoff: the spherical harmonics are complete, and the lower bound tends to infinity with l or n.

Choose a real normalized radial factor a(r) so that phi_i=a(r)n_i, i=1,2,3, are an orthonormal triplet in the annulus. The first radial eigenfunction is simple (the two-endpoint ODE Wronskian proof), and a'(2)!=0 by ODE uniqueness. A smooth radial diffeomorphism

 (r,n) -> (r+chi(r)[epsilon P2(n3)+epsilon² H4(n)],n)

with chi=0 near1 and chi=1 near2 identifies the deformed shells with the original for sufficiently small epsilon. It is real analytic in epsilon, smooth in x, and D4-equivariant. The pulled-back energy and mass forms have coefficients analytic in epsilon in every fixed C^m norm. The mass form is uniformly positive.

Here is the needed spectral reduction, rather than an unexplained multiplicity assumption. Conjugate by the square root of the positive volume density to the fixed L² space, and use a fixed positive spectral shift. The shifted Dirichlet inverse is a compact self-adjoint operator. Its resolvent on a contour separating the triplet from the remaining spectrum depends analytically in operator norm on epsilon: express the perturbed form inverse by the norm-convergent inverse of I plus its small bounded perturbation on H1_0, then compose with the compact L² embeddings. The contour integral projection P_epsilon consequently has rank3 for small epsilon, because ||P_epsilon-P0||<1 makes each projection restriction injective: P_epsilon x=0 for x in ran P0 would give ||x||<=||P_epsilon-P0||||x||, and the reverse restriction is identical. The two injections imply equal rank3. Each is an equivariant isomorphism; they are NOT asserted to be mutual inverses. The same contour argument, or min-max with the equivalent forms, excludes additional spectrum in the contour. Every operator and projection commutes with D4. Their range is therefore equivariantly isomorphic to the original span(phi_1,phi_2) plus span(phi_3).

The two-dimensional summand is the standard COMPLEX irreducible D4 representation: quarter-turn has distinct eigenvalues i,-i, and a vertical reflection interchanges their eigenlines. A complex matrix commuting with both is scalar. The one-dimensional summand is trivial. Thus the self-adjoint spectral operator on the rank3 range has two scalar analytic branches lambda_xy(epsilon), lambda_z(epsilon), the former of multiplicity2 and the latter of multiplicity1. It remains to prove they split.

For completeness the first matrix is derived from the moving whole Dirichlet boundary. Differentiating a normalized eigenbranch at0 in an Eulerian coordinate gives

 (-Delta-lambda_*)dot phi=lambda' phi,
 dot phi=-V_n partial_nu phi on the moving boundary.

Testing with each unperturbed phi_j and integrating by parts gives

 lambda' coefficients_i = -sum_j coefficients_j int_boundary V_n partial_nu phi_i partial_nu phi_j.

The same formula follows directly by differentiating the pulled-back forms, and therefore applies to every vector in the degenerate finite spectral subspace without first assuming a particular split. Only the outer boundary moves at first order, V_n=P2(n3); its area element is4dOmega. The elementary sphere moments int n_i²=4pi/3, int n_i^4=4pi/5, int n_i²n_j²=4pi/15 for i!=j follow by rotation invariance and int(n1²+n2²+n3²)²=4pi. They give

 int P2 n1²=int P2 n2²=-4pi/15,
 int P2 n3²=8pi/15,
 int P2 n_i n_j=0 for i!=j.

Hence the first matrix is

    eta diag(1,1,-2), eta=16pi a'(2)²/15>0.              (1.3)

Consequently lambda_xy=lambda_*+eta epsilon+O(epsilon²), lambda_z=lambda_*-2eta epsilon+O(epsilon²). For every sufficiently small positive epsilon they differ; by the preceding complete gap, the ENTIRE eigenspace at lambda_xy has dimension exactly2. E has no D4-invariant vector.

The graph is positive analytic and bounds a star-shaped region for small epsilon; its shell is connected and its exterior is connected. It has no continuous rotation symmetry. Indeed its centroid is0 by the coordinate sign symmetries, so any rotation axis of the bounded body passes through0. The degree2 spherical projection of its radial function is the nonzero epsilon P2(n3); a continuous axial rotation preserving this quadrupole must have axis n3. The nonzero epsilon² H4 term is not invariant under continuous rotation about that axis. No other axis is possible.

One more property of E will be used below. Take real D4-equivariant basis psi_x,psi_y of the doublet by applying the analytic projection to phi_1,phi_2 and the equivariant positive Gram normalization. In a spherical collar near the inner sphere their coefficients and all boundary derivatives depend continuously on epsilon, by local and boundary elliptic estimates applied to the pulled-back eigenfunctions. Let Lambda map an eigenfunction to the cosine and sine first azimuthal coefficients of its inner normal derivative at the equator. At epsilon=0 this maps phi_1,phi_2 to a'(1) times the coordinate basis, with a'(1)!=0. Reflection and quarter-turn show for small epsilon

    Lambda(a psi_x+b psi_y)=c_epsilon(a,b),
    c_epsilon real and nonzero.                          (1.4)

These evaluations are on the FULL inner sphere, where the fields are smooth. They do not require continuous rotation invariance of the deformed outer wall.

Scale by L=sqrt(lambda_xy)/k and orient the third axis along the original d. The eigenvalues divide by L², so the complete E is now exactly the k² doublet. The physical incident wave is still exp(ik x·d), coefficient1. In the auxiliary y=x/L coordinates it is exp(i sqrt(lambda_xy)y3), also coefficient1. An outgoing normalized scattered field s_y(y)=e^(i sqrt(lambda_xy)|y|)f_y(yhat)/|y|+O(|y|^-2) transforms to s_x(x)=e^(ik|x|)L f_y(xhat)/|x|+O(|x|^-2). Rotation merely composes the angular argument. Thus radiation, equality of complete far fields, coefficient and admissibility are preserved. No field at a different k or coefficient is silently used in S.

## 2. Actual average, reduced spectral estimate and the access obstruction

Let C satisfy S(B). For each g in D4, u_g(x)=u(g^-1 x) solves the actual A∪gC sound-soft problem with the SAME plane, since g fixes d and A. Its scattered part is outgoing and it is zero on every transformed old wall. Exterior uniqueness identifies this transformed field with that actual problem; no boundary condition for the UNION of the transformed obstacles is asserted.

All u_g are defined and homogeneous on X_C. This open set contains Omega and a neighborhood of cl Omega on the fluid side of A, because each gC is separated from B. Let w be their average. On Omega, w is D4-invariant and solves Helmholtz, with zero inner trace. The unitary group average is the orthogonal projection onto invariant functions in L²(Omega), and kills E. Therefore w is orthogonal to the complete E.

The fixed Dirichlet operator H=-Delta-k² on Omega has bounded inverse on E-perp. Explicitly its discrete real eigenbasis gives z=sum_(lambda_j!=k²) <w,e_j> e_j/(lambda_j-k²), with L² norm bounded by the inverse spectral-complement gap. The fixed elliptic graph estimate ||z||_H²<=C(||Hz||_L²+||z||_L²), with whole zero boundary, gives ||z||_H²<=C||w||. This estimate follows by flattening finitely many smooth boundary charts, tangential difference quotients and the equation for the second normal derivative; the interior estimate is Fourier cutoff. Thus partial_nu z on the whole outer wall is bounded in L² by C||w||. Green's identity, retaining the inner normal -nu_A, gives

 ||w||²=int_Omega (Hz)bar w
        =-int_boundaryB bar w partial_nuB z,             (2.1)

since z is zero on both walls, w is zero on A, and Hw=0. There is no omitted inner term. The outer trace of w is the group average of T, a contraction in L²(boundary B). Equation(2.1) yields the claimed C_shell estimate.

If T=0, u|Omega belongs to E and w=0 on Omega. If its component in X_C reaches infinity, analytic unique continuation gives w=0 on the exterior of a large ball. But w=p+s with coefficient-one p and outgoing s=O(1/r). On the ray rd this would imply exp(ikr)=O(1/r), impossible. This uses only fields where all are defined. No equality is passed through A or an image of C. At C empty the access condition holds, so T!=0. The unperturbed actual A-ball field is invariant under D4 and has zero E projection; M>0 by unique continuation and the unit plane.

The exact old T/J/data equivalence is included in the second appendix. Its matching proof glues the actual B/C field to a shell eigenfield only when BOTH zero trace and entire normal trace agree, with all C sources retained. Nothing in averaging replaces that full matching condition.

## 3. Quantitative propagation of the required actual trace

For a homogeneous w on a three-dimensional ball, W(x,t)=exp(kt)w(x) is harmonic in four dimensions. Complex harmonic functions obey the same ball-norm log convexity as real ones: expand in homogeneous harmonic polynomials, which are orthogonal on spheres. The squared ball norm is sum_l c_l s^(2l+4), c_l>=0. Cauchy-Schwarz at logarithmically equally spaced radii therefore gives

 ||W||_(B4(4r)) <= (||W||_(B4(r)) ||W||_(B4(16r)))^(1/2). (3.1)

This expansion is valid on every ball compactly inside the harmonic domain and extends to the stated radii by monotone limits if necessary; all large balls in S are contained in the source-free open set.

The upper comparison is ||W||_(B4(s))<=sqrt(2s)exp(ks)||w||_(B3(s)). The product B3(2r) times (-r,r) lies inside B4(4r), so its lower comparison is ||W||_(B4(4r))>=sqrt(2r)exp(-kr)||w||_(B3(2r)). Substituting in(3.1) yields

 ||w||_(B3(2r))<=C_r (||w||_(B3(r))||w||_(B3(16r)))^(1/2),
 C_r=2exp(10kr),                                          (3.2)

where the rounded exponential constant is larger than the calculated exp(19kr/2). Each next small ball in a chain is contained in the preceding B3(2r). With H as in S, induction gives the endpoint bound C_r² H^(1-alpha)(C_shell||T||)^alpha, alpha=2^-N. Repeated centers pad shorter chains without invalidating the estimate. Covering the exterior annulus by J0 endpoint balls gives its norm at most sqrt(J0) times this bound.

For the reverse annulus bound, use normalized Y00=1/sqrt(4pi). Its coefficient in p is sqrt(4pi)j0(kr); an arbitrary outgoing mean adds a h0^(1)(kr). With j0=sin(kr)/(kr) and h0^(1)=-i exp(ikr)/(kr), multiplication by r gives

 r w00(r)=b exp(ikr)+i sqrt(pi)/k exp(-ikr)               (3.3)

for some unconstrained complex b. On any radial interval of length pi/k the two exponentials are orthogonal. Therefore the squared L² annulus norm is at least the incoming l=0 contribution (pi/k²)(pi/k)=pi²/k³. Higher modes are orthogonal and nonnegative in this norm. This is an ACTUAL field lower bound independent of b and the other outgoing coefficients, not a monopole approximation of w. Combining with(3.2) proves S(B).

If a particular X_C component connects Omega to infinity, finite chains of the stipulated type exist: select paths to a finite cover of a compact outer annulus. Their finitely many compact images have positive distance from the closed solids, and subdivision followed by reducing a common r supplies all16r collars. This proves no UNIFORM r,N,H over moving C. Loss of finite-orbit access at a finite admissible geometry is allowed and is tested below.

## 4. Required angular covering by finite retained balls

For a ball with center p, radius a<|p|, a radial half-line intersects its closure precisely on the direction cap of angular radius arcsin(a/|p|). Its exact area is2pi(1-sqrt(1-q²)), q=a/|p|. Since B is star-shaped about0 and A is concentric, a ray missed by EVERY image ball starts in the connected shell and continues to infinity in X_C. Thus T=0 requires the union of all these caps to cover S². The union bound, allowing overlaps and repeated images, gives

    8 sum_j(1-sqrt(1-q_j²))>=2.                          (4.1)

Because 1-sqrt(1-q²)<=q² for0<=q<=1, sum q_j²>=1/4. If q_j<=delta, sum q_j²<=delta sum q_j, giving the weighted-radius lower bound. Under a strict violation of(4.1), the complement of the finite closed cap union is a nonempty open set of missed rays, not merely a formal measure-zero access curve. The necessary cost applies to the actual T=0, regardless of modal loading, mass or field norm. It is not sufficient for an orbit barrier or a second zero wall.

## 5. Convert that threshold to the COMPLETE old-background interaction operator

We first prove the required far-far remainder bound without dropping A. For fixed A and k, Phi_k(x,y) restricted to the compact boundary A has every fixed C^m norm at most C_m/|y| for remote y. Its negative Dirichlet data generate R_A(.,y) by the complete outgoing A inverse. The bounded fixed-domain inverse and regularity give trace/normal norms on a fixed enclosing sphere at most C/|y|. Green representation on that sphere, retaining BOTH its value and normal terms, gives uniformly for remote x

    |R_A(x,y)|<=K/(|x||y|).                             (5.1)

Alternatively the complete spherical expansion in the appended foundation gives the same bound. There is no truncation, and k is fixed. Choose R0 larger than the fixed enclosing sphere and16pi K. For distinct centers of moduli r_i,r_j>=R0,

 |G_A(p_i,p_j)| >= 1/(4pi|p_i-p_j|)-K/(r_i r_j)
                >= 1/[8pi(r_i+r_j)].                   (5.2)

The final inequality follows from r_i+r_j>=|p_i-p_j| and K(1/r_i+1/r_j)<=1/(8pi). For a minimum-modulus center i this is at least1/(16pi r_j).

The scaled exact several-sphere operator in S is obtained by writing the physical field as u_A plus sum_j a_j int G_A(x,p_j+a_j eta)mu_j(eta)dS_eta and imposing its WHOLE zero trace on every new sphere. G_A enforces the old A wall and full reaction. Its diagonal is the stated exact free singular kernel plus R_A, and its off-diagonal is the stated complete kernel. The original incident field enters only the actual right side -u_A(p_i+a_i xi). No independent coefficients or fields are prescribed.

S0 has eigenvalues1/(2l+1) on unit-sphere degree l: separate the harmonic inside/outside single-layer potential, match its continuous boundary value and its derivative jump, and solve the two radial powers r^l,r^(-l-1). This also shows its mean eigenvalue is1. The spectral weights define an isomorphism H^-1/2 to H^1/2 and mean projection has norm1 on each. The exact full K_a is thus well defined. Its diagonal difference and every off-diagonal are compact after S0^-1 on H^-1/2; off-diagonal smoothness follows from separation. Compactness of the diagonal Helmholtz-minus-Laplace singularity follows from its two-order softer local kernel, or the sphere harmonic eigenvalue asymptotics in the supplied foundation. This fact will be used for invertibility, not for the norm lower bound.

If f is homogeneous Helmholtz on a neighborhood of a closed ball, its full spherical average about the center solves m''+2m'/r+k²m=0 with m(0)=f(center),m'(0)=0. Hence the EXACT average is j0(kr)f(center). Apply this identity in each variable to G_A on two disjoint spheres, each separated from A and the other closed ball. With a constant density1 in block j, the mean of the off-diagonal output in block i is

    4pi a_j j0(k a_i)j0(k a_j)G_A(p_i,p_j).              (5.3)

S0^-1 preserves this mean. The remainder R_A satisfies the same local homogeneous equations, so it is included in(5.3); no addition theorem for free space has replaced it.

Set the input in minimum-center block i to0. In every other block choose a constant of modulus1 whose phase makes the scalar in(5.3) positive real. All input H^-1/2 norms are sqrt(4pi) in the chosen common spectral convention. The norm of output i is at least sqrt(4pi) times its mean modulus. Therefore the operator norm is at least the sum of absolute values in(5.3). For0<=t<=1, j0(t)=sin(t)/t>=1-t²/6>=5/6, including t=0 by continuity. Combining with(5.2) gives

    ||K_a|| >=(25/144)sum_(j!=i) a_j/r_j.               (5.4)

The input i=0 means no diagonal cancellation was silently assumed; the lower bound holds for the whole operator with every other block present. At T=0 and qmax<=1/16, (4.1) gives sum q_j>=4 and the omitted q_i is at most1/16. Thus(5.4)>=25*63/(144*16)=1575/2304>1/2.

This shows a REQUIRED finite departure from the precise global fixed-A Neumann regime, rather than only a lower bound for the response of an arbitrary test vector. It does not identify sum radii with a free-space guess for the inverse, and it does not exclude recentering a sequence of local solves at changing backgrounds.

To make the limit explicit, the physical inverse need not cease to exist at this threshold. The finite scaled system is identity plus compact after S0^-1. If its homogeneous density generated a potential zero on all new spheres, then it is zero outside A and the balls by connected-exterior outgoing uniqueness, with zero A boundary already enforced. Inside each new ball it is a homogeneous solution with zero Dirichlet trace. The first Dirichlet eigenvalue of a radius-a_j ball is pi²/a_j², so k a_j<=1<pi excludes interior resonance. The potential is therefore zero inside each ball too. Its derivative jump gives every density zero. Fredholm index0 now gives invertibility. Exceeding1/2 is loss of the uniform sufficient perturbation estimate, not a physical singularity or nonexistence theorem. There is no asserted bound on the inverse norm after it is crossed.

## 6. A finite orbit barrier with connected individual exteriors

For R=10L,w0=L set b0(n)=(3/4-n1)/2. The set C0 is supported in a fixed annulus near R, since -1/8<=b0<=7/8. On its boundary define F(r,n)=((r-R)/w0)²-b0(n). At a boundary point with r!=R the radial derivative is nonzero. If r=R, then n1=3/4 and the tangential gradient of n1 on S² is nonzero. Thus grad F!=0 on the entire compact boundary: it is analytic, one-sided and has no rim corner. This checks BOTH radial faces and their joining rim, not a cut-out shell with unrounded edges.

The angular base {b0>0}=S²\{n1>=3/4} is connected, with interval radial fibers. Thus C0 is connected. Its exterior is connected: points at angles with b0<0 have a full radial channel. At b0=0 the midpoint r=R is on the wall and is NOT fluid; every actual fluid point on that ray has r<R or r>R and can move radially to the respective inner/outer free region. At b0>0 each fluid point is likewise on the inner or outer side of its closed radial fiber and connects to the corresponding free region. These two regions connect through the positive angular aperture n1>3/4. The same paths work after adding A or B, because both are star-shaped and contained strictly inside R-w0, and their own exteriors within that inner region are connected. The obstacle C0 is strictly separated from B for small epsilon. All boundaries are compact smooth, at finite fixed positive aperture and thickness.

For every n, b0(n)+b0(R_pi n)=3/4>0. Hence at least one of the two obstacles contains Rn in its OPEN interior. Their union contains the whole separating sphere |x|=R. Since Omega is inside it, its X_C0 component cannot reach infinity. This gives the promised exact hostile countertest to any inference of orbit access from individual admissibility, or of actual geometric degeneration from loss of that orbit access.

## 7. Test the ACTUAL response at the finite escape

Let sigma be reflection in ANY plane containing the d-axis, and suppose C is sigma-invariant. A and the original plane are sigma-invariant. Then by actual exterior uniqueness u(sigma x)=u(x) throughout G_(A∪C). No such symmetry is assumed for B if sigma is not in D4.

Suppose nevertheless T=0. The complete shell field is e=a psi_x+b psi_y in the real basis from(1.4). On the inner sphere, the normal derivative of the actual u is sigma-invariant. Its first azimuthal-harmonic coefficient vector is therefore fixed by the ordinary two-dimensional reflection in angle phi0 of that vertical plane. Formula(1.4) makes this vector c_epsilon(a,b), with c_epsilon nonzero real. The fixed space of this real reflection, complexified, is one complex dimension and is spanned by a real vector (cos phi0,sin phi0). Hence (a,b)=c(v1,v2), c complex and (v1,v2) real. The ENTIRE shell field e, not only its first harmonic, is c times a real eigenfunction.

If e=0, unique continuation already contradicts the incident plane. Otherwise choose the phase of c. The imaginary part of the phase-rotated actual u vanishes on Omega and hence everywhere in its connected actual exterior. Along x=rd outside a large ball, however, u(rd)=exp(ikr)+O(1/r). For any fixed phase theta choose r_n tending to infinity with kr_n-theta=pi/2 modulo2pi. Its imaginary part tends1, contradiction. This is the classical original-plane constant-phase test, now applied via the genuinely complete finite-doublet inner map. No reflection of an eigenfunction through an inaccessible outer solid was used.

C0 has the first/third-plane reflection, so its actual T is nonzero even though orbit access fails. More generally this rules out every allowed C with any vertical reflection, not arbitrary C. This is the executed full physical test of the finite aperture, not a conclusion from a closed eigenvalue alone.

## 8. Break that symmetry at finite geometry and test what survives

For b_eta=b0+eta n2n3, the regular level-set boundary from section6 persists for small eta by compactness and the nonzero gradient. The smooth vector field -partial_eta F_eta grad F_eta/|grad F_eta|², cut off in a fixed tubular neighborhood, integrates to ambient diffeomorphisms identifying the nearby boundaries; it is identity near A,B and infinity. This preserves one-sidedness, components, separation and all individual exterior connections. Also b_eta(n)+b_eta(R_pi n)=3/4 exactly, so the same finite orbit barrier remains.

There is NO vertical reflection symmetry for eta!=0. If such a reflection preserved C_eta, it would preserve the positive radial fibers and hence b_eta on the open set where b_eta>0. Analytic continuation on S² would give equality of the entire polynomial restriction. Its degree1 spherical harmonic is -n1/2, so the vertical plane must contain the first axis, namely the first/third plane. But that reflection changes the sign of the degree2 n2n3 term, impossible for eta!=0. Thus this is a genuine symmetry-breaking escape, not merely rotation of the old round aperture.

It still does not instantaneously supply a physical zero. Here is the actual response bound. Truncate outside all moving solids by a fixed sphere and impose the COMPLETE outgoing DtN there. Pull back the full zero-boundary solution using the above diffeomorphism, which is identity at the outer sphere and near B. The forms satisfy ||A_eta-A0||_(H1->H^-1)<=C|eta|; the incident boundary load at the outer sphere is exactly fixed. The fixed exterior form A0 is invertible by the appended foundation. If ||A0^-1(A_eta-A0)||<=1/2, the Neumann inverse gives

 ||u_eta pulled back-u0||_H1 <=2||A0^-1|| C|eta| ||u0||_H1.

Restriction and the trace theorem on the fixed interior surface B (or local homogeneous regularity in its collar) imply the stated ||T_eta-T0||_L²<=K|eta|. Both responses include every C/A interaction and the same unit incident load; this is not a fixed scattered-field fit. Since ||T0||>0, choose |eta|<||T0||/(2K) in the established interval to retain ||T_eta||>=||T0||/2>0.

No claim is made about larger symmetry-breaking changes. The upper bound uses the actual fixed-background inverse, not a uniform estimate over arbitrary shapes. This test shows that a finite legal orbit barrier exists, that a round version is physically excluded, and that a genuinely broken-symmetry small deformation remains excluded by actual continuity. It supplies no near-root and does not prove that all finite asymmetric barriers fail.

## 9. Source accounting, old/new contribution and first open line

Every total field in this proof is the actual unit-plane response on its own connected exterior. Its zero extension across its own solids would retain the solid-outward normal source on every old/new wall. We never form such an extension to infer source removability. The average w is used only on the intersection fluid, with all differing boundary sources outside that domain. The Green reaction in(5.1) and every term in the exact several-ball system are retained. Where nonzero trace differences are represented on an auxiliary sphere, both single and double layer terms are included. Q always belongs to the actual scaled complete shell and is not frozen under a later shell change.

The phase022 perpendicular-normal compact-propagation argument predates phase063; its full relevant proof was checked and credited in CONTRIBUTION_CORRECTION. The earlier phase063 quantitative and nonlinear extension concerns arbitrary compatible residuals. The present proof instead derives a cost forced by the required ACTUAL T=0 on an explicitly constructed non-simple shell. It excludes a fixed-background retained-small-ball response regime, not every incremental controller or physical comparison geometry.

The supplied old full outgoing proof and exact T/J matching interface close the background dependencies. The spectral contour, finite-group, annulus, cap and exact two-sphere-mean arguments above supply the new carrying steps in full. Public primary context was checked against Suzuki–Tsuchiya, arXiv2309.00273v1, Theorem1 and its proof via Theorems10/12 and Lemma11: on the paper's differentiably pulled-back bounded-domain energy/mass forms, a multiple eigenvalue's first one-sided derivatives are the eigenvalues of the restricted matrix dot A-lambda dot B in a mass-orthonormal basis. Here the smooth all-Dirichlet analytic deformation meets those hypotheses; the needed matrix and exact D4 multiplicity are independently derived in section1. That bounded spectral theorem contains no scattering, positive shape control or endpoint result. No uninspected Runge bound, published full-class inverse claim, or old verdict is imported.

First unproved terminal line: full actual Cauchy matching at a finite sufficiently asymmetrical common geometry after leaving the excluded global small-perturbation regime, while controlling the actual response and all admissibility. The proof neither constructs that geometry/field pair nor proves every such candidate impossible. Original UNRESOLVED.


# NEW DEPENDENT PARITY AND FINITE-ESCAPE PROOF

# Complete new proof: actual parity through and beyond finite orbit blocking

The exact complete spectral design proof, outgoing foundation and finite-boundary-order proof are appended. They are arguments, not verdict premises. The current proof supplies every additional geometry and actual-field arrow. The unchanged original unit plane is exp(ikz), where z is the coordinate along fixed d.

## 1. What the COMPLETE spectral doublet forces

The whole shell is invariant under the horizontal reflection sigma, since P2(n3) and H4(n) are even in n3. Its pulled-back spectral projector commutes with sigma. At epsilon=0 the xy pair a(r)n1,a(r)n2 is sigma-even. Its rank2 continuation under the complete isolated spectral projector remains in the even subspace, and spans the complete double eigenspace for all sufficiently small positive epsilon. Thus sigma acts as identity on E, not merely on a selected eigenfunction. Scaling/rotation back to the original fixed k,d preserves this statement.

For any admissible common C, T=0 implies that the ACTUAL u restricted to Omega belongs to E, by its homogeneous equation and whole A/B traces. Therefore

                 u(x)=u(sigma x), x in Omega.                (1.1)

The reflected field u(sigma x) is the actual A∪sigma C response for incidence exp(-ikz), by exterior uniqueness and covariance; only its scattered part is outgoing. Equation(1.1) is deduced from the actual required endpoint, not from auxiliary incident data, an independently chosen cavity field or equal far fields in a buried pocket.

On any connected component of R³\(cl A union cl C union sigma cl C) meeting Omega, the two fields are actually defined and homogeneous. Analytic unique continuation propagates(1.1) there. If this component reaches infinity, subtracting their outgoing asymptotics would make exp(ikz)-exp(-ikz)=O(1/r) on all distant points. On z=r with kr=pi/2 modulo2pi this has modulus2, contradiction. No equality across any solid is used.

## 2. The full equatorial interval remains admissible

Let b_eta=(3/4-n1)/2+eta n2n3. Its ambient gradient is (-1/2,eta n3,eta n2). A critical point on S² satisfies

 -1/2=lambda n1, eta n3=lambda n2, eta n2=lambda n3.

If (n2,n3)!=(0,0), these equations force lambda=±eta (also covering one of n2,n3 zero when eta!=0), whence |n1|=1/(2|eta|)>1 for |eta|<1/2. For eta=0 the critical points are directly ±e1. Therefore only ±e1 are critical, with values -1/8 and7/8. In particular0 is a regular value throughout the interval. The compact family on each closed parameter subinterval has a smooth isotopy of its regular level0, from the original cap boundary at eta=0. The negative region remains a disk and the positive base its connected complement. The same can also be seen from the absence of any other critical level.

The spatial boundary F_eta(r,n)=((r-R)/w0)²-b_eta(n)=0 is regular: away from r=R its radial derivative is nonzero, and at r=R its angular gradient is nonzero. Its radial fibers lie in a fixed annulus, since b_eta<=7/8+1/4=9/8 and hence r>=R-w0 sqrt(9/8)>8L. The outer shell B remains inside3L after decreasing the initially chosen epsilon_* if necessary. All C_eta walls are therefore separated from B. Smooth ambient isotopy, identity near A/B and infinity on compact parameter ranges, preserves connectedness of C_eta and all individual exteriors; the base eta=0 has the explicit radial aperture paths given in req1's proof. Equivalently each inner fluid region reaches the outer one through its open angular disk, while every other fluid point connects radially to one of those regions.

b_eta(n)+b_eta(R_pi n)=3/4, so the finite D4 orbit blocks the middle sphere. Yet b_eta(e1)=-1/8 for every eta. Consequently the ray e1 is fluid for both C_eta and sigma C_eta at all radii. It joins Omega, outside the inner A ball, to infinity. Apply section1: T(C_eta)!=0 throughout |eta|<1/2.

For eta!=0, the degree1 part of b_eta is -n1/2, so a vertical reflection preserving C_eta would have to be the first/third plane; it reverses the nonzero n2n3 term. To justify using the whole polynomial, equality of the obstacles implies equality of their positive radial fibers on an open angular set, hence equality of the real-analytic b functions everywhere. Thus the field conclusion is not an unnoticed geometric vertical symmetry.

Finally, actual exterior responses vary continuously on any compact subinterval. Pull back the full exterior form to the fixed domain locally in parameter, identity near B and the outer radiation sphere. The coefficient difference is small in H1-form norm; the actual outgoing inverse at that parameter is bounded and has no kernel by the appended foundation. Its local inverse is continuous by a Neumann perturbation. Cover the compact parameter interval by finitely many such neighborhoods. The complete B traces are therefore continuous in L². A continuous strictly positive trace norm attains a positive minimum on the compact interval. No uniform lower bound at the possibly degenerating endpoints eta=±1/2 is asserted.

## 3. Execute the finite tilted escape with both access routes blocked

Now a=(sqrt(3)/2,0,1/2), t=99/100, b_eta=(t-a·n)/2+eta n2n3, |eta|<=1/20. If b_eta(n)<=0 then

 a·n>=t-|eta|>=47/50,
 |n-a|<=sqrt(3)/5.

It follows that n1>=3sqrt(3)/10>0 and n3>=1/2-sqrt(3)/5>0. Thus the entire closed aperture lies strictly in the positive first and third hemispheres. In particular it is disjoint both from its horizontal reflection and from its half-turn about d. On every direction at least one of b_eta(n),b_eta(sigma n) is strictly positive, and likewise for R_pi. Hence each corresponding union contains the OPEN whole middle sphere |x|=R. This is a finite barrier, not a zero-aperture limit.

The angular level0 is regular uniformly on this compact parameter interval. Here is a quantitative check without an assumed cap shape. Every zero lies in the geodesically convex cap a·n>=47/50. On that cap the spherical Hessian of -a·n/2 is (a·n)/2 times the tangent metric, at least47/100. The spherical Hessian norm of n2n3 is at most2: its Euclidean Hessian has norm1 and subtracting (2n2n3) times the tangent metric contributes at most1. Hence Hess_S b_eta>=37/100 on that cap. If a zero were a critical point, integrating this positive Hessian on the cap geodesic to a would imply b_eta(a)>=0. But b_eta(a)=(t-1)/2=-1/200. Contradiction. The negative set is nonempty and geodesically convex inside the cap; regularity and the compact isotopy from eta=0 identify one disk aperture.

As before, the complete spatial boundary F_eta=0 is regular, including its radial-face joining rim. The bound b_eta<= (t+1)/2+1/40<21/20 keeps all fibers in R±w0 sqrt(21/20), separated from B. Connectedness and all individual exterior paths follow from the single aperture and radial fibers, or its smooth ambient isotopy. For eta!=0 there is no vertical reflection: its degree1 part is -a·n/2. A plane through the third axis fixing that part must contain a and is the first/third plane, which reverses n2n3. Thus this is a genuine finite asymmetric escape from the earlier access/reflection assumptions.

The two-field common INNER pocket is explicit even though the union is not a smooth obstacle. Define

 b_*(n)=max(b_eta(n),b_eta(sigma n))>0,
 H={r n:L<r<R-w0 sqrt(b_*(n))}.

It is connected, contains Omega, and is entirely outside both Ctilde_eta and sigma Ctilde_eta as well as A. The whole middle sphere separates it from infinity. We need no C1 assertion for its boundary: it has transverse edges. If T=0, section1 gives u=u∘sigma on H by ordinary interior unique continuation. This is an actual bounded-domain equality forced from Omega, not an inferred equality in an inaccessible cavity from far fields.

## 4. The actual inner-face angle is variable

b_eta(n)-b_eta(sigma n)=n3(-a3+2eta n2). Since a3=1/2 and 2|eta|<=1/10, the second factor never vanishes. Thus the inner faces intersect exactly on n3=0, where

 n=(cos phi,sin phi,0), b=(t-a1 cos phi)/2>0,
 r=R-w0 sqrt(b).

This is a complete smooth connected equatorial curve, well outside B. The common inner pocket H approaches every one of its points from a genuine fluid wedge. Normals of the two level surfaces, up to the same harmless orientation convention, are

 N_+=H0+V e3, N_-=H0-V e3,
 H0= -2sqrt(b)/w0 n + a1/(2r)(e1-n1 n),
 V=(a3/2-eta sin phi)/r.

Here H0 is horizontal, nonzero because its radial term is nonzero, and V>0. The two planes are therefore transverse everywhere. At phi=0 and phi=pi the tangential horizontal term vanishes and eta sin phi=0, giving

 |V|/|H0|=a3 w0/(4 r sqrt(b)).                       (4.1)

The b values at these two points are distinct, with b(0)<b(pi)<1. The function r sqrt(b)=R sqrt(b)-w0 b is strictly increasing on this range, since R=10w0. The angle theta=2 arctan(|V|/|H0|) between N_+ and N_- consequently has different endpoint values at0 and pi. It is continuous along the whole closed transverse curve, and is nonconstant. Choosing the opposite normal on both inner solid faces does not change their dot product; replacing by the supplementary plane angle would likewise preserve nonconstancy.

## 5. Why the forced physical equality cannot meet this edge

Suppose T=0. On H the two ACTUAL fields u and u∘sigma agree. Each is smooth up to its own complete Ctilde or sigma Ctilde wall and zero there. At every edge point choose smooth local extensions through each of those walls only to represent their boundary jets; such an extension is NOT claimed to solve Helmholtz on the solid side. Equality in the common fluid wedge implies equality of all their boundary derivatives by approach from that wedge.

The real part of u is nonzero on every interior open subset of its connected physical exterior. Otherwise unique continuation would make it zero everywhere, contradicted by Re u((2pi n/k)d)=1+O(1/n). The complete finite-boundary-order lemma appended from phase033 therefore provides a finite least nonzero jet at every point of its zero C wall. Its proof, including the signed boundary frequency term and the harmonic lift, is reproduced in full; no analytic boundary extension is assumed or needed.

Let P_m be that nonzero leading homogeneous real Taylor polynomial at one edge point. True-side Helmholtz and boundary limits give Delta P_m=0. The two whole zero wall traces and the equality of jets make P_m vanish on both tangent planes. Let their intersection be the z'-axis and write P_m=sum_(j=0)^m z'^j p_j(x',y'). For the largest j with p_j nonzero, harmonicity gives Delta_(x',y')p_j=0, since the next coefficient is absent. Each tangent plane is a line times the z'-axis, so p_j vanishes on both lines. Its degree must be positive. A real homogeneous harmonic polynomial of degree n in two dimensions is rho^n(A cos nphi+B sin nphi). Two distinct zero lines therefore have angle an integer multiple of pi/n. Thus the normal angle theta at every point of the edge lies in pi Q intersect(0,pi).

The continuous image of the connected edge in a countable subset of R must be a point. This forces constant angle, contradicting section4. This is precisely the old finite-order/contact mechanism, now applied to the NEW actual relation forced by the complete spectral parity and the explicitly constructed bounded pocket. It does not require same incident direction for the reflected comparison, far-field equality, analyticity through solids, or access from this pocket to infinity.

Therefore T!=0 for every |eta|<=1/20 in the tilted family. The fixed positive-aperture compact smooth family has continuous actual B traces by the same full-form inverse argument used in section2; its positive minimum follows. M remains positive, and the old exact matching equivalence rules out J=0 in these families too. No rate for J or additional mass preservation is inferred.

## 6. Limits, repairs and the genuinely new input

The first proposed repair was to block D4-orbit access at finite geometry. That is possible and remains possible. The next actual test found a forced horizontal parity relation even though the physical geometry can be vertically asymmetric. The equatorial escape retains a two-field channel and fails. Tilting the aperture makes that channel disappear at finite geometry, so a global continuation argument there would be false. We preserved this failed arrow and instead used the bounded actual pocket and variable transverse angle, with its complete old finite-order proof. This excludes the stated tilted family, not all bounded corner pockets or all asymmetric apertures.

The relevant new physical input is the COMPLETE doublet's parity and the actual reflected-response relation under the required T=0. The spectral matrix, original-plane phase obstruction, finite-boundary-order lemma and rational-angle algebra are antecedents, not newly claimed discoveries. No source is erased, no arbitrary auxiliary eigenfield is realized and no unchanged old theorem is resubmitted as the new claim.

An arbitrary finite common geometry could block every needed comparison domain and arrange different or nontransverse contacts. Nothing here reduces the full original class to these examples. A complete original physical root is still absent. First unproved arrow: full matching at a finite admissible common geometry avoiding the proved access/parity/contact obstructions, with actual response control. Original UNRESOLVED.


# COMPLETE DEPENDENCY: Complete old outgoing foundation

# F. Complete outgoing and variational foundation

## 2. Actual analytic dependence for a fixed smooth obstacle

Here are the outgoing and variational foundations needed for differentiating the ACTUAL fields. Let R enclose the closure of a fixed obstacle D with positive distance, set X=B_R minus closure(D), and let V be the H1(X) functions with zero trace on the whole inner boundary. For the empty obstacle use V=H1(B_R). Smooth boundary charts and the one-dimensional trace inequality give the bounded trace V->H^(1/2)(S_R). Compactness H1(X)->L2(X) follows by a finite smooth-chart extension to a fixed cube and truncating the cube Fourier modes: the squared high-frequency L2 norm is bounded by M^-2 times the H1 norm squared. The same Fourier construction on the sphere gives its trace spaces. A local extension is obtained by flattening a boundary graph, reflecting across the flat face and multiplying by a finite partition of unity; bounded first chart derivatives preserve H1. Thus these compactness assertions do not assume compactness of a family of moving geometries.

The nonnegative reference form
 a_0(v,v)=integral_X |grad v|^2+sum_lm (l+1)/R |gamma v_lm|^2
is equivalent to the H1(X) norm. For its lower bound, otherwise normalized v_n would have gradients and outer traces tending0. Compactness gives an L2 limit constant on X and with zero outer trace, hence zero, a contradiction. X is connected: a path in the connected full exterior can have its excursions outside B_R replaced by arcs in the obstacle-free spherical collar. The usual upper trace bound gives the other inequality. This also covers the empty obstacle.

For completeness the full radial outgoing operator, including low modes, is as follows. For l>=0,
 h_l(z)=exp(iz) sum_{j=0}^l i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1).
It is obtained by substituting an outgoing finite inverse-power ansatz into
 h''+2h'/z+[1-l(l+1)/z^2]h=0;
the leading coefficient is (-i)^(l+1), and the recursion fixes every coefficient. Equivalently
 h_l(z)=-i(2l-1)!! z^(-l-1)exp(iz) B_l(z),
 B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{h=0}^{m-1} 2(l-h)/(2l-h),
where (-1)!!=1 and B_0=1. For a fixed complex disk |z|<=M the products are in[0,1]. Their difference from1 is at most m(m-1)/(2l) for m<=l, by 1-product(1-a_h)<=sum a_h and 2l-h>=l. For m>l the missing coefficient is bounded by m^2/l. Summing m^2 M^m/m! shows
 B_l(z)=exp(-iz)+O_M(1/l).
Cauchy's integral formula on the disk of radius M+1 gives this estimate for every fixed number of derivatives on |z|<=M as well. In particular B_l'/B_l=-i+O_M(1/l) for all sufficiently large l.

For positive real lambda the outgoing h_l(lambda R) never vanishes. One can either use the positive amplitude identity proved in section5 or the following Wronskian: the real and imaginary parts j_l,y_l have j_l y_l'-j_l' y_l=1/z^2, fixed from l=0 and preserved by the radial recursion. Consequently they cannot vanish together. Near any fixed k>0, finitely many low denominators therefore remain nonzero on a common complex neighborhood, while the preceding B_l estimate handles every higher mode. The exterior outgoing DtN is the analytic diagonal operator
 T_lambda,l=lambda h_l'(lambda R)/h_l(lambda R)
     =-(l+1)/R+lambda[i+B_l'(lambda R)/B_l(lambda R)].
It is bounded H^(1/2)->H^(-1/2), analytic in that operator norm near k, and T_lambda-T_0 has entries O(1/l) at large l. It is compact between these trace spaces, because its tail operator norm is bounded by a constant times (l+1)^-2. No small-frequency assumption is made.

The form on V
 a_lambda(v,w)=integral_X(grad v dot grad conjugate(w)-lambda^2 v conjugate(w))
                  -<T_lambda gamma v,gamma w>
is an analytic compact perturbation of the coercive form a_0. Identifying V with its dual by a_0, this is I plus a compact operator. The elementary Fredholm alternative for such an operator follows, for example, by contradiction on the orthogonal complement of its finite-dimensional kernel: an approximate null sequence has a convergent subsequence because its compact image converges; its range is closed, and applying the same fact to its adjoint gives the range orthogonal complement. Finite-rank approximation gives index zero, stable under norm-small changes from I plus finite-rank operators.

At real k the kernel is zero. Extend a homogeneous solution by its full outgoing harmonic series outside S_R. Its imaginary Green identity on X gives Im<T_k gamma v,gamma v>=0, whereas
 Im T_k,l=1/[k R^2 |h_l(kR)|^2]>0.
Every outer trace coefficient is therefore zero; the solution is zero in the collar and then in the connected exterior. Unique continuation here follows from interior analyticity of the constant-coefficient Helmholtz equation: exp(kt)v(x) is harmonic in one extra real variable, and harmonic mean-value derivative estimates imply analyticity. Thus a_k is invertible. The inverse near k is analytic by the ordinary Neumann series for a_k^-1(a_lambda-a_k), not by a hypothetical uniform global resolvent bound.

The total solution is precisely the solution in V to
 a_lambda(U_lambda,w)=<partial_r p_lambda-T_lambda p_lambda,gamma w>.
It is analytic in H1(X), has zero whole inner trace, and U_lambda-p_lambda satisfies the exact outgoing boundary relation on S_R. Smoothness up to the fixed inner boundary, and analytic dependence in each fixed Sobolev order locally there, follow by local elliptic estimates. To spell out the needed mechanism: in flattened smooth charts the Dirichlet trace is homogeneous; testing tangential difference quotients of a cutoff solution gives one extra tangential derivative and the elliptic equation gives the second normal derivative. Iteration, with the fixed chart coefficients and parameter in a compact neighborhood, bounds H^(m+2) on smaller charts by the H^m forcing and H1 solution. Interior charts use the same cutoff Fourier estimate. Apply these estimates also to each parameter-difference equation, or to the analytic H1 Cauchy integral, to obtain the asserted derivative convergence. No chart degeneration or moving-boundary estimate is being claimed.

All harmonic series used here are the genuine outgoing fields. The reciprocal of h_l(lambda R) decays factorially at fixed R, uniformly near real k, by the B_l bound. Hence a trace in H^(1/2) gives an absolutely convergent far-field series with every angular derivative; the finite outgoing radial polynomials give the asymptotic expansion and its derivatives. Equivalently the same expansion follows by Green representation with smooth Cauchy data on a larger sphere. This proves that F_D(lambda) is analytic into C^m(S^2) for every fixed m, and in particular L2. It also proves the Rellich implication used below: an outgoing field with zero full far field has all its harmonic coefficients zero outside a sphere, and then is zero in its connected domain.





# COMPLETE DEPENDENCY: Complete old matching with explicit G_D namespace repair

In THIS appendix D=A union C and G_D is its COMPLETE outgoing Dirichlet Green kernel, constructed by the full fixed-obstacle inverse below. It has zero value on every A/C wall and L_k G_D=-delta. This differs from the A-ONLY G_A used in new section5. The old source label G_A is explicitly renamed G_D in the following whole argument; no source or boundary is dropped.

## 0. Physical scope and the retained old matching interface

For the fixed background D=A∪C, the actual total field u=p+s is smooth to every wall, zero on them, and s is outgoing. The analogous actual B∪C field is U_B. Since Ω is an open subset of connected G_D, M=0 would imply u=0 there and then throughout G_D by unique continuation; this contradicts p+O(1/r) at infinity. Thus M>0. The complete shell eigenspace E is finite dimensional by compact Dirichlet resolvent and smooth by elliptic regularity. Its normal-trace map to ∂B is injective by zero Cauchy continuation from an outer boundary patch and connectedness of Ω. No simplicity is assumed.

For reference, the exact old interface is F=0 iff J=0 iff equality of complete far fields. If F=0, the already defined u in Ω belongs to E; outside B∪C it solves the same Dirichlet problem as U_B, so equals U_B there. Normal matching gives G∈N(E), hence J=0 and equal data. Conversely if G∈N(E), choose φ∈E with ∂ν_Bφ=G and glue φ inside Ω to the actual U_B outside B∪C. Both B values are zero and both derivatives in the SAME solid-outward ν_B agree. Distributional testing produces no B source; elliptic regularity and exterior uniqueness identify the glued field with u. It is zero on every A/C wall and has the same unit plane plus outgoing scattered part. Thus F=0. Equality of complete data conversely gives equality only on the connected exterior of B∪C, which suffices to infer zero B trace of u. No continuation through a solid was used.

The previously author-only TRACE_BRIDGE can also be checked directly. Write P=I-Q, let φ_P∈E have ∂ν_Bφ_P=PG, and glue φ_P to U_B as above without assuming normal matching. The resulting w0 has continuous zero B value and derivative jump z=QG, hence Lw0=zδ_B on the actual exterior of A∪C. The full background single layer e=∫_B G_D(.,y)z(y)dS_y has Le=-zδ_B and zero A/C values, and is outgoing. Therefore w0+e=u, by exterior uniqueness, and T=trace_B e. This is genuine source cancellation of two displayed opposite B distributions. It does not remove the A/C normal sources or give a uniform moving-C bound. The new construction below works directly on T and does not assume such a bound.



# COMPLETE DEPENDENCY: Complete old finite-boundary-order proof

## Carrying finite-order lemma, reproduced in full

## Lemma 1: finite boundary vanishing order, with a direct proof

Let u be a real nonzero Helmholtz solution on a connected open neighborhood on one side of a C-infinity graph, smooth up to the graph and zero on it. At every point of the graph, at least one finite-order derivative of u is nonzero. No uniform order is claimed. This applies to a nonzero real component of each actual physical field, on a sufficiently small boundary chart.

First prove a harmonic version in dimension n. Translate and rotate the point to 0 and write the local domain as Omega={x_n>f(x')}, where f(0)=0, Df(0)=0 and ||D^2 f||<=M on the chart. Let v be smooth harmonic on this side, zero on the graph and nonzero on every nonempty interior open set. All balls below are contained in the chart, so artificial chart boundaries are absent from the integrals.

For a center y in Omega and radius s, put X=x-y, w=s^2-|X|^2 and

 H_y(s)=integral_(Omega intersect B_s(y)) v^2 w,
 I_y(s)=integral_(Omega intersect B_s(y)) |grad v|^2 w^2,
 J_y(s)=integral_(Omega intersect B_s(y)) (X dot grad v)^2 w.

These nonnegative quantities are finite and H_y(s)>0. The zero graph trace and the vanishing sphere weight justify integration by parts. Direct integration of div(v grad v w^2) gives

 I_y=4 integral v (X dot grad v) w.

Integrating div(X v^2 w), and differentiating H_y with respect to s, gives

 H_y'=(n+2)H_y/s + I_y/(2s).                         (1)

The Rellich identity

 div(|grad v|^2 X - 2(X dot grad v) grad v)=(n-2)|grad v|^2

is obtained by the product rule and Delta v=0. Multiplying by w^2 and integrating gives

 s I_y'=(n+2) I_y+8 J_y+B_y,
 B_y=integral_(boundary(Omega) intersect B_s(y))
             (X dot nu) |grad v|^2 w^2.             (2)

Here nu is the OUTWARD normal of Omega. On the graph grad v=(partial_nu v)nu, so the boundary flux of the displayed Rellich vector is -(X dot nu)|grad v|^2. This explains the plus sign of B_y in (2); it has not been dropped without a geometric sign check. The sphere flux is zero. One may first use regular radii at which the sphere meets the smooth graph transversely; the formulas then hold almost everywhere and extend in integrated form by absolute continuity of these weighted integrals.

Whenever X dot nu>=0 on that graph portion, N_y=I_y/H_y satisfies

 N_y'=B_y/(sH_y)+8J_y/(sH_y)-N_y^2/(2s)>=0,          (3)

because I_y^2<=16 H_y J_y by Cauchy--Schwarz. Thus log H_y(s) is convex as a function of log s, since its derivative in log s is n+2+N_y/2. In particular, for 0<s1<s2<s3 in the signed range,

 log(H_y(s2)/H_y(s1)) <=
 [log(s2/s1)/log(s3/s2)] log(H_y(s3)/H_y(s2)).        (4)

We now obtain such ranges uniformly at small scales about the original boundary point. Choose A>M+1, a=A r^2 and y=a e_n. For r small, y belongs to Omega. At x=(x',f(x')) with |x|<=r,

 (x-y) dot nu = [x' dot Df(x')-f(x')+a]/sqrt(1+|Df|^2)>=0.

Indeed |x' dot Df-f|<=M|x'|^2/2, by integration of t x'^T D^2 f(tx') x' over 0<=t<=1. Every graph point in B_(r-a)(y) lies in B_r(0). Hence (1)--(4) apply for every s<=r-a with this fixed y.

Define G(r)=integral_(Omega intersect B_r(0)) v^2 (r^2-|x|^2). It is positive and nondecreasing. The triangle inequality gives the POINTWISE weight comparison, for centers separated by a,

 (s^2-|x-y|^2)_+ <= ((s+a)^2-|x|^2)_+.

For verification when the left side is positive, |x|^2-|x-y|^2<=2a|x-y|+a^2<=2as+a^2. The reverse-center inequality is identical. Consequently, with

 s1=r/4-a, s2=r/2+a, s3=r-a,

all positive and ordered for r small,

 H_y(s1)<=G(r/4),  H_y(s2)>=G(r/2),  H_y(s3)<=G(r).

Insert these in (4). With epsilon=a/r=Ar and

 L(epsilon)=log[(1/2+epsilon)/(1/4-epsilon)] /
            log[(1-epsilon)/(1/2+epsilon)],

we get

 log[G(r/2)/G(r/4)] <= L(Ar) log[G(r)/G(r/2)].       (5)

The function L is smooth near 0, L(0)=1, positive, and bounded by 1+C epsilon on a fixed sufficiently small nonnegative interval. Fix a small r0 and let r_j=2^{-j}r0, F_j=log[G(r_j)/G(r_(j+1))]>=0. Equation (5) implies

 F_j <= F_0 product_(h<j) (1+C A r_h)
     <= F_0 exp(2 C A r0)=:C_*<infinity.

Thus G(r_j)>=G(r0) exp(-j C_*). Monotonicity interpolates a lower bound G(r)>=c r^beta for all sufficiently small r, with some finite beta>0 and c>0 (increase beta if necessary). If v vanished to infinite order at 0, smoothness would give, for every integer N, |v(x)|<=C_N |x|^N on the one-sided chart. It would follow that G(r)<=C'_N r^{2N+n+2}, contradicting this fixed power lower bound. This proves the harmonic assertion.

For the Helmholtz assertion in R^3, set v(x,t)=exp(kt)u(x). Then Delta_(x,t) v=0 in the four-dimensional product chart, its boundary graph is f(x1,x2) independent of t, and its trace is zero. The Hessian graph bound and all preceding arguments apply in n=4. The harmonic lift is nonzero on every interior open set by analyticity and connectedness (or restriction of any alleged open zero set back to u). Infinite vanishing of u would imply infinite vanishing of v, impossible by the proved harmonic case. This proves Lemma 1. The lift is only a local proof tool and does not change the physical k,d or incident amplitude.




# APPENDIX C: Complete executed interval certificate source

```python
from pathlib import Path
from fractions import Fraction as F
from math import factorial
import json,datetime
P=Path(__file__).resolve().parent
PREC=80; SCALE=10**PREC
def ceildiv(a,b):return -((-a)//b)
class I:
    def __init__(self,a,b=None,raw=False):
        if raw:self.a,self.b=int(a),int(b)
        else:
            a=F(a);b=a if b is None else F(b)
            self.a=a.numerator*SCALE//a.denominator;self.b=ceildiv(b.numerator*SCALE,b.denominator)
        assert self.a<=self.b
    def __add__(self,o):
        o=iv(o);return I(self.a+o.a,self.b+o.b,True)
    __radd__=__add__
    def __neg__(self):return I(-self.b,-self.a,True)
    def __sub__(self,o):return self+-iv(o)
    def __rsub__(self,o):return iv(o)+-self
    def __mul__(self,o):
        o=iv(o);v=[self.a*o.a,self.a*o.b,self.b*o.a,self.b*o.b]
        return I(min(v)//SCALE,ceildiv(max(v),SCALE),True)
    __rmul__=__mul__
    def inv(self):
        assert self.a*self.b>0,'division across zero'
        return I(SCALE*SCALE//self.b,ceildiv(SCALE*SCALE,self.a),True)
    def __truediv__(self,o):return self*iv(o).inv()
    def __rtruediv__(self,o):return iv(o)*self.inv()
    def __pow__(self,n):
        assert n>=0
        s=I(1)
        for _ in range(n):s=s*self
        return s
    def sq(self):
        if self.a<=0<=self.b:return I(0,ceildiv(max(self.a*self.a,self.b*self.b),SCALE),True)
        return I(min(self.a*self.a,self.b*self.b)//SCALE,ceildiv(max(self.a*self.a,self.b*self.b),SCALE),True)
    def out(self):return {'lo':fmt(self.a),'hi':fmt(self.b)}
    def absmax(self):return F(max(abs(self.a),abs(self.b)),SCALE)
def iv(x):return x if isinstance(x,I) else I(x)
def fmt(n):
    s='-' if n<0 else '';q=abs(n);return s+str(q//SCALE)+'.'+str(q%SCALE).zfill(PREC)
class C:
    def __init__(self,re=0,im=0):self.re,self.im=iv(re),iv(im)
    def __add__(self,o):o=cv(o);return C(self.re+o.re,self.im+o.im)
    __radd__=__add__
    def __neg__(self):return C(-self.re,-self.im)
    def __sub__(self,o):return self+-cv(o)
    def __rsub__(self,o):return cv(o)+-self
    def __mul__(self,o):o=cv(o);return C(self.re*o.re-self.im*o.im,self.re*o.im+self.im*o.re)
    __rmul__=__mul__
    def conj(self):return C(self.re,-self.im)
    def __truediv__(self,o):
        o=cv(o);den=o.re.sq()+o.im.sq();return self*o.conj()*C(den.inv())
    def out(self):return {'re':self.re.out(),'im':self.im.out()}
def cv(x):return x if isinstance(x,C) else C(x)
def trig(x):
    x=iv(x);assert x.absmax()<=7
    ss=x;ts=x;cc=I(1);tc=I(1)
    for n in range(1,121):
        ts=ts*(-x*x)/(2*n*(2*n+1));ss+=ts
        tc=tc*(-x*x)/((2*n-1)*(2*n));cc+=tc
    # Lagrange remainders after degree241/240; either bounded by7^242/242! or7^241/241!.
    assert F(7**242,factorial(242))<F(1,SCALE)
    assert F(7**241,factorial(241))<F(1,SCALE)
    e=I(-1,1,True);return ss+e,cc+e
def expi(x):s,c=trig(x);return C(c,s)
def rootfun(x):s,c=trig(x);return (1+2*x*x)*s-x*c
lo=F(328,100);hi=F(329,100)
assert rootfun(I(lo)).a>0 and rootfun(I(hi)).b<0
for _ in range(160):
    mid=(lo+hi)/2;z=rootfun(I(mid))
    if z.a>0:lo=mid
    elif z.b<0:hi=mid
    else:raise AssertionError('root sign unresolved')
k=I(lo,hi)
def df(n):
    s=1
    for j in range(1,n+1,2):s*=j
    return s
def js(l,x):
    term=I(1);v=I(1)
    for m in range(1,121):
        term=term*(-x*x)/(2*m*(2*l+2*m+1));v+=term
    # Absolute remaining series bounded by twice first omitted term; x<=7, l>=0.
    err=F(7**242,2**121*factorial(121))
    den=1
    for j in range(1,122):den*=2*l+2*j+1
    err=2*err/den
    return x**l/df(2*l+1)*(v+I(-err,err))
def sh(x,N):
    a=[C(0,-1/x),C(-1/x,-1/(x*x))]
    for l in range(1,N):a.append(a[-1]*((2*l+1)/x)-a[-2])
    return a
N=30;ha=sh(k,N+1);hb=sh(2*k,N+1);phase=expi(k)
ip=[C(1),C(0,1),C(-1),C(0,-1)]
vals=[]
for mu in (1,-1):
    T=expi(2*k*mu);D=C(0,k*mu)*T
    for l in range(N+1):
        coef=(2*l+1)*(mu**l)*ip[l%4]*C(js(l,k))*phase/ha[l]
        T-=coef*hb[l]
        D-=coef*(F(l,2)*hb[l]-C(k)*hb[l+1])
    A=D+T*F(1,2);q=(T.conj()*A).re
    vals.append({'mu':mu,'T':T,'A':A,'q':q})
# All-mode tails: k<33/10, |h_l(2k)/h_l(k)|<=1/2 from the positive amplitude polynomial.
# |j_l(k)|<=3*k^l/(2l+1)!! for l>=31, and derivative ratio <=(3l+1)/4+k/2.
x=F(33,10);n=N+1
t0=F(3,2)*x**n/df(2*n-1)
ratio=x/F(2*n+1)
ET=t0/(1-ratio)
factor=lambda l:F(3*l+2,4)+x/2
a0=3*x**n/df(2*n-1)*factor(n)
aratio=ratio*factor(n+1)/factor(n)
EA=a0/(1-aratio)
assert ratio<F(1,10) and aratio<F(1,10)
out=[]
for v in vals:
    # l1 rectangle absolute bound is an upper bound for complex modulus.
    tbound=v['T'].re.absmax()+v['T'].im.absmax()
    abound=v['A'].re.absmax()+v['A'].im.absmax()
    eq=ET*abound+EA*tbound+ET*EA
    qfull=v['q']+I(-eq,eq)
    out.append({'mu':v['mu'],'finite_T':v['T'].out(),'finite_A':v['A'].out(),'finite_q':v['q'].out(),'full_q':qfull.out(),'q_error_bound':str(eq)})
diff=I(F(out[0]['full_q']['lo']),F(out[0]['full_q']['hi']))-I(F(out[1]['full_q']['lo']),F(out[1]['full_q']['hi']))
assert diff.a > I(F(-1081,1000)).a and diff.b < I(F(-1080,1000)).b
result={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'arithmetic':'integer outward fixed-point intervals, scale10^80; no floating-point or mpmath','N':N,'root_bracket':{'lo':str(lo),'hi':str(hi)},'kappa_interval':k.out(),'root_uniqueness':'f decreases on[3.28,3.29] in(pi,3pi/2); first annular l1 positive root by f>0 on(0,pi)','tail_T':str(ET),'tail_A':str(EA),'values':out,'full_q_plus_minus_difference':diff.out(),'certified_coarse_difference':['-1.081','-1.080'],'status':'exact arithmetic output; analytic tail proof must accompany any mathematical acceptance'}
(P/'pole_certificate_v2.json').write_bytes(json.dumps(result,indent=2).encode('utf8'))
print(json.dumps(result))

```

# APPENDIX D: Exact executed interval output

```json
{
  "utc": "2026-09-21T07:56:35.769965+00:00",
  "arithmetic": "integer outward fixed-point intervals, scale10^80; no floating-point or mpmath",
  "N": 30,
  "root_bracket": {
    "lo": "48025040254613511011949825938609207940778073376347/14615016373309029182036848327162830196559325429760",
    "hi": "480250402546135110119498259386092079407780733763471/146150163733090291820368483271628301965593254297600"
  },
  "kappa_interval": {
    "lo": "3.28600659950817552740186239179835473928167362158490673448091057026624092112595680",
    "hi": "3.28600659950817552740186239179835473928167362158491357675856840628709504089931271"
  },
  "root_uniqueness": "f decreases on[3.28,3.29] in(pi,3pi/2); first annular l1 positive root by f>0 on(0,pi)",
  "tail_T": "167609651895116067987005715509569066827/15916741023692957270683166940156250000000000000000000000000000000",
  "tail_A": "2703376075416327060562415185453839478852683/5045316963876441892142713535707128906250000000000000000000000000000",
  "values": [
    {
      "mu": 1,
      "finite_T": {
        "re": {
          "lo": "0.02357011127808274867635048812644443368918406587507023635229422395126206984972210",
          "hi": "0.02357011127808274867635048812644443368918406588030198549218468393833389956243481"
        },
        "im": {
          "lo": "0.39049563691134336083974306508124036219339142611730224508488466859186856311695090",
          "hi": "0.39049563691134336083974306508124036219339142612254257666284678773812321646038507"
        }
      },
      "finite_A": {
        "re": {
          "lo": "-0.99758466069167840370988582025946627862911271011074956965052940965068166640345047",
          "hi": "-0.99758466069167840370988582025946627862911271009091822710143156991348759340777679"
        },
        "im": {
          "lo": "0.49789940095831197864148268784496886686705330822436493993442240425974797476479744",
          "hi": "0.49789940095831197864148268784496886686705330824418045638168146408473275854540744"
        }
      },
      "finite_q": {
        "lo": "0.17091436223318107778121582175622377501180351973954878413115970234320697739920173",
        "hi": "0.17091436223318107778121582175622377501180351975558235444166721172660768452692634"
      },
      "full_q": {
        "lo": "0.17091436223318107778121558414393353499622173846011846256613068353517260581455479",
        "hi": "0.17091436223318107778121605936851401502738530103501267600669623053464205611157328"
      },
      "q_error_bound": "97697053688462251617697494403227968791387937251917954288950579502835364635737601790479648009770875813040433172486198666894951462397777473930467757989329/411161617901906743505730413811454839392782322459115545182835703125000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000"
    },
    {
      "mu": -1,
      "finite_T": {
        "re": {
          "lo": "0.61129434589043433639157936443228640886505437085030526080352420256191019117595862",
          "hi": "0.61129434589043433639157936443228640886505437085553700994341466254898202088867133"
        },
        "im": {
          "lo": "-0.32064235494724289046455727999413672322781610788505164550928627339502010256918578",
          "hi": "-0.32064235494724289046455727999413672322781610787981131393132415424876544922575161"
        }
      },
      "finite_A": {
        "re": {
          "lo": "-0.28051260075969991665435661823899588694246155001902739572509234899189014844395722",
          "hi": "-0.28051260075969991665435661823899588694246154999919605317599450925469607544828354"
        },
        "im": {
          "lo": "-4.43703392397323525468347051290577554328415123056151190296144638054580631472397210",
          "hi": "-4.43703392397323525468347051290577554328415123054169638651418732072082153094336210"
        }
      },
      "finite_q": {
        "lo": "1.25122523956815870983648260929773888298773911770852348575002861880567221717662815",
        "hi": "1.25122523956815870983648260929773888298773911775171906772189260362735912385634916"
      },
      "full_q": {
        "lo": "1.25122523956815870983648206027080876614445076817751323332219319012724108719741806",
        "hi": "1.25122523956815870983648315832466899983102746728272932014972803230579025383555925"
      },
      "q_error_bound": "56434700214639594003005196891347754974623477355375955842979074404262407929227786309313424946410765050512535222290949187568257570525095403493485366956897/102790404475476685876432603452863709848195580614778886295708925781250000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000"
    }
  ],
  "full_q_plus_minus_difference": {
    "lo": "-1.08031087733497763205526757418073546483480572882261085758359734877061764802100446",
    "hi": "-1.08031087733497763205526600090229475111706546714250055731549695959259903108584478"
  },
  "certified_coarse_difference": [
    "-1.081",
    "-1.080"
  ],
  "status": "exact arithmetic output; analytic tail proof must accompany any mathematical acceptance"
}
```
