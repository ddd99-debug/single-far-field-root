# Mathematical review of the new Pharos task

Reviewer: `/root/uniqueness_strategy`. Reviewed in full: `deliverables/PHAROS_CB_FOUNDATIONS_CONTINUATION_20261011/TASK.md` and `RESEARCH_STRATEGY.md`. This is document review, not a Pharos theorem acceptance, native verification, formalization or authorization to start services.

## Verdict

No blocking mathematical error found. The task correctly authorizes discovery of a new proof mechanism without pretending that a producer already exists. It explicitly distinguishes old automatic identities from an additional physical constraint, and it starts X after the already completed C075 formal system. General N/X/CB/SC remain unproved.

The middle-history coverage is now frozen separately in `FULLHISTORY_C065_121.md` and `fullhistory_c065_121_claims_coverage.json`. It includes 108 extra complete new-declaration/final-result/errata paths in addition to the 71 top-level overview files. Full mathematical reconstruction and declaration-only review are explicitly separated. C111's complete new proof and two actual review reports have the separate cross-agent supplement.

## 1. N: the single-layer sign and conjugation defect are correct in scope

Take material-to-fluid normals on both complete walls, and

\[
\Phi_k(x-y)=\frac{e^{ik|x-y|}}{4\pi|x-y|},\qquad
(\Delta+k^2)\Phi_k=-\delta.
\]

For any complexified full Dirichlet shell mode v, write q_±(v)=∂_(ν_±)v. Its zero extension obeys

\[
(\Delta+k^2)\widetilde v
=q_-(v)\,dS_{\Gamma_-}-q_+(v)\,dS_{\Gamma_+},\qquad
\widetilde v=S_+q_+(v)-S_-q_-(v).
\]

Thus the draft's sign is correct. In the strictly nested CB case Γ_+ is the entire outer material boundary, not just a central wall with a separate common obstacle outside it. For actual matching, the interior branch P(v)=S_+q_+(v)|_(D_+) equals the original coefficient-one plane. This is the old exact interface, not a new lemma.

A useful explicit calibration of the proposed first calculation is the following identity. Define

\[
A_v^\pm(\omega)=\int_{\Gamma_\pm}e^{-ik\omega\cdot y}q_\pm(v)(y)\,dS_y,
\qquad \mathcal H a(x)=\int_{S^2}e^{ik\omega\cdot x}a(\omega)\,d\omega.
\]

The compact shell identity gives A_v^+=A_v^-=A_v, and direct conjugation of the fundamental solution gives

\[
P(v)-\overline{P(\overline v)}
=\frac{ik}{8\pi^2}\mathcal H A_v.
\]

The constant follows from

\[
\frac{\sin(k|x-y|)}{4\pi|x-y|}
=\frac{k}{16\pi^2}\int_{S^2}e^{ik\omega\cdot(x-y)}\,d\omega.
\]

All these equalities are valid on the complete interior D_+, or as its analytic germ. They neither assert that the right side belongs to P(E_C) nor that P(E_C) is closed under conjugation. They give no sign or atom exclusion. They are baseline identities to compare with MATH003/C087, not a claim of new progress. The draft's warning against assuming closure is necessary and sufficient.

## 2. The single-sequence consumer is algebraically sound

Let L be complex linear and Hermitian on spherical polynomials, L(1)=0, and conditionally positive at d in the exact stated sense. On S², s=(1+d·ω)/2 belongs to [0,1]. For every integer N≥1, s-s^N≥0 and vanishes at d. Therefore

\[
L(s^N)\le L(s),\qquad
L(s)=\frac12L(d\cdot\omega)=-\frac12L(1-d\cdot\omega)
=-\frac12D_L.
\]

The displayed inequality in both files has the correct sign and factor. For a separately proved physical D_L>0, a producer establishing L(P_N)→0, or L(P_N)>−D_L/4 for even one N, yields a contradiction. Boundedness alone does not. The draft correctly requires the original full-source formula to prove strict positivity and its exact constants rather than deducing it from abstract conditional positivity.

This remains a consumer of an old fact. In the full CPP class a strong enough endpoint decay may already imply L=0, as the recent endpoint diagnostic shows. The proposed advantage is a more precise producer target, not a weaker theorem already obtained. The task explicitly states that distinction and does not reinstate an H^-1 assumption.

## 3. X begins after the genuine old formal work

C075 already supplies the rational-angle recursion, all later orthogonal forcing, smooth matching through finite-order twist zeros and the finite periodic matching system. The task correctly does not offer these as new work. The actual new link would be stable restriction, convergence/realization at a specified scope, analytic elimination, or propagation of an actual relation through safe fluid boxes and into the original incoming channel.

The C076 and C084 mechanisms are accurately described. C076 needs the special sparse frequency set and a bounded-below restriction on every arc. A set such as 3Z does not inherit this. C084 uses a globally defined differential rotation generator, a finite algebraic resultant and a far-field radial phase argument; it does not authorize arbitrary continuation of geometric coefficients or discrete rotated evaluations through material.

The complete incoming coefficient and Gram normalization are correct for a sphere centered at the original coordinate origin:

\[
a_{\ell m}=4\pi i^\ell\overline{Y_{\ell m}(d)},\qquad
\frac{\|a_\ell\|^2}{2\ell+1}=4\pi.
\]

Two equal rows therefore give 4π times the all-ones 2×2 matrix, with eigenvalues 8π and 0. The task correctly targets the common direction rather than the already-zero difference.

## 4. Three small wording improvements recommended

1. **Sphere center:** specify the expansion sphere is centered at the original origin. If an arbitrary center o is used, both coefficient rows acquire the same factor exp(ik d·o); their Gram matrix is unchanged. This avoids repeating the historical omitted-center-phase error in C084 follow-through.
2. **Actual jets versus arbitrary formal jets:** after asking whether the recursion converges, add that a proof need only treat the jet carried by an actual hypothetical pair, or an explicitly defined candidate subspace. It is not authorized to presume that every C∞ formally compatible jet is convergent. The task currently forbids automatic convergence, so this is clarification, not a blocking defect.
3. **Flat twist zeros/local phase guard:** C075's full smooth periodic matching classification requires finite-order twist zeros; its truly flat-zero conclusions are only the stated necessary flatness relations. Keep that scope explicit. Also retain the prior exact local cylinder/plane Bessel model as a logical check: two independent real phases can vanish on two local orthogonal sheets. This is an auxiliary local Helmholtz model, not a CB physical counterexample or an instruction to construct one. General phase-rank one cannot be obtained just by adding jet orders.

## 5. Scope and execution conclusions

C023's all-original-class fibre-finiteness statement was additionally checked directly in its original S.md; the draft's use is not a mistaken substitution of B01's older fixed-component bound. If all X cases were eliminated, the remaining CB fibre would indeed be a finite total inclusion chain, but it could still have two members. The task explicitly preserves that final N obligation.

The new task does not relabel the finite-component C093–095 construction as CB, does not drop its remote common sources, does not turn the OLD_SECTION C105/C111 branches into pure-plane endpoints, and does not infer source regularity from a real-phase Gramian. It permits exploration and meaningful intermediate proof production while keeping the entire problem and finite execution boundary intact. I recommend the draft after the minor clarifications above. This review introduces no additional mathematical precondition; reading or delivering these files does not start the stage.

## Final revision check — frozen

I read back the revised passages in both task files. The three recommended clarifications are now present in `RESEARCH_STRATEGY.md`: the common sphere is centered at the original origin with the correct optional center phase; convergence is scoped to actual-pair jets or an explicitly defined subspace; finite-order and infinitely flat twist zeros are distinguished, with the auxiliary Bessel two-phase guard retained.

The revised N section explicitly defines the material normal, the sign of the fundamental solution, the interior domain of P, and the exact `ik/(8π²)` conjugation defect. The accompanying sine-kernel calibration has the same sign and constant. The new C020 notice correctly treats the entire-compatible coefficient space A+iA and `dim_R A≥2` as older input, not as new work; it also explicitly records that its complete proof must be opened/imported before becoming a carrying premise. The TASK now directs the first report beyond that old decomposition. This does not imply conjugation closure of the image P(E_C).

No new blocking mathematical issue was introduced. The documents are mathematically ready for the root's planned delivery. This ends my task review; no further optional mathematical checks, service actions or research extension are requested by this review.
