# Root sequential verification record

Run: 20260908T175938Z_014e66aaa827

RH_MODE: AUDIT_RH. Allowed history: the supplied complete statement, fourteen-section proof, and accompanying source/output text; no earlier verifier verdict.

The sections below were checked in their written order. Source-pending entries are resolved by the subsequent reference audit; computation-pending entries are resolved by the independent rerun. This record does not use either helper's conclusion as a premise.

## Section 1 — precise statement and branch hypotheses

Status at sequential pass: checked.

1. The object is exactly a coefficient-one incident plane plus finitely many distinct-center point jets, or the explicitly stated own-center Laurent amplitudes. The auxiliary class has a separate uniform O(|x|^-1) hypothesis.

2. All squared distances use the complex bilinear dot product. Nonzero real analytic branches on connected Omega containing the full far exterior are assumed, not inferred for arbitrary domains.

3. The theorem excludes every embedded C1 real two-dimensional zero patch. The compact smooth zero-boundary consequence follows by taking any surface chart.

4. No claim about arbitrary physical scattered fields, infinite representations, or unrestricted inverse-obstacle uniqueness is part of the conclusion.

Critical errors: none. Gaps: none.

## Section 2 — algebraic germs and external statement boundary

Status at sequential pass: checked_source_pending.

1. The cited Ax SF statement requires formal power series with zero constant term and Q-linear independence; the later proof explicitly subtracts constants.

2. Analytic algebraic real germs are locally Nash; real and imaginary parts of complex-valued algebraic analytic germs are algebraic over the real coordinate field by adjoining the conjugate germ.

3. Restriction to a Nash chart gives algebraic germs by composition of local semialgebraic graphs. For the actual roots/amplitudes, the displayed quadratic equations and Laurent expressions give direct algebraicity as well.

4. Only local Nash neighborhoods are required; no semialgebraicity of Omega is asserted or used.

5. Exact source existence, inequality sign, and scope remain reserved for the required subsequent reference audit.

Critical errors: none. Gaps: none.

## Section 3 — derivatives, decay, PDE, conjugation

Status at sequential pass: checked.

1. Differentiating r^2=xi.dot(xi), with r nonzero, gives partial_l r=xi_l/r and partial_l omega_nu=(delta_lnu-omega_l omega_nu)/r. The constraint is omega.dot(omega)=1, not a Hermitian norm.

2. Differentiation of exp(ikr) r^(-1-m)P yields exp(ikr)[ik omega_l r^(-1-m)P+r^(-2-m)(T_l-(1+m)omega_l)P]. Reindexing the latter contribution establishes (3.4), including the coefficient -m.

3. The base P_0,0=1 and induction imply the finite radial powers in (3.2) and P_alpha,0=(ik)^|alpha| omega^alpha. Consistency is needed only on the bilinear quadric.

4. Replacing each omega by (x-a)/r proves membership in the stated own-center Laurent ring.

5. The uniformly convergent large-R binomial series gives |r| comparable to R, bounded omega and Im r, and differentiated radial expansions. Hence amplitudes are uniformly O(R^-1).

6. The leading expansion (3.7) follows by multiplying the leading amplitude and exponential expansions. Differentiation of the convergent expansions gives (partial_R-ik)u=O(R^-2), the three-dimensional outgoing radiation condition.

7. The identities sum(partial_l r)^2=1 and Delta r=2/r give Delta f(r)=f''+2f'/r. For f=exp(ikr)/r this equals -k^2 f; Cartesian derivatives commute with Helmholtz.

8. Combining amplitudes at each center and deleting identically zero ones is legitimate even for nonzero coefficient arrays, including Helmholtz-generated cancellations. With none remaining the plane is nonzero.

9. Conjugation completion is finite and defines an involution on distinct centers. Conjugated roots are nonzero analytic roots for conjugate centers and outgoing near infinity.

10. If both roots are already present, uniqueness of the near-infinity determination and connected analytic continuation force equality on Omega.

11. For a real center Q=|x-a|^2>0 on Omega. The sign of its continuous root is constant and positive at infinity, hence r=|x-a| throughout Omega.

12. Coefficient/center conjugation and root substitution define A_j^# algebraically, agreeing with conjugation only on real x. This defines valid holomorphic expressions after complexification.

Critical errors: none. Gaps: none.

## Section 4 — regularization and algebraic zero polynomial

Status at sequential pass: checked.

1. A nonzero analytic function on a connected open set cannot have infinite vanishing order at any point. Positive integer orders on a nonempty zero surface have an attained minimum m.

2. All derivatives of order below m vanish on the whole surface. Removing one derivative from a nonzero order-m derivative gives g vanishing there with nonzero gradient at the selected point.

3. The analytic implicit function theorem supplies a regular level surface. The C1 embedded surface has injective tangent inclusion of equal dimension, so the inverse function theorem makes it locally open in that analytic level surface.

4. For polynomial f, the chosen g remains polynomial, giving a regular local Nash subpatch even when the original surface lies in the singular locus of f.

5. For a globally nonzero analytic algebraic B, its germ is nonzero by connectedness. Its irreducible minimal polynomial over C(x) cannot have zero constant coefficient.

6. Clearing rational denominators yields (4.2) with polynomial coefficients and P0 nonzero. The resulting analytic identity extends over connected Omega.

7. At every zero of B, P0 vanishes. P0 times its coefficient conjugate is a nonzero real polynomial, equal to |P0|^2 on real x; no reality assumption on B or its constants is needed.

8. The polynomial regularization therefore applies to any C1 surface contained in the zeros of such B.

Critical errors: none. Gaps: none.

## Section 5 — independence of algebraic exponentials

Status at sequential pass: checked.

1. After constant-difference grouping there are finitely many nonzero coefficients and nonconstant phase differences. At an interior base point, each has a first nonzero Taylor homogeneous term (subtract the phase difference's value first).

2. A direction avoiding the zeros of the finite product of these homogeneous polynomials exists over C. It keeps coefficients nonzero and phase differences nonconstant on the selected complex affine line.

3. For each algebraic defining equation, a nonzero parameter-polynomial coefficient can be included in these finite exclusions. Thus restriction preserves a nonzero defining polynomial and every restricted function remains algebraic over C(t).

4. The finite field extension generated by these germs admits a connected nonsingular compact algebraic curve model, where the germs are meromorphic functions. Ratios of coefficients and phase differences are in the same field.

5. A nontrivial relation of minimal nonzero term count has at least two terms. Division by one term produces (5.1) with nonzero meromorphic b_j and nonconstant meromorphic g_j.

6. Differentiation removes the constant term; meromorphic differential coefficients can be divided by dt to obtain coefficients in the same meromorphic function field. Minimality forces db_j+b_j dg_j=0 separately.

7. The identity db_j/b_j=-dg_j extends over the curve. A meromorphic logarithmic derivative has at most simple poles; a nonconstant meromorphic function on a compact curve has a pole of positive order, at which its differential has order at least two.

8. This contradiction proves independence. Constant phase differences are handled by grouping their coefficients with their nonzero constant exponential factors.

Critical errors: none. Gaps: none.

## Section 6 — exclusion of a nonreal incident-phase center

Status at sequential pass: checked.

1. For a=u+iv and beta=s+it, squaring r-z=beta gives Q_a-(z+beta)^2=0 without any positive-root assumption.

2. Expansion with the bilinear dot product gives L=-2(v+td).x+2u.v-2st and F=|y|^2-2u_perp.y-2(u_parallel+s)z+|u|^2-|v|^2-s^2+t^2.

3. A nonzero constant L gives an empty locus. A nonconstant L gives a real affine plane, and an embedded C1 surface in it is locally open.

4. If F vanished on such an open planar patch, its polynomial restriction would vanish identically. A two-dimensional tangent plane has a direction with nonzero d-perpendicular projection, where the h^2 coefficient of F(x+hw) is positive, contradiction.

5. If L is identically zero, v=-td; since v is nonzero, t is nonzero. The constant equation gives s=-u_parallel.

6. Substitution then yields F=|y-u_perp|^2, whose real zero set is only a line. This excludes every complex beta and every root determination for every nonreal center.

Critical errors: none. Gaps: none.

## Section 7 — real phase classes and Nash finishing lemma

Status at sequential pass: checked.

1. For a real center the root is the positive distance, so beta is real and gamma=beta+a_parallel=|x-a|-(z-a_parallel) is nonnegative.

2. The gamma=0 solution is only the forward axial ray. For gamma>0, squaring yields the stated paraboloid; conversely its value z-a_parallel+gamma=(|y-b|^2+gamma^2)/(2gamma)>0 recovers the unsquared equality.

3. The paraboloid is a connected analytic graph, is unbounded, and avoids its own center.

4. If two such graphs contain one C1 two-dimensional patch, its projection is open and their quadratic graph polynomials agree there. Comparing quadratic, linear, and constant coefficients forces equal gamma, b, and a_parallel; hence equal centers.

5. On a Nash zero chart, coordinates complexify to holomorphic algebraic germs. Nonzero roots remain holomorphic locally, and explicit Laurent amplitudes are algebraic; zero restricted amplitudes may be deleted.

6. Exponential independence forces the incident phase class to contain a source and gives (7.4). Section 6 excludes nonreal centers, and distinctness plus paraboloid uniqueness leaves exactly one real center.

7. The coefficient identity is therefore A_j=-exp(-ik beta_j), a nonzero constant on the chart.

8. The real center's own Laurent expression at positive distance is analytic on all R3 minus that center, regardless of any other source or branch.

9. The chart is open in the full connected paraboloid; analytic continuation of only this amplitude makes it that same constant on the entire paraboloid.

10. An unbounded paraboloid sequence eventually belongs to Omega's full far exterior, where this positive-distance expression agrees with the stipulated branch and tends to zero by uniform decay. This contradicts the nonzero constant.

Critical errors: none. Gaps: none.

## Section 8 — analytic chart, nonzero amplitudes, small cases

Status at sequential pass: checked.

1. Bounded Im r_j and amplitude decay imply U=exp(ikz)+O(|x|^-1) uniformly at infinity. Along a real ray perpendicular to d the plane is one, so Re U tends to one and is not identically zero.

2. Section 4 applied to Re U produces an analytic subpatch of any assumed C1 zero surface, still a zero subpatch for U by local openness.

3. A regular analytic surface admits the orthonormal graph chart (8.1) after shrinking and recentering.

4. If a retained, globally nonzero algebraic amplitude vanished identically on this chart, Section 4 would supply a Nash zero subpatch for U, contradicting Section 7.

5. Otherwise each restricted amplitude is a nonzero analytic function on connected O. Their finite product is not identically zero, so the chart can be shrunk around a common nonzero point.

6. The conjugated expressions are also nonzero there because they are actual conjugates on real points.

7. When the conjugation-completed set has M=1, its unique center must be real. The normalized zero equation gives |A_1|^2=1 since both phases have unit modulus.

8. A_1 A_1^#-1 is analytic algebraic on Omega and tends to -1 at infinity. Its zero chart yields a Nash subpatch via Section 4, again contradicting Section 7.

9. Thus the remaining argument may assume M>=2 without omitting empty-source, zero-amplitude, or single-real-center configurations.

Critical errors: none. Gaps: none.

## Section 9 — conjugate equations and slice fields

Status at sequential pass: checked.

1. For real x, conjugation sends exp(ik(r_j-z)) to exp(-ik(r_tau(j)-z))=E_tau(j)^(-1), because k and z are real and conjugate roots agree as proved in Section 3.

2. Dividing U=0 by its nonzero incident plane gives F=0; taking its real-point conjugate gives exactly G=0. The identities are then complexified without conjugating the complex parameter.

3. The common intervals satisfy |s|<a/4 and |lambda s+b|<a/2<a. They work for every listed real lambda and b.

4. The slice is regular since its e1 coordinate has derivative one. Its coordinate functions and z belong to K0=C(s,f(s,lambda s+b)).

5. Each r_j satisfies its quadratic polynomial over K0, so K/K0 is finite algebraic and trdeg_C K<=2.

6. All A_j and A_j^# belong directly to K by the explicit expressions. Their restrictions are nonzero field elements by (8.2).

7. Every h_j is holomorphic near the slice base point. Although K is a meromorphic germ field, the phase series themselves have no pole there.

Critical errors: none. Gaps: none.

## Section 10 — two constraints on every fixed slice

Status at sequential pass: checked.

1. In the closed-active case v_j=A_j E_j is nonzero and reindexing conjugation gives b_j=A_j A_tau(j)^#, hence G=1+sum b_j/v_j.

2. Eliminating v_M=-1-sum_{j<M}v_j and clearing the actual nonzero denominators gives (10.3) exactly.

3. In the polynomial ring over each fixed slice field K, all b_j terms have degree at most M-1. The remaining term has degree-M homogeneous part -(sum T_j)prod T_j.

4. The coefficient of T_1^2 T_2...T_{M-1} is -1, including M=2. No values or functional dependencies of b_j in K can cancel it.

5. Thus the M-1 remaining values satisfy a nonzero polynomial over K, giving relative transcendence degree at most M-2. Scaling by A_j in K does not change the generated field.

6. In the proper-active case choose ell outside I. Conjugation completion guarantees tau(ell) in I and ell differs from the eliminated j0 in I.

7. The elimination numerator H=1+sum_{I minus j0} A_j T_j is independent of T_ell and evaluates to -A_j0 E_j0, which is nonzero.

8. Exactly one term of G is A_tau(ell)^#/T_ell. Every other term, including a possible inverse of the eliminated variable, is independent of T_ell after substitution.

9. Choose a common denominator D for R using the remaining phase variables, nonzero coefficient factors and powers of H. It is a nonzero polynomial and evaluates to a nonzero field element.

10. The cleared expression C D+T_ell N, where C=A_tau(ell)^# is nonzero, has nonzero T_ell-constant coefficient C D. Hence it is a nonzero polynomial relation among the M-1 remaining values.

11. Both cases establish (9.6) for each actual slice, with no phase-fiber dimension, coefficient positivity, or generic-specialization assumption.

Critical errors: none. Gaps: none.

## Section 11 — Ax application and synchronization

Status at sequential pass: checked_source_pending.

1. The transcendence-degree tower gives trdeg_C K(E)<=2+(M-2)=M.

2. Each shifted phase h_j(s)-h_j(0) is an element of s C[[s]] and of K. Its exponential is E_j times the nonzero complex constant exp(-h_j(0)).

3. The field of shifted phases and exponentials in the stated Ax SF conclusion is therefore a subfield of K(E). Conditional on the exact cited SF, Q-independence of all M shifted phases contradicts the upper bound.

4. Negating that independence supplies a nonzero rational vector on every fixed slice. Formal equality becomes an analytic germ identity; differentiating and continuing on connected I_s gives (11.2).

5. For each fixed lambda, countably many rational q index sets B_q covering the uncountable interval I_b. At least one B_q is uncountable.

6. Exhausting I_b by compact interior subintervals yields an accumulation point of that B_q inside I_b. No measurability or closedness assumption is needed.

7. For every fixed s, the same set B_q is a zero set of the analytic function of b in (11.4). Thus it vanishes on all I_b by one-variable analytic continuation.

8. The shear (s,b)->(s,lambda s+b) has determinant one and an open image in O. The directional derivative therefore vanishes on an open subset, then on all connected O.

9. Every lambda has some rational nonzero q with this global directional identity. Countably many q cannot each cover at most one of uncountably many slopes; one q works for two distinct slopes.

10. Subtracting the two identities gives partial_v H_q=0 and then partial_u H_q=0. H_q is constant on connected O.

11. Dividing this constant identity by ik, which is nonzero, gives (11.5) with a possibly complex B0. No assertion that the radius constant is real is required.

Critical errors: none. Gaps: none.

## Section 12 — independent radius monodromy

Status at sequential pass: checked.

1. The vector V(t)=(1-t^2,i(1+t^2),2t) is nonzero for every t and satisfies the complex bilinear identity V.dot(V)=0.

2. For b=a_ell-a_j, direct expansion gives Q_ell(a_j+s V)=b.dot(b)-2s b.dot(V). If this polynomial vanished identically, the three coefficients of b.dot(V) would force b=0, contrary to distinctness.

3. The finite product of these nonzero polynomials and s is nonzero in C[s,t]. Choosing a point where it is nonzero gives Q_j(p)=0, every other Q_ell(p)!=0, and gradient Q_j(p)=2s V!=0.

4. The complement V of the finitely many zero quadrics is path connected: on the affine complex line between any two points, each restricted polynomial is nonzero at parameter zero and hence has finitely many roots; a complex parameter path avoids their union.

5. Near p, Q_j is a holomorphic coordinate. Shrinking a coordinate polydisc preserves Q_ell!=0 for ell!=j and permits their single-valued holomorphic square roots.

6. A small punctured-coordinate loop flips the square root of Q_j exactly once and leaves every other root unchanged.

7. At any real x* in Omega, the specified real analytic roots complexify to holomorphic germs. A proposed real-open identity in (12.1) becomes a zero holomorphic germ by its Taylor coefficients.

8. All roots can be analytically continued along paths in the quadric complement because none of their radicands vanish there.

9. Connecting to the local loop and returning along the reversed path flips only r_j: continuation along a path is invertible and commutes with negation, so all connecting signs cancel.

10. The polynomial term is single-valued. Subtracting the continued zero identity from the original gives 2q_j r_j(x*)=0, forcing q_j=0.

11. Repeating separately for every j excludes any nonzero constant-coefficient radius combination equal to a polynomial. Only the proposed algebraic identity is continued, not the physical field or real surface.

Critical errors: none. Gaps: none.

## Section 13 — completion

Status at sequential pass: checked.

1. The synchronized combination B is globally real analytic and algebraic on the stipulated Omega, since its roots have these properties and B0 is a complex constant.

2. Equation (11.5) makes B vanish on the actual analytic zero chart; Section 12 makes B nonidentically zero on Omega for the nonzero rational vector obtained.

3. Section 4 then produces a nonzero real polynomial vanishing on the chart and a Nash subpatch still contained in the zeros of U.

4. This contradicts the Section 7 Nash finishing lemma. The empty-source, zero-amplitude and M=1 cases were independently disposed of earlier.

5. Subject to the external SF statement being verified, the contradiction proves the complete C1-patch exclusion for the stated broad class and hence all finite-order point jets.

Critical errors: none. Gaps: none.

## Section 14 — scope and accompanying computation boundary

Status at sequential pass: checked_computations_pending.

1. The proof does not import earlier candidate results or earlier verifier verdicts as premises; no such verdict was used in this verification.

2. The conjugate-center, slice-specialization, complex-constant, independent-monodromy, nonreal-center, and own-amplitude continuation distinctions match the actual preceding arguments.

3. The finite algebra programs are presented only as checks of displayed polynomial formulas. The proof itself supplies the all-M, all-order, analytic and transcendence arguments.

4. Code inspection finds integer sparse-polynomial arithmetic, formal i reduction, and exact reduction modulo omega.dot(omega)-1. No floating-point tolerance is used.

5. The first code tests the indicated M=2,...,8 phase coefficients and representative involutions, not every finite M. The manuscript's symbolic degree argument handles all M.

6. The second code tests the 35 multiindices of total order at most four, derivative-path agreement on the bilinear quadric, first and second derivatives, and the Laplacian amplitude. The manuscript induction handles every finite order.

7. Claims about author's prior operational actions and private archive provenance are not mathematical premises. Independent source retrieval and independent reruns are reserved for subsequent evidence checks.

Critical errors: none. Gaps: none.

