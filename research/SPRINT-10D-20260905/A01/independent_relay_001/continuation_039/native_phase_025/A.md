# Connected physical continua from the actual coefficient map

## 1. Carrying object and exact scope

The complete frozen phase021 P is appended before this argument. It constructs the ACTUAL continuous family, not a hypothetical residual map. Write I=[2/25,9/100], v=1/10, q_*(u)=q0(u,0) and Q_j^*(u)=Q_j(u,0). Its exact incidence is
q(t,u,chi)=(1-t)e^(i chi)q_*(u)+t p+e^(i chi)sum c_j(t,u,chi)Q_j^*(u).
Here c_j are REAL, the walls are distinct, separated, analytic, and the same nonzero outgoing field solves both whole-wall problems. The field, map Phi and modulus Q depend continuously on (t,u,chi), on one fixed annulus and on compact exterior sets. On the cylinder the actual continuous desingularized map is
H(t,u,chi)=c(t,u,chi)/t (t nonzero),
H(0,u,chi)=C(u)(cos chi,sin chi)^T.
The carrying proof gives H=C(u)v_chi+O(|t|) uniformly, with det C(u_-)>0 and det C(u_+)<0. Consequently, after reducing epsilon, H never vanishes at u=u_-,u_+ for 0<=t<=epsilon and its boundary windings are +1,-1. All these are statements about the LIMIT physical fields and exact coefficients, with the full entire plane and both wall traces. Their complete proofs and full signed certificate occur in the appended carrying object, not in an old verdict.

We prove a connected-zero conclusion absent from that object. The classical continuation architecture is background, not a claim of a new topological theorem. We give the required finite-dimensional proof to avoid importing compactness or a Fredholm degree for the unknown physical component.

## 2. An elementary compact-continuum lemma, with its proof

Let M be a compact oriented annulus and F:[a,b] times M -> R2 continuous. Assume F is nonzero on [a,b] times boundary(M), and that on the two boundary circles of every slice the winding difference, outer minus inner, is a fixed nonzero integer d. Then its zero set contains a compact connected subset meeting both endpoint slices.

Represent M by a polygonal annulus, preserving its orientation and boundary circles. Its product with [a,b] is a finite triangulable three-dimensional polyhedron. By uniform continuity, piecewise affine interpolation on finer triangulations approximates F uniformly. Perturb the finitely many vertex values by arbitrarily small vectors so that:
(a) zero is absent from every edge image;
(b) every triangle's affine map has rank two;
(c) every tetrahedron's affine map has rank two.
These conditions can be met simultaneously. The rank failures are proper polynomial equations in the finitely many vertex values. For an edge with endpoints v,w, the condition 0 in [v,w] is contained in det(v,w)=0 (including zero endpoints); avoiding that proper polynomial equation is sufficient. Finite unions of these algebraic sets have empty interior, as follows by restricting a nonzero polynomial successively in each real variable. Thus there are uniformly convergent generic piecewise affine approximations F_n. Uniform nonvanishing on the compact lateral boundary is preserved.

In each tetrahedron the zero set is either empty or a line segment, the intersection of the affine kernel with that tetrahedron. A nonempty segment ends in the interiors of two faces: edge zeros are excluded, and a line cannot lie in a face because the face restriction has rank two. Each interior face zero therefore has exactly two incident segments. Each boundary face zero has exactly one. The full zero set is a finite disjoint union of polygonal circles and polygonal arcs. The arc endpoints lie in the two caps, since there are no lateral zeros.

For clarity, we justify the signed count used on a cap. On an oriented triangle whose affine image avoids zero on its edges, its image-boundary winding is zero if its image triangle does not contain zero, and is the sign of its nonsingular affine Jacobian if zero is inside. This follows by radial projection of a convex triangle: an exterior point admits a separating line and an interior point sees each direction exactly once with the triangle's orientation. Summing these windings over the cap triangulation cancels every interior edge with its oppositely traversed copy. It leaves precisely the winding of the annulus boundary. Thus the signed number of cap zeros equals d when each cap is oriented by the SAME annulus orientation.

Orient each zero segment by requiring that its positive tangent followed by a pair of transverse vectors mapping to the standard positive basis of R2 gives the product orientation. Across a common face this orientation agrees: the restriction to the face has rank two and fixes which side is entered and which is exited. This also follows by evaluating the determinant on that oriented face and the inward transverse coordinate in the two incident tetrahedra. At a cap the induced endpoint sign is its two-dimensional zero sign multiplied by the cap's outward product-orientation sign. Therefore an arc with both ends on the same cap contributes opposite two-dimensional zero signs there. Closed curves have no endpoints. If no arc joined the two caps, the signed sum on each cap would be zero, contradicting d!=0. Hence F_n has a compact connected zero arc K_n joining both caps.

The compact subsets of a compact metric space have subsequential Hausdorff compactness. One elementary proof chooses finite 1/m nets successively, passes to subsequences on which the list of net balls meeting K_n is fixed, and uses a diagonal subsequence; the resulting limit is a nonempty compact set K and the distances in both directions tend to zero. A Hausdorff limit of nonempty compact connected sets is connected: otherwise separate its two nonempty compact pieces by disjoint neighborhoods of positive separation; for large n the whole K_n lies in their union and meets both, a contradiction. Each cap is closed, so limit points of the cap endpoints put K on both caps. Uniform F_n->F and continuity of F imply F=0 on K. This proves the lemma.

No differentiability of F, isolated zero, local inverse or continuous zero selection is used. Piecewise affine approximations are used only in this compact topological proof. Their zeros are NOT proposed as physical approximate solutions; all physical claims below use the exact limit zero set of H.

## 3. Application to the full physical family

Orient I times S1 by du wedge dchi, identifying u_- with the inner annulus circle and u_+ with the outer one. The carrying loops have windings +1 and -1, so d=-1-(+1)=-2. For ANY 0<=a0<b0<=epsilon the lemma applied to H on [a0,b0] times I times S1 supplies a compact connected K in its EXACT zero set with t(K)=[a0,b0]. K stays a positive distance from u=u_-,u_+ by compactness and lateral nonvanishing.

At every t>0 in K, c=tH=0 EXACTLY. Thus its actual incidence is
(1-t)e^(i chi)q_*(u)+t p,
with the two complete physical walls and common nonzero outgoing field from the carrying construction. At t=0 the same assignment gives the actual auxiliary base, and H=0 additionally says C(u)v_chi=0. All map/field assignments are continuous there by the uniform carrying estimates.

Include t in the physical record, together with u,chi,Phi,Q,q, and the outgoing field represented by its pulled-back inner-boundary data and its Cauchy data on one enclosing sphere. The exterior variational inverse in the carrying proof gives continuity in those records, and the full outgoing reconstruction identifies the field on the entire physical exterior. The continuous image of K is a compact connected set of ACTUAL physical records projecting onto [a0,b0]. On the real shell C-infinity continuity follows on every strictly smaller annulus by Cauchy's estimates; each member remains analytic and admissible. Both original fixed k,d are restored by the exact rotation/scaling already proved in the carrying object.

In particular one obtains an actual connected starting set meeting a compatible auxiliary base and a positive t slice, and also connected sets lying entirely at positive t and spanning any prescribed smaller local interval. We do NOT claim that K is a graph, that its positive-t part is connected, or that there is a continuous selection t -> (u,chi). We do not infer a continuum reaching t=1.

## 4. Exact source-amplitude coordinates and physical transport

There is a useful exact reparameterization, proved directly from linearity of the physical problem, not from an assumed equivariance of the iterative algorithm. For 0<t<epsilon<1 set
z=[t/(1-t)] exp(-i chi).
The map (t,chi) -> z is a homeomorphism onto a punctured disk, with inverse
t=|z|/(1+|z|), exp(i chi)=conjugate(z)/|z|.
Divide the ACTUAL total field and scattered part by (1-t)exp(i chi). This nonzero constant preserves Helmholtz, both entire zero boundary traces, outgoingness, common far-field equality and nonzeroness. It changes no obstacle. The normalized incidence becomes EXACTLY
q_*(u)+z p+sum d_j(u,z) Q_j^*(u),
d_j=c_j(t,u,chi)/(1-t) real.                         (A1)
Define d(u,0)=0 and set the walls at z=0 to the two base spheres, with normalized base field U0(u,0). The carrying O(t) uniform geometry/field estimates imply continuity at z=0 independently of arg z. This is an actual physical family on I times a small complex disk. Uniformly,
d(u,z)=C(u)(Re z,-Im z)^T+O(|z|^2).                  (A2)
Indeed c=t C(u)v_chi+O(t^2), t/(1-t)=|z|, cos chi=Re z/|z| and sin chi=-Im z/|z|. The remainder t^2/(1-t) is O(|z|^2). Thus the real z derivative at zero has determinant -det C(u), with opposite nonzero signs at the two interval ends. This does not assert analytic dependence of d or a simple bifurcation.

The connected sets of section3 map continuously, including their t=0 limits, into this normalized physical relation. For intervals a0>0 they span the corresponding positive radial interval |z| in this disk and have d=0. These are actual bifurcating physical continua off the trivial z=0 auxiliary line. No formal jet is used to supply their nonzero-z fields.

The SAME algebra applies to ANY actual whole-wall pair with incidence q_*(u)+z p and z!=0, irrespective of proximity to the base. Multiplication by (1-t)exp(i chi), with the inverse formulas above, returns its incidence to (1-t)q0(u,chi)+t p, without changing geometry. Therefore continuation in |z| to infinity is the exact parameter counterpart of t->1. It is not a proof that the normalized physical family exists for large |z|. Dividing by z instead gives coefficient-one p plus the residual entire term q_*(u)/z; the latter is generally nonzero at every finite z and must not be called the original incidence.

## 5. Limits, primary grounding and reproducibility

The new physical deduction is a connected starting continuum and its exact source-amplitude transport. The local physical family, its all-mode inverse, finite controls and winding signs are antecedents supplied in full. The topological continuum principle is established background; the self-contained proof in section2 is used here. No global properness, orientation of an infinite-dimensional Fredholm family, continuous physical zero selection, global geometry certificate or original-plane endpoint is inferred.

Primary diagnostic source: Jean Mawhin, 'Leray-Schauder continuation theorems in the absence of a priori bounds', Topological Methods in Nonlinear Analysis 9 (1997),179-200, DOI 10.12775/TMNA.1997.008, paper_id Mawhin1997, no arXiv id. Section2 Theorem1 states, for a completely continuous fixed-point map on a bounded open cylinder, no boundary fixed points and nonzero initial degree, that the fixed-point set contains a continuum meeting both endpoint slices. Section3 Theorem2 adds a continuous functional proper on the full solution set, two avoided functional values bracketing its initial values, and obtains endpoint continuation; its proof uses connectedness and properness to contradict an unbounded continuum. The definitions of complete continuity and properness and that entire proof were read. These are NOT verified hypotheses for our global physical relation and neither theorem is imported to assert such a component. Our finite-dimensional lemma includes the proof actually used.

The publisher's public PDF was readable through the native web tool, but two direct Python downloads and one installed curl download failed (404, TLS EOF, and TLS handshake respectively); the raw records are retained. This is a retrieval limitation, not mathematical evidence against the theorem. No unavailable external proof is a black-box dependency.

The complete physical construction/certificate code and its frozen output are supplied in the carrying text. There is no new floating-point certificate and no unchanged certificate is replayed by this author. Reproduce the new argument by checking section2's finite polyhedral proof, the exact boundary windings in the complete carrying object, and the displayed scalar identities in section4.

Exactly one first open ORIGINAL physical arrow remains: construct actual coefficient-free distinct whole-wall pairs approaching t=1 with the uniform meridian holomorphic width, first/second derivative bounds and positive physical difference-quotient lower bound required by the phase021 endpoint criterion. The new continuum is confined to the established small parameter domain. Full-class uniqueness and the original exact counterpair alternative remain unresolved.
