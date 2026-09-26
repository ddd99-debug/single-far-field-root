# C2: actual-component filling, the critical separator, and an exact hostile model

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. gpt-6-astra/ultra required; effective backend UNVERIFIED. This is a bounded support proof, not independent verification and not a resolution of the original problem.

## 1. Definitions and inherited physical facts

Fix the original k>0, d, and coefficient-one plane p(x)=exp(ik x·d). Let D be one admissible original obstacle, G=R³\closure(D) its connected exterior, and U=p+s its actual sound-soft total field. Only s is outgoing. Let V be a bounded GLOBAL connected component of N={x in G:U(x)≠0}. This antecedent is not claimed to occur.

The precise inherited facts are: U is analytic in G, smooth from G up to every original smooth wall; U=0 on that wall; the extension W=U in G, W=0 in closure(D), is Lipschitz on each bounded ball; s and its first derivatives are O(1/|x|); and an outgoing homogeneous Dirichlet solution in a smooth connected exterior is unique. The derivations are in the designated B4 `CARRYING_FOUNDATIONS.md`, read for this task. No historical verdict is used as a proof premise. The topological and geometric arguments below are supplied completely.

On every point of ∂V∩G, U=0. Otherwise a connected nonzero ball would join that point to V. On ∂V∩closure(D), W=0 by definition. Hence W=0 on the whole ∂V.

## 2. Exact filling lemma for an actual field

**Statement.** Put F=closure(D)∪closure(V), let H be the unbounded connected component of R³\F, put K=R³\H, and define D+=int(K). Then:

1. K is bounded and regular closed, so closure(D+)=K and G_(D+)=H is connected.
2. D+ contains D and V. In particular D+ differs from D by a nonempty open set.
3. ∂H⊂∂D∪∂V and W=0 on ∂H.
4. U|H is exactly the same coefficient-one-plane plus outgoing solution, with the same full far field, and a zero continuous boundary value on ∂H. Its zero extension across K is locally Lipschitz and supplies the usual local H01 zero-boundary condition without any smoothness assumption on ∂H.
5. If ∂H is one-sided C∞, D+ is an admissible original obstacle and (D,D+) is an exact original same-data pair.

**Proof.** F is compact and equals closure(D∪V), so it is regular closed. Outside a ball containing F, R³\F is connected; all such points belong to H. Consequently K is bounded. Every point of K either belongs to F or belongs to a component of the open set R³\F other than H. Those other components are open and are contained in int(K). Also D∪V⊂int(K), and F=closure(D∪V)⊂closure(int(K)). Thus K⊂closure(int(K)); the reverse inclusion follows because K is closed. This proves K=closure(D+). The connected exterior is H by construction. The stated inclusions prove distinctness, since V⊂G.

A point of ∂H cannot lie in the interior of F. Nor can it lie in R³\F: a small ball there lies in one component, and if it meets H it lies in H. Hence ∂H⊂∂F⊂∂D∪∂V. The whole zero-boundary assertion follows from the physical wall condition and Section 1.

The restriction U|H retains its actual PDE and its original scattered field; H agrees with G outside a large ball. Therefore its incident coefficient, radiation condition, and every far-field value are literally unchanged. This step performs no independent matching of boundary data and discards no old-wall source.

For completeness define W_H=W on H and W_H=0 on K. On a fixed ball let L bound the Lipschitz constant of W on a slightly larger ball. If x,y are both in H or both in K, the Lipschitz inequality is immediate. If x∈H and y∈K, their segment first meets ∂H at z, where W(z)=0, and |W_H(x)-W_H(y)|=|W(x)-W(z)|≤L|x-z|≤L|x-y|. Thus W_H is Lipschitz. For a compactly supported smooth cutoff η, ηU restricted to H has zero whole-boundary values and |ηU(x)|≤C dist(x,∂H) near ∂H. The distance cutoffs χ_ε, zero at distance≤ε and one at distance≥2ε, give χ_εηU→ηU in H¹(H): the additional product-gradient term is bounded pointwise and supported in a boundary layer whose volume tends to zero. Mollification of each compactly supported cutoff gives ηU∈H01(H). This establishes the local weak boundary condition without assuming a trace theorem on ∂H.

If ∂H is one-sided C∞, D+ meets all original geometric requirements. U|H is a physical solution with the original plane and outgoing scattered part. Smooth exterior uniqueness identifies it with U_(D+), so its full far field equals that of D. ∎

**Scope.** The first four claims construct an exact rough enlarged scatterer conditional on an ACTUAL V. They do not establish the C∞ condition, and the original target does not admit replacing it by a rough obstacle.

## 3. Noncritical filled boundaries are automatically legal

At an interior zero q∈G, “noncritical” means the complex gradient ∇U(q) is not the zero vector: at least one first derivative of Re U or Im U is nonzero. At q∈∂D, the corresponding condition is h(q)=∂νU(q)≠0, where ν points into G. Since the tangential derivatives vanish on ∂D, this is exactly nonvanishing of the exterior first derivative.

**Statement.** In the setting of Section 2, suppose every q∈∂H∩G is noncritical and every q∈∂H∩∂D has h(q)≠0. Then ∂H is a compact one-sided C∞ boundary. The filled obstacle D+ is therefore an exact distinct admissible same-data obstacle.

**Proof, interior points.** Fix q∈∂H∩G. Since ∂H⊂∂D∪∂V, q∈∂V. Rotate the complex phase by a constant so that f=Re(exp(-iα)U) has ∇f(q)≠0, and put g=Im(exp(-iα)U). The implicit function theorem gives a small coordinate box B, wholly in G, in which {f=0} is a smooth sheet and the sets B+={f>0}, B-={f<0} are connected half-boxes. Both half-boxes lie in N.

Suppose g is nonzero at any point of the middle sheet inside this box. A sufficiently small ball about that point has U≠0 and joins B+ to B-. Every other nonzero point of the middle sheet similarly joins a half-box. Therefore N∩B is path connected. The box meets V because q∈∂V. Thus every nonzero point in B belongs to V. But the box also meets H because q∈∂H, and H∩B contains a nonzero point: otherwise U would vanish on a nonempty exterior open set and then throughout G, contradicting its plane-wave asymptotics. This is impossible, because H is disjoint from closure(V).

It follows that g vanishes on the ENTIRE local middle sheet. Hence N∩B=B+∪B-. At least one half-box belongs to V. At least one half-box contains H points and belongs to H, because it is connected and disjoint from closure(V). These must be opposite half-boxes. Thus ∂H∩B={f=0}, with H on one side. In particular rank-two regular complex zeros cannot lie on this separating outer boundary. Interior analyticity of U makes this sheet analytic, although only smoothness is needed.

**Proof, original-wall points.** Fix q∈∂H∩∂D with h(q)≠0. In smooth boundary-normal coordinates (y,t), with t>0 in G, the zero boundary condition gives U(y,t)=t A(y,t), where A is smooth and A(q,0)=h(q)≠0. After shrinking the half-box, A never vanishes, so its whole exterior half-box lies in one connected component of N. The half-box meets H and thus cannot meet V. Moreover it cannot meet closure(V): any such closure point in the half-box has nonzero U and would belong to V. Hence this connected half-box lies in R³\F; since it meets H, it is entirely in H. The local inner half-box is in D⊂D+. Therefore ∂H agrees with ∂D locally at q and is one-sided C∞.

These local descriptions hold at every point of the compact ∂H. They are precisely the required one-sided smooth-boundary charts. Section 2 now gives the legal same-data pair. ∎

**Consequence and exact limit.** Any ACTUAL bounded global V whose filling fails to be admissibly smooth must have at least one critical complex zero on its filled outer boundary, either ∇U=0 in G or h=0 on an old wall. Conversely, merely locating a critical zero says nothing about existence of V. No genericity, finite-multiplicity, or no-critical-zero hypothesis is claimed for the original obstacle class.

## 4. Exact hostile example: bounded global component with no smooth zero envelope

This model tests the geometric implication only. It is not a physical fixed-plane field for any bounded obstacle.

Let a=b=k/√2 and define

    B(t) = Σ_(m≥0) (-1)^m (t/2)^(2m+1)/(m!(m+1)!),
    v(x,y,z) = [B(aρ)/ρ](x+iy) sin(bz),   ρ=√(x²+y²),

with the analytic limiting value on the axis. Thus B is the order-one Bessel function, here defined by its complete convergent series rather than imported as a black box. The ratio test gives convergence on every compact complex t-set. Since B(aρ)/ρ is an entire power series in ρ²=x²+y², v is entire real analytic. Coefficient differentiation gives

    t² B'' + t B' + (t²-1)B = 0.

For ρ>0 the cylindrical Laplacian then gives (Δ+a²+b²)v=0. Analyticity extends this identity across the axis, so v solves the original-frequency Helmholtz equation everywhere.

For 0<t≤1, the alternating series has decreasing magnitudes, and B(t)≥t/2-t³/16>0. The exact rational alternating-tail certificate `bessel_exact_test.py` proves B(4)<0. Thus B has a first positive zero α∈(1,4). This zero is simple: at a positive point the displayed ODE is nonsingular, and zero value and derivative would force the identically zero ODE solution, contradicting positivity near zero. The same reasoning makes every positive zero simple; analyticity makes them locally finite.

The set

    V0 = {0<ρ<α/a,  0<z<π/b}

is connected and v≠0 there. Its boundary is contained in the zero set. It is therefore a bounded GLOBAL nonzero component, not just a selected cavity. Its two real phases are independent and its phase winds once around the axis. Filling its closure produces the ordinary closed finite cylinder, with circular corner seams between caps and side wall.

The COMPLETE zero set of v is the union of the axis, the horizontal planes z=nπ/b, and the vertical circular cylinders ρ=β/a at all positive real zeros β of B. No nonempty compact boundaryless embedded C1 hypersurface is contained in this zero set. Indeed the arrangement is locally finite; its two-dimensional sheets are planes and cylinders, meeting transversely along circles. A C1 hypersurface cannot switch from one such sheet to another at a transverse intersection: the limiting tangent planes would disagree. A point on the axis away from a horizontal plane has only a one-dimensional local zero set and cannot belong to such a hypersurface; at an axis/plane point the only possible two-dimensional sheet is that plane. Consequently every connected hypersurface component must lie in a single plane or a single infinite cylinder. The inclusion in that connected sheet is locally open by the inverse function theorem in equal dimensions, and is closed by compactness. It would have to be the whole noncompact sheet, a contradiction.

In particular there is no exact smooth zero envelope available anywhere in this model. Rounding the finite-cylinder corners necessarily leaves the zero set. At every cap/side intersection both the radial factor and sin(bz) vanish, so ALL first derivatives of v vanish. This is exactly the critical-separator failure left open by Section 3. The removed axis is swallowed inside the filled solid; its rank-two vortex points are not points of the filled outer boundary.

**Physical matching rejection.** This model cannot be the germ of an actual original physical field on any nonempty exterior open set, for any bounded obstacle and the specified plane. If it were, analytic continuation on connected G would make that actual field equal v everywhere in G. But v vanishes on the entire plane z=0. Along any sequence in that plane escaping the obstacle, U=v=0 would imply s=-p and |s|=1, contradicting s=O(1/|x|). Thus the model is an exact hostile test of the smooth-envelope inference and an exact rejected candidate for physical Cauchy matching. It is not a counterexample to uniqueness.

## 5. What is solved and the first unsupported arrow

Solved in this scoped argument: actual bounded global V → exact rough filled obstacle with the same complete physical field; noncritical filled outer boundary → original admissible same-data pair; and a complete analytic hostile test showing bounded-global/H01/phase information alone does not supply smooth zero-wall extraction.

The failed proof attempt is “fill V, then smooth the new boundary while keeping it a zero wall.” Section 4 refutes that implication for analytic Helmholtz fields even when V is genuinely global. No hostile example meeting the actual coefficient-one-plane/outgoing hypothesis was found, so that physical extension is NOT declared false.

Exactly one first open arrow for this branch is:

    The actual fixed-plane/outgoing condition controls or excludes the critical-zero
    separator on the filled outer boundary of a bounded global nonzero component.

It could close by ruling out actual V, or by proving an exact smooth legal envelope despite critical points. Neither has been shown here. The independent full-Cauchy realization problem remains prior to this arrow when one starts from an abstract eigenfield instead of an already actual V.

## 6. Reproduction and external-result boundary

Run `bessel_exact_test.py` with the installed interpreter. It uses only Python standard-library fractions, prints exact rational intervals for B(4), and verifies the coefficient recurrence. It does not numerically simulate scattering or claim a residual certificate. The analytic arguments above establish the geometric and physical conclusions. Primary-source attribution and scope are in `SHORT_PRIMARY_AUDIT.md`; no retrieved theorem is a black-box premise of Sections 2–4. Native theorem-search outputs, including irrelevant returns, are preserved. No verifier service was called by this support task.

Terminal verdict: CHECKPOINT.
