# Ordered independent verification

Run: 20260913T041244Z_850cc326d81b

RH_MODE = AUDIT_RH. History visibility: the supplied proof and statement, verification instructions, current tool implementation, and primary literature. No author history or prior verdict was used. The two bounded independent helpers were explicitly configured with gpt-6-astra / ultra.

Checks below follow the supplied mathematical order. They record the reasons for acceptance; reviewer agreement is not itself evidence.

## Section 0: Scope, hypotheses and spaces

Hypotheses: k>0 fixed; bounded smooth one-sided disjoint nested walls with connected obstacle exteriors; possibly multiple or empty components; nonzero actual global-inner-exterior Helmholtz field U=q+s; q entire, s outgoing; both complete wall traces vanish; real H^(1/2) wall velocities, complex L2 Herglotz densities, real target Y; complete shell eigenspace; actual normals/propagation.

- Strict nesting and compactness give separated nonempty walls; empty inner wall may be treated as zero trace space.
- U is smooth near outer wall because it lies inside the inner exterior; on both walls its derivatives are smooth multipliers.
- The use of rough velocities is explicitly only a bounded derivative extension, not nonlinear geometric existence.
- D_b empty forces D_a empty; codomain and eigenspace are zero and operator-obstruction assertions explicitly excluded.
- Original uniqueness and continuation are outside the scoped claims; no multiplicity condition is imported into the original target.

Critical errors: none. Gaps: none.

## Section 1: radial functions, equations (4)-(5), and outgoing series

- The j_l and y_l power series reproduce the radial ODE and the l=0/1 initial functions; the y-series denominators are odd and never vanish.
- For integer l>=1,m>=1, m|2l-2m+1|>=l, yielding a geometric tail for large l on each positive compact z interval; differentiated tails give the stated logarithmic-derivative error.
- The Wronskian j_l y_l'-j_l' y_l=z^-2 implies H_l has no positive real zeros and Im(kH_l'/H_l)=1/(kR^2|H_l|^2)>0.
- In the reversed finite radial polynomial, the hth coefficient ratio is bounded by z^h/h!: each (l-t)/(2l-t)<=1/2. The factorial and separated-radius geometric bounds justify the exterior expansions with Sobolev trace data.

Critical errors: none. Gaps: none.

## Section 1: actual exterior inverse and compact separated-wall maps

- The shifted positive H1 form is coercive. Its volume difference is compact by Rellich, and T_R+(N+1)/R has a compact H^(1/2)->H^(-1/2) diagonal by (4).
- The imaginary form identity kills every sphere trace coefficient; the exact natural DtN condition then supplies zero normal derivative. Outgoing expansion and unique continuation kill the homogeneous solution.
- A compact perturbation of the positive isomorphism has index zero, so zero kernel gives a bounded inverse. A trace lift gives arbitrary H^(1/2) inner Dirichlet data without any interior spectral nonresonance.
- Positive wall separation and local elliptic estimates bound E into every fixed H^j outer trace space, hence compactly into Y.
- Differentiation under the L2 Herglotz integral gives smooth bounded data; composing with the actual exterior inverse gives the same compactness for T.

Critical errors: none. Gaps: none.

## Section 1: eigenspace, shell components, and boundary continuation

- The bounded smooth shell has compact Dirichlet resolvent, finite-dimensional V, and smooth eigenfunctions by boundary regularity.
- Every shell component reaches Gamma_b: a path in the connected exterior of D_a to infinity must first leave D_b across its outer boundary. Thus a component cannot be hidden from all outer Cauchy data.
- Zero Dirichlet and normal data permit distributional extension by zero across a smooth boundary patch; interior elliptic regularity and analyticity imply local vanishing. This avoids an invalid analytic-boundary Taylor assumption.
- Connectedness of the outer exterior is separately needed later to propagate zero far field throughout that exterior.

Critical errors: none. Gaps: none.

## Section 2: equations (6)-(9), source construction and reciprocity

- A density g in H^(-1/2)(Gamma_b) defines a continuous source functional on the truncated H1 space; the already proved actual outgoing inverse supplies a unique H1 solution with zero inner trace.
- Across Gamma_b, continuity of the H1 trace and the distributional source sign give partial_nu w_exterior - partial_nu w_shell = -g.
- Bilinear Green identity produces equation (8); the inner term is zero from values of both fields, without assuming their derivatives vanish.
- Two outgoing fields have zero integrated bilinear Wronskian. Pairing the remaining regular plane with the outgoing expansion and j_l H_l'-j_l' H_l=i/(kR)^2 gives (9), including its 1/(4pi) factor and direction -hat{x}.
- Annihilation of every Herglotz density gives zero far field; the complete outgoing expansion and connected exterior of D_b give w=0 outside D_b. Continuity and the jump yield psi=w|Omega in V and g=partial_nu_b psi.
- Conversely zero extension of a shell eigenfunction produces exactly that negative surface source in the inner exterior, is outgoing, and by reciprocity annihilates all incident traces.

Critical errors: none. Gaps: none.

## Sections 2-3: real annihilators, both wall constraints, and range closure

- Finite angular harmonic densities are dense in L2(S2), and their Herglotz integrals are nonzero scalar multiples of finite regular solid Helmholtz harmonics; continuity gives the same closure.
- Every real continuous functional has Re<r,g> form. Because T is complex linear, real annihilation for eta and i eta forces complex annihilation; real coefficients of the PDE permit the required conjugation in (6).
- For psi zero on both walls, shell Green identity is integral_Gamma_b E(f) partial_nu_b psi = integral_Gamma_a f partial_nu_a psi; the obstacle-outward inner normal is opposite the shell normal.
- Arbitrary real smooth velocities yield exactly the two pointwise real-product conditions defining Z_U; no normal derivative is divided out.
- Zero real functional forces zero outer normal derivative, and the componentwise Cauchy uniqueness argument forces psi=0. Thus the parametrization is injective.
- Hilbert separation identifies the closed range closure as the common kernel of all these functionals. Its real codimension is dim_R Z_U, without claiming the actual range is closed.
- U restricted to the shell is a Dirichlet eigenfunction, and Re[overline(i gamma_i)gamma_i]=0, so iU gives the stated imaginary flux functional.

Critical errors: none. Gaps: none.

## Section 4: minimal multiplicity and the original plane phase

- For real-coefficient shell eigenproblem of complex dimension 2, independent real u,v constitute the real eigenspace basis and span V over C.
- Expanding Re[(overline(A)a+overline(B)b)(a+ib)] gives exactly (Re A)a^2+(Im A+Re B)ab+(Im B)b^2.
- On any patch where a+ib is nonzero, a constant projective normal direction would yield a nonzero real linear combination of the actual global u,v with zero Cauchy data. Unique continuation in the connected inner exterior contradicts their independence.
- A continuous nonconstant projective direction on a connected small patch has infinitely many values; a nonzero homogeneous quadratic has at most two real projective zeros. Thus A=ic, B=-c, c real, and psi=icU.
- Any real dependence of u,v produces a constant complex phase for U throughout the connected exterior. Along the plane direction, a nonzero plane amplitude oscillates with constant modulus while outgoing scattering and each fixed finite regular multipole are O(1/r), contradicting that phase.
- The proof neither assumes nor derives multiplicity two for every original-plane pair.

Critical errors: none. Gaps: none.

## Section 5: physical auxiliary two-ball construction

- The positive root T0 solves 2T0^2+15T0+75-20pi^2=0 and lies below 3pi^2; a>0 and a<pi follow, b=a+2pi, ab=T0.
- The l=0 determinant vanishes from separation 2pi. Direct expansion of the displayed l=3 numerators gives the factor (a-b)[15(a^2+b^2)-75ab-225-6a^2b^2], whose bracket is -3 times the defining polynomial in T0.
- The identity phi_l=-i H_l(a)j_l+i j_l(a)H_l gives the exact entire-plus-outgoing decomposition. The nonzero l=0 outgoing coefficient follows from j0(a)>0.
- The inner derivative is j_l'(a)y_l(a)-y_l'(a)j_l(a)=-a^-2 for both resonant degrees, proving equation (13).
- The k=1 normalization is a coordinate scaling; for the fixed general k>0 the physical radii are a/k,b/k and the radial fields use kr. This preserves the stated fixed-wavenumber claim.

Critical errors: none. Gaps: none.

## Section 5: complete spectrum and full degree-3 annihilator algebra

- For l>=1, energy plus the interval Dirichlet Poincare inequality makes each nodal interval longer than pi. A resonance on length 2pi cannot have an interior zero and must be the first radial eigenfunction.
- Since l=3 has its first eigenvalue 1, strict potential comparison excludes all l>3; l=1,2 have first eigenvalue below 1 and any higher eigenfunction would have a node, also excluding resonance at 1.
- The l=0 interval has exactly its second eigenvalue at 1. Completeness of angular harmonics therefore gives precisely dimensions 1+7=8.
- Parity separates equation (14) into equation (15), with K=Re(zeta overline(H)) a real harmonic of degree 3.
- A vanishing degree-6 component of P3 K means the homogeneous product Z3 K3 is divisible by r^2. The rank-three quadratic r^2 is irreducible, hence prime in C[x,y,z]; a nonzero homogeneous harmonic polynomial cannot be divisible by r^2, by repeated use of the displayed Laplacian identity.
- Thus K=0 and Re c0=0. Since Im zeta=v!=0, H=i zeta L for real harmonic L. The odd equation is -vL+cvP3=0, giving psi=icU. This uses all seven degree-3 angular modes, not only axisymmetric ones.
- No numerical cutoff, inherited certificate, or original-plane counterexample is used.

Critical errors: none. Gaps: none.

## Section 6: actual nonclosed range and finite-control non-Fredholmness

- For nonempty Gamma_b, actual nonzero U and Cauchy uniqueness ensure a nonzero normal derivative patch.
- The real oscillatory sequence sqrt(n) beta(y)cos(n y1) has bounded above/below H^(-1/2) norm and is weakly zero, by its two Fourier translates, rapid tail decay, and density of smooth H^(1/2) tests.
- On that fixed patch multiplication by gamma_b and its cutoff local inverse are bounded; normalized g_n=i gamma_b eta_n is still norm one and weakly zero.
- The real outer-wall adjoint pairing vanishes exactly because gamma_b h_b overline(i gamma_b eta_n) is purely imaginary. Compactness of the actual inner propagation and Herglotz term makes all remaining adjoint components tend to zero.
- The already established full annihilator theorem makes ker L* finite-dimensional. Weakly-zero g_n therefore approach unit distance from that kernel.
- If the range were closed, the bounded inverse theorem on the orthogonal kernel complement would imply dist(g,ker L*)<=C||L*g||, contradicting this sequence.
- With any finite set of entire incident fields the response is finite-rank and the same sequence works. Fredholmness would supply finite adjoint kernel and the same closed-range estimate, again a contradiction.
- The argument is for the actual operator in the specified norms; it makes no assertion that a particular plane-insertion residual lies outside the range or that a different analytic-width source inverse fails.

Critical errors: none. Gaps: none.

## Section 7 and repeated Main scoped theorem: dependency and scope accounting

- The repeated theorem is the conjunction of Sections 1-6 with the explicit empty-domain exception; the proof does not rely on prior verdicts.
- The external proposition is presented as methodological grounding and is explicitly not applied as a shell Runge theorem. Its text and contextual assumptions require separate primary-source verification.
- The supplied proof contains no construction of a plane endpoint, global continuation estimates, original full-class uniqueness proof, formalization or original-goal final audit. Those are explicitly outside its asserted conclusion.

Critical errors: none. Gaps: none.

## External reference

Proposition 3.4 and its contextual definition were checked against the [primary published article](https://link.springer.com/article/10.1007/s40687-021-00294-z). The exact domain, frequency, exponent and quotient-space conditions match. The proposition is methodological grounding; no shell density result is imported.

The required theorem search returned five unrelated statements, recorded in theorem_search_raw.json. Built-in web search then located the publisher text. The search miss is not mathematical negative evidence.

## Scope boundary

No first false or unsupported line was found in the scoped theorem. The first open original-goal arrow is actual continuation to a coefficient-free plane endpoint with admissible whole walls. This audit supplies neither that continuation nor a full-class uniqueness result or final original-goal audit.

No numerical computation or proof assistant was used. The only executable operations were retrieval and audit-artifact persistence.

