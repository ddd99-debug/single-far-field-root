# Claim 1 independent audit

Terminal verdict for this bounded Claim 1 lane: PROVED.

Theorem audited: the entirety of Claim 1, through Lemmas 1 and 2. This is not the terminal verdict on the entire two-claim packet, which belongs to the parent. Critical errors: none. Gaps: none. First unsupported line in Claim 1: none found.

RH_MODE=RETHLAS_ONLY. DEVICE=A. Requested model/effort: gpt-6-astra/ultra; effective backend identity UNVERIFIED. Only the current source packet, the parent task/clarification, fresh reasoning, and public primary sources were used. No previous result or author/helper verdict was used as a premise.

## Hypotheses and meaning of the class

The indicated original class is bounded open smooth one-sided obstacles D, with connected exterior G_D=R³ minus closure(D). Smooth one-sided boundaries imply regular openness D=int closure(D). A finite disconnected union is allowed; connectedness of D is unused. The fields have coefficient-one incidence exp(ik x·d), k>0 real and |d|=1, zero trace on the original smooth boundary, and outgoing scattered part. The two full complex far fields agree.

The packet uses the shorthand “original admissible” instead of reproducing the original charter. This audit uses precisely the smooth one-sided, bounded, connected-exterior hypotheses explicitly indicated in the current statement/proof. It does not certify an unspecified larger class. No extra hypothesis on E, its components, topology, spectrum, or boundary regularity is needed.

## Sequential statement checks

1. **Definitions.** For U=f+ig, Im(conj(U)∇U)=f∇g−g∇f. On a zero-free local branch U=|U|exp(iθ), Im(dU/U)=dθ and J=|U|²∇θ. Along any closed piecewise smooth zero-free curve, one can lift the phase on finitely many consecutive small parameter intervals. The lift changes by an integer multiple of 2π at the final endpoint because the original complex values agree. This proves the integral-period assertion without assuming a global real phase.

2. **Lemma 1: relabelling and nonempty E.** If D1⊂closure(D2), openness of D1 implies D1⊂int closure(D2)=D2. If both inclusions held, the obstacles would coincide. After relabelling, O=D1 minus closure(D2) is therefore nonempty and open. It lies in G_D2. Since G∞⊂G_D1 and closure(G_D1) avoids int(D1), closure(G∞) avoids D1. Thus O⊂E. This is an inclusion of open sets, not merely a boundary difference.

3. **Lemma 1: boundedness and openness.** The obstacles are contained in one ball. Outside a larger ball, their common exterior is connected, so this entire exterior belongs to G∞. E is consequently bounded. It is the intersection of the two open sets G_D2 and R³ minus closure(G∞), so it is open.

4. **Lemma 1: equality only on G∞.** The scattered-field difference is outgoing and has zero full far field. The outgoing spherical expansion proves that it vanishes outside a ball, and Helmholtz analyticity propagates this equality through connected G∞. No continuation across an obstacle boundary or into an unrelated bounded common-exterior component is used.

5. **Lemma 1: complete zero trace of E.** Let a∈∂E. Since closure(E)⊂closure(G_D2), if a∉G_D2 then a∈∂D2, where U_D2=0. Otherwise a∈G_D2. Because E is open, a∉E, so a∈closure(G∞). Since points of E approach a, a cannot be in open G∞, hence a∈∂G∞. If also a∈G_D1, a small ball about a lies in the common exterior and meets G∞; connectedness of the ball forces it entirely into that component, contradicting a∉G∞. Also a∉int(D1), since closure(G∞) avoids D1. Therefore a∈∂D1. A sequence a_n∈G∞ converging to a gives U_D2(a)=lim U_D2(a_n)=lim U_D1(a_n)=0. Continuity on the two respective original-domain sides is sufficient. This proves the trace on every boundary point, without hidden-component gluing.

6. **Lemma 1: bounded derivatives.** On any fixed bounded part of closure(G_D2), interior regularity and smooth Dirichlet boundary regularity give continuous derivatives through order two. The relevant set is compact. A finite cover by original boundary charts and interior neighborhoods gives uniform bounds. The smoothness is needed on ∂D2, not on ∂E. The proof of this regularity is reconstructed below, with the core boundary H² argument checked against a primary source.

7. **Lemma 1: U cannot vanish on a nonempty exterior open set.** Analyticity on connected G_D2 would imply U≡0. Along sufficiently large x=td, coefficient-one incidence gives U(td)=exp(ikt)+O(1/t), which cannot vanish for all large t because its modulus tends to one. Thus every nonempty exterior open set contains a point where U≠0.

8. **Lemma 1: J cannot vanish on a nonempty exterior open set.** If it did, choose a smaller connected ball there with U nowhere zero. A local phase exists and ∇θ=J/|U|²=0, so θ=α. The real Helmholtz solution Im(exp(−iα)U) vanishes on that ball and hence on all connected G_D2. Its values on td are sin(kt−α)+O(1/t). On the sequence kt−α=π/2+2πn they tend to one, contradiction. This also proves real linear independence of f,g on every nonempty exterior open set. The fixed positive k and plane-wave incidence are essential here.

9. **Lemma 2: classical divergence and boundary value.** Since Δf=−k²f and Δg=−k²g, div J=fΔg−gΔf=0 in E. At each point of ∂E, f=g=0 and the gradients are bounded on their side, so J has zero continuous trace. The C² bounds give a uniform bound L for the operator norm of DJ in E.

10. **Lemma 2: globally Lipschitz zero extension.** If a segment between x,y∈E stays in E, integrate DJ along it. Otherwise take the first exit from x and the last entry before y. The two endpoint-current norms are at most L times those two endpoint subsegment lengths, because the current tends to zero at the exit/entry boundary points. The sum of those lengths is at most |x−y|. If one endpoint is outside E, only the interior endpoint estimate is needed; if both are outside, both values vanish. This establishes |J_ext(x)−J_ext(y)|≤L|x−y| for all x,y. Infinitely many intervening exits make no difference. Its support lies in compact closure(E).

11. **Lemma 2: weak divergence.** Lipschitz weak derivatives equal classical derivatives almost everywhere. A scalar Lipschitz function has derivative zero almost everywhere on its zero set: at a differentiability point of that set with Lebesgue density one, a nonzero derivative would give a cone of positive relative volume on which the function is nonzero, contradicting density one. Apply this to each component of J_ext. On E use its classical zero divergence; on the complement all components vanish and all derivatives are zero almost everywhere. Thus the L∞ weak divergence is zero globally, including any boundary points outside a null set. No surface term or regular-boundary integration by parts is being assumed.

12. **Lemma 2: complete flow and invariant sets.** Bounded global Lipschitz regularity gives a unique global flow with inverse Φ_{−t}. Every point of ∂E, every exterior point, and every nodal point inside E is stationary. By invertibility, another trajectory cannot reach such a point at a finite positive or negative time. A continuous trajectory leaving E would have to hit its boundary. Hence E and E minus {U=0} are invariant in both time directions.

13. **Lemma 2: measure preservation.** Mollifying the global current produces smooth compactly supported divergence-free fields with uniformly bounded Lipschitz constants, converging uniformly to J_ext. Their Jacobian determinants are exactly one. Grönwall bounds imply uniform convergence of their flows for bounded time intervals. For any compactly supported continuous test function, the pullbacks are supported in a common compact set because speeds are uniformly bounded; dominated convergence transfers the change-of-variables identity to Φ_t. Thus Φ_t preserves Lebesgue measure. A sufficiently large ball has a collar on which the current vanishes, so it is invariant and has finite measure; the restricted flow on E preserves E's finite measure as well.

14. **Lemma 2: recurrence and positive measure.** The time-one map is invertible and measure preserving on that ball. Poincaré recurrence, proved by disjoint iterates below, gives a full-measure set of points recurrent to each member of a countable basis. The set {J≠0}∩E is nonempty by Lemma 1 and is open by continuity. It therefore has positive volume; almost every point of it is recurrent. This is recurrence of the same current, not of an auxiliary flow.

15. **Lemma 2: unbounded lifted phase.** Pick recurrent x with J(x)≠0. Choose a ball V centered at x with compact closure inside E and with U,J nowhere zero. Then a=|J|²/|U|² has a positive minimum a0 on closure(V). Let V' have half its radius. If M=||J_ext||∞, then M>0, and every visit to V' is followed by a residence time at least τ=radius(V)/(2M) in V. Recurrence supplies infinitely many such visits; choose visits with disjoint residence intervals. Along the orbit, the phase lift satisfies θ'(t)=a(Φ_t(x))≥0. The accumulated phase is at least a0τ per chosen interval and consequently diverges to +∞. Possible long excursions with small phase speed do not affect the conclusion.

16. **Lemma 2: nonzero actual integer period.** Choose recurrent return times t_j→∞ with Φ_{t_j}(x)→x. Since the accumulated phase is monotone and tends to infinity, these same return times have phase accumulation tending to infinity. Close each orbit arc by the straight segment from Φ_{t_j}(x) to x inside convex V. A local smooth phase θ_V exists on V, so the closing integral is θ_V(x)−θ_V(Φ_{t_j}(x))→0. The total closed integral is an integer multiple of 2π and tends to +∞, hence is a nonzero positive multiple for all sufficiently large j. The finite-time orbit arc is smooth inside E minus {U=0}; the closing segment is smooth. Thus the required curve is piecewise smooth and zero-free. Simplicity of the curve is neither stated nor needed.

17. **Conclusion.** The compact current, finite-volume recurrence, and nonzero period all follow on the full indicated class. A globally defined real phase on E minus {U=0} would make all such periods zero, so it is impossible. A globally defined complex U is entirely compatible with the nonzero period. Neither an equal-data obstacle pair nor an impossibility of discrepancy regions is produced by this argument.

## Independent foundations

### Helmholtz analyticity and unique continuation

For a real or complex Helmholtz solution w(x), the lift H(x,s)=exp(ks)w(x) satisfies Δ_{x,s}H=0. Locally it is harmonic in four real variables. On a ball, the Poisson representation expresses a harmonic function through its boundary values and a kernel real analytic in the interior variable; on every smaller concentric ball the power series converges uniformly, so the integral is real analytic. Hence w is real analytic. The set where w has the zero germ propagates through overlapping balls along paths in any connected open domain. This proves the required open-set unique continuation, with no topology condition beyond connectedness and no theorem about nodal-set topology.

### Outgoing expansion, Rellich, and exterior uniqueness

Outside a ball containing all obstacles, project an outgoing solution w(rω) onto a fixed spherical harmonic Y_lm. The radial coefficient solves
r²v''+2rv'+(k²r²−l(l+1))v=0.
Its basis is h_l^(1)(kr), h_l^(2)(kr). The outgoing radiation condition eliminates h_l^(2), so v=c_lm h_l^(1)(kr). The asymptotic r exp(−ikr)h_l^(1)(kr)→(−i)^(l+1)/k shows that the corresponding full complex far-field coefficient equals c_lm(−i)^(l+1)/k. Zero full far field therefore forces every c_lm=0. Completeness of the spherical harmonics gives w=0 outside the ball, followed by the analyticity argument above on the connected exterior. Only one fixed harmonic is projected at a time, so no unproved exchange of an infinite asymptotic expansion is required.

For completeness, the homogeneous outgoing exterior Dirichlet problem is unique at every real k>0. Green's identity on the exterior truncated by a radius-R sphere gives Im integral_{S_R} conj(w)∂_r w=0, because w=0 on the obstacle boundary and the volume integral of |∇w|²−k²|w|² is real. The outgoing far-field expansion and its radial derivative give the limit k integral_{S²}|w∞|². Thus w∞=0, and the preceding argument makes w vanish in the connected exterior. This proof uses no interior Dirichlet spectral inverse. General exterior existence is unnecessary for Claim 1 because the physical fields are already assumed, and unnecessary for the candidate in Claim 2 when the parent validates its explicit exterior construction.

### Original-boundary regularity

The primary-source boundary H² proof and its preceding difference-quotient calculation were read from John K. Hunter, *Notes on Partial Differential Equations*, Chapter 4, §§4.11–4.12, Theorems 4.27 and 4.30, using the author's official UC Davis PDF. The higher-order statement is Theorem 4.31. The relevant class is uniformly elliptic second-order equations, smooth coefficients, a smooth one-sided boundary, weak H¹ solutions, and homogeneous Dirichlet trace. Helmholtz is handled by moving k²u to the right-hand side; no resolvent invertibility is used. Source: https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf.

For explicit reconstruction beyond the higher-order statement: flatten a smooth original boundary to a half-ball. Its transformed coefficient matrix is a positive scalar Jacobian times a product of an invertible chart derivative with its transpose, hence uniformly positive definite on a smaller compact patch. For a tangential difference quotient δ_h and cutoff η, test the weak equation with −δ_{−h}(η²δ_h v). Discrete integration by parts and the product rule isolate the coercive term integral η² a(x+h)∇δ_hv·∇δ_hv. Each remaining coefficient/cutoff term is bounded by C||v||_{H¹}||η∇δ_hv||₂+C||v||_{H¹}², and the forcing term by C||F||₂(||η∇δ_hv||₂+||v||_{H¹}). Young's inequality absorbs the gradient factor. Uniform bounds in h give all second derivatives with a tangential derivative. The expanded equation then solves for the missing normal-normal derivative, since a_nn is bounded below. Thus v is locally H² up to the flattened boundary.

For induction, assume v∈H^{m+1}. Every m-th pure tangential derivative has zero Dirichlet trace and satisfies the same principal equation, with RHS in L²: derivative commutators have at most m+1 derivatives of v, and F is H^m. The H² step gives the derivatives of total order m+2 with at most two normal derivatives. Differentiate the original equation and solve for a_nn times each remaining derivative in increasing order of its number of normal derivatives. Other principal terms have fewer normal derivatives at the same total order; coefficient commutators have lower total order. This yields all order m+2 derivatives. For Helmholtz, F is a smooth factor times v, so the induction continues. H⁴ in dimension three embeds into C² with locally bounded derivatives. Compactness of the bounded part of the original smooth boundary supplies finitely many such patches. This establishes precisely the C² bounds needed in Lemmas 1–2.

The attempted direct PDF download failed twice for transport/TLS reasons, while the browser's primary-PDF text retrieval succeeded. Actual failures are retained; they are not classified as mathematical failures. Public-search matches concerning fractional Laplacians or bulk-surface systems were not imported.

### Complete Lipschitz flow

On C([0,T],R³), the integral operator x(t)=x0+integral_0^t J_ext(x(s))ds is a contraction for LT<1. Iteration gives a unique local solution. Bounded speed prevents finite-time escape, so these intervals concatenate for all positive and negative times. Uniqueness gives the group law and inverse Φ_{−t}. For mollifications J_ε, the difference of two flows obeys
sup_x|Φ_t^ε(x)−Φ_t(x)|≤|t| exp(L|t|)||J_ε−J_ext||∞.
The smooth-flow variational equation gives det DΦ_t^ε=exp(integral_0^t div J_ε)=1. The test-function limit in sequential check 13 proves volume preservation for the original Lipschitz flow.

### Poincaré recurrence

Let T be an invertible measure-preserving map of a finite-measure space and A measurable. Let N_A={x∈A:T^n x∉A for every n≥1}. The sets T^n N_A, n≥0, are pairwise disjoint: an overlap would exhibit a future return to A from N_A. They all have the same measure, so finiteness forces μ(N_A)=0. Points of A with only finitely many returns enter N_A at their last return; they belong to a countable union of T^{−n}N_A and hence form a null set. Apply this to the intersections of the invariant ball with a countable Euclidean basis. Outside the union of these exceptional null sets, every basis neighborhood of x is visited infinitely often. Selecting a return after time j within distance 1/j produces the exact recurrence needed in the phase-period construction.

## Findings, scope, and reproduction

No mathematical error or missing inference was found in the audited Claim 1 proof. The first open arrow for the original unresolved problem remains exclusion or exact realization of a nonempty bounded discrepancy region whose entire complex Dirichlet trace is zero; Claim 1 only supplies necessary conditions.

This lane performs no finite numerical computation and makes no Claim 2 arithmetic verdict. To reproduce the audit, compare source_packet.md with the parent's frozen prompt.md, read the sequential checks in order, and verify the elementary constructions above. Reference search/raw primary text records and genuine retrieval failures are retained locally. The helper manifest includes only finalized helper artifacts and excludes itself and all live runtime-owned logs or mutable native-memory files; it is noncyclic.
