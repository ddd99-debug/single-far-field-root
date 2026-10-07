# C087 independent geometry and endpoint tests

Status: AUTHOR_RESEARCH for newly derived assertions, pending an independent check. This is a nonauthor review preparation packet, not a review verdict on any current discovery author's frozen claim. Original terminal problem: UNRESOLVED.

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE NEW_CONTEXT. Configured model requirement gpt-6-astra/ultra; hidden backend UNVERIFIED. No descendants, model launches, verifier, control, Git, or service operations. Read original input and current C087 common/compact input only before the initial judgment. No old mathematical proof modules or current discovery drafts supplied a premise for the arguments below.

## 1. Exact original geometry and field obligations

The original object is a bounded open D in R^3 with a complete one-sided C-infinity boundary and connected G_D=R^3\closure(D). Its actual exterior total field is U_D=exp(ik x·d)+u_D^s, where k>0 and d are the fixed original values, the incident coefficient is one, U_D vanishes on every boundary component, and only u_D^s is outgoing. Boundary and material connectivity are not assumed.

An alleged second wall is a complete boundary only after one has specified the bounded open D_2 that it bounds and verified all of those conditions. A local parametrization, an intersection curve, a surface with an edge, a capped surface whose caps have not been checked, or a union envelope with a corner is insufficient. The field must be defined in the actual entirety of G_D2. No evaluation through a previously solid region is licensed by far-field equality alone.

## 2. Local rank obstruction and its exact scope

### Statement G1

Let V be an open subset of R^3 and let U=a+ib be C^1 on V. If an embedded C^1 two-dimensional surface Sigma through x_0 is contained in {U=0}, then rank D(a,b)(x_0)<=1. If instead rank D(a,b)(x_0)=2, the common zero set is a one-dimensional C^1 submanifold near x_0.

### Proof

For each tau in the two-dimensional tangent space T_x0 Sigma, differentiating the zero traces gives da(x_0)tau=db(x_0)tau=0. Thus T_x0 Sigma lies in the kernel of a map R^3 to R^2, whose nullity is at least two. Rank-nullity gives the asserted upper bound. At a rank-two zero, the C^1 submersion theorem gives dimension 3-2=1 for the local zero set.

The dependencies are elementary differential calculus and the submersion theorem. No Helmholtz equation, incidence, or outgoingness enters; hence G1 alone cannot settle the scattering problem.

### Rank one at a point is insufficient

For the entire Helmholtz field

    U(x,y,z)=sin(kz)+i[cos(kx)-cos(ky)],

both real components solve (Delta+k^2)w=0. At the origin, D(a,b) has rank one. Locally a=0 forces z=0, and b=0 forces x=y or x=-y, because cos(kx)-cos(ky)=-2sin(k(x+y)/2)sin(k(x-y)/2). Thus the common zero set is two crossing lines, not a wall. This field is an auxiliary entire illumination, not an original physical total field.

## 3. A zero-circle model with the exact original plane wave and outgoing remainder

### Statement G2

For any original k>0 and unit d, define r=|x| and

    U(x)=exp(ik x·d)-exp(i(kr-1))/(kr),       x != 0.

Then U is a Helmholtz solution away from the origin, its second term is outgoing, its incident term is exactly the prescribed coefficient-one plane wave, and its entire complex zero set is

    {x: |x|=1/k and x·d=0}.

In particular no open piece of any embedded two-dimensional surface lies in its zero set.

### Proof

The plane wave solves Helmholtz. For f(r)=e^(ikr)/r, differentiation gives f''+(2/r)f'+k^2 f=0 for r>0. Moreover f'-ikf=-e^(ikr)/r^2, so the outgoing Sommerfeld condition holds uniformly in direction. The outgoing term is -(e^(-i)/k)f.

At a zero, equality of moduli gives 1=1/(kr), hence r=1/k. Substitution then gives exp(ik x·d)=1. Since |k x·d|<=kr=1<2pi, the only allowed multiple of 2pi is zero, and x·d=0. Conversely every point satisfying the displayed circle conditions is a zero.

At such a point set e_r=x/r. Direct differentiation gives

    grad Re U = k e_r,
    grad Im U = k(d-e_r).

As e_r is perpendicular to d, their cross product has magnitude k^2, so G1 gives a regular zero curve at every point.

### Scope and the first false inference it detects

This is an exact singular-source model with the original incident wave, not an admissible obstacle field and not an original counterpair. The singular source remains at x=0. It refutes the bare implication 'original plane wave plus outgoingness plus a closed complex zero loop implies a complete sound-soft wall.' Every proposed cap necessarily leaves the zero set. It neither refutes nor proves the existence of other original-plane-wave fields with a second complete zero wall.

No floating-point values enter this argument. The included exact algebra script verifies the radial Helmholtz identity and the rank determinant; the global zero characterization above is analytic.

## 4. Connected exterior rules out nested boundary components

### Imported topological theorem, fully scoped

If Gamma is a connected compact C-infinity embedded orientable hypersurface without boundary in R^n, n>=2, then R^n\Gamma consists of precisely two connected open components, and each component has boundary Gamma. Since Gamma is compact, exactly one component is unbounded.

Source: Peter McGrath, *On the Smooth Jordan Brouwer Separation Theorem*, American Mathematical Monthly 123 (2016), pp. 292-295, Theorem 1; paper_id=McGrath2016SmoothJordanBrouwer; theorem_id=Theorem1; arXiv_id=none; DOI=10.4169/amer.math.monthly.123.3.292. Primary author PDF and extracted text are saved in sources/. The full proof was read: it uses a tubular collar, local constancy of the normal flux of the Laplace fundamental solution, zero flux on the infinity component, and a nonzero flux on the opposite collar. This is not a sphere-only theorem and places no genus restriction on Gamma.

Applicability: each component of a one-sided smooth physical boundary is embedded, compact, without boundary, and has a globally chosen outward normal supplied by D. Thus orientability is supplied, not guessed. Compactness also implies there are finitely many connected boundary components: a smooth manifold is locally connected, its connected components are open, and their open cover of a compact manifold has a finite subcover.

### Statement G3

Let D be an original admissible obstacle. For each connected component Gamma of boundary(D), let B_Gamma be the bounded component of R^3\Gamma. Then B_Gamma is exactly one connected component of D. Consequently distinct boundary components bound disjoint, nonnested material components. D has no hidden bounded fluid component and no connected material component with a nested inner boundary.

### Proof

G_D is connected and unbounded and does not meet Gamma. The separation theorem therefore puts all of G_D on the unbounded side of Gamma. Thus B_Gamma contains no point of G_D. If y in B_Gamma were a boundary point of D, a sufficiently small neighborhood lying in B_Gamma would, by the one-sided boundary hypothesis, contain exterior points of G_D. This is impossible. Each point of B_Gamma therefore lies in D rather than in either its boundary or G_D.

B_Gamma is connected, so it lies in a connected component C of D. Conversely C cannot cross Gamma: C is connected, is disjoint from Gamma, and meets B_Gamma, so the separation theorem puts all of C in B_Gamma. Hence C=B_Gamma.

Each connected component of D has nonempty boundary because D is bounded; taking a boundary point and the corresponding local connected half-ball identifies it with one of the B_Gamma already described. Thus D is the finite union of these bounded regions. A distinct Gamma' cannot be inside B_Gamma because B_Gamma is contained in D, whereas Gamma' lies in boundary(D).

### Hidden-fluid hostile test

For a=1/k and b=2/k compare the ball D_ball={r<b} with the shell D_shell={a<r<b}. Both are bounded open and have one-sided smooth complete boundaries. The shell has G_shell={r<a} union {r>b}, which is disconnected. On r>b use the ordinary physical exterior field of D_ball; on r<a set total field U=0 (hence scattered field -p). This solves the separated Helmholtz and zero-boundary conditions and has the same measured far field as the ball. It is not an admissible counterpair, exactly because G_shell is disconnected. The auxiliary example explains why selecting a hidden fluid pocket cannot produce an original counterexample without an access channel; adding such a channel changes the domain and requires a new exact field construction.

## 5. Smooth actual geometries can have infinitely many intersections

### Statement G4

There exist two admissible smooth star-shaped obstacles whose boundaries have infinitely many isolated transverse intersection circles accumulating at an equator. Their union and intersection envelopes are not C^1 at each transverse circle.

### Explicit construction and proof

For t in [-1,1] let

    f(t)=exp(-1/t^2)sin(1/t) for t>0,
    f(t)=0 for t<=0.

Every derivative on t>0 is a finite sum of terms exp(-1/t^2)t^(-m)sin(1/t) or exp(-1/t^2)t^(-m)cos(1/t). Each tends to zero at t=0, proving f is C-infinity and flat there. Fix 0<epsilon<1/2 and set rho(omega)=1+epsilon f(omega·e_3). Since |f|<=1, rho>=1-epsilon>0. Define

    D_1={x: |x|<1},
    D_2={0} union {r omega: omega in S^2, 0<r<rho(omega)}.

The map omega -> rho(omega)omega is a smooth embedding: it is injective and a tangent vector v is sent to (d rho)v omega+rho v, whose orthogonal tangential part rho v cannot vanish unless v=0. The radial defining inequality gives a one-sided boundary. Each exterior is connected since an exterior point can move radially outward to a sphere of radius 2 and then along that sphere. Thus these are actual admissible geometries; no matching far-field claim is made.

For each integer n>=1, t_n=1/(n pi) belongs to (0,1), f(t_n)=0, and

    f'(t_n)= -(-1)^n (n pi)^2 exp(-(n pi)^2) != 0.

Hence the latitude circles omega·e_3=t_n are transverse boundary intersections, mutually separated in the positive hemisphere, with t_n tending to zero. The negative closed hemisphere is a common boundary patch; it does not connect the isolated positive-latitude components. Thus there are infinitely many intersection components despite smooth compact original boundaries.

The union has radial function 1+epsilon max(0,f); the intersection has radial function 1+epsilon min(0,f). At every t_n the function f changes sign with nonzero derivative. Their one-sided derivatives are respectively 0 and f'(t_n), so neither envelope is C^1 there. Boundary switching at a transverse seam is therefore not a legal smooth obstacle operation.

### Scope

This disproves consequences asserted from smooth geometry alone. It does not show that a hypothetical original same-data pair has such intersections, nor refute a separately proved PDE restriction on that pair. A finite-intersection hypothesis or analytic-boundary hypothesis added to a uniqueness proof must be identified as extra unless derived for every original pair.

## 6. Zero traces do not permit arbitrary hidden-fluid gluing

### Statement G5

Let a smooth interface Gamma locally divide V into V_- and V_+, with n pointing from minus to plus. Let U_-,U_+ be C^2 Helmholtz solutions up to Gamma, and assume their value traces coincide. The piecewise function U solves the homogeneous Helmholtz equation distributionally on V if and only if its normal derivatives also coincide. More exactly,

    (Delta+k^2)U = (partial_n U_+ - partial_n U_-) delta_Gamma.

### Proof

For a compactly supported smooth test function phi, apply Green's second identity on each side. On Gamma the outward normals of V_- and V_+ are n and -n. The terms involving the common value trace times partial_n phi cancel. The remaining interface terms give the displayed normal-derivative jump paired with phi. A continuous jump density defines the zero surface distribution precisely when the density vanishes everywhere; local test functions prove necessity. This proves both directions.

For the explicit local test Gamma={z=0}, take U_+=sin(kz) and U_-=c sin(kz). Both zero traces and both side equations hold, but the assembled distribution is k(1-c)delta_{z=0}. Unless c=1 the seam remains an actual source. These are auxiliary local fields; the example claims no physical incidence or outgoingness.

An original-pair argument that uses the other actual field in hidden fluid may have the required matching already. That must be checked on its true domains and every seam; G5 does not declare such an argument false. The first invalid inference is specifically 'matching zero Dirichlet traces imply a source-free gluing.'

## 7. Endpoint failures that survive exact local calculations

Distinctness and admissibility must hold at the delivered finite endpoint.

* Diagonal collapse: D_1,n=B_1 and D_2,n=B_(1+1/n) are distinct admissible geometries at every n but have identical limiting obstacles. This is a geometry example, with no matching assertion. Even an independently obtained exact matching sequence would require separate noncollapse evidence before its limit supplied alternative B.
* Loss of smoothness: for 0<t<1 the solid torus

      D_t={(x,y,z): (sqrt(x^2+y^2)-1)^2+z^2<(1-t)^2}

  has a smooth embedded boundary and connected exterior. At t=0 its limiting boundary has a horn pinch at the origin. In a sufficiently small ball about the origin, its punctured boundary has two components, distinguished by z>0 and z<0: the equation at z=0 gives rho=0 or rho=2, and the latter is outside the small ball. A punctured neighborhood in a two-dimensional manifold is connected, so this boundary is not even a topological surface at the origin. Parametric or Hausdorff convergence by itself therefore does not preserve the required boundary class.

The exact endpoint should be supplied directly, or a convergence argument should prove all necessary geometric compactness and a quantitative noncollapse condition. For example, a positive lower bound on the Hausdorff distance of the two compact closures, together with convergence of each closure in that metric, prevents diagonal collapse. Such a bound is a sufficient certification mechanism, not an extra assumption permitted in alternative A.

## 8. What remains to be reviewed on a frozen candidate

The following is a review matrix, not a substituted theorem hypothesis list.

| Obligation | Required evidence | Failure exposed by this packet |
|---|---|---|
| Original pair or candidate geometry | Exact complete D_1,D_2 and true domains | Geometric toy is not a same-data pair |
| Whole complex zero wall | Both real and imaginary traces on every boundary point | G1/G2: zero curves and unchecked caps |
| Embedded one-sided C-infinity wall | Complete atlas or exact regular defining geometry | G4: switching envelope has corners |
| Exterior connectedness | Actual topology of each G_D | G3: shell hidden-fluid shortcut |
| No exposed source | Helmholtz equation everywhere in each G_D | G5: derivative jump sheet |
| Original incident field and outgoingness | p exactly fixed with coefficient one; remainder outgoing | G2 keeps these but still lacks a wall |
| Exact non-diagonal endpoint | D_1 != D_2 at a finite admissible endpoint | Section 7: diagonal and pinched limits |
| Original-pair reduction | Derive every new hypothesis from original same-data assumptions | G4 cannot itself impose finite intersections |

First open arrow for this review: a frozen complete candidate with an actual original-pair implication or exact admissible second wall must be supplied; no such candidate is asserted here. The strongest new arguments in this packet are explicit hostile tests and the component-filling consequence G3. None solves the original terminal problem.

## 9. Reproducibility and source boundary

Run the existing permitted interpreter on exact_checks.py; no third-party package is needed. The output is exact integer/Laurent-polynomial algebra, not a residual certificate. The mathematical proofs above establish the global and smoothness claims.

The primary McGrath PDF was downloaded to this directory and extracted using installed pdftotext. The attempted pypdf extraction failed because pypdf is not installed; no package was installed. Native searches and their stored responses are diagnostic grounding only; no uninspected retrieved theorem was imported. No old proof or current discovery author draft was a dependency. Full source details are in SOURCE_SCOPE.md.
