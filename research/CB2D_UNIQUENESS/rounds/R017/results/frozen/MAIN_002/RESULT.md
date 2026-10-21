# R017 MAIN001 — CHECKPOINT

Date: 2026-10-21. Original main `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`; original problem `cb2d/CB2D-R001-20261016`. Activation `CB2D-R017-20261021T073820Z-74452e8e`. T0 07:38:20Z; hard end 13:38:20Z. This is the first-stage handoff, **not** round termination. Requested gpt-6-astra/ultra; backend weights UNKNOWN.

## Actual mathematical work

The full proof is [PERSONAL_DERIVATION_001.md]\(PERSONAL_DERIVATION_001.md\). It reconstructs the standard complete-kernel GL(2,R) endpoint equivalence, including weak gluing, recovery of the actual inner source, and independence of the two phases using decay rather than conjugate outgoing radiation. This entry is not counted as new progress.

Two distinct attacks were executed:

1. **Full real-source/atomic-input attack.** For the actual source \(q=a+ib\), with the complete real and regular parts \(S=\mathcal Y+i\mathcal J\),

   \[
   \mathcal Ya-\mathcal Jb=\cos(kd\cdot x),\qquad
   \mathcal Yb+\mathcal Ja=\sin(kd\cdot x).
   \]

   The retained term exactly pays
   \[
   \int(a\mathcal Ja+b\mathcal Jb)=\|F\|_2^2/(8\pi)>0.
   \]
   For the complete annular basis, \(\mathcal J_\Sigma\beta_j=\mathcal J_\Gamma\alpha_j\), not zero. Hence deleting the smooth regular term or treating two equal radiations as an opposite-sign defect is invalid. This is a precise diagnostic, not new source nonmembership.

2. **Finite common physical dilation at a hypothetical original match.** Put \(\lambda=\rho k\), using exact scaling to keep the physical input at the original \(k,d\) and unit amplitude on both dilated materials. For the actual inner field \(w_\lambda\), old matched annular field \(w\), outer trace \(T_\lambda\), actual outer source \(q_\Omega(\lambda)\), and full residual \(R_\lambda=F_D(\lambda)-F_\Omega(\lambda)\), the strongest finite relation is

   \[
   \mathcal B_\lambda(R_\lambda)
     =(\lambda^2-k^2)\int_Aw_\lambda\overline w
      +\int_\Sigma T_\lambda
         [\overline{q_\Omega(\lambda)}-\overline{q_\Omega(k)}],
   \]
   where \(\mathcal B_\lambda(H)=H(d)-i(H,F_\Omega(\lambda))/(4\pi)\). Both actual optical identities close this as

   \[
   \boxed{\frac{\|R_\lambda\|_2^2}{8\pi}
     =(\lambda^2-k^2)\Im\int_Aw_\lambda\overline w
      +\Im\int_\Sigma T_\lambda
         [\overline{q_\Omega(\lambda)}-\overline{q_\Omega(k)}].}
   \]

   The conditional derivative is \(\mathcal B_k(\partial_\rho R|_1)=2k^2\int_A|w|^2>0\). The infinitesimal dilation mechanism is historical/standard, not a new exclusion. The finite formula retains its actual source-change and volume compensation. It permits an isolated matched pair and supplies no finite-step construction or universal bound.

The original unit plane enters the coefficient-one \(H(d)\) and the two cosine/sine source equations. The second complete wall enters the compact annular source identity and the actual inner field in the finite Green identity. All complementary modes, normal zeros and full Hankel terms remain. No field is artificially confined to the old two-dimensional kernel away from the matched point.

## Status and exact limitations

| Target | Status after this stage |
|---|---|
| N2[2], arbitrary legal strict nesting with complete real kernel dimension two | UNPROVED |
| U / original CB2D | UNPROVED |
| B, exact original-plane distinct counterpair | NOT CONSTRUCTED |
| Certified near-root | NONE |
| General N2 / X2 / X0 / M | UNPROVED; no reduction or new exclusion |
| U/B/N/P/D classification | D only; U/B/N/P not claimed |
| Newly excluded individual original pairs | 0 |
| New independent review / whole verification / Lean | NONE |

All new text is AUTHOR_RESEARCH. The old R005 C same-source/S/original-mu scope and all other old restricted results are unchanged. R016's source-event full independent replay remains missing after EPERM; no replay or repair was attempted. R016's cyclic family remains excluded at its inherited scope and was not reopened. The unchanged problem retains all hidden fluid in general X2; the present annular calculation does not identify such fields.

## First open arrow and single next decision

The first open terminal arrow remains: the **original actual** all-wall relation \((\Re q_\Omega,\Im q_\Omega)^T=C(\beta_1,\beta_2)^T\) must be excluded or realized on legal distinct geometry. Here the attempted atomic obstruction is paid by the nonzero regular source, while the finite-dilation obstruction only gives a crossing compatible with a root. The exact remaining finite terms are the complex annular mass and the changed actual outer-source integral in the boxed formula; neither has an independent bound usable for exclusion or controlled realization.

**Decision:** freeze this first draft for the scheduled P/C/R exchange; drop these two identities as standalone terminal mechanisms and use their explicit retained terms to test the forthcoming actual source/geometry claims. No current P/C/R draft has been supplied or reviewed. This is not an instruction to stop R017, a new seed campaign, or a request for a generic inverse theorem.

Only analytic calculations were performed; no numerical source computation, physical matching search, role launch, memory/search API, verifier, Git, Goal or service action occurred. Local hash checks bind bytes, not mathematical acceptance. No publication, Goal pause or stop is claimed.
