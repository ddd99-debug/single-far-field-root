# Verification result: 20260908T165651Z_957a2d0c7a61

Terminal verdict: PROVED, scoped only to the supplied finite-envelope theorem.

Verification JSON verdict: correct. Critical errors: 0. Gaps: 0.

RH_MODE=AUDIT_RH. This is an independent informal proof audit, not a Lean build or a canonical project promotion. The mathematical model policy is gpt-6-astra with ultra reasoning; both independent helper roles used that explicit pair. Allowed history was the supplied statement/proof, verifier contract, required skills and current-run artifacts. No earlier author or audit verdict was used.

## Theorem statement

# Finite common exteriors and a finite generating outer envelope

Fix k>0 and d in S^2. An admissible obstacle is a bounded open subset D of R^3 with compact one-sided C-infinity boundary and connected exterior G_D=R^3\overline D; neither D nor its boundary must be connected. Its total field is U_D(x)=exp(ik x dot d)+u_D^s(x), solves (Delta+k^2)U_D=0 in G_D, vanishes on the entire boundary, and has outgoing scattered field. Use the same far-field normalization for all obstacles. Fix one such D_0 and let F be the family of all admissible obstacles with the same full complex far field as D_0 for this fixed coefficient-one incident plane wave.

There exist R>0 and L>R, depending on D_0 and its physical field, such that every H in F has closure contained in B_R. Put

M = #{(n_1,n_2,n_3) in {1,2,...}^3 : pi^2(n_1^2+n_2^2+n_3^2)/(4L^2) <= k^2}.

Then the following conclusions hold without any further restrictions on the obstacles.

(A) For every fixed D in F, there are at most 2^M different unbounded connected components E(D,H) of G_D intersect G_H as H runs through F. Equivalently, there are at most 2^M different filled unions R^3\overline{E(D,H)}. This includes crossing pairs and pairs having bounded common-exterior components.

(B) For every fixed D in F, at most 2^M members H of F contain D. Every subfamily of F totally ordered by inclusion has at most M+1 members.

(C) There are finitely many D_0,D_1,...,D_s in F, with s<=2^M, whose filled union K contains every member of F. More precisely, if E_* is the unbounded component of the intersection of their exteriors and K=R^3\overline E_*, then H subset K for every H in F. The set K is bounded and regular open, its exterior is E_*, and the common physical field on E_* has the same coefficient-one incident wave and outgoing far field and vanishes continuously on the entire boundary of K. No assertion that K has smooth or Lipschitz boundary is made, so K is not asserted to be an original admissible obstacle.

These statements do not assert finiteness or uniqueness of the unrestricted family F and do not construct a distinct physical same-data pair.

## Hypotheses and dependencies

The exact hypotheses are the statement above. Standard smooth exterior Dirichlet regularity, interior analyticity, radiation asymptotics, spherical harmonics, Sobolev truncation/density, and cube Fourier Parseval are used with their stated hypotheses. Lemma 1 proves the particular far-field matching implication directly. Lemma 2 supplies the nodal-domain spectral estimate directly.

The dependency chain is: physical assumptions to Lemma 1; smooth zero trace and cube Parseval to Lemma 2; Lemmas 1-2 and relative regular openness to Lemma 3; Lemmas 1 and 3 and finite-union topology to Lemma 4; these yield conclusions (A)-(C). See DEPENDENCY_GRAPH.mmd.

## Sequential proof checks

### Definitions and dependency boundary

1. One-sided smooth charts exclude boundary cracks and give D=int(closure D). Their exterior halves likewise give G_D=int(closure G_D). Compactness permits finite boundary covers; disconnected obstacle/boundary components do not invalidate these local facts.
2. Smooth homogeneous Dirichlet exterior Helmholtz fields are smooth up to each smooth boundary chart and analytic in the open exterior. The outgoing scattered field has uniform O(1/r) decay with the displayed three-dimensional far-field expansion.
3. All fields share the exact coefficient-one incident plane wave, so their total-field differences equal scattered-field differences. No Herglotz replacement, finite angular truncation, spectral simplicity, or geometric compactness is introduced.
4. The KSS paper is explicitly diagnostic and has no outgoing dependency edge into the proof; its factual description is reserved for the external-reference phase.

Critical errors: none. Gaps: none.

### Lemma 1: exterior matching and a common containing ball

1. The difference solves homogeneous Helmholtz and the outgoing condition outside a ball containing both compact obstacles, with zero far-field coefficient.
2. Smoothness permits spherical-harmonic projection and yields the stated radial ODE. For real k>0 its incoming and outgoing Hankel solutions span the solution space; the radiation condition kills the incoming coefficient.
3. For each fixed spherical harmonic, the uniform zero-far-field expansion and h_l^(1)(kr)=(-i)^(l+1)e^(ikr)/(kr)+O(r^-2) imply its outgoing coefficient c_lm is zero. No interchange of an infinite asymptotic series is needed.
4. Completeness gives zero on every sufficiently large sphere. Analytic continuation propagates equality only through the connected unbounded common-exterior component.
5. Uniform O(1/r) decay allows a fixed a containing closure(D_0) and |u_D0^s|<1/2 for |x|>=a; |p|=1 implies |U_D0|>1/2 there.
6. For a nonempty competitor compactness gives a maximal-radius point q. If its radius rho>=a>0, q is on the obstacle boundary; an interior maximizer could be displaced outward.
7. For every t>1, |tq|>rho and >a, so the ray stays outside both closed obstacles and joins infinity. Equality along that ray tends to the zero exterior trace at q, contradicting the nonzero continuous U_D0(q).
8. Consequently every closure(H) is contained in B_a; choosing any fixed R>a supplies the uniform margin. The region |x|>=R lies in every unbounded common exterior. Empty obstacles are handled separately without taking a maximum of an empty set.

Critical errors: none. Gaps: none.

### Lemma 2: a fixed-cube bound for localized nodal domains

1. Continuity and connectedness make v have a fixed strict sign on a nodal domain O. A sign reversal leaves the energy statement unchanged.
2. Near the smooth one-sided obstacle boundary, vanishing trace factors v as a smooth defining coordinate times a smooth exterior factor; zero extension is continuous and locally Lipschitz. Compactness gives bounded v and gradient on the required bounded exterior portion.
3. Every boundary point of O in G_D has v=0 by openness of {v!=0} and connectedness of a small ball. At obstacle-boundary points the trace is zero; no point interior to D can be in closure O.
4. Since O is contained in B_R and L>R, closure O is compact in Q. For epsilon>0, the closure of {x in O:v(x)>epsilon} is compact and avoids boundary O because the extended value is zero there.
5. The truncated function (v-epsilon)_+ on O, extended by zero, is Lipschitz, locally zero near each boundary point of O, and compactly supported in O. Mollification with sufficiently small radius establishes membership in H_0^1(O), and zero extension gives H_0^1(Q).
6. The weak gradient is 1_{O intersect {v>epsilon}} grad v. Dominated convergence applies since O has finite volume and grad v is bounded; it gives the H1 limits w_O and gradient 1_O grad v, both in H_0^1(O) and, after extension, H_0^1(Q).
7. Testing the weak equation against the compactly supported H1 truncation gives the displayed energy identity before passage to the limit. Dominated convergence yields integral |grad w_O|^2=k^2 integral |w_O|^2. The negative-sign case follows by replacing v with -v.
8. Different nodal domains are disjoint open sets. Their indicator gradient formulas imply zero L2 and gradient cross terms; w_O is nonzero because v is continuous and nonzero somewhere in O.
9. The cube sine functions have normalization L^(-3/2) since each one-dimensional sine has squared norm L. Their eigenvalues are pi^2 |n|^2/(4L^2). Parseval and H_0^1 density yield both stated series identities.
10. The set of eigenvalues <=k^2 is finite. Any nonzero function orthogonal to those modes has strictly larger Rayleigh energy, since every remaining nonzero squared coefficient has a positive eigenvalue difference.
11. M+1 disjoint-domain functions would span an (M+1)-dimensional space with energy identically k^2 times squared norm. Linear algebra produces a nonzero vector orthogonal to the M low modes, contradicting the preceding strict inequality. Infinite collections also contain M+1 members; M=0 is covered.

Critical errors: none. Gaps: none.

### Lemma 3: nodal-domain encoding of the entire common exterior

1. At x=r d with kr an integer multiple of 2pi and r tending to infinity, Re U_D=1+O(1/r), proving v is not identically zero.
2. Analyticity and connectedness of G_D imply the real zero set has empty interior. Lemma 2 applies to this real solution and bounds the localized nodal-domain count N by the same M.
3. If q is in boundary E and in G_D, q cannot be in G_H: a connected common-exterior ball meeting E would put q inside E. Nor can q be in H, since an interior H ball misses E. Thus q is on boundary H.
4. Approaching such q from E, equality U_D=U_H and the exterior zero trace of U_H give U_D(q)=0 and hence v(q)=0. This uses no equality on bounded common-exterior components.
5. A path in a nodal domain from E to its complement would encounter boundary E inside G_D, where v=0. Open connected Euclidean sets are path connected, so each nodal domain is wholly included or wholly excluded.
6. Every excluded nodal domain avoids all points with |x|>=R, hence is contained in B_R and belongs to the finite list.
7. For a relative boundary point of E, a one-sided H graph box lies within G_D. Its connected exterior half meets E and lies in E, and each neighborhood of the point contains an open H piece disjoint from closure E. Consequently no relative boundary point is in the relative interior of relative closure E.
8. This proves E=int_{G_D}(closure_{G_D} E). Nothing is asserted across boundary D in this local argument.
9. The union of the selected nodal domains is exactly E intersect {v!=0}. Empty interior of the zero set makes this union dense in E, so its relative closure equals relative closure E. Taking relative interior gives the exact reconstruction formula.
10. Thus the excluded finite index set determines the whole unbounded component, including the disposition of bounded common-exterior pockets; it does not determine H. At most 2^N<=2^M such components occur.

Critical errors: none. Gaps: none.

### Lemma 4: filled finite unions and the finite generating property

1. The finite union C of closed obstacles is compact and lies in B_R. Its complement has exactly one unbounded component O because it contains the connected region outside B_R and any unbounded component must meet that region.
2. If q is on boundary O, then q is in C, since otherwise a connected ball in its open complement would put q in O. It is interior to no A_j because such an interior ball misses O.
3. Some j therefore has q in boundary A_j. Every neighborhood of q meets open A_j, and A_j is disjoint from closure O. Hence q is not in int(closure O). This proves global regular openness of O without any smoothness claim about its own boundary.
4. For open O, K=R^3\closure O=int(R^3\O). Regular openness of O gives R^3\closure K=O and K=int(closure K). Complement identities also give equality of boundaries.
5. O contains the exterior of the common ball, so K is bounded. Each open A_j disjoint from O is contained in int(R^3\O)=K.
6. O is connected, unbounded and contained in every pairwise common exterior, so it lies in each E(A_i,A_j). Lemma 1 therefore identifies the physical fields on O.
7. At any q on boundary O choose a fixed A_j whose boundary contains q. The common field on O is the restriction of U_Aj, whose smooth exterior trace tends to zero at q. This proves continuity of the zero boundary extension at q, including along sequences mixing O and boundary points. Outgoing behavior and the incident wave are retained by restriction near infinity.
8. For D_0 there are at most 2^M attained common-exterior values. Finite choice of one representative for each value plus D_0 supplies a finite list with s<=2^M; a duplicate D_0 can be omitted if necessary.
9. For every H choose a representative with identical E(D_0,H). The finite-list component E_* is connected and unbounded inside that representative's pairwise common exterior, hence lies in E(D_0,H) and misses H.
10. Since H is open and disjoint from E_*, it lies in int(R^3\E_*)=K. No equality on bounded pockets or exterior solvability theorem for nonsmooth K is required.

Critical errors: none. Gaps: none.

### Theorem: finite common exteriors and a finite generating outer envelope

1. Choose R solely from D_0 and its field, and fix for example L=R+1. Every reference D lies in that same ball, so the same finite M works uniformly.
2. Part (A) follows from Lemma 3. Lemma 4 for a two-member list supplies global regular openness of E, so E is recovered as the exterior of its filled union; the two counts are equivalent.
3. When D is contained in H, G_H is contained in G_D and is connected and unbounded. Thus the unbounded common component is exactly G_H.
4. For a one-sided smooth regular-open H, R^3\closure G_H=int(closure H)=H. Therefore distinct supersets H yield distinct E(D,H), proving the first count in (B).
5. For a finite strictly increasing chain use its least member H_0 as reference. The exteriors strictly decrease because regular-open obstacles are recovered from exteriors. Their excluded nodal index sets increase by inclusion.
6. If two excluded index sets were equal, reconstruction would give equal exteriors, contradicting strictness. Each step therefore adds an index from a set of size N<=M, so there are at most M strict steps and M+1 members.
7. An arbitrary totally ordered subfamily with more than M+1 members contains M+2 distinct members that can be sorted into a finite increasing chain. Thus no least element of an infinite family is assumed.
8. Part (C), including finite generation, boundary continuity, regular openness, retained incident field and far field, follows from Lemma 4 with no extra geometric hypothesis.

Critical errors: none. Gaps: none.

### Scope limitations, first open implication, reproducibility and hypothesis use

1. The proof establishes exactly the finite geometry, superset, chain and envelope claims of the supplied statement. It does not turn equality of exposed envelopes into equality of obstacles.
2. If H is contained in D then E(D,H)=G_D, illustrating why the encoding need not identify an obstacle. Crossings and bounded pockets have not been discarded.
3. The first remaining implication for the larger uniqueness/distinct-pair objective is to rule out or exactly realize distinct admissible fillings compatible with the prescribed physical field behind the possible exposed envelopes. That is outside the scoped statement.
4. Boundedness/compactness give radius maxima and finite covers; one-sided C-infinity boundary gives regular openness and zero-trace extension regularity; connected exterior gives analytic propagation and E(D,H)=G_H for nested pairs; k>0 and d in S^2 give the spectral/radiation formulas and the nonzero real field; coefficient-one incidence and full complex same-normalization far field are essential for matching and the nonvanishing argument.
5. Neither connected obstacle nor connected boundary is used or required. No Lipschitz/smooth boundary assumption is made for K. No numerical, formalization, approximation or external-paper premise is needed for the new argument.
6. The symbolic checks are reproducible from compact truncations, the explicit cube basis and the relative closure/interior formula. The input proof is present at results/20260908T165651Z_957a2d0c7a61/prompt.md; there is no computational claim requiring numerical source code.

Critical errors: none. Gaps: none.

## External reference check

The prescribed arXiv theorem search was run first and returned the matching Theorem 1.2. The exact v2 PDF and primary publisher article were then used for context.

The exact connectivity hypothesis is R^n\closure D connected. Definition 2.1 uses (P_k f)(x)=integral_{S^{n-1}} exp(ik x dot omega) f(omega) dS(omega), with f smooth on the sphere. The cited construction varies this smooth density. It does not prescribe the coefficient-one single incident plane wave or a sound-soft obstacle total field.

The theorem's radius, volume inequality including equality, compact-set quantifier, Helmholtz equation and positivity conclusion match the diagnostic description. Its proof indeed uses first-Dirichlet-eigenvalue comparison followed by Herglotz Runge approximation. The candidate expressly does not import this result, change its incident wave or claim applicability to every competitor; the differing Herglotz and physical-field notions are kept separate.

Sources: [arXiv v2, Theorem 1.2, Definition 2.1 and proof](https://arxiv.org/pdf/2301.04965v2); [published primary article](https://link.springer.com/article/10.1007/s10013-023-00646-y).

This source is diagnostic only. Its claim of the author's historical reading activity is not a mathematical premise. No referenced theorem is being used to construct the fixed physical field.

## Independent review and adjudication

One helper independently checked Definitions and Lemmas 1-2; a separate helper checked Lemmas 3-4 and the theorem conditional on Lemmas 1-2. Both returned no errors or gaps. The root separately reconstructed every listed deduction and checked the source. Helper agreement is supplementary evidence of review, not a premise proving the theorem.

## Scope and first open implication

No first unsupported or false line was found in the supplied scoped theorem. No extra connectedness of the obstacle or boundary, regularity of nodal boundaries, or regularity of the generated envelope has been imposed.

The first open implication for the larger original objective is exactly: rule out, or exactly realize with the prescribed physical field, distinct admissible fillings behind the finitely many possible exposed envelopes. This audit does not resolve that implication. It does not promote any canonical claim or declare the original global problem solved.

## Reproducibility and artifacts

The unchanged supplied input is prompt.md. The authoritative verifier output for this run is verification.json. statement_checks.jsonl and reference_checks.jsonl preserve the step and citation records; events.jsonl records role/policy information and recoverable retrieval failures. failed_checks.jsonl records that no mathematical failure was found.

Recheck the truncation limits and energy calculation in Lemma 2; use the exact eigenvalues pi^2|n|^2/(4L^2) and threshold <=k^2. Recheck the relative interior/closure reconstruction in Lemma 3 and the global regular complement identities in Lemma 4. No numerical value of M is needed and no numerical or formal computation is asserted. Consequently there is no numerical source code or Lean axiom audit to supply.

CHECKSUMS.sha256 records the immutable input and completed output artifacts. The runtime-managed live log.md is excluded because the enclosing service may append its final response later.

