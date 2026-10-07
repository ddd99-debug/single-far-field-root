# C084 complete proof with exact carrying dependencies

## Binding and scope guide

Part I proof is the complete R4 v3 proof; its historical header references statement v2, which is byte-identical to statement v3. Part II proof is the complete R3 v2 proof. Part III is the lead complete proof with nonauthor review clarifications. The appended complete old059 statement/proof supplies the full rotational chamber and fixed-obstacle foundation used by Part I. The complete B4 foundation supplies the smooth original-wall/Rellich facts used by Part II. C033 is method provenance in Part II; the needed signed-source argument is reproduced directly, and no exposed-angle theorem or contact reduction is used. No old verdict substitutes for proof.

The old059 source-extension identity, whose preceding context concerns Helmholtz fields, is used ONLY for homogeneous Helmholtz w; arbitrary smooth w would additionally have a volume term. No parameter-analyticity or uniform moving-geometry conclusion in that old appendix is needed. All selected new assertions are proved in the three proof modules below; appended material is dependency text, not an enlargement of the selected new theorem.

## Proof module I

# Complete author proof of STATEMENT_v2(A)-(C)

## 0. Hypotheses, dependencies, and novelty boundary

The original actual response U=p+s, its fixed smooth boundary regularity, outgoing Green representation, Rellich implication and interior analytic continuation are the standard fixed-obstacle foundations proved in full in `phase_059/P.md`, final appendix F; that exact full proof was read. The same file sections1-3 proves the full-chamber finite annihilator and incident-axis necessity. Those are reused dependencies, not new discoveries. The new implication is finite exact azimuthal response => actual original obstacle symmetry. A complete argument is given below, including the reused steps needed to identify its scope.

Analytic continuation means continuation of a function already defined on the ACTUAL connected exterior G_D. A Helmholtz solution is real analytic there: exp(kt)w(x) is harmonic in one more real variable, and harmonic mean-value derivative estimates imply local analyticity. Thus an interior identity propagates along overlapping balls. We never evaluate U in D and never zero-extend a differentiated field as a homogeneous solution.

Every fixed angular derivative of an outgoing smooth field has the full expansion

    L^j s(o+r theta)=exp(ikr)/r A_j(theta)+O(r^-2),

uniformly with any fixed number of angular derivatives. This follows by differentiating the exterior Green representation on a fixed enclosing sphere; BOTH its value and normal density occur. L differentiates angle at fixed r, so its growing Cartesian coefficients do not lose decay. The amplitudes are real analytic in theta, as follows from the compact-boundary exponential kernel representation. A zero full far field implies an outgoing field is zero outside the sphere by its full spherical expansion, then zero on its actual connected domain. These are precisely the foundation uses below.

## 1. Global identity and unchanged incidence

Euclidean rotations commute with the Laplacian. Equivalently, the first derivatives of b(x)=a cross(x-o) form a constant skew matrix, giving [Delta,L]=0. Hence P_J(L)U is a Helmholtz solution on G_D, even when rotating a point would leave G_D. It is a local differential expression, not evaluation at that rotated point. Its assumed open zero implies

    P_J(L)U=0 throughout G_D.                                      (1)

If d is not parallel to a, beta(x)=[a cross(x-o)] dot d is a nonzero linear form. Induction gives

    P_J(L)p = p times a polynomial whose top homogeneous term
              is (ik beta(x))^(2J+1).

Indeed L acting on a polynomial preserves degree whereas the derivative of p multiplies by ik beta and raises degree. On a ray where beta is nonzero the magnitude grows as r^(2J+1). By the outgoing expansion P_J(L)s=O(r^-1), contradicting (1). Therefore d=+a or -a, and Lp=0. The original plane was never replaced or renormalized.

## 2. Exact spectral projectors in the actual exterior

For m in {-J,...,J}, define the Lagrange polynomial

    Pi_m(z)=product_(n=-J,...,J; n!=m) (z-in)/(im-in),
    v_m=Pi_m(L)U.

Elementary polynomial division and (1) give

    U=sum_m v_m,       Lv_m=im v_m.                                (2)

Every v_m solves Helmholtz on G_D. For m!=0, v_m=Pi_m(L)s is outgoing because Pi_m(0)=0. For m=0, v_0=p+Pi_0(L)s. All are smooth to every physical boundary component. This is the exact decomposition of the actual field under (1), not a finite approximation to a general response.

The projectors v_m are globally defined Cartesian differential expressions on the ACTUAL exterior, including the rotation axis. No choice of azimuth, evaluation through a solid, or global orbit completion is used. For any interior point, a sufficiently short rotation segment remains in G_D, and (2) gives v_m(R_t x)=exp(imt)v_m(x) along that segment. This local identity is all the flow algebra requires.

We discard indices for which v_m is identically zero on G_D. The index0 is not discarded because v_0=p+O(r^-1). Let M>=0 be the largest retained positive index, or0 if none, and N>=0 the largest absolute value of a retained negative index, or0 if none. Coefficients between -N and M may be zero. These ACTUAL extreme degrees are used in every resultant below; padding by an identically zero outer coefficient would create a false resultant and is not allowed.

## 3. A transverse physical zero wall gives a global resultant identity

Suppose there is a point x0 in boundary(D) with b(x0) dot nu_D(x0)!=0. Necessarily x0 is off ell. On a small smooth wall patch S the same transversality holds. The total field is zero on this entire patch.

First handle M=N=0. Then LU=0, and the one-sided flow of b takes S into an open fluid set. U is constant along each such orbit and has zero wall limit; hence U vanishes on an open part of G_D. Analytic continuation contradicts U=p+O(r^-1). Thus a transverse patch is impossible in this case.

Now M+N>0. For x in G_D define ordinary complex polynomials in an independent variable z:

    F_x(z)=sum_(m=-N)^M v_m(x) z^(m+N),
    H_x(z)=sum_(m=-N)^M conjugate(v_m(x)) z^(M-m).     (4)

Both have degree at most K=M+N. Define R(x) to be their Sylvester resultant using degree K for both. It is a polynomial in their coefficients, so it is real analytic on G_D and smooth from the fluid side at S. It satisfies LR=0. Here is the full algebra, avoiding any global azimuth section. On every short fluid rotation segment, (2) gives

    F_(R_t x)(z)=exp(-iNt) F_x(exp(it)z),
    H_(R_t x)(z)=exp(-iMt) H_x(exp(it)z).

For two degree-K polynomials, multiplying them by scalars alpha,beta multiplies their resultant by alpha^K beta^K, while replacing z by lambda z in both multiplies it by lambda^(K^2). These identities follow directly from the determinant or from the products of root differences, and extend polynomially to coefficient specializations with degree drops. In the displayed flow, the scalar factor exp(-i(N+M)Kt)=exp(-iK^2 t) exactly cancels the variable factor exp(iK^2 t). Thus R(R_t x)=R(x) locally, proving LR=0 throughout G_D. The elementary resultant property needed is: two degree-K polynomials with nonzero leading coefficients have resultant zero iff they have a common complex root; if their coefficients specialize to polynomials having a common finite root, their Sylvester resultant is zero even if a leading coefficient drops. This follows from the Sylvester map (A,B) -> A F+B H and ordinary polynomial division (or Bezout's Euclidean algorithm).

At x in S the number z=1 is a common root of F_x and H_x: their values there are U(x) and conjugate(U(x)), respectively. Thus R=0 on S.

The map (y,t) -> R_t y from S times a sufficiently small one-sided t interval into the fluid is a local diffeomorphism, since b is transverse to S. LR=0 and the continuous wall trace show R(R_t y)=R(y)=0. Its image contains a nonempty open subset of G_D. The real-analytic identity theorem on the ACTUAL connected exterior therefore gives

    R=0 throughout G_D.                                           (5)

This step uses the true physical zero wall, not a guessed auxiliary wall. It does not assume the wall analytic, does not divide by its normal derivative, and includes singular Cauchy zeros automatically.

## 4. Exterior angular amplitudes and a controllable radial phase

The physical outgoing expansion, after each fixed polynomial projector, gives for every unit vector theta,

    v_0(o+r theta)=p(o+r theta)+exp(ikr)/r a_0(theta)+O(r^-2),
    v_m(o+r theta)=exp(ikr)/r a_m(theta)+O(r^-2), m!=0.             (6)

Every a_m is real analytic on S^2. If a retained nonzero m had a_m identically zero, Rellich would make v_m identically zero on G_D, contrary to retention. A nonzero real-analytic function on the connected sphere cannot vanish on an open set. Select one direction theta different from d for which a_M(theta)!=0 whenever M>0 and a_-N(theta)!=0 whenever N>0. The complements of their zero sets are open and dense, so this simultaneous choice is possible. The actual plane along this ray is exactly

    p(o+r theta)=exp(ik o dot d) exp(ik r theta dot d).

The direction theta is fixed below. No transformation of the incident amplitude has occurred.

Divide all v_m(o+r theta) by p(o+r theta) at this fixed theta, and put

    eta(r)=exp(ikr)/p(r,theta),  |eta(r)|=1,
    c_0(r)=1+O(r^-1),
    c_m(r)=eta(r) a_m/r+O(r^-2), m!=0.                            (7)

The angular value theta is fixed for the rest of the proof. Since 1-theta dot d>0, eta(r)=exp(ik r(1-theta dot d)-ik o dot d) runs periodically through every unit complex phase as r grows. Thus any desired eta_* on the unit circle is attained along an unbounded sequence r_j. Multiplying F by p^-1 and H by conjugate(p)^-1 leaves their common roots unchanged. Their two Laurent equations at any nonzero common root are

    sum c_m(r) z^m=0,
    sum conjugate(c_m(r)) z^-m=0.                               (8)

For all sufficiently large r the leading coefficients of the ordinary polynomials in (4) are nonzero: an actual nonzero extreme has the nonzero leading amplitude in (6), and a zero extreme means v0~p. Their constant coefficients are likewise nonzero. Thus (5) supplies a genuine finite nonzero common root for EVERY sufficiently large r. Roots at zero due to arbitrary degree padding or roots at infinity due to a vanished leading coefficient are absent here.

## 5. Complete hostile analysis of the common roots

Fix a unit eta_* and choose r_j -> infinity with eta(r_j)=eta_*. For each j choose a common nonzero root z_j supplied by (5). On any compact annulus 0<epsilon<=|z|<=epsilon^-1 the first Laurent polynomial in (8) converges uniformly to1 by (7). Consequently, after passing to a subsequence, either |z_j|->infinity or |z_j|->0. These include the off-unit-circle roots; they are not discarded.

### 5a. Roots tending to infinity

If M=0, every nonconstant term of the first equation (8) tends to zero when |z_j|->infinity, contradicting c0->1. Hence M>0. Uniformly for |z|->infinity, the finitely many nonzero-index terms in that equation obey

    sum_(m!=0) c_m z^m = c_M z^M(1+o(1)),

because c_M=(eta_* a_M/r_j)(1+O(r_j^-1)), every ratio c_m/c_M with m!=0 is bounded, and z^{m-M}->0 for m<M with m!=0. It follows from the first equation that

    z_j^M/r_j -> -eta_*^-1/a_M.                                 (9)

The second equation has largest positive exponent N. If N=0 it cannot vanish at infinity. Otherwise the same finite-degree argument gives

    z_j^N/r_j -> -eta_*/conjugate(a_-N).                         (10)

Taking absolute values of (9)-(10) shows M=N: if they differed, |z_j|^{M-N} would tend to a finite nonzero number while |z_j|->infinity. Write their common value q>0. Comparing the complex limits gives the necessary exceptional-phase relation

    eta_*^2=conjugate(a_-q)/a_q.                                (11)

### 5b. Roots tending to zero

Apply the preceding argument to w_j=1/z_j and interchange the positive/negative extremes. Such roots require N>0, M>0 and M=N=q. Their necessary relation is

    eta_*^2=conjugate(a_q)/a_-q.                                (12)

Equivalently the two limits are z_j^-N/r_j -> -eta_*^-1/a_-N and z_j^-M/r_j -> -eta_*/conjugate(a_M). All finite coefficients and all inverse powers have been retained.

If M!=N, no common-root subsequence is possible for any phase. If M=N=q, choose eta_* on the unit circle so that its square differs from BOTH fixed numbers in (11)-(12). There are at most four prohibited eta_* values, and often none when the right-hand sides do not have modulus1. For that permitted phase neither root escape is possible. In all cases this contradicts the common root required for each r_j.

Thus a transverse physical boundary patch is impossible whenever (1) holds. Notice why a bare resultant would have been insufficient: common reciprocal roots may lie off the unit circle, but (9)-(12) show that the actual outgoing radial phase prevents their persistence at all large radii.

## 6. From tangency of the entire wall to actual obstacle symmetry

We have shown b dot nu_D=0 on all of boundary(D). At points on ell, b=0 so this statement is automatic. The smooth vector field b is tangent to the compact smooth boundary manifold. Its global flow R_t therefore preserves that manifold: solve the restricted smooth ODE on the compact manifold and use uniqueness of the ambient ODE. An orbit beginning inside D cannot leave D, since a first boundary hit followed backward by the same boundary-preserving flow would put its initial point on the boundary. Reversing time gives R_t D=D for every t. This works with every original component and topology and needs no finite intersection decomposition.

The already established alignment Lp=0 means U(R_t x) solves the same actual exterior Dirichlet problem with the same coefficient-one plane and outgoing remainder. Exterior uniqueness gives U(R_t x)=U(x), hence LU=0 throughout G_D. This proves A, including J=0. No prior assertion that a rotational differential operator preserves the physical boundary was made; that preservation is a conclusion.

## 7. Exact whole-chamber dependency and direct original-pair use

The full phase059 statement A and proof sections1-3 were read. The exact part used is: for a nonempty bounded connected smooth rotational Omega in G_D with U smooth and zero on its entire boundary, put R_perp=sup_Omega|a cross(x-o)| and J=floor(k R_perp). Then P_J(L)U=0 throughout G_D. It assumes neither simple spectrum nor a single chosen eigenmode. Its proof is as follows. The full Dirichlet k^2 eigenspace is finite dimensional by compact H_0^1(Omega)->L2(Omega). Rotations act unitarily on it, so its generator has eigenvalues im with integer m. For a corresponding eigenfield v,

    m^2||v||_2^2=||Lv||_2^2 <= R_perp^2||grad v||_2^2
                            = k^2 R_perp^2||v||_2^2.

Hence |m|<=J and P_J annihilates the ENTIRE space. U restricted to Omega belongs to this space by its whole Dirichlet trace and Green's identity. P_J(L)U is then zero on Omega and continues in the actual connected G_D as in section1. This recalls the carrying argument, not a new proof of a substitute finite-mode problem. Applying new A gives B with no eigenspace multiplicity qualification.

For C, suppose first that the actual U_D1 were zero on the whole boundary(B). The full shell Omega=B minus closure(A) lies in G_D1 and is disjoint from C. U_D1 is zero on both boundary(A) and boundary(B), with the requisite smoothness. Thus B forces d parallel to a and D1 invariant under every R_t. Since A itself is invariant and closure(C) is disjoint from closure(B),

    C=D1 minus closure(A).

Applying R_t gives R_t C=C. This contradicts either of the two alternatives assumed in C. The continuous nonzero trace on the compact smooth boundary(B) therefore has a strictly positive L2 norm.

If the two full complex far fields were equal, their outgoing difference would vanish outside a large sphere by Rellich. Because D1 is contained in D2 and the actual exterior G_D2 is connected, continuation gives U_D1=U_D2 on all G_D2. The exterior trace on boundary(B) would then be zero, a contradiction. C has nowhere been filled, removed, made source free, or replaced by a ball. No field was evaluated in C or in the inaccessible interior of either obstacle. The entire original pair remains the subject of the argument.

## 8. Sources, caps, scope, and reproducibility

For any smooth exterior homogeneous Helmholtz solution w, satisfying (Delta+k^2)w=0 in the exterior and having boundary trace g, zero extension through a physical obstacle has, for compactly supported test psi, the complete signed source

    <(Delta+k^2)w_ext,psi>
       =integral_boundary(D) [partial_nuD w psi - g partial_nuD psi].

The actual U has g=0 and retains its normal layer on EVERY component, including C. The differentiated v_m generally have nonzero boundary values, so their double-layer terms would remain if extended. No extension is used in the proof. Both Cauchy densities also remain in the exterior Green representation used for (6). The chamber step uses all boundary(A) and boundary(B), with no artificial cap omitted. The argument has no hidden common-fluid comparison and asserts no equality outside the actual domains where Rellich plus connectedness justify it. On an exterior truncation sphere the physical relation remains (partial_r-Lambda_out)U=(partial_r-Lambda_out)p; the oscillating factor eta in (7) is exactly this unchanged nonhomogeneous incidence.

This is a new scoped restriction on an actual original response and on the specified original-pair class. It neither realizes a non-diagonal same-data pair nor proves uniqueness for arbitrary geometry. The first open original arrow is exclusion or realization of a second complete zero wall when no exact rotational-chamber annihilator is available (including the still-unresolved aligned fully rotational case).

Reproduce analytically by checking the projectors (2), the invariant boundary-to-resultant propagation (4)-(5), and both extreme-root asymptotics (9)-(12). `exact_polynomial_tests.py` supplies exact rational-arithmetic hostile tests, including a case where the resultant vanishes solely because of off-unit-circle roots. The tests illustrate the algebra and do not replace the all-degree proof. No verifier has been called by R4, and no independent acceptance is asserted.


## Proof module II

# Proof of filled-component recombination for the original physical pair

## Dependency boundary and objects

The theorem in STATEMENT_v2.md is the complete selected statement. All fields below belong to the hypothetical original same-data pair or to obstacles explicitly constructed from it. No candidate wall or field is assumed realized without its construction. The original full-class problem remains unresolved.

The exact local input read is data/c018_original/C018_NATIVE_LEAD_001.md. The full current USER_ATTACHMENT and the exact staged C033_P.md were read. C033's no-transverse-contact reduction is not assumed in this proof. Its physical open-gluing and signed-source techniques are antecedents. Version 2 uses the original connected exteriors and first exits from the artificial enclosures to prove all newly constructed exterior connectivity; it does not require an additional Jordan-separation or solid-collar theorem. C033's exposed-contact restrictions, rational angles and finite-order argument are not needed. The complete staged B4_CARRYING_FOUNDATIONS.md supplies local smooth Dirichlet regularity, Lipschitz zero extensions and the constant-coefficient Rellich/continuation statements; the portions used are restated below. No historical accepted verdict is a premise.

The ordinary smooth tools used are: a compact set contained in an open set admits a compactly supported smooth cutoff equal to one on a neighborhood of the compact set; a smooth real-valued function on R^3 has a regular value in every nonempty interval of values after removing its measure-zero set of critical values; the inverse function theorem makes a compact regular level a smooth compact surface. The latter is the standard scalar Sard theorem, with domain dimension three, target dimension one and C-infinity regularity. These tools only produce artificial enclosures; their boundaries are not physical walls or asserted zero surfaces.

## Lemma 1. Finite complete original material components

For an admissible D, there are finitely many connected material components, their closures are mutually disjoint, and the boundary of each is a union of complete connected components of boundary(D). Each material component has its inherited one-sided C-infinity boundary. The proof below does not require connectedness of an individual material boundary or of an individual component's exterior.

Proof. A compact smooth boundary manifold has finitely many connected components: manifold components are open, so compactness supplies a finite subcover of the cover by its components. At each original boundary point a sufficiently small one-sided chart has a connected interior half-chart. This half-chart belongs to exactly one component of D. The assignment is locally constant along boundary(D), hence constant on each complete connected boundary component.

Every nonempty bounded open component C of D has a boundary point. Its boundary lies in boundary(D): a small ball contained in D at any putative boundary point inside D would be connected, meet C and hence belong to C, a contradiction. At a point of boundary(C), the original interior half-chart meets C and belongs to C. Consequently at least one complete connected original boundary component is assigned to C. Distinct C cannot receive the same boundary component, so there are finitely many material components. The same chart argument shows that the entire boundary of C is exactly a union of assigned original boundary components and inherits their smooth one-sided charts.

If two distinct material closures met, the common point could not lie in D by the preceding ball argument and would lie on boundary(D). Its connected interior half-chart would meet both components and make them identical. Thus all distinct closures are disjoint. They are compact and finite in number, so their mutual distances are positive. Connectedness of every material closure follows from connectedness of the material component itself. The empty obstacle has no components and satisfies these finite-family assertions vacuously. QED.

## Lemma 2. Finite compact filled components without intersection regularity

Let F=closure(D_1) union closure(D_2), and E be the unbounded component of R^3\F. Put K=R^3\E. Then K is compact and has finitely many connected components. Each bounded component H of R^3\F has closure contained in a single component of K and has nonempty boundary contained in F. Each component of K contains the closure of at least one complete original material component.

Proof. Outside a ball containing F, the common fluid is connected and belongs to E. Thus K is bounded; it is closed because E is open. There are finitely many original material closures by Lemma 1. Their finite union F therefore has finitely many connected components, even if opposite original walls have infinitely many intersections.

Every component H of the open set R^3\F is open. To check that boundary(H) subset F, take a putative boundary point outside F. A sufficiently small ball around it is disjoint from F and connected. Because it meets H, it lies in that same open component and puts the alleged boundary point in H, a contradiction. A bounded nonempty H has nonempty boundary. Its closure is connected and is contained in K when H is not E. Thus closure(H) meets F and lies in one component of K.

Every point of K either lies in F or in one of these bounded H. In the first case its K-component contains an F-component and hence an original material closure. In the second case closure(H) connects it to an F-point and hence to such a closure. Distinct components of K cannot contain the same connected original closure. There are finitely many such closures, so there are finitely many K-components, at most their number. Components of a compact set are closed and hence compact. Distinct members of this now FINITE family have positive distance. This argument does not assume finitely many H, finite perimeter of K, local connectedness of K, or finite decomposition of the wall intersections. QED.

Write these components as K_alpha. Every original material closure lies in one K_alpha by connectedness. Define F_alpha=F intersect K_alpha and D_{j,alpha}=D_j intersect K_alpha. F_alpha is the finite union of the complete original closures assigned to that component, and D_{j,alpha} is the corresponding union of complete open components. In particular D_{j,alpha} is open; its notation as intersection with a closed set does not create a partial material component.

## Lemma 3. Each filled component is itself filled; smooth enclosures exist

For each alpha, R^3\K_alpha is connected, and K_alpha is precisely the complement of the unbounded component of R^3\F_alpha. There are bounded smooth open enclosures B_alpha, with K_alpha compactly contained in B_alpha, whose closures are mutually disjoint and whose complete boundaries lie in E.

Proof. Suppose R^3\K_alpha had a bounded component V. Its boundary is contained in K_alpha by the same open-component argument as above. The connected unbounded set E lies in the unbounded component of R^3\K_alpha, so V is disjoint from E and therefore contained in K. The connected closure(V) is contained in K, meets K_alpha along its nonempty boundary, and contains a point outside K_alpha. This contradicts maximal connectedness of K_alpha. Thus the complement is connected.

If x belongs to K_alpha\F_alpha, it lies in a bounded original common-fluid component H. Its closure lies in K_alpha and its boundary is contained in F_alpha. It is a component of R^3\F_alpha as well: it is connected and open there, and closed relative to that complement because its boundary is in F_alpha. Consequently x cannot join infinity in R^3\F_alpha. On the other hand every point outside K_alpha can join infinity in the connected open set R^3\K_alpha, which avoids F_alpha. Hence the filled hull of F_alpha is exactly K_alpha.

Choose pairwise closure-disjoint bounded open neighborhoods N_alpha of the finitely many positively separated compacts K_alpha. Choose chi_alpha in C_c^infinity(N_alpha), with 0<=chi_alpha<=1, equal to one on a neighborhood of K_alpha. For a regular value t_alpha in (0,1), the open superlevel set {chi_alpha>t_alpha} is bounded with smooth compact boundary, contains K_alpha in its interior, and has closure in N_alpha. The connected K_alpha lies in a single component of this superlevel set; use that component for B_alpha. Its boundary is a union of components of the compact regular level, so is smooth and compact. Its closure is disjoint from all other B_beta closures. No point of boundary(B_alpha) belongs to K_alpha, since chi_alpha=1 near K_alpha, or to any other K_beta, since B_alpha is inside N_alpha. Hence the WHOLE artificial boundary lies in E. A neighborhood of that boundary also lies in E by compactness. Possible holes in B_alpha do not affect any subsequent argument. QED.

## Lemma 4. Full physical recombination on an open cover

The fields of the original pair agree on E. For every selection sigma, the material D_sigma in the statement is admissible, and its physical field is obtained by the stated open gluing.

Proof. The difference of the original scattered fields is outgoing outside a sphere and has zero full far field. In its outgoing spherical harmonic expansion every coefficient is a nonzero fixed normalization factor times the corresponding far-field coefficient. Thus every coefficient vanishes and the difference is zero outside that sphere. Constant-coefficient Helmholtz solutions are real analytic in their true domains, so continuation on the connected E gives U_1=U_2 there. This says nothing about a bounded H. These are precisely the Rellich/continuation facts in the staged B4 carrying foundations F2-F3; no equality on H is assumed.

D_sigma is a finite union of selected COMPLETE original smooth solids. Within each K_alpha they all come from one original obstacle, so their closures are disjoint by Lemma 1. Across different K_alpha their closures are positively separated by Lemma 2. Thus D_sigma is bounded, open and one-sided C-infinity, allowing a temporarily empty material choice. Its exterior connectivity is proved directly below, using only the ORIGINAL connected exteriors.

Put G_sigma=R^3\closure(D_sigma). Its following sets form an open cover:

    E, and B_alpha intersect G_{sigma_alpha} for alpha=1,...,N.

Indeed E avoids both original solids and is contained in G_sigma. A point of B_alpha intersect G_{sigma_alpha} avoids all selected material in K_alpha and, by disjoint enclosures, all selected material in other components. Conversely a point of G_sigma outside E belongs to a unique K_alpha. Since it avoids the selected original closures there, it belongs to G_{sigma_alpha} and hence to the indicated cover member. This argument also covers points on an unselected original wall: the selected original field is used only when that point lies in its true open exterior.

The same geometry proves G_sigma connected without regularity of K_alpha. If x belongs to G_sigma outside E, then x belongs to K_alpha compactly contained in B_alpha for one alpha and to the connected original exterior G_{sigma_alpha}. Choose a continuous path in that original exterior from x to a point outside closure(B_alpha). Let t_0 be its first exit time from B_alpha. For t<t_0 the path is in B_alpha intersect G_{sigma_alpha}, hence in G_sigma; at t_0 it lies on boundary(B_alpha), which is contained in E. Concatenate this initial segment with a path inside connected E to a common far point. Points already in E need only the latter path. Thus every exterior point reaches E, proving G_sigma path connected. This includes every retained hidden pocket and every possible hole of an artificial enclosure; none is omitted.

On E define F_sigma to be their common field. On B_alpha intersect G_{sigma_alpha} define it to be the actual U_{sigma_alpha}. Enclosures are mutually disjoint, and every other overlap lies in E, where the fields coincide on an OPEN SET. Thus all derivatives, in particular value and the SAME-ORIENTED normal derivative across any artificial interface, agree. The fields glue to one smooth homogeneous Helmholtz solution on ALL of G_sigma. This is open gluing, not gluing zero traces alone.

Every selected complete material boundary lies inside its corresponding B_alpha. In a complete exterior collar the glued field is the corresponding original U_j. Its entire Dirichlet trace is therefore zero, and its physical normal derivative is the original q_j. At infinity F_sigma equals the original U_1=p+u_1^s. Thus F_sigma-p is outgoing and has the same entire complex far-field function, with unchanged coefficient-one p, k and d.

This explicit solution is the actual direct scattering field. For completeness, the difference between two such solutions would be outgoing with zero full Dirichlet trace. The imaginary part of the Green identity on the exterior truncated by a sphere has zero inner-wall contribution and, in the radiation limit, outer contribution k times the squared L2 norm of the far field. It is zero, so the far field is zero; Rellich and continuation in connected G_sigma give zero difference. No interior-eigenvalue condition was used.

We now remove the temporarily allowed empty choice whenever either original obstacle is nonempty. If a constructed D_sigma were empty, its constructed total would be an entire Helmholtz field p+s with s entire and outgoing. The same imaginary Green identity on a ball, with no inner boundary, forces s to have zero far field, and Rellich/continuation gives s=0. Thus F_sigma=p and its common far field is zero. Each original scattered field then has zero far field and vanishes throughout connected G_j, so U_j=p there. But p(x)=exp(ik x dot d) is nowhere zero on real space and cannot have zero trace on the boundary of any nonempty bounded original obstacle. This contradicts the assumed nonempty original member. Hence every hybrid is nonempty in that case. If both original obstacles are empty and the convention permits that object, the construction consists of the single empty obstacle and is trivial. The theorem therefore respects a convention that admissible obstacles must be nonempty.

Let m be the number of components with D_{1,alpha} unequal to D_{2,alpha}. Two choice strings differing on one of these components yield different material there, since the K_alpha are disjoint. Equal local configurations contribute no choice. Hence exactly 2^m distinct D_sigma are obtained. QED.

## Lemma 5. Reduction to one differing filled component with background retained

For any active alpha, the original D_1 and D^(alpha)=D_{2,alpha} union C_alpha form the pair stated in assertion 3, and their filled union is exactly K_alpha union closure(C_alpha).

Proof. Lemma 4 gives D^(alpha), its physical field and data. It is distinct from D_1 by the active assumption. The material in every other original K_beta is exactly D_{1,beta} in BOTH new members; all those components are retained with their actual physical boundary conditions.

Let C=C_alpha and F'=closure(D_1) union closure(D^(alpha))=F_alpha union closure(C). The set closure(C) is a finite union of original smooth-solid closures, mutually separated and separated from K_alpha. The complement T'=R^3\(K_alpha union closure(C)) is connected by a first-exit argument in an ORIGINAL exterior. It contains E. If x belongs to T' outside E, it lies in some K_beta with beta unequal to alpha. Since all of D_{1,beta} is retained in C and all other original D_1 components lie in other K-components, x belongs to G_1. Follow a path in connected G_1 until its first exit from B_beta. Before that exit it avoids C because the only C material in B_beta is D_{1,beta}; it also avoids K_alpha because the enclosures are disjoint. The exit lies on boundary(B_beta) subset E. Concatenating a path in E shows that every point of T' joins the common far region in T'. Thus T' is connected, lies in R^3\F', and is contained in its unbounded component E'. No collar or boundary regularity of K_alpha is used.

No point of F' belongs to E'. Every point of K_alpha\F_alpha lies in a bounded component H of R^3\F_alpha whose whole boundary lies in F_alpha, as proved in Lemma 3. Such an H is disjoint from closure(C); it remains a bounded component of R^3\F' and cannot reach E'. Therefore

    E'=R^3\(K_alpha union closure(C)).

The right-hand complement is connected by the preceding argument, so no other component is hidden in this assertion. The compact filled union is exactly K_alpha union closure(C). Its connected components are K_alpha and the separated individual C closures. Only on K_alpha do the two new material configurations differ. This retains any unchanged/shared original component inside K_alpha too; those are not removed by naming K_alpha active.

If a distinct original pair exists, at least one alpha is active and this construction supplies a distinct pair in the asserted one-active-filled-component class. Conversely that class is a subclass of the original class. Hence uniqueness for it, with arbitrary actual background C and its sources kept, is equivalent to full uniqueness. The proof never constructs a first pair without the hypothetical pair premise. QED.

## Lemma 6. Every old hidden pocket is retained whole

Let H be any bounded component of G_1 intersect G_2. It lies wholly in one K_alpha and is contained in both original exteriors. Since every selected material point belongs to D_1 union D_2, H misses every selected closure as well: more explicitly, H is open and avoids closure(D_1) union closure(D_2), which contains closure(D_sigma). Hence H subset G_sigma and H intersect G_sigma=H. On all of H the open-cover construction chooses U_{sigma_alpha}. Its actual value and derivative are retained, whether or not it agrees with the other original field there. Also boundary(D_sigma) is a union of original boundaries, so boundary(D_sigma) intersect H is empty.

Thus the construction has COVER and is an actual pure selection, but no disagreement pocket is cut into two retained components. This remains true for every nonendpoint hybrid when m>=2. The construction does not supply a maximal new face inside H or C083-E's actual split premise. This is a theorem about the automatic operation just proved, not a claim that no other complete zero-wall candidate could ever exist. QED.

## Lemma 7. Complete localized source differences

The original zero extensions W_j are locally Lipschitz and satisfy

    L W_j=q_j dS_Gamma_j,
    q_j=partial_{nu_j} U_j,

where the normal points from material into fluid. These exact facts are carried by B4 foundations F1 and the full signed-source argument in C033. Here is the sign check: when the exterior equation is integrated against a compact test, the exterior-domain outward normal at its inner wall is -nu_j. Since the value trace is zero, Green's identity leaves +q_j times the test. There is no value-jump/double-layer term for an ORIGINAL physical zero extension. Smooth exterior regularity gives bounded local first derivatives, and zero trace makes the first weak derivatives equal the exterior derivatives extended by zero; this proves the local Lipschitz assertion. No homogeneous extension through material is claimed.

Choose smooth eta_alpha compactly supported in B_alpha, equal to one on a neighborhood of K_alpha. Set

    w_alpha=eta_alpha (W_2-W_1).

Since W_2-W_1 is identically zero on E, w_alpha equals that difference on K_alpha and is zero elsewhere, independently of eta_alpha. It is compactly supported and Lipschitz. The derivatives of eta_alpha are supported outside K, entirely in E where the difference and every derivative vanish. Thus the distributional product rule has no cross terms, and

    Lw_alpha=eta_alpha(LW_2-LW_1)
      =q_2 dS_(Gamma_2 intersect K_alpha)
        -q_1 dS_(Gamma_1 intersect K_alpha).

Each surface set is a union of COMPLETE original boundary components, because their full solid closures were assigned to K_alpha. Genuine common-wall sources are combined with their actual signs and are not individually erased. The identity W_sigma=W_1+sum_(sigma_alpha=2)w_alpha follows on E and on every K_alpha from the already-constructed actual field, hence globally by continuity. Applying L retains all unchanged sources.

For clarity, inside K_alpha the compact difference has the following true-domain values:

| Open region | W_2-W_1 |
|---|---|
| D_1 intersect D_2 | 0 |
| D_1 intersect G_2 | U_2 |
| D_2 intersect G_1 | -U_1 |
| a common-fluid component H | U_2-U_1 |

Joint-wall points are covered by continuity of the original zero extensions. Both the value and same-oriented normal derivative of U_2-U_1 on any cap inside H remain in w_alpha. No integration over an incomplete boundary of H, no deletion of a cap and no evaluation of U_j inside D_j occurs. The enclosing artificial boundaries lie entirely in E, where BOTH the difference and its normal derivative vanish. The outer-sphere nonhomogeneous incidence is retained by F_sigma=U_1 near infinity; equivalently (partial_r-Lambda_out)F_sigma=(partial_r-Lambda_out)p on such a sphere, with Lambda_out the exterior outgoing Dirichlet-to-Neumann operator there. Only the difference cancels that incident term.

If local material configurations differ, their regular-open one-sided geometry gives a nonempty open set of either D_{2,alpha}\closure(D_{1,alpha}) or the reverse difference. To justify this point, a difference point on the other boundary has an original exterior half-chart, and the first open material contains a smaller ball about it; their intersection contains an open strict difference. On that strict difference w_alpha is plus or minus an actual U_j. Such a field cannot vanish on any open subset of its connected exterior: continuation would make it identically zero, whereas U_j=p+O(1/|x|) is nonzero along a sufficiently distant sequence. Thus w_alpha is nonzero. If Lw_alpha were zero, interior elliptic regularity and analyticity would make this compactly supported weak solution an entire analytic Helmholtz field; its exterior zero open set would force it to vanish everywhere. Hence Lw_alpha is also nonzero.

Finally, for every entire Helmholtz test v choose a smooth cutoff equal to one near support(w_alpha). Distributional integration by parts moves L to v on that neighborhood and gives <Lw_alpha,v>=0. This exact identity is automatic for a compact field. The significant prior step is that w_alpha was proved to be the difference of two actual physical obstacles after one-component replacement; no inference from vanishing moments to vanishing source is made. QED.

## Main scoped theorem

The complete theorem is exactly STATEMENT_v2.md. Lemmas 1-3 prove its geometry, Lemma 4 its physical construction, Lemma 5 its full-class one-active-component reduction, Lemma 6 its limitation concerning original hidden pockets, and Lemma 7 all source and Cauchy assertions. These prove the selected statement without a pre-assumed candidate WALL, without excluding transverse contacts and without finite decomposition of smooth-wall intersections. Neither the filled-K definition, its elementary component topology, the open-gluing method nor compact source-moment identities is credited as a new mechanism. The claimed additional scope is the arbitrary-contact physical recombination and exact reduction to one active filled component with all unchanged material and sources retained, together with the proof that this automatic operation cannot force an old hidden pocket to split.

## First open physical arrow and reproducibility

The first open arrow is: exclude or construct an equal-data pair differing on one connected filled component while retaining the arbitrary unchanged physical background. Neither nested shell ambiguity nor the transverse-contact case inside that component has been excluded. This theorem removes extraneous independent clusters from a hypothetical ambiguity by choosing their FIRST material configuration in both members; it does not delete their scattering or turn the active component into a free-space isolated problem.

Reproduce by reading the exact original input and the staged carrying foundations, then checking Lemmas 1-7. This is a symbolic proof with no numerical claims or hidden runtime. The author's independent-verifier invocation is prohibited by assignment; no verifier acceptance is claimed. Rejected routes and hostile tests are preserved separately in ATTEMPTS_AND_TESTS.md.


## Proof module III

# Complete proof of Part III

## Coordinates and complete local equation

A real translation x=b+y multiplies p by exp(ik d dot b). Dividing the equality W=0 by this unit constant only replaces c by c exp(-ik d dot b); the plane in the y coordinates still has coefficient one. Choose an orthonormal frame with third axis n, write y=(rho cos(phi),rho sin(phi),z), and rotate only the transverse coordinate axes so d=(d_perp,0,d_z). This is a coordinate calculation for the already fixed physical incidence, not a second incident field.

Assume first a>0 and c!=0. Write R=s+it. Away from the rotation axis and the zero root, the identities

 z=-st/a,   rho^2=(s^2+a^2)(1-t^2/a^2),   |t|<a

hold. The Jacobian of (s,t)->(rho,z) is -(s^2+t^2)/(a rho), so these are valid local coordinates. On the part s!=0, the modulus equation W=0 is

 A(s,t)=one-half log(s^2+t^2)+kt-log|c|=0,

with A_s=s/(s^2+t^2)!=0. Thus A=0 is a regular two-surface, locally parametrized by (t,phi). An embedded regular C1 two-surface on which W=0, contained in A=0, is locally open in A=0: the inclusion in a local A-surface chart has rank two, so the inverse function theorem applies. This dimension step uses a whole patch, not a nodal curve or a stationary point.

Choose a local argument of the nonzero R. The phase equation is

 B=ks-k d_z z-k d_perp rho cos(phi)-arg(s+it)+arg c = pi modulo 2pi.

On a connected sufficiently small zero patch the integer is constant. If d_perp!=0, differentiation along phi at fixed t on A=0 gives k d_perp rho sin(phi). This cannot vanish throughout an open interval in phi with rho>0. Therefore no such patch exists in this case.

## Both aligned incidence signs

Otherwise d_z=sigma is +1 or -1. Put Q=s^2+t^2. Then

 B=ks(1+sigma t/a)-arg(s+it)+constant,
 A_s=s/Q,  A_t=t/Q+k,
 B_s=k(1+sigma t/a)+t/Q,  B_t=sigma ks/a-s/Q.

Constancy of B along the amplitude curve s=s(t) requires A_s B_t-A_t B_s=0. Expanding, without division by a field normal trace, gives exactly

 Q(A_s B_t-A_t B_s)
 =Q(sigma k/a-k^2-sigma k^2 t/a)-2sigma k t^2/a-2kt-1.

On A=0, Q=|c|^2 exp(-2kt). The free amplitude coordinate t ranges over an open interval. Hence the explicit entire real-analytic scalar function

 H(t)=|c|^2 exp(-2kt)(sigma k/a-k^2-sigma k^2 t/a)
      -2sigma k t^2/a-2kt-1

would vanish on that interval, and thus on all of R by the identity theorem. As t tends to positive infinity the exponential term tends to zero and the quadratic coefficient -2sigma k/a is nonzero. Contradiction. The identity theorem is applied to this explicit scalar expression, not to a physical field extended through a solid.

## Exceptional coordinate sets and the real-source limit

The axis and branch circle have dimension one, so cannot contain an embedded regular two-dimensional patch. Suppose a hypothetical zero patch has no point with rho>0 and s!=0. Away from those one-dimensional sets it lies in s=0, which is an open part of the planar branch disk with R=it, t!=0 and |t|<a. It is locally open in that plane. Its amplitude relation is log|t|+kt=log|c|. On a planar open set rho varies over an interval, and t=+/-sqrt(a^2-rho^2) varies over an interval away from the axis. The derivative 1/t+k cannot vanish on an interval. This is again impossible. If the patch has a point off the exceptional sets, the preceding ordinary coordinate calculation already contradicts it.

At the branch circle R=0, |c exp(ikR)/R| diverges while |p|=1. No finite smooth physical Dirichlet trace can hide that singularity.

For a=0, on a connected local set away from b the root is R=epsilon r, r=|x-b|>0 and epsilon in {+1,-1}. Modulus forces r=|c|. Any putative two-surface is open in this sphere. On it the only nonconstant phase contribution is -k d dot (x-b), which is not constant on any open spherical patch for a real unit d and k>0. Both root signs therefore fail. If c=0, p never vanishes and there is no patch.

## Physical whole-wall implication without illicit continuation

Suppose an original actual field had this form on its true exterior. At a material-wall point where the defining polynomial for R is nonzero, choose a small ball with a local analytic square root. On the connected exterior half-ball the physical branch is one of its two determinations, so it extends smoothly to that wall patch. The local no-zero-surface result then contradicts the physical whole Dirichlet condition. At a point of the zero polynomial the divergence established above contradicts smooth finite trace. A nonempty smooth two-dimensional boundary cannot be contained in the zero locus (a circle for a>0 or a point for a=0). Thus no original obstacle realizes the ansatz.

For clarity the complex-distance expression does solve homogeneous Helmholtz wherever R!=0: grad R=(x-b-ia n)/R, grad R dot grad R=1, Delta R=2/R, and f(R)=exp(ikR)/R solves f''+2f'/R+k^2 f=0. With r=|x-b| and theta=(x-b)/r, its branch with R=r-i a n dot theta+O(r^-1) near infinity has outgoing expansion exp(ikr) exp(ka n dot theta)/r+O(r^-2), including differentiated Sommerfeld decay. Adding p retains the exact nonhomogeneous outer-sphere Cauchy datum. The no-wall result is stronger than this outgoing subclass and uses no omitted source. If one zero-extends a pre-WALL homogeneous Helmholtz field, smooth on the whole true exterior of a chosen smooth solid, through that solid, BOTH terms integral_boundaryD[partial_nu W psi-W partial_nu psi] remain; they are not replaced by a normal layer alone.

All calculations are direct. The Kaiser and Hansen-Kaiser literature is contextual for the complex-distance response and its cut sources; no external theorem from it is required here. No value at a physical point inside an obstacle is used. The original full-class uniqueness/counterpair alternative remains unresolved.


# Exact old carrying statement: phase059

# Whole-zero rotational chambers in an actual fixed-plane response

This is a complete standalone scoped candidate, not the original full-class uniqueness theorem. Fix the ORIGINAL k>0 and d in S^2, and p(x)=exp(ik x dot d) with coefficient ONE. An original-admissible obstacle D is bounded and open, has one-sided C-infinity boundary and connected exterior G_D=R^3 minus closure(D); every allowed number of components and topology is permitted. Write U_D=p+s_D for its physical sound-soft field; only s_D is outgoing.

Let ell=o+R a, |a|=1, and R_t be rotation through t about ell. Let L=[a cross (x-o)] dot grad. By a whole-zero chamber for U_D we mean a nonempty bounded connected open Omega subset G_D with C-infinity boundary, such that U_D restricted to Omega is C-infinity up to its WHOLE boundary and has zero trace there. Parts of that boundary may coincide with physical obstacle walls; no extension through those walls is assumed.

## (A) Incident-axis and invariant-sector necessities

If a whole-zero chamber Omega is invariant under EVERY R_t, then d is parallel to a. Moreover, the real rotation-invariant Dirichlet eigenspace

E_0(Omega,k)={v in H_0^1(Omega;R): -Delta v=k^2 v weakly in Omega, v composed with R_t=v for every t}

has real dimension at least TWO.

More precisely, put R_perp=sup_{x in Omega}|a cross (x-o)| and M=floor(k R_perp). With

P_M(z)=z product_{m=1}^M(z^2+m^2),
Q_M(z)=product_{m=1}^M (z^2+m^2)/m^2

(empty products equal one), P_M(L)U_D=0 throughout the ACTUAL connected exterior G_D. On Omega, V=Q_M(L)U_D is the complete rotation average of U_D. Once the necessary alignment holds, V=p+Q_M(L)s_D on G_D and its real and imaginary restrictions to Omega are linearly independent elements of E_0(Omega,k). No boundary condition on V at the rest of partial D is asserted. No physical incidence has been changed by this local differential argument.

## (B) Full incompatibility for nonseparable nested rotational walls, retaining common obstacles

Let A and B be nonempty bounded open one-sided C-infinity sets with closure(A) strictly inside B, such that Omega=B minus closure(A) is connected and invariant under every rotation about ell. Let C be empty or a bounded open one-sided C-infinity set with closure(C) disjoint from closure(B). Suppose D_1=A union C and D_2=B union C are original-admissible. C need not have any symmetry, and no separability, confocality, analyticity, star-shapedness, size bound or spectral nonresonance is imposed on Omega.

If either (i) d is not parallel to a, or (ii) dim_R E_0(Omega,k)<=1, then the actual U_{D_1} has NONZERO whole complex trace on partial B. In particular its L2(partial B) trace norm is strictly positive, and D_1,D_2 have different COMPLETE complex far fields for the same fixed unit plane.

For (i) this covers, for example, arbitrary nested circular solid tori with a common major radius R and minor radii 0<r_1<r_2<R, whose axis is oblique to the prescribed d, as well as arbitrary smooth nonseparable rotational meridian profiles satisfying the stated topology. Arbitrary disjoint common C remains subject only to original admissibility. No numerical or uniform positive residual lower bound is claimed.

## Exact scope and original boundary

These are necessary conditions for an ACTUAL whole-zero chamber and a complete exclusion in the stated infinite-dimensional geometric family. They are not a reduction of arbitrary original competitors to nested or rotational geometry, not proof of the existence of any such chamber or pair, and not a global uniqueness result. An aligned chamber with invariant-sector multiplicity at least two is NOT proved realizable or impossible. General nonsymmetric chambers and transverse contacts remain outside this exclusion. Original alternative A/B remains UNRESOLVED; original formalization NOT_COVERED. The outer Goal is paused and this is one finite stage only. Mathematical lead and fresh review are independently configured gpt-6-astra/ultra; hidden backend UNVERIFIED.


# Exact complete old carrying proof: phase059

# Complete proof of S(A)-(B)

## 0. Dependency and novelty boundary

This proof concerns the exact actual-field statement S, not the full original conjecture. The fixed-obstacle foundation F is appended in full. Its only uses are smoothness up to a fixed smooth Dirichlet wall, the outgoing expansion/Green representation, Rellich's zero-far-field implication, and interior continuation on the actual connected exterior. Neither parameter analyticity nor a moving-domain inverse is used. Existence of the physical responses is already part of the setup of S, and F also supplies their fixed-obstacle realization.

The polynomial-in-rotation continuation, the oblique-plane leading-term test, and the aligned constant-phase test below are reused from phase035/A, section6, read in full. They are NOT new claims of discovery in this stage. Their complete argument is supplied here with all variables defined, so no old verdict or unavailable proof is a premise. Phase038/A's confocal angular separation and phase045's translation-separable local test were inspected for deduplication but are NOT dependencies. The new physical application is the derivation of the finite rotational orbit from BOTH entire zero walls of an arbitrary bounded rotational chamber, without confocal separation, and the resulting invariant-sector multiplicity restriction and nonconfocal nested exclusion with C retained.

All arguments below are analytical and at the original k,d. No finite collocation, numerical solve, tail guess, auxiliary forcing, normalization of incidence, or formalized axiom is used.

## 1. Whole Dirichlet eigenspace and exact action of rotations

Let E be the complex vector space of all v in H_0^1(Omega;C) such that

integral_Omega grad v dot grad conjugate(psi) = k^2 integral_Omega v conjugate(psi), for every psi in H_0^1(Omega;C).  (1)

The space E is finite dimensional. Indeed each v in E satisfies ||grad v||_2^2=k^2||v||_2^2 by taking psi=v. The inclusion H_0^1(Omega)->L2(Omega) is compact: extend by zero into a containing cube, use the cube sine basis (or Fourier basis after zero extension to a larger periodic cube), and bound the squared L2 tail above frequency N by a constant times N^-2 times the gradient norm squared. The finite head is precompact; this proves compactness. An infinite L2-orthonormal sequence in E would then have a convergent L2 subsequence while its pairwise distances are sqrt(2), a contradiction. This proof does not assume a simple eigenvalue, an eigenvalue gap or a spectral formula for Omega.

Every element of E is smooth up to the boundary. Interior regularity follows from the constant-coefficient equation; at a smooth Dirichlet boundary flatten the graph, take localized tangential difference quotients in (1), and recover second normal derivatives from the elliptic equation. Iterating on smaller charts gives every Sobolev order and hence smoothness. This is the fixed-chart Dirichlet regularity mechanism in the complete appended F; no moving-family estimate is inferred. In particular L can be applied classically any finite number of times to elements of E.

Define T_t v(x)=v(R_t x) for x in Omega. Exact rotation invariance of Omega means that this is a well-defined unitary map of L2(Omega) and of H_0^1(Omega); all boundary components are preserved as a set. Isometry and a change of variables in (1) show T_t E=E. The family T_t restricted to E is a differentiable one-parameter unitary group, with period 2pi. Differentiability follows directly from the smoothness of a finite basis on the compact closure. Its infinitesimal matrix is L|_E, which is skew-Hermitian: differentiate <T_t v,T_t w>=<v,w>. A skew-Hermitian finite matrix has an orthonormal basis of eigenvectors with eigenvalues i mu for real mu. One elementary proof is the complex spectral theorem for the Hermitian matrix L/i, obtained by maximizing its real quadratic form on the unit sphere and then on orthogonal complements. The group equation T'_t=L T_t implies T_t v=e^{i mu t}v on each such line. Periodicity gives e^{2pi i mu}=1, so mu is an INTEGER m.

Thus E is an exact finite orthogonal sum of eigenspaces E_m with Lv=imv. This is not a chosen angular cutoff. Because the coefficients of the equation and rotations are real, conjugation maps E_m to E_{-m}. The invariant subspace E_0 is the complexification of the real space E_0(Omega,k) in S.

The elementary energy estimate identifies one complete finite set that contains all possible m. Put b(x)=a cross (x-o), R_perp=sup_Omega|b(x)|. This number is positive and finite since Omega is a nonempty bounded open set. For v in E_m,

m^2 ||v||_2^2 = ||Lv||_2^2 <= R_perp^2 ||grad v||_2^2 = k^2 R_perp^2 ||v||_2^2.  (2)

Consequently E_m=0 whenever |m|>M=floor(k R_perp). There are no exceptional modes at the rotation axis: b is a smooth Cartesian vector field that vanishes there, and (2) is a global Cartesian inequality. All azimuthal modes and all multiplicities have been accounted for.

By their exact scalar values at im, the REAL polynomials P_M and Q_M in S satisfy

P_M(L)v=0 for every v in E;
Q_M(L)v=the projection of v onto E_0.                              (3)

On E_m, the rotation average (2pi)^-1 integral_0^{2pi} T_t v dt equals v for m=0 and zero otherwise. Thus Q_M(L) is precisely this COMPLETE rotation average on E. The finite polynomial is used only because (2)-(3) have been derived from the entire boundary value problem, not because finitely many moments of that problem were matched.

## 2. Inserting the actual field and preserving domains

The restriction of U_D to Omega belongs to E. To justify the trace issue explicitly, a smooth function on the closure of a bounded smooth domain with zero whole boundary trace belongs to H_0^1: in normal boundary charts it is O(distance to boundary); cut it off in a strip of width epsilon. The L2 gradient error tends to zero because the strip volume tends to zero and the factor epsilon^-1 from the cutoff is multiplied by this O(epsilon) value. Smooth compactly supported approximation after that cutoff proves the assertion. Green integration against compactly supported tests and density then gives (1). The given U_D is not identically zero on Omega: otherwise its Helmholtz analyticity on connected G_D would give U_D=0 throughout G_D, contradicting p+s_D with |p|=1 and s_D=O(1/r).

Equation (3) now proves P_M(L)U_D=0 on the nonempty open Omega. Rotation is a Euclidean isometry, so [Delta,L]=0. This can also be checked directly: the first derivatives of b form a constant skew matrix, the symmetric second derivatives of a function cancel against it, and Delta b=0. Hence any polynomial in L commutes with Delta+k^2 on ANY open set. In particular P_M(L)U_D is a homogeneous Helmholtz solution on G_D even if D, its components, and G_D are not rotationally invariant. A differential operator evaluates the field locally; it does not require U_D at a rotated point outside its physical domain.

Interior unique continuation gives

P_M(L)U_D=0 on all G_D.                                            (4)

For completeness, the continuation used here is the constant-coefficient fact: if w solves (Delta_x+k^2)w=0, then exp(kt)w(x) is harmonic in one extra real variable. Harmonic mean-value estimates imply real analyticity locally. A zero on an open subset propagates along chains of overlapping balls in a connected domain. Thus (4) uses ONLY G_D; it neither continues through a solid nor asserts equality inside an inaccessible fluid component. This is the same elementary continuation supplied in F.

## 3. Reused global rotation obstruction, with its full proof

For every fixed integer j>=0, an outgoing smooth Helmholtz solution s outside a ball satisfies

L^j s(x)=O(1/|x-o|), uniformly in direction as |x-o| tends to infinity. (5)

Here no global boundary condition on L^j s is needed. To verify (5), take a sphere centered at o containing all obstacles. Exterior Green representation expresses s using BOTH its fixed smooth Cauchy densities on this sphere, multiplied by Phi_k(x-y)=exp(ik|x-y|)/(4pi|x-y|) and its y-normal derivative. The outgoing condition removes the outer sphere term; the complete outgoing foundation F supplies the representation and radiation expansion. Write x=o+r omega. For y in the fixed sphere, |x-y|=r|omega-(y-o)/r|. Each positive-order angular derivative of this distance is O(1), with the same assertion after any fixed number of bounded y derivatives, whereas the distance itself is comparable to r. The product and chain rules therefore bound every fixed angular L_x derivative of both kernels by C_j/r. Differentiation under the integral of the two smooth fixed densities proves (5). In particular the O(r) coefficients of L cause no lost power: it is tangential differentiation at fixed r.

Let P be any monic polynomial of positive degree N. Put

beta(x)=[a cross (x-o)] dot d.

Then Lp=ik beta(x)p, and induction gives P(L)p=p times a polynomial in x-o of degree at most N. If d is not parallel to a, beta is a nonzero real linear form, and the homogeneous degree-N part is exactly (ik beta)^N. Indeed applying L to a polynomial preserves degree, whereas multiplication by ik beta raises it by one; lower powers of L cannot cancel that top degree. Along a ray x=o+r v with beta(o+v) nonzero, |P(L)p| grows like a nonzero constant times r^N.

Use P=P_M, of degree 2M+1, in (4). Since U_D=p+s_D, (5) gives P_M(L)p=O(1/r), contradicting that growth unless d is parallel to a. This proves the first conclusion of (A) at the original fixed k,d and unit amplitude. No rotation of the incident direction, replacement by several incidences, or exterior active load has occurred.

Now assume the necessary alignment d=+a or d=-a. Then Lp=0, Q_M(0)=1, and

V=Q_M(L)U_D=p+Q_M(L)s_D=p+O(1/r) on G_D.                         (6)

On Omega it is exactly the rotation-invariant projection of U_D by (3). Suppose Re(V)|_Omega and Im(V)|_Omega were linearly dependent over R. There would be real A,B, not both zero, such that A Re V+B Im V=0 on Omega. The same real combination is a homogeneous Helmholtz solution on all connected G_D, so it is zero there by unique continuation. But along x=o+r d, (6) gives

A cos(k r+k o dot d)+B sin(k r+k o dot d)+O(1/r)=0.                 (7)

The nonzero sinusoid on the left before its O(1/r) error has amplitude sqrt(A^2+B^2). Choose a sequence r tending to infinity at its positive maximum. Equation (7) is impossible. Thus those two real functions are independent. Their membership in E_0(Omega,k) follows from (3), the real coefficients of the equation and Q_M, and the whole boundary condition in E. This proves the invariant-sector dimension assertion in (A), including the case M=0 with Q_M=1. It is stronger than saying that the total eigenvalue multiplicity is at least two: multiplicity confined to nonzero m cannot supply the incident-compatible sector.

The preceding global obstruction is the reused phase035 mechanism. The source of its finite-mode and invariant-sector hypotheses in this proof is section1's complete bounded-chamber action, not phase035's spherical contact jets or phase038's separated confocal radial equations.

## 4. Actual nested application with arbitrary common C

Under (B), the shell Omega=B minus closure(A) is a subset of G_{D_1}; no point of C lies in its closure. The actual U_{D_1} has zero whole trace on partial A, is smooth up to that wall, and is smooth in a full neighborhood of partial B because closure(A) is inside B and closure(C) is disjoint from closure(B). Suppose its complex trace on partial B were identically zero. Then it is zero on the WHOLE boundary of Omega, which consists of partial A and partial B. All hypotheses of (A) hold, contradicting either (i) or (ii). Thus that trace is not identically zero. Since it is continuous on a compact smooth surface, it is nonzero on a patch of positive surface measure and has strictly positive L2 norm. No size for that positive norm or uniformity in geometry is asserted.

If the two complete far fields were equal, the outgoing difference s_{D_1}-s_{D_2} would have zero far field on G_{D_2}. Indeed G_{D_2} is a subset of G_{D_1}, since closure(A) is inside B. Rellich outside an enclosing sphere and continuation in the connected ACTUAL G_{D_2} imply U_{D_1}=U_{D_2} there. Taking the exterior trace on all of partial B would give U_{D_1}=0 there because U_{D_2} satisfies its complete Dirichlet condition. This contradicts the preceding paragraph. The equality was propagated only in G_{D_2}; no equality inside C, B or another inaccessible component was used.

The condition is nonvacuous for genuinely nonconfocal geometry. In cylindrical coordinates (rho,z,phi) about ell define T(R,r) by (rho-R)^2+z^2<r^2 with 0<r<R. The closure avoids the axis, so the defining function is smooth in a neighborhood of its boundary and has nonzero gradient there. It is a bounded one-sided smooth solid torus. Its exterior is connected: in the meridian half-plane rho>=0, the removed closed disk is separated from the axis and its complement is path connected to infinity; rotating a meridian path gives a physical exterior path. For 0<r_1<r_2<R, the corresponding meridian annulus is connected, and its product with the circle is precisely T(R,r_2) minus closure(T(R,r_1)). Its boundary is smooth, it is invariant under all rotations, and strict nesting follows from the positive radial gap. Thus C empty gives an actual admissible class of two distinct geometries for every such R,r_1,r_2. Any additional separated common C for which both unions remain admissible is retained by the same proof. When ell is oblique to the original d, (i) excludes exact same data for this whole class. The proof also applies to arbitrary smooth rotational profiles satisfying the hypotheses; no separation of the meridian PDE has been used.

## 5. Signed sources, exact hypotheses, and downstream boundary

This proof never erases an obstacle source. For a smooth exterior field w with trace g on a physical obstacle, its zero extension through that obstacle satisfies for compactly supported smooth test functions phi

< (Delta+k^2)w_ext,phi > = integral_{partial D}[partial_nu w phi - g partial_nu phi],       (8)

where nu points out of the solid. This follows by Green integration over the exterior and its normal -nu. For the actual total field g=0, the normal layer remains on EVERY component, including C. For P_M(L)U_D or V, no zero boundary condition is asserted on all of partial D, so their possible double layers in (8) are not removed. In contrast, zero-extending U_D|_Omega through the complement of the chamber has the opposite orientation convention: its distribution is -partial_{n_Omega}U_D on partial Omega. Neither distribution is declared zero. The equation (4) is an interior equation on G_D, not an equation for a zero extension.

No all-class reduction to an invariant chamber is proved. Exact continuous rotational symmetry is a real hypothesis; discreteness or an approximate symmetry does not make L tangent to the entire boundary. In the aligned case, dim_R E_0>=2 is necessary only: arbitrary amplitudes in that closed eigenspace do not realize the exterior plane or its full normal matching. Nor does an eigenvalue multiplicity supply an actual second wall.

The attached hostile test records a concrete ACTUAL translated-ball boundary where L U has nonzero trace, demonstrating the exact omitted term if one tries to export the invariant-space argument to a nonsymmetric wall. It is outside the scope of S; the present proof does not rely on it. No large test, numerical solver, finite residual or formalization is required for S.

All statements have been proved directly at the already fixed k,d. There is no k=1 substitution to undo. Any illustrative choice of an oblique axis changes only the selected obstacle geometry, never the incident plane, its coefficient, radiation convention or measured data.

## 6. Contextual primary reference and reproducibility

The native theorem search was executed. Its Maxwell, phaseless and shape-criticality hits do not provide this scalar single-plane implication and are not used. Public primary retrieval obtained Marcus A. M. Marrocos and Antonio Luiz Pereira, *Eigenvalues of the Neumann Laplacian in symmetric regions*, paper_id=arXiv:1310.5178v1. The complete relevant definitions in section4.1 and the arguments in section4.2 were read. Their Proposition2 states, in their bounded G-invariant Neumann setting, that each symmetry space decomposes into subspaces invariant and irreducible under the compact-group action, each consisting of eigenfunctions of one eigenvalue. Its proof decomposes the invariant eigenspaces under that action. Their exact Neumann, compact-group, and (elsewhere) generic finite-group hypotheses are not converted into a present Dirichlet inverse theorem. That result is CONTEXT ONLY; section1 above proves the needed finite-dimensional circle action directly. No external theorem is imported as a black box, and no generic simplicity or worldwide novelty claim is made.

Analytic reproduction: verify (1)-(3) for the full Dirichlet space; verify [Delta,L]=0 and (5) on the true exterior; apply the old leading-term and constant-phase tests to obtain (A); then check the nested Rellich/whole-trace implication and the torus geometry to obtain (B). F below is the exact previously read fixed-obstacle foundation, included in full. Every carrying dependency is present in this submitted text. The first unproved original arrow remains realization or exclusion of whole second walls outside these conditions, in particular aligned rotational chambers with at least two invariant eigenfields and nonsymmetric/contact configurations.

## Complete fixed-obstacle foundation F (verbatim appended by build.py)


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




# Exact complete B4 carrying foundations

# Carrying foundations for the B4 rough-defect theorem

This is the complete dependency boundary intended to accompany PROOF.md. No artificial defect or nonzero-component boundary is assumed regular anywhere. All up-to-boundary regularity below concerns an ORIGINAL physical C-infinity wall only. The predecessor argument actually read in full is `results/c018_original/C018_NATIVE_LEAD_001/phase_010/P.md`, Lemma 2; the old phase strategy is `results/c018_original/C018_NATIVE_LEAD_001/phase_013/P.md`, Section 6. Their verifier verdicts are not premises.

## F1. Smoothness on the original wall and a Lipschitz zero extension

**Statement.** Let D be a bounded open set with compact one-sided C-infinity boundary and let G=R^3 minus closure(D) be connected. Let U be its physical Dirichlet total field for a smooth entire incident Helmholtz wave. On every bounded exterior piece U belongs to H^1, its trace is zero on boundary(D), and U is C-infinity locally up to that boundary from G. On every fixed ball the function W equal to U in G and zero on closure(D) belongs to W^{1,infinity} and has a Lipschitz continuous representative. No claim that W solves the homogeneous Helmholtz equation across the wall is made.

**Argument.** The physical weak Dirichlet solution has the local H^1 regularity and the specified trace. In a boundary chart flatten the physical C-infinity wall to x_3=0 and its exterior to x_3>0. The pulled-back equation has smooth coefficients, real uniformly positive definite principal matrix (a_{ij}), bounded lower-order terms, and a_{33} uniformly separated from zero on a smaller chart. The Dirichlet trace on x_3=0 is zero. Tangential difference quotients preserve that trace. Testing the weak equation by the compactly supported function -delta_{-h}(chi^2 delta_h U), with the difference quotient in x_1 or x_2, gives a uniform L^2 bound for grad(delta_h U): principal ellipticity bounds its squared norm; derivatives of the smooth coefficients and cutoff produce terms bounded by a small multiple of that norm plus a constant times the local H^1 norm. Cauchy's inequality absorbs the small multiple. Letting h tend to zero supplies all second derivatives having at least one tangential differentiation. In nondivergence form the equation solves for a_{33} partial_3^2 U using these derivatives and bounded first-order terms, so the remaining second normal derivative is in L^2. Repeating the tangential quotient argument after differentiating, and then solving the differentiated equation for successive normal derivatives, yields H^m on smaller half-charts for every integer m. Sobolev embedding gives C^r for each fixed r. Away from the wall the same argument is ordinary interior regularity.

In particular U and grad U are bounded on each smaller compact half-chart and U=0 continuously on its flat boundary. Extend U by zero to the other half-chart. Integration by parts against a compactly supported test function produces no value jump, since its boundary trace is zero. Its weak first derivatives are therefore the exterior derivatives extended by zero, and are bounded. In the physical chart the same W^{1,infinity} statement follows by the smooth coordinate map. A finite cover of the compact physical wall and interior charts gives W in W^{1,infinity} on an enclosing ball. Mollify W on a slightly larger ball: the mollified functions have a common gradient bound and converge locally uniformly to its continuous representative, proving the Lipschitz bound by integration along segments. This argument remains valid for any number of original obstacle components; no connectedness of D or its boundary enters.

Only first derivatives of W have been used. Its second derivatives generally carry the genuine normal surface source. The proof never sets that source to zero or uses W as a homogeneous continuation through D.

## F2. Interior analyticity and continuation

**Statement.** A real or complex solution of (Delta+k^2)v=0 on a connected open subset O of R^3 is real analytic. If it vanishes on a nonempty open subset, it vanishes throughout O. A real linear combination of its real and imaginary parts obeys the same assertion. Products and derivatives, such as Im(conj(v) partial_d v), are real analytic as functions, so the ordinary identity theorem applies to them as well.

**Argument.** By interior regularity v is smooth. Around any point choose a ball whose closure lies in O and a smaller concentric ball. Green's formula expresses v at points of the smaller ball as a boundary integral of v and its normal derivative against Phi_k(x-y)=exp(ik|x-y|)/(4pi|x-y|) and its source normal derivative. Evaluation and source points remain separated. These kernels are real analytic in x on a fixed neighborhood of the smaller ball, with uniformly convergent differentiated local power series there. The boundary data are smooth on a compact sphere, so integrating those series proves local real analyticity. A connected open set is path connected; a compact path is covered by finitely many overlapping interior balls. The identity of analytic expansions propagates a zero open set along that chain. The same identity theorem for arbitrary real-analytic functions gives the assertion about products.

## F3. Outgoing far-field expansion, Rellich uniqueness and legal comparison domain

**Statement.** Let s solve Helmholtz outside a ball and satisfy the outgoing Sommerfeld radiation condition. In the standard normalization its expansion and first derivative are

    s(r theta)=exp(ikr) f(theta)/r + O(r^-2),
    grad s(r theta)=ik theta exp(ikr) f(theta)/r + O(r^-2),

uniformly in theta, with a smooth f. If f=0, then s=0 outside that ball. If s solves Helmholtz on a connected larger domain, it vanishes on that domain. Therefore equal far fields of two original obstacles imply equality of the scattered fields on the UNBOUNDED connected common exterior and nothing here asserts equality in other common-exterior components.

**Argument.** On a sphere enclosing all singularities, expand s into the complete orthonormal spherical harmonics Y_lm. Each radial coefficient satisfies

    a''+(2/r)a'+[k^2-l(l+1)/r^2]a=0.

Its two independent solutions are h_l^(1)(kr) and h_l^(2)(kr). The outgoing radiation condition excludes the second, so the coefficient is c_lm h_l^(1)(kr). For each fixed degree,

    h_l^(1)(kr)=(-i)^(l+1)exp(ikr)/(kr)+O(r^-2).

Equivalently, outgoing Green representation on a fixed enclosing sphere S_R, with radial outward normal nu, is

    s(x)=integral_{S_R}[s(y) partial_nu_y Phi_k(x-y)
                       -Phi_k(x-y) partial_nu s(y)] dS_y,
    |x|>R.

This formula follows by Green's identity in the exterior annulus; the outer contribution vanishes on taking the radiation limit, or mode by mode from the preceding outgoing radial solution and its Wronskian. The fixed sphere carries smooth data. Expanding the separated kernel for x=r theta gives

    Phi_k(r theta-y)=exp(ikr)exp(-ik theta dot y)/(4pi r)+O(r^-2),

with uniform differentiated remainders for y in S_R. Applying it to the fixed-sphere integral proves the displayed uniform far-field and first-derivative formulas. It also identifies the l,m coefficient of f with c_lm(-i)^(l+1)/k. If f=0, every c_lm is zero, so harmonic completeness makes s zero outside S_R. This uses each fixed degree, with no exchange of a large-degree and large-radius limit. F2 then continues equality only in a connected domain on which the compared fields are both actually defined.

For two obstacles choose S_R around both. Their scattered difference is outgoing outside it and its far field is zero. The difference is zero outside S_R and solves Helmholtz on G_infinity, so F2 gives zero throughout G_infinity. Bounded overlap pockets are not included in this step. Any other fixed common far-field normalization differs by a fixed known nonzero convention factor and gives the same equality conclusion.

For completeness the standard direct uniqueness needed to identify an explicit outgoing Dirichlet field is as follows: for an outgoing homogeneous solution with zero whole physical Dirichlet trace, integrate its equation against its complex conjugate in the exterior truncated at S_R. The imaginary boundary identity has zero inner-wall term, and its outer limit equals k integral_{S^2}|f|^2. Thus f=0; the argument above and F2 give zero field. With no inner wall the same argument proves that an entire outgoing Helmholtz solution is zero.

## F4. Why the original plane forbids constant phase and gives a forward current at infinity

For the original coefficient-one plane, p_d=exp(ik x dot d), grad p_d=ik d p_d. F3 gives s=O(1/r), grad s=O(1/r), hence

    Im(conj(p_d+s) grad(p_d+s)) dot d = k+O(1/r).

Also if Im(exp(-i alpha)U)=0 on an open subset of connected G_D, F2 gives that identity everywhere. For any e perpendicular to d, x=c d+R e remains in G_D for all large R, and F3 gives

    0=lim_{R->infinity} Im(exp(-i alpha)U(c d+R e))=sin(kc-alpha).

This cannot hold for every real c because k>0. Thus no nonempty exterior open set has a constant complex phase. This is precisely where the traveling coefficient-one plane, rather than a real standing wave or arbitrary entire incidence, enters the rough-defect proof.

## F5. Artificial-boundary assumptions explicitly absent

F1 is applied only to boundary(D_j). Once W is Lipschitz, any bounded open V on whose WHOLE boundary W=0 satisfies |W(x)|<=C dist(x,boundary(V)). All cutoff, H_0^1 and phase conclusions are then proved in PROOF.md without a trace theorem on boundary(V), integration over boundary(V), a tubular neighborhood, finite perimeter, analyticity of boundary(V), or a regular-vortex decomposition. No source on an original wall is discarded.
