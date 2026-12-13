# Part C complete physical foundations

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


# Part C complete arbitrary-domain proof

# Arbitrary-pair defect reduction without a smooth-chamber assumption

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE targeted dedup. Author-side complete scoped argument; not independently verified. This is a necessary-condition theorem for the exact original physical class, not a proof of original alternative A or a construction for B.

## Exact selected statement

Fix k>0 and d in S^2. Let D_1,D_2 be distinct bounded open one-sided C-infinity obstacles in R^3, each with connected exterior G_j=R^3 minus closure(D_j). Let U_j=p_d+s_j be their actual sound-soft total fields, with only their scattered parts outgoing for the SAME coefficient-one plane p_d(x)=exp(ik x dot d). Assume their full complex far fields agree. Let G_infinity be the unbounded component of G_1 intersect G_2.

After interchanging indices if necessary, the open set

    Omega = G_2 minus closure(G_infinity)

is nonempty and bounded. Its boundary need not be smooth or Lipschitz. The field U_2 has zero continuous trace on its whole boundary. Every connected component V of

    {x in Omega : U_2(x) != 0}

is a bounded connected component of the GLOBAL nonzero set {x in G_2:U_2(x)!=0}, and has all the following properties:

1. U_2 restricted to V belongs to H_0^1(V) and is a Dirichlet eigenfunction at k^2. Its real and imaginary parts are linearly independent over R, so the real Dirichlet eigenspace at k^2 has dimension at least two.
2. For J=Im(conj(U_2) grad U_2), integral_V J dx=0. The scalar J dot d takes both signs in V.
3. There is a closed piecewise smooth loop gamma in V for which (2pi)^-1 integral_gamma Im(dU_2/U_2) is a nonzero integer. No smoothness, regular-vortex, finite-perimeter or finite-component hypothesis on the zero set is needed.
4. There exists x in V with |s_2(x)|>1.

There are finitely many such V. More precisely, if a cube Q of side L contains closure(Omega) in its interior and N is their number, then

    2N <= #{n in {1,2,...}^3 : pi^2(n_1^2+n_2^2+n_3^2)/L^2 <= k^2}.

The same assertions about any bounded global nonzero component hold for any one original physical total field, without assuming a second obstacle exists. The pair hypothesis guarantees at least one such component for one member of the pair.

## Dependencies and scope

The standalone accompanying file `CARRYING_FOUNDATIONS.md` gives the exact original-wall regularity, outgoing comparison, analytic continuation and traveling-plane facts used below. It is part of the intended submission dependency packet.

Only standard direct-problem regularity for smooth sound-soft boundaries, the outgoing far-field expansion, Rellich uniqueness, and real-analytic unique continuation for constant-coefficient Helmholtz solutions are used from scattering theory. Here their exact needed contents are: U_j is C-infinity up to each physical wall from its exterior and has trace zero; s_j and its first derivatives are O(1/r); equality of scattered far fields gives equality of scattered fields on the unbounded common exterior; a real or complex Helmholtz solution zero on a nonempty open subset of a connected domain is zero throughout it. The complete carrying local files actually read are `results/c018_original/C018_NATIVE_LEAD_001/phase_010/P.md`, Lemma 2, and `results/c018_original/C018_NATIVE_LEAD_001/phase_013/P.md`, Section 6. The first supplies the outgoing spherical-harmonic/analytic-continuation derivations. The second is the predecessor current and phase argument, with an explicitly smooth bounded chamber. Its current identities and arctangent strategy are NOT claimed as new. The added result here is their direct application to canonical defects and GLOBAL nonzero components for arbitrary original pairs, with a different distance-cutoff estimate that removes all chamber-boundary regularity premises. No continuation through a physical solid is used. The proof below includes every rough-domain and topological step; it does not import a historical verdict.

The frequency-independent elementary Sobolev ingredients are mollification on compactly contained open sets and the sine-series energy identity for a cube. The latter is stated and used explicitly in Section 7. No external specialized theorem is needed as a black box. Native theorem searches were made for the nontrivial cutoff and defect claims; they did not return the desired theorem. A primary Kress article was located giving the classical irregular-domain Schiffer reduction, but no result from that article is a premise of this self-contained reduction.

## 1. The canonical bounded open defect is genuine

A one-sided smooth obstacle is regular open: D_j=int(closure(D_j)). If each D_i were contained in closure(D_{3-i}), their closures and then their interiors would agree. Thus distinctness permits an index choice with a nonempty ball B contained in D_1 minus closure(D_2). The ball is disjoint from closure(G_infinity), since every point of B lies strictly inside D_1. Hence B is contained in Omega. Outside a sufficiently large ball both obstacles are absent and all points belong to G_infinity. Omega is therefore bounded and nonempty.

The boundary inclusion for differences of open/closed sets gives

    boundary(Omega) subset boundary(G_2) union boundary(G_infinity).

Also boundary(G_infinity) is contained in boundary(D_1) union boundary(D_2). To verify this last assertion, a point away from both physical walls is either in the interior of an obstacle, where no G_infinity point approaches, or in an open ball contained in G_1 intersect G_2. If such a ball meets G_infinity, its connectedness puts the entire ball in that component. Such a point cannot be on its boundary.

On boundary(G_2), U_2 has trace zero. If x lies on boundary(G_infinity) and in G_2, then x lies on boundary(D_1). A sequence in G_infinity tends to x. There U_1=U_2 by Rellich and continuation. Continuity of U_1 up to its physical wall and smoothness of U_2 near x give U_2(x)=0. At points on both walls the own-wall zero trace suffices. Thus the zero trace on boundary(Omega) is proved without equating the fields in a bounded overlap pocket.

## 2. A uniform Lipschitz zero extension

On a fixed large ball define W=U_2 on G_2 and W=0 on closure(D_2). This is locally Lipschitz, and has a finite Lipschitz constant C on a slightly smaller enclosing ball. Indeed in each smooth boundary chart, U_2 is C^1 up to the wall and has value zero on the wall. Extending it by zero across the graph preserves a bounded weak gradient: the potential distributional jump term is the trace jump, which is zero. A finite chart cover of the compact physical wall, together with ordinary interior charts, gives W in W^{1,infinity} on an enclosing ball. Its continuous representative is Lipschitz there by integration along line segments (or mollification and passage to the uniform limit). This argument retains every normal derivative; it only establishes a first-order Lipschitz bound, not a source-free Helmholtz extension.

Let V be a connected component of Omega intersect {U_2!=0}. Open subsets of R^3 are locally path connected, so their components are open. Every point of boundary(V) either lies on boundary(Omega), where W=0, or is an interior point of Omega where U_2=0. Otherwise a small connected ball with U_2!=0 would merge that point into V. Thus W=0 on the whole boundary(V).

For x in V, the nearest boundary point gives

    |U_2(x)| <= C dist(x,boundary(V)),    |grad U_2(x)| <= C.       (1)

A global nonzero-set path from V to a point outside Omega would have a first exit from Omega at a point in G_2 with U_2=0, impossible. Consequently V is itself a component of the global physical nonzero set and is bounded. Since U_2 cannot vanish on any open ball of G_2, Omega has at least one such V.

## 3. The rough-domain cutoff lemma

For any bounded open V as above put delta(x)=dist(x,boundary(V)) in V. Let chi_epsilon be zero for delta<=epsilon, one for delta>=2epsilon, and affine in between. It is Lipschitz, supported compactly in V, and |grad chi_epsilon|<=1/epsilon almost everywhere. Write

    E_epsilon={x in V : delta(x)<2epsilon}.

Because every point of V has positive distance from its complement and V has finite volume,

    |E_epsilon| -> 0                                             (2)

by continuity of Lebesgue measure under decreasing sets. No O(epsilon) rate is asserted. From (1), on E_epsilon,

    |U_2 grad chi_epsilon| <= 2C,
    |J| <= |U_2||grad U_2| <= 2C^2 epsilon.                       (3)

It follows that chi_epsilon U_2 -> U_2 in H^1(V): the ordinary function/gradient errors are supported in E_epsilon and dominated, and the additional product-gradient term has squared integral bounded by 4C^2|E_epsilon|. Each compactly supported H^1 function chi_epsilon U_2 can be approximated by smooth compactly supported functions using mollification inside V. Hence U_2 belongs to H_0^1(V). The interior PDE extends from compact tests to H_0^1 tests by density, and gives its weak Dirichlet eigenfunction identity.

The exact hostile geometry in rough_cutoff_test.py is Omega_*=[(0,1) minus {1/n:n>=1}] times (0,1)^2. Put epsilon_N=1/[10N(N+1)]. Each of the first N x-intervals (1/(n+1),1/n) has length at least 10epsilon_N, and its two endpoint layers remove length 2epsilon_N. The three-dimensional layer volume is therefore at least 2N epsilon_N, so its ratio to epsilon_N is unbounded. Conversely, splitting after the first N intervals gives a layer-volume upper bound 2epsilon_N N+1/(N+1)+4epsilon_N, which tends to zero. Thus there is no O(epsilon) estimate, but (2) holds. The script checks the exact trimmed-interval sum with fractions. Omega_* is not asserted to be a physical defect; it attacks the analytic proof step that would incorrectly require an arbitrary open set to have a regular collar.

A second hostile test uses ACTUAL admissible obstacle geometries: D_1=B_2(0) and D_2=B_1(e_3). No same-data assertion is made for them. The resulting geometric defect B_2(0) minus closure(B_1(e_3)) has a cusp at 2e_3, showing why smoothness of each original wall does not imply even a Lipschitz defect. Write rho=(x_1^2+x_2^2)^(1/2), t=2-x_3 near this point. The two top walls have heights t_o=2-sqrt(4-rho^2) and t_i=1-sqrt(1-rho^2); the defect lies between them. For every 0<rho<=1/2, squaring positive quantities gives

    rho^2/4 < t_o < rho^2/3 < rho^2/2 < t_i < 2rho^2/3.

Every ray from the cusp with positive t component has t linear in distance and therefore exceeds the O(rho^2) upper wall for small distance. A tangential ray has t=0 and lies below the positive lower wall; a negative t ray is outside the outer ball. Thus no straight inward ray exists, and in particular the interior-cone property of a Lipschitz domain fails. cusp_geometry_test.py preserves exact rational square-difference checks, not fitted or floating-point boundary samples. The new cutoff proof works for this geometry whenever the required zero trace holds; it does not claim that these two balls have such same-data traces.

## 4. Current moments and both signs

Inside V, div J=0, since Delta U_2=-k^2 U_2. Use the compactly supported Lipschitz test chi_epsilon(x) x_l, justified by smooth approximation. Then

    integral_V chi_epsilon J_l = -integral_V x_l J dot grad chi_epsilon.

By (3), the absolute value of the right side is at most a constant times |E_epsilon|, which tends to zero. Dominated convergence on the left yields integral_V J_l=0 for each coordinate l.

The real-analytic function J dot d cannot vanish identically on a nonempty open V. If it did, its real-analytic continuation in connected G_2 would vanish throughout G_2, whereas at infinity

    J dot d = k + O(1/r).

The last equality follows from U_2=p_d+s_2, grad p_d=ik d p_d, and the first-derivative outgoing estimates. Thus J dot d is not identically zero in V. Its continuity and zero integral force both positive and negative values.

## 5. The phase period requires no regular zero set

Suppose U_2 has a single-valued smooth real phase phi in V, so U_2=|U_2| exp(i phi). Then

    J=|U_2|^2 grad phi,
    |U_2|^2 |grad phi|^2 <= |grad U_2|^2.                        (4)

Test div J=0 with chi_epsilon atan(phi). This is legitimate on a compact subset of V, where U_2 is bounded away from zero. Smooth approximation handles the distance cutoff. The identity is

    integral_V chi_epsilon |U_2|^2 |grad phi|^2/(1+phi^2)
       = - integral_V atan(phi) J dot grad chi_epsilon.           (5)

The right side is bounded by pi C^2 |E_epsilon| using (3), and hence tends to zero. The left side tends to the full nonnegative integral by (4), boundedness of grad U_2 and dominated convergence. Therefore grad phi=0 throughout V.

For some real alpha, Im(exp(-i alpha)U_2)=0 on V. This is a real Helmholtz solution, so unique continuation makes it zero throughout G_2. Fix e perpendicular to d and put x=c d+R e. As R tends to infinity, s_2(x) tends to zero, and the asserted zero imaginary part would imply sin(kc-alpha)=0 for every real c. This is impossible. No phase lift exists on V.

The one-form Im(dU_2/U_2) is locally the differential of an argument. Its integral over any closed piecewise smooth loop is 2pi times the winding number of the nonzero complex curve U_2 composed with that loop. If all periods vanished, integration from a basepoint along paths in connected V would define a single-valued smooth phase. Therefore some period is a nonzero integer multiple of 2pi. No representation of the zero set by regular vortex curves has been used.

## 6. Two independent real eigenfunctions and strong-scattering overshoot

The real and imaginary parts of U_2 belong to H_0^1(V) and solve the same real eigenvalue problem. If they were real-linearly dependent, U_2 would have constant complex phase on V, already contradicted by the final paragraph of Section 5. Hence the eigenspace dimension is at least two.

If |s_2|<=1 throughout V, then q=U_2/p_d=1+s_2/p_d lies in the closed unit disk centered at 1 and never vanishes. Every nonzero point of this disk has strictly positive real part. The principal argument of q is thus smooth and single valued. The function phi=k x dot d+arg q would be a phase lift of U_2 on V, contradicting Section 5. Therefore some point of V satisfies |s_2|>1. This is a necessary overshoot, not a realization method.

## 7. Finite number of bounded nonzero components

For a cube Q of side L, the normalized sine products indexed by n in {1,2,...}^3 form an orthonormal basis of L^2(Q), with Dirichlet energies lambda_n=pi^2|n|^2/L^2. For f in H_0^1(Q), its sine coefficients obey integral|grad f|^2=sum lambda_n |f_n|^2. This follows first by product integration by parts for smooth compactly supported f and then by H_0^1 density and the one-dimensional Fourier-sine expansion.

Select any finite collection of components V_1,...,V_M. On each choose two L^2-orthonormal real eigenfunctions in the span of Re U_2 and Im U_2. Their zero extensions belong to H_0^1(Q), by Section 3 and smooth approximation, and are mutually L^2 orthonormal. Their Dirichlet energy inner products equal k^2 times their L^2 inner products: within one V this is the weak eigenfunction identity, and distinct supports give zero cross products. Thus every vector in their 2M-dimensional span has energy k^2 times its norm squared.

Let B be the number of sine modes with lambda_n<=k^2. If 2M>B, a nonzero vector in the span is orthogonal to all those B modes. Its sine expansion then has energy strictly larger than k^2 times its norm squared, a contradiction. Thus 2M<=B for every finite collection. The total number N of components is finite and obeys the displayed bound. This uses no regularity of their boundaries.

## 8. First remaining physical implication and exact terminal effect

The proof carries an arbitrary original same-data pair to bounded GLOBAL nonzero components with phase circulation and multiple Dirichlet eigenspaces. It removes the smooth-chamber proviso in phase013, including inaccessible common-exterior pockets and critical zero boundaries. It does not show that the physical zero set cannot separate such components. The original plane/radiation behavior only trivializes phase sufficiently far away. Moving an interior period loop to that region would have to cross the zero separator or an obstacle unless a new global argument is supplied.

Exactly one first open arrow remains for this branch:

    Exclude (or physically realize with a second admissible wall) a bounded component
    of the nonzero set of an actual coefficient-one-plane sound-soft total field.

The abstract topology, the current integral and the finite cube bound do not close this arrow for arbitrary obstacle size and topology. Original alternatives A/B remain unresolved. Reproduction: run rough_cutoff_test.py with the installed interpreter; the rest is the complete analytic argument above. No native verifier was called by this support worker.


