# Exact recovery from the complete exponential traction family

RH_MODE=RETHLAS_ONLY. Helper tag: helper_stress. Required role gpt-6-astra / ultra; effective backend UNVERIFIED. This is a bounded independent mathematical check of the fresh root claim. No theorem verifier was invoked, and no final nonauthor audit status is asserted. All earlier helper files remain frozen.

The result below is a sufficient-observable theorem in the original physical obstacle class. It does not assert that the fixed full complex far field determines the additional observable family used as hypothesis.

# Definitions and standard foundations

Fix exactly the original k>0 and d∈S². For each original admissible obstacle D, write G_D=R³\closure(D), let U_D=e^{ikd·x}+u_D^s be its coefficient-one physical sound-soft total field, and use the outward obstacle normal ν_D. Set

\[
q_D=\partial_{\nu_D}U_D,\qquad
M_D=\nu_D|q_D|^2\,dS_{\partial D},\qquad L_D=\operatorname{div}M_D.
\]

The vector measure is compactly supported and finite. The distribution L_D is defined by

\[
\langle L_D,\phi\rangle
=-\int_{\partial D}|q_D|^2\nu_D\cdot\nabla\phi\,dS,
\qquad\phi\in C_c^\infty(\mathbb R^3).
\tag{A1}
\]

For τ>0 and real unit ω define

\[
B_D(\tau,\omega)
=\int_{\partial D}e^{\tau\omega\cdot x}(\omega\cdot\nu_D)|q_D|^2\,dS.
\tag{A2}
\]

The original meaning of a smooth obstacle boundary is the usual local one-sided smooth domain condition. Thus smooth signed-distance coordinates exist near every original boundary point, the total field is smooth from the exterior up to that boundary, and D=int(closure D). No analyticity of the obstacle boundary is assumed. Neither D nor its boundary must be connected.

Only these standard foundations are used:

* For real k, a distributional solution of (Δ+k²)w=0 on an open Euclidean set is smooth and real analytic there. On a connected open set, such a solution which vanishes on a nonempty open subset vanishes throughout.
* The physical outgoing scattered field is O(1/r) uniformly outside a ball. Consequently its coefficient-one total field cannot vanish identically on its connected exterior, because |e^{ikd·x}|=1.
* One-variable complex identity theorem: an entire function on C vanishing on the real line vanishes identically. Its use in three variables is iterated explicitly below, not replaced by an incorrect assertion about arbitrary complex zero sets.
* Fourier inversion for a Schwartz function φ: with hat φ(η)=∫e^{-iη·x}φ(x)dx, one has φ(x)=(2π)^{-3}∫e^{iη·x}hat φ(η)dη. The integral and its derivatives converge absolutely because hat φ is rapidly decreasing.

These are general foundations, not imports from an inverse-obstacle uniqueness result. The required theorem-search query for compact-distribution Laplace injectivity and normal-measure support returned unrelated or insufficient results (arXiv:1708.06300 Lemma 5.1, 1210.0124 Theorem 1.3.3, and 1104.0789 Theorem 1.2). None is used as a dependency. The relevant distribution argument is proved directly here.

# Lemma A: the normal derivative does not vanish on an open boundary patch

## Statement

For any nonempty original admissible D, no nonempty relatively open subset of ∂D has q_D identically zero. Hence {x∈∂D:q_D(x)≠0} is dense in ∂D.

## Proof

Suppose q_D vanishes on such a patch. Choose a small connected ball O centered in the patch so that O∩∂D is a smooth dividing wall, with an open interior side and an open exterior side. Define W=U_D on O∩G_D and W=0 on O∩D, taking its trace value zero on the wall. The zero Dirichlet trace makes W∈H¹_loc(O).

Green's identity against a compactly supported test function in O shows

\[
(\Delta+k^2)W=q_D\delta_{O\cap\partial D}=0
\quad\text{in distributions on }O.
\]

There is no derivative-of-delta term because U_D has zero trace. The remaining normal derivative jump is zero by hypothesis. Thus W is an analytic Helmholtz solution in O and vanishes on its open interior side. Unique continuation gives W=0 in O. It follows that U_D vanishes on a nonempty exterior open set, and then on all of the connected G_D.

This is impossible: U_D=e^{ikd·x}+O(1/r) at infinity and |e^{ikd·x}|=1. Therefore no such patch exists. If the nonzero set were not dense, its complement would contain a nonempty relatively open patch where q_D vanishes identically. This proves density. The argument treats every original boundary component separately and does not require simple connectivity.

# Lemma B: the divergence distribution retains the full boundary support

## Statement

For each original admissible obstacle,

\[
\operatorname{supp}L_D=\partial D.
\tag{A3}
\]

## Proof

Equation (A1) gives supp L_D⊂∂D. To prove the reverse inclusion, first take y∈∂D with q_D(y)≠0 and any sufficiently small neighborhood N of y. Let ρ be a smooth signed distance to ∂D on a tubular neighborhood inside N, positive on the exterior side. Then ∇ρ=ν_D on the wall.

Choose a smooth nonnegative cutoff η compactly supported in this tubular neighborhood and with η(y)>0. The test function φ=ρ η, extended by zero outside the coordinate neighborhood, is smooth and compactly supported in N. On ∂D it has φ=0 and ∂νφ=η. Consequently

\[
\langle L_D,\phi\rangle=-\int_{\partial D}\eta|q_D|^2\,dS<0.
\tag{A4}
\]

Strict negativity follows from continuity and q_D(y)≠0. Thus every neighborhood of y detects L_D, so y∈supp L_D.

Lemma A makes these nonzero-q points dense in the full boundary, and distributional support is closed. Therefore all of ∂D lies in supp L_D, including isolated or more complicated zeros of q_D.

This is where the special normal-measure structure matters. A general nonzero vector measure can have zero divergence; no such general injectivity has been assumed. Formula (A4) isolates the normal derivative of the test function and prevents tangential or curvature terms from hiding a nonzero normal density. Distinct original boundary components do not cancel this local test.

For D=∅, the boundary and both distributions are empty or zero, so (A3) holds as well. Conversely a nonempty bounded open set has nonempty boundary, and Lemma A guarantees nonempty support.

# Lemma C: the full real exponential family determines L_D

## Statement

If B_{D_1}(τ,ω)=B_{D_2}(τ,ω) for every τ>0 and every real unit ω, then L_{D_1}=L_{D_2} as compactly supported distributions.

## Proof

Define for z∈C³ the entire function

\[
\mathcal L_D(z)
=-\int_{\partial D}e^{z\cdot x}(z\cdot\nu_D)|q_D|^2\,dS.
\tag{A5}
\]

This is the action of L_D on e^{z·x}, defined by a cutoff equal to one near its compact support. Compactness and finite total surface density allow complex differentiation under the integral on every bounded set of z; equivalently, expand the exponential in its uniformly convergent power series on those compact sets. Hence the function is entire in all three variables.

At z=τω with τ>0,

\[
\mathcal L_D(\tau\omega)=-\tau B_D(\tau,\omega).
\tag{A6}
\]

Every nonzero real vector ξ can be written as τω with τ=|ξ|>0 and ω=ξ/|ξ|. Thus H=mathcal L_{D_1}−mathcal L_{D_2} vanishes on R³\{0}, and by continuity also at zero.

Fix real x₂,x₃. The entire function z₁↦H(z₁,x₂,x₃) vanishes for all real z₁, so it vanishes for all complex z₁. Next fix arbitrary complex z₁ and real x₃. The entire function z₂↦H(z₁,z₂,x₃) vanishes for all real z₂ by the previous conclusion, hence for all complex z₂. Finally, for arbitrary complex z₁,z₂, the same argument in z₃ gives H=0 on C³.

In particular, ⟨L_{D_1}−L_{D_2},e^{iη·x}⟩=H(iη)=0 for every real η. For φ∈C_c∞⊂Schwartz, apply Fourier inversion in (A1), differentiating the inversion integral. Interchanging the η integral and each finite surface measure is justified by

\[
\int_{\mathbb R^3}|\eta|\,|\widehat\phi(\eta)|\,d\eta<\infty.
\]

Therefore

\[
\langle L_{D_1}-L_{D_2},\phi\rangle
=(2\pi)^{-3}\int\widehat\phi(\eta)H(i\eta)\,d\eta=0.
\]

This proves equality of distributions directly, without trying to recover the full vector measure M from its divergence.

# Lemma D: the boundary determines the original obstacle

## Statement

If two original admissible obstacles have the same boundary, then they are equal.

## Proof

Let S be their common compact boundary. For each j,

\[
\mathbb R^3\setminus S=D_j\,\dot\cup\,G_j.
\]

Both terms are open; thus G_j is open and closed relative to R³\S. Since it is connected, it is a connected component of R³\S. Since D_j is bounded, G_j contains the region outside a sufficiently large ball, and so it is the unbounded component.

There is only one unbounded component of the complement of a compact set: any unbounded component meets the connected region outside a ball containing S, and that entire exterior region belongs to one component. Hence G₁=G₂. Taking complements gives closure(D₁)=closure(D₂).

Finally D_j=int(closure D_j) for each smooth one-sided obstacle: a boundary point cannot be interior to its closure because every sufficiently small boundary chart has an open exterior side. Therefore D₁=D₂. Disconnected obstacle components and nontrivial boundary topology do not affect this argument. If S is empty, the same reasoning yields G_j=R³ and D_j=∅.

# Theorem: global injectivity of the complete exponential traction observable family

## Statement

Fix the original k>0 and d∈S². Let D₁,D₂ be any original admissible bounded smooth sound-soft obstacles with connected exteriors, and let their total fields have exactly the coefficient-one incident wave e^{ikd·x} and outgoing scattered parts. Define B_D by (A2). If

\[
B_{D_1}(\tau,\omega)=B_{D_2}(\tau,\omega)
\quad\text{for every }\tau>0\text{ and every real }\omega\in S^2,
\]

then D₁=D₂. No connectivity of D_j or ∂D_j, convexity, analyticity, star-shapedness, nesting, spectral restriction, or mismatch regularity is assumed.

## Proof

Lemma C gives equal distributions L_{D_1}=L_{D_2}. Their supports are therefore equal. Lemma B identifies those supports as the complete original boundaries. Lemma D then gives equality of the obstacles. Lemma A supplies the only physical input needed to prevent hidden open zero-density boundary patches. The empty-obstacle cases are covered by Lemmas B and D.

# Adversarial checks and exact original-target boundary

The proposed countermechanisms were tested at their precise points of entry. Divergence does lose information for general vector measures, but the normal test in (A4) prevents that loss from hiding any physical boundary point. A density could hide an open patch if it vanished there, but Lemma A rules this out for the physical q. Pointwise zeros do not hide support because the nonzero set is dense. Disconnected original components can be tested locally. Boundary topology is handled through the connected unbounded exterior. The empty obstacle has zero observable and zero distribution; a nonempty physical obstacle has nonempty distributional support.

The derived theorem is not original alternative A: its hypothesis is equality of an additional infinite family of spatially weighted boundary quantities. The one remaining original arrow on this route is exactly

\[
F_{D_1}(\theta;d,k)=F_{D_2}(\theta;d,k)\quad(\theta\in S^2)
\quad\Longrightarrow\quad
B_{D_1}(\tau,\omega)=B_{D_2}(\tau,\omega)
\quad(\tau>0,\ \omega\in S^2).
\tag{OPEN}
\]

The frozen helper proof, equation (18), does not establish OPEN: it expresses the difference of the two B values as a signed difference of bulk directional energies of the zero-extended physical total fields. Replacing that bulk term by zero would be unsupported. No counterexample to OPEN is claimed either, because with the theorem above such a physical counterexample would already be an original equal-far-field pair.

Reproducibility: the proof is analytic; its signs can be checked directly from (A1) and (A5). No numerical certificate or executable computation is used. The native memory record tagged helper_stress records the independent derivation and adverse-case checks. This addendum has its own checksum; previous helper files and their manifest are preserved.

Terminal verdict for the original problem: CHECKPOINT.
