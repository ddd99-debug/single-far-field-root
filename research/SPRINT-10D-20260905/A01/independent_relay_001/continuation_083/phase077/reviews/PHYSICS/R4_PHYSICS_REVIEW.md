# Independent physical review of frozen R4 and its complete carrying lemmas

Terminal verdict: CHECKPOINT.

**Finding:** the own-wall/joint-contact exclusion and separated-closure conclusions in frozen R4 Sections 1–5 have no identified proof gap under their exact hypotheses. The local auxiliary construction in Section 6 is also consistent. An ancillary exit sentence requires the conditional reading recorded below; S_DRAFT1 already gives that qualification. This review is not service acceptance or original completion.

Reviewed author file: tasks/R4/PROOF_FROZEN_V2.md, SHA256 **8e1f615c348662a32d454bd518190acb30b24cc9f6bffd624b516cca2b35a772**, read in full. The complete relevant carrying arguments were separately read and checked from staged carrying_inputs/C033_P.md, SHA256 **b5f7f3af282308ede31607404922070735ca859e668b5ad234b4d708ad4f433e**: the full finite-order Lemma 1, full no-tangent Lemma A, their stated physical/regularity prerequisites, and topology Section 2. No old verdict is a premise. An initial whole-file tool output was truncated; the required sections were then reread separately without truncation. No claim is made to have independently audited every other theorem in that large source.

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE; requested gpt-6-astra/ultra; hidden backend UNVERIFIED. No verifier, nested model, helper or new reviewer-authored theorem is involved.

## Exact R4 hypothesis boundary

A is already admissible and F is its actual physical total field. In addition to a hypothetical original physical same-data pair, the proof assumes no candidate fluid in the OPEN common original material and the two prescribed equalities on retained private original material. It does not assume hidden-pocket equality. H must be a disagreement component. A j-face is relatively open in the candidate wall inside H and has an actual exterior half-neighborhood carrying Uj at every point.

The weaker open-material cover suffices: an open subset of G intersect D1 avoiding D2 cannot contain a point of Gamma2, because that would give nearby D2 points in the same open set. Hence it lies in the true G2 domain. The analogous statement is valid with labels interchanged. The proof does not silently strengthen this to availability at every joint-wall point.

The optional justification for zero-extension selectors also holds: on private material the analytic alternatives are 0 or the available Uj; an open zero choice would force the actual F to vanish everywhere, contrary to its unit-plane behavior. The nonzero locus of Uj is dense, and continuity handles its zeros. This is a restricted selector argument, not a claim about arbitrary same-data candidates.

## Complete finite-order carrying proof: independently checked

For the harmonic lift, let w=s^2-|x-y|^2 and define H,I,J exactly as in C033. Direct differentiation and integration give

    I=4 integral v(X dot grad v)w,
    s H'=(n+2)H+I/2,
    s I'=(n+2)I+8J+B.

The boundary sign is essential and correct. The Rellich vector is |grad v|^2X-2(X dot grad v)grad v; on the zero graph trace its outward flux is -(X dot nu)|grad v|^2. Moving that flux across the identity gives the displayed +B. Cauchy–Schwarz gives I^2<=16HJ, and therefore N'=B/(sH)+8J/(sH)-N^2/(2s)>=0 when X dot nu>=0.

The shifted center y=A r^2 e_n lies on the harmonic side and ensures that sign for every radius s<=r-A r^2: at a graph point it is controlled by x' dot Df-f+A r^2, and |x' dot Df-f|<=M|x'|^2/2. The fixed-center comparison is used only after differentiating in s, so the argument does not incorrectly differentiate a moving center.

The three radii r/4-a, r/2+a, r-a and the pointwise shifted-weight inequalities have the correct directions. They turn logarithmic convexity into

    log[G(r/2)/G(r/4)] <= (1+O(r)) log[G(r)/G(r/2)].

The dyadic products are uniformly bounded because the sum of dyadic radii is finite. This yields a fixed power lower bound for G(r), contradicting infinite-order vanishing. The lift exp(kt)u is harmonic in four dimensions and preserves the smooth zero-boundary and finite-Hessian hypotheses. Thus the full finite-boundary-order conclusion is justified without analytic boundary or a uniform order bound.

For the physical application, Re Uj is nontrivial on every original exterior open set. Otherwise interior continuation on connected Gj would give Re Uj=0 everywhere, contradicting Re Uj=1+O(1/N) at the far points (2pi N/k)d. The finite-order lemma is therefore applicable at each tested original wall point.

## Complete no-tangent carrying proof: independently checked

The smooth divided difference is defined on a full parameter disk using a smooth extension only for bookkeeping. On the accumulating open set of true-side secondary zeros its value is zero, so every derivative there is zero; continuity makes every derivative at the limiting parameter point zero. This works even for very thin or flat open sets and needs no cone assumption.

Let P_m be the first nonzero boundary Taylor polynomial. The original zero wall implies P_m(s,0)=0; taking true-side PDE derivative limits gives Delta P_m=0. Since both graph heights are O(|s|^2), the degree m-1 term of the divided difference is precisely partial_z P_m(s,0). Flatness makes this vanish. The harmonic recurrence in powers of z then forces P_m=0, a contradiction. No normal derivative is divided out and no homogeneous continuation through the original material is assumed.

## R4 attachment proof, including the joint case

Suppose a 1-face approaches q on Gamma1. Smooth candidate closedness puts q on the candidate wall. Since the face lies in G2, q lies either in G2 or on Gamma2, never inside D2.

If n_A=n1, the two walls have a common tangent graph chart. The approaching face projects to an open set with strictly positive true-side graph gap and U1 zero there. The checked no-tangent lemma for Re U1 gives the required contradiction. No global containment of candidate fluid in G1 is used.

If n_A differs from n1, v=n_A-n1 satisfies n_A dot v>0 and n1 dot v<0. A genuine open cone of candidate fluid therefore lies in old D1. The weaker cover places that open set in G2, and the prescribed branch equality gives F=U2 there.

At an exclusive point q in G2, one connected candidate exterior chart in G2 contains this open set and a sufficiently close face collar. Continuation makes F=U2 on that chart; the face collar also has F=U1, contradicting disagreement on H.

At a joint point q on Gamma2, opposite candidate/Gamma2 normals are impossible: if n_A=-n2, the same vector v gives n2 dot v<0 as well and creates an open cone in G intersect D1 intersect D2. This directly contradicts the open-material cover. Otherwise n_A+n2 supplies a common upward direction, so the local common exterior of candidate A and original D2 is the connected epigraph z>max(a,b). Both the private-material cone and an approaching face's exterior collar lie in this same chart after shrinking. Continuation is on G intersect G2, not on an assumed connected local H. Again it forces U1=U2 on an open part of H and then all H. This closes the joint-contact case.

The label-symmetric argument is valid. A limit on partial H must lie on Gamma1 union Gamma2; excluding its own wall leaves only the exclusive foreign wall. Compactness supplies positive distance for fixed candidates, not a uniform family estimate.

## Different-label closures and material sources

A common closure point inside H would lie in a connected small candidate exterior chart wholly in H; the two approaching labeled collars would make both original fields agree there. A common closure point on partial H is excluded by the two own-wall prohibitions. Thus the two closure sets are disjoint, and compactness gives their fixed-candidate distance.

All propagation occurs in fluid. A material face is required to have zero value but may have nonzero actual normal derivative. No old or new wall source is set to zero, and no Cauchy equality through material is imposed. Endpoint candidates have no faces inside H and remain valid vacuous controls. Equal-field pockets are explicitly excluded from the contradiction.

## Ancillary wording that must retain its qualification

R4 Section 5 says: “Its U1 side must exit H through the exclusive Gamma2 wall, while its U2 side must exit through exclusive Gamma1.” As a universal existence assertion for arbitrary small or floating faces, this does not follow from R4. The proved statement is: **if a labeled face closure reaches partial H, every such exit is on the exclusive foreign wall**. A compactly contained subface has no exit.

The exact integrated S_DRAFT1.md, SHA256 **0982d77beb14cd632b6bd6f1dd07cc7d85a3b2ff2f02f89b62d9fde9a8e14c69**, explicitly says “IF” and says it does not prove every face exits H. That is the correct selected scope. The new lead follow-through can separately establish existence for a maximal incident face of each retained component under an **actual split**. It must not retrospectively turn the raw R4 ancillary sentence into an unconditional theorem. The original author bytes and this qualification are preserved.

## Ancillary local example

The flat graph and U1=sin(kz) give a regular foreign-wall attachment with nonzero derivative k. The modified small ball can be chosen smooth, connected and inside a cube satisfying k^2 L^2<1. The stated one-coordinate Poincare bound gives coercivity of the Helmholtz form, hence the specified smooth-trace solution. Testing its negative part gives nonnegativity; Delta v=-k^2v<=0 and the minimum argument give interior positivity. The exponential annulus barrier has Delta b>=0 for large alpha and proves a strictly positive inward derivative, which can be scaled to 2k.

Thus the local second field is genuine and distinct, with its own wall derivative retained. It is an auxiliary boundary-value problem, not a coefficient-one outgoing original field. The final no-compact-plane-zero-wall argument for sin(kz) is correct. It blocks promotion of this local fixture to a complete zero-wall construction, without affecting the main own-wall theorem.

## Disposition and original scope

The complete carrying proof and the main R4 conditional conclusions pass this independent audit. Reuse the own-wall theorem with its exact weak cover/physical field hypotheses and the **conditional** exit phrasing. No other global obstruction or original-pair reduction follows. No verifier acceptance is asserted and no later source revision is covered automatically.

First original open arrow remains: a hypothetical actual pair -> a nonendpoint complete admissible branch-selected wall, or a necessary contradiction excluding the pair. The exact per-component existence strengthening is reviewed separately in FULL_REVIEW_LEAD_FOLLOWTHROUGH.md.
