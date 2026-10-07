# A009 — independent author reconstruction and attacks on M004

Evidence: AUTHOR_RESEARCH, NOT_SUBMITTED. M004 read FULL. This is an author contribution/check, not a nonauthor review or acceptance. The conditional statement is reconstructed below without a layer-potential dependency.

## Exact proposition

Assume the original actual same-plane same-data pair, connected whole Gamma1,Gamma2, and A004's separately proved inclusion Gamma1 union Gamma2 subset S=support(V), where V=W1-W2 is compact. Then S is connected, with arbitrary wall intersections, coincidences, handles and boundary-disjoint cases retained.

There is NO assumption or conclusion that support((Delta+k^2)V) is the whole wall union.

## Step1: compact separation, not a single selected component

If S is disconnected, by definition it has a partition into two nonempty relatively open sets A,B. Each is also relatively closed, and since S is compact they are disjoint compacts. Therefore dist(A,B)>0. This is a binary separation of the entire S; choosing one arbitrary component of an infinite family would not justify a positive gap.

Choose chi in C_c^infinity(R3), real, equal to1 on a neighborhood of A and0 on a neighborhood of B. Both V_A=chi V and V_B=(1-chi)V are compactly supported H1 functions and nonzero. Indeed any point of A is in the support of V, so its neighborhood where chi=1 cannot have V_A identically zero; the same argument applies to B.

## Step2: exact commutator and absence of a new interface source

For L=Delta+k^2,

    L(chi V)=chi LV+2 grad(chi).grad(V)+(Delta chi)V.

The transition derivatives of chi are supported off A union B=S. On that open region V and its weak derivatives are zero. Consequently the last two terms vanish as distributions. The same argument applies to1-chi. It does not rely on a nodal trace only, does not truncate any original wall and does not create a new physical interface.

## Step3: allocate COMPLETE walls, even if individual densities cancel

Each connected whole Gammaj is a subset of S, so it lies wholly in A or wholly in B. If both walls lie on one side, the other nonzero compact piece has homogeneous L everywhere. Interior elliptic regularity and analytic continuation from its outside zero set make it zero, contradiction.

Thus, after relabeling, Gamma1 lies in A and Gamma2 in B. They are now necessarily disjoint, regardless of whether disjointness was assumed initially. The source equations are precisely

    L V_A = q1 delta_Gamma1,
    L V_B = -q2 delta_Gamma2.

Coincident-source cancellation does not defeat this step: intersecting walls could not have been assigned to different separated support sides. No source-support equality was inferred.

## Step4: compare with a globally DEFINED mathematical extension

Define T1=W1-p on all R3. This is a mathematical extension, with

    T1=s1 on G1,
    T1=-p in D1,
    L T1=q1 delta_Gamma1.

It is H1_loc and outgoing at infinity. It is NOT the physical scattered field evaluated inside D1. This notation removes a possible ambiguity in M004's global use of s1=-S1q1: that layer field, when used globally, must have precisely this mathematical meaning.

The difference F=V_A-T1 is a global H1_loc distribution satisfying LF=0 and outgoing at infinity. Elliptic regularity makes it entire smooth and analytic. An entire homogeneous outgoing Helmholtz field vanishes: the imaginary Green flux over balls gives zero full far-field norm, followed by Rellich and continuation. Equivalently the regular all-mode spherical expansion has an incoming Hankel part unless each coefficient is zero. Both arguments retain every angular mode and require no interior resonance inverse.

Hence V_A=T1. Since V_A is compact, the actual s1 vanishes outside a containing ball. It solves homogeneous Helmholtz in the connected OWN G1, so s1=0 there. The entire original Dirichlet trace then gives p|Gamma1=0, contradicting |p|=1. This proves S connected.

## Hostile checks and dispositions

- Infinite support components: use the clopen binary separation above, so no zero-distance gap is assumed.
- Nonempty pieces: support is closure of the nonzero distribution; a support point and constant cutoff give a nonzero localized piece.
- Low regularity at walls: the product rule is distributional for H1_loc V and smooth chi; its transition is in an open zero region.
- Hidden common fluid: every hidden contribution in V belongs to A or B with the rest of its actual support. No value or normal on H is deleted.
- Common same-side/opposite-side patches: no source-support upgrade is made; whole-wall allocation alone is used. If split, the two original carriers are disjoint automatically.
- Radiation: only T1 outside a containing ball is required outgoing. Its interior value -p is mathematical bookkeeping and no physical field through solid is invoked.
- Uniqueness of the source problem: it is proved by entire outgoing uniqueness after subtracting two globally defined distributions with EXACTLY the same source.
- Actual fixed p: the final contradiction uses the actual own forward solution and a nowhere-zero coefficient-one plane. A free nonradiating layer density would not justify it.

No unsupported implication was found in this exact conditional reconstruction. This finding has author status only. A004's whole-wall inclusion and its complete finite-order/common-patch dependency remain separate carrying obligations.

## Minimal dependency boundary and terminal limits

After whole-wall inclusion is supplied, the proof uses only compact-set separation/cutoff, the exact two original zero-extension sources, connected whole walls, elliptic regularity/continuation, entire outgoing uniqueness, and nonzero actual plane incidence. It does not need the boundary-disjoint classification, C084 regrouping, a layer-potential theorem, smooth artificial comparison cells or a spectral decomposition.

The result forbids a spatially separated localization of the ACTUAL compact difference. It does not imply connected int(S), connectedness of a filled active block, positive neck width or any legal recombined obstacle. Those stronger assertions do not follow from the proof.
