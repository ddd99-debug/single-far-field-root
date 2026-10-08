# Complete author proof — scoped old-method aperture test

The exact current statement is STATEMENT.md. This is an author proof of a restricted test, not an independently verified CB terminal result. C077's variable-angle method is explicitly reused. The full local finite-boundary-order proof below is reproduced from the FULL-read C076 proof blob 00ca9a2ebb04444198323fabf5feddcfedab9b64, carrying C033. Its byte-bound original and scope are in READ_SCOPE.json. No historical verdict is a premise.

## Local foundation, stated and proved in full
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
## Local scaled-field angle consequence, with proof

Let two actual Helmholtz fields, smooth up to their respective smooth zero walls, agree after a nonzero constant complex scaling on a common open fluid sector adjacent to a transverse wall intersection. No unbounded access or equality of far fields is assumed. Suppose one real component of the first actual field is nontrivial on its own connected exterior. Then the angle between the tangent planes at every point of that exposed sector edge is a rational multiple of pi.

Indeed all derivatives of the two scaled fields agree on the open sector; continuity to the edge gives identical true-side jets. The preceding boundary lemma gives a finite nonzero leading jet P_m of a nontrivial real component. The true-side Helmholtz equation makes P_m harmonic, and both smooth zero traces make it zero on both tangent planes. Write, with z along their intersection, P_m=sum_a z^a p_a(x,y), and choose the largest a with p_a nonzero. Then Delta_(x,y)p_a=0, since the higher z term is absent. It is homogeneous of positive degree n and zero on both transverse lines. A homogeneous harmonic polynomial in two variables is rho^n(A cos(n theta)+B sin(n theta)); after choosing the first zero line theta=0 it is a nonzero multiple of rho^n sin(n theta). The second zero line therefore has n times its angle in pi Z. The angle between oriented normals is that angle or its supplement, hence also in pi Q. On a connected edge its continuous value must be constant, because a connected interval in a countable set is one point. No vanishing-order bound, simple eigenvalue, constant local order, or analytic extension through material was assumed.

For an actual original-plane U, Re U is nontrivial on every open subset of its connected own exterior: an open zero would continue globally, contradicting Re U((2pi N/k)d)=1+O(1/N). This verifies the hypothesis without changing the incident phase. Equality U=lambda U_S on a component is used only to compare Re U and Re(lambda U_S) there.

## Exact normal calculation used in the concrete geometry

The full geometry and exact two-component decomposition are in GEOMETRY_AND_TOPOLOGY.md and the self-contained C003 below. On n(t)=(0,t,sqrt(1-t^2)), set b=(a+epsilon t)/2 and v=e2-t n, so v is tangent to the sphere, |v|^2=1-t^2, and v.e1=0. At either tied circle r=L plus or minus w sqrt(b), the gradients of F0,F1 are

    g0=plus_or_minus (2sqrt(b)/w)n+(e1-epsilon v)/(2r),
    g1=plus_or_minus (2sqrt(b)/w)n+(-e1-epsilon v)/(2r).

The common radial sign is minus on the inner circle and plus on the outer circle. Thus

    |g0|^2=|g1|^2=4b/w^2+[1+epsilon^2(1-t^2)]/(4r^2),
    g0.g1=4b/w^2+[-1+epsilon^2(1-t^2)]/(4r^2).

Both radial components are nonzero; the opposite e1 components show the gradients are not proportional. Their angle beta satisfies cos(beta)=1-2/Q_pm, where

    Q_pm=16(10 plus_or_minus sqrt(b))^2 b+1+epsilon^2(1-t^2).

Differentiate the product b(10 plus_or_minus sqrt(b))^2: its b derivative is (10 plus_or_minus sqrt(b))(10 plus_or_minus 2sqrt(b)). Since b'=epsilon/2,

    Q_pm'=8epsilon(10 plus_or_minus sqrt(b))(10 plus_or_minus 2sqrt(b))-2epsilon^2 t.

For epsilon=1/8 and -1<t<1, 5/16<b<7/16<1. The inner derivative is strictly greater than 72-1/32=2303/32; the outer derivative is even larger than 100-1/32. Hence each angle varies on the arc. This is an exact analytic inequality, not a floating-point test. Combined with the local scaled-field angle consequence, it excludes constant linear dependence on either entire component or any open subset of it.
# C003 — shared concrete hidden-component test inside J036/v1

AUTHOR object announcement and analytic derivation. This is a specialization of D in the unchanged two-copy setup, not a replacement physical problem. Model request Astra/ultra, backend UNKNOWN. No numerical scattering or new role.

## Exact geometry

Choose orthonormal e1,e2,e3 with e1 perpendicular to the fixed d, S reflection across x1=0, w>0, L=10w, a=3/4 and epsilon=1/8. For x=r n (r>0, n in S2), set

    b0(n)=(a-n1+epsilon n2)/2,
    b1(n)=(a+n1+epsilon n2)/2=b0(Sn),
    D={((r-L)/w)^2 < b0(n)}.

This is the finite aperture template in C077, with a specific tilt so the TWO reflected faces have a varying angle. C077's actual source proof is prior art, not new freedom. No exact response equality is assumed.

The entire boundary is smooth: at its points r!=L the radial derivative of F0=((r-L)/w)^2-b0 is nonzero; when r=L, b0=0 and its sphere gradient is nonzero because a<sqrt(1+epsilon^2). D is bounded and away from the origin. Its angular base {n1-epsilon n2<a} is a spherical disk, and each radial fiber is an interval. Hence D is connected. Its boundary consists of the two radial disk faces smoothly joined at their common rim, so the whole boundary is connected. The own exterior is connected: the inner and outer radial free regions connect through the nonempty aperture n1-epsilon n2>a. Thus D is a lawful smooth CB material (indeed this disk-fiber geometry is ball-like; no use of that stronger assertion is needed).

Since b0+b1=a+epsilon n2>=5/8, max(b0,b1)>0 everywhere. The union of the two materials has, on each ray, one interval centered at L, of half-width w sqrt(max(b0,b1)). Therefore the actual overlap G_D intersect G_(S D) has EXACTLY TWO components:

    H={0<=r<L-w sqrt(max(b0,b1))},
    O_infty={r>L+w sqrt(max(b0,b1))}.

H is a bounded star-shaped common-fluid chamber. Each OWN exterior remains connected via its aperture. This explicitly retains a hidden component without inferring orbit access.

## Actual-field obstruction on H

Suppose U=lambda U_S on H for a nonzero constant lambda. Both actual fields have their complete own zero wall and are smooth up to it. Along the tied inner faces n1=0, put

    n(t)=(0,t,sqrt(1-t^2)), -1<t<1,
    b=(a+epsilon t)/2, r=L-w sqrt(b).

These points lie on BOTH material boundaries. The common inward sector belongs to H, so the equality gives proportional full true-side jets. Multiplying U_S by lambda causes no new physical field: it is used only in this local identity. The full C033 finite-boundary-order and harmonic-leading-polynomial proof carried in C076/C077 then forces the angle beta between the two wall normals to lie in pi Q at every point. Continuity on this arc forces beta to be constant. The proof does NOT need H to reach infinity, nor equal far fields of D and S D. It only needs the assumed actual local equality and nontriviality of a real component of U, established from its original unit plane on connected G_D.

Direct Euclidean differentiation gives

    cos beta(t)=1-2/Q_-(t),
    Q_-(t)=16(10-sqrt(b))^2 b+1+epsilon^2(1-t^2),
    Q_-'(t)=8 epsilon(10-sqrt(b))(10-2sqrt(b))-2epsilon^2 t.

Here 5/16<b<7/16<1, so Q_-' >72-1/32>0. The gradients are nonparallel because their equal nonzero radial parts preclude negative proportionality, and their e1 tangential parts have opposite nonzero signs. Thus beta is NOT constant. Contradiction.

Consequently no nonzero constant proportionality U=lambda U_S is possible on this actual hidden component, for the original fixed k,d and every positive w. This is an exact physical obstruction to the M002 handoff in this concrete family; it is not a field constructed from arbitrary chamber data.

## Exterior component and coefficient relevance

The tied OUTER faces have r=L+w sqrt(b), and the same argument gives Q_+(t)=16(10+sqrt(b))^2 b+1+epsilon^2(1-t^2), with Q_+'=8epsilon(10+sqrt(b))(10+2sqrt(b))-2epsilon^2t>0. Thus there is no constant proportionality in O_infty either. A relation aU+bU_S=0 with one coefficient zero would make an actual field vanish on an open set and is also impossible. The two copies are linearly independent on BOTH entire overlap components.

Ordinary seams and M002 one-survivor availability seams therefore cannot implement a coefficient change for this D. The only intersections of the two original walls are the two transverse tied circles, so the signed complementary-plane open-patch escape in C002 is absent here. This does not exclude a different D_2 whose entire exterior uses the unchanged U and whose whole boundary is a new zero wall. It eliminates the tested two-copy recombination mechanism for this concrete D, not all second-zero-wall constructions or CB uniqueness.

## First open arrow and provenance

First open arrow for the general J036 mechanism: find an actual CB geometry supporting full constant-complex proportionality of its original fixed-plane field and reflected copy on a hidden overlap component, with complete source-normal matching and a lawful different global wall. The present family supplies a fully explicit failure, not an existence witness.

C077 already used tied inner faces and nonconstant angles to attack a three-rotation aperture. This two-reflection tilted-aperture calculation is a direct specialization/adaptation of that OLD mechanism. Targeted increment: it tests the exact current two-copy hidden handoff in a one-component CB material; no worldwide or whole-corpus novelty claimed. Final read scope/hashes and complete expanded proof will be recorded before closeout.


# C004 — complete first-crossing consequence for the C003 aperture

AUTHOR scoped candidate. Old finite-order/angle mechanism; exact current two-copy coverage is the new application. No global CB uniqueness or pair. No independent verification requested or inherited.

## Statement

Take the exact D,S,k,d,p and actual U,U_S in C003. Let D_2 be any lawful bounded smooth CB material. Suppose its connected own exterior G_2 has a finite partition into open fluid cells, whose complement in G_2 has empty interior (in particular a finite legitimate piecewise smooth or Lipschitz seam partition). On each cell,

    V=c_alpha U+d_alpha U_S,

with constant complex coefficients; each nonzero summand is evaluated only in its actual domain. No coefficient row normalization is assumed in bounded cells. Suppose the cell fields glue to V in H1_loc(G_2), weakly satisfying (Delta+k^2)V=0 everywhere in G_2, including every seam/edge, and V=U outside a ball. Then

    G_2 subset G_D,     D subset closure(D_2),     V=U on all G_2.

Thus this two-copy transplant cannot expose any part of the old material as fluid. If also V has zero trace on the whole new wall, it is simply the unchanged U restricted to a smaller exterior with a complete second zero wall. That remaining possibility is not excluded here. In particular the theorem does not assert D_2=D or CB uniqueness.

## Dependencies and exact analytic steps

1. The explicit aperture geometry, complete hidden/unbounded component description, and normal-angle computation of C003. The only old nontrivial PDE input in that computation is C033's full finite-boundary-order lemma and its two-plane leading-harmonic-polynomial consequence, read in the full C076 and C077 proof appendices. The local consequence is valid on a bounded common component because its proof uses actual common jets, not far-field continuation.
2. Weak Helmholtz solutions are analytic locally: exp(kt)V(x) is weakly harmonic in one additional variable; the harmonic interior regularity/mean-value proof yields smoothness and analyticity. On a connected domain a zero open set then propagates by overlapping balls.
3. No finite-mode truncation, symmetry of an actual field, nonresonance or free normal density enters.

## Proof

First V is analytic on connected G_2 and cannot vanish on any nonempty open subset: otherwise it vanishes on all G_2, contradicting its equality with U=p+O(1/r) near infinity.

There is no point of G_2 in D intersect S D. Otherwise an open ball there meets a cell interior in an open set. Neither summand is available on that set, so both coefficients must be zero, making V zero on an open set. This is impossible. Openness also shows G_2 misses closure(D intersect S D).

For this exact geometry,

    closure(D intersect S D)=closure(D) intersect closure(S D).    (4.1)

To check the only nonautomatic cases, if a point belongs to one material interior and the other smooth boundary, the latter has an interior half-neighborhood remaining in the first material. If it belongs to both boundaries, C003 computes that the two gradients are independent on each of their only two intersection circles. The smooth map (F0,F1,t) is a local coordinate chart, and its quadrant F0<0,F1<0 supplies intersection-material points approaching the contact. These prove (4.1); no arbitrary closed-set intersection identity is presumed.

Consequently every point of partial D lying in G_2 lies in the OPEN G_(S D). The complementary-wall/trace-only loophole in C002 is unavailable; an intersection-circle point would have nearby true material of both copies.

Assume now that G_2 contains a point in D. Join it to a far point by a path in connected open G_2. Follow the path from the far end to its first meeting q with closure(D). Then q belongs to partial D intersect G_2, and the preceding part of the path is in G_D. A small boundary ball B at q can be chosen inside G_2 intersect G_(S D), with connected original-fluid half B_e and material half B_i. On the component of G_2 intersect G_D reached from infinity, V-U is analytic and zero near infinity; hence V=U there. The connected B_e meets that component along the approaching path, so V=U on B_e.

The nonempty B_i meets a cell in a nonempty open set. On that set U is unavailable; hence V=gamma U_S for a constant gamma. Gamma cannot be zero, by nontriviality of V. Both V and gamma U_S are genuine analytic Helmholtz solutions on all of B. Their equality on this interior open set therefore gives V=gamma U_S throughout B. On B_e it follows that U=gamma U_S.

B_e lies in a component of G_D intersect G_(S D). C003 proves constant linear independence on BOTH such components, using their actual tied inner/outer wall curves. Equality on B_e propagates only in that component, and contradicts that component's explicit angle calculation. This argument does not connect the hidden component to infinity.

Thus G_2 contains no original material point. It contains no original boundary point either, since an open neighborhood of such a point contains original material. Therefore G_2 subset G_D. Its connectedness now permits continuation of V-U=0 from infinity throughout G_2, proving V=U. Taking complements gives closure(D) subset closure(D_2), and in particular the asserted material inclusion. (For regular-open smooth materials this also gives D subset D_2; the weaker displayed inclusion suffices.)

No cell adjacency graph, global coefficient constancy, incomplete surface-density cutoff or guessed seam-edge regularity was used. Full weak seam/edge closure was an explicit necessary antecedent. QED within the scoped author argument.

## Remaining arrow and terminal limitation

For this explicit aperture the recombination route is reduced to a complete second zero wall of the SAME actual U enclosing D. No such wall is constructed or excluded. For general J036 the first still-unpaid mechanism is a geometry with an actual proportional hidden-component germ that survives all its boundary edges and completes to a different lawful wall. C004 does not address such other geometries.

Correctness status: complete author proof, subject to independent reconstruction. Firstness: OLD METHOD / scoped application, worldwide and corpus novelty UNKNOWN. Physical state increment: exact obstruction for this finite CB two-copy test; no new matched state. Acceptance: NOT_SUBMITTED. CB/SC terminal status: UNRESOLVED.

## Main scoped assertion and first unsupported terminal implication

The main assertion is exactly STATEMENT.md. The actual smooth CB geometry and two overlap components are constructed above. The full local old lemma and polynomial argument imply the angle test; the exact normals then exclude componentwise dependence. C004 supplies the first-crossing proof using the WHOLE target weak solution, actual copy availability, and both overlap components separately. This establishes the author-level no-entry/restriction statement for the declared aperture.

The first unsupported terminal implication would be to infer from this concrete calibration that every hidden-component transplant fails, or that no enclosing complete second zero wall of this U can exist. Neither implication is made. General J036 still lacks an actual source-normal proportionality completing to a different lawful whole target. Full fixed-output matching, proof acceptance, and global CB uniqueness remain separate.

Reproducibility: inspect the raw-bound selected originals in READ_SCOPE.json; verify the normal differentiation and inequalities symbolically; then check each first-crossing step, particularly the actual intersection closure identity and the local full availability of U_S. No numerical executable or external source is required. Independent review/proof service: NOT_SUBMITTED.
