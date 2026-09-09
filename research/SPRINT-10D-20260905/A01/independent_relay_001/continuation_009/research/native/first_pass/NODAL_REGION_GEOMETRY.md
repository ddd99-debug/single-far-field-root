# Bounded zero-trace regions and strict nodal-volume necessities

Terminal verdict for the original problem: **CHECKPOINT**.

RH_MODE = RETHLAS_ONLY. Requested model/effort: gpt-6-astra / ultra; this is a request record, not independent runtime attestation. Author: subagent `nodal_region_geometry`. This packet supplies complete scoped arguments for independent checking. No whole-problem verifier or final nonauthor audit has run on this packet.

History visibility: native AGENTS.md, `data/relay001/continuation_009.md`, the fresh `INITIAL_JUDGMENT.md`, three local mathematical skills, the public sources below, and this subagent's fresh work. No prior proof, old memory, or other private lane history was read. The lead supplied the location of its freshly downloaded public Ikehata source, which was then read directly.

The main scoped theorem appears last. All obstacles below have the exact smoothness and exterior-connectivity assumptions of the input. In particular, the conventional meaning of a smooth boundary includes the local one-sided graph condition. This implies the regular-open identity D = int(closure D).

## Notation and exact standard dependencies

Fix the input k > 0 and d in S^2, without scaling or rotating the physical problem. Put G_j = R^3 \\ closure(D_j) and U_j(x) = exp(ik x·d) + u_j^s(x). Define H_0^1(E) as the closure of C_c^infinity(E) in H^1(E), including when E has no boundary regularity. Dirichlet eigenvalues always mean the variational eigenvalues on this space, counted with real multiplicity. Lebesgue volume is denoted |E|.

The following standard results are used with the stated scopes.

1. **Rellich uniqueness and interior unique continuation.** If w solves (Delta+k^2)w=0 outside a ball in R^3, satisfies the outgoing Sommerfeld condition and has zero far field, then w=0 outside that ball. A solution of this constant-coefficient elliptic equation is real analytic in its open domain; if it vanishes on a nonempty open subset of a connected domain, it vanishes throughout that domain. This applies to real solutions, complex solutions, and real linear combinations of real and imaginary parts. Ikehata, paper_id `arXiv:1912.05139`, section 1.1, Step 2, uses precisely the scattering version. The source is contextual support for these standard facts, not an imported full uniqueness theorem.

2. **Smooth-boundary local elliptic regularity and radiating asymptotics.** The physical sound-soft solution for a C-infinity obstacle and smooth incident plane wave is C-infinity locally up to its exterior boundary and has zero continuous trace there. Its scattered field is O(|x|^{-1}) uniformly in direction as |x| tends to infinity. The standard exterior expansion is u^s(r theta)=exp(ikr) U^infinity(theta)/r+O(r^{-2}), after whichever common far-field normalization was fixed. Only the O(r^{-1}) estimate is used. The expansion is displayed in the introduction of `arXiv:1912.05139` for dimensions 2 and 3; we instantiate dimension 3. No regularity of any difference domain is imported.

3. **Sobolev truncation and compactness.** If f is a real H^1 function, then T_epsilon(f)=sign(f)(|f|-epsilon)_+ is in H^1, its weak gradient is 1_{|f|>epsilon} grad f almost everywhere, and grad f=0 almost everywhere on {f=0}. The embedding H_0^1(E) into L^2(E) is compact for bounded open E: extend by zero into a containing ball and apply the usual compact embedding there. Variational minimization and the self-adjoint compact-resolvent construction consequently give the Dirichlet spectrum and min-max principle for arbitrary bounded open E. These are standard Sobolev/variational facts; the zero-trace lemma needed here is proved below.

4. **Faber-Krahn, in the exact form used.** For every nonempty open E subset R^3 of finite volume, the variational first Dirichlet eigenvalue obeys

   lambda_1(E) >= pi^2 (4pi/(3|E|))^(2/3).

   If equality holds, E agrees up to a null set with an open ball B of volume |E|. This necessary equality condition is deliberately weaker than geometric equality: deleting a set of zero Sobolev capacity must not silently be excluded on a wild domain. The first Dirichlet eigenvalue of a radius-R ball is pi^2/R^2 and a positive first eigenfunction is sin(pi r/R)/r, with the removable value at r=0.

   Source: L. Brasco and G. Franzina, *On the Hong-Krahn-Szego inequality for the p-Laplace operator*, paper_id `doi:10.1007/s00229-012-0582-x`, theorem_id `Faber-Krahn Inequality, equation (2.6)`, arXiv id not established. Their statement is for every finite-volume open set in R^N and every 1<p<infinity, with H_0^{1,p} defined as the closure of compactly supported smooth functions. Here p=2 and N=3, so their operator is exactly -Delta and omega_3=4pi/3. The paper states equality as a ball; only its weaker necessary equality modulo null sets is used here. Their section 3 gives the complete nodal-domain proof of the corresponding two-ball bound. The definitions, statements, and that proof were read in the downloaded text. The underlying classical Faber-Krahn argument uses symmetric decreasing rearrangement, preservation of L^2 norm, the Polya-Szego gradient inequality, and the equality case of the Euclidean isoperimetric inequality; these standard foundations are not newly claimed results.

The source's Theorems 2.3 and 2.4 also state simplicity and the sign characterization for finite-volume connected open sets. For the present linear case both are reconstructed below, so no nonlinear spectral assertion is imported.

# Lemma 1: continuous zero boundary values give H_0^1 on an arbitrary bounded open set

## statement

Let E subset R^3 be bounded and open, without any boundary regularity assumption. If f is real, f belongs to H^1(E) intersect C(closure E), and f=0 on boundary E, then f belongs to H_0^1(E). The same conclusion holds for complex f by its two real components.

## proof

For epsilon>0 let f_epsilon=T_epsilon(f). The closed set

K_epsilon={x in closure E: |f(x)|>=epsilon}

is compact and disjoint from boundary E. Thus f_epsilon has compact support in E. An H^1 function with compact support in E can be extended by zero and mollified with radii smaller than the distance of its support from boundary E; it is consequently in H_0^1(E).

Moreover, |f-f_epsilon|<=epsilon, so its L^2 norm tends to zero. The gradient of the difference is 1_{|f|<=epsilon} grad f almost everywhere. Dominated convergence and the fact grad f=0 almost everywhere on {f=0} imply convergence of this gradient to zero in L^2. Therefore f_epsilon tends to f in H^1(E), and the closedness of H_0^1(E) proves the claim. No trace theorem on boundary E was used.

# Lemma 2: geometry of the unbounded common exterior

## statement

Assume D_1 and D_2 are distinct admissible obstacles and their full complex far fields agree for the fixed coefficient-one incident plane wave. Let O be the unbounded connected component of G_1 intersect G_2 and define

H_j = G_j \\ closure(O), j=1,2.

At least one H_j is a nonempty bounded open set. For every connected component Omega of any nonempty H_j, U_j restricted to Omega belongs to H_0^1(Omega), satisfies (Delta+k^2)U_j=0 there, and is not identically zero. In particular, k^2 is a Dirichlet eigenvalue of Omega.

## proof

Both obstacles lie in a ball B_R, so its connected exterior is contained in a unique unbounded component O of G_1 intersect G_2. The difference u_1^s-u_2^s is radiating with zero far field. Rellich uniqueness gives equality outside B_R and interior unique continuation gives U_1=U_2 throughout O.

Each H_j is open and bounded. Because the obstacles are regular open, if D_2 \\ closure(D_1) and D_1 \\ closure(D_2) were both empty, taking interiors of the inclusions D_2 subset closure(D_1) and D_1 subset closure(D_2) would give D_2 subset D_1 and D_1 subset D_2. Hence at least one of these open differences is nonempty. If, for example, x belongs to D_2 \\ closure(D_1), then x belongs to G_1 and to the interior of D_2. Since O is disjoint from closure(D_2), x cannot belong to closure(O). Therefore H_1 is nonempty. This argument also covers strict nesting, overlapping boundaries and disconnected obstacles.

Fix a connected component Omega of nonempty H_j. Components of open subsets of Euclidean space are open, and boundary Omega is contained in boundary H_j. Indeed, a point of H_j has a connected ball in H_j; if that ball intersects Omega, it belongs to Omega. Consequently

boundary Omega subset boundary(D_j) union boundary O.

Also boundary O subset boundary(D_1) union boundary(D_2). To see this, a point of boundary O belongs to both closure(G_1) and closure(G_2). If it were interior to G_1 intersect G_2, a small connected ball meeting O would lie in O, contradicting that it is a boundary point.

The solution U_j has zero continuous boundary value on boundary(D_j). Now take x in boundary O intersect G_j. The preceding boundary inclusion implies x belongs to boundary(D_l), where l is the other index. Choose x_n in O tending to x. Equality U_j(x_n)=U_l(x_n) and continuous exterior traces give U_j(x)=0. Thus the exterior-continuous U_j vanishes on all of boundary Omega.

The closure of Omega is bounded and lies in closure(G_j). Smooth-boundary elliptic regularity on the original obstacle and compactness give bounded U_j and grad U_j on that portion of closure(G_j). In particular U_j restricted to Omega belongs to H^1(Omega) intersect C(closure Omega). Lemma 1 gives H_0^1 membership.

For any compactly supported smooth test function in Omega, the classical Helmholtz equation gives the weak Dirichlet eigenfunction identity. By density it holds for all H_0^1(Omega) test functions. If U_j vanished on Omega, analyticity and connectedness of G_j would force U_j=0 throughout G_j. This contradicts U_j(rd)=exp(ikr)+O(r^{-1}). Therefore the eigenfunction is nonzero.

The construction does not identify Omega with a component of D_l \\ closure(D_j). H_j can contain bounded pockets of the common exterior. Omitting such pockets or asserting equality of the fields in them without a continuation argument is unnecessary and unjustified.

# Lemma 3: every real phase projection is independent and sign-changing

## statement

For Omega and U_j as in Lemma 2, Re U_j and Im U_j restricted to Omega are real-linearly independent. The eigenvalue k^2 has real multiplicity at least two,

lambda_1(Omega) < k^2 and lambda_3(Omega) <= k^2.

For every real pair (a,b) unequal to (0,0), the function f=a Re U_j+b Im U_j is nonzero and takes both positive and negative values in Omega.

## proof

If f vanished on Omega, real analyticity and connectedness would force it to vanish in G_j. On the ray rd outside the obstacles,

f(rd)=a cos(kr)+b sin(kr)+O(r^{-1}).

Choose a phase theta with a cos theta+b sin theta=sqrt(a^2+b^2)>0 and take r_n=(theta+2pi n)/k, with n sufficiently large. Then f(r_n d) tends to that positive number, a contradiction. This proves independence and nontriviality for every phase projection, while preserving exactly the fixed k,d and incident amplitude.

For completeness, lambda_1 of any bounded connected open Omega is simple and has a strictly positive eigenfunction. Compactness gives a Rayleigh minimizer, replacing it by its absolute value preserves its quotient, and the Euler-Lagrange equation makes that absolute value a nonnegative smooth interior solution. It satisfies Delta phi=-lambda_1 phi<=0, so the strong minimum principle gives strict positivity. Every eigenfunction at lambda_1 is also a minimizer; its absolute value is therefore strictly positive unless it is zero. If that eigenspace had dimension at least two, a nonzero linear combination could be chosen to vanish at one prescribed interior point, contradicting this positivity conclusion. Thus the first eigenspace is one-dimensional.

Since there are two independent k^2 eigenfunctions, k^2 cannot equal lambda_1. Adjoining the first eigenfunction produces a three-dimensional subspace all of whose Rayleigh quotients are at most k^2: the first eigenfunction is L^2 orthogonal, and hence energy orthogonal, to the k^2 eigenspace. The min-max formula gives lambda_3<=k^2.

Let phi_1>0 be the first eigenfunction. Testing the two weak eigenfunction equations against each other gives (k^2-lambda_1) integral_Omega f phi_1=0. Thus the integral is zero. A nonzero continuous f of only one sign would have a strictly nonzero such integral. Hence f changes sign.

# Lemma 4: each nodal domain has a strict physical volume threshold

## statement

Let Omega be as above and let f=a Re U_j+b Im U_j with (a,b) unequal to (0,0). Every connected component N of {f>0} intersect Omega or {f<0} intersect Omega satisfies

|N| > c_k, where c_k=4pi^4/(3k^3).

In particular |Omega|>2c_k=8pi^4/(3k^3). If f has q distinct nodal domains in Omega, then q is finite and |Omega|>q c_k.

## proof

On boundary N, f=0: at boundary Omega this follows from Lemma 2; at interior boundary points it follows by continuity and the definition of a connected component of a strict sign set. Its restriction to N is in H^1(N) intersect C(closure N). Lemma 1 gives f|N in H_0^1(N). It remains a nonzero weak k^2 eigenfunction there; testing against itself gives its Rayleigh quotient exactly k^2. Therefore

k^2 >= lambda_1(N) >= pi^2 (4pi/(3|N|))^(2/3),

and |N|>=c_k follows.

Suppose equality held. Both inequalities would then be equalities. The Faber-Krahn equality condition gives a ball B=B(c,pi/k) with |N symmetric-difference B|=0. Let w be the zero extension of f|N to R^3. By H_0^1 membership, w belongs to H^1(R^3). It is also continuous: f vanishes at boundary N, and closure N is compact. Since w=0 almost everywhere outside B, continuity gives w=0 everywhere outside B and on boundary B. Applying Lemma 1 to its restriction to B yields w|B in H_0^1(B). Its Rayleigh quotient on B is k^2=lambda_1(B), so it is a first eigenfunction of B. Simplicity on the ball identifies it with

g(x)=C sin(k|x-c|)/|x-c|,

where C is a nonzero real constant and the removable value at c is used. This function is a real-analytic solution of the Helmholtz equation on all of R^3. The open set N intersect B is nonempty because the two sets have the same positive volume modulo a null set. On that open set f=g. Analytic continuation in the connected original exterior G_j gives f=g throughout G_j.

But g(rd)=O(r^{-1}), whereas the same phase subsequence used in Lemma 3 gives f(r_n d) tending to sqrt(a^2+b^2)>0. This contradiction excludes equality, proving |N|>c_k. Notice that no assertion that N literally equals a ball, and no boundary regularity of N, was needed.

There is at least one positive and one negative nodal domain by Lemma 3, proving |Omega|>2c_k. Distinct nodal domains are disjoint open sets of volume greater than c_k. Finite volume permits only finitely many, and summing their strict bounds gives the stated q-domain bound. This does not require an assertion about the measure of the remaining nodal set.

## Exact applicability and limitations of the strict bound

The strictness uses the nondecaying coefficient-one incident plane wave, beyond the abstract eigenvalue argument. It supplies no uniform positive excess over c_k or 2c_k, and no claim of novelty is made. The earlier multiplicity/lambda_2 argument is expressly credited to Gintides by Ikehata. Neither a containing-ball condition nor a volume bound is an assumption of the original problem, so these are necessary conditions, not global uniqueness.

# Exact auxiliary counterexample to a proposed local contradiction

## statement

The local conditions “a complex Helmholtz eigenfunction has two independent real components, all nonzero real phase projections change sign, and the entire smooth boundary is a common zero set” do not force a contradiction.

## proof

Let alpha be the unique root tan alpha=alpha in (4pi/3,3pi/2). The function tan z-z is strictly increasing on (pi,3pi/2), is negative at 4pi/3, and diverges to infinity at the right endpoint, proving existence and uniqueness there. Put R=alpha/k and

j_1(z)=sin z/z^2-cos z/z,

V(x)=j_1(k|x|)(x_1+i x_2)/|x|.

The Taylor series j_1(z)=z/3+O(z^3) removes the apparent singularity at the origin. Its full series shows that j_1(k|x|)/|x| is analytic in |x|^2, so V is real analytic throughout R^3. Direct differentiation gives

j_1''(z)+(2/z)j_1'(z)+(1-2/z^2)j_1(z)=0.

Because x_1/r and x_2/r are degree-one spherical harmonics, the polar-coordinate Laplacian then gives (Delta+k^2)V=0. The defining equation for alpha gives j_1(alpha)=0, so V=0 on boundary B_R. Its real components are independent. For every nonzero real (a,b), the phase projection is j_1(kr)(a x_1+b x_2)/r, which changes sign across the plane a x_1+b x_2=0 and is nonzero on an open subset. Thus all the displayed local conditions hold exactly.

This V is not an admissible physical total field: it is O(r^{-1}) as r tends to infinity, while a coefficient-one incident plane wave plus an outgoing scattered field has exp(ikx·d)+O(r^{-1}). In particular, subtracting the prescribed plane wave does not turn V into an outgoing scattered wave with the required behavior. No original obstacle pair is constructed.

This auxiliary example refutes only a bridge that would infer impossibility from the local spectral/nodal conditions alone. It does not refute alternative A in the input.

## Public sources and source exposure

- Masaru Ikehata, *On uniqueness in the inverse obstacle problem via the positive supersolutions of the Helmholtz equation*, paper_id/arXiv id `1912.05139`, https://arxiv.org/abs/1912.05139. Local text: `data/relay001/continuation_009.refs/1912.05139.txt`. Read introduction, section 1.1, theorem statements and proof of Theorem 1.2, and references. Section 1.1 identifies exactly why the possible wild boundary requires care. Its bounded-size and positive-supersolution assumptions are not part of the present target and were not imposed.
- Lorenzo Brasco and Giovanni Franzina, *On the Hong-Krahn-Szego inequality for the p-Laplace operator*, Manuscripta Mathematica 141 (2013), 537-557, paper_id `doi:10.1007/s00229-012-0582-x`, arXiv id not established. Author-hosted primary PDF: https://cvgmt.sns.it/media/doc/paper/520/HKSp_final_rev.pdf . Local PDF/text: `data/relay001/continuation_009.refs/nodal_brasco_franzina_hks.pdf` and `.txt`. Read definitions, Theorems 2.3/2.4, Faber-Krahn equation (2.6), Lemma 3.1 and complete proof of Theorem 3.2. The p-Laplacian terminology specializes exactly to the ordinary Laplacian for p=2. The nonlinear cases and later quantitative-stability bounds were not used.
- Drossos Gintides, *Local uniqueness for the inverse scattering problem in acoustics via the Faber-Krahn inequality*, Inverse Problems 21 (2005), 1195-1205, DOI `10.1088/0266-5611/21/4/001`. This is an attribution supplied by Ikehata's reference [4]. The original paper was not obtained/read in this subtask, and no result is imported from it as a black box.

Native theorem search was called on the geometry/H_0^1 claim, the first-eigenvalue/nodal-volume claim, HKS, and the strict physical nodal-volume claim. Returned hits were off-topic or had incompatible hypotheses, so none was imported. Public web searches located the two primary sources above. Missing useful search hits are not evidence that any claim is false or novel.

## Reproducibility and audit boundary

There are no floating-point claims or numerical certificates. The only executable transformation in this subtask was downloading the Brasco-Franzina public PDF and extracting its text with the already installed pdftotext. The arguments can be checked by following Lemmas 1-4 and the explicit auxiliary formula. Native memory contains source-exposure, search, proof-step and counterexample records tagged `nodal_region_geometry`.

The source extraction command was:

```powershell
pdftotext -layout data/relay001/continuation_009.refs/nodal_brasco_franzina_hks.pdf data/relay001/continuation_009.refs/nodal_brasco_franzina_hks.txt
```

No Git, device-B, runtime, original input, canonical state or Goal operation was performed. No claim in this packet is represented as independently verified. The controller may submit this complete scoped theorem/proof packet to a separate fresh verifier; it is not a full proof of alternative A or B.

# Main scoped theorem: necessary region and spectral conditions for an ambiguity

## statement

Fix the already specified k>0 and d in S^2 in R^3. Let D_1 and D_2 be distinct bounded open obstacles with C-infinity boundary and connected exteriors, without requiring connected obstacles or connected boundaries and without any convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter assumption. Let U_j=exp(ikx·d)+u_j^s be their physical sound-soft total fields for the same coefficient-one incident plane wave and the same far-field normalization. Assume their full complex far fields agree in every observation direction.

Let O be the unbounded connected component of G_1 intersect G_2. For at least one j, H_j=G_j \\ closure(O) is nonempty. Every connected component Omega of each nonempty H_j is a bounded open zero-trace region for U_j, and

1. U_j|Omega is a nonzero element of H_0^1(Omega) solving the Dirichlet Helmholtz eigenvalue equation at k^2;
2. Re U_j|Omega and Im U_j|Omega are linearly independent, the real eigenspace at k^2 has dimension at least two, lambda_1(Omega)<k^2, and lambda_3(Omega)<=k^2;
3. every nonzero real phase projection f=a Re U_j+b Im U_j changes sign in Omega;
4. each nodal domain of every such f in Omega has volume strictly greater than 4pi^4/(3k^3), and |Omega|>8pi^4/(3k^3).

No regularity of boundary Omega or of its nodal domains is assumed.

## proof

Lemma 2 constructs all stated regions and proves the weak Dirichlet formulation using Lemma 1. Lemma 3 supplies independence, the eigenvalue statements and sign change. Lemma 4 proves the strict nodal and total-volume bounds. Every invocation of continuation occurs in the connected original exterior G_j or the connected common exterior O, never through an obstacle without an already defined analytic solution.

## First unresolved implication for the original target

The one first open arrow is: **the full physical exterior conditions exp(ikx·d)+outgoing scattered field exclude every bounded zero-trace region Omega of the kind above, even when its k^2 eigenspace is multiple and its volume exceeds the necessary threshold**.

No proof of that implication, and no exact physical obstacle pair violating uniqueness, is supplied. The explicit spherical auxiliary field shows why the already established local spectral/nodal conditions cannot by themselves close that arrow.
