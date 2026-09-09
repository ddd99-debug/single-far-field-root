Run_id: 20260909T033352Z_6c9289add177. Statement: # Uniform physical separation from the visible exterior

Fix k>0 and a real unit d, with the original coefficient-one incident p(x)=exp(ik d·x). Let D_1,D_2 be bounded open C-infinity one-sided sound-soft obstacles in R^3 with connected individual exteriors G_i=R^3\closure(D_i). Let U_i=p+u_i^s be their physical total fields, with zero Dirichlet traces on their complete boundaries and outgoing scattered parts. Suppose their full complex far fields at this same k,d agree.

Let G_infinity denote the unbounded component of G_1 intersection G_2 and H_all=(G_1 intersection G_2)\G_infinity. If H_all is nonempty, there exists eta_0>0, depending on the pair, such that

    dist(H_all,G_infinity)>=eta_0.

Equivalently, an entire neighborhood of the compact boundary of G_infinity contains no hidden common-exterior component. The assertion is uniform over all hidden components of this one pair, without assuming that their number is finite.

The proof consists of an elementary local-connectivity and compactness deduction and the complete retained visible-contact proof excluding opposite-normal visible tangencies, both supplied in PROOF.md. The latter is also supplied byte exactly as dependencies/M61_VISIBLE_CONTACT_PROOF.md. No verifier verdict is a premise.

This result does not classify hidden contacts, assert equality of fields on hidden components, bound their number, supply a uniform eta_0 over a family of pairs, or prove original obstacle uniqueness. All original quantifiers remain unchanged.
. Proof:
# Uniform isolation of all hidden common-exterior components

Keep exactly the fixed k>0, d in S^2, coefficient-one p=exp(ik d·x), bounded C-infinity one-sided sound-soft obstacles D_1,D_2 with connected individual exteriors, and equal full complex far fields. Let G_i=R^3\closure(D_i), let G_infinity be the unbounded component of G_1 intersection G_2, and put H_all=(G_1 intersection G_2)\G_infinity.

**Claim.** If H_all is nonempty, dist(H_all,G_infinity)>0. The positive constant is allowed to depend on the pair. No common-exterior connectivity, finite-cell, analytic-boundary, uniform boundary-component count, or hidden-contact regularity is assumed.

The elementary deduction below uses exactly the exclusion of visible opposite-normal tangencies. The complete retained proof establishing that exclusion under the original physical assumptions is included after the deduction, not replaced by a verifier verdict.


Here is an elementary geometric lemma, isolated from the PDE dependency.

**Lemma 2.1.** Let D_1,D_2 have the smooth one-sided bounded geometry above. Suppose that no point of boundary(G_infinity) at which both obstacle boundaries are tangent has opposite outward normals. Then there is eta_0>0 such that

    dist(H_all,G_infinity) >= eta_0

when H_all is nonempty. Thus the conclusion concerns all hidden components at once, even if there are infinitely many. No finite-cell or boundary-analyticity premise is used.

**Proof.** First prove the following local fact at every a in boundary(G_infinity): there is an open neighborhood V_a of a such that

    G intersection V_a is a subset of G_infinity.             (2.1)

The point a cannot be in the interior of either obstacle, since it is in the closure of G. Also it lies on at least one obstacle boundary, since G_infinity is a component of the open set G and a cannot lie in G.

If just one boundary passes through a, the other exterior contains a neighborhood. Boundary flattening makes the common exterior in a small coordinate box a connected half-box. It meets G_infinity because a is visible, so it belongs wholly to that component.

If both boundaries pass through a transversely, two local defining functions have independent gradients. Complete these two functions to a smooth coordinate system. A sufficiently small coordinate box makes the common exterior the positive quadrant in its first two coordinates, times an interval. This is connected and meets G_infinity. Its inverse image proves (2.1).

If both boundaries are tangent, their outward normals agree by hypothesis. In a small graph cylinder the exteriors are t>f_1(y) and t>f_2(y). Shrink the base and choose the height so that both graphs lie strictly below a common horizontal level in the cylinder. Their intersection t>max(f_1,f_2) is connected: move vertically to that level and then horizontally. It meets G_infinity and hence proves (2.1). Exact local coincidence is not needed for this last elementary argument.

The boundary of G_infinity is compact: outside one containing ball all of space belongs to G_infinity. Cover that boundary by finitely many neighborhoods satisfying (2.1). Their union V contains a uniform metric neighborhood of the compact boundary. In particular there is eta_0>0 such that

    {x:dist(x,boundary(G_infinity))<eta_0} subset V.

No point of H_all lies in V, so its distance to boundary(G_infinity) is at least eta_0. For a point outside G_infinity its distance to that open set equals its distance to its boundary; this follows, for example, by taking a segment to a point in G_infinity and its first entry point, and then taking infima. The claimed separation follows. This proves the lemma.

**Physical corollary 2.2.** Under the complete original physical assumptions in the preceding setup, Lemma 2.1 applies.

The precise additional dependency is the opposite-normal exclusion in Lemma 5 of the complete retained `continuation_010/visible_contact/PROOF.md`, also present in `research/native/second_pass/physical_mechanism_v2.md`. Its actual statement is that a contact in boundary(D_1) intersection boundary(D_2) intersection boundary(G_infinity) cannot have opposite outward normals when the boundaries are tangent. Its proof uses equal one-sided jets obtained from G_infinity, finite-order boundary unique continuation, flat-graph division, and only the G_infinity-accessible gap. The complete proof was read; no verifier opinion is a premise. A fresh submission of the physical corollary must carry that entire retained proof and its precisely instantiated boundary-frequency input. The purely geometric Lemma 2.1 is self-contained here.

This collar does not classify hidden contacts. It does not bound the number of hidden components, uniformly control their geometry, or make their branches agree. In particular it does not move the visibility premise of the retained theorem from boundary(G_infinity) to a hidden component. A positive collar by itself is not a gluing statement.


# Complete accompanying dependency: M61_VISIBLE_CONTACT_PROOF.md

The following is the complete retained mathematical proof. Its original scope and source instantiation are preserved. The separate byte-exact file in dependencies is hash-bound in SOURCE_BINDING.json.

```text
# Physical second pass: boundary-contact rigidity for an equal-data pair

RH_MODE = RETHLAS_ONLY. History visibility: the new problem, expressly supplied retained references, public primary literature, and fresh work. Mathematical role: configured gpt-6-astra / ultra. Author candidate only; no verifier was invoked by this worker. Original fixed-plane alternatives A and B remain unresolved.

This packet gives a new geometric necessary condition on an actual hypothetical equal-data pair. It does not re-prove the retained phase-period or physical one-obstacle-vortex statements. Its proofs use neither simple eigenvalues nor any symmetry, analyticity, connected-boundary, or nesting assumption on the obstacles.

## Dependencies and notation

Keep exactly the original k>0, d in S^2 and incident p(x)=exp(ik x·d) with coefficient one. Let D_1,D_2 be bounded open C-infinity obstacles with connected exteriors G_i=R^3\closure(D_i). Let U_i=p+u_i^s be their physical sound-soft fields. Suppose their full complex far fields are equal. Write G_infinity for the unbounded connected component of G_1 intersection G_2.

Rellich's theorem used here is: an outgoing Helmholtz solution outside a ball whose full complex far field vanishes is zero outside that ball. Interior unique continuation used here is: a Helmholtz solution zero in an open subset of a connected open domain is zero throughout that domain. Applying these to u_1^s-u_2^s gives U_1=U_2 in G_infinity. Interior analyticity follows, for example, from the harmonic lift exp(ks)U(x). Smooth Dirichlet elliptic regularity gives U_i smooth up to its original C-infinity boundary locally. These standard statements do not assert smoothness of the boundary of G_infinity.

A contact is called visible in this packet precisely when p_0 belongs to boundary(D_1) intersection boundary(D_2) intersection boundary(G_infinity). This is an explicit definition, not an assumption that the entire common exterior is connected. The outward normals nu_i point from D_i into G_i.

The physical U_i is not identically zero: outside a sufficiently large ball u_i^s=O(1/|x|), whereas |p|=1. No field normalization or change of the given k,d is made anywhere in the physical statements.

# Lemma 1. Finite order at a smooth homogeneous Dirichlet boundary

## Statement

Let V be a nonzero complex Helmholtz solution on a connected domain G. Suppose that near a boundary point a, G is one side of a C-infinity hypersurface, V is C-infinity up to that surface, and V=0 on an open surface neighborhood of a. Then some finite-order derivative of V at a is nonzero. The first nonzero Taylor term P_N in physical Euclidean coordinates is a nonzero homogeneous harmonic polynomial. It vanishes on the tangent plane to the boundary at a. After orthonormal coordinates put that plane at t=0, the polynomial Q(y)=partial_t P_N(y,0) is not identically zero.

## External result, complete instantiated statement, and source

The boundary-frequency result used to establish finite order is the following specialization of Kenig--Zhao. Let n>=3, let B^+ be a half-ball with flat boundary t=0, and let A be a real symmetric uniformly positive C^1 matrix, smooth from the upper side, with A(0)=I, bounded first derivatives, and A_{nj}(y,0)=0 for j<n. Let w be a nonzero real solution of div(A grad w)=0 in B^+, smooth up to the flat boundary and zero there. For sufficiently small r put

    mu(X) = (A(X)X·X)/|X|^2,
    D(r) = integral_(B_r^+) A grad w·grad w,
    H(r) = integral_(partial B_r intersect {t>0}) mu w^2,
    N(r) = r D(r)/H(r).

There are r_0>0 and C<infinity for which H(r)>0 for 0<r<=r_0, exp(Cr)N(r) is nondecreasing, and

    H'(r)/H(r) = (n-1)/r + 2N(r)/r + E(r),  |E(r)|<=C.

Consequently H(r)>=c r^M for some c>0 and finite M and all sufficiently small r. In particular w cannot vanish to infinite order at 0.

Source identifiers: paper_id=Kenig-Zhao-2021; title="Boundary unique continuation on C^1-Dini domains and the size of the singular set"; arXiv id=2102.07281v1; theorem_id=Proposition 3.10, equations (3.12), (3.14), (3.16)--(3.17), and Corollary 3.28, particularly (3.30)--(3.31). Primary source: https://arxiv.org/pdf/2102.07281 . Local downloaded and extracted files are in data/relay001/continuation_010_second_pass.refs/physical_sources/kenig_zhao_2102.07281.{pdf,txt}. The actual proof on printed pp.10--18 was read, including the Rellich identity and the signs of its flat-boundary term.

Here is the specialization check and the elementary last implication, so the cited terminology is not a black box. In the source, the boundary sign assumption is A(X)X·n>=0. It is exactly zero on our flat boundary because t=0 and the mixed A entries vanish there. Its coefficient modulus assumptions hold with theta(r)=C_0 r. Thus its modified frequency is exp(Cr)N(r). The identity for H'/H is its (3.31). Fixing r_0 bounds N(r) above by a finite constant M_0 for all smaller radii; integrating H'/H<=(n-1+2M_0)/r+C from r to r_0 gives the asserted polynomial lower bound. H(r)=0 would force w=0 on the spherical part as well as the flat part of a half-ball. Testing the elliptic equation with w gives w=0 there; after undoing the coordinates, ordinary harmonic continuation excludes this for a nonzero lifted solution. Thus the denominator is legitimate. No theorem about arbitrary smooth boundary data vanishing just on a thin set is being applied.

## Proof

If all complex derivatives of V vanished at a, choose a nontrivial real component v=Re V or Im V; at least one is nontrivial. The lift W(x,s)=exp(ks)v(x) is harmonic in G times R, smooth up to the boundary, and has zero Dirichlet data on an open part of the product boundary. It too would have all derivatives zero at (a,0).

Use boundary normal coordinates for that product hypersurface in R^4, with orthonormal coordinate differential at the origin. The pullback w satisfies div(A grad w)=0, where A=|det DF| DF^{-1}DF^{-T}. Boundary normal coordinates have tangent-normal metric entries zero, so A_{4j}(y,0)=0 for j<4; A(0)=I; and A is smooth and uniformly positive in a sufficiently small half-ball. Its derivatives are bounded. The preceding frequency statement therefore forbids infinite-order vanishing. These coordinates are used only locally for a harmonic function; they do not rotate or scale the prescribed incident wave.

There is consequently a first finite nonzero Taylor degree N of V. The lowest-degree part of (Delta+k^2)V=0 is Delta P_N=0. Taylor expansion of the zero boundary data shows P_N=0 on the tangent plane. If also partial_t P_N(y,0)=0, writing P_N=sum_j t^j p_j(y) gives p_0=p_1=0 and

    (j+2)(j+1)p_(j+2)=-Delta_y p_j.

All p_j then vanish, contrary to P_N!=0. This proves the last assertion.

# Lemma 2. Equality of every boundary jet at a visible contact

## Statement

At a visible contact a, the Euclidean C-infinity jets of U_1 and U_2 agree. Their common first nonzero Taylor polynomial has finite degree N, is harmonic, and vanishes on both tangent planes.

## Proof

Choose a sequence in G_infinity tending to a. U_1=U_2 on this open set, so every fixed Euclidean derivative agrees there. Smoothness up to each original boundary lets us take the limit, proving equality of every jet. A local C-infinity extension of each field across its own smooth boundary may be used to speak of Taylor series; the jets just computed do not depend on the extension. Lemma 1 makes the common jet nonzero at a finite order. Restrict the leading Taylor polynomial to the two original boundary parametrizations to obtain the two tangent-plane zeros.

# Lemma 3. Finite-order tangential separation is impossible

## Statement

Suppose a visible contact is tangential. In boundary normal coordinates for D_1 write its boundary as t=0 and its exterior as t>0. Write the other boundary as t=h(y), with h(0)=0 and grad h(0)=0. Then the Taylor series of h at 0 is identically zero.

## Proof

Write V_i for the fields in these coordinates, using smooth local extensions when needed. The Taylor jets of V_1,V_2 are equal by Lemma 2. Since V_1(y,0)=0, Hadamard's elementary division formula gives

    V_1(y,t)=t a(y,t),
    a(y,t)=integral_0^1 partial_t V_1(y,s t) ds.

The exact boundary identity V_2(y,h(y))=0 and equality of jets give the formal power-series identity

    h(y) a(y,h(y))=0 in C[[y_1,y_2]].

Composition with h commutes with Taylor jets because h(0)=0. If h had a nonzero finite Taylor term, this integral domain would allow cancellation of h, giving a(y,h(y))=0 as a formal series. Let P_N be the common first nonzero Taylor polynomial. The coordinate differential at 0 is an orthogonal transformation, so P_N is still harmonic and vanishes on t=0. The leading term of a is P_N/t, of degree N-1. Since h has order at least two, the leading term of a(y,h(y)) is

    (P_N/t)(y,0)=partial_t P_N(y,0).

It is nonzero by Lemma 1. This contradicts the formal identity. Notice that no convergence of the Taylor series is assumed; this argument works for C-infinity graphs.

# Lemma 4. An infinitely flat accessible second zero graph forces infinite-order Cauchy data

## Statement

In the coordinates of Lemma 3, suppose h is flat at 0, and there is an open set E of y values with 0 in closure(E), h>0 on E, and V_1(y,h(y))=0 on E. Then all boundary jets of U_1 at a vanish, contradicting Lemma 1.

## Proof

Divide by the nonzero h on E to get a(y,h(y))=0 there. For each multi-index beta, differentiate this identity on E and approach 0 along E. In the chain rule, all terms that include a derivative of h tend to zero, because every derivative of h at 0 is zero. The remaining term tends to partial_y^beta a(0,0), hence this derivative is zero. Thus q(y)=partial_t V_1(y,0)=a(y,0) has all tangential jets zero at 0.

The jets of V_1(y,0) are zero already. In boundary normal coordinates the Helmholtz equation has a nonzero coefficient of partial_t^2, no mixed principal tangent-normal terms, and smooth coefficients. Successively differentiate that equation in t. At each step it determines the next normal derivative from lower normal derivatives and their tangential derivatives. Induction gives zero for every mixed derivative at 0. Equivalently, the formal elliptic Cauchy recurrence has only the zero solution when both value and first normal derivative have zero jets. This is the contradiction in Lemma 1.

# Lemma 5. Complete classification of visible tangential contacts

## Statement

At a visible tangential contact a, the two outward normals must agree and the two boundaries coincide in a neighborhood of a. Oppositely oriented visible tangencies cannot occur.

## Proof

By Lemma 3 the separation h is flat at 0. Shrink to a normal-coordinate cylinder. There are two cases.

If the outward normals agree, the two local exteriors are t>0 and t>h(y). Their intersection t>max(0,h(y)) in a sufficiently small cylinder is connected: choose a horizontal level above both graphs, move vertically to it, and connect horizontally. Because a is visible, this connected open region meets G_infinity and therefore is contained in G_infinity. At every y with h(y)>0, approach the upper graph t=h(y) from this region. Equality of the fields and the second zero boundary condition give V_1(y,h(y))=0. If h has positive values arbitrarily near 0, Lemma 4 gives a contradiction. If it has negative values arbitrarily near 0, interchange the two obstacles and use their boundary normal coordinates. Flat contact and nontrivial separation are invariant under this smooth coordinate change; the same argument applies. Unless h is identically zero in a neighborhood of 0, one of these two alternatives occurs. Thus h is identically zero locally.

If the outward normals are opposite, the local common exterior is the gap 0<t<h(y), where h(y)>0. Visibility gives points of this gap belonging to G_infinity and tending to 0. Let E be the projection to y of the part of G_infinity in the gap cylinder. It is open and accumulates at 0. For each such y, the whole vertical interval 0<t<h(y) is in the same connected component, so equality of the fields there gives V_1(y,h(y))=0 by taking its upper limit. Lemma 4 again contradicts nontriviality. If the graphs coincide locally there is no local common exterior at all, also contradicting visibility. This excludes the opposite-normal case.

Only local graph connectedness was used in the first case. In the second case the proof specifically uses the G_infinity-accessible gap projections; it does not identify a trapped common-exterior component with G_infinity.

# Lemma 6. Exact angle restriction for a harmonic polynomial

## Statement

If a nonzero homogeneous harmonic polynomial P_N in R^3 vanishes on two distinct planes through 0 with angle theta in (0,pi), then theta/pi=q/m for integers q,m with 1<=m<=N. In lowest terms its denominator is at most N.

## Proof

For a plane reflection R, P_N+P_N composed with R has both zero value and zero normal derivative on the plane, provided P_N vanishes on it. The polynomial Cauchy recurrence from Lemma 1 therefore gives P_N composed with R=-P_N. Two such reflections compose to a rotation by 2theta about their intersection line, so P_N is invariant under that rotation.

In cylindrical coordinates about that line, a polynomial of degree N is a finite azimuthal sum with integer frequencies m between -N and N. Oddness under the first reflection excludes the entire m=0 part. At least one nonzero frequency m must occur, and rotation invariance gives exp(2im theta)=1. Thus m theta belongs to pi Z. Taking |m| proves the assertion. The argument applies without change to complex coefficients.

Related literature, not a replacement for this proof: Fernandez-Bertolin--Grochenig--Jaming, paper_id=FBGJ-2019, arXiv:1711.05520v2, Theorem 4.1, states that for d>=3, two smooth hypersurfaces through 0 whose unit normals have angle outside pi Q form a uniqueness set for a Helmholtz solution defined in a full neighborhood. Its proof on printed pp.15--17 uses the spherical-harmonic expansion and nonzero sin(m theta). The primary text supplied in refs/root_sources/1711.05520.txt was read. Its full-neighborhood hypothesis is unavailable across either arbitrary smooth physical obstacle; Lemmas 1--2 supply finite one-sided boundary jets instead. No analytic continuation across an arbitrary original obstacle is imported from that theorem.

# Lemma 7. A visible shared tangent point fixes a whole boundary component

## Statement

Let M be a connected component of boundary(D_1). If M contains a visible tangential contact with boundary(D_2), then M is an entire connected component of boundary(D_2), with the same outward orientation, and every point of M is visible.

## Proof

In M consider the set S of points belonging to boundary(D_2) and boundary(G_infinity) at which the outward normals agree. It is closed in M: the two boundaries and boundary(G_infinity) are closed, and their normal fields are continuous. It is nonempty by Lemma 5. That lemma also gives local coincidence at every point of S. On such a common patch the local shared exterior is connected and belongs to G_infinity, so nearby points of M remain in S. Thus S is open as well as closed in connected M, and S=M. Local coincidence makes M open in boundary(D_2); compactness makes it closed there. It is consequently one full connected component of boundary(D_2).

# Exact countertests and scope of the new mechanism

## Rational angles cannot be replaced by an exclusion of all transverse crossings

For any integer m>=1 put eta=k/2, kappa=sqrt(3)k/2, rho^2=x^2+y^2, and H_m(x,y)=Im(x+iy)^m. Define the entire real scalar function

    F_m(t)=sum_(q>=0) (-kappa^2 t/4)^q/[q! (m+q)!],

and the entire complex field

    W_m(x,y,z)=exp(i eta z) H_m(x,y) F_m(rho^2).

Its transverse Laplacian is 4H_m[t F_m''+(m+1)F_m']=-kappa^2 H_m F_m, directly by the coefficient recurrence. Since eta^2+kappa^2=k^2, (Delta+k^2)W_m=0 exactly. The planes phi=0 and phi=q pi/m are zero planes. For coprime q,m the angle denominator m equals its order of vanishing at the axis. Away from zeros, exp(i eta z) supplies nonconstant phase. This is an exact local/entire countermodel to deleting the rational-angle exception, not the physical exterior field of a bounded obstacle. It has no coefficient-one prescribed incident plus outgoing decomposition.

## Strictly separated closed zero surfaces survive all the local restrictions

Let alpha be the unique root of tan alpha=alpha in (pi,3pi/2), and beta the unique root in (2pi,5pi/2). They exist by the endpoint limits and monotonicity of tan t-t (its derivative is tan^2 t, strictly positive away from isolated zeros). Set a=alpha/k, b=beta/k. Define

    j_1(t)=sin(t)/t^2-cos(t)/t,
    W(x)= [j_1(k|x|)/|x|] (x_1+i x_2),

with its smooth value at x=0. The Taylor expansion j_1(kr)/r=k/3+O(r^2) shows that W is entire real analytic; the spherical radial equation, or direct differentiation, gives (Delta+k^2)W=0. Both spheres r=a and r=b are entire zero surfaces. The balls B_a,B_b are distinct admissible obstacles as geometries, with connected exteriors and analytic boundaries. The complex field has nonconstant phase on every nonempty open subset.

Thus common-zero Helmholtz geometry, closed smooth boundaries, nonconstant phase, and the new contact restrictions are consistent with two different, strictly separated closed surfaces. This is not a physical equal-data pair: W=O(1/r) as r tends to infinity, whereas the original total field is exp(ikx·d)+O(1/r). More explicitly W-exp(ikx·d) cannot be outgoing. On x=-r d its Sommerfeld expression has the nondecaying contribution 2ik exp(-ikr), while the corresponding expression for W is O(1/r). No numerical roots, approximate matching, or hidden incident renormalization enter this countertest.

## First failed strengthening and the one remaining physical arrow

The attempted global inference "the contact restrictions force two admissible common-zero boundaries to be identical" is false in the auxiliary Helmholtz class by the two concentric zero spheres just exhibited. Even geometry alone permits intersecting smooth spheres at a constant rational angle, so a claim that arbitrary distinct smooth geometries must create a forbidden contact is also false.

The remaining physical arrow is exactly:

    coefficient-one fixed-plane incidence and outgoing scattering
    + two distinct admissible equal-data obstacles
    => exclusion of a pair whose unequal boundary components remain
       separated or meet only along the permitted rational-angle curves.

No proof of that arrow or exact physical counterpair has been obtained here. The local restrictions cannot change the incident field in order to discharge it. The new source retrieval and exact countermodels justify this impasse rather than an unsupported jump to A or B.

## Reproducibility and author provenance

This is an analytic proof packet; it contains no computational theorem or numerical certificate. Reproduce the proof by checking the displayed formal-series cancellation, differentiating the flat-graph identity, checking local graph accessibility, and applying the explicitly instantiated boundary-frequency result. Source download used PowerShell Invoke-WebRequest inside the new reference directory and the existing installed pdftotext binary. No package/runtime was installed or changed. A separate CityU PDF retrieval hit an access challenge and supplied no usable premise; that failed download was not converted into a mathematical negative finding. No Git, B-device, control-state, Goal-state, publication, or verifier mutation was performed.

The controller, not this worker, decides whether this complete scoped candidate merits a fresh verifier submission. Until a real verifier report exists it remains author-side proof reasoning. The original problem statement remains frozen in data/relay001/continuation_010_second_pass.md; this file is not a proposed full original blueprint_verified.md.

# Theorem. Visible-contact restrictions for the original physical equal-data problem

## Statement

Fix the originally specified k>0, d in S^2 and coefficient-one incident exp(ikx·d). Let D_1,D_2 be arbitrary bounded open C-infinity sound-soft obstacles in R^3, each with connected exterior, and suppose their full complex far-field functions at this k,d agree. Let G_infinity be the unbounded component of their common exterior.

At every a in boundary(D_1) intersection boundary(D_2) intersection boundary(G_infinity), the following hold.

1. If the boundaries are tangent, their outward normals agree and the boundaries coincide near a. Their two corresponding entire connected boundary components then coincide, with the same outward orientation, and are visible everywhere.
2. If the boundaries are transverse, the angle of their unit normals is a rational multiple of pi. In lowest terms its denominator is at most the common finite order N of the two total fields at a. The angle is constant on every connected subset of the visible transverse intersection.

These are necessary restrictions on any exact physical equal-data pair. They assert neither D_1=D_2 for every admissible pair nor the existence of a distinct equal-data pair.

## Proof

The fixed common incident and equal complex far fields give U_1=U_2 in G_infinity by the two standard scattering/continuation statements in the dependency section. The physical fields are nonzero and smooth up to their original boundaries. Lemmas 1--2 therefore apply at each stated visible point. Lemma 5 proves the tangential assertion, and Lemma 7 extends it to the whole corresponding boundary components. In the transverse case Lemma 2 gives a nonzero harmonic polynomial vanishing on the two tangent planes, and Lemma 6 gives the rational angle with denominator at most N. Finally the angle is a continuous function of the two smooth normal fields. The continuous image of a connected set is connected, whereas every connected subset of Q is a singleton. This proves angle constancy on each connected visible transverse subset. No additional global geometry hypothesis was introduced.

Terminal verdict for the original problem: CHECKPOINT.

```


# Fresh complete verification boundary

This is a fresh complete verification of the physical statement and full proof, including every carrying claim in the fully appended retained M61 proof and its precisely stated boundary-frequency dependency. In the elementary deduction G means G_1 intersection G_2. Check opposite-normal visible tangency exclusion under exactly original physical assumptions, local common-exterior connectivity in all cases, compactness, uniform metric separation over all hidden components without finite-component assumptions, and no transfer of visibility to hidden contacts. The dependency native verdict is not a premise. Return any gap in the full submitted chain. This statement does not prove gluing across hidden components, classify hidden contacts, give a family-uniform constant, or prove original uniqueness. No formalization is claimed.


Use AGENTS.md to verify the above proof for the statement.