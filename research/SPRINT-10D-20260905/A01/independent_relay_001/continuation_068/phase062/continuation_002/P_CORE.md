# Complete new proof: physical insertion and its endpoint tests

This proof proves exactly S(A-E). No verdict is a premise. k,d and the coefficient-one p are fixed from the start; there is no normalization of incidence. The old exact shell matching/adjoint foundations and the complete fixed-sphere outgoing form are included as appendices in P.md. The new argument below treats arbitrary retained common C and the finite-ball additive class. It does not assume a smooth path of equal-data pairs.

## 1. Fixed physical foundations and conventions

Write Γ_B=∂B, D=B∪C, L=Δ+k². The outgoing fundamental solution is Φ(x,y)=exp(ik|x-y|)/(4π|x-y|), so LΦ=-δ_y. The full exterior Dirichlet Green function is

    G_D(x,y)=Φ(x,y)+H_D(x,y),

where H_D(·,y) is the actual outgoing correction with boundary value -Φ(·,y) on ALL of ∂D. It is symmetric in x,y by the outgoing bilinear Green identity. The Dirichlet solution operator E_D maps a complete boundary value to its unique outgoing solution. It is continuous between the usual Sobolev boundary spaces and local exterior solution spaces; on disjoint smooth sets its kernels and all their derivatives are smooth. These standard fixed-domain facts are reconstructed in the appended outgoing foundations; none asserts a uniform inverse for moving geometry.

With normals from solid to fluid, Green representation for a homogeneous outgoing field w is

    w(x)=∫∂D [w(y)∂ν_y Φ(x,y)-Φ(x,y)∂ν_y w(y)]dS_y.

Using the full zero-boundary G_D instead gives w(x)=∫∂D w(y)∂ν_y G_D(x,y)dS_y. Thus for the actual v with B value bar z and C value0,

    v(c)=∫Γ_B bar z(y)∂ν_y G_D(y,c)dS_y.                 (1.1)

The complete mixed reciprocity identity with U=p+s, including the contribution of p at infinity, is

    4πv∞(-d)=∫∂D v∂ν U = ∫Γ_B bar z G = ||z||²=2J.    (1.2)

Here Q is the fixed Hermitian orthogonal projection onto the orthogonal complement of the FULL N(E), so ∫bar z G=||z||². The C integral is zero because v has zero C value, not because its normal derivative or U's C source is deleted. A direct check of the sign is the free kernel: Φ(x,c)∞(-d)=exp(ik d·c)/(4π), consistent with the solid-outward convention. The full derivation of (1.2), with the actual field and all boundaries, is in the appended phase061 dependency. No stationarity is needed anywhere in this proof.

## 2. Complete small-ball solve and uniform remote remainder

First let c have positive distance from the fixed old D, and take ε>0 sufficiently small that cl B_ε(c) is disjoint from cl D. On the unit sphere define

    Sε,c μ(ξ)=∫S² [exp(ikε|ξ-η|)/(4π|ξ-η|)
                         +ε H_D(c+εξ,c+εη)] μ(η)dSη.

The physical density on ∂B_ε(c) is σ(c+εη)=μ(η)/ε. The exact whole new-wall equation is

    Sε,c μ(ξ)=-U(c+εξ).                                 (2.1)

At ε=0 the operator is S₀, the Laplace single layer on S². On every spherical harmonic of degree l its eigenvalue is 1/(2l+1), and S₀1=1. Consequently S₀:H^{-1/2}(S²)→H^{1/2}(S²) is an isomorphism on ALL degrees. The perturbed operator differs by O(ε) in this operator norm. For higher regularity the corresponding H^s→H^{s+1} estimates follow either from its smooth-kernel perturbation expansion and the Laplace elliptic inverse, or from the spherical Helmholtz eigenvalues plus the smooth H_D term. Thus the bounded Neumann inverse is an exact inverse for small ε, not a finite angular truncation. The same argument in arbitrarily high fixed Sobolev orders gives

    μ=-U(c)·1+O(ε).                                     (2.2)

The constants are for the fixed background and a specified compact set of centers, unless remote uniformity is stated below. Define

    Uε(x)=U(x)+ε∫S² G_D(x,c+εη) μ(η)dSη.                (2.3)

This is homogeneous in the actual new exterior, has zero trace on EVERY old wall because G_D does, has zero trace on the entire new sphere by (2.1), and differs from the SAME p by an outgoing field. Exterior uniqueness identifies it with the actual new physical field. In particular both layers would have to be retained in a free-kernel representation of its old-boundary response; (2.3) incorporates that response exactly through G_D rather than omitting it.

Taking the normal derivative on the fixed B wall and Taylor expanding only a smooth cross kernel gives

    Gε=G-4πε U(c) K(·,c)+ε²R_G,
    K(y,c)=∂ν_y G_D(y,c).                               (2.4)

For centers c=Rω with R sufficiently large and |ξ|,|η|≤2, all fixed orders of derivatives of Φ(y,c+εη) on the OLD boundary are O(1/R). Applying the fixed old-boundary solution operator gives the same O(1/R) boundary-to-near-field bounds for the scattered correction. Evaluating that outgoing correction at x=c+εξ, and using its usual far expansion, gives H_D(c+εξ,c+εη)=O(1/R²), with each fixed order of x,y derivatives. This also follows by symmetry and two successive fixed-domain cross estimates. The far expansion is uniform over these centers and bounded offsets. Meanwhile U(c+εξ) and its derivatives are uniformly bounded, and K(·,c+εη) with each fixed order of η derivative is O(1/R) in every fixed Sobolev/C^m norm on Γ_B.

It follows that the Neumann inverse in (2.1) has a smallness threshold uniform for all R large; μ+U(c)=O(ε) uniformly in R; and the remainder in (2.4) obeys ||R_G||_{L²(B)}≤K₁/R. These are estimates for the full sphere operator, not the monopole approximation used as an exact field. Squaring the complete projected response gives

    Jε=J-4πε Re(U(c)∫Γ_B bar z K(·,c))+ε²R_J,
    |R_J|≤K₂/R.                                        (2.5)

Indeed the linear remainder pairs with fixed z, and the squared perturbation has norm O(ε²/R²). All such terms are included in R_J. Formula (1.1) gives exactly the asserted coefficient -4πε Re(Uv).

For later use, at any fixed admissible center c the same full solve gives Uε-U→0 with all derivatives on compact sets away from c and the old solids, Gε-G→0 in every C^m(Γ_B), and the outgoing far-field difference tends to zero in every C^m(S²). The same statement independently holds with old background A∪C. It uses its own full Green operator, never an equality through B\A.

There is one additional local estimate needed below. For a fixed current background and center with U(c)≠0, exterior scaling of (2.3) near the sphere gives

    ∂ν Uε(c+εξ)=U(c)/ε+O_c(1) in C⁰(S²).              (2.6)

To see the derivative, the leading scaled harmonic solution outside S² is U(c)(1-|X|^{-1}); its outward derivative at |X|=1 is U(c). Subtract it from the scaled exact solution. The incident Taylor error, μ+U(c), and the regular Green correction are O(ε) in sufficiently high fixed scaled Sobolev norms; the Helmholtz operator there is Δ_X+(kε)². Boundary regularity on a fixed annulus 1≤|X|≤2 bounds the scaled derivative error by O_c(ε). Division by ε proves (2.6). This is a fixed-background statement at each insertion, not a uniform estimate for an infinite moving geometry.

## 3. Backward sign, constants, and actual topology

Put c=-Rd. The two actual far expansions and (1.2) give

    U(-Rd)=exp(-ikR)+O(1/R),
    v(-Rd)=exp(ikR) J/(2πR)+O(1/R²),
    Re(U(-Rd)v(-Rd))=J/(2πR)+O(1/R²).                 (3.1)

The coefficient is strictly positive since J>0. Choose R₀ so large that the last error is at most J/(8πR) and the entire ball of a fixed small radius at -Rd is separated from the old solids. Therefore 4π Re(Uv) lies between 3J/(2R) and 5J/(2R). Choose ε₀ so that K₂ε₀≤J/2 and ε₀/R₀<1/6. Combining (2.5) with these bounds gives (A1). All constants depend on the current background, including its nonzero J. There is no uniform positive relative step over arbitrary C.

We check the topology rather than infer it from small capacity. If G⊂R³ is connected open and cl B_ε(c)⊂G, with a slightly larger concentric closed ball still in G, then G\cl B_ε(c) is connected. Any two points can be joined by a polygonal path in G. Portions meeting the small ball can be replaced inside the larger ball by paths in its connected annulus; equivalently use radial segments and an arc on a concentric sphere. The replacements stay in G and avoid the closed small ball. Apply this to the actual connected exteriors of C, A∪C, and B∪C. The empty C case is included. The new ball is disjoint from every old boundary, so the union still has a compact one-sided C∞ boundary and is bounded. No old component is changed or removed. Repetition of this finite-step argument proves admissibility for any finite set of disjoint added balls contained in the old common exterior. This proves A completely.

## 4. Optimization topology: proof of B

At any C with J>0, fix ONE sufficiently remote finite c as in section3, and let ε→0 through positive radii satisfying A. Every resulting Cε is allowed and has strictly smaller J. Its indicator differs from that of C by a set of volume 4πε³/3. By section2, both actual complete far fields converge in each C^m norm. Thus Cε→C in the explicitly stated topology generated by these quantities. A positive local minimum in that topology, or a positive global minimum, is impossible. The added component is far from C, so closure Hausdorff convergence generally fails; no fixed-topology normal graph represents these additions. Nothing here supplies a negative fixed-topology Hessian direction.

## 5. A finite-ball packing with zero residual infimum

### 5.1 Choosing an actual nonresonant interior cavity

Fix any allowed C₀. For X=A,B put D_X=X∪C₀. For R larger than a fixed enclosing radius, Ω_X(R)=B_R\cl D_X is a bounded connected smooth domain. Connectedness follows by rerouting any exterior path that leaves B_R through a free annular collar between the old enclosing ball and S_R. Its Dirichlet eigenvalues λ_j^X(R), counted with multiplicity, are strictly decreasing functions of R in the sense λ_j(R')<λ_j(R) when R'>R.

Here is the strictness argument, including multiplicity. Monotonicity follows by zero extension/min-max. If λ_j(R')=λ_j(R)=λ, zero extend the span of the first j eigenfunctions of the smaller domain into the larger. Its Rayleigh quotients are at most λ. The larger eigenspaces with eigenvalues <λ have dimension at most j-1, so choose a nonzero vector in that j-dimensional span orthogonal to them. Spectral expansion in the larger domain forces its quotient to be ≥λ, and equality forces it to be a λ-eigenfunction there. But it vanishes on the open outer annulus. Connectedness and unique continuation make it zero, a contradiction. Thus for each j the equation λ_j^X(R)=k² has at most one solution. The union of the bad radii for the two X and all j is countable. Choose R₁ outside it and larger than both old solids, and any R₂>R₁. This is a choice of construction geometry, not an imposed spectral restriction on the original target.

### 5.2 Packing the fixed annulus by actual separated balls

Let W={R₁<|x|<R₂}. Every bounded nonempty open set V contains finitely many closed grid cubes of one sufficiently small mesh, with disjoint interiors, closures inside V, and total volume at least |V|/2. This follows from exhaustion by compact subsets and the convergence in measure of inner grid approximations. In each cube of side l put a ball of radius l/4 at its center. The closures of these balls are strictly separated, including across neighboring cubes. Their total volume is π/48 times the cube volume, hence at least π|V|/96.

Remove these finitely many closed balls and repeat in the remaining open set. At batch n the remaining measure is at most (1-π/96)^n|W|. Enumerate the balls batch by batch. Their closures are pairwise disjoint, individually strictly inside W, and their union fills W up to a null set. Every finite prefix is allowed by section3. The union is dense in W because a nonempty open uncovered region would have positive measure. Increasing finite unions of the closures therefore converge in Hausdorff distance to cl W, by compactness (a finite subcover of any fixed-radius neighborhoods of the dense union suffices).

### 5.3 Actual outgoing variational convergence with a proved uniform inverse

Fix T>R₂. All total fields below are extended by zero through their sound-soft solids. On H=H¹(B_T) use the outgoing exterior-sphere DtN operator T_k and the bounded form

    a(u,w)=∫_(B_T)(∇u·∇bar w-k²u bar w)
                       -〈T_k tr u,tr w〉_(S_T).

The common plane load is ℓ(w)=〈∂r p-T_k p,tr w〉_(S_T). This exact outer boundary equation applies to the TOTAL field; only U-p is outgoing. Let T₀ be the zero-frequency exterior DtN operator with degree-l eigenvalue -(l+1)/T. The form

    a₀(u,w)=∫∇u·∇bar w-〈T₀tr u,tr w〉

is coercive on H. For example failure of coercivity plus the gradient term would give a nonzero constant with vanishing sphere trace, impossible. Equivalently use Poincaré with boundary mean and the positive l=0 sphere term. The full spherical-wave estimate T_k-T₀ has eigenvalues O(1/l), so a-a₀ is a compact operator H→H*. The volume term is compact by Rellich; the boundary difference is compact by its order -1 and the trace map. The exact Hankel/DtN foundation, with the whole angular series and outgoing uniqueness, is supplied in the appended phase037 F. No high-frequency or angular cutoff is being assumed.

For X=A,B define closed subspaces

    V_n^X={u∈H:u=0 a.e. on D_X∪P₁∪...∪P_n},
    V_∞^X={u∈H:u=0 a.e. on D_X∪W}.

V∞ is contained in every V_n. Any weak H¹ limit of u_n∈V_n lies in V∞: for every fixed ball P_j, all sufficiently late u_n vanish there, and the countable union has full measure in W. This proves both needed convergence properties of the actual spaces; no implicit capacity-to-collar inference is used.

Since W is an entire open annulus, the limiting space is the direct sum of H₀¹(Ω_X(R₁)) and the H¹ space on B_T\cl B_R₂ with zero trace at S_R₂, each zero extended to H. The limiting form is invertible: its interior part is nonresonant by section5.1; its outer part is exactly the exterior Dirichlet ball problem with an exact outgoing condition at S_T, whose homogeneous solution is zero. Coercive-plus-compact Fredholm theory then gives invertibility on V∞.

Each finite-n problem is also invertible by the same Fredholm decomposition and actual connected-exterior sound-soft uniqueness. We now PROVE that their inverse norms on V_n are uniformly bounded for all large n. If not, there are u_n∈V_n, ||u_n||_H=1, with

    sup_(w∈V_n,||w||=1)|a(u_n,w)|→0.

Pass to a weakly convergent subsequence u_n⇀u∞∈V∞. Testing against each fixed w∈V∞ gives a(u∞,w)=0, so u∞=0. Compactness of K=a-a₀ implies Ku_n→0 in H*. Testing with w=u_n now yields a₀(u_n,u_n)→0, contradicting coercivity and unit norm. This proves the uniform inverse without an assumed moving-domain resolvent estimate.

The actual total fields u_n solve a(u_n,w)=ℓ(w) for w∈V_n. Uniform boundedness and the same weak-limit argument give u_n⇀u∞, the unique limiting solution. Its inner component is zero because the load is only on S_T and the interior is nonresonant; its outer component is precisely the unit-plane scattering total field of B_R₂. Moreover u∞∈V_n for every n. Test the nth equation with e_n=u_n-u∞. The fixed continuous functionals ℓ and a(u∞,·) vanish on the weakly null sequence e_n in the limit; hence a(e_n,e_n)→0. Compactness of K and coercivity of a₀ imply ||e_n||_H→0. This is strong H¹ convergence, not merely convergence in measure of obstacles.

The same argument works for any T>R₂, or use the outgoing solution operator beyond one fixed sphere, proving the asserted local H¹ convergence throughout R³. On a fixed fluid collar of Γ_B, u_n^B solves the homogeneous PDE with homogeneous B trace and converges to zero in H¹. Boundary elliptic estimates with nested fixed collars give every higher Sobolev norm and then C^m convergence of its normal derivative on Γ_B. Since Q is fixed and finite-rank-complement smooth on smooth data, J(C_n)→0. For X=A the same strong H¹ limit is zero on the fixed shell Ω, so its shell mass tends to zero. A fixed sphere outside R₂ and ordinary boundary-to-far-field smoothness give full C^m(S²) far-field convergence for both X.

### 5.4 Source and endpoint accounting

For a smooth actual Dirichlet obstacle, zero extension of the total field satisfies, in distributions,

    L u_n^X=Σ_(all walls) (∂ν U_n^X)δ_wall.             (5.1)

Indeed Green integration on the fluid domain has outward fluid normal -ν; the zero trace removes the double-layer term and leaves the displayed positive solid-outward normal source. For a nonzero trace that term could not be removed. Strong H¹_loc convergence implies strong H^{-1}_loc convergence of L u_n^X, yielding the full limiting source (∂ν U_ballR₂)δ_S_R₂. This source is nonzero: vanishing of both value and normal derivative on the entire sphere would give U_ballR₂=0 in an exterior neighborhood by boundary Cauchy uniqueness, then everywhere by unique continuation, contradicting the fixed unit plane plus outgoing condition.

No individual signed source is set to zero by moments. In the limit the distributed ball-wall sources produce the remaining outer layer. The limiting obstacle C₀∪W has a nonempty bounded fluid region inside R₁, separated from infinity by W. Its exterior and those of the limiting full solids are disconnected. Filling all bounded fluid regions gives the same closed ball of radius R₂ for either full obstacle. Added balls remain distinct components at every finite stage; infinitely many positive volumes in a bounded set force their radii to approach zero along a subsequence, so the prefix minimum radius tends to zero. The reach of the whole smooth boundary is no larger than any added sphere's radius (its center has many equally nearest points on that sphere). Thus there is no uniform positive reach or finite component bound.

The zero-infimum conclusion follows for this finite-ball class. If every prefix J is positive, convergence to zero lets us inductively choose n_(j+1)>n_j with J(C_n_(j+1))≤J(C_n_j)/2. This selection proves a finite-batch descent, not an effective bound on its ball count and not descent at each intermediate prefix. If a finite prefix happens to have J=0, the exact old matching interface would supply a pair; this proof neither locates nor asserts such a prefix. This completes C.

## 6. An actual strictly decreasing path with positive limiting cost

We prove D constructively with radii chosen by genuine continuity estimates at each finite physical geometry. Begin with C₀, J₀>0. By (3.1), choose a remote point c* and a small closed neighborhood W̄₀ disjoint from all old solids on which

    Re(U₀v₀)≥2m>0,   |U₀|≥2u*>0.

Shrink W₀ if needed. Choose a unit vector e and a>0 so all c_n=c*+a2^{-n}e lie well inside W₀. Radii satisfying ε_n<a2^{-n}/16 give disjoint closures for all these balls. Their only possible center accumulation is c*.

Suppose the first n-1 balls have been chosen and put U=U_(C_(n-1)), v=v_(C_(n-1)). We will preserve positive product and nonzero U at ALL remaining centers. The compact set

    K_n={c*}∪{c_j:j>n}

is separated from the current solids and from c_n. At this fixed background, insertion at c_n has the exact expansion (2.5), now with a center-dependent finite O(ε²) constant. If Re(U(c_n)v(c_n))≥m, sufficiently small positive ε yields strict decrease, and the decrease tends to zero with ε.

It is essential to check the SELF-CONSISTENT adjoint after insertion. Let δz=Q(G_new-G_old), which tends to zero in every C^m on B by section2. First solve on the OLD domain the outgoing problem with B trace bar z_new and old C trace0. Its solution is

    vhat=v_old+E_D[bar(δz) on B, 0 on old C].

Then impose zero on the new sphere by exactly the same scaled Green single-layer solve (2.1), with vhat in place of U. This gives the unique actual v_new. Both terms tend to zero on K_n, with all fixed derivatives. In particular

    ||U_new-U_old||_(C⁰(K_n))+
    ||v_new-v_old||_(C⁰(K_n))→0.                         (6.1)

This explicitly retains the changed B trace; holding the old z fixed would not prove D.

Choose a summable sequence σ_n>0 so small that if the cumulative changes in both U and v at any point of W̄₀ are bounded by Σσ_n, then |U|≥u* and Re(Uv)≥m there. Such a bound follows from

    |Uv-U₀v₀|≤|U-U₀||v₀|+|U₀||v-v₀|+|U-U₀||v-v₀|,

using finite bounds on U₀,v₀ on W̄₀. At step n choose ε_n small enough that (6.1) is ≤σ_n, its radius obeys the separation rule, and

    0<J(C_(n-1))-J(C_n)<η2^{-n-1}.                      (6.2)

For c_n, the bounds required to start this step were preserved at every preceding step because c_n∈K_j for j<n. Thus induction is valid; no future-domain value is being assumed. We can additionally require ||G_new-G_old||_{C^m(B)} and the C^m differences of BOTH actual complete far fields to be at most 2^{-n} for every m≤n. These are finitely many conditions at the nth step, all attainable by reducing ε_n. Therefore every fixed-m sequence is Cauchy. Summing (6.2) gives J_n>J₀-η and strict descent, hence a positive limiting residual.

Finally apply (2.6) at this current background. Its constant may be large but is finite. Reduce ε_n further so the O_c(1) remainder is at most u*/(2ε_n). Since |U(c_n)|≥u*, the actual normal derivative on the newly inserted sphere has modulus at least u*/(2ε_n) at that stage. The radii tend to zero, so these maxima diverge. This reduction preserves every preceding inequality. All fields remain genuine physical solutions, not MFS fits or point sources.

The limiting closure has each sphere as an isolated boundary component, with infinitely many such components accumulating at c*. If it were a compact C¹ boundary, it would be a compact manifold. A manifold is locally connected and its connected components are open; compactness then implies finitely many components, contradicting these isolated spheres. Equivalently a single boundary chart at c* cannot contain infinitely many entire separated spheres accumulating at its center. This is a precise failed admissibility condition, while all finite prefixes are allowed. D is proved.

## 7. Rate, geometric cost, and what has not been constructed

Iterating the lower bound in (A1) and using log(1-3a)≥-6a for 0≤a<1/6 gives

    J_n≥J₀∏_(j<n)(1-3a_j)≥J₀ exp(-6Σ_(j<n)a_j).

The upper bound gives J_n≤J₀∏(1-a_j)≤J₀ exp(-Σa_j). These prove E's alternatives. The constants selecting a permitted ε depend on the whole CURRENT background, its inverse and its positive residual. The proof gives no lower bound on ε/R and cannot force Σa_j=∞ under a specified geometric budget.

If all added balls lie in a fixed bounded container and the whole boundary has reach≥r*>0, each added radius is at least r*. Disjoint volume then bounds their number by |container|/(4πr*³/3). If instead a positive pairwise component separation is imposed, center packing in the bounded container likewise permits only finitely many balls. Thus an infinite additive scheme cannot preserve either condition. The conservative finite scheme keeps J positive by (A1). The annular packing in C does yield arbitrary accuracy by finite batches, but explicitly loses component count/reach and closes the exterior in its limit. D supplies a separate actual bounded-support strict-descent sequence with positive limiting cost, even while old B traces and both output far fields remain bounded and Cauchy.

Neither construction supplies a finite-component nonlinear wall repair, a uniform inverse in a controlled admissible family, or an attained distinct zero. The absence of such an implication is not a proof of nonattainment for other controls. The old exact interface would still turn any actual zero into the desired special physical pair; it is not an all-class reduction. No statement here proves full-class uniqueness.

## 8. Hostile checks and dependency/contribution boundary

1. The backward coefficient is the actual nonzero residual identity (1.2), not an arbitrary complex phase chosen for the adjoint. The sign in (2.5) uses the solid-outward Green derivative and J=||z||²/2.
2. Both A and B physical problems are solved separately after each insertion. Nothing is continued through B or a common solid. Every old C component and its response remain.
3. The shell eigenspace and Q are fixed and complete throughout; projection is not silently varied or replaced by finite mode tests.
4. A bounded smooth Dirichlet obstacle has finitely many boundary components; every finite constructed geometry does. Infinite unions are used only for limits with explicitly failed original admissibility.
5. Section5 does not obtain resolvent convergence merely from volume convergence: its nested spaces, fixed limiting nonresonance, compact outgoing form and normalized approximate-null contradiction are the required proof.
6. Section6 is not the same sequence as section5. It proves that strict descent does not imply zero; section5 proves that the additive class nevertheless has zero infimum. There is no contradiction.
7. Phase036's different target-trace objective already had a common-ball descent argument; phase037 had a nonresonant apertured shielding limit. Those principles, classical single-layer theory, min-max, unique continuation and compact-form convergence are antecedents, not claimed discoveries. The new use is the full projected normal-response objective for arbitrary retained C and the finite-disjoint-ball-only class with the two precise endpoint outcomes.
8. Daners, 'Dirichlet problems on varying domains', JDE188(2003)591–624, DOI10.1016/S0022-0396(02)00105-5: Definition1.1 imposes weak-limit closure of zero-extended H₀¹ spaces and strong recovery; Theorem3.3 (1)-(3), under its real elliptic operator framework and common resolvent point, equates that convergence PLUS a uniform L² resolvent bound with strong H¹ resolvent convergence. Definitions, Theorem3.1 proof and Section9 proof through Corollary9.5 were read. Its exact operator framework is not imported for the complex outgoing DtN problem. Section5 proves the needed version directly, including uniform inverse; the reference is contextual only.

All calculations are exact analytical arguments. No finite numerical residual, optimizer or executable arithmetic certificate is used as proof. Original formalization remains NOT_COVERED. The first unproved terminal arrow is an exact legal zero within a controlled finite-component class, or a full-class uniqueness argument; the presented descent and zero infimum do not supply it.
