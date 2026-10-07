# Separate independent review of the complete exterior flow countertest

Terminal verdict: CHECKPOINT.

Reviewer R_DEPENDENCY is a nonauthor of this extension. R_PHYSICS is its AUTHOR, despite separately reviewing other material. The exact reviewed author object is `reviews/R_PHYSICS/global_followthrough/AUTHOR_RESEARCH_COMPLETE_FLOW.md`, SHA256 `3f0af4e2cadef547bb20344753250dec673be83cc26bca0b536562a70f2be8db`. I read its COMPLETE statement and proof, the COMPLETE B4 carrying foundations, and the relevant COMPLETE phase013 S/P all-mode physical construction and boundary-phase derivation. No other reviewer verdict is a premise. This is not native verification or original-target acceptance. Configured model requirement gpt-6-astra/ultra; backend identity UNVERIFIED; RH_MODE=RETHLAS_ONLY.

## Exact theorem and outcome

For any actual original sound-soft total field `U=a+i b` on its connected smooth-obstacle exterior `G`, the vector field `X=grad a cross grad b` is real analytic and divergence free in G, tangent to both scalar level sets, and zero on every physical wall. Its zero extension to the solid is bounded and globally Lipschitz. It generates a complete flow preserving G, U and exterior volume, for every positive and negative real time. There are actual nonempty obstacles for which X is nonzero on an exterior open set and has no affine germ anywhere in G.

No gap was found in that exact statement. The analytic claim is ONLY on G. The extension through the wall is Lipschitz, and need not be analytic or C1 there. The construction is field dependent, preserves one given U, and produces no new boundary or obstacle. It is a valid hostile test to universal rigidity asserted for all complete analytic divergence-free EXTERIOR flows preserving U. It says nothing against a theorem requiring a common generator chosen independently of U, an analytic extension through the whole solid, a Euclidean symmetry, or a symmetry of the Helmholtz operator acting on all fields.

## Independent analytic checks

The scalar triple products give `X.grad a=X.grad b=0`. The divergence identity is `div(grad a cross grad b)=grad b.curl(grad a)-grad a.curl(grad b)=0`. These identities require only smoothness and do not use the scattering equation as a hidden global symmetry assertion.

At every original wall, both a and b have constant trace zero, so their gradients are normal to that wall and hence parallel. Thus X vanishes on ALL physical boundary components, regardless of obstacle topology. Smooth exterior wall regularity provides bounded second derivatives in a finite compact wall cover. Interior compact sets give the remaining local bounds.

At infinity, the two plane gradients are `-k sin(kx.d)d` and `k cos(kx.d)d`; their cross product vanishes identically. Every remaining term in X contains a scattered first derivative, so X=O(1/r). Differentiating the zero plane-plane expression still gives zero. Every remaining term in DX contains a scattered first or second derivative, so DX=O(1/r). The second-derivative scattered estimate is available directly from the B4 foundation's fixed-sphere Green representation: differentiating its separated kernel twice in x keeps an O(1/r) bound with compact smooth source data. The author explicitly supplies that extension of the displayed first-derivative formula. Thus X and DX are uniformly bounded over G.

For the zero extension B, integration by parts gives `partial_j B_i=1_G partial_j X_i`: the only putative wall term is multiplied by the zero trace of X_i. This does not erase the nonzero Helmholtz source of U; B is a different, first-order vector field. Therefore B belongs to W^(1,infinity)(R3), is bounded, and has the continuous representative specified by zero extension. Global mollification gives a uniform Lipschitz bound and local uniform convergence to B. Integrating along any line segment and passing to the limit gives the claimed global Lipschitz estimate, without requiring the exterior to be convex.

Global Lipschitz continuity gives unique short-time ODE solutions, while bounded speed prevents finite-time escape. Iteration works in both time directions, giving a complete flow with inverse at negative time. All points of the closed solid are equilibria. An exterior trajectory cannot meet a wall at finite time: uniqueness for the initial value problem at that time would make it the constant equilibrium trajectory throughout. This argument addresses the boundary-completeness issue missing from a mere local flow-box construction.

Each finite trajectory segment is a compact subset of the OPEN exterior, so it has a positive distance from the complement. Local analytic ODE dependence can therefore be composed finitely many times along that segment. This proves analyticity of the flow on G at each finite time; no analytic extension of B across the wall is used. Differentiation along the flow gives `dU/dt=0`. The variational equation and `div X=0` give determinant one for its spatial derivative. The inverse flow makes each map a diffeomorphism of G, and the ordinary change-of-variables formula gives exterior volume preservation.

## Actual nonzero example: source and quantifiers

The relevant supplied local theorem is phase013 `S.md` part 2 with carrying `P.md` Sections 1–3, not a numerical vortex locator or accepted-response summary. Its small positive parameters epsilon and tau specify the whole smooth strictly convex radial obstacle. The physical change of variables is `y=kx/epsilon`; consequently `exp(i epsilon y.d)` is exactly the original coefficient-one `exp(ikx.d)`. No k or incidence replacement survives that scaling.

The source solves the complete Dirichlet problem by the outgoing all-mode DtN map and a full inverse near the zero-frequency reference. The finite harmonic calculation differentiates that full solution; it does not replace the nonzero-parameter field by finitely many modes. The exact boundary-normal phase coefficient at the highest support point is

`Im(conjugate(f) grad_boundary f).e / |f|^2`

`= epsilon tau[-6/5+O(epsilon)+O(tau)]`.

I checked the source's derivation: the displaced support point contributes `-3 tau`, the shape-ratio bracket contributes `+9 tau/5`, giving `-6 tau/5`. Analytic divisibility by both parameters follows from vanishing on each parameter axis, so the remainder is jointly controlled for independently small positive parameters. Thus f and the displayed phase derivative are nonzero in an actual small parameter rectangle. This exact existence result, not the already old backflow conclusion, supplies nontriviality of X here.

In normal/tangential coordinates, the whole zero trace gives `U=n f(s)+O(n^2)`, `partial_n U=f+O(n)` and `partial_s U=n partial_s f+O(n^2)`. Thus

`Im(conjugate(partial_n U) partial_s U)`

`=n Im(conjugate(f) partial_s f)+O(n^2)`.

The coefficient is nonzero at the selected point. For sufficiently small exterior n>0 this is the nonzero determinant of the derivatives of `(a,b)` in the two independent coordinate directions. Hence the ambient gradients have rank two and X is nonzero on an exterior open patch. The physical scaling multiplies the relevant determinants by positive nonzero factors, preserving rank. No zero of U is required. The optional source claim of a zero-free whole exterior is separately carried in P Section 5 and is consistent with this rank-two patch.

## Non-affinity and terminal limits

If X agreed with `A x+c` on an exterior open set, real-analytic continuation on connected G would give that equality on all of G. Along every far ray, X=O(1/r); dividing by r gives `A theta=0` for every theta, hence A=0, and then taking the limit gives c=0. That contradicts the actual nonzero patch. Thus there is no affine germ, not merely no globally affine formula.

The final polynomial-annihilator phrase is valid when its operator is understood as the Lie derivative `L_X=X.grad`: `P(z)=z` gives `P(L_X)U=0` as a full exterior germ. It does not say that the nonlinear flow commutes with Helmholtz on arbitrary functions or transports an obstacle to a distinct one. The wall points are fixed equilibria. This flow does not construct any bounded global nonzero component or equal-data pair.

The first original open arrow remains realizing two distinct admissible whole zero walls with equal full data, or excluding all such walls. The complete-flow construction closes an auxiliary completeness question and refutes an overly broad flow-rigidity implication; it does not close that physical arrow. No new computational certificate or native service request was made or inherited. Root reports req1 as 1 submitted / 1 completed / 0 pending, with this extension outside its accepted statement.

## Reproduction and bindings

The argument is analytic. Reproduce it from the bound author object, B4 `CARRYING_FOUNDATIONS.md`, and phase013 `S.md`/`P.md`; all are in `FINAL_SOURCE_BINDINGS.json`. The original source hashes are `34669c992eb43281b94521973060e321d08831c60e9f3cc05e010ffee111a75d` for S and `e76610b3a2817510a1eae8ac1815497e8f1c5a0a079403b572e58d31b9d32a5a` for P. No full historical numerical certificate is needed by this flow result.
