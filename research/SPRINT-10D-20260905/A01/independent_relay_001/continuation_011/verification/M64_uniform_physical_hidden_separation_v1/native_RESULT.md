# Verification result

Terminal verdict: **PROVED** — scoped to the submitted uniform physical separation theorem.

Run: `20260909T033352Z_6c9289add177`.

RH_MODE = AUDIT_RH. History visibility: the supplied statement and complete markdown proof, verifier instructions, and public primary literature. Configured mathematical model: gpt-6-astra / ultra. No prior verifier verdict is a premise.

## Theorem and hypotheses

For the given pair of bounded open smooth one-sided sound-soft obstacles in R^3 with connected individual exteriors, fixed k>0, real unit direction d, coefficient-one incident exp(ik d dot x), physical outgoing scattered fields, complete zero Dirichlet traces, and equal full complex far fields, let G_infinity be the unbounded common-exterior component. If H_all is the nonempty union of the other common-exterior components, then dist(H_all,G_infinity)>=eta_0 for some pair-dependent eta_0>0.

## Decision and dependency boundary

The full submitted chain passes. The final JSON has verdict `correct`, no critical errors, no gaps, and empty repair hints. The initial provisional entry for Physical corollary 2.2 is discharged by the subsequent full retained-proof check and final fresh-boundary check; no prerequisite remains pending.

The essential physical dependencies are equality on G_infinity by Rellich and interior continuation; nonzero physical total fields; smooth regularity at each original boundary; and finite boundary order from the explicitly instantiated boundary-frequency result. Equal jets, formal-series division, and the accessible flat-graph contradiction then exclude visible opposite normals. Local connectedness and compactness give the uniform collar.

The KZ theorem-search query was attempted first and returned unrelated items. Built-in web search located the primary paper. Its Euclidean weight in (3.14) agrees exactly with the submitted weight; its differently named intrinsic density is not substituted. The flat boundary sign is zero and bounded coefficient derivatives give theta(r)=C_0 r. Equations (3.12) and (3.31) supply the frequency and height statements. See [Kenig–Zhao, arXiv:2102.07281v1](https://arxiv.org/pdf/2102.07281v1), printed pp.10–18.

The second reference was matched by theorem search and checked in [Fernandez-Bertolin–Grochenig–Jaming, arXiv:1711.05520v2](https://arxiv.org/pdf/1711.05520v2), Theorem 4.1, printed pp.15–17. It is related literature only. The submission does not apply its full-neighborhood hypothesis to one-sided physical fields.

## Ordered deduction checks

### Setup and Claim

1. G denotes G_1 intersection G_2 by the final verification boundary.
2. Bounded obstacles imply the connected outside of a containing ball is common exterior, so the unbounded component is unique.
3. H_all is precisely the union of every other common-exterior component; no component count is imposed.
4. The requested constant is pair-dependent; no strengthening to uniqueness or hidden field equality occurs.

Critical errors: none. Gaps: none.

### Lemma 2.1 — local fact (2.1)

1. A component of an open Euclidean set is relatively closed in that set and is open; therefore a in boundary(G_infinity) cannot lie in G.
2. Such a lies in closure(G) and hence in neither obstacle interior; not lying in G forces at least one original boundary through a.
3. With one boundary present, the other exterior includes a neighborhood; smooth one-sided flattening yields a connected common-exterior half-box.
4. With transverse boundaries, their defining functions have independent differentials; the submersion coordinate chart yields a connected positive quadrant times an interval.
5. With tangent boundaries, their unit normals are parallel, hence agree after exclusion of the opposite case. Smooth graphs with both exteriors above give t>max(f_1,f_2). A common interior horizontal level above both graphs gives path connectedness.
6. Each local connected common-exterior region meets G_infinity because a is in its boundary. A connected subset of G meeting that component lies entirely in it.

Critical errors: none. Gaps: none.

### Lemma 2.1 — compactness and uniform distance

1. Outside a ball containing both closures every point belongs to the same unbounded component; its boundary is thus bounded and closed, hence compact.
2. Finitely many good open neighborhoods cover this compact boundary. A compact set contained in an open set has a positive metric collar contained in that open set.
3. Equation (2.1) implies H_all avoids every good neighborhood, so every hidden point has distance at least eta_0 from boundary(G_infinity).
4. For x outside an open set O, dist(x,O)=dist(x,boundary O), by approximation and first entry of a segment; apply with O=G_infinity.
5. Taking the infimum over H_all retains the same positive eta_0, with no finite-component assumption.

Critical errors: none. Gaps: none.

### Physical corollary 2.2

At this textual location the dependency was provisional; it is discharged by the later retained Lemma 5 and final fresh-boundary check.

1. The sole mathematical input beyond Lemma 2.1 is retained Lemma 5 opposite-normal exclusion under the original physical hypotheses.
2. The complete dependency is present as user-supplied text and will be checked in order. No prior verdict or provenance assertion supplies a premise.
3. Statements about source byte binding concern provenance, not a needed mathematical implication; verification concerns the complete pasted proof.

Critical errors: none. Gaps: none.

### Retained dependency — dependencies and notation

1. The difference u_1^s-u_2^s solves Helmholtz outside a containing ball, is outgoing, and has zero full complex far field. Rellich gives zero there.
2. The common incident cancels exactly, so interior unique continuation on the connected open G_infinity gives U_1=U_2 on that component only.
3. Smooth boundary Dirichlet regularity is applied to each original smooth one-sided boundary, never to boundary(G_infinity).
4. The lift exp(ks)U is harmonic because its s derivative of order two adds k^2 U. Harmonic analyticity gives interior analyticity and continuation.
5. The physical field cannot be identically zero because |p|=1 for real unit d and u_i^s=O(r^-1). Connected G_i then ensures local nontriviality at any boundary neighborhood.
6. Visibility is exactly membership of both original boundaries and boundary(G_infinity); no hidden component is identified with it.

Critical errors: none. Gaps: none.

### Retained Lemma 1 — external boundary-frequency specialization

1. Source assumptions (3.1)–(3.3) require symmetric ellipticity, A(0)=I, nonnegative A(X)X dot n on the boundary, and |A-I|<=theta(r), |grad A|<=theta(r)/r with Dini theta.
2. Smooth bounded first derivatives and A(0)=I give theta(r)=C_0 r in a small half-ball; its Dini integral is finite.
3. On t=0, X_n=0 and A_nj=0 for j<n. With the outward half-space normal -e_n, A(X)X dot n equals zero, so the required sign holds.
4. Submission mu is source tilde-eta from the Euclidean formula (3.14), not the differently named intrinsic metric density mu in (3.7). Thus submitted D,H,N are exactly the source Euclidean quantities.
5. Equation (3.12) becomes monotonicity of exp(Cr)N. Equations (3.16)–(3.17), combined as (3.31), give the claimed H logarithmic derivative with bounded O(theta(r)/r) error.
6. This use is local: all identities use a sufficiently small half-ball. The source's ambient coefficient formulation adds no obstacle hypothesis; smooth local positive coefficients can be extended away from that half-ball.
7. For the lifted solution, H(r)=0 would give zero spherical and flat trace. The energy identity gives zero in the half-ball, and harmonic continuation of the original lift rules that out.
8. N(r)>=0 and monotonicity give a finite upper bound M_0 for smaller r. Integrating the upper bound for H'/H from r to r_0 gives H(r)>=c r^(n-1+2M_0).
9. An infinitely flat smooth w instead gives H(r)<=C_L r^(2L+n-1) for every L, a contradiction for large L.

Critical errors: none. Gaps: none.

### Retained Lemma 1 — harmonic lift, finite Taylor term, and Cauchy recurrence

1. Choose a real component of nonzero V that is not identically zero. Real coefficients make it solve the same Helmholtz equation.
2. If V is infinitely flat at a, W(x,s)=exp(ks)v(x) is harmonic and infinitely flat at (a,0), smooth up to the product boundary and zero on its open patch.
3. Boundary normal coordinates in R^4 with orthonormal differential give A=|det DF| DF^-1 DF^-T, A(0)=I, symmetric uniform positivity, smooth bounded derivatives, and zero tangent-normal metric entries.
4. The validated frequency input therefore rules out infinite flatness and gives a first nonzero finite Taylor degree N for V.
5. The lowest homogeneous part of Helmholtz is Delta P_N=0; for N=1 this is automatic. The leading restriction of the boundary identity makes P_N vanish on its tangent plane.
6. In orthonormal physical coordinates, if both P_N(y,0) and partial_t P_N(y,0) vanished, the polynomial recurrence (j+2)(j+1)p_(j+2)=-Delta_y p_j would force every coefficient zero. Thus Q is nonzero.
7. The lift and coordinate changes are local proof devices; they never replace or renormalize the given incident wave.

Critical errors: none. Gaps: none.

### Retained Lemma 2 — equality of every boundary jet

1. A visible point has a sequence from G_infinity approaching it.
2. Since the two fields coincide on an open set, every fixed Euclidean derivative coincides there.
3. Each derivative has a continuous limit up to the respective smooth boundary; those limits therefore agree.
4. Any smooth extension has those same one-sided jets. Lemma 1 gives finite nonzero common order.
5. Restricting the leading homogeneous term to each boundary parametrization produces both tangent-plane zeros.

Critical errors: none. Gaps: none.

### Retained Lemma 3 — finite-order tangential separation

1. Normal coordinates flatten the first boundary to t=0 and write the tangent second one as h with h(0)=0 and grad h(0)=0.
2. Hadamard division of a smooth extension with V_1(y,0)=0 gives V_1=t a exactly.
3. Equality of Taylor jets and the exact second boundary identity yield h times the formal composition a(y,h(y)) equal to zero.
4. Composition is legitimate because h(0)=0; if h's formal series were nonzero, the integral domain C[[y_1,y_2]] permits cancellation.
5. The leading term of a is P_N/t of degree N-1. Substituting a series h of order at least two cannot produce a lower-degree term from a t-containing monomial or any higher-degree part.
6. The remaining degree N-1 term is partial_t P_N(y,0), nonzero by Lemma 1. This contradicts cancellation.
7. Hence h is flat. No convergence of a Taylor series is claimed.

Critical errors: none. Gaps: none.

### Retained Lemma 4 — flat accessible graph and infinite Cauchy jets

1. For y in open E with h>0, divide the exact identity V_1(y,h(y))=0 by h to obtain a(y,h(y))=0.
2. Every tangential derivative of this identity is zero on E. In its chain rule the unique term with no derivative of h is partial_y^beta a(y,h(y)).
3. All other terms have a derivative of h as a factor. As y tends to 0 through E, these factors tend to zero and derivatives of smooth a stay bounded.
4. Thus partial_y^beta a(0,0)=0 for every beta, including beta=0. No quantitative thickness or single connected component of E is needed.
5. Both value and first normal derivative Cauchy data now have zero tangential jets. In normal coordinates solve the elliptic equation for partial_t^2 V using its nonzero coefficient.
6. Apply arbitrary tangential derivatives and then induct on the number of normal derivatives; differentiated coefficient terms multiply only derivatives already known zero.
7. All mixed derivatives vanish, contradicting Lemma 1.

Critical errors: none. Gaps: none.

### Retained Lemma 5 — complete visible tangency classification

1. Lemma 3 first gives flat h for either normal orientation.
2. For agreeing normals, after shrinking the graph cylinder the region above max(0,h) is connected by a common horizontal level and intersects G_infinity by visibility, so it is contained in G_infinity.
3. For h>0 the upper graph is reached from this visible region and lies in the first exterior; continuity transfers equality and the second Dirichlet trace to V_1(y,h(y))=0.
4. If positive h accumulates at zero, E={h>0} satisfies Lemma 4.
5. For negative h accumulating at zero, interchange obstacles. Points of the old first boundary lie strictly in the second exterior. They are represented by positive graph height over the second boundary; flatness follows by smooth coordinate invariance, or by applying Lemma 3 to the swapped pair.
6. If h is not locally zero, either its positive or negative set accumulates at zero. Both are impossible, so local coincidence holds with agreeing normals.
7. For opposite normals the entire local common exterior is 0<t<h(y). Visibility supplies points of G_infinity there tending to zero.
8. Projecting the open intersection with G_infinity gives an open E accumulating at zero. Shrink so graph heights are interior to the cylinder.
9. For each projected y the whole vertical gap interval is a connected subset of G meeting G_infinity, so it lies wholly in G_infinity. Taking the upper limit gives the second accessible zero graph.
10. Lemma 4 excludes that E. Locally coincident opposite graphs have no local common exterior and also contradict visibility.
11. No equality or accessibility is asserted on an unrelated hidden component.

Critical errors: none. Gaps: none.

### Retained Lemma 6 — harmonic polynomial angle restriction

1. Reflection preserves harmonicity. If P vanishes on the reflection plane, P+P composed with R has zero value there and zero normal derivative because reflection reverses that derivative.
2. The polynomial Cauchy recurrence forces P composed with R=-P.
3. Composing the two reflections yields a rotation through twice the plane angle, under which P is invariant.
4. A degree-N polynomial has azimuthal Fourier frequencies only from -N to N about the intersection axis.
5. Reflection oddness makes the azimuthal average (frequency zero) vanish. Since P is nonzero some frequency m!=0 remains.
6. Rotation invariance forces exp(2im theta)=1. Therefore theta/pi is rational and its reduced denominator is at most |m|<=N.
7. For the angle between oriented normals one may obtain the supplementary plane angle; supplementation preserves rationality and its reduced denominator. Complex coefficients do not change the reflection or frequency argument.
8. The external FBGJ paper is identified only as related literature; its full-neighborhood premise is explicitly not imported for a physical boundary field.

Critical errors: none. Gaps: none.

### Retained Lemma 7 — propagation along a boundary component

1. M is a connected component of the compact smooth boundary of D_1, hence connected and compact.
2. The set S defined by membership in boundary(D_2), membership in boundary(G_infinity), and agreeing normals is closed in M by closedness and normal continuity.
3. It is nonempty by Lemma 5 applied to the initial visible tangency.
4. Every point of S is a tangency, so Lemma 5 gives a locally coincident patch with equal orientation. Its connected shared exterior meets G_infinity and is contained in it.
5. Every nearby point of the common patch is then in boundary(G_infinity), so S is open in M.
6. Connectedness implies S=M. Local coincidence makes M open in boundary(D_2), while compactness makes it closed.
7. As a connected nonempty clopen subset, M is exactly a connected component of boundary(D_2). Every point remains visible with the same orientation.

Critical errors: none. Gaps: none.

### Retained countertest — rational-angle Helmholtz fields

1. The defining F_m series converges for every complex t by the factorial ratio and has real coefficients.
2. H_m=Im(x+iy)^m is a real homogeneous harmonic polynomial of degree m. Its Euler identity gives Delta_xy(H_m F(rho^2))=4 H_m[t F''+(m+1)F'].
3. Writing c_q=(-kappa^2/4)^q/[q!(m+q)!], one has (q+1)(q+m+1)c_(q+1)=-(kappa^2/4)c_q. This proves the stated transverse equation exactly.
4. The z factor contributes -eta^2 W_m, and eta^2+kappa^2=k^2, so the full Helmholtz equation holds.
5. The factors sin(m phi) give the displayed zero planes. F_m(0)=1/m! and the z exponential is nonzero, so the vanishing order at any axis point is m.
6. When q and m are coprime the rational angle has denominator m; the nondegenerate transverse examples use m>=2.
7. On an open zero-free region the transverse factor is real with constant sign locally and eta>0, so the z phase is nonconstant.
8. This is expressly an auxiliary entire Helmholtz example, not an asserted physical equal-data scattering pair.

Critical errors: none. Gaps: none.

### Retained countertest — strictly separated spherical zero surfaces

1. On each stated interval tan t-t rises continuously from a negative finite left limit to positive infinity; derivative tan^2 t is positive in its interior. Hence alpha and beta exist uniquely and alpha<beta.
2. The apparent singularity of j_1(t) at zero is removable; j_1(kr)/r=k/3-k^3 r^2/30+... is a convergent series in r^2.
3. Multiplication by x_1+i x_2 therefore gives an entire real-analytic field.
4. For f(r)=j_1(kr)/r, Delta(f(r)(x_1+i x_2))=(f''+4f'/r)(x_1+i x_2). The elementary j_1 radial identity gives f''+4f'/r+k^2 f=0.
5. tan alpha=alpha and tan beta=beta imply j_1(alpha)=j_1(beta)=0, since cosine is nonzero in those intervals.
6. The two distinct concentric spheres are complete zero surfaces and bound smooth balls with connected exteriors.
7. Every nonempty open set contains a point off the axis and the discrete nodal spheres, where varying the azimuth changes the phase.
8. As r grows, f=O(r^-2), W=O(r^-1), and its Sommerfeld expression is O(r^-1). For -p on x=-rd, partial_r(-p)-ik(-p)=2ik exp(-ikr), which does not decay.
9. Thus W-p is not outgoing and the example makes no physical counterpair claim.

Critical errors: none. Gaps: none.

### Retained scope section — failed strengthening and open original problem

1. The concentric-sphere example refutes the claimed global uniqueness inference in the auxiliary common-zero Helmholtz class only.
2. Intersecting equal-radius spheres whose centers have distance sqrt(2) times the radius provide the stated purely geometric example of constant rational normal angle pi/2.
3. The remaining original uniqueness arrow is explicitly left open; no claim to exclude physically distinct separated boundary components is made.
4. Author provenance, historical verdict language, and source-binding assertions are not used as mathematical premises. No numerical or formal certificate is claimed.

Critical errors: none. Gaps: none.

### Retained Theorem — visible-contact restrictions

1. Physical equality on G_infinity and local nontriviality/regularity meet all inputs of Lemmas 1–2 at every stated visible point.
2. Lemmas 5 and 7 give coincident, equally oriented, everywhere-visible components at tangent contacts.
3. At transverse contacts the common finite nonzero harmonic polynomial from Lemma 2 vanishes on both tangent planes; Lemma 6 gives the rational normal angle and denominator bound.
4. The angle arccos(nu_1 dot nu_2) is continuous along any connected subset of the visible transverse intersection.
5. A connected subset of the rational multiples of pi is a singleton; hence the angle is constant on each such connected subset.
6. The theorem states only necessary visible-contact restrictions, with neither obstacle uniqueness nor existence of a distinct physical pair concluded.

Critical errors: none. Gaps: none.

### Fresh complete verification boundary — discharge of Physical corollary 2.2 and main Claim

1. All carrying claims in the appended retained proof, including the boundary-frequency input, have been checked.
2. Retained Lemma 5 establishes precisely the opposite-normal exclusion required by geometric Lemma 2.1 under the frozen physical hypotheses.
3. Lemma 2.1 therefore gives eta_0>0 with dist(H_all,G_infinity)>=eta_0 whenever H_all is nonempty.
4. The single collar excludes every hidden point simultaneously, without enumeration or any finite-component premise.
5. A collar and positive separation are equivalent here because hidden points are outside the open G_infinity and their distance to it equals distance to its boundary.
6. No visible premise is transferred to a hidden contact. No hidden-field equality, family-uniform constant, finite count, gluing, or original obstacle uniqueness is derived.
7. No first unproved or false implication remains in the submitted scoped theorem and full carrying proof.

Critical errors: none. Gaps: none.

## Independent reconstruction

An independently running verifier read retained Lemmas 2–5 in order and reconstructed the jet limits, formal cancellation, chain-rule limits on E, sign reversal on exchanging obstacles, and vertical-fibre accessibility. Its bounded audit is in `independent_contact_audit.md`. The root independently checked those steps and the remaining proof. Agreement between agents is not a mathematical premise.

## First unproved or false line

None in the submitted scoped theorem or its complete carrying proof. There is no first open arrow for this verification task.

The original obstacle-uniqueness problem remains unresolved and was not the theorem submitted for acceptance. Its separate open arrow is not a gap in the proved separation statement.

## Scope limitations

The bound is allowed to depend on the pair. No finite number of hidden components, hidden-field equality, hidden-contact classification, family-uniform bound, gluing theorem, or original obstacle uniqueness is asserted. The auxiliary entire Helmholtz examples are not physical scattering counterpairs. There is no formal proof, numerical certificate, or computational theorem claim.

This is a proof-text audit of the complete input preserved in `prompt.md`. Statements about other archive paths or past author activity are not used as mathematical evidence. No canonical state or claim ledger has been modified or promoted.

## Reproducibility

1. Read the full input in `prompt.md` in its written order, including the retained dependency inside its text block.
2. Recheck the ordered deductions above and the complete records in `audit_records.json`; memory channels remain under `memory/20260909T033352Z_6c9289add177/` at the verification workspace root.
3. Inspect the raw theorem-search responses in `references/arxiv_search_raw.json`. Read the cited primary PDFs and their extracted text in `references/`, using the equation and printed-page anchors given above.
4. Reproduce the local source extraction with the existing command `D:/texlive/2023/bin/windows/pdftotext.exe -layout <pdf> <txt>`. No runtime installation is required or was performed.
5. Recheck the formal-series coefficient recurrence and spherical radial identity symbolically as displayed in the submitted proof; no floating-point calculation enters acceptance.
6. The final `verification.json` was validated with `validate_verification_output` and written by `write_verification_output`. Check `CHECKSUMS.sha256` against the enumerated stable files. The automatically changing runtime transcript `log.md` and the checksum file itself are excluded from that manifest.
