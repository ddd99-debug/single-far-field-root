# Additive correction: the exact numerical baseline is spectrally excluded

Terminal verdict: **CHECKPOINT**. Original problem remains **UNRESOLVED**.

This additive note corrects the interpretation of R5's selected baseline. The frozen `RESULT.md`, `GEOMETRY.md`, `STATE_DELTA.json`, numerical source/data/logs and original `CHECKSUMS.sha256` are preserved unchanged. Read this note with them. No new solver run or geometric control was performed.

## Exact inputs read

- Root's complete `../../ROOT_SELECTED_GEOMETRY_SCREEN.md`, SHA256 `72e738f41ecf79048f0faa8dc665ad5c5f488cfa0cf7ec54861d2ccbac782bbb`.
- Independent nonauthor `../../reviews/GEOMETRY/R5_SELECTED_GEOMETRY_SCOPE_REVIEW.md`, SHA256 `06abbf39542795d69ee4d0d822dbec96b46fa864c30ba51bd315dc7c87634fd5`.

Both were read in full. This note adopts their exact selected-geometry conclusion and scope. It does not elevate an author report to a native verifier return.

## Corrected mathematical conclusion

For the actual dimensionless R5 baseline, let

R(n)=5+(3/5)(3z^2-1)/2+(2/5)x(x^2-3y^2)+(1/4)xz,
Omega={R(n)<r<R(n)+pi}.

The complete shell satisfies **lambda1(Omega)>1**, so its complete Dirichlet eigenspace at eigenvalue1 is **E(1)={0}**. Consequently the actual coefficient-one-plane full far-field difference of these two exact obstacles is **qualitatively nonzero**. This conclusion is independent of the approximate solver and its unsuccessful error certificate.

The exact equality audit is as follows. For every v in H1_0(Omega), w=r v on each ray has interval length pi and zero endpoint traces. The radial identity and interval Poincare inequality give

integral r^2|partial_r v|^2 dr = integral |partial_r w|^2 dr >= integral |w|^2 dr.

The omitted angular energy is nonnegative, so lambda1>=1. Equality would force zero angular gradient and w=C(n)sin(r-R(n)). The verified bound max R-min R<=9/4<pi supplies a common complete spherical band. On that band the zero angular gradient forces the sine/cosine coefficient pair to be independent of n. A nonzero pair forces R constant modulo pi and hence constant by continuity, contradicting R(e3)=28/5 and R(e1)=51/10. A zero pair forces v=0. Compactness and attainment of the first eigenvalue then give strict lambda1>1.

Under hypothetical equal far fields, Rellich and continuation identify the actual fields in the exterior of the larger obstacle. The genuine smaller-obstacle field, which is physically defined on the whole shell, would then have zero trace on both complete walls and be a nonzero element of E(1). Nonzero follows from connected-exterior continuation and the coefficient-one plane at infinity. This contradicts E(1)=0. The original fixed k,d scaling changes the shell width to pi/k and gives lambda1>k^2, E(k^2)=0 and qualitative Delta!=0.

This is an **old-tool application to the particular baseline**, as independently traced to phase075/tasks/C2/PROOF.md Lemmas3–5. It is not a new main inverse theorem. The stronger E=0 conclusion uses this baseline's nonconstant radius and common spherical band. Width<=pi/k alone does not imply E=0: the concentric equality shell has a radial eigenfunction at k^2, while the old physical two-phase argument still excludes its original-plane same-data return.

## What changes and what remains unproved

The earlier numerical conclusion that the error bound swamps the computed norm remains accurate. It must no longer be read as leaving qualitative nonvanishing of the actual baseline unresolved: the exact shell argument settles that fact. It supplies no numerical lower bound for ||Delta||, does not validate the approximate norm21.896, and does not certify the multiplier implementation or reported error-bound integers.

The suggested outer controls a0+a2 P2+a3 Re(x+iy)^3 were **not executed**. Positive nesting gap alone does not keep all ray widths at most pi. Controls increasing widths can leave this excluded class. Neither the root screen nor this note excludes all such unexecuted deformations, proves a successful one, or provides nonlinear error control. The baseline therefore cannot be presented as an unexcluded candidate or newly credible near-root.

**One first open physical arrow:** construct or exclude a legal distinct original-plane pair after leaving this explicitly excluded baseline class, retaining the complete actual response and all wall conditions.

Evidence: exact root argument independently checked for the specified geometry; no new native verification, formalization or numerical work in this additive correction. The added inventory lists the new note/delta/graph and hashes all preserved prior artifacts without rewriting their original checksum file.
