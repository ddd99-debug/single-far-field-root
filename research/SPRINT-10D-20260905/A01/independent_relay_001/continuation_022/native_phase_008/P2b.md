# Proof of the macroscopic cavity condition

The complete carrying finite-menu STATEMENT is included here, followed by its complete proof.

# Finite outer-region coding for an actual single-plane scattering fiber

Fix k>0, d in S^2, and the coefficient-one incidence p(x)=exp(ik d dot x). An admissible obstacle is a nonempty bounded open one-sided C-infinity subset of R^3 with connected exterior G_D=R^3 minus closure(D). Neither obstacle nor boundary connectedness, convexity, nesting, symmetry or a size bound is assumed. Its total field U_D=p+s_D has zero trace on the whole boundary and s_D is outgoing. Fix one admissible D_* and its actual field U_*=p+s_*. Let H be the complete class of admissible D with the same full complex far field as D_*.

Choose R so that closure(D_*) is contained in B_R and |s_*(x)|<1 for all |x|>=R. Such an R exists. Put

 v_2(k)=12 pi^2 (3/5)^(3/2) k^(-3),
 N_*=floor(volume(B_R minus closure(D_*))/v_2(k)).

(1) The open set O_*={x in G_*: U_*(x)!=0} has exactly one unbounded connected component C_infinity and finitely many bounded connected components C_1,...,C_M, with M<=N_*. Each bounded component C_i supports TWO linearly independent real functions in H_0^1(C_i) solving -Delta u=k^2 u weakly; in particular volume(C_i)>=v_2(k). No smoothness or noncriticality of the nodal boundary is assumed.

(2) For D in H, let E_D be the UNBOUNDED connected component of G_* intersect G_D. Then closure(D) is contained in B_R, and boundary(E_D) intersect G_* is contained in {U_*=0}. Each C_i, including C_infinity, is wholly inside or wholly outside E_D; C_infinity is inside. The binary code

 I(D)={i in {1,...,M}: C_i is outside E_D}

determines E_D exactly. Consequently the number of distinct unbounded common-exterior regions E_D over the COMPLETE fiber H is at most 2^M, hence at most 2^N_*.

This counts filled-union exterior regions, NOT necessarily distinct obstacles. Bounded common-exterior cavities are retained. There is no assertion that fields coincide on those cavities.

(3) The actual upper fiber H_+={D in H: D_* is a subset of D} has cardinality at most 2^M. Its members are exactly the admissible supersets whose entire new boundary in G_* lies in {U_*=0}; necessity and sufficiency use the same physical U_* and its outgoing part. If any finite list of actual members A_1,...,A_J of H is contained cofinally below H (each D in H contains at least one A_j), then H is finite, with the sum of their corresponding upper-fiber bounds as an upper bound. Existence of such a finite list is NOT asserted.

(4) The finite exterior-menu bound can be made UNIFORM over all anchors in H: the same R just chosen works for every anchor, so each has at most K=2^floor(|B_R|/v_2(k)) distinct common-exterior regions with other members of H. If H is infinite, it contains a countably infinite subfamily of DISTINCT obstacles D_1,D_2,... and ONE fixed unbounded open set E such that, for every i!=j, E is the unbounded component of G_(D_i) intersect G_(D_j). Thus every pair in this subfamily has exactly the same filled-union exterior, and all its actual fields equal the same field on E. This is a necessary structure for an infinite physical fiber, not proof that such a subfamily exists or is impossible. No equality of fields in its bounded common-exterior cavities is asserted.

These are standalone physical statements for the fixed coefficient-one plane and the original admissible class. They do not prove full-fiber finiteness, full-class uniqueness, or an exact counterpair. They do not supply entire incidence for the affine or exponential-gap dipole constructions. The original goal remains UNRESOLVED.


The complete carrying finite-menu proof is reproduced first. It assumes only the actual plane-wave sound-soft solutions, the original connected-exterior condition, and their common far field. No canonical dipole facts are needed.

# Primary grounding and exact dependency boundary

Primary paper LZ: Hongyu Liu and Jun Zou, "Uniqueness in an inverse acoustic obstacle scattering problem for both sound-hard and sound-soft polyhedral scatterers," Inverse Problems 22 (2006), 515--524, DOI 10.1088/0266-5611/22/2/008. Author PDF https://www.math.cuhk.edu.hk/~zou/publication/inverseliu06.pdf is saved as LZ.pdf with pdftotext extraction LZ.txt. The definitions, Section 2 carrying reflection construction, and complete Section 3 proof were read.

Its Theorem 2 states: a compact polyhedral scatterer in R^N, N>=2, with connected complement and boundary composed of finitely many cells (closures of open subsets of affine hyperplanes, permitting solid polyhedra and screens), is uniquely determined by a single full complex far-field pattern for one plane exp(ik x dot d), with k>0,d fixed. In its terminology the Dirichlet set consists of points admitting a local ZERO HYPERPLANE, not the whole complex zero set. Lemma 4 continues each flat patch in its hyperplane. The proof reflects by Euclidean isometries, transports zero planes along a path in the exterior, and uses a uniform positive path clearance to force a contradiction. Curved reflection does not preserve Delta+k^2, so this uniqueness theorem is NOT applied to our arbitrary smooth obstacles. The present proof uses neither a reflected field nor a nodal-plane ordering. Its components are those of {U!=0} for the full complex field. Source statements about several sound-hard waves likewise do not apply.

Primary spectral provenance LY: Peter Li and Shing-Tung Yau, "On the Schrodinger equation and the eigenvalue problem," Communications in Mathematical Physics 88 (1983), 309--318, DOI 10.1007/BF01213210, no arXiv id. Its classical Dirichlet sum bound is sum_(j<=q) lambda_j >=[n/(n+2)](2pi)^2 |B_1|^(-2/n) q^(1+2/n) |Omega|^(-2/n) for a bounded domain in R^n. The Euclid PDF retrieval actually failed with SSL EOF; its web endpoint returned a challenge and the publisher endpoint supplied only a preview. These failures are recorded in src0.json. We have NOT claimed to read its inaccessible original proof, and do NOT invoke that theorem from an abstract. Section 1 below proves the exact, slightly more directly phrased phase-space estimate needed here from Fourier Plancherel and Bessel; it works for q arbitrary orthonormal H_0^1 eigenfunctions, without relying on the first-q hypothesis. The classical origin of that Fourier argument is acknowledged; it is not counted as a new spectral inequality.

Native theorem searches were actually run for the fiber and Fourier subgoals. The returned torus, elastic-medium and multi-incidence results were not applicable and were not imported. Relevant exact outputs are in search.json and tool records. C015's supplied f018 statement is used only for a statement-level scope comparison; no absent carrying proof is a premise.

All local PDE/Fourier ingredients required by the new proof are stated and justified below. No canonical dipole coefficient, source-tail bound, old verifier result, or source hash is a mathematical assumption. The full original uniqueness target is not submitted as proved.


# Proof of finite outer-region coding

## 0. Scope, conventions and basic dependencies

All functions and domains below are the ACTUAL fields and obstacles in S.md. No freely prescribed boundary residual, truncated incident wave, auxiliary standing wave, or complex continuation across an unproved domain is used. Lebesgue volume is denoted |A|. Complex Sobolev spaces mean two real Sobolev components. Fourier transform is unitary: fhat(xi)=(2pi)^(-3/2) integral exp(-i xi dot x) f(x) dx. H_0^1(Omega) is the closure of C_c^infinity(Omega) in H^1, also for nonsmooth open sets.

We use basic Fourier Plancherel/Bessel identities, smooth-boundary Dirichlet regularity for the stated physical solution, and the elementary local analyticity/unique continuation of constant-coefficient Helmholtz solutions. Brief local justifications sufficient here are as follows. On any sufficiently small ball compactly contained in a Helmholtz solution domain, Green representation on a slightly larger concentric sphere writes the field as layer kernels with sources separated from the ball. The kernel exp(ik|x-y|)/(4pi|x-y|) is real analytic in x away from y, with convergent Taylor expansions on smaller balls, also after normal differentiation in y. Thus the field is real analytic locally. A real analytic function zero on a nonempty open set is zero on a connected domain, by propagation of its vanishing Taylor series through overlapping balls. A nonzero real analytic function on a connected domain has a measure-zero zero set: cover by small boxes in rotated coordinates where a finite derivative in the final coordinate is bounded away from zero; on each line the restricted function then has finitely many zeros by Rolle's theorem. Such boxes exist at each point, since otherwise all derivatives vanish there. Fubini and a countable subcover prove the assertion.

For clarity, the far-field uniqueness fact used here can be seen directly from outgoing spherical harmonics. Outside a ball containing both obstacles, each outgoing difference has expansion sum a_lm h_l^(1)(kr) Y_lm(theta), obtained by projecting the PDE and selecting the outgoing radial solution. Its far-field harmonic coefficient is a_lm (-i)^(l+1)/k. Zero far field implies every coefficient zero, hence zero on that exterior ball; local analyticity then propagates equality precisely throughout the UNBOUNDED common-exterior component. We make no assertion on other overlap components. The corresponding expansion and smooth Dirichlet solutions are classical physical PDE facts, not a premise about inverse uniqueness. The radial equation follows by projection using Delta_S Y_lm=-l(l+1)Y_lm; its two solutions are j_l and y_l, and Sommerfeld selects h_l^(1)=j_l+i y_l. Equivalently one can obtain this expansion from Green representation on a sphere, where the smooth trace coefficients give normal convergence outside any larger sphere. This also justifies projection of the far field without interchanging a nonuniform high-degree asymptotic.

No old certificate or old PASS is a proof dependency. The phase-space estimate below is proved in full and only uses Plancherel and Bessel. Its connection with Li--Yau is literature provenance, not a missing black box.

## 1. Two-field volume estimate on arbitrary bounded open sets

Let Omega be a bounded open set of volume V, and let f_1,...,f_q be real L^2(Omega)-orthonormal members of H_0^1(Omega) satisfying -Delta f_j=k^2 f_j weakly. Their zero extensions lie in H^1(R^3). Testing with f_j and applying Plancherel gives

 integral F(xi) dxi=q,  integral |xi|^2 F(xi) dxi=q k^2,
 F(xi)=sum_j |fhat_j(xi)|^2.

Bessel's inequality in L^2(Omega), applied to the function (2pi)^(-3/2) exp(i xi dot x), gives 0<=F(xi)<=V/(2pi)^3=:B. This cap does NOT contain an extra factor q. Put L=(6pi^2 q/V)^(1/3), so B |B_L|=q. For |xi|<L both factors in

 (|xi|^2-L^2) [F(xi)-B 1_(|xi|<L)]

are nonpositive, and for |xi|>L both are nonnegative. Integrate. The mass difference is zero. Therefore

 q k^2 >= B integral_(|xi|<L) |xi|^2 dxi
          = (3/5) q L^2.

It follows that

 V >= 6pi^2 q (3/5)^(3/2) k^(-3).                 (1)

In particular q=2 gives v_2(k). This proof does not require boundary regularity of Omega, a full eigenbasis, or that k^2 be its first eigenvalue.

## 2. Actual plane asymptotics force two independent real restrictions

Write U_*=u+i v. Both u and v are real analytic Helmholtz solutions on the connected G_*. They are linearly independent on EVERY nonempty open subset of G_*. Indeed, a real relation alpha u+beta v=0 on such a set propagates to G_*. At infinity it would imply

 alpha cos(k d dot x)+beta sin(k d dot x)+O(1/|x|)=0.

For any nonzero (alpha,beta), choose c with alpha cos(kc)+beta sin(kc)!=0 and a unit e perpendicular to d. Along x=c d+n e the first expression is a fixed nonzero number whereas its error tends to zero. Contradiction. This is where the exact plane and the actual outgoing decay are used. A constant-phase auxiliary field would not satisfy this step.

The real analytic zero set Z_*={U_*=0} has measure zero in G_* (it is contained, for example, in the zero set of the nontrivial u). Its critical points are NOT discarded.

## 3. Full H_0^1 restriction to a bounded complex nodal component

Choose R as in the statement. Since |p|=1, U_* has no zeros for |x|>=R. The connected exterior of the ball is contained in one component C_infinity of O_*. Every unbounded component must meet that exterior, so it is the unique unbounded one; all other components are contained in B_R minus closure(D_*).

Let C be any bounded component of O_*. Extend U_* by zero inside closure(D_*), calling the extension w, and multiply by a smooth compact cutoff equal to one on a neighborhood of closure(B_R). This is a continuous compactly supported H^1(R^3;C) function: smooth-boundary zero Dirichlet trace gives its H^1 zero extension. On a bounded neighborhood of B_R it is also Lipschitz, because the physical field is smooth up to the compact C-infinity boundary and vanishes there. The component C is a component of {w!=0} in this neighborhood, and w vanishes on its whole boundary, including boundary points on D_*.

Here is an explicit restriction argument, avoiding any regularity assumption on boundary(C). For epsilon>0 define on C

 w_epsilon=(1-epsilon/|w|)_+ w,

and set it to zero elsewhere. Its support is a compact subset of C: any limit point from C with |w|>=epsilon remains in the same nonzero component by continuity and a connected small ball. The map z -> (1-epsilon/|z|)_+ z is Lipschitz. Cutting its value to zero outside C creates no jump because it vanishes in a neighborhood of boundary(C); equivalently it is locally the composition or zero. Thus w_epsilon is H^1 with compact support in C and can be mollified within C, so belongs to H_0^1(C).

As epsilon decreases to zero, these functions converge in H^1(R^3) to w 1_C. For values use domination by |w|. For gradients on C, the error tends to zero almost everywhere and is bounded by a fixed multiple of |grad w|: outside {|w|<=epsilon} its additional term has factor at most epsilon/|w|, and inside that set both derivatives are uniformly bounded by |grad w|. On the complement the gradients are zero. The dominated-convergence argument may first be applied to differences of two cutoffs to avoid presupposing that the limit has a weak derivative. Consequently w 1_C is an H^1 limit, and U_*|C lies in H_0^1(C). Its real and imaginary parts belong to the real H_0^1(C).

The Helmholtz equation holds weakly on C by restriction; density of C_c^infinity(C) extends the weak identity to H_0^1(C) tests. By Section 2 its two real parts are independent there. Gram--Schmidt gives q=2 orthonormal real eigenfunctions and (1) gives |C|>=v_2(k).

Distinct components are disjoint open sets. Applying this bound to any finite selection gives M v_2(k)<=|B_R minus closure(D_*)|. Hence there are finitely many, with M<=N_*. This proves part (1), including all critical nodal points and nonsmooth component boundaries.

## 4. Competitor radius and boundary of the unbounded common exterior

Fix any D in H, with no inclusion assumption, and let E be the unbounded component of G_* intersect G_D. Far-field equality and Section 0 give U_D=U_* on E.

First D cannot reach radius R. If r_max=max_closure(D) |x|>=R, let x_0 be a maximizing boundary point. Its outward radial ray {(1+s)x_0:s>0} is outside closure(D), outside closure(D_*), and connected to infinity in their common exterior. Thus it lies in E. The equality there and continuity up to x_0 give U_*(x_0)=U_D(x_0)=0, contradicting |U_*|>=1-|s_*|>0 for radius>=R. Hence closure(D) is contained in B_R. This proof uses only the component reaching infinity.

If x belongs to boundary(E) intersect G_*, then x belongs to boundary(D). To see this, it cannot be in D, since a neighborhood would be disjoint from E. If it were in G_D, a small ball around x would lie in G_* intersect G_D; that connected ball meets E and must lie in the same component, contradicting x in boundary(E). Thus x in boundary(D). Approach x through E. Continuity of U_* in G_* and the whole zero trace of U_D give U_*(x)=0. Therefore

 boundary(E) intersect G_* is a subset of Z_*.             (2)

Every connected component of O_* is wholly inside or wholly outside E, since (2) prevents any crossing of boundary(E) within that component. The component C_infinity is inside E, since they both contain the exterior of B_R.

## 5. Codes determine the exact open exterior, not only its measure

We need a small geometric fact to handle possible cavities and contacts. E is regular open, meaning E=int(closure(E)). Let K=closure(D_*) union closure(D). Each closure is regular closed because the obstacle is one-sided C-infinity, and their finite union is regular closed: K=closure(D_* union D). The set H_0=R^3 minus K is open, and E is one of its components. If x is in int(closure(E)) and in K, the regular-closed property gives a point of D_* union D inside an arbitrarily small ball about x; an open neighborhood of that point is disjoint from closure(E), contradiction. Thus x in H_0. A small connected ball in H_0 about x meets E, so belongs to E and x in E. The reverse inclusion E subset int(closure(E)) is automatic. This proves regular openness even when union boundaries touch or meet nonsmoothly.

Two competitors with the same I(D) have identical intersection with O_* by Section 4. Their exteriors differ, if at all, only in Z_* inside G_*, and neither exterior meets closure(D_*). Thus their symmetric difference has measure zero. Two regular open sets that agree almost everywhere are equal: if x lies in E_1 but not in closure(E_2), a small ball in E_1 minus closure(E_2) has positive measure; otherwise E_1 subset closure(E_2), hence E_1 subset int(closure(E_2))=E_2. Interchange indices. This proves injectivity of the code into possible exteriors, and the bound 2^M in part (2).

The proof has NOT replaced E by all of G_* intersect G_D. Bounded components of that intersection can lie outside E, including inside cells coded as removed. No equality of U_* and U_D there was used or obtained.

## 6. Exact upper-fiber application and the finite-anchor conditional

If D_* subset D, then G_D subset G_*. Connectedness of G_D implies E_D=G_D. Its code therefore determines G_D, hence closure(D), hence D by one-sided regular openness. Part (2) proves |H_+|<=2^M, covering nonnested supersets as well as inclusion chains.

Here is also the claimed exact physical characterization. Necessity follows from equality of fields on G_D and continuity on its boundary. Conversely, take any admissible superset D of D_* whose boundary points in G_* all satisfy U_*=0. A boundary point of D in closure(D_*) must lie on boundary(D_*): no point of the open D_* can be on boundary(D). Thus U_* has zero trace there as well. The restriction of the ACTUAL U_* to G_D solves (Delta+k^2)U=0, has zero trace on the ENTIRE boundary of D, and is p plus the restriction of the same outgoing s_*. Exterior Dirichlet uniqueness identifies it with U_D. One may justify that standard uniqueness by Green's identity, whose imaginary part on a large sphere gives zero outgoing far-field norm for a homogeneous-incident zero-trace difference, followed by Section 0. Therefore its far field is exactly the given F. This is a genuine admissible physical test, with no incidence substitution.

Finally, if actual same-data obstacles A_1,...,A_J are such that each D in H contains at least one A_j, then H is a subset of the union of their upper fibers. Each upper fiber is finite by what was just proved, so the sum of their respective bounds bounds |H|. This proves the stated conditional and nothing about existence of these anchors.

## 7. Uniform menu and the actual infinite-fiber reduction

Section 4 showed that EVERY obstacle of H is contained in B_R. Each of its fields equals U_* outside B_R, so the very same R has |s_D|<1 there. The bounded-component estimate applied with D as anchor has at most floor(|B_R|/v_2(k)) components, regardless of D. Hence each anchor has at most K=2^floor(|B_R|/v_2(k)) distinct unbounded common-exterior regions with other members of H.

Suppose H is infinite, and take a countably infinite set of distinct members. Color the unordered pair {D,D'} by its actual unbounded common-exterior open set E_(D,D'). This is a symmetric color; there need not be finitely many colors globally. At each vertex at most K colors occur by the uniform menu estimate.

Here is the elementary selection argument, including the part for a merely locally finite set of colors. Choose a vertex v_1, and among its finitely many colors choose one, L_1, attained on an infinite remaining set T_1. Choose v_2 in T_1, and an infinite T_2 subset T_1 minus {v_2} on which edges from v_2 have one color L_2. Continue, using the finite pigeonhole principle at every step. Then for m>n, the edge from v_n to v_m has color L_n. There can be no more than K distinct colors among the L_n: if K+1 distinct ones occurred by some finite stage, any later v_m would have K+1 distinct colors incident to it. One of the finitely many colors L_n therefore occurs infinitely often. Restrict to those v_n. Every edge in this infinite subfamily has that one color, a single ACTUAL open set E.

All obstacles of this subfamily avoid E and all fields equal the initial field there by the physical equality already proved. The compact regular closed set R^3 minus E is the filled union of every pair, with its bounded common-exterior cavities included. Nothing in the color argument identifies the fields in these cavities, removes them, or gives a common admissible inner anchor. This proves exactly part (4), which is a full-fiber necessary condition useful for the downstream attack.

## 8. Final scoped theorem and first unproved implication

Sections 1--7 prove precisely parts (1)--(4) of S1.md under its physical assumptions. The exact scope retains every component of the obstacles and the same fixed coefficient-one plane. The elementary phase-space bound, phase independence, radius existence, and pairwise filled-difference ideas are background. The consequence proved here is a finite menu of actual unbounded common exteriors for the complete fiber, finite actual upper fibers (not only chains), and the uniform-menu reduction of any hypothetical infinite fiber to one fixed pairwise filled hull.

No statement of full-class uniqueness follows. Distinct obstacles can have the same code unless inclusion is known. No actual counterexample to uniqueness or to full-fiber finiteness has been produced. The first missing implication of this new route is control of all actual same-data competitors within one fixed filled-hull class, sufficient to exclude an infinite such class; finite physical inner anchors would suffice but are not constructed. Even full-fiber finiteness would still require excluding a distinct pair.

The older affine/exponential-gap entire-incidence arrow remains unresolved and unexcluded. This proof makes no application of their canonical F/core construction and needs no replay of it. It is a separate structural attack with the original plane throughout.


# Additional lemmas and the final cavity theorem

## Lemma A: actual restricted fields, with all sources retained

Apply the preceding uniform-menu selection to H to obtain an infinite subfamily and its fixed E. Let K=R^3 minus E and Omega=int(K). From regular openness of E, K is regular closed. It is compact and contained in the common B_R. Each closure(D_i) is contained in K since E subset G_i; and D_i subset Omega because D_i is open. A boundary point of E is in closure(D_i) union closure(D_j) for any fixed pair; it cannot be in the interior of either. Thus boundary(E) is contained in boundary(D_i) union boundary(D_j) and has three-dimensional measure zero.

At most one D_i equals Omega. If D_i is not Omega, the open set G_i intersects Omega: otherwise Omega subset closure(D_i), whence K=closure(Omega) subset closure(D_i), and regular openness gives D_i=Omega. On the nonempty intersection the actual U_i is not identically zero, by connectedness of G_i, analyticity, and its plane asymptotics.

Use D_i as anchor and any other member D_j. The boundary of E in G_i is in the zero set of U_i. The removed nonzero cells of U_i are all bounded, finitely many by the preceding proof. Their union agrees, off the zero set, with G_i intersect Omega. Section 3 of that proof shows that U_i restricted to each such cell, extended by zero, belongs to H_0^1 of that cell and has Helmholtz energy identity. Extend these functions to H_0^1(Omega) and sum over the finitely many disjoint cells. The resulting function is precisely z_i=1_(G_i intersect Omega)U_i almost everywhere. Supports and gradients of distinct summands are disjoint almost everywhere, so the energy identities sum to

 ||grad z_i||_2^2=k^2 ||z_i||_2^2.

We have established nonzero z_i in H_0^1(Omega). We have not asserted that its zero extension solves Helmholtz across boundary(D_i). That extension in general has a surface source there.

## Lemma B: compactness of the actual normalized restrictions

Set f_i=z_i/||z_i||_2. Then ||f_i||_2=1 and ||grad f_i||_2=k. Since Omega is contained in a fixed cube Q=(-L,L)^3, zero extension embeds H_0^1(Omega) isometrically into H_0^1(Q). The normalized product sine functions on Q form an orthonormal L^2 basis, with positive eigenvalues lambda_n=pi^2(n_1^2+n_2^2+n_3^2)/(4L^2), n_j>=1. Their gradient Parseval identity follows first for finite sums and then by density in H_0^1(Q). Thus every f_i has squared coefficient tail above eigenvalue Lambda at most k^2/Lambda. The finite-dimensional coefficient heads are bounded. Diagonal subselection therefore produces a strong L^2-convergent subsequence, and its limit has norm one.

The functions also have bounded H_0^1(Omega) norm. Weak subselection in that Hilbert space gives the same limit (by the strong L^2 convergence), still in H_0^1(Omega), with gradient norm at most k by weak lower semicontinuity. This proves the claimed compactness, with no regularity of boundary(Omega) required. It provides no weak limit equation free of the inner boundary sources.

## Lemma C: exact overlap and a Fourier concentration inequality

In the preceding subsequence take an infinite tail such that ||f_i-f_j||_2<1/2 for all i!=j. Let A_i=G_i intersect Omega. The common exterior G_i intersect G_j has one unbounded component E; its other components form H_ij. It follows that A_i intersect A_j=H_ij. In detail, any other component is disjoint from E and lies in K; since it is open it lies in Omega. Conversely any point of the overlap belongs to the common exterior but not E, so is in such a bounded component. There is no missing component at infinity, since both obstacles lie in B_R.

The zero extensions satisfy f_j=0 almost everywhere outside A_j and f_i=0 almost everywhere outside A_i. Therefore

 integral_(A_i minus A_j) |f_i|^2 <= ||f_i-f_j||_2^2 <1/4,
 integral_(H_ij) |f_i|^2 >3/4.                         (2)

For completeness, the Fourier estimate on this ACTUAL f_i needs only its normalization and energy, which were proved above. For any such f, write f=f_<+f_> by the unitary Fourier cutoff |xi|<=2k. Cauchy--Schwarz in Fourier space and Plancherel give

 ||f_<||_infinity^2 <= (2pi)^(-3) |B_(2k)| ||fhat||_2^2
                    =(2k)^3/(6pi^2),
 ||f_>||_2^2 <=(2k)^(-2) ||grad f||_2^2=1/4.

For any measurable H of finite volume, the pointwise inequality |a+b|^2<=2|a|^2+2|b|^2 consequently gives

 integral_H |f|^2 <= 8 k^3 |H|/(3pi^2)+1/2.           (3)

Use (2) and (3) with H=H_ij. Rearrangement yields |H_ij|>3pi^2/(32k^3), simultaneously for every distinct pair of this tail.

## Lemma D: actual disjoint exterior openings on the same hull

Define O_i=boundary(K) intersect G_i. It is relatively open since G_i is open. To prove nonemptiness, choose a point of the nonempty G_i intersect Omega and a continuous path in the connected open G_i from it to a point outside B_R. The path must meet boundary(K); its point of crossing still lies in G_i. Thus O_i is nonempty.

If x belonged to O_i intersect O_j, a sufficiently small ball about x would lie in G_i intersect G_j and would meet E, since x is on its boundary. Connectedness of the ball would put x in the same unbounded component E, a contradiction. Thus the openings are pairwise disjoint.

For x in O_i choose j!=i. Section 4 of the carrying proof, with D_i as anchor, gives x in boundary(D_j), while x is in G_i. In a small boundary chart of the smooth D_j entirely contained in G_i, its exterior half-chart is connected and meets E; hence that half-chart lies in E. Conversely E is disjoint from closure(D_j). It follows that boundary(K) agrees locally with the smooth boundary(D_j) at x. Consequently each O_i is a nonempty relatively open smooth surface patch (possibly with more than one component), and has positive surface area.

Fix any pair, say 1 and 2. As proved in Lemma A, boundary(K)=boundary(E) is contained in boundary(D_1) union boundary(D_2). These two compact C-infinity surfaces have finite two-dimensional Hausdorff measure. Thus boundary(K) has finite surface area. The O_i are disjoint measurable subsets of that surface; their positive areas sum to at most its total area. For every epsilon>0 only finitely many of them can have area>=epsilon. Hence area(O_i) tends to zero, also after the subselections in Lemmas B--C.

Finally, U_i is defined and analytic in a full neighborhood of every point of O_i, because O_i subset G_i. It equals the common exterior field on the E side. At the opening U_i=0 by boundary equality with U_j, and its normal derivative from the inner side matches that of the common exterior field by its smooth continuation across the patch. All Cauchy data here are the actual ones; they have not been prescribed or replaced. A single unproved area/trace estimate is not inferred from these identities. This proves part (iv).

## Final theorem: exact statement and limitations

Lemmas A--D together with the reproduced finite-menu statement and proof establish parts (i)--(iv) of S2b.md for an arbitrary infinite SAME-PLANE physical fiber. If every pair in a given same-data class instead has bounded-common-exterior volume at most 3pi^2/(32k^3), infinitude would contradict (iii), so that class is finite.

This proof does not produce an infinite fiber or exclude the allowed macroscopic-cavity alternative. It does not identify any two fields on a bounded common-exterior cavity, and does not discard the sources introduced by zero extension. It proves a full-class necessary physical configuration for infinitude and a conditional finiteness consequence. Even unconditional finiteness would not itself prove original uniqueness. No original success is claimed.
