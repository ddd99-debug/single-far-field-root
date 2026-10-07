from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
put('ATTACK.md',r'''# Executed downstream tests of the finite-menu route

This is phase008 author research, separate from the frozen req1. S1/P supplies the finite menu and infinite homogeneous filled-hull reduction. Its actual verifier is still pending when this draft is written. No assertion below uses a PASS as a premise.

## 1. Why an exterior code does not yet identify an obstacle

For an actual competitor D and anchor A, let E be their unbounded common exterior and let H be the union of their bounded common-exterior components. Up to their smooth measure-zero boundaries,

 G_A minus closure(E) = (D minus closure(A)) union H.

These are disjoint in measure. The left side is coded by finitely many actual nonzero cells of U_A. It is a FILLED difference: the cavity term cannot be discarded. The equality of U_A and U_D has only been proved on E. In H their two Helmholtz solutions need not be identified by that argument. Repeating unique continuation on a disconnected overlap simply repeats the missing premise. I did not construct a physical example with unequal branches; the inference is unsupported, not refuted for actual same-plane pairs.

Even if H is empty for one pair, a fixed anchor's code may contain many smaller obstacles: if D subset A, the code is empty and E=G_A for all such D. Thus a code is not universally an obstacle label. The finite upper-fiber theorem bypasses this ambiguity only because E=G_D when A subset D.

## 2. Finite inner anchors are not obtained by descent alone

A finite list of actual same-data anchors below every competitor would finish finiteness using S1(3). I tested the obvious descent argument. Strictly nested equal-data differences have positive eigenvolume, so within a containing ball descent cannot pass through arbitrarily many strict inclusions. It can reach minimal physical members. This gives no bound on how many minimal members exist: neither intersection of two admissible obstacles nor their filled union has been proved to remain an admissible same-data member. Intersection can change connectivity or produce corners; filling gives a known exterior field but a possibly nonsmooth boundary. No smoothing preserving the complete exact plane/outgoing field has been constructed. Abstract poset examples are not used as physical countermodels or proof of failure.

The useful replacement for this failed counting step is the ACTUAL homogeneous-family construction in S1(4). It gives one fixed filled hull for every pair in a hypothetical infinite subfamily. I then tested that family using actual field energy rather than inventing an arbitrary load.

## 3. Normalized actual fields on the fixed hull

Let D_i be the homogeneous subfamily and E its common unbounded exterior. Write K=R^3 minus E and Omega=int(K). This is one bounded regular closed hull, with boundary contained in the union of the two smooth obstacle boundaries for any fixed pair. Each D_i is contained in Omega. Except possibly one member equal to Omega, G_i intersects Omega in a nonempty open set. The physical U_i is nonzero there by unique continuation and plane asymptotics.

Define z_i=U_i on G_i intersect Omega and zero on D_i and outside Omega. The region removed from G_i to form E is a union of bounded components of the ACTUAL nonzero set of U_i, modulo its zero set. The modulus cutoff proof in P makes each restricted component H_0^1, including all critical zeros. There are finitely many such components. Therefore z_i belongs to H_0^1(Omega), is nonzero, and

 integral |grad z_i|^2 = k^2 integral |z_i|^2.

Normalize f_i=z_i/||z_i||_2. All functions have norm 1 and gradient norm k. Their zero extensions belong to H_0^1 of a fixed cube containing B_R. Expanding in the cube's product sine basis gives a uniform tail bound k^2/Lambda above eigenvalue Lambda. Each finite head lies in a finite-dimensional bounded set. A diagonal argument gives an L^2-convergent subsequence. The limit has norm 1 and is in H_0^1(Omega), with energy at most k^2 by weak lower semicontinuity. We have NOT proved that it satisfies Helmholtz on all of Omega: zero extension across the moving inner obstacle carries a normal-derivative surface source.

## 4. The actual cavity-volume consequence

Pass to an infinite tail of that convergent subsequence on which ||f_i-f_j||_2<1/2 for every i!=j. Let H_ij be the union of bounded components of G_i intersect G_j. Because its unbounded component is E, the overlap of the nonzero supports of f_i and f_j is contained in H_ij. Thus

 integral_(H_ij) |f_i|^2 > 3/4.

For ANY normalized H^1 zero extension f with ||grad f||_2=k, split its unitary Fourier transform at |xi|=2k. The low part has pointwise square at most (2k)^3/(6pi^2), by Cauchy--Schwarz. The high part has L^2 square at most 1/4. For a measurable set H,

 integral_H |f|^2 <= 2 |H| (2k)^3/(6pi^2) + 2(1/4)
                 = 8 k^3 |H|/(3pi^2)+1/2.

Consequently EVERY pair in the chosen infinite subfamily satisfies

 |H_ij| > 3pi^2/(32 k^3).

This is a necessary condition on ACTUAL physical pairs in any infinite same-plane fiber. It excludes an infinite fiber all of whose pairwise common exteriors are connected, and more generally one with all pairwise bounded-overlap volumes at most that threshold. It says total bounded-cavity volume, not the volume of one selected cavity. It is not a hypothetical example and does not import the arbitrary perforated-domain comparison from C015.

## 5. Attempt to close the remaining physical step

I tested whether the nonzero compact limit forces a contradiction with the exterior plane. It does not follow: f_i are normalized INTERIOR restrictions, and their normalization factors ||z_i||_2 are not bounded above or below by the argument. Their common exterior field is deleted when defining z_i. On Omega their equations include the actual moving obstacle's boundary source, so the nonzero weak limit is not an entire outgoing field and is not an already established source-free eigenfunction. Applying Rellich to this compactly supported limit would silently remove that source.

I also tested transferring Liu--Zou's flat reflection step to these actual smooth walls. If T is reflection in normal coordinates across a smooth wall, then for a Helmholtz solution u

 (Delta+k^2)(u composed with T)
 = Hess u(T):(DT DT^T-I)+grad u(T) dot Delta T.

For a plane, T is a Euclidean isometry and both defects vanish. For a curved normal reflection, on the wall DT is orthogonal but Delta T=-2 H nu, where H=div nu is the sum of principal curvatures. At a regular Dirichlet point the remaining defect is -2 H partial_nu u. Thus the flat transport step does not provide a Helmholtz continuation for the actual curved field. No original no-go is inferred: another continuation mechanism could exist, and no claim is made that this reflection is the only one.

The researched first open implication of this route is exclusion (or exact realization) of the homogeneous actual same-data class with macroscopic bounded common-exterior cavities and the above normalized-field concentration. The new estimates do not exclude it. They narrow an infinite-fiber degeneration to a concrete actual geometry/PDE configuration, rather than obtaining compactness of the obstacles. A finite fiber would still leave the original two-member uniqueness question.

The full first-field affine/exponential-gap constructions from phase007 remain unexcluded. Their fixed-nonzero-parameter entire incidence is neither repaired nor disproved here. The original fixed k,d, coefficient-one plane, whole boundaries and outgoing conditions remain unchanged.
''')
put('S2.md',r'''# A macroscopic cavity condition for an infinite actual plane-wave fiber

Fix the original k>0,d and coefficient-one plane incidence, and the complete admissible smooth sound-soft obstacle class with connected exteriors. Let H be any infinite class of DISTINCT admissible obstacles having one and the same full complex far field. Then H has an infinite subfamily D_1,D_2,... and one fixed unbounded regular open set E such that:

(i) For every i!=j, E is the unbounded component of G_i intersect G_j. Its compact regular closed complement K is the filled union of each pair. All physical total fields coincide on E.

(ii) Write Omega=int(K). After discarding at most one member, the actual restrictions z_i=1_(G_i intersect Omega) U_i, extended by zero, are nonzero members of H_0^1(Omega) and have integral |grad z_i|^2=k^2 integral |z_i|^2. After normalization f_i=z_i/||z_i||_2 and subselection, f_i converge strongly in L^2 and weakly in H_0^1 to a nonzero norm-one limit with energy at most k^2. No source-free Helmholtz equation for this zero-extended limit is asserted.

(iii) If H_ij is the union of ALL bounded connected components of G_i intersect G_j, the subfamily can be chosen so that, for EVERY i!=j,

 volume(H_ij) > 3 pi^2/(32 k^3).

In particular any same-data class for which all pairwise bounded-common-exterior volumes are at most that number is finite. This is an actual-field necessary condition for an infinite fiber, not a counterexample, and not a replacement uniqueness theorem under an added topology condition. Full-class uniqueness, full-fiber finiteness without that condition, and the original exact counterpair alternative remain unresolved.

The complete finite-menu theorem and proof used in deriving (i) are included in the submitted proof itself; no historical verifier verdict is a premise.
''')
proof=r'''# Proof of the macroscopic cavity condition

The complete carrying finite-menu proof is reproduced first. It assumes only the actual plane-wave sound-soft solutions, the original connected-exterior condition, and their common far field. No canonical dipole facts are needed.

'''+(p/'P.md').read_text(encoding='utf-8')+r'''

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

## Final theorem: exact statement and limitations

Lemmas A--C together with the reproduced finite-menu proof establish parts (i)--(iii) of S2.md for an arbitrary infinite SAME-PLANE physical fiber. If every pair in a given same-data class instead has bounded-common-exterior volume at most 3pi^2/(32k^3), infinitude would contradict (iii), so that class is finite.

This proof does not produce an infinite fiber or exclude the allowed macroscopic-cavity alternative. It does not identify any two fields on a bounded common-exterior cavity, and does not discard the sources introduced by zero extension. It proves a full-class necessary physical configuration for infinitude and a conditional finiteness consequence. Even unconditional finiteness would not itself prove original uniqueness. No original success is claimed.
'''
put('P2.md',proof)
put('req2.json',json.dumps({'statement':(p/'S2.md').read_text(encoding='utf-8'),'proof':proof},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'new_files':['ATTACK.md','S2.md','P2.md','req2.json'],'req1_unchanged':True,'req2_not_yet_submitted':True}))
