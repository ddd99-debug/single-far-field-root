Run_id: 20260908T165651Z_957a2d0c7a61. Statement: # Finite common exteriors and a finite generating outer envelope

Fix k>0 and d in S^2. An admissible obstacle is a bounded open subset D of R^3 with compact one-sided C-infinity boundary and connected exterior G_D=R^3\overline D; neither D nor its boundary must be connected. Its total field is U_D(x)=exp(ik x dot d)+u_D^s(x), solves (Delta+k^2)U_D=0 in G_D, vanishes on the entire boundary, and has outgoing scattered field. Use the same far-field normalization for all obstacles. Fix one such D_0 and let F be the family of all admissible obstacles with the same full complex far field as D_0 for this fixed coefficient-one incident plane wave.

There exist R>0 and L>R, depending on D_0 and its physical field, such that every H in F has closure contained in B_R. Put

M = #{(n_1,n_2,n_3) in {1,2,...}^3 : pi^2(n_1^2+n_2^2+n_3^2)/(4L^2) <= k^2}.

Then the following conclusions hold without any further restrictions on the obstacles.

(A) For every fixed D in F, there are at most 2^M different unbounded connected components E(D,H) of G_D intersect G_H as H runs through F. Equivalently, there are at most 2^M different filled unions R^3\overline{E(D,H)}. This includes crossing pairs and pairs having bounded common-exterior components.

(B) For every fixed D in F, at most 2^M members H of F contain D. Every subfamily of F totally ordered by inclusion has at most M+1 members.

(C) There are finitely many D_0,D_1,...,D_s in F, with s<=2^M, whose filled union K contains every member of F. More precisely, if E_* is the unbounded component of the intersection of their exteriors and K=R^3\overline E_*, then H subset K for every H in F. The set K is bounded and regular open, its exterior is E_*, and the common physical field on E_* has the same coefficient-one incident wave and outgoing far field and vanishes continuously on the entire boundary of K. No assertion that K has smooth or Lipschitz boundary is made, so K is not asserted to be an original admissible obstacle.

These statements do not assert finiteness or uniqueness of the unrestricted family F and do not construct a distinct physical same-data pair.
. Proof:
# A global finite-envelope reduction for the original physical class

RH_MODE=RETHLAS_ONLY. Problem_id=relay001/main. Continuation=005.
This is a complete candidate proof of the scoped theorem stated last, not a proof of the original uniqueness/counterexample alternative. All geometric and physical hypotheses used below are explicit. In particular, no equality on bounded components of a common exterior is assumed.

## Definitions and dependency boundary

An admissible obstacle A is a bounded open subset of R^3 with compact one-sided C-infinity boundary and connected exterior G_A=R^3\overline A. One-sided means that each boundary point has a smooth chart in which A is precisely one of the two open sides of a smooth graph. Such a set is regular open: A=int(overline A). Its exterior is also regular open. Components of A and of its boundary need not be connected to each other.

The physical field for the fixed k>0,d in S^2 is U_A=p+u_A^s, p(x)=exp(ik x dot d), with zero Dirichlet condition on all of partial A and outgoing u_A^s. It is smooth up to each boundary chart, real analytic in G_A, and its scattered part has the far-field expansion

u_A^s(r omega)=exp(ikr) F_A(omega)/r+O(r^(-2)), uniformly in omega.

Only these standard elementary properties of the smooth exterior Dirichlet problem, and its existence, are used as physical background. Below we recall the elementary separation-of-variables proof of the far-field uniqueness implication; we prove the real-nodal-domain and spectral estimates needed for the new argument. No finite dimensionality of the span of the physical fields, finite angular expansion, eigenvalue simplicity, geometric compactness, or symmetry is assumed.

The relevant primary source read in full during this continuation is Kow--Salo--Shahgholian, *On positivity sets for Helmholtz solutions*, paper_id=KSS2023, arXiv:2301.04965v2. Its Theorem 1.2 concerns a bounded Lipschitz domain with connected complement and volume at most that of the ball of radius j_{(n-2)/2,1}/k; for every compact E in that domain it constructs an entire Herglotz solution positive on E. Herglotz there means an integral of exp(ik x dot omega) against a smooth sphere density, not this problem's fixed single plane wave. Its proof uses a first-eigenvalue comparison and then Runge approximation, both read. That result is diagnostic only and is NOT imported into the proof. Here the physical field is kept fixed, and an explicit cube sine expansion supplies the finite dimension estimate directly. Thus no paper theorem or approximation changes the incident wave or supplies an unverified premise. The present proof does not depend on the continuation004 geometry theorem.

# Lemma 1: exterior matching and a common containing ball

## Statement

Let F be the family of admissible obstacles with the same full far field as a fixed D_0. For D,H in F, the fields U_D and U_H agree on E(D,H), the unbounded component of G_D intersect G_H. There is R>0 such that overline H is contained in B_R for every H in F. All their total fields agree outside B_R.

## Proof

The difference of the scattered fields is outgoing and solves Helmholtz outside a ball containing the two obstacles. It has zero far field. To recall why this forces it to vanish there, project the field on each spherical harmonic Y_lm on spheres of radius r. The coefficient satisfies

a_lm''+(2/r)a_lm'+(k^2-l(l+1)/r^2)a_lm=0.

The outgoing condition removes the incoming radial solution, so a_lm=c_lm h_l^(1)(kr). Its leading outgoing coefficient is c_lm(-i)^(l+1)/k, since h_l^(1)(kr)=(-i)^(l+1)exp(ikr)/(kr)+O(r^(-2)). Projecting the zero far field gives c_lm=0 for every l,m. Completeness of spherical harmonics gives a zero field on every sufficiently large sphere and hence outside the ball. Real analyticity and connectedness propagate equality through E(D,H). This proves precisely unbounded-component equality and no more.

For D_0 choose a>0 so that overline D_0 is contained in B_a and |u_{D_0}^s(x)|<1/2 for |x|>=a. Increase a if necessary. Thus |U_{D_0}|>1/2 there. For any H in F, suppose rho=max{|x|:x in overline H} is at least a. This maximum exists, and any maximizer q is a boundary point of H. For every t>1, tq is outside overline H and outside overline D_0; the outward ray joins infinity in the common exterior. Hence tq belongs to E(D_0,H), where the fields agree. As t decreases to 1, the smooth exterior trace of U_H is zero at q, whereas U_{D_0} is continuous and nonzero at q. This is a contradiction. Therefore overline H is contained in B_a for every H. Set R>a, leaving a uniform strict margin. The region outside B_R is connected and belongs to every E(D,H), so all total fields agree there. Empty obstacles, if allowed by the interpretation of the input, cause no difficulty: they are already contained in B_a and have connected exterior. QED.

# Lemma 2: a fixed-cube bound for localized nodal domains

## Statement

Let D be any admissible obstacle with overline D contained in B_R, and let v be a nonzero real solution of (Delta+k^2)v=0 in G_D, smooth up to its boundary with v=0 there. Fix L>R and Q=(-L,L)^3. Let O be any connected component of {x in G_D:v(x) != 0} which is contained in B_R. Define w_O=v on O and zero elsewhere in Q. Then w_O is a nonzero element of H_0^1(Q),

integral_Q |grad w_O|^2 = k^2 integral_Q |w_O|^2,

and different O give functions with disjoint supports up to their common zero sets, orthogonal both in L^2 and in the gradient inner product. There are at most M such components O, where

M=#{n in N_+^3: pi^2 |n|^2/(4L^2)<=k^2}.

No regularity of partial O is required.

## Proof

The function v has one strict sign on O. Reverse the sign for this paragraph if necessary. Extend v by zero into D locally near overline{B_R}. The extension V is continuous and locally Lipschitz: on the exterior side it is smooth up to the compact smooth boundary, its trace is zero, and in a boundary chart its value is a smooth defining function times a smooth function on the exterior side. Zero extension of the defining function's positive part is Lipschitz. A finite collection of charts and a compact interior cover give a uniform local Lipschitz bound on any slightly larger compact set. Also, V is zero on partial O. Indeed, a point of partial O in G_D has v=0, since a nonzero value would have a ball in the same component; points on partial D have zero trace. The closure of O is compact in Q because O is contained in B_R.

For epsilon>0 put w_epsilon=(v-epsilon)_+ on O and zero elsewhere. Its support is a compact subset of O: any limit point on partial O would have value zero, whereas values on this support have v>=epsilon. It is a Lipschitz function. One direct justification across partial O is that near any fixed boundary point continuity gives v<epsilon, so w_epsilon is locally identically zero; inside O it is a Lipschitz composition. It can therefore be approximated in H^1 by smooth compactly supported functions in O, by convolution on a neighborhood of its compact support. Thus w_epsilon belongs to H_0^1(O), and its zero extension belongs to H_0^1(Q). Its weak gradient is 1_{O intersect {v>epsilon}} grad v. Dominated convergence on the bounded set O, using bounded grad v, shows that these gradients converge in L^2 to 1_O grad v and w_epsilon converges in L^2 to w_O. Consequently w_O belongs to H_0^1(Q), with grad w_O=1_O grad v. The same construction also gives w_O in H_0^1(O).

Testing the Helmholtz weak equation in O against w_epsilon is legitimate by the compactly supported approximation just described. It gives

integral_{O intersect {v>epsilon}} |grad v|^2 = k^2 integral_O v(v-epsilon)_+.

Dominated convergence gives the asserted energy identity. The negative-sign case gives the same identity after replacing v by -v. Distinct open nodal domains are disjoint, and the gradient formulas give both kinds of orthogonality.

For completeness the dimension bound is elementary. The functions

phi_n(x)=L^(-3/2) product_{j=1}^3 sin(n_j pi(x_j+L)/(2L)), n in N_+^3,

form an orthonormal basis of L^2(Q). For f in H_0^1(Q), writing c_n=(f,phi_n), the sine-series identities are

||f||_2^2=sum_n |c_n|^2,
||grad f||_2^2=sum_n lambda_n |c_n|^2,
lambda_n=pi^2|n|^2/(4L^2).

These identities follow first for compactly supported smooth f by odd extension in each coordinate and Fourier-series Parseval, and then for all H_0^1(Q) by its defining H^1 density. In particular, any nonzero f orthogonal to all the finitely many phi_n with lambda_n<=k^2 has energy strictly greater than k^2||f||_2^2. If there were M+1 different O, their nonzero w_O would be independent, and their span would have energy exactly k^2 times squared L^2 norm for EVERY linear combination, by the two orthogonalities. Dimension counting gives a nonzero combination orthogonal to those M low modes, a contradiction. This also excludes an infinite collection, since it would contain M+1 members. QED.

# Lemma 3: nodal-domain encoding of the entire common exterior

## Statement

Fix D in F and put v=Re U_D. List all connected components O_1,...,O_N of {v!=0} in G_D that are contained in B_R. Then N<=M. For every H in F, let E=E(D,H). Every nodal domain of v is either wholly contained in E or disjoint from E. Every one disjoint from E is among O_1,...,O_N. If I(H) is the set of these excluded indices, E is uniquely determined by I(H). Explicitly, let A_I be the union of ALL nodal domains of v other than the O_j with j in I. Then

E = int_{G_D}( closure_{G_D} A_{I(H)} ).

The statement includes all bounded common-exterior pockets; none are identified with E by continuation.

## Proof

The real function v is not identically zero. For example, along an unbounded sequence x=r d with kr an integer multiple of 2pi, Re U_D(x)=1+O(1/r). It is real analytic on connected G_D, so its zero set has empty interior: zero on an open ball would, by its convergent analytic expansions and connected continuation, force v=0 everywhere. Lemma 2 gives N<=M.

Consider q in partial E intersect G_D. Since E is a component of the open set G_D intersect G_H, any boundary point lying in G_D must lie on partial H. To check this without assuming anything about pockets, a point in G_H would have a sufficiently small connected ball contained in G_D intersect G_H; if the ball meets E it lies in the same component, making q interior to E. A point in H could not be a limit of E. Thus q is on partial H. Since U_D=U_H on E, continuity of U_D through q in G_D and the zero exterior trace of U_H give U_D(q)=0. Hence v=0 on partial E intersect G_D.

If a nodal domain O met both E and its complement, a path inside O between the two points would meet partial E intersect G_D. Such a path exists because an open connected subset of Euclidean space is path connected. This contradicts v!=0 on O. Thus O is wholly in E or disjoint from E. The whole region {|x|>=R} lies in E, so a disjoint O is contained in B_R and occurs in the finite list.

It remains important to justify that zero sets or hidden pockets cannot permit several different E with the same nodal selection. We show that E is regular open RELATIVE to G_D. Suppose q belongs to the relative boundary of E. The preceding argument puts q on partial H. Take a ball about q with closure in G_D and small enough for a one-sided boundary chart of H. The portion of G_H in that chart is a connected half-neighborhood. It meets E and hence lies in E. The portion of H is nonempty open in every neighborhood of q and is disjoint from the closure of E. Thus q cannot belong to int_{G_D}(closure_{G_D} E). Points of G_D outside closure E cannot belong to that interior either. As E itself is open, this proves

E=int_{G_D}(closure_{G_D} E).

In the regular-open step it suffices to choose a graph box instead of a Euclidean ball if desired; the exterior half of such a box is connected. All claims are local in G_D, so intersection points on partial D are not being passed through.

By the nodal-domain dichotomy, A_{I(H)}=E intersect {v!=0}. The zero set of v has empty interior, so this set is dense in E. Therefore its relative closure equals the relative closure of E. The reconstruction formula follows from relative regular-openness. This proves injectivity of H's common-exterior geometry into a subset of the finite power set, without proving injectivity of H itself. QED.

# Lemma 4: filled finite unions and the finite generating property

## Statement

For any finite list of members A_0,...,A_s of F, let O be the unbounded component of the intersection of their exteriors, and let K=R^3\overline O. Then O is regular open, K is bounded regular open, G_K=O, and every A_j is contained in K. The fields U_{A_j} agree on O, and their common restriction vanishes continuously on partial O=partial K. There is a finite such list, with A_0=D_0 and s<=2^M, for which K contains every member of F.

## Proof

Write C=union_j overline A_j. Then the common exterior is R^3\C and contains the outside of B_R. It has exactly one unbounded component O. Any boundary point q of O must belong to C; otherwise a small connected ball in R^3\C meeting O would put q inside O. It cannot belong to the interior of any A_j because that interior is disjoint from O. Therefore q belongs to partial A_j for at least one j. Every neighborhood of q contains an open piece of A_j, disjoint from closure O. This proves that no boundary point of O is in int(overline O), hence O is regular open.

For any regular open set O, its regular complement K=R^3\overline O is regular open and satisfies R^3\overline K=int(overline O)=O. This follows directly by taking complements in closure/int identities. It also gives partial K=partial O. In this case K is bounded because O contains the outside of B_R. Every open A_j is disjoint from O, and consequently is contained in int(R^3\O)=K.

The set O is contained in E(A_i,A_j) for each pair, since it is connected, unbounded, and contained in both exteriors. Thus all physical fields agree on O by Lemma 1. At q in partial O choose A_j with q in partial A_j. On O the common field is U_{A_j}, which approaches zero as x tends to q within O. This also establishes continuity at every boundary point for the zero boundary extension: for a sequence of points approaching q it is enough to use this one fixed field U_{A_j}, smooth up to q on its exterior. All the fields retain their coefficient-one p and outgoing scattered term upon restriction to O. No boundary smoothness or solvability theorem for K is invoked.

For the final assertion apply Lemma 3 with the reference D_0. There are at most 2^M different E(D_0,H). Choose one representative D_j in F for each value attained, and include D_0 as A_0. Form O=E_* and K as above using this finite list. For any H in F, one representative has E(D_0,H)=E(D_0,D_j). Since E_* is connected, unbounded, and contained in G_{D_0} intersect G_{D_j}, it is contained in E(D_0,D_j), and so is disjoint from H. As H is open this implies H subset int(R^3\E_*)=K. This is a finite generating outer envelope for the entire original family, regardless of crossings or bounded pockets. QED.

# Theorem: finite common exteriors and a finite generating outer envelope

## Statement

Fix k>0 and d in S^2. An admissible obstacle is a bounded open subset D of R^3 with compact one-sided C-infinity boundary and connected exterior G_D=R^3\overline D; neither D nor its boundary must be connected. Its total field is U_D(x)=exp(ik x dot d)+u_D^s(x), solves (Delta+k^2)U_D=0 in G_D, vanishes on the entire boundary, and has outgoing scattered field. Use the same far-field normalization for all obstacles. Fix one such D_0 and let F be the family of all admissible obstacles with the same full complex far field as D_0 for this fixed coefficient-one incident plane wave.

There exist R>0 and L>R, depending on D_0 and its physical field, such that every H in F has closure contained in B_R. Put

M = #{(n_1,n_2,n_3) in {1,2,...}^3 : pi^2(n_1^2+n_2^2+n_3^2)/(4L^2) <= k^2}.

Then the following conclusions hold without any further restrictions on the obstacles.

(A) For every fixed D in F, there are at most 2^M different unbounded connected components E(D,H) of G_D intersect G_H as H runs through F. Equivalently, there are at most 2^M different filled unions R^3\overline{E(D,H)}. This includes crossing pairs and pairs having bounded common-exterior components.

(B) For every fixed D in F, at most 2^M members H of F contain D. Every subfamily of F totally ordered by inclusion has at most M+1 members.

(C) There are finitely many D_0,D_1,...,D_s in F, with s<=2^M, whose filled union K contains every member of F. More precisely, if E_* is the unbounded component of the intersection of their exteriors and K=R^3\overline E_*, then H subset K for every H in F. The set K is bounded and regular open, its exterior is E_*, and the common physical field on E_* has the same coefficient-one incident wave and outgoing far field and vanishes continuously on the entire boundary of K. No assertion that K has smooth or Lipschitz boundary is made, so K is not asserted to be an original admissible obstacle.

These statements do not assert finiteness or uniqueness of the unrestricted family F and do not construct a distinct physical same-data pair.

## Proof

Choose the common R from Lemma 1 and any fixed L>R. The same cube and same M work for every reference D in F. Lemma 3 proves (A). The filled-union formulation is equivalent because E is regular open globally by the finite-union argument in Lemma 4, so E is recovered as the exterior of its filled union.

If D subset H, then G_H subset G_D and G_H is connected. Thus E(D,H)=G_H. The exterior of a one-sided smooth open obstacle determines it exactly by H=R^3\overline{G_H}. Therefore the bound in (A) gives the first assertion in (B).

For the chain bound, take any finite strictly increasing chain H_0 subsetneq H_1 subsetneq ... subsetneq H_t in F. Use H_0 as the reference in Lemma 3 and keep the same cube. There are N<=M localized real nodal domains. As the H_j increase, their exteriors strictly decrease, and their excluded index sets I(H_j) increase. Strictness of the exteriors follows from regular openness: distinct nested one-sided smooth obstacles have distinct exteriors. By the reconstruction formula strictness of the exterior inclusion forces strictness of the finite index-set inclusion. Hence there can be at most N strict steps, giving t+1<=N+1<=M+1. This bounds any totally ordered subfamily, finite or infinite, because any M+2 distinct members of a total order could be sorted into such a finite chain. No smallest member of an infinite subfamily is assumed.

Finally Lemma 4 proves all of (C). QED.

## Scope limitations and first open implication

This is a global implication for all competitors in the unchanged original class. It improves an unrestricted countability description to a finite list of exposed filled unions relative to any chosen competitor, and gives one finite generated outer envelope and a uniform inclusion-chain bound. It does not identify different smooth obstacles that realize the same envelope. In particular, E(D,H)=G_D for all same-data H contained in D, so this datum cannot distinguish such H. In crossing cases hidden geometry can also remain behind the fixed exposed boundary. The first open implication for the original goal is: rule out, or exactly realize with the prescribed physical field, distinct admissible fillings behind the finitely many possible exposed envelopes. Finiteness of the envelope list does not imply it has only one member, nor that one member has only one admissible filling.

## Reproducibility

The proof is symbolic and contains no numerical premise. Check Lemma 2 by the displayed compact truncations and the explicit cube sine basis; check the reconstruction formula in Lemma 3 using relative, not ambient, closure and interior. Recompute M for any supplied k,L by counting positive integer triples with the displayed eigenvalue bound; an M value is not needed for the abstract theorem. The complete statement and this complete proof are preserved as the exact fresh native verification input alongside the raw service response. Any verified copy is scoped to this directory and is not the original global blueprint_verified.md.


Use AGENTS.md to verify the above proof for the statement.