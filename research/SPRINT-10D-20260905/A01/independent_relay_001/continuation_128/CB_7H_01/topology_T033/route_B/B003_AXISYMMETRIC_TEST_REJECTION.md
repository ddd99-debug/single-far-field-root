# B003 — exact axisymmetric rejection of B002, including hidden cells

AUTHOR_RESEARCH reconstruction of a standard finite-eigenspace/symmetry mechanism. Not a new CB theorem or terminal contribution. This test rejects the specific AXISYMMETRIC B002 geometry as an equal-data candidate; it does not reject its valid actual-source cancellation example.

## Scoped statement

Let two bounded one-sided smooth obstacles with connected OWN exteriors be invariant under every rotation about the same axis. If the original incident direction d is not parallel to that axis, equality of their full complex farfields for p_d implies equality of the obstacles. No simplicity of eigenvalues, analytic physical wall, absence of hidden fluid, or finite decomposition of intersections is assumed. Material/boundary connectedness is unnecessary for this particular scoped statement.

## 1. The original datum forces infinitely many auxiliary incident equalities

For every symmetry rotation R, physical forward uniqueness gives

 U_j^{R d}(x)=U_j^d(R^{-1}x),
 F_j(theta;R d)=F_j(R^{-1}theta;d).

Both exact normal derivatives transform with the same R. Thus one equality for d gives equality for every Rd in its infinite circle orbit. Each auxiliary plane has coefficient one. This is a consequence of the actual symmetry of BOTH fixed materials; arbitrary incidence variation is not being assumed for the original problem. Unlike time reversal, these are infinitely many DISTINCT plane directions.

## 2. A fixed bounded chamber retains every hidden fluid component it meets

Let E be the unbounded component of G1 intersect G2. If the obstacles differ, after swapping labels there is a nonempty open subset of D2 lying in G1. Indeed the materials are regular open, so a proper difference cannot consist solely of the other smooth boundary. Set

 Omega=G1 minus closure(E).

It is bounded and has a nonempty connected open component V containing some such strict-difference point. Its shape does not depend on the incident direction. It may include hidden common-fluid components and have nonsmooth/cuspidal boundaries. No regularity of V is assumed.

For every forced auxiliary direction e=Rd, let u=U1^e on V. Its boundary trace is zero pointwise in the following precise sense. The globally continuous own zero extension W1^e is zero on Gamma1. Every point of boundary(V) not on Gamma1 is in G1 and lies on boundary(E). Such a point cannot be in the interior of G2 (else an open common-fluid ball meeting E would lie in E), and cannot be in D2 (else a neighborhood could not meet E); it lies on Gamma2. Approaching from E gives U1^e=U2^e and hence the zero Dirichlet limit. Thus u has zero continuous values on all boundary(V).

The restriction lies in H01(V), including rough boundary points. On a compact neighborhood of closure(V), W1^e is Lipschitz by smooth own-wall regularity and zero extension. The function v0 equal to u on V and0 outside is also globally compactly supported Lipschitz: for points on different sides of V, use a first exit along the segment and the zero boundary value. To verify H01, take a smooth scalar cutoff eta equal0 for t<=1 and1 for t>=2 and set v_epsilon=v0 eta(|v0|/epsilon). These functions have compact support inside V; they are approximable by smooth compactly supported functions there. They converge in H1 to v0. On the shrinking region0<|v0|<2epsilon the differentiated cutoff term is bounded by a fixed multiple of |grad v0|, and its L2 integral tends to0; the remaining errors do likewise. This proves the claimed trace space without finite-perimeter or Lipschitz-boundary assumptions.

Because u solves Helmholtz in its OWN true G1, its restriction belongs to

 E_V={v in H01(V): integral grad v.grad conjugate(phi)=k^2 integral v conjugate(phi), all phi in H01(V)}.

This chamber retains the old physical wall and every hidden interface through its actual values. It is not a free eigenfunction selected by hand.

## 3. The full eigenspace is finite

Choose a cube Q containing closure(V). Zero extension embeds H01(V) in H01(Q), preserving the Dirichlet energy. Every linear combination in E_V has energy k^2 times its squared L2 norm. Project onto ALL cube sine eigenmodes with eigenvalue at most k^2. There are finitely many. If an E_V vector has zero projection, its energy is strictly larger than k^2 times its norm unless it is zero. The projection is therefore injective on E_V, proving finite dimension. Every resonance and multiplicity at k is retained.

This is the complete elementary argument also printed in the fully read C082 A2 section1; its old verdict is not used.

## 4. Distinct forced planes give independent chamber fields

For any finite distinct directions e1,...,eN from the rotation orbit, suppose sum c_n U1^{e_n}=0 on V. Interior unique continuation in connected G1 makes this sum zero throughout G1. At infinity this says

 sum c_n exp(ik e_n.x)=O(1/|x|).

Average the squared modulus over expanding balls. Each diagonal plane contribution tends to |c_n|^2, while each off-diagonal average tends to0: the integral of exp(ik(e_n-e_m).x) divided by ball volume tends to0 by the explicit polar integral, since e_n differs from e_m. The O(1/|x|) right side has mean square tending to0; removing a fixed interior ball does not alter the limit. Hence every c_n=0. Thus the chamber fields are linearly independent for arbitrary N, contradicting finite dim(E_V).

This argument uses all distinct physical incident directions generated by symmetry and no selected-mode approximation to a forward field. It does not assert that a finite-dimensional distributional incoming kernel is smooth; the C082 abstract countertest is irrelevant to this distinct infinite orbit.

## 5. Application and limits

B002's pair is axisymmetric about e3 while d=e1. It therefore CANNOT satisfy its complete same-data equation(B6), at any fixed k>0. Its actual q1=q2 on the shielded opposite patch and its hidden H remain correct; they illustrate the insufficiency of those conditions rather than realize equality.

For a general CB pair there is no common continuous rotation symmetry. Even for axisymmetric pairs with d along the symmetry axis, the orbit is a single plane, and the proof gives no contradiction. Replacing arbitrary original geometries by symmetric or generic ones would change their actual fields and is not allowed.

Status: a completed physical rejection test for one chosen legal geometry; mechanism is standard/reuse and worldwide/corpus novelty is not claimed. Original CB and SC targets are unchanged and unresolved.
