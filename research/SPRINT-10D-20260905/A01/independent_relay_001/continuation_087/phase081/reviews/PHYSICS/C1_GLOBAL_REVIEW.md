# Independent physical/domain review of the two-source global return

Terminal verdict: CHECKPOINT.

The frozen lead argument and complete STRATEGY V3 survive independent reconstruction. I found no unsupported physical/domain implication in the scoped nonrealizability theorem. In particular the proof does not assume that a hypothetical physical obstacle encloses the source disks. The planar component argument supplies accessible fluid points approaching a singular rim, where the actual smooth scattering field must be bounded. This is a scoped nonauthor analytical audit; no verifier or formal gate was called and the original inverse problem remains UNRESOLVED.

## 1. Exact reviewed objects, hypotheses and independence

I read in full C1/TWO_SOURCE_FOLLOWTHROUGH.md, the lead's TWO_SPIRAL_GLOBAL_RETURN.md, STRATEGY/TWO_SOURCE_ENCLOSURE_V2.md and STRATEGY/TWO_SOURCE_GLOBAL_RETURN_V3.md. All exact bytes are frozen under C1_GLOBAL_FROZEN_INPUT and listed in C1_GLOBAL_INPUT_BINDING.json.

Lead proof SHA256: e8272143ebaaa3bf672cda12b41b43eb0048ad42433707204641eb93f480606f.

STRATEGY V3 SHA256: 64e04e76536cca39e52536fa946467aeff01f30c71c22dda309edab43d85a259.

C1 field-definition packet SHA256: 6afd484f0ed7a367a128e9964e237cc294b42e36bcf2405d2976751649ba1834.

This is a nonauthor review of the two-source argument. My prior A2/B2/B1 physical reviews are actual exposure. No one-center theorem acceptance, old verifier verdict, equal-magnitude reduction or author consensus is used. The C1 packet is used to fix the complete source family, not to import its one-center algebraic lemma. The lead supplied the current candidate, and a separate GEOMETRY review is parallel evidence, not a premise of this review.

The lead's exact scope is: fixed original k>0 and unit d; two real centers c_1,c_2 in one plane P={x:x dot d=s_0}; two strictly positive parallel imaginary shifts beta_j d; disjoint COMPLETE closed disks K_j centered at c_j in P with radius beta_j; and two nonzero complex monopole coefficients C_j. Define

    R_j=sqrt((x-c_j-i beta_j d) dot (x-c_j-i beta_j d)), Re R_j>0,
    q=sum_j C_j exp(ik R_j)/R_j.

The proposed conclusion is that this q cannot have the scattered far field of any nonempty original admissible smooth sound-soft obstacle for the coefficient-one plane exp(ik x dot d). No obstacle topology or source-enclosure condition is added. The generality of the obstacle is retained, but the outgoing candidate family is explicitly restricted.

## 2. Branch domain, radiation and dimensional normalization

The squared-root argument lies on the nonpositive real axis exactly when x lies on the complete corresponding disk: its imaginary part is -2 beta_j(x dot d-s_0), and on P its real part is |x-c_j|^2-beta_j^2. Thus the principal root is analytic with positive real part everywhere off that full disk. The disks' faces and rims are excluded throughout. Direct differentiation gives grad R dot grad R=1 and Delta R=2/R, so the outgoing radial fundamental expression solves Helmholtz there.

For physical x=r theta, uniformly in theta,

    R_j=r-theta dot c_j-i beta_j theta dot d+O(1/r),
    q=(exp(ikr)/r) sum_j C_j exp(-ik theta dot c_j)
                                      exp(k beta_j theta dot d)+O(1/r^2).

There is no factor 1/k for these physical-distance coefficients C_j. STRATEGY V3 instead uses dimensionless radii and coefficients A,B. Its physical field has coefficient A/k or B/k in the preceding convention, so its displayed far field correctly includes 1/k. The particular centers are +/-2e_1/k, the heights/radii are 1/k and s_0=0. These conventions agree exactly; the physical incident coefficient remains one.

The expansions and fixed-order derivatives are uniform because the sources lie in a fixed compact set and the square-root Taylor expansion is uniform at sufficiently large radius. The far-field comparison therefore concerns complete outgoing fields, not a mode truncation or a changed illumination.

## 3. Independent check of the local-finiteness premise

Although algebra is separately assigned, I reconstructed the carrying calculation rather than importing its acceptance. For f(r)=exp(ir)/r,

    f'=exp(ir)(ir-1)/r^2,
    f''=exp(ir)(-r^2-2ir+2)/r^3,
    conjugate(f')f''=(-r^2-2+i r^3)/r^5.

Hence Im(conjugate(f')f'')=1/r^2, the speed is sqrt(1+r^2)/r^2, and signed curvature is r^4/(1+r^2)^(3/2). Its arclength derivative divided by curvature squared is

    I(r)=(r^2+4)/r^3,
    I'(r)=-(r^2+12)/r^4<0.

For a regular curve multiplied by a nonzero complex constant, curvature and its arclength derivative scale by inverse first and second powers of the positive scale, respectively. Their displayed quotient is invariant. Multiplication by -B also preserves plane orientation; it is not a reflection.

At an accumulating solution of a f(r)+b f(s)=c, a,b,c all nonzero, a real projection with nonzero derivative in s gives an analytic graph s=eta(r). Distinct nearby solution pairs have distinct r values. The remaining scalar analytic equation has accumulating zeros, and therefore vanishes on an interval. Differentiating the resulting complex curve identity makes eta' nonzero. Both original increasing-parameter curves have strictly positive signed curvature, so eta'<0 is impossible. For eta'>0 the invariant gives I(r)=I(eta(r)), hence eta(r)=r. Differentiation then gives a+b=0, contradicting c nonzero. This proves isolated radius pairs, with no hidden equal-magnitude assumption.

On P, the incoming plane is the nonzero constant P_0=exp(ik s_0), and the equation p+q=0 is

    (k C_1) f(k R_1)+(k C_2) f(k R_2)=-P_0.

Each radius pair has at most two planar preimages: the squared-distance difference gives a line because c_1 is not c_2, and a single distance equation gives a circle. No rank assumption at points on the line of centers is required; the finite-fiber argument handles the fold there. A convergent sequence of distinct planar zeros outside K would yield either accumulating distinct radius solutions or infinitely many points in a fixed finite fiber. Both are impossible. Continuity gives relative closedness of Z in V=P\K. Thus the needed closed local discreteness, including finite intersection with compact subsets of V, is established.

The two nonzero coefficients and nonzero constant are essential to this particular proof. With one coefficient zero, a fixed-radius circle may lie in the zero set. No one-center theorem is substituted for that failed premise here.

## 4. Exact domain of equality from the hypothetical physical far field

Assume a physical obstacle D has the candidate far field. Let G=R^3\closure(D), let U_D=p+s_D be its actual total field, and set E to be the unbounded connected component of G\K. Outside a common enclosing ball both scattered fields are smooth and outgoing. Zero far field of their difference forces every outgoing spherical coefficient to vanish; equality then propagates analytically inside E only.

This gives U_D=p+q on E. It does not give equality in a bounded component of G\K, and no such assertion enters the argument. In particular U_D is never evaluated in its own solid, and the explicit branch field is never continued through either source disk.

The standard exterior facts used here were previously checked with their primary-source proofs during B2: smooth Dirichlet exterior regularity, complete spherical outgoing uniqueness and connected-domain unique continuation. V3 also supplies the carrying arguments itself. For local analyticity the lift u(x)exp(kt) is harmonic in four variables; the Helmholtz sign is correct. For smooth homogeneous physical Dirichlet data, boundary elliptic regularity gives a locally bounded extension to the fluid closure at every actual wall point. No statement about regularity across a branch cut is imported.

## 5. Boundary of the actual unbounded planar fluid component

Let O=P\(closure(D) union K), and let F_infty be its unbounded planar component. Since D and K are bounded, O contains the complement of a large planar disk, which is connected. There is exactly one unbounded component. Every component of an open planar set is open and path connected. Thus every point of F_infty has a planar path to the large-radius fluid, and that same path lies in the three-dimensional actual common domain. Consequently F_infty is contained in E and equality holds there.

Take x in boundary_P F_infty outside K. It cannot lie in O: a small connected planar ball in O around x would intersect F_infty and therefore lie in the same component, placing x inside F_infty. Hence x lies in closure(D). It cannot lie in the open material D either, since a neighborhood in D could not be approached by F_infty. Thus x lies on the genuine physical wall boundary(D).

The smooth fluid-side trace of U_D is zero. The explicit p+q is continuous near x because x is outside the full source set. Taking a sequence from F_infty and using actual equality gives p(x)+q(x)=0. This proves precisely

    boundary_P F_infty \ K is contained in Z.

It needs neither a smooth planar section nor transverse intersection of the wall with P. A tangent wall point, disconnected planar section or complicated smooth obstacle topology causes no exception.

## 6. Why the accessible planar set fills the complement of the zeros

V=P\K is path connected for two disjoint closed disks. A path between two points outside Z can be chosen compactly inside V. It has a sufficiently small compact tube still contained in V. Relative closedness and local discreteness make the intersection of this tube with Z finite. Disjoint small disks around those finitely many points admit circular detours, producing a path avoiding Z. The detours stay outside K and avoid all other zeros. Therefore M=V\Z is path connected.

This argument does not need Z to be globally finite. It remains valid if zeros accumulate at the removed source rims or at infinity, because each individual path and its tube are compact subsets of V. It does not infer any connectivity of a bounded common-fluid component.

The subset F_infty intersect M is relatively open. If a limit point in M failed to belong to F_infty, it would be in boundary_P F_infty outside K and hence in Z, a contradiction. Thus it is also relatively closed. It is nonempty at large planar radius, since q=O(1/r) and the incident plane on P has modulus one. Connectedness gives M subset F_infty.

Since F_infty avoids closure(D), this yields closure(D) intersect V subset Z. In particular D intersect V, which is a planar open set, is empty because Z has no open subset. This is the key global step. It is stronger than an assumed enclosure statement and was obtained entirely from actual accessible fluid and actual zero wall traces.

## 7. Rim access and the physical boundedness contradiction

Choose a rim point y=c_1+beta_1 n, where n is a unit vector in P. If y were in the open material D, a planar neighborhood in D would contain an open portion of V, contradicting D intersect V empty. Hence y is either in G or on its smooth boundary. In either case the actual physical field is bounded on nearby points of the fluid closure.

For a concrete approach take x_epsilon=y+epsilon n with epsilon>0 small. It lies outside both disks because the closed disks have strictly positive separation. On this planar approach,

    R_1(x_epsilon)=sqrt(2 beta_1 epsilon+epsilon^2) -> 0+.

Let L=|c_1-c_2|. Disjointness means L>beta_1+beta_2, so at y,

    R_2(y)^2=|y-c_2|^2-beta_2^2
             >=(L-beta_1)^2-beta_2^2>0.

Thus R_2 stays bounded away from zero nearby. Since both radii are real and positive on this approach,

    |p+q| >= |C_1|/R_1 - 1 - |C_2|/R_2 -> infinity.

This estimate also shows that every sufficiently small point on this radial approach is outside Z; selecting a subsequence avoiding discrete zeros, as V3 does, is valid but not necessary. All these small radial points therefore belong to M and hence F_infty. Equality with the actual U_D is legal at every such point. The divergence contradicts its local fluid-side boundedness at y.

Arbitrary nonzero source phases and magnitudes cannot cancel this divergence: the other source is bounded because the disks are disjoint. Touching a physical wall at the rim cannot evade the contradiction: smooth Dirichlet regularity supplies the required bound there. The proof never asserts or needs that a source disk lies inside D.

## 8. Hostile domain cases and findings

The following attacks were checked directly against the proof:

* Material completely missing one or both source disks: allowed initially; accessible rim contradiction still applies.
* A disk or rim enclosed by a solid component: a rim inside open material contradicts the planar open-set/discrete-zero conclusion. No enclosure is assumed in order to reach it.
* A rim merely touching the wall: handled by boundedness on the actual smooth fluid closure.
* Disconnected material, handles and tangential planar sections: open planar components and their boundary property remain valid; no geometric transversality is used.
* Z accumulating at a removed disk: compact path tubes need only relative closed local discreteness, so detours still work.
* Bounded hidden common-fluid components: equality is not used there. The contradiction sequence lies in F_infty, which is explicitly connected to infinity through the actual common fluid.
* Source-face or wall-load deletion: none occurs. The complete K remains excluded from every analytic-continuation path, and there is no zero-extension cancellation in this proof.
* One coefficient zero, coincident/touching disks or extra monopoles: the current hypotheses exclude these cases, and the proof is not silently extended to them.

No first false or unsupported implication was found within the exact scoped theorem. A useful presentational clarification in the shorter lead proof is the small-ball argument justifying that the boundary of F_infty lies in closure(D) union K; STRATEGY V3 includes it explicitly. This is an elementary reconstruction of an implicit step, not an added geometric hypothesis.

## 9. Evidence, limitations and reproduction

This is a direct analytical reconstruction. Native theorem searches were run for the domain-continuation and planar-topology facts. The first returned a related Rellich lemma (arXiv:1808.01425, Lemma 3.5) with global source-field regularity assumptions not adopted here; the other results were off target. No retrieved theorem is imported into this proof, and no claim follows from retrieval absence. C1_GLOBAL_SEARCH_RAW.json preserves the actual topology-search response. Existing previously read primary exterior material is bound separately; no new paper black box or one-center pass is used.

Reproduce the source geometry and radiation expansion in section 2, the explicit derivative product and positive-orientation invariant in section 3, and every actual-domain inclusion in sections 4–7. These are exact symbolic and topological calculations; no numerical residual, finite harmonic cutoff or computational approximation enters the result. C1_GLOBAL_BIND_INPUTS.py, run with the installed Python interpreter, verifies the declared lead/V3 hashes and immutable local copies.

The original problem's first remaining arrow is still complete second-wall realization or exclusion for a genuine fixed-plane physical response beyond this explicitly excluded two-monopole family. The reviewed result does not prove full single-incidence obstacle uniqueness and does not construct an admissible same-data pair. It also does not cover more centers, higher multipoles, overlapping disks, nonparallel imaginary displacements or arbitrary outgoing data. Any fresh verifier submission, claim promotion or original-target decision remains with the lead/root.
