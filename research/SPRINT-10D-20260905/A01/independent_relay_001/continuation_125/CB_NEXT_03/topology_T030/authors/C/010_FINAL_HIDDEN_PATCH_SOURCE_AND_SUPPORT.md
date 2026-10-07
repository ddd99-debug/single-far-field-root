# C010 — final same-side hidden-source test and whole-support follow-through

AUTHOR_RESEARCH, same AUTHOR C context. This is an author contribution, not independent nonauthor acceptance. Requested gpt-6-astra/max; backend UNKNOWN. Original target unresolved; verifier NOT_SUBMITTED. C001–C009 and all earlier failures remain unchanged.

## Statement and exact hypotheses

Fix the original k>0, d in S^2 and p(x)=exp(ik d.x), with coefficient one. Let D1,D2 be the hypothetical ACTUAL lawful bounded one-sided C-infinity CB materials: each Dj, its entire Gammaj=boundary(Dj), and Gj=R^3\closure(Dj) is connected. Each actual Uj=p+sj solves (Delta+k^2)Uj=0 in its OWN Gj, is zero on ALL Gammaj, and only sj is outgoing. Their complete complex far fields agree. Assume D1 differs from D2.

Write Wj=Uj on Gj and Wj=0 on Dj, V=W1-W2, S=supp(V), and qj=partial_nuj Uj with nuj pointing from material to its own fluid. Then:

1. On every same-side common relatively open wall patch P, the ACTUAL difference q1-q2 is not identically zero on any nonempty relatively open subpatch. This includes P adjacent to a bounded hidden common-fluid component.
2. Gamma1 union Gamma2 is contained in S.
3. S is compact and connected, with no requirement that Gamma1 and Gamma2 intersect.

The opposite-side common-patch condition q1=q2, if it occurs, removes the local source of V but does not supply an open zero set. No realization or global exclusion of that condition is asserted here.

These conclusions impose no pointwise lower bound on qj or q1-q2, no connectedness of interior(S), no regularity of artificial comparison cells, and no spectral simplification. All hidden components and both complete pocket kernels remain. Strict nesting is included only in conclusion3's conditional support statement; no separate nested uniqueness theorem is asserted.

## Dependencies and read boundary

- Exact T030 packet, seven aliases and OBJECT_AND_SCOPE: FULL, READ_RECORD_001.
- C033 `inputs/c107/C033/EXPOSED_COMPONENT_COMPLETE.md`: FULL including its complete signed-frequency/harmonic-lift proof of finite own-boundary vanishing order and Lemma A's no-tangent-second-zero-sheet proof. Current SHA256 afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c. We use those proofs, not their historical verdicts. The lemma requires a nontrivial real Helmholtz solution smooth to its own one-sided smooth zero wall; no analytic wall or uniform order is assumed.
- Elementary constant-coefficient interior elliptic regularity, analyticity and continuation from a zero open set; smooth own-wall regularity of the actual Dirichlet solutions. No global H2 assertion for Wj or V is made.
- A004/M004/M006 were FULL-read, but their conclusions are reconstructed below. C008 records the preceding full source-separation attack. No author agreement supplies a premise.
- Exact C097 E_STATEMENT/E_PROOF, C084 R3 statement/proof, G002, C088 R2 PROOF and hidden-defect proof were FULL-read for the precise comparison below. C087's proof and the large reflected-curvature p002 alias are not imported. No new public theorem or executable calculation is used here.

## 1. Whole Sobolev source equation and the orientation test

The own zero Dirichlet traces give Wj in H1_loc(R^3). Its weak source equation is

    L Wj = qj delta_Gammaj,      L=Delta+k^2,
    L V  = q1 delta_Gamma1 - q2 delta_Gamma2.          (10.1)

Indeed, in the integration-by-parts formula over Gj the inner normal is -nuj. The zero value removes the double-layer term and the remaining surface source has the displayed plus sign. The qj are actual smooth own-wall functions, in particular members of whole H^(-1/2)(Gammaj); they are not independent loads. Whole smooth-wall value traces of V lie in H^(1/2). These equations do not multiply an arbitrary critical Sobolev trace by a discontinuous mask.

Shrink a common open patch to a signed-distance chart with t>0 pointing into G1. Curvature changes neither the unit-normal traces nor the invariant surface delta coefficient. The following table uses one fixed normal +partial_t for the derivative jump:

| Orientation | V on t>0 | V on t<0 | partial_t V at 0+ | partial_t V at 0- | Source coefficient |
|---|---|---|---|---|---|
| Same sides, nu2=nu1 | U1-U2 | 0 | q1-q2 | 0 | q1-q2 |
| Opposite sides, nu2=-nu1 | U1 | -U2 | q1 | q2 | q1-q2 |

In the second row partial_t U2=-q2, so partial_t(-U2)=q2. Replacing the source by q1+q2 would be a sign error. Both rows have zero value trace; there is no derivative of delta. Only an open chart away from the edge of the common patch is used, so no edge compatibility has been silently strengthened.

## 2. Paid source-specific step: same-side open cancellation creates a known equality component

Suppose q1-q2=0 as a distribution on a nonempty relatively open subpatch P0 of a SAME-SIDE common patch. Actual smoothness makes this equivalent to identically zero there, not just vanishing at selected points. Choose an ambient ball B whose only wall sheet lies inside P0. Equation(10.1) gives L V=0 in B. Here, and only after this source cancellation, elliptic regularity makes V analytic throughout B. It vanishes on the open common-material half of B, so V=0 on B.

Consequently U1=U2 in the common-fluid half-chart and, by interior continuation, in the connected component J of G1 intersect G2 containing that half-chart. This conclusion has been DERIVED for this J. Far-field equality has not been used to infer equality in arbitrary hidden components.

Every Re Uj is nontrivial on every open part of Gj: otherwise interior continuation on connected Gj would make it zero throughout Gj, whereas at x_N=(2*pi*N/k)d one has Re Uj(x_N)=1+O(1/N). Thus the nontrivial real solution hypothesis of C033's finite-order and tangent-sheet lemmas is paid by the unchanged unit plane and actual outgoing asymptotics.

## 3. The global continuation step, with J fixed throughout

Define C_J as the set of points where the two walls coincide on a neighborhood, their material sides agree, and the common fluid half-neighborhood belongs to this SAME known equality component J. It is nonempty by section2 and relatively open in each whole Gammaj.

For closedness, take x_n in C_J tending to x in Gamma1. Compactness of Gamma2 and continuity of both normal fields give x in Gamma2 and nu1(x)=nu2(x). At x put both local graphs in the form z=fj(s), material below, with fj(0)=0 and Dfj(0)=0. In a small cylinder the true common fluid z>max(f1,f2) is connected: raise two points to a fixed common height above both graphs, join horizontally, then descend. It meets J because common-fluid points near x_n approach x. Therefore this ENTIRE local common-fluid region lies in J; equality holds there.

If the open set f2>f1 accumulates at0, limits from this region to Gamma2 give Re U1(s,f2(s))=0 on that set. These points and the intervening vertical intervals lie in G1, so every evaluation is physical. C033's full Lemma A excludes such an accumulating tangent second zero sheet for Re U1. The other sign f1>f2 is excluded using Re U2. Hence f1=f2 near0; the same common half-chart stays in J, and x is in C_J. This proves closedness in Gamma1; the symmetric argument proves it in Gamma2.

For clarity, the imported Lemma A uses a smooth extension only to define boundary jets, not to continue a physical solution into material. Its averaged vertical derivative is flat at the accumulating point because it vanishes on the open positive-gap set. The first nonzero finite boundary jet, furnished by C033's FULL finite-order proof, is a harmonic polynomial with zero value on the tangent plane. Flatness gives zero normal polynomial there also, and the harmonic recurrence forces that polynomial to vanish, a contradiction. Neither a cone in the gap set nor division by qj is needed. This is reuse of the existing proof, not a new finite-jet variant.

Connectedness of both entire boundaries now makes the nonempty clopen C_J equal to both Gamma1 and Gamma2. The materials agree as well: the complement of this common surface has exactly the connected material Dj and connected unbounded fluid Gj as its two components, so the bounded component is the same for j=1,2. This contradicts D1 different from D2 and proves conclusion1.

The precise source-specific restriction is therefore

    supp_P((q1[p]-q2[p])|P)=P

in the relative distributional sense on each same-side common open patch P. It does not say the density is nonzero at every point. The actual coefficients remain those selected by the whole original forward problems.

## 4. Opposite sides: why the same inference has no starting zero set

On an opposite-side patch, conditional equality q1=q2 still makes L V=0 in a localized ball by the second row of the table. It gives a homogeneous analytic transmission field whose values are U1 and -U2 on the two different own-fluid halves. Neither half is common material; neither is an open zero set of V. Each actual Uj is nontrivial on every own-fluid open set, as already proved. The surviving normal Cauchy datum is q1=q2, not zero. Its common value cannot vanish identically on a wall subpatch, by the individual-source argument in section5.

Thus the implication

    opposite-side q1-q2=0 on an open patch => V=0 nearby

is not supplied by the PDE or the source equation. This diagnoses the failed implication without postulating that an actual same-data pair realizing this cancellation exists. In particular no conclusion supp(LV)=Gamma1 union Gamma2 is licensed. The proof of connected S below does not require it.

## 5. Whole-wall inclusion, retaining all hidden possibilities

First, an individual actual qj cannot vanish identically on any open own-wall patch. If it did, (10.1) for Wj would be homogeneous across that patch. Its zero material half would imply Wj=0 locally and then Uj=0 throughout connected Gj. This is incompatible with p+sj, |p|=1 and sj=O(1/r). This is the old actual-source non-silence mechanism, applicable on any own-wall patch, exposed or hidden relative to the other obstacle.

Suppose x in Gamma1 had an ambient ball B with V=0. If a point y of Gamma1 intersect B were outside Gamma2, a smaller ball disjoint from Gamma2 would force q1=0 on a nonempty open patch by(10.1), contradicting the preceding paragraph. Hence Gamma1 intersect B is contained in Gamma2. Shrinking about x, embedded smoothness makes the sheets coincide locally. Their material sides are locally either same or opposite.

In the opposite-side case, V=U1 on the G1 half, contradicting actual nontriviality. In the same-side case, V=0 gives equality on a common-fluid collar; section3 then forces D1=D2. Both are impossible. Therefore Gamma1 subset S; exchange indices for Gamma2. No hidden common-fluid component was deleted, and no transversal or finite-cell hypothesis was used.

## 6. Whole-support separation with correct global field and all modes

Same full far field gives U1=U2 outside a containing sphere by the complete outgoing spherical harmonic expansion, and then on E only by continuation. Hence V is compactly supported. As a compactly supported H1_loc field it belongs to H1(R^3).

If S were disconnected, it would admit a nonempty clopen partition S_A,S_B. These two compact sets have positive distance. Choose a smooth compactly supported chi equal1 near S_A and0 near S_B. All derivatives of chi vanish near the ENTIRE S, so on their support both V and its weak derivatives vanish. The H1 distributional product formula gives

    L(chi V)=chi L V.                                (10.2)

Both V_A=chi V and V_B=(1-chi)V are nonzero compactly supported H1 fields with their respective supports. Each entire connected Gammaj is contained in S by section5, so it belongs wholly to one part. If both walls were in one part, the other piece would be an entire homogeneous compact Helmholtz field, hence zero by elliptic regularity and continuation, a contradiction.

Otherwise relabel so Gamma1 subset S_A and Gamma2 subset S_B. They are automatically disjoint in this branch, and(10.1)–(10.2) give L V_A=q1 delta_Gamma1 with the COMPLETE actual q1. Define globally

    sigma1=W1-p,       L sigma1=q1 delta_Gamma1.      (10.3)

This H1_loc field equals the physical s1 only in G1 and equals -p in D1. No physical continuation is asserted. Equivalently, with L Phi=-delta, sigma1=-S1 q1; the layer sign is minus. The proof can use(10.3) directly and needs no separate layer inversion or interior nonresonance condition.

The difference H=V_A-sigma1 is an entire homogeneous H1_loc Helmholtz field and is outgoing beyond a containing sphere. Interior regularity makes it smooth. For EVERY spherical harmonic (ell,m), regularity at the center gives radial coefficient a_ell,m j_ell(kr); exterior radiation gives b_ell,m h_ell^(1)(kr). Equality of value and radial derivative at the sphere has determinant

    k [j_ell(z)(h_ell^(1))'(z)-j_ell'(z)h_ell^(1)(z)]
        = i k/z^2 != 0,             z=kR>0.

Thus a_ell,m=b_ell,m=0 for all ell,m, including radii where an individual Bessel value vanishes. Completeness yields H=0. There is no finite angular cutoff or discarded internal resonant eigenspace.

It follows that sigma1=V_A is compactly supported. Its restriction s1 to connected G1 vanishes near infinity, hence everywhere in G1 by continuation. The actual zero wall trace of U1=p+s1 would then give p|Gamma1=0, contrary to |p|=1. This excludes every clopen separation and proves conclusion3. All source cancellations on coincident patches are retained: they cannot arise in the separated branch because the allocated whole surfaces are then disjoint.

## 7. Exact predecessor comparison and limits

| FULL predecessor | What is carried | What is not silently imported |
|---|---|---|
| C033 complete exposed-contact proof | Finite own-boundary order; tangent second-sheet exclusion; common-height and clopen patch mechanism | Its printed exposed-set conclusion does not assert equality on an unknown hidden J. Section2 supplies that equality before the local proof is reused. |
| Exact C097 E_STATEMENT and E_PROOF | The same common-height/two-sign propagation mechanism with complete boundary dependency | E's printed theorem explicitly requires access to the unbounded E. It is not directly applied to hidden J. |
| C084 R3 full statement and seven-lemma proof | Cutoff constant near a whole filled component; vanishing commutators; actual unit-plane nonscattering contradiction; complete source allocation | Filled K-connectedness for connected materials is not itself S-connectedness. No connected interior or lawful regrouping follows from the refinement. |
| G002 full eigendomain proof | Nonzero actual own-fluid pockets and complete spectral spaces used in C002/C007 | It supplies no independent pocket loads, uniform overlap bound or contradiction for a connected compact defect. |
| C088 R2 full PROOF and hidden-defect proof | Whole H1 zero extensions, H^(1/2)/H^(-1/2) traces, actual versus free source distinction, individual source non-silence, retention of hidden cells | The hidden-only source exclusion tests one actual qj; it does not itself prove this relative q1-q2 restriction or exclude the full coupled actual compact defect. The common-background optical-theorem shortcut remains invalid. |

Classification: the hidden same-side source consequence is an adaptation of the old common-patch argument after a legally derived equality premise. Connected S is a scoped refinement from filled-support decomposition to actual-support decomposition, using the old cutoff and actual-source mechanisms. This does not establish new uniqueness coverage, a new proof method, quantitative separation, or world/corpus novelty. All present assessments are author-only.

C007's fixed-geometry positive bound is still compatible with a nonzero connected S. Neither it nor the present result yields V=0 on hidden fluid. C006's transverse kink remains: own smooth Uj does not imply global H2 for V or H^(3/2) for a cross-wall trace. The regularity upgrade in section2 occurs only after the local complete source cancels, not across general original interfaces.

## First paid and unpaid lines; reproduction

First paid nonautomatic implication: an actual same-side open cancellation q1[p]-q2[p]=0 gives local zero-extension homogeneity, establishes equality in its particular J, and the fully grounded clopen patch argument forces equality of the whole CB materials. This pays conclusion1 and the essential hidden-patch case of whole-wall inclusion.

ONE first open arrow toward the original target: exclude or realize a connected compact ACTUAL defect satisfying every original-p pocket/hidden Cauchy and whole-source relation for different lawful CB materials. None of conclusions1–3 closes that arrow.

Reproduce the two fixed-normal rows; apply local homogeneity only where the complete relative source vanishes; keep J fixed in the common-height proof; select a genuine clopen separation of all S; compare V_A to GLOBAL sigma1=W1-p; then check both spherical Cauchy traces for every mode. Retain C002/C003's complete pocket/kernel spaces and C006's regularity limits. No numerical or executable mathematical computation is claimed.
