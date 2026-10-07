# Nonlinear disjoint-probe capacity of a fixed active ambiguity

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. R3 author-side independent attack of the lead's proposed follow-through, 2026-09-26. This note preserves STATEMENT.md and PROOF.md unchanged. It is a complete scoped candidate, not a final nonauthor audit and not a proof of original uniqueness.

**Terminal verdict: CHECKPOINT.**

## Exact statement being tested

Fix the original k>0,d and coefficient-one p(x)=exp(ik d dot x). Suppose a hypothetical original same-data pair has C084's fixed active form
    D_(j,0)=A_j union C_0, j=1,2,
with compact active filled component K, all its material retained in A_j, and common material C_0 positively separated from K. Let
    E_0=R^3 minus (K union closure(C_0)),
    G_(j,0)=R^3 minus closure(A_j union C_0).
All these exterior domains are connected as supplied by C084. A_1 and A_2 are fixed and different.

Choose a bounded smooth open common-material envelope C^delta, positively separated from K, such that closure(C_0) is contained in C^delta (or take both empty), and
    E^delta=R^3 minus (K union closure(C^delta)),
    G_j^delta=R^3 minus (closure(A_j) union closure(C^delta))
are connected. This condition is available: choose C^delta as a sufficiently small complete outward normal collar of C_0. A smooth ambient diffeomorphism T, identity near K, maps C_0 to C^delta; consequently E^delta=T(E_0) and G_j^delta=T(G_(j,0)). No mathematical conclusion is claimed merely from the word 'envelope'; these connectivity properties are part of its construction.

Let P_l=B_(a_l)(z_l), 1<=l<=N, be finitely many actual open balls with pairwise disjoint closures, all their closures compactly contained in E^delta, and
    0<k a_l<pi.
No asymptotic passage in a_l is required.

For every n=0,...,N let C_n be an actual bounded smooth common obstacle configuration whose closure is contained in closure(C^delta), positively separated from K and all the P_l. It may undergo arbitrary finite nonlinear changes inside that envelope. Assume the two resulting complete obstacles are original-admissible and have exactly equal FULL complex far fields for the SAME original p within each n.

There are two allowed patterns:

1. **Cumulative insertion pattern:**
       D_(j,n)=A_j union C_n union P_1 union ... union P_n,
   with no P_l in n=0.
2. **Separate insertion pattern:**
       D_(j,0)=A_j union C_0,
       D_(j,n)=A_j union C_n union P_n, n>=1.

Far fields for DIFFERENT n are not assumed equal. Only each pair j=1,2 at its own n is matched.

Set
    Omega_j=int(K) intersect (R^3 minus closure(A_j)).
At least one Omega_j is nonempty. For every nonempty one, let m_j be the real dimension of its Dirichlet k^2 eigenspace in H_0^1(Omega_j;R). This is the unchanged finite space from R1 Lemma1. Then, for either pattern,
    2(N+1)<=m_j.                                          (A)
Equivalently, at most floor(m_j/2)-1 such inserted matched stages can coexist with the baseline under the displayed disjointness and envelope conditions.

The precise linear-independence assertion is that
    { U_(j,n)|Omega_j, conjugate(U_(j,n))|Omega_j :
      n=0,...,N }
is linearly independent over C, where every U_(j,n) is its actual original-plane total field. The dimension m_j of the complexified real eigenspace is its complex dimension, so (A) follows.

In particular, if m_j is2 or3, even ONE further matched configuration in either pattern is impossible, regardless of the nonlinear common-wall correction inside the prescribed envelope. This is conditional on that explicit eigenmultiplicity of a hypothetical original pair; no example of such a pair is asserted.

## Dependency boundary and actual exposure

Read in full for this follow-through: R1 STATEMENT_v1.md and PROOF_v1.md, especially the complete rough restriction and eigenspace proof in Lemma1. The required fixed-obstacle smooth regularity, actual exterior analyticity, far-field equality on the unbounded common exterior, and existence of the original one-active decomposition are the staged C084/B4 foundations already read.

A native search_arxiv_theorems call was actually made for this new claim. Its elastic and parabolic results do not establish the present statement and are not used. The query and complete returned JSON are retained in the original native memory events. The proof below is direct.

No author verifier was invoked. No old verdict is a premise. No actual current field is freely continued across its own sphere. Only sums of earlier fields, already physically defined through that sphere, are continued there.

## 1. Construction of the safe domains

The smooth compact boundary of C_0 has a positive tubular radius. Because C_0 is positively separated from K, choose a smaller complete collar disjoint from K. In signed normal coordinates r around every component of boundary(C_0), positive toward fluid, choose a smooth increasing map f with f(0)=delta and f(r)=r outside that collar, with derivative bounded below by a positive constant. Map (s,r) to (s,f(r)) and leave all other points fixed. This is an ambient diffeomorphism T mapping the original material to its outward parallel enlargement C^delta. For delta sufficiently small all components remain disjoint, and T is identity near K. Hence the three connectivity assertions in the statement follow from their baseline counterparts. If C_0 is empty, take the empty envelope and T=identity.

Put
    Q=E^delta minus union_(l=1)^N closure(P_l),
    T_j=G_j^delta minus union_(l=1)^N closure(P_l).
These are connected open sets. To prove it, remove the balls one at a time. A ball closure is compactly contained in the current open set and positively separated from the earlier removed balls. Any path meeting it can replace each passage through it by a path in a slightly larger spherical collar, entirely inside the current open set. The sphere in three dimensions is connected. This constructs paths after each removal.

Every T_j contains Omega_j and the far exterior. Every Q contains the far exterior. They are subsets of the corresponding actual exteriors for ALL configurations n because all C_n lie within C^delta and all inserted balls belong to the displayed finite collection. In particular,
    Q subset G_(1,n) intersect G_(2,n)
is connected and unbounded, so Q lies in the UNBOUNDED common exterior of the nth pair. Exact equality of that pair's full far fields therefore gives
    U_(1,n)=U_(2,n) on Q.                                (1)

Near K, the envelope and all probe balls are absent. Consequently every point of boundary(K) has outside-K points of Q tending to it. This is the place where common safe-exterior connectivity is required, beyond connectivity of either single-obstacle exterior.

## 2. The whole rough boundary remains a zero boundary

Fix n and j. The actual U_(j,n) is homogeneous near K outside its own active material, zero on every complete original active wall of A_j, and smooth from its fluid side there. Extend it locally by zero through those OWN walls. The extension is Lipschitz on a neighborhood of K; its second derivatives may carry the real physical wall source, which is not erased.

For x in boundary(Omega_j), either x lies on its own active wall and the trace is zero, or x is a point of boundary(K) lying in the true open exterior of A_j. In the latter case x lies on the OTHER active original wall. Indeed boundary(K) is contained in closure(A_1) union closure(A_2): a point outside both materials has a common-fluid neighborhood and lies either inside a hidden component of K or outside K, so it cannot be on the boundary. It is not an interior point of the other material, since that would put it in int(K). Thus it is a point of the other active wall.

Choose points of Q tending to x. Equation(1) identifies the two actual fields at those points. The other field tends to its zero physical trace; U_(j,n), defined smoothly through x on its own true exterior, consequently has value zero there too. Therefore the restriction u_n=U_(j,n)|Omega_j is zero on its COMPLETE rough boundary.

The Lipschitz zero extension bounds |u_n(x)| by a constant times dist(x,boundary Omega_j). Multiply by distance cutoffs that vanish within epsilon of the rough boundary and equal one at distance2epsilon. The gradient of the cutoff times u_n is bounded by a fixed constant on a boundary layer whose measure tends to zero. The ordinary gradient error likewise tends to zero. These compactly supported cutoffs approximate u_n in H^1; mollification inside Omega_j gives u_n in H_0^1(Omega_j). No trace theorem, integration over, or regularity of the artificial rough boundary is used.

Its real and imaginary parts satisfy the weak Dirichlet eigen-equation since the actual field is homogeneous on Omega_j. The conjugate restriction belongs to the same complexified eigenspace because k^2 is real. That eigenspace has finite complex dimension m_j: zero extension of H_0^1(Omega_j) to a containing cube gives compact embedding into L^2, whereas an infinite orthonormal eigenfamily would have the common gradient norm k.

No equality in a hidden common-fluid pocket has been inferred. The only equality used to establish the rough boundary is on Q, which was proved to belong to the unbounded actual common exterior.

## 3. The nonresonant-ball step with exact hypotheses

If V is a smooth homogeneous Helmholtz field in a neighborhood of a closed ball P=B_a(z), and its WHOLE value trace on boundary(P) is zero, then V vanishes in P whenever ka<pi.

For completeness, the Dirichlet Poincare inequality on a radius-a ball is
    integral_P |grad v|^2 >= (pi^2/a^2) integral_P |v|^2,
    v in H_0^1(P).
For a smooth compactly supported v, write w(r,theta)=r v(z+r theta). Integration by parts gives
    integral_0^a r^2 |partial_r v|^2 dr
       =integral_0^a |partial_r w|^2 dr,
because w^2/r has zero endpoint values. The one-dimensional Dirichlet inequality on(0,a) gives the factor pi^2/a^2 for each theta; angular gradient terms are nonnegative. Integrate in theta and pass by H_0^1 density. The same calculation applies to complex functions via real and imaginary parts.

Green's identity for V with zero trace gives integral|grad V|^2=k^2 integral|V|^2. Strict ka<pi forces V=0. Since V was assumed homogeneous on a neighborhood of the CLOSED ball, analyticity then gives zero in that neighborhood, including an outside annulus.

The neighborhood hypothesis and zero WHOLE sphere trace are essential. They will be supplied by OTHER physical fields, not by extending the nth field across its own obstacle.

## 4. Cumulative insertions: eliminate the last active coefficient

Suppose in the complexified eigenspace there were a relation
    sum_(n=0)^N [alpha_n u_n+beta_n conjugate(u_n)]=0
on a nonempty Omega_j. Every summand solves Helmholtz on the connected safe T_j. Analytic continuation from the nonempty open Omega_j therefore gives the corresponding actual-field relation throughout T_j.

Let n>=1 be the largest index for which (alpha_n,beta_n) is not(0,0). Define
    F_n=alpha_n U_(j,n)+beta_n conjugate(U_(j,n)),
    V_n=-sum_(l<n)[alpha_l U_(j,l)+beta_l conjugate(U_(j,l))].
All earlier actual fields are defined and homogeneous on a neighborhood of closure(P_n): they contain only earlier probe balls, every probe closure is disjoint from P_n, their common material is inside the distant envelope, and active Aj is in the distant K. Consequently V_n is a LEGITIMATE homogeneous field through the entire closed ball.

On a complete outside annulus of P_n contained in T_j, the continued relation gives
    F_n=V_n.
The nth actual field has zero trace on the WHOLE sound-soft sphere boundary(P_n), hence so does its conjugate and therefore F_n. Continuity from the annulus gives V_n=0 on the entire sphere. Section3 yields V_n=0 inside and then on the annulus. Thus F_n=0 on an open part of its own ACTUAL exterior.

The actual exterior of D_(j,n) is connected by the explicit original-admissibility assumption. Since F_n is homogeneous there, continuation yields F_n=0 throughout it. At infinity,
    F_n(x)=alpha_n exp(ik d dot x)
           +beta_n exp(-ik d dot x)+O(1/|x|).
Choose a unit e perpendicular to d and x=c d+R e. For every fixed real c, let R tend to infinity. This gives
    alpha_n exp(ikc)+beta_n exp(-ikc)=0 for every c.
Using c=0 and c=pi/(2k) gives alpha_n=beta_n=0, contradicting the selected index. Descend through all n>=1. The remaining n=0 relation forces its two coefficients zero by the identical continuation and far-plane argument.

Therefore all 2(N+1) displayed vectors are complex linearly independent.

No assertion that U_(j,n) itself extends through P_n occurs. Only its specified linear combination is identified OUTSIDE with V_n, an already-defined earlier-field combination; that constructs the extension actually used. If the extension is zero inside, analyticity of V_n supplies zero in the outside annulus before any continuation of F_n on its true domain.

## 5. Separate one-ball configurations

In the separate pattern choose ANY n>=1 having a nonzero coefficient pair. Every other configuration has either no probe ball or a different disjoint ball. Thus the sum of all OTHER physical fields is homogeneous on a neighborhood of closure(P_n). Repeat Section4 with
    V_n=-sum_(l!=n)[alpha_l U_(j,l)+beta_l conjugate(U_(j,l))].
The same complete sphere trace, nonresonance and actual-domain continuation force alpha_n=beta_n=0. Eliminate all inserted indices and then the baseline. Again 2(N+1) independent eigenvectors result.

This version needs pairwise disjoint closed probe balls. Distinct centers alone would not supply the stated source-free neighborhood through every other configuration.

## 6. Dimension conclusion and nonlinear meaning

Sections2,4,5 place 2(N+1) independent complex vectors in an m_j-dimensional complex eigenspace. This proves(A) for every nonempty Omega_j.

No parameter derivative, smooth dependence on a repair variable, linear response range, small Taylor remainder, rate h=O(a), finite-dimensional repair chart, or bound on repair cost occurs. Each C_n may be any actual smooth configuration confined to the fixed envelope for which the COMPLETE obstacles remain admissible and matched. The probes can be fixed finite-radius balls; ka_l<pi is an exact nonresonance inequality, not a small-residual assumption.

The theorem does not automatically produce any of those matched configurations. A hypothetical original ambiguity is not known to survive even the first probe. Finite capacity therefore does not contradict existence of the original pair by itself.

There is nevertheless an exact nonlinear nonrepair application. Fix one nonempty Omega_j and put M=floor(m_j/2), which is at least1. Prescribe ANY M pairwise closure-disjoint balls satisfying the statement inside ANY chosen nonempty open subset of E^delta. Such a finite collection exists by taking sufficiently small balls. At least ONE of these prescribed balls admits no exact matched pair A_j union C' union P_l for ANY common legal repair C' confined to the fixed envelope. Otherwise choose a repaired configuration for each of the M balls, together with the baseline. The separate insertion theorem would give 2(M+1)<=m_j, contrary to the definition of M. This is not just an absence of a uniformly differentiable selection: for one prescribed finite probe, every admissible common-material repair inside the envelope fails. Its index need not be identified constructively by the dimension proof.

## 7. Hostile checks and rejected stronger conclusions

1. **Safe common exterior:** connected G_j^delta alone was not used as a substitute for connected E^delta. The latter is required to transport equality of each pair to every outside-K boundary approach and is guaranteed by the SAME ambient collar deformation fixing K. If this construction is unavailable, it must be stated as an additional geometry hypothesis.
2. **Current-field extension:** extending U_(j,n) itself through its obstacle was rejected. The proof extends only the combination F_n by the explicit earlier-field sum V_n, already homogeneous there.
3. **Resonant endpoint:** at ka=pi the smooth radial field V(x)=sin(k|x-z|)/|x-z|, with its removable value k at z, is nonzero inside B_a(z) and zero on its whole sphere. Thus the crucial interior vanishing implication fails at that radius. This is an exact local hostile example, not an original scattering counterpair.
4. **Overlapping probes:** if another probe intersects P_n, the corresponding other actual field may be undefined through P_n. Distinct center labels do not repair that problem. Pairwise disjoint closures and positive envelope clearance are explicit.
5. **Moving active material:** if Aj or K changes with n, the fields need not belong to the same finite eigenspace, so the present dimension bound is not justified.
6. **Different data across stages:** not assumed equal and not needed. Every stage may have a different far field, provided its own j=1,2 pair is exactly matched and each incidence remains the fixed original plane.
7. **No blanket count of all centers:** the separate-ball theorem counts simultaneously pairwise disjoint finite-radius probe configurations. It does not imply a finite count of all possible overlapping probe balls or all possible centers without an additional ability to shrink them while preserving matching.
8. **No infinite insertion process assumed:** a statement saying one may always repair a next probe would contradict this finite capacity after enough steps, but that repair premise is exactly what is not known for the original problem.
9. **Original material and hidden fluid:** all Aj walls and their actual densities remain. Common material may be changed only inside the envelope by assumption. Hidden Omega fields remain their true individual values; no equality there is imported.

## Main scoped theorem and first open arrow

Under the exact statement above, the nonlinear capacity bound and both cumulative and separate insertion versions are proved by Sections1-6. The exposed physical boundary, whole probe trace, connected safe domain and nonresonance checks survived the independent attack. The statement is suitable for independent nonauthor verification after root selection and binding.

The first open original arrow remains: exclude or actually realize an original one-active equal-data pair with arbitrary retained physical background. Finite nonlinear repair capacity does not close that arrow.

Reproduction is analytic: construct the common envelope with the ambient collar map; check Q and T_j connectivity; prove each actual restriction has its whole rough zero boundary; write a hypothetical complex dependence; eliminate a unique inserted sphere using only OTHER physically defined fields and the exact ball Poincare inequality; count the remaining eigenvectors. No numerical evidence, free density, finite-mode equality or model consensus is used.
