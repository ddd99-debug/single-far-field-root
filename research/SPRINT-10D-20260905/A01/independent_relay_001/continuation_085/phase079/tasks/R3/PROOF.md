# C085 R3 full proof: infinite-rank physical forcing and nonlinear finite-chart exclusion

## Hypotheses and dependency boundary

Read in full: exact original input; current USER_ATTACHMENT; C084 Part II complete proof; targeted phase051/S.md and phase075 B2 global failed paths after the parent identified overlap. The first two explored directions (resonant shell and pressure) are rejected as principal work. This proof uses the fixed-obstacle regularity, exterior uniqueness, far-field expansion and Rellich/analytic continuation established in the complete staged B4 foundation and C084 fixed-obstacle appendix. The needed uses are restated and explained below. C084 Part II is used only to permit keeping an arbitrary common background C while localizing a selected finite shape chart. The rank proof itself applies to any distinct pair.

H denotes complex L^2(S^2) and H_R the same space with real scalar multiplication and real inner product Re integral f conjugate(g). A finite-dimensional real subspace of H_R is closed. Every norm below measures the FULL angular response.

The complete physical small-ball construction is given in Lemma 5. Its layer density is SOLVED from the complete Dirichlet equation and identified with the actual response. It is never freely selected. All original material, including arbitrary retained background, enters the Green function and the original direct solution.

A primary contextual source was downloaded and its entire four-page text read: P. A. Martin, *Acoustic scattering and the exact Green function*, JASA 152 (2022),2038-2041, paper_id=doi:10.1121/10.0014346, no arXiv id, Section II equations(1),(4)-(7) and Section V. In its convention the free Green function is -exp(ikr)/(2pi r), exactly -2 times ours. Its complete contextual statement is: for a bounded smooth sound-soft obstacle, the exact outgoing exterior Dirichlet Green function is the free fundamental solution plus the outgoing solution with cancelling full boundary data, and it is symmetric in its two exterior arguments. The paper describes this symmetry rather than proving it there; Lemma 1 below proves the needed identity directly, so no inaccessible cited book or truncated expansion is a proof premise. The paper also emphasizes that Green functions are only defined on their actual exterior domains and that a spherical expansion valid outside an enclosing sphere must not be presumed valid at an arbitrary wall. We use no such presumption and no Rayleigh hypothesis.

## Lemma 1. Exact Green functions, reciprocity and source regularity

For one fixed admissible D, define
    Phi_D(x,z)=Phi_0(x,z)+h_D(x,z),
    Phi_0(x,z)=exp(ik|x-z|)/(4pi|x-z|),
for x,z in G_D and x!=z, where h_D(.,z) is the unique outgoing Helmholtz solution with complete boundary value -Phi_0(.,z). Thus Phi_D=0 on every original wall and L Phi_D=-delta_z. Exterior Dirichlet uniqueness applies for every real k>0; no interior eigenvalue restriction is imposed on D.

For source z restricted to a compact exterior set, the boundary data and their source derivatives are smooth and uniformly bounded. The fixed exterior solution operator and local elliptic estimates give smooth h_D in both variables there, including across x=z. The far-field kernel Phi_D^infinity(.,z) is correspondingly smooth in z into every fixed angular Sobolev space, hence into H. The leading singularity is exactly 1/(4pi|x-z|).

Reciprocity is the bilinear identity
    Phi_D(x,z)=Phi_D(z,x).
To verify it, apply Green's second identity to Phi_D(.,x) and Phi_D(.,z) on the exterior truncated by a large sphere, with disjoint radius-epsilon source balls removed. The physical-wall terms vanish because both complete Dirichlet traces vanish. The large-sphere bilinear Wronskian tends to zero: both fields are outgoing, and their leading ik products cancel, with the remaining O(R^-3) integrand giving O(R^-1). Each small-sphere term tends, with opposite signs, to the other Green function evaluated at that source, by the 1/(4pi r) singularity and smoothness of the other factor. Their sum is zero, proving symmetry. Local source derivatives can equally be obtained after symmetry from ordinary interior elliptic regularity.

Only exterior values are used. No continuation into the obstacle is asserted.

## Lemma 2. A strict exposed original wall patch exists for distinct obstacles

Let E be the unbounded component of G_1 intersect G_2. Its boundary is contained in Gamma_1 union Gamma_2. Indeed E avoids both closed materials; a boundary point cannot lie inside either material, and if it lay in both open exteriors a small connected ball there would show it was interior to the same common-fluid component.

If every boundary point of E belonged to BOTH Gamma_1 and Gamma_2, E would be relatively closed as well as open in each connected G_j: its relative boundary in G_j would be empty. Hence E=G_1=G_2. Smooth one-sided open obstacles are regular open, so equality of their closed complements implies D_1=D_2.

Therefore for distinct obstacles there is, after relabeling if necessary, a point y_0 in boundary(E) intersect Gamma_1 intersect G_2. Take a sufficiently small original-wall chart about y_0 wholly contained in G_2. Its D_1-exterior half is connected and intersects E, hence lies in E. Shrinking gives a nonempty smooth patch S subset Gamma_1 intersect G_2, every point of which has an E-side collar. No regularity of the filled union, wall intersections or hidden fluid is required.

## Lemma 3. Infinite rank of the difference of actual Green responses

Put H(x,z)=Phi_2(x,z)-Phi_1(x,z) for x,z in E. Its equal free singularities cancel, so as a function of x it solves the homogeneous Helmholtz equation throughout E, including x=z, and is outgoing at infinity. Let h_z=H^infinity(.,z).

Suppose the span of {h_z:z in nonempty open W subset E} has finite complex dimension N. Select z_1,...,z_N in W whose columns form a basis (N=0 is included with an empty sum). For every z in W choose complex c_i(z) with
    h_z=sum_i c_i(z) h_(z_i).
Rellich outside a common enclosing sphere and analytic continuation on connected E imply the ACTUAL field identity
    H(x,z)=sum_i c_i(z) H(x,z_i), x in E.                 (1)
The coefficients need not be differentiated.

Use the strict exposed patch S from Lemma 2. If S is on Gamma_1 inside G_2, continuity to the physical wall gives
    Phi_2(y,z)=sum_i c_i(z) Phi_2(y,z_i),
    y in S, z in W.                                     (2)
Choose N+1 distinct points y_1,...,y_(N+1) in S. The (N+1)-by-N matrix Phi_2(y_l,z_i) has a nonzero complex left null vector alpha. Equation(2) then yields
    sum_l alpha_l Phi_2(y_l,z)=0, z in W.                (3)
By reciprocity this is a linear combination of outgoing Green functions with distinct source points y_l in the actual connected domain G_2. Removing finitely many points from a connected open subset of R^3 leaves it path connected: a polygonal path can be altered in small contained balls to detour around those points. Hence analytic continuation extends(3) throughout G_2 minus those points. Near y_l the only singular term is alpha_l/(4pi|z-y_l|); multiplying by |z-y_l| and taking the limit gives alpha_l=0. This contradicts the choice of alpha. The other exposed-wall case interchanges indices. This proves infinite complex rank on every W.

The algebraic complex combinations in this contradiction do not represent chosen physical incident fields or boundary loads. They only disprove a finite-rank identity for kernels already determined by the two actual obstacles.

## Lemma 4. Infinite REAL rank of the actual common-ball forcing

Now assume the original same-data premise. Rellich gives U_1=U_2=U on E for the original unit plane. U cannot vanish on a nonempty exterior open set: analytic continuation would imply U=0 at infinity, contradicting p+O(1/r). Therefore every nonempty open W contains a nonempty subopen W_0 on which U(z)!=0.

Set
    b(z)=-4pi U(z) h_z.                                  (4)
If {b(z):z in W} had finite real span Y, its complex span would also be finite-dimensional. Dividing columns by the nonzero complex scalars -4pi U(z) on W_0 would make {h_z:z in W_0} have finite complex span, contradicting Lemma 3. Thus b has infinite real span locally.

For a fixed finite real subspace Y, the bad set {z:b(z) in Y} is closed by continuity. It has no nonempty open subset, because such a subset would contradict the just-proved local infinite rank. Consequently good centers form an open dense set in every W. In particular at a selected good center
    beta=dist_HR(b(z),Y)>0.                              (5)
This positive number is a property of the full physical response, not a numerical residual.

## Lemma 5. Uniform physical small-ball expansion, including full background reaction

Let D(t) be one fixed finite smooth ambient deformation chart near t=0, remaining uniformly separated from a compact source neighborhood. Write U_t and Phi_t for its actual plane response and complete outgoing Green function. For a center z in that neighborhood, let a>0 be small enough that the closed ball is disjoint from all original material.

On the unit sphere define the scaled layer operator
    V_(t,a) sigma(xi)
      = a integral_(S^2) Phi_t(z+a xi,z+a eta) sigma(eta) d eta.
The scaling corresponds to the physical density
    mu(z+a eta)=sigma(eta)/a
on the actual radius-a sphere. Split Phi_t=Phi_0+H_t with H_t smooth near(z,z). At a=0 the operator is the electrostatic unit-sphere single layer
    V_0 sigma(xi)=integral sigma(eta)/(4pi|xi-eta|) d eta.
Its spherical-harmonic eigenvalues are 1/(2l+1), obtained by separating the harmonic single-layer potential inside and outside the unit sphere and matching its value and normal derivative jump. Hence V_0:L^2(S^2)->H^1(S^2) is a bounded isomorphism, including the constant eigenvalue1.

The remainder estimate is
    ||V_(t,a)-V_0||_(L2->H1) <= C a                       (6)
uniformly for t near0 and z in the selected compact neighborhood. For the free kernel, use
    [exp(ika r)-1]/(4pi r)=ika/(4pi)+a^2 r psi(a r),
    r=|xi-eta|,
where psi and its first derivative are bounded for bounded ar. The constant term is rank one and O(a); the remaining kernel and its first tangential derivative in xi are bounded by C a^2 almost everywhere, because |grad_S r|<=1. Cauchy-Schwarz on the finite sphere bounds both the L2 value and H1 first derivatives. The regular-background contribution a H_t(z+a xi,z+a eta) has uniformly bounded kernel and first tangential derivative, again giving O(a). These elementary estimates prove(6), without a pseudodifferential or interior-resonance assumption.

The right side of the FULL boundary equation is the actual background field:
    V_(t,a) sigma = U_t(z+a .).                          (7)
It differs from the constant U_t(z) by O(a) in H1, uniformly. The Neumann-series inverse of V_0+(V_(t,a)-V_0) therefore gives a UNIQUE solution
    sigma=U_t(z) + O_L2(a).                              (8)
The constant function on the right is interpreted as the same constant density since V_0 1=1.

Define on the actual exterior of D(t) union closed B_a(z)
    V(x)=U_t(x)-a integral Phi_t(x,z+a eta)sigma(eta)deta. (9)
It solves Helmholtz, is zero on ALL of the original D(t) wall because both terms are, has zero complete new-sphere trace by(7), and has original incidence p plus an outgoing scattered field. The exterior remains connected (proved in Lemma8), so actual exterior uniqueness identifies(9) with the physical total response of the enlarged obstacle. This is an exact construction of the direct solution. It does not treat sigma as a free load. In fact, because for sufficiently small a the interior ball has no k^2 Dirichlet eigenvalue, the same representation vanishes throughout its interior; the standard normal jump then identifies mu with the actual total normal derivative if that identification is wanted.

Taking the FULL far field in(9), using smoothness of Phi_t^infinity in its source and(8), gives
    f_(D(t) union B_a(z))
      = f_(D(t)) - 4pi a U_t(z) Phi_t^infinity(.,z)
          + O_H(a^2),                                   (10)
uniformly for t near0. The constant4pi comes from integral_(S2)1=4pi. All scattering and return interaction with every component of D(t) is retained in Phi_t, H_t and U_t. No free-space Green function replaces that feedback.

Here is a full justification of the parameter uniformity used above. Choose an enclosing sphere S_R fixed by the ambient chart. Pull the truncated exterior back to the fixed t=0 domain. The Helmholtz variational form has the transformed metric matrix J_t (DT_t)^(-1)(DT_t)^(-T), mass coefficient J_t, and the unchanged exact outgoing DtN operator on S_R. These coefficients are C2 in finitely many real t and uniformly elliptic for t small. The form at0 is a Fredholm isomorphism: add a positive reference form, use compact H1->L2 embedding and the compact lower-order outgoing DtN difference, then use outgoing uniqueness to remove the kernel. This is the fixed-obstacle argument fully included in the C084 appendix. Operator-norm perturbation and the Neumann identity for the inverse give a C2 inverse near0. Smooth boundary data (or a smooth lifting) and local elliptic estimates then yield C2 dependence and uniform local derivatives of U_t. For H_t the prescribed physical-wall datum is -Phi_0(.,z), uniformly smooth because sources stay away from material; the same pulled-back inverse and estimates yield uniform local derivatives of H_t. An ambient extension can be chosen identity on a smaller source ball, or source coordinates can be pulled back smoothly; either choice gives the same physical Green function and bounds. The far field is a bounded fixed-sphere Cauchy-data functional, so it is C2 into H. This establishes every uniformity in(6)-(10).

## Lemma 6. Real shape derivative and a concrete injective finite chart

For a smooth ambient velocity V, let h=V dot nu on the complete physical boundary Gamma of D. The Eulerian derivative v of the actual TOTAL response under that deformation satisfies
    L v=0 in G_D, v=-h q on Gamma, v outgoing,
    q=partial_nu U.                                    (11)
Indeed differentiate the pulled-back problem from Lemma5. The material derivative has zero boundary trace; subtracting V dot grad U gives the Eulerian derivative, whose wall value is -V dot grad U=-h q because the original total trace is zero. Away from the moving wall the equation differentiates to L v=0. The incident p is fixed in physical coordinates, so its derivative is zero and v is outgoing.

The actual q cannot vanish identically on an open smooth wall patch. If both U and q vanished there, zero-extension into the local solid half-chart would have neither value nor normal jump and would be a weak homogeneous Helmholtz solution on a small full ball. Elliptic regularity and analyticity would make it zero on that ball and then on connected G_D, contradicting U=p+O(1/r).

Choose linearly independent smooth real profiles h_1,...,h_m on Gamma, supported in any chosen nonempty wall patch if desired. Realize h(t)=sum t_l h_l by a smooth tubular ambient chart supported near that patch. For small |t| it is a diffeomorphism. If its far-field derivative in a direction t is zero, Rellich and continuation give v=0, so h(t)q=0 on Gamma by(11). If h(t) were nonzero at a point, it would be nonzero on an open patch, forcing q=0 there, impossible. Thus h(t)=0 and independence gives t=0. Consequently the finite one-obstacle response derivative is injective over the REAL controls.

When only one member of a pair is moved, the derivative of the far-field difference has merely a possible minus sign; it remains injective. If both members move, injectivity is not automatic and is an explicit additional hypothesis in the stronger clause of the theorem.

## Lemma 7. Full nonlinear return test in the finite chart

Let F(t)=f_(D_2(t))-f_(D_1(t)), so the hypothetical base equality is F(0)=0. C2 differentiability from Lemma5 gives
    F(t)=A t+O_H(|t|^2).
Apply(10) separately to the TWO complete actual obstacles. At t=0 their original U values coincide on E. Parameter continuity yields, at fixed center z,
    Delta(t,a)
      :=f_(D_2(t) union B_a(z))-f_(D_1(t) union B_a(z))
       =A t+a b(z)+R(t,a),
    ||R(t,a)||_H <= C(|t|+a)^2.                         (12)
No coefficient of p changes in this subtraction.

Take Y=range_R A and choose a good z from Lemma4. For |t|<=M a, project(12) orthogonally onto Y^perp:
    ||Delta(t,a)|| >= a beta-C(M+1)^2 a^2.
It is >=a beta/2 when a is positive and sufficiently small. This proves the no-O(a)-repair clause even when A has a kernel.

If A is injective, the real linear map
    J:R^(m+1)->H_R, J(t,s)=A t+s b(z)
is injective because b(z) is outside range A. The unit sphere of the finite-dimensional domain is compact, so
    ||J(t,s)||>=sigma (|t|+|s|)
for some sigma>0 (absorbing equivalence of Euclidean and sum norms). Combining with(12) gives
    ||Delta(t,a)|| >= sigma(|t|+a)-C(|t|+a)^2
                    >= (sigma/2)(|t|+a)
whenever |t|+a<sigma/(2C). This is the requested NONLINEAR control estimate; it excludes any nearby exact positive-radius endpoint irrespective of the rate, regularity or chosen curve t(a).

Finite-dimensionality and injectivity are used exactly in the positive minimum sigma. Infinite-dimensional controls generally have no such bound.

## Lemma 8. Original legality, all backgrounds and differentness

The finite ambient charts preserve boundedness, complete one-sided C-infinity boundaries and connected exteriors by diffeomorphism. They can be supported in the active C084 enclosure, disjoint from every retained common component C, so none of C is deleted, moved or assigned a surrogate illumination. In that case every U_t and Phi_t still solves the complete original problem with C.

Choose the ball center inside an open set with compact closure in E and make both |t| and a small enough that a common positive clearance remains between the new sphere and both old complete walls. Adding this disjoint closed ball preserves exterior connectedness: any original exterior path can replace the portions meeting the new ball by paths in a slightly larger spherical collar wholly inside the old exterior; the two-dimensional sphere is connected. The new union is therefore an admissible original obstacle, with one additional disjoint smooth component.

Distinctness persists quantitatively. Since the base smooth obstacles differ, one has a closed positive-radius witness ball Q contained in one open material and disjoint from the closure of the other (by the regular-open one-sided charts, as in C084). Shrink Q if needed. Small ambient perturbations preserve a smaller witness ball in the same strict difference. The inserted common ball is in E and can be kept disjoint from this witness. Thus the two new enlarged obstacles remain different, independently of the far-field lower bound.

If a C084 active member has no material in K_*, choose the other member for the one-obstacle chart; at least one has a nonempty active wall because the active configurations differ. Smooth real bump profiles on that wall supply any desired finite number of independent parameters. This does not assume the active configuration itself is connected, nested, simple or star-shaped.

## Main scoped theorem and proof conclusion

The complete selected theorem is exactly STATEMENT.md, Parts(A)-(D). Lemmas1-3 prove(A); Lemma4 proves(B); Lemmas5-7 prove(C), including its full angular nonlinear estimate; Lemmas6 and8 prove(D). All geometry is actual and all original plane coefficients are unchanged.

This is NOT the final original target theorem. It proves that no prescribed finite nondegenerate real repair chart can absorb every sufficiently small common ball insertion at a hypothetical pair; in fact a dense open set of center choices defeats that chart locally. It does not infer that a hypothetical pair cannot exist without the insertion. Infinite controls, remote isolated matches, topology changes and a change of chart after seeing the forcing remain outside the quantified no-repair claim.

The first open original arrow is still: exclude or actually realize one nontrivial equal-data filled component with arbitrary retained physical background. The present exact response obstruction improves the attempted physical return map, but does not close that arrow.

## Reproducibility

Read the exact input and STATEMENT.md. Check the source-domain argument in Lemma2; check the finite-rank contradiction using N+1 distinct actual Green singularities; verify the scaled sphere equation and operator bounds(6)-(10); differentiate the fixed-domain variational problem to obtain(11); then apply the real finite-dimensional minimum estimate to(12). Run check.py with the permitted existing interpreter to reproduce the exact hostile algebra tests. These are auxiliary tests of inference boundaries, not simulations or certificates of an original obstacle pair. No numerical direct solver, downloaded runtime or finite angular truncation is used.

