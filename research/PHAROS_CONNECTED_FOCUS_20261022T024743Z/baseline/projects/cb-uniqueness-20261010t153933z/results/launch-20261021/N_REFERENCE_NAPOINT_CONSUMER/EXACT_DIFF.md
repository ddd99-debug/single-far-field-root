# Exact old/new identity and full author-text diff

Worker stage11a, round19. **AUTHOR_UNVERIFIED.**
This file compares two separate complete packets. It does not edit or
invalidate the old packet or its GM entry.

Old root:
results/launch-20261021/N_ANALYTIC_REFERENCE_NONANALYTIC_WALL_CONSUMER/
(GM 4c9cf63b1dd80c8e).

New root:
results/launch-20261021/N_REFERENCE_NAPOINT_CONSUMER/.

The table hashes actual complete file bytes, including final newlines.
The unified diffs below are unabridged for the five author documents,
the active external-reference list, and the added native-dependency
record. They were produced by diff -u with stable old/new labels.
Only the new directory is written. Publication/GM evidence metadata
are separate records and are bound by the new SHA256SUMS.

| Relative file | Preserved old SHA-256 | New SHA-256 |
| --- | --- | --- |
| STATEMENT.md | 693055444c9170f0e5252631f516829ade9bfd3b10395f557d4055cffe22b83b | 7c32b11382fd5c176929c8cc9f01f3c16052e27bf6a32d9a1d3bbaef03dbebdc |
| PROOF.md | ab6740ffaf543046b8c15392e21363fe8d656b0bdb28ee35ee527d4f4a38327a | d9ad9d89dabab21f638a1603e25efd0a9e147b83e5f575e47f7841934b2afd2f |
| RESULT.md | c503d6226b202831925410f88f2e0ea6b23c594dc907033aee89f9c1eb2c3050 | 9a26ae0fb1b256fefa9f47cd6be0f4c588c2f833b011fe727f76071d3be4501e |
| SOURCE_SCOPE.md | d1941337f01b4ebe950b088537340da7d1bd2bff7b73ddc24863a4f59ec63970 | ef4a59543dbaa7ea74447ad5486705d0d422999abd0a21a6f1f4947cdf6f84ea |
| CHANGE_NOTE.md | 7285861789c81b6f819530655318d8f76d14ffcaa019702725b7a56707c7e520 | 22ff0d3cc7847c828b7d173ab31d68cc2ce6480aa3dc27bc897b0c597c8027a3 |
| EXTERNAL_REFS.json | c5ec246323730c60a5532c3a78f78b804962cec1d417c52f42740a5d04b02031 | d368ee81668e87ad10cc8ef1f6b241737355e21f28b204045b297ee7cccae8e1 |
| NATIVE_DEPENDENCIES.json | not present | c68efd73de0721ca649df6ea4caff28038671e47d209e569b8e5c8204367c1b4 |

The old CAPACITY_DEPENDENCY.json remains unchanged in the old packet
(SHA-256 82f20a4049ed40336db0a2f1cd0ce8a13cec03fb981b927459def1d3b97fae26).
It is not relabelled or carried as a freshly read receipt. The new
NATIVE_DEPENDENCIES.json explicitly lists both direct accepted inputs,
their distinct read scopes, and e069's transitive role.

## Unchanged exact mathematical blocks and source identity checks

- The entire embedded stage11b8 proof is exactly 509 lines and matches
  both the old embedded proof and the complete copied source file,
  SHA-256 e60d8f5610a4693b5f49971f7ce15e6ca704c9ca20c5d315a90a8d7d74ad7c57.
- The full C142 C0–C4 block is exactly 45 lines and matches the old
  block and original criterion lines 7–51. The full criterion remains
  80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7.
- The entire sphere-input section, from its heading through P1/P2
  and original source attribution, is byte-identical to the old section.
- diff -rq found no differences in any sources/b8/ or sources/C142/
  file. HNS source files remain in the old packet for historical use.
- The old complete 20-file SHA256SUMS manifest passes.
- Exact native raw statement values, without JSON wrappers or added
  terminal LF, have hashes:
  788781237016f43a =
  a5edb1cc61c3ca6b40df7eea66c233ba89994284191b325dc5284139eeefe61c;
  9777c4cd61c4e2fd =
  0e04d78ddc62a0dbc359e99d451ae2a11ac0c0f326a9b2f275eeee1b74b98e89.
  JSON-decoded saved statements equal the native API fields exactly.
- The saved completed sub56 review and sub58 source note compare
  exactly to the supplied public files. The reader's result applies
  to the preserved old bytes, not the new version.

## Concrete review issue addressed

The completed review found no carrying gap in the old NA-patch proof.
It identified an available accepted replacement: 9777 conclusion 1.
The old statement/proof/source-ledger sentences treating single-point
exclusion as outside that packet's HNS source scope are removed from
the active argument. The new text explicitly attributes the stronger
exit to the inherited accepted node, maps inner B/outer D, and leaves
the b8 bridge AUTHOR_UNVERIFIED. The changes are exposed below,
including the removal of HNS and separate e069 from the direct
logical dependency list. This is not a renamed unproved wall claim.

## STATEMENT.md

```diff
--- old/STATEMENT.md
+++ new/STATEMENT.md
@@ -1,14 +1,18 @@
-# One-body capacity uniqueness with an independent reference and a nonanalytic wall patch
+# One-body capacity uniqueness with an independent reference and a nonanalytic wall point
 
-Worker stage11a, continuation round18. Execution backend: PHAROS.
+Worker stage11a, continuation round19. Execution backend: PHAROS.
 **AUTHOR_UNVERIFIED — complete integrated consumer.**
 
-The complete native capacity statement was retrieved during this round:
-**fact_id 788781237016f43a**, with its exact T1/T2/T3 and retained
-P1/P2 premises. This packet supplies the complete new reference bridge
-internally and the actual-domain geometric exit. Its new conclusions
-remain author-unverified; the accepted capacity proof is not copied,
-reproved, modified, or resubmitted.
+The direct accepted predecessors are **788781237016f43a** (the exact
+T1/T2/T3 capacity interfaces, including sphere P1/P2) and
+**9777c4cd61c4e2fd** (the first assertion of conclusion 1: the entire
+outer wall of the original strictly nested matched CB pair is real
+analytic). Their native statements were retrieved; all of the former
+and the complete assumptions and first conclusion of the latter were
+read. The stronger wall exit is inherited. This packet reproduces the
+complete new C142 weak-reference bridge internally and remains
+author-unverified until one whole native gate. Neither accepted proof
+is copied, reproved, modified, or resubmitted.
 
 ## Fixed physical data and comparison class
 
@@ -66,17 +70,21 @@
 \]
 No regularity or simplicity condition on the complex zeros is added.
 
-A relatively open part of a smooth embedded wall is *real analytic*
-when locally it equals a regular level set of a real-valued real
-analytic function on an ambient open neighborhood. Define
-\[
- \exists\,\varnothing\ne\Pi\subset\partial D
- \text{ relatively open such that no nonempty relatively open }
- \Pi'\subset\Pi\text{ is a real analytic hypersurface patch}.
- \tag{NA-patch}
-\]
-This condition concerns the actual known \(D\), not \(A_0\) or \(B\).
-It is stronger than the presence of a single nonanalytic point.
+The full wall \(\partial D\) has a *real analytic embedded hypersurface
+germ* at \(x_0\in\partial D\) if there are an ambient open neighborhood
+\(V\) of \(x_0\) and a real-valued real analytic function \(f\) on \(V\)
+with \(df(x_0)\ne0\) such that
+\(\partial D\cap V=\{x\in V:f(x)=0\}\).
+Define
+\[
+ \exists\,x_0\in\partial D:\quad
+ \partial D\text{ does not have a real analytic embedded
+ hypersurface germ at }x_0. \tag{NA-point}
+\]
+This is a property of the actual known \(D\)'s embedded full wall.
+It is not a condition on \(A_0\) or \(B\), and a nonanalytic choice
+of parametrization does not establish it. No assumption is made
+that a specified point is a regular zero of the physical field.
 
 ## Precise interfaces of accepted capacity fact 788781237016f43a
 
@@ -108,7 +116,7 @@
 * **T2.** If also \(\lambda_2(A_0)>k^2\), a possibly smaller
   \(\varepsilon_{\rm full}(A_0,k,d,R)>0\) makes
   \(\mathcal F_{k,d}(D)=\{D\}\) for every such \(D\), without
-  (NA-patch). Here \(\lambda_2\) is the second real Dirichlet
+  (NA-point). Here \(\lambda_2\) is the second real Dirichlet
   eigenvalue, counted with multiplicity.
 * **T3.** Under exactly the C139 P1/P2 below, every fixed ball
   \(A_0=B_a(c)\), with \(k,a>0\), satisfies (W); its full complex
@@ -254,15 +262,19 @@
 
 ## Geometric exit and integrated theorem
 
-The geometric step proved here, using native fact
-e069ec44db95bf21 and HNS2013 Theorem 2.2/Corollary 2.3, is:
-for any legal CB \(D\) satisfying (NA-patch), no legal CB \(B\)
-with \(\overline B\Subset D\) belongs to \(\mathcal F_{k,d}(D)\).
-It needs neither a reference nor a capacity assumption.
+The geometric exit is inherited from native fact
+**9777c4cd61c4e2fd**, conclusion 1, applied with inner obstacle
+\(D_-=B\) and outer obstacle \(D_+=D\): for any legal CB \(D\)
+satisfying (NA-point), no legal CB \(B\) with
+\(\overline B\Subset D\) belongs to \(\mathcal F_{k,d}(D)\).
+The accepted conclusion makes the entire original outer wall
+real analytic, including critical zeros, contradicting (NA-point).
+This exit needs neither a reference nor a capacity assumption.
+It uses no later source-lifting or radiation conclusion of that fact.
 
 **Main theorem with independent reference inputs.** Retain the physical
-data and invoke accepted fact 788781237016f43a at exactly the
-interfaces stated above.
+data and invoke accepted facts 788781237016f43a and
+9777c4cd61c4e2fd at exactly the interfaces stated above.
 
 1. **General independent weak reference.** For every fixed admissible
    \(A_0,k,d,R\) satisfying (W), there is
@@ -271,11 +283,11 @@
    \[
       \overline D\subset B_R,\qquad
       \operatorname{cap}_N(\overline{D\triangle A_0})
-            <\varepsilon_{\rm NA},\qquad D\text{ satisfies (NA-patch)}
+            <\varepsilon_{\rm NA},\qquad D\text{ satisfies (NA-point)}
    \]
    has \(\mathcal F_{k,d}(D)=\{D\}\).
    One may take \(\varepsilon_{\rm NA}=\varepsilon_{\rm out}\)
-   from T1, independent of the choice or size of the patch.
+   from T1, independent of the location of the nonanalytic point.
    There is no hypothesis \(\lambda_2(A_0)>k^2\).
 
 2. **C142 reference-input corollary.** For every fixed legal CB
@@ -285,11 +297,11 @@
    Thus for every enclosing \(R\), a positive
    \(\varepsilon_{\rm out}(K,k,d,R)\) gives the T1 conclusion for
    every legal \(D\) in that closed-symmetric-difference capacity
-   neighborhood. Without (NA-patch) this leaves precisely the
-   possibility \(\overline B\Subset D\). With (NA-patch), the full
+   neighborhood. Without (NA-point) this leaves precisely the
+   possibility \(\overline B\Subset D\). With (NA-point), the full
    fiber is singleton at the same radius. Alternatively, if
    \(\lambda_2(K)>k^2\), T2 gives the singleton fiber at its possibly
-   smaller radius without (NA-patch).
+   smaller radius without (NA-point).
 
 3. **Fixed-sphere consequence.** Under exactly P1/P2 and T3, for each
    fixed \(k,a>0\), \(d\in\mathbb S^2\), \(c\in\mathbb R^3\), and
@@ -299,11 +311,11 @@
    \[
       \operatorname{cap}_N(\overline{D\triangle B_a(c)})
                     <\varepsilon_{\rm sph,NA},
-      \qquad D\text{ satisfies (NA-patch)},
+      \qquad D\text{ satisfies (NA-point)},
    \]
    has \(\mathcal F_{k,d}(D)=\{D\}\).
    One may take the same \(\varepsilon_{\rm sph}\) supplied by T3.
-   The reference sphere is analytic; (NA-patch) belongs to the actual
+   The reference sphere is analytic; (NA-point) belongs to the actual
    \(D\). No spectral condition or uniformity across \(k,a\) is added.
 
 All competitor quantifiers range over the original smooth legal CB
```

## PROOF.md

```diff
--- old/PROOF.md
+++ new/PROOF.md
@@ -1,18 +1,22 @@
-# Proof of the reference-and-wall consumer
+# Proof of the reference-and-NA-point consumer
 
-Worker stage11a, round18. Execution backend: PHAROS.
-**AUTHOR_UNVERIFIED.** Native fact 788781237016f43a supplies the
-exact T1/T2/T3 capacity interfaces, with the sphere's explicit
-P1/P2 retained. Native fact e069ec44db95bf21 supplies actual
-field equality on the common unbounded exterior. Both complete
-native statements were read. The new consumer has no native verdict.
-
-The argument is ordered as follows. Part I supplies the entire new
-C142 reference bridge as internal mathematics. Part II records the
-published local analytic-zero theorem with its full definitions and
-actual source. Part III proves its applicability to the original
-strictly smaller matched competitor. Part IV consumes the precise
-accepted capacity interfaces.
+Worker stage11a, round19. Execution backend: PHAROS.
+**AUTHOR_UNVERIFIED.** Direct native predecessors:
+**788781237016f43a** for exact T1/T2/T3, retaining sphere P1/P2,
+and **9777c4cd61c4e2fd**, first assertion of conclusion 1, for
+analyticity of the entire original outer wall of a strictly nested
+matched CB pair. The latter includes critical zeros. Neither native
+proof is reproduced or reopened. The new C142 weak bridge remains
+internal author mathematics and this integrated packet has no
+native verdict.
+
+Part I retains the entire stage11b8 reference bridge. Part II states
+the exact accepted outer-wall input used. Part III checks its
+hypotheses for the smaller competitor and obtains the contradiction.
+Part IV applies the accepted capacity interfaces with their original
+radii and competitor quantifiers. The direct predecessor list has
+exactly the two IDs above. e069ec44db95bf21 remains a predecessor
+inside the accepted capacity fact; it is not separately invoked here.
 
 ## Part I. Complete internal C142 reference bridge, attributed to stage11b8
 
@@ -32,7 +36,9 @@
 
 The completed independent report
 control/launch-20261021/N_C142_WEAK_BRIDGE_INDEPENDENT_REVIEW.md was
-read in full. It reports no carrying gap under exactly C0–C4; it is
+read in full in round18. Its completed scope and byte binding were
+recalled through the completed integration review in this round.
+It reports no carrying gap under exactly C0–C4; it is
 ADVICE_ONLY. No mathematical step below relies on that opinion.
 The original proof's execution/status sentences retain their original
 local scope and do not purport to describe this larger consumer.
@@ -549,219 +555,99 @@
 the new argument above.
 <!-- END COMPLETE VERBATIM STAGE11B8 PROOF -->
 
-## Part II. Published analytic-zero input, with definitions and source
+## Part II. Inherited accepted whole-outer-wall analyticity
 
-The external paper is N. Honda, G. Nakamura, M. Sini,
-*Analytic extension and reconstruction of obstacles from few
-measurements for elliptic second order operators*,
-Mathematische Annalen **355** (2013), 401–427.
-The primary identifier is DOI:10.1007/s00208-012-0786-0;
-paper_id = DOI:10.1007/s00208-012-0786-0;
-theorem_id = Theorem 2.2 and Corollary 2.3;
-arXiv id = not supplied or assumed.
-The publication was received 2009-08-18, revised 2011-10-06,
-and published online 2012-02-04.
-The [official publication record](https://link.springer.com/article/10.1007/s00208-012-0786-0)
-identifies this version.
-
-The full literal original context, Theorem 2.2, Corollary 2.3,
-and **both complete proofs** on printed pp.405–407 are accessible in
-sources/HNS/PUBLISHED_PP405_407.txt. This is an exact extraction of
-lines 239–363 of the already supplied
-literature/papers/Honda_Nakamura_Sini_2013.txt.
-The complete primary publication remains at
-literature/papers/Honda_Nakamura_Sini_2013.pdf.
-No source-card paraphrase substitutes for these original pages.
-
-Here is the complete mathematical input in notation avoiding the
-C142 quadric \(Q\). Let \(\mathcal V\subset\mathbb R^n\) be an open
-ambient set, and \(Q_{\rm ell}(x,\partial_x)\) a second-order elliptic
-linear differential operator with real analytic coefficients there.
-The source permits complex-valued analytic functions and solutions.
-For a nonzero solution \(u\) of \(Q_{\rm ell}u=0\) define
-\[
- Z=\{x\in\mathcal V:u(x)=0\},\qquad
- Z^{\rm irr}=\{x\in\mathcal V:u(x)=0,\ \nabla u(x)=0\}.
- \tag{H1}
-\]
-HNS Theorem 2.2 states that the real analytic-set dimension of
-\(Z^{\rm irr}\) is at most \(n-2\).
-HNS Corollary 2.3 states that if \(S\) is a closed topological
-submanifold in \(\mathcal V\), of dimension \(n-1\), contained in \(Z\),
-then \(S\cap Z^{\rm irr}\) is nowhere dense in \(S\) and
-\(S\setminus Z^{\rm irr}\) is real analytic smooth.
-We apply these statements on a **connected** \(\mathcal V\) with
-\(u\not\equiv0\), so no zero component of an ambient open set is
-silently included.
-
-The source's Definition 2.1 uses the embedded meaning of analyticity:
-near a point of \(S\), there is a real analytic defining function
-with nonvanishing differential whose zero set equals \(S\).
-Its term "non-analytic" for a whole boundary means failure of this
-property at **every** boundary point. An arbitrary smooth
-parametrization that happens not to be analytic says nothing about
-this embedded property.
-
-For clarity about the proof being imported, Theorem 2.2 stratifies
-the analytic critical set locally finitely into analytic submanifolds.
-An \((n-1)\)-dimensional stratum would be noncharacteristic for the
-elliptic equation and would carry both zero solution and zero normal
-derivative. Analytic Cauchy uniqueness and connectedness would
-force the solution to vanish identically. Corollary 2.3 excludes an
-open part of the topological hypersurface from the lower-dimensional
-critical set, then uses a real component with nonzero gradient
-and the implicit-function/invariance-of-domain argument to identify
-the hypersurface with an analytic zero surface. These proofs were
-actually read from the publication; their stratification references
-are not asserted to have been independently reread here.
-
-The set (H1) uses the **entire complex gradient**. It is not the
-set where the real Jacobian of
-\((\operatorname{Re}u,\operatorname{Im}u)\) has rank less than two.
-Rank-one regular zero surfaces are allowed by HNS. This distinction
-is also why Part I needed the C142 regular-surface exclusion in
-addition to its independent derivative-rank argument.
-
-HNS Corollary 2.4 on p.407 is the resulting nonextension statement
-for a nowhere-analytic zero boundary. The global Theorem 2.12 on
-p.420 assumes **both** complete candidate boundaries are nowhere
-analytic and Lipschitz, with connected complete exteriors and the
-paper's common-background hypotheses. Its original statement is
-available in sources/HNS/PUBLISHED_GLOBAL_SCOPE_P420.txt and the
-project's existing page image. It is not applied here to arbitrary
-smooth \(B\). Only the local ambient-solution input just stated is
-used.
+The following is the precise assertion consumed from native fact
+**9777c4cd61c4e2fd**, conclusion 1.
 
-## Part III. The actual strictly smaller competitor is excluded
+Fix \(k>0\), \(d\in\mathbb S^2\), and the coefficient-one plane
+\(p(x)=e^{ikd\cdot x}\), before choosing obstacles. Let
+\(D_-\Subset D_+\) be nonempty bounded open subsets of
+\(\mathbb R^3\), with complete compact smooth embedded one-sided
+boundaries, such that their materials, complete boundaries and
+own exteriors \(G_\pm=\mathbb R^3\setminus\overline{D_\pm}\)
+are connected. Here \(D_-\Subset D_+\) means that
+\(\overline{D_-}\) is compactly contained in \(D_+\).
+Let \(U_\pm=p+s_\pm\) be the actual sound-soft total fields with
+outgoing \(s_\pm\), and suppose their complete complex far fields
+agree in the normalization
+\[
+ s_\pm(r\omega)=\frac{e^{ikr}}{4\pi r}F(\omega)+O(r^{-2})
+ \quad(\omega\in\mathbb S^2).
+\]
+Then the **entire original outer wall**
+\(\partial D_+\) is a real analytic embedded hypersurface.
+
+This is the first assertion of the fact's first conclusion.
+There is no nonvanishing-gradient assumption at a wall point,
+so the assertion includes critical zeros. No extra restriction
+on the auxiliary source \(h\), traces, or operators defined in
+that fact is needed for this geometric assertion. The rest of
+conclusion 1 and the later smooth-lifting, divisor, jet, and
+radiation conclusions are not used.
+
+The current verified-fact API supplied this accepted node, with
+predecessor ccec61f8b1a236b2. The frozen native statement retains
+an old author-candidate/no-submission header; that historical
+header does not change its accepted fact-graph status.
+The complete returned statement is saved without textual changes
+in sources/native/9777c4cd61c4e2fd.json.
+
+The completed source-recovery note
+literature/notes/N_smooth_nodal_hypersurface_analyticity_20261021.md
+and direction GM d0d13149966ebd8a identify Malgrange VI
+Proposition 3.11 and Example 3.11.2 as the classical source behind
+this stronger wall exit. They are provenance and navigation;
+the mathematical predecessor here is 9777c4cd61c4e2fd.
+No Malgrange or zero-hypersurface theorem is reproved or invoked
+as an additional external black box in this packet.
+
+HNS2013 supplied the weaker open-patch route in the preserved
+round18 packet. Its explicit critical-set/local-regular-wall
+statements are not the source of the present all-point assertion.
+The old HNS proof and excerpts remain available in that packet
+as historical comparison and are not premises of this proof.
 
-Fix any legal CB \(D\) satisfying (NA-patch). Suppose for
-contradiction that a legal CB \(B\) obeys
+## Part III. Applying the inherited exit to the original smaller pair
+
+Let \(D\) be any legal CB obstacle satisfying (NA-point), and
+suppose a legal CB obstacle \(B\) satisfies
 \[
  \overline B\Subset D,\qquad
- F_B(\omega;d,k)=F_D(\omega;d,k)\quad
-                    \text{for every }\omega\in\mathbb S^2.
- \tag{G1}
-\]
-At this stage neither a reference nor a capacity estimate is used.
-Both fields are the actual fields for the same original unit plane.
-
-### III.1. Exact domains and equality of the actual fields
-
-Since \(\overline B\subset D\), every point of
-\(G_D=\mathbb R^3\setminus\overline D\) belongs to \(G_B\), so
-\[
- G_D\cap G_B=G_D.
-\]
-The legal CB definition makes \(G_D\) connected and unbounded.
-Consequently the unbounded common-fluid component is exactly
-\(E(D,B)=G_D\). Native fact **e069ec44db95bf21**, Part 1,
-applied with original obstacles \(D,B\), the fixed \(p,k,d\), and
-the equal complete complex FF4 data in (G1), gives
-\[
- U_B=U_D\quad\text{on }G_D. \tag{G2}
-\]
-Part 3 of that same native statement explicitly records this
-domain identification in the strict-N case. No comparison on a
-hidden fluid component is being inferred.
-
-The sets \(\partial D\) and \(\overline B\) are disjoint compact
-sets, and
-\[
- \delta_B=\operatorname{dist}(\partial D,\overline B)>0.
- \tag{G3}
-\]
-Thus the open set
-\(\{x:\operatorname{dist}(x,\partial D)<\delta_B/2\}\)
-is contained in \(G_B\). In particular the **entire** known wall
-\(\partial D\) is an interior hypersurface in the domain of the
-actual \(U_B\).
-
-The constant-coefficient Helmholtz equation makes \(U_B\) real
-analytic on \(G_B\). One can see the analytic regularity locally
-by the harmonic lift
-\(V(x,t)=e^{kt}U_B(x)\):
-\((\Delta_x+\partial_t^2)V=0\). Interior harmonic regularity gives
-analytic real and imaginary components; restricting to \(t=0\)
-gives the assertion. There is no extension of \(U_D\) through
-its material here. \(U_B\) already exists on both sides of
-\(\partial D\).
-
-For every \(y\in\partial D\), choose a smooth exterior normal
-segment \(y+t\nu_D(y)\in G_D\) for sufficiently small \(t>0\).
-Smooth boundary regularity for the actual zero-Dirichlet field
-gives \(U_D(y+t\nu_D(y))\to0\). On this segment (G2) applies,
-and \(U_B\) is continuous at \(y\) by its interior analyticity.
-Therefore
-\[
- U_B(y)=0\quad\text{for every }y\in\partial D. \tag{G4}
-\]
-Equivalently one may take the smooth exterior trace in (G2).
-The trace vanishes on the complete known wall, not just on an
-unproved accessible subset.
-
-### III.2. Nontriviality, regular zeros, and the contradiction
-
-The actual outgoing asymptotic for this fixed \(B\) gives a
-constant \(C_B<\infty\) and a far radius such that
-\(|s_B(x)|\le C_B/|x|\) there. Since \(|p(x)|=1\), sufficiently
-far points satisfy
-\[
- |U_B(x)|\ge1-|s_B(x)|\ge\tfrac12. \tag{G5}
-\]
-In particular \(U_B\not\equiv0\) on the connected domain \(G_B\).
-This estimate uses only this individual actual field, with no
-uniform bound over unknown competitors.
-
-Apply HNS with
-\[
- n=3,\quad \mathcal V=G_B,\quad
- Q_{\rm ell}=\Delta+k^2,\quad u=U_B,\quad S=\partial D.
-\]
-Every hypothesis is now paid. \(G_B\) is open and connected;
-the equation is elliptic with real analytic coefficients;
-the solution is analytic and nonzero by (G5).
-The complete \(\partial D\) is a compact embedded smooth
-two-dimensional manifold without boundary. Since it lies in
-\(G_B\), it is closed relative to that ambient open domain.
-Its inclusion in the zero set is (G4). The source's condition is
-on this hypersurface in the ambient domain; it does not require
-the full material \(D\) to be contained in \(G_B\).
-
-HNS Corollary 2.3 implies that
-\[
- \partial D\cap\{U_B=0,\nabla U_B=0\}
-       \text{ is nowhere dense in }\partial D. \tag{G6}
-\]
-Let \(\Pi\) be the nonempty relatively open patch in (NA-patch).
-It cannot be contained in the nowhere-dense set (G6), so
-choose \(y_0\in\Pi\) with \(\nabla U_B(y_0)\ne0\).
-At least one of the real analytic functions
-\(f=\operatorname{Re}U_B\) and \(f=\operatorname{Im}U_B\)
-has \(\nabla f(y_0)\ne0\); fix such an \(f\).
-
-Here the regular-zero conclusion can be checked directly with
-the actual smooth wall. Because \(f=0\) on \(\partial D\),
-all its tangential derivatives vanish there. Thus
-\(\nabla f(y_0)\) is a nonzero normal to \(\partial D\).
-Translate and rotate real coordinates so that \(y_0=0\),
-the tangent plane is \(\{x_3=0\}\), and
-\(\partial_{x_3}f(0)\ne0\). Near zero the known smooth wall is a
-graph \(x_3=\psi(x_1,x_2)\). The analytic implicit function theorem
-makes the nearby zero set of \(f\) the unique real analytic graph
-\(x_3=\phi(x_1,x_2)\). Substituting the smooth wall into \(f=0\)
-and uniqueness of this graph give \(\psi=\phi\) on a smaller
-disk. Shrinking the ambient neighborhood also keeps the wall
-piece inside the relatively open \(\Pi\).
-
-We have obtained a nonempty real analytic open subpatch of
-\(\Pi\), contradicting (NA-patch). This proves the geometric
-exit for every actual pair (G1).
-
-The argument chooses a regular point somewhere in an open patch;
-it does not assume that a specified nonanalytic point is regular.
-It does not promote HNS's critical-set conclusion to a theorem
-that the entire smooth zero wall is analytic. The stronger
-classical question assigned elsewhere is not used.
+ F_B(\omega;d,k)=F_D(\omega;d,k)
+       \quad\text{for every }\omega\in\mathbb S^2.       \tag{G1}
+\]
+Set \(D_-=B\) and \(D_+=D\) in native fact
+**9777c4cd61c4e2fd**. Its hypotheses match as follows.
+
+1. \(B\) and \(D\) are the original nonempty bounded open
+   materials, each with a complete compact embedded one-sided
+   \(C^\infty\) wall and connected own exterior. The legal CB
+   definition gives path-connected, hence connected, materials
+   and connected complete boundaries. Handles remain allowed.
+
+2. The first condition of (G1) is exactly the fact's strict
+   inner/outer containment, with the known \(D\) as the outer
+   obstacle. The assignment is not reversed.
+
+3. \(U_B=p+s_B\) and \(U_D=p+s_D\) are their actual sound-soft
+   outgoing solutions for the same fixed \(k,d\) and incident
+   coefficient exactly one. The second condition of (G1) is
+   equality of the complete complex FF4 data in the identical
+   \(1/(4\pi r)\) normalization. No extra illumination, phase
+   quotient, partial-angle equality, or alternative source is used.
+
+The first assertion of conclusion 1 now makes the **entire**
+\(\partial D\) real analytic as an embedded hypersurface.
+In particular it has such a germ at the point \(x_0\) supplied by
+(NA-point), which is a contradiction.
+
+This excludes every actual smaller pair (G1). It is a direct
+application of the accepted theorem, not a new proof of
+analyticity at regular or critical zeros. The result requires
+no reference obstacle, capacity closeness, second eigenvalue
+condition, norm bound for an unknown inner field, or uniform
+collar. None of the later source operators of 9777 are consumed.
 
 ## Part IV. Consumption of the independent references and the capacity module
 
@@ -775,16 +661,15 @@
 \]
 Let \(D\) be any legal CB obstacle with \(\overline D\subset B_R\),
 capacity of the **closed** symmetric difference below this
-radius, and (NA-patch). Let \(B\) be any element of
+radius, and (NA-point). Let \(B\) be any element of
 \(\mathcal F_{k,d}(D)\). If \(B\ne D\), T1 gives
 \(\overline B\Subset D\). Part III excludes precisely that
 actual pair. Hence \(B=D\).
 
-The radius was chosen before \(D,B\) and before any of the
-patch-specific neighborhoods in Part III. No further reduction
-of it is needed to make the geometric argument work. This proves
-part 1 of the theorem without a second-eigenvalue
-condition.
+The radius was chosen before \(D,B\), independently of the
+location of the nonanalytic point. Part III applies to every
+strictly smaller matched pair at that same radius. This proves
+part 1 of the theorem without a second-eigenvalue condition.
 
 ### IV.2. Exact C142 reference input
 
@@ -800,14 +685,14 @@
 T1 of native fact **788781237016f43a** supplies a single
 \(\varepsilon_{\rm out}(K,k,d,R)>0\) for all legal \(D\) in
 the stated capacity neighborhood and all legal matching \(B\).
-Without (NA-patch), it leaves only
+Without (NA-point), it leaves only
 \(\overline B\Subset D\) among distinct competitors.
-When \(D\) satisfies (NA-patch), IV.1 excludes that final
+When \(D\) satisfies (NA-point), IV.1 excludes that final
 alternative at the same radius. When instead the separate
 condition \(\lambda_2(K)>k^2\) is supplied, T2 of that same native
 fact has its own complete spectral proof and gives uniqueness
 at its possibly smaller radius. That spectral alternative is
-not reproved here and is not mixed into the NA-patch route.
+not reproved here and is not mixed into the NA-point route.
 
 Every transition concerns the actual original-\(p\) field of
 \(K\) or of the matched obstacles. The complex reflections in
@@ -824,11 +709,11 @@
 \(\varepsilon_{\rm sph}(k,a,c,d,R)>0\). Its internal b7 bridge
 and existing sphere proof supply the T1 conclusion for every
 legal \(D\) in this neighborhood. For a \(D\) that also satisfies
-(NA-patch), any different legal matching \(B\) must be strictly
+(NA-point), any different legal matching \(B\) must be strictly
 smaller, and Part III excludes it. Thus
 \(\varepsilon_{\rm sph,NA}=\varepsilon_{\rm sph}\) suffices.
 
-The analytic reference sphere need not satisfy (NA-patch).
+The analytic reference sphere need not satisfy (NA-point).
 The actual known \(D\) does. The statement is separately
 quantified for each fixed positive \(k,a\); it gives no uniform
 radius, density/genericity assertion, or construction of such
@@ -837,21 +722,35 @@
 
 ### IV.4. Logical status and retained limits
 
-Parts II–III are the fully written local geometric exit. Part I
-contains the entire new C142 weak-reference mathematics. The
-capacity dependency is now accepted as **788781237016f43a**;
-its complete statement and actual verification entry were read.
-Its historical pre-submission header does not override its native
-fact-graph status. No capacity proof is copied or reproved here.
-The external HNS and reviewed C142 inputs are explicitly retained.
-The integrated new consumer, including the new C142 bridge, still
-has no native verdict and does not inherit the capacity acceptance.
-
-The new use of (NA-patch) avoids a need for an unknown-inner
-response estimate in this specified subcase; it does not establish
-such an estimate. It preserves the original full walls and actual
-exteriors. The capacity stage retains the full known-side filled
-region; the geometric stage starts only after strict nesting.
-There is no replacement by an arbitrary surface density, no hidden
-fluid equality, and no physical donor/material construction.
-General N, X, and the original all-CB target remain open.
+The complete accepted capacity statement 788781237016f43a was
+read; its T1/T2/T3 scope, including the explicit sphere P1/P2,
+is unchanged. The complete assumptions and first conclusion of
+accepted 9777c4cd61c4e2fd were read. Part III consumes only its
+whole-outer-wall conclusion in the correct inner/outer order.
+The stronger geometric exit is inherited and is not a newly
+established nodal theorem.
+
+Part I contains the entire still-author-unverified C142
+weak-reference argument. The reviewed C142 analytic inputs
+are explicitly retained. This integrated packet has no native
+verdict and neither predecessor's acceptance transfers to it.
+One later whole native gate, if main chooses, must cover the
+complete C142/application candidate. No fragment gate is
+performed or requested here.
+
+The independent spectral alternative uses its own possibly
+smaller radius. If neither (NA-point) nor that spectral
+alternative is available, the retained statement is only the
+T1 smaller-competitor reduction. In particular an analytic
+known wall is not covered by the new geometric alternative.
+No independent (W) or C142 certificate for arbitrary reference
+geometry is supplied.
+
+The capacity stage retains the full known-side filled region;
+the geometric step begins only after strict nesting. Original
+full walls, fixed unit-plane data, actual exteriors, and all
+competitor quantifiers are preserved. No uniform unknown-inner
+response bound, density/genericity, frequency/size-uniform
+radius, additional data, physical construction, or general CB
+uniqueness follows from this revision.
+
```

## RESULT.md

```diff
--- old/RESULT.md
+++ new/RESULT.md
@@ -1,102 +1,90 @@
-# Result: weak-reference capacity uniqueness with an actual nonanalytic wall patch
+# Result: the NA-point revision of the complete reference consumer
 
-Worker stage11a, continuation round18. Execution backend: PHAROS.
-**AUTHOR_UNVERIFIED — complete integrated theorem candidate.**
+Worker stage11a, continuation round19. Execution backend: PHAROS.
+**AUTHOR_UNVERIFIED — complete revised integrated candidate.**
 Native fact_submit calls in this round: **0**.
-No native acceptance is claimed for this new packet.
 
-The requested integration is complete at author level.
-For each fixed \(k>0,d,R\) and smooth nonempty reference \(A_0\)
-with connected full exterior, assume that every component of
-the actual original-unit-plane complex nonzero exterior is unbounded.
-Then a positive closed-symmetric-difference capacity neighborhood
-has the following conclusion: every legal known \(D\) in the fixed
-ball that has a nonempty open wall patch containing no analytic
-open subpatch has a singleton full FF4 fiber among **all** legal
-CB competitors. No \(\lambda_2(A_0)>k^2\) condition is needed.
-
-The complete domain argument is in PROOF Parts II–III.
-For a strictly smaller matched \(B\), the common unbounded
-exterior is exactly \(G_D\), and native e069ec44db95bf21 gives
-\(U_B=U_D\) there. The actual \(U_B\) is analytic around the
-entire known wall and has zero trace there. It is nontrivial
-on connected \(G_B\) by its original-plane far behavior.
-HNS2013 Corollary 2.3 supplies a regular zero in the open patch;
-the analytic implicit graph is an analytic wall subpatch,
-contradicting (NA-patch). The source concerns the full complex
-critical set, not the rank-one locus.
-
-The complete C142 reference-input corollary includes all 509
-lines of stage11b8's new proof as attributed internal text.
-Its derivative-rank cover, regular-phase restrictions, both axes,
-all finite multiplicities, curve-cone path argument and full
-compact-\(H^1\) fragment conclusion remain intact. The 45-line
-C0–C4 block matches the original criterion exactly. Hence
-C0–C4 supplies (W); without (NA-patch) only the smaller branch
-remains, while with (NA-patch) the full fiber is singleton.
-The independent spectral addition remains a separate alternative.
-
-The fixed-sphere consequence invokes the existing T3 with its
-exact C139 P1/P2 for each fixed \(k,a,c,d,R\). The reference
-sphere may be analytic; (NA-patch) is imposed on the actual \(D\).
-There is no new sphere proof, uniform radius across frequency
-or size, density/genericity assertion, or family construction.
-
-## Native dependency resolved during this round
-
-At natural completion, the narrow exact native lookup returned
-**fact_id 788781237016f43a**. Its complete statement was retrieved
-and read. The actual verification entry
-**b4478ed8f36a6f9f**, timestamp
-2026-10-21T18:09:37.067209+00:00, records
-**correct**, critical_errors=[], gaps=[], write_error=null.
-The fact's predecessors are 4cd51a75ed22d09d and
-e069ec44db95bf21. Its T1/T2/T3 scope is exactly the scope consumed
-in PROOF Part IV, including the explicit sphere P1/P2 premises.
-
-The initial pending dependency labels were therefore replaced
-before this packet's publication. No missing public gate
-directory was treated as a negative verification result.
-The fact graph and actual native verification control status.
-The capacity proof was not copied, rederived, altered, or submitted.
-The preserved a16 S/P hashes remain unchanged.
-
-**What remains unverified is this integrated new consumer,
-including the internally reproduced C142 weak-reference bridge.**
-Its completed independent reader found no carrying gap under
-the exact inputs, but that report is ADVICE_ONLY. Neither that
-opinion nor the newly accepted capacity fact verifies this packet.
-
-## Validation, boundaries, and next step
-
-The author read the assembled statement and new proof through,
-checked the domain/equality/trace/nontriviality/regular-point
-transitions, and compared the full internal b8 proof and C0–C4
-to their originals byte for byte. The primary published HNS
-local statements and complete proofs were read, copied as exact
-source excerpts, and checked for complex-solution and global-scope
-differences. The accepted capacity statement was read in full.
-These are author and source checks, not a new verifier result.
-
-No unknown-inner response upper bound is proved. The local
-geometric obstruction applies separately to each strict pair
-and needs no uniform collar. It is not weakened to a single
-nonanalytic point. C020's flat-join patch is not automatically
-an NA-patch. HNS's global theorem requiring both entire walls
-nowhere analytic is not applied to the arbitrary smooth competitor.
-C142's all-domain/all-angle/C4 hypotheses and quartic failure
-scope remain unchanged.
-
-Source attribution remains with C043, C029, C084, C137, C139,
-C142, stage11b8, and HNS as detailed in SOURCE_SCOPE.md.
-The complete walls, original source amplitude, and hidden-fluid
-boundaries are retained. No arbitrary density, additional data,
-new reference geometry, or physical construction is introduced.
-General N, X, and the original all-CB theorem remain open.
+The finite revision is complete. For a fixed admissible reference
+\(A_0,k,d,R\) satisfying the independent weak-reference condition
+(W), the same positive radius
+\(\varepsilon_{\rm out}(A_0,k,d,R)\) from accepted
+788781237016f43a gives a singleton complete FF4 fiber for every
+legal known \(D\) with
+\[
+ \overline D\subset B_R,\qquad
+ \operatorname{cap}_N(\overline{D\triangle A_0})
+      <\varepsilon_{\rm out},
+\]
+provided the actual full embedded wall of \(D\) is not a real
+analytic hypersurface germ at at least one point. The competitors
+are **all** legal CB obstacles for the original fixed unit plane.
+No second-eigenvalue hypothesis or unknown-inner norm is required
+for this NA-point alternative.
+
+The stronger exit is inherited. T1 of 788781237016f43a forces every
+different matching \(B\) to satisfy \(\overline B\Subset D\).
+Conclusion 1 of accepted **9777c4cd61c4e2fd**, applied with inner
+\(B\) and outer \(D\), then makes the entire \(\partial D\)
+real analytic, including critical zeros. This contradicts the
+embedded-wall NA-point hypothesis. No bad parametrization, HNS
+regular-point selection, or new Malgrange proof is involved.
+
+The complete 509-line stage11b8 C142 weak-reference bridge remains
+verbatim internal mathematics. Its exact 45-line C0–C4 block,
+actual complex domains, all-angle estimates, both rulings, C4,
+critical multiplicities and full compact-\(H^1\) consumer are intact.
+This bridge and the new integrated application remain
+**AUTHOR_UNVERIFIED until one whole native gate**.
+The accepted status of either predecessor does not accept them.
+
+Without a wall condition, the original pure smaller-\(B\)
+conclusion remains. The independent
+\(\lambda_2(A_0)>k^2\) alternative retains its own possibly smaller
+radius. The fixed-sphere consequence retains complete P1/P2
+byte for byte and uses the original
+\(\varepsilon_{\rm sph}(k,a,c,d,R)\); the actual \(D\), rather than
+the analytic reference sphere, supplies NA-point. No radius
+uniform in frequency/size is claimed.
+
+## Dependencies and reading status
+
+The complete direct predecessor list is
+**788781237016f43a, 9777c4cd61c4e2fd**.
+e069ec44db95bf21 remains a predecessor of the capacity fact and
+is not a separate premise here. Both native statements were
+retrieved; the whole capacity statement and the complete
+assumptions/first conclusion of 9777 were read. Historical
+author-candidate headers do not override their accepted graph status.
+
+Sub56's completed independent integration report was read before
+publication. It found no carrying gap in the exact old NA-patch
+packet and explains the same fact-supported replacement. Its
+approval scope remains those old bytes; it is ADVICE_ONLY and
+does not purport to review this new version. Sub58's completed
+source note and main's direction were read. Source history is
+attributed to Malgrange and the native 9777 result; HNS remains
+historical comparison for the weaker preserved argument.
+
+## Preservation, checks and handoff
+
+The old NA-patch directory and GM 4c9cf63b1dd80c8e remain unchanged.
+EXACT_DIFF.md records full old/new hashes and unified text
+differences; SHA256SUMS binds this new complete packet.
+The author checked the assembled S/P, the direct native hypothesis
+map, the unchanged radii and competitor quantifiers, the entire b8
+proof, C0–C4 and sphere P1/P2 byte comparisons, exact native statement
+snapshots, and preservation of the old manifest. These checks are
+not a native mathematical verdict.
+
+C043/C029/C084/C137/C139/C142 and stage11b8 keep their original
+mechanism attribution. No general analytic-known-wall conclusion,
+arbitrary-reference (W), new geometry certification, density,
+genericity, added data or original all-CB theorem is asserted.
+No n19 response/\(C^1\)-topology hypothesis is introduced.
 
 Route worth continuing: **yes**.
-Recommended next step: main's whole reading and choice of a
-later single native gate for this complete consumer, citing
-788781237016f43a and e069ec44db95bf21 and supplying the exact
-external HNS/C142 inputs. There is no unresolved capacity
-dependency to replay, and no automatic additional round begins.
+Recommended next step: main's whole reading and, at its later
+choice, one whole native gate for this complete C142/application
+packet with the two direct predecessors above. No accepted capacity
+or outer-wall proof needs replay, and no fragment gate or new reader
+was launched here. The bounded assignment finishes naturally.
```

## SOURCE_SCOPE.md

```diff
--- old/SOURCE_SCOPE.md
+++ new/SOURCE_SCOPE.md
@@ -1,284 +1,247 @@
-# Sources, applicability, and dependency boundary
+# Source scope and direct dependency boundary
 
-Worker stage11a, continuation round18. Execution backend: PHAROS.
-**AUTHOR_UNVERIFIED — complete integrated consumer.**
-Paths beginning results/, control/, literature/, or materials/ are
-project-relative; sources/ paths are relative to this result packet.
-
-## What is and is not established in this packet
-
-The packet contains one theorem with independent reference inputs. The new
-actual-domain application of the published local analytic-zero
-obstruction excludes every strictly smaller matched competitor when
-the actual known \(D\) has a nonempty relatively open wall patch
-containing no real analytic open subpatch. The complete new C142
-weak-reference bridge is included as internal text with its author's
-attribution. The capacity part is consumed only through the explicitly
-declared, accepted native fact 788781237016f43a.
-
-At the initial dependency check, the public
-results/launch-20261021/N_WEAK_REFERENCE_CAPACITY_CONSUMER_GATE/RESULT.md
-was not available. The initial narrow native fact_search did not return
-an exact accepted a16 weak-reference statement, so development began
-with T1/T2/T3 explicitly pending. At the natural-completion check,
-native fact_search returned **788781237016f43a**. Its **complete
-native statement** was retrieved with fact_get and read, including
-all reference, capacity, competitor, T1/T2/T3, and sphere P1/P2 scope.
-The actual verification entry **b4478ed8f36a6f9f** was then fetched
-with gm_get: timestamp 2026-10-21T18:09:37.067209+00:00,
-verdict correct, critical_errors=[], gaps=[], write_error=null.
-Thus the capacity dependency is resolved. The new packet cites
-that fact and has no native acceptance of its own.
-There is no fact_submit in this round; stage11n/n18 performed the gate.
-
-## Native facts actually used
-
-**e069ec44db95bf21**, Complete exposed-contact and N/X entrance for
-the original CB pair. Its complete native statement was read.
-Part 1 gives equality of actual fields only on the unbounded common
-fluid component \(E\). Part 3 gives the exact original strict-N order
-and \(E=G_+\). In the new geometric argument, the already supplied
-\(\overline B\Subset D\) makes \(E=G_D\), so \(U_B=U_D\) there.
-The whole known wall is an interior hypersurface in \(G_B\).
-No hidden-component equality is extracted.
-
-**788781237016f43a**, One-body capacity exclusion from a reference
-with no bounded nonzero component. The complete native statement
-was read at natural completion; its exact T1, T2 and Part 3 (T3)
-are invoked in PROOF Part IV. The spherical part remains conditional
-on its explicit P1/P2. The actual correct verification has no gaps
-and no write error; the node exists in the fact graph. The frozen
-statement's pre-submission candidate header is provenance, not its
-current acceptance status. CAPACITY_DEPENDENCY.json records the
-actual receipt fields without duplicating the capacity proof.
-
-No other native fact is a new logical predecessor of this packet.
-The accepted capacity fact's own dependencies, including
-4cd51a75ed22d09d, remain inside that fact. Accepted
-0ba9435267191a4a has stronger reference/spectral hypotheses and is
-not used under (W). Search hits are not additional premises.
+Worker stage11a, continuation round19. Execution backend: PHAROS.
+**AUTHOR_UNVERIFIED — complete revised consumer.**
+Project-relative paths begin results/, control/, or literature/;
+sources/ paths are relative to this packet. This is a finite revision
+of round18 GM 4c9cf63b1dd80c8e, not a new outer-wall theorem.
+
+## What changed and what remains unverified
+
+The additional known-wall condition is now (NA-point): at least one
+point of the actual embedded complete wall of \(D\) has no real
+analytic hypersurface germ. A badly chosen smooth parametrization
+does not establish this property. The stronger geometric exit is
+inherited from accepted fact 9777c4cd61c4e2fd, conclusion 1. It covers
+critical zeros and is applied only after the accepted capacity
+reduction gives the original strict pair with inner \(B\), outer \(D\).
+
+The complete stage11b8 C142 weak-reference proof remains internal
+author mathematics, reproduced verbatim in PROOF Part I. The new
+integrated candidate remains AUTHOR_UNVERIFIED until one whole native
+gate. Neither the inherited wall result, the accepted capacity result,
+nor a completed independent reader's opinion accepts this candidate.
+
+The old packet
+results/launch-20261021/N_ANALYTIC_REFERENCE_NONANALYTIC_WALL_CONSUMER/
+and its GM 4c9cf63b1dd80c8e are unchanged. Its 20-file SHA256SUMS
+manifest was checked before this revision and is checked again at
+completion. That packet retains the complete HNS NA-patch proof and
+its source excerpts.
+
+## Complete direct native predecessor list
+
+1. **788781237016f43a**, *One-body capacity exclusion from a reference
+   with no bounded nonzero component*. Its complete native statement
+   was retrieved and read this round. T1 supplies the original
+   \(\varepsilon_{\rm out}(A_0,k,d,R)>0\), for the independently
+   supplied (W), a fixed ball containing only the known \(D\), and
+   Newton capacity of the **closed** symmetric difference. Every
+   distinct legal full-FF4 matching \(B\) must satisfy
+   \(\overline B\Subset D\); no initial ball, geometry, proximity,
+   topology or size restriction on \(B\) is added. The whole known-side
+   filled region, including hidden common fluid, belongs to the
+   accepted capacity argument. T2 remains the independent
+   \(\lambda_2(A_0)>k^2\) alternative at a possibly smaller radius.
+   T3 remains conditional on the complete C139 P1/P2 and is quantified
+   separately for each fixed \(k,a,c,d,R\).
+
+2. **9777c4cd61c4e2fd**, *Actual-source analytic lifting and the
+   radiation of its jet tests*. Its native statement was retrieved;
+   the complete original physical assumptions and the entire first
+   conclusion were read. Only the first assertion of conclusion 1,
+   analyticity of the entire original outer wall, is consumed.
+   Its hypotheses are the same fixed \(k,d\), coefficient-one plane,
+   strictly nested original CB obstacles, actual outgoing sound-soft
+   fields, and equality of complete complex FF4 data. PROOF Part III
+   maps them explicitly with \(D_-=B,D_+=D\). No regular-gradient
+   restriction or new source estimate is introduced. The later
+   lifting, finite-jet, divisor and radiation conclusions are not used.
+   No fresh reading or reconstruction of that fact's proof is claimed.
+
+These are the **only direct native predecessors**. The capacity fact
+has predecessors 4cd51a75ed22d09d and e069ec44db95bf21; the outer-wall
+fact has predecessor ccec61f8b1a236b2. Those remain inside their accepted
+nodes. In particular **e069 is not separately invoked here**: the old
+domain/trace argument was replaced by the accepted whole-wall
+application, so e069 is not kept as a decorative direct dependency.
+
+Both nodes were obtained from the verified-fact API. Their frozen
+submitted statements still contain historical candidate headers;
+those headers do not override actual accepted graph status.
+sources/native/788781237016f43a.json and
+sources/native/9777c4cd61c4e2fd.json preserve the returned statements
+as exact JSON string values, including their original terminal-newline
+behavior, and the actual predecessor lists. They are evidence copies,
+not hand edits to the fact graph.
+
+The capacity receipt b4478ed8f36a6f9f, dated
+2026-10-21T18:09:37.067209+00:00, was read in full in round18 and
+recorded correct with no critical errors, gaps or write error.
+This round reread its preserved CAPACITY_DEPENDENCY.json and
+recovered the node directly; no claim is made to a second full receipt
+read. Neither accepted proof was copied, reproved or resubmitted.
 
-## Preserved a16 capacity module
+## Capacity and sphere source scope preserved
 
-The exact completed source is
+The completed a16 packet is
 results/launch-20261021/N_WEAK_REFERENCE_CAPACITY_CONSUMER/.
-Its full STATEMENT.md, RESULT.md, SOURCE_SCOPE.md, and CHANGE_NOTE.md
-were read in this round. The 1141-line proof was neither rederived
-nor copied into this packet. Only its identity was checked:
+Its original S/P identities, previously read and recorded, are:
 
 | File | SHA-256 |
 | --- | --- |
 | STATEMENT.md | 55542e3f24bad57b96b92d2f2f8b97c4b8ace01efb41d23e380997010f4b537a |
 | PROOF.md | d35d22198ea716179de5ce330cc51d435d9a277034c645e17bc9f851919e3ff9 |
 
-T1's exact input is an independently supplied smooth nonempty
-reference with connected entire exterior, the actual unit-plane
-field satisfying (W), and one fixed enclosing ball for \(D\).
-It uses capacity of the **closed** symmetric difference. Its
-arbitrary-competitor conclusion leaves precisely
-\(\overline B\Subset D\). T2 additionally requires
-\(\lambda_2(A_0)>k^2\). T3 uses the complete historical C139
-P1/P2 and the sphere bridge already included internally in a16.
-The present geometric step does not change any of those inputs.
-
-The complete mathematical C139 P1/P2 premises are retained in the new
-statement. Their original copies and bindings remain in
-results/launch-20261021/N_WEAK_REFERENCE_CAPACITY_CONSUMER/sources/C139/.
-The fixed historical commit is
-7cc51ec9ce79bf19e49b0514fa8bfce5756096df, with prefix
+This round does not reopen that proof. The direct accepted native
+statement, rather than a pending module or historical review, is the
+capacity premise. CHHMB continuity, internal sphere nonseparation and
+the two-real-directions spectral proof remain within that node.
+
+The complete P1/P2 section and full all-mode sphere series in the old
+round18 statement are retained byte for byte in this statement.
+They include the full \(\mathbb C^*\times\mathbb C\) realization,
+actual-field identity, every finite derivative, far behavior,
+full reflected function, every positive radius, ramified nonconstant
+common germs and both real axes through the accepted T3 scope.
+
+C139's fixed commit is 7cc51ec9ce79bf19e49b0514fa8bfce5756096df,
+with prefix
 research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139/activations/20261015T091130Z/publication/archives/receipt_final_001/files/math/.
-Original PROOF.md lines 26–36 state P1/P2; lines 40–166 carry
-their reconstruction. The recorded original run is
-20261015T093527Z_1fc153a9c375. This round uses the fully read a16
-interface and its source ledger; it does not claim a fresh reading
-of those original C139 proofs or reviews.
-
-T3 is consumed as a special consequence of 788781237016f43a,
-not re-proved from the series. Its entire b7 bridge remains in
-the accepted capacity proof. P1/P2's old review is not what
-verifies that fact and does not verify this new packet.
-The CHHMB continuity theorem and spectral proof stay within a16;
-their primary text was not reread or invoked separately here.
+Original PROOF.md lines 26–36 state P1/P2 and lines 40–166 carry
+their reconstruction; original run 20261015T093527Z_1fc153a9c375.
+Their original copies/bindings remain under a16 sources/C139/.
+No new C139 proof or review reading is claimed. C139's exact-ball
+all-frequency theorem retains its historical attribution.
 
-## Complete C142 bridge and original reviewed input
+## Complete internal C142 bridge and exact original input
 
-The finished source is
+The stage11b8 source is
 results/launch-20261021/N_C142_WEAK_NONSEPARATION/,
-author stage11b round8, GM 6805d74715ec3663.
-Its full S (129 lines), P (509 lines), RESULT, and SOURCE_SCOPE
-were personally read. The entire P is reproduced verbatim in
-PROOF.md Part I. Exact copies of all four files are in sources/b8/.
-This is internal mathematics, not an unverified predecessor citation.
-The complete b8 C0–C4 block is reproduced verbatim in the statement.
-
-The completed public independent review
-control/launch-20261021/N_C142_WEAK_BRIDGE_INDEPENDENT_REVIEW.md
-was read in full. It reports no carrying gap under the exact
-declared C142 inputs. It is ADVICE_ONLY; neither the review nor
-the source GM entry is a native verdict. No new reader was spawned.
-
-The original C142 criterion and the actual original review records
-were read in full from b8's saved public copies and preserved here:
-
-| Object | Scope actually read |
-| --- | --- |
-| TRANSFERABLE_CRITERION.md | All 151 lines: C0–C4, compact-cut theorem/local complex-surface input, two-ruling use, actual reference-identifiability consumer, certification and quartic limits. |
-| review_001/ACTUAL_RESPONSE.json | Entire mathematical review and its explicit scope restrictions. |
-| review_001/NATIVE_VERIFICATION.json | Entire native mathematical return, separately from ACTUAL_RESPONSE bytes. |
-| review_001/FINAL_PACKET_BINDING.json | Entire binding; listed files other than the criterion are not thereby counted as read. |
-| review_001/NATIVE_RETURN_BINDING.json | Entire original run/return binding. |
-
-The immutable source identity is:
+GM 6805d74715ec3663. The complete 509-line proof is reproduced
+verbatim as PROOF Part I, and all four original S/P/RESULT/SOURCE_SCOPE
+files are preserved in sources/b8/. They were fully read in round18;
+the reproduced entire proof was reread this round. Its local section,
+statement, execution and status references remain explicitly scoped
+to the reproduced text. The b8 result is not cited as an accepted fact.
+
+The full 45-line C0–C4 block is retained byte for byte. Its exact
+original criterion and four review/binding records are preserved in
+sources/C142/, unchanged from the old packet. The original immutable
+identity is:
 
     commit: f4788f132341cad3e94de5e98ab789add29b72bb
     archive:
     research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/
-    criterion: extension_candidate_001/files/math/extension/TRANSFERABLE_CRITERION.md
+    criterion:
+    extension_candidate_001/files/math/extension/TRANSFERABLE_CRITERION.md
     review: final_001/files/math/extension/review_001/
     paper_id: local-C142
     theorem_id: T_reference_criterion; compact-cut/sliced-common-germ input
     arXiv: not applicable
+    criterion SHA-256:
+    80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7
+
+Original review run 20261015T183053Z_461eca6eceb8 and return binding
+2026-10-15T18:38:34.356751+00:00 record correct, no critical errors
+or gaps, at the original input scope. All 151 criterion lines and
+all four review/binding files were read in round18. This round
+checks their identities and reuses that reading; it does not claim
+a new reading of the older long C140/C139 or ellipsoid proofs.
+
+Part I §1 states the exact compact-cut theorem and local complex
+surface analytic-set input, with carrying C140/C139 commit/hash
+identities. The new bridge retains arbitrary critical multiplicities,
+rank-one restrictions, both axes, countable compact-curve covers,
+the full exterior path argument and the complete compact-\(H^1\)
+fragment hypotheses. Actual full-product continuation, real Helmholtz
+equation on its whole real domain, original incident phase, certified
+all-\(Q\) growth, reflection before both rulings, and independent
+whole-layer C4 are unchanged.
+
+No new geometry is certified. The original quartic failure concerns
+the specified small-cut whole-quadric product continuation; it does
+not decide quartic uniqueness or every other coordinate domain.
+
+## Completed independent reading and classical-source attribution
+
+The completed report
+control/launch-20261021/N_REFERENCE_WALL_CONSUMER_INTEGRATION_REVIEW.md
+was read in full **before publication**. Its snapshot is
+sources/reading/N_REFERENCE_WALL_CONSUMER_INTEGRATION_REVIEW.md,
+SHA-256 8563f96faace071293e27edc08fba3fd2e44ef2d8330d81b47576957ecdc759e.
+It found no carrying error or gap in the exact old NA-patch packet
+and describes this already-fact-supported NA-point replacement.
+It is ADVICE_ONLY and does not claim to have read this new packet.
+
+The report reuses sub56's completed independent reading of the entire
+b8 proof; that original report was fully read by this author in
+round18. The current review binds old S/P/RESULT/SOURCE_SCOPE to
+693055444c9170f0e5252631f516829ade9bfd3b10395f557d4055cffe22b83b,
+ab6740ffaf543046b8c15392e21363fe8d656b0bdb28ee35ee527d4f4a38327a,
+c503d6226b202831925410f88f2e0ea6b23c594dc907033aee89f9c1eb2c3050,
+and d1941337f01b4ebe950b088537340da7d1bd2bff7b73ddc24863a4f59ec63970.
+They are preserved, so its exact reading remains valid.
+Its concrete issue for subsequent reporting is addressed:
+the old HNS-only limitation is no longer described as the absence
+of a usable accepted whole-wall result. EXACT_DIFF.md exposes the
+replacement, dependency changes and removed obsolete limitation.
+
+The completed recovery note
+literature/notes/N_smooth_nodal_hypersurface_analyticity_20261021.md
+was read in full; its snapshot is in sources/reading/ with SHA-256
+b66cfb024120e865cb2e6cdf6682c1b7ea2eae1b82585bfdc878a22f9991aa4a.
+GM direction d0d13149966ebd8a was also read in full. The note identifies
+Malgrange, *Ideals of Differentiable Functions* (1966), VI Proposition
+3.11 / Example 3.11.2, as the classical source behind the accepted
+whole-wall assertion, with Lebl arXiv:0710.3801v3 Theorem 2.1 as a
+source comparison. The actual primary-source reading belongs to
+sub58 and the existing accepted proof. This author did not reread,
+reprove or submit those theorems in round19, and the source card is
+not itself a correctness premise.
+
+HNS2013, DOI:10.1007/s00208-012-0786-0, remains the source of the
+round18 weaker NA-patch route. Its explicit local regular-wall
+conclusions are not credited with the present NA-point assertion.
+The HNS proof, complete source excerpts and original reading ledger
+remain in the unmodified old packet. HNS is absent from the new
+logical external-reference list. Malgrange and Lebl are also not
+new direct external premises: the accepted 9777 node is consumed.
 
-The original run is 20261015T183053Z_461eca6eceb8; its return
-binding is dated 2026-10-15T18:38:34.356751+00:00 and records
-correct with no critical errors or gaps. The criterion's SHA-256 is
-80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7.
-The complete carrying analytic theorem and its C140/C139
-commit/hash identities are retained in the reproduced Part I §1.
-The earlier long C140/C139 carrying proofs and the 1300-line
-ellipsoid proof were not reread or replayed in this round.
-
-The independently supplied hypotheses still require the actual
-full-field continuation on the entire product, the real equation
-on the entire real continuation domain, original-plane phase,
-full-angle estimates with certified constants, reflection before
-both legal line restrictions, and separate whole-layer C4.
-The derivative-rank and curve-cone proof is complete internal text.
-No finite-mode substitute or arbitrary density is used.
-
-The original quartic result only obstructs the specified small-cut
-whole-quadric product extension of the actual equal-axis quartic
-field. It does not prove quartic uniqueness/nonuniqueness or rule
-out every alternative coordinate or continuation domain.
-The original review expressly retains these limits. This consumer
-does not turn that quartic example into a C0–C4 certificate.
-
-## HNS published primary source and precise mathematical use
-
-N. Honda, G. Nakamura, M. Sini, *Analytic extension and reconstruction
-of obstacles from few measurements for elliptic second order
-operators*, Mathematische Annalen 355 (2013), 401–427,
-DOI:10.1007/s00208-012-0786-0.
-The [official publication record](https://link.springer.com/article/10.1007/s00208-012-0786-0)
-was opened. It gives online publication 2012-02-04, revised
-2011-10-06, and the 2013 volume/pages. No arXiv identifier is
-invented. The older 2008 preprint is not used.
-
-The project already supplied the published PDF and extracted text:
-
-    literature/papers/Honda_Nakamura_Sini_2013.pdf
-    literature/papers/Honda_Nakamura_Sini_2013.txt
-    text SHA-256:
-    08cca08b874435bd0532c41b272d0a3517a1d91acbf4d1cbb966f26229857804
-
-This round read text lines 1–363 completely (printed pp.401–407,
-including physical normalization, Definition 2.1, Theorem 2.2,
-Corollary 2.3, both complete proofs, and Corollary 2.4), plus
-1103–1177 (the p.420 global theorem and its immediate context).
-The already supplied image
-literature/papers/HNS_2013_nonanalytic_scope_p420.png was viewed
-to check the closure bars in the global statement.
-No extraction, full-paper rereading, or algorithmic audit is claimed.
-
-The exact literal local original is reproduced in
-sources/HNS/PUBLISHED_PP405_407.txt (source lines 239–363);
-sources/HNS/PUBLISHED_GLOBAL_SCOPE_P420.txt preserves 1103–1177.
-These are source copies, not paraphrase cards. PROOF Part II
-also states every hypothesis and conclusion actually used.
-
-The relevant solution is complex and nonzero on a connected
-ambient domain. The critical set is
-\(\{u=0,\nabla u=0\}\), not the rank-less-than-two locus.
-The complete smooth \(\partial D\) is a closed topological
-hypersurface **inside** \(G_B\), and the actual \(U_B\) vanishes
-there. The source corollary therefore finds a regular point in
-every nonempty open wall patch. The real analytic implicit
-function argument is expanded again for the smooth actual wall.
-
-HNS Theorem 2.12 requires both entire walls nowhere analytic;
-that global comparison class is not the present arbitrary-smooth-\(B\)
-class. The local geometric exit is credited to HNS, not advertised
-as a new nodal theorem. We make no claim of worldwide novelty.
-The full FF4 equality agrees with the source's far-field equality,
-since in three dimensions \(F=4\pi u^\infty\).
-
-The new proof obtains its analytic neighborhood separately for
-each strict pair. There is no uniform unknown-inner collar,
-response norm, or field budget. Merely one nonanalytic point,
-or an unspecified nonanalytic wall, is not substituted for
-(NA-patch). The stronger classical issue assigned to sub58 is
-not used or investigated here.
-
-## Retrieval, reading limits, and attribution
-
-Native gm_search recovered the assigned b8/a16/HNS findings and
-the C142 scope direction. Native fact_search was used before
-proof, including a narrow weak-reference query and a nonanalytic
-wall query. The complete relevant e069 statement was retrieved
-with fact_get. A first overly long combined retrieval truncated;
-no complete reading is claimed for the omitted unrelated facts.
-The relevant source reads were subsequently made in bounded
-segments.
-
-One search_arxiv_theorems query asked for the complex critical
-nodal theorem and hypersurface consequence. It returned three
-nonmatching results (combustion free boundary, thin obstacle,
-and a complex hypersurface statement); none was used. A public
-exact-title correction/erratum search returned no identified
-correction to HNS. The direct DOI open failed; the official
-Springer article URL succeeded. This is a limited correction
-check, not an exhaustive absence claim. No private manuscript
-was sent to search.
-
-The full current TASK, PROBLEM, expert_guidance/GUIDANCE, and
-the two launch/history START_HERE files were read. Main-role
-Goal/delegation actions were not adopted by this bounded worker.
-The full completed HNS consumer source note was read, as were
-the completed C142 independent review and exact original
-criterion; they were navigation and advice, not correctness sources.
-Only this worker's own local-memory tail was read.
+## Attribution, limits and execution
 
-| Existing source | Attribution retained |
+| Source | Attribution retained |
 | --- | --- |
-| C043 phase031/phase032 | Original-plane mass and response architecture; binary mask, entire gradient, component selection, compactness mechanism. |
-| C029 | Independent reference spectral criterion and the two-real-directions argument. |
-| C084 | Complete filled geometry and preservation of hidden fluid. |
-| C137 | Full-source/reference-budget architecture; no unknown-inner upper budget is supplied by the new wall argument. |
-| C139 | Exact sphere P1/P2 and prior all-frequency exact-ball uniqueness. |
-| C142 | Entire analytic reference criterion, both full reflections/rulings, and independent whole-layer certificate. |
-| stage11b8 | Complete new derivative-rank/curve-cover/nonseparation bridge, reproduced internally with attribution. |
-| HNS2013 | Local analytic-zero-wall obstruction used for the smaller competitor. |
-
-These historical mechanisms were recalled through the named
-complete current packets and task direction, not all personally
-re-read from their original proofs this round. C020's flat-join
-patch may contain analytic subpatches, so it is not automatically
-an NA-patch. R019/C093–95 remain the full-original-source and
-self-consistency counterpressure: no universal source-impossibility
-claim or physical construction is introduced here.
-
-## Execution and deliverable
-
-The sole mathematical publication is one AUTHOR_UNVERIFIED
-gm_add proof_attempt carrying the complete statement/proof and
-scope. No manual global-memory or fact-graph writes occur.
-The packet and the required native timestamped
-worker_report/stage11a report are the public handoff.
-
-No actor/helper, Goal, fact_submit, mathematical computation,
-certificate replay, new geometry, physical donor/tori/material
-construction, account/model change, root-control edit, or outward
-publication is performed. The source-byte comparisons and hashes
-are document integrity checks only. Natural completion of the
-specified consumer is the requested graceful boundary, not a
-claim that the general CB theorem is proved.
+| C043 phase031/032 | Original-plane mass/response architecture; full binary-mask gradient and component compactness mechanism. |
+| C029 | Independent spectral criterion and two-real-directions argument. |
+| C084 | Complete filled geometry and hidden-fluid preservation. |
+| C137 | Full-source/reference-budget architecture; no unknown-inner upper estimate is supplied here. |
+| C139 | Complete sphere P1/P2 and the existing exact-ball all-frequency result. |
+| C142 | Exact analytic reference criterion, whole-domain/angle control, both reflections/rulings and independent C4. |
+| stage11b8 | New complete curve-cover/nonseparation/fragment bridge, reproduced internally and still unverified. |
+| 788781237016f43a | Accepted weak-reference capacity consumer with its independent alternatives. |
+| 9777c4cd61c4e2fd, conclusion 1 | Inherited entire outer-wall analyticity and consequent NA-point exit, including critical zeros. |
+| HNS2013 | Historical weaker NA-patch argument, preserved in the old packet. |
+
+The independent (W) assumption and capacity neighborhood remain
+essential. Without the known-wall condition, only the pure
+smaller-\(B\) statement is asserted unless the separate spectral
+alternative applies. The general analytic-known-wall branch and
+arbitrary-reference (W) remain open. No n19 response/\(C^1\)-topology
+result is inserted. Original all-CB scope is not declared solved.
+
+This round used query-memory, own local memory, narrow gm_search and
+fact_search, and targeted fact_get/gm_get. An initial combined output
+was truncated; relevant local/source/native reads were then repeated
+in bounded outputs. No complete reading of unrelated search hits is
+claimed. No new literature search was needed to consume the accepted
+wall fact.
+
+The six required documents, exact source/native snapshots, one
+complete AUTHOR_UNVERIFIED gm_add proof_attempt, and the timestamped
+worker_report/stage11a report form the handoff. Hashes, text diffs
+and byte comparisons are document integrity checks, not mathematical
+computations. No fact_submit, actor, Goal, private sibling memory,
+new physical/source construction, root-control edit, model/account
+change or outward publication occurred. The protected b11 gate
+authorization is unchanged; main may choose a later whole gate.
```

## CHANGE_NOTE.md

```diff
--- old/CHANGE_NOTE.md
+++ new/CHANGE_NOTE.md
@@ -1,63 +1,72 @@
-# Change note: the geometric exit and the C142 reference consumer
+# Change note: NA-patch to the inherited NA-point exit
 
-Worker stage11a, round18. Status **AUTHOR_UNVERIFIED**.
-This is a new, separate consumer with independent reference inputs. The original a16,
-b8, C142 and C139 packets and GM entries are preserved.
-
-1. The general reference hypothesis is exactly a16 (W): every
-   connected component of the actual complex nonzero exterior
-   is unbounded. The capacity metric remains the closed symmetric
-   difference, with only the known \(D\) in a fixed enclosing ball.
-   Every legal CB competitor is still quantified.
-
-2. The actual \(D\) receives the additional (NA-patch) condition:
-   one nonempty relatively open wall patch contains no real
-   analytic open subpatch. It is not an assumption on the
-   reference or competitor and is not reduced to a single point.
-
-3. PROOF Parts II–III add the complete actual-domain geometric
-   argument. After strict nesting, \(E=G_D\), the actual \(U_B\)
-   is analytic around the whole \(\partial D\), and equality on
-   \(E\) gives its zero trace there. HNS supplies a regular point
-   in the specified patch; the analytic implicit graph contradicts
-   (NA-patch). The full complex critical set is used correctly.
-   No unknown-inner uniform estimate or second spectrum is needed.
-
-4. The entire new 509-line stage11b8 proof is included verbatim
-   as PROOF Part I. Its full C0–C4 block is reproduced in
-   STATEMENT.md, with original criterion and review copies.
-   The internal bridge supplies (W) without treating an
-   unverified sibling result as an accepted predecessor.
-   Its independent reader's no-gap conclusion is advice only.
-
-5. The a16 capacity proof is not copied, rederived, changed,
-   or submitted. At the natural-completion check, its native
-   acceptance **788781237016f43a** was found; the complete
-   statement and actual correct verification entry were read.
-   T1/T2/T3 now cite that fact at exactly its accepted scope.
-   The initial pending labels were removed before publication.
-
-6. The main new conclusion under (W) and (NA-patch) uses the same T1 radius
-   to give a singleton full fiber for every eligible \(D\) with
-   (NA-patch). The C142 corollary states both the residual smaller
-   branch without that condition and its full exclusion with it.
-   The separate T2 spectral alternative remains separate.
-
-7. The sphere consequence consumes existing a16 T3 under its
-   exact C139 P1/P2. It adds (NA-patch) only to the actual \(D\);
-   the reference sphere may be analytic. No new sphere proof,
-   all-frequency uniform radius, density, genericity, or family
-   construction is supplied.
-
-8. The published HNS original context, complete local theorem
-   and corollary with proofs, and global-scope excerpt are
-   accessible as exact supplied-source excerpts. Its global
-   both-walls-nowhere-analytic theorem is not misapplied.
-   C142's full-product/full-angle/C4 requirements and quartic
-   failure boundary remain unchanged.
-
-This increment is an integration of independently supplied
-reference input with a declared geometric exit. C043, C029,
-C084, C137, C139, C142, stage11b8, and HNS keep their respective
-mechanism attribution. No stronger general-CB or source-budget
-claim is made.
+Worker stage11a, round19. **AUTHOR_UNVERIFIED.**
+Baseline: round18 GM 4c9cf63b1dd80c8e and
+../N_ANALYTIC_REFERENCE_NONANALYTIC_WALL_CONSUMER/.
+The baseline remains unchanged in its original directory.
+Full old/new hashes and exact unified changes are in EXACT_DIFF.md.
+
+1. The known-\(D\) condition is weakened from a nonempty relatively
+   open wall patch containing no analytic open subpatch to one point
+   with no real analytic **embedded hypersurface germ**. This is a
+   geometric property of the full wall, not of a chosen parametrization.
+
+2. The old HNS local-zero argument is replaced by a direct application
+   of accepted 9777c4cd61c4e2fd, first assertion of conclusion 1.
+   After accepted T1 gives \(\overline B\Subset D\), the proof sets
+   \(D_-=B,D_+=D\), checks the original CB/unit-plane/full-FF4
+   assumptions, and contradicts NA-point using the entire-wall
+   analyticity conclusion. Critical zeros are included. No Malgrange
+   or zero-hypersurface theorem is reproved, and no later conclusion
+   of 9777 is used.
+
+3. The complete direct predecessor list changes from
+   [788781237016f43a, e069ec44db95bf21] to
+   [788781237016f43a, 9777c4cd61c4e2fd].
+   The old separate domain/trace argument using e069 is no longer
+   needed. e069 remains inside 788781's predecessor DAG and is not
+   cited decoratively as an additional input.
+
+4. All three original positive radii retain their exact meanings:
+   the NA-point route takes \(\varepsilon_{\rm NA}=\varepsilon_{\rm out}\);
+   the fixed-sphere route takes
+   \(\varepsilon_{\rm sph,NA}=\varepsilon_{\rm sph}\);
+   the independent spectral route may use its smaller
+   \(\varepsilon_{\rm full}\). Only \(D\) is confined to the fixed
+   ball, the capacity uses the closed symmetric difference, and
+   all legal CB competitors are still quantified. No unknown-inner
+   norm or \(\lambda_2\) hypothesis enters the NA-point route.
+
+5. The full C0–C4 block, complete 509-line b8 internal proof and
+   whole sphere P1/P2 section are byte-identical to the baseline.
+   The C142 source/review files and all four b8 source files are
+   copied unchanged. Their scope and original attribution are
+   retained. The bridge is still AUTHOR_UNVERIFIED, to be included
+   in one later whole C142/application gate.
+
+6. The old actual-domain HNS proof and primary excerpts remain in
+   the baseline. HNS is removed from the new logical external_refs,
+   since it is not needed for the stronger exit. The completed
+   source-recovery note attributes the classical theorem to
+   Malgrange; the new proof relies on the accepted 9777 node.
+   This is inherited strength, not a new nodal or outer-wall result.
+
+7. Sub56's completed integration review is now available and was
+   read before publication. It found no carrying gap in the exact
+   old packet. Its proposed replacement and the obsolete HNS-only
+   single-point limitation are addressed explicitly in the new
+   statement, proof and ledgers. The review has not read the new
+   bytes, so no new independent approval is claimed.
+
+8. Both native statement snapshots, the completed review and the
+   completed source note are saved with exact content. New source
+   and result ledgers distinguish this round's reads from the
+   prior round's primary-source work. General analytic-known-wall
+   uniqueness and arbitrary-reference (W) remain open. The pure
+   smaller-\(B\) and independent spectral alternatives remain stated.
+
+The revision does not change any physical obstacle or source,
+material topology, reference certificate, data or model. It performs
+no fact_submit, starts no new reader and does not consume the
+protected b11 gate. Main may choose a later whole gate after reading
+the complete revised packet.
```

## EXTERNAL_REFS.json

```diff
--- old/EXTERNAL_REFS.json
+++ new/EXTERNAL_REFS.json
@@ -1,21 +1,9 @@
 [
   {
-    "key": "HNS2013",
-    "authors": ["N. Honda", "G. Nakamura", "M. Sini"],
-    "title": "Analytic extension and reconstruction of obstacles from few measurements for elliptic second order operators",
-    "year": 2013,
-    "arxiv": null,
-    "paper_id": "DOI:10.1007/s00208-012-0786-0",
-    "doi": "10.1007/s00208-012-0786-0",
-    "theorem_id": "Theorem 2.2 and Corollary 2.3",
-    "cited_for": "Printed pp.405–407: full complex critical zero set has analytic dimension at most n-2; a closed topological hypersurface contained in the zero set has nowhere-dense critical part and is analytic outside it. Applied only to actual U_B on connected G_B after strict nesting. Global Theorem 2.12 on p.420 is scope comparison only.",
-    "primary_source": "literature/papers/Honda_Nakamura_Sini_2013.pdf",
-    "literal_local_text": "sources/HNS/PUBLISHED_PP405_407.txt",
-    "grounding": "Exact Matlas query returned nonmatching statements. Saved published primary text and official Springer record were read. No arXiv identifier is assumed."
-  },
-  {
     "key": "C142_reviewed_analytic_input",
-    "authors": ["Historical C142 project manuscript; fixed source and review identity"],
+    "authors": [
+      "Historical C142 project manuscript; fixed source and review identity"
+    ],
     "title": "Reference-field identifiability criterion extracted from C142",
     "year": 2026,
     "arxiv": null,
```

## NATIVE_DEPENDENCIES.json

```diff
--- old/NATIVE_DEPENDENCIES.json
+++ new/NATIVE_DEPENDENCIES.json
@@ -0,0 +1,45 @@
+{
+  "execution_backend": "PHAROS",
+  "worker": "stage11a",
+  "round": 19,
+  "consumer_status": "AUTHOR_UNVERIFIED",
+  "direct_native_predecessors": [
+    "788781237016f43a",
+    "9777c4cd61c4e2fd"
+  ],
+  "capacity": {
+    "fact_id": "788781237016f43a",
+    "status": "accepted native fact retrieved this round",
+    "read_scope": "complete native statement",
+    "used_scope": [
+      "T1 unchanged fixed-ball closed-symmetric-difference capacity radius and every legal CB competitor",
+      "T2 independent second-eigenvalue alternative",
+      "T3 fixed-sphere consequence with full P1/P2"
+    ],
+    "predecessors": [
+      "4cd51a75ed22d09d",
+      "e069ec44db95bf21"
+    ],
+    "verification_entry_id": "b4478ed8f36a6f9f",
+    "verification_read_scope": "full receipt read in round18; preserved dependency record reread in round19; not freshly fetched here"
+  },
+  "outer_wall": {
+    "fact_id": "9777c4cd61c4e2fd",
+    "status": "accepted native fact retrieved this round",
+    "read_scope": "complete assumptions and complete first conclusion; no fresh proof reading",
+    "used_scope": "first assertion of conclusion 1: entire original strictly nested equal-complete-FF4 same-unit-plane CB outer wall real analytic, including critical zeros",
+    "substitution": {
+      "inner": "B",
+      "outer": "D"
+    },
+    "predecessors": [
+      "ccec61f8b1a236b2"
+    ]
+  },
+  "e069_role": "transitive inside accepted capacity fact; not separately invoked",
+  "historical_headers": "Frozen author-candidate text does not override native fact-graph status",
+  "new_bridge": "Entire stage11b8 proof internal, unchanged and AUTHOR_UNVERIFIED",
+  "independent_reader": "Completed sub56 old-packet review read; ADVICE_ONLY and not a new-version approval",
+  "fact_submit_calls": 0,
+  "next_gate": "Only main may choose one later whole C142/application gate"
+}
```

