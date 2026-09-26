# R4 targeted check of R2 v1

Read in full: ../R2/STATEMENT_v1.md and ../R2/PROOF_v1.md, at 2026-09-26 13:01 UTC. This is author-side hostile support, not the independent final audit.

No critical error found in the two requested steps.

1. The point-source flux sign is correct with Phi=exp(ikr)/(4pi r), LPhi=-delta. The small-sphere outward normal for the punctured exterior is minus radial; its imaginary boundary term is -Im c, where c=ik/(4pi)+R. Hence Im R+k/(4pi)=k||G^infinity||^2. At a strict exposed wall of D2 lying in G1, the D2 Green far field tends zero, whereas the D1 Green source remains a nontrivial source in its true exterior. Thus Im(R1-R2) has the claimed positive limit.

2. The scaled-ball inverse gives sigma=U+a[3 grad U dot eta-4pi cU]+O(a^2). Mixed reciprocity at observation -d gives the EXACT bilinear factor U/(4pi), with no conjugation. The linear eta terms integrate to zero, yielding -aU^2+4pi a^2 cU^2+O(a^3). The common ik term cancels in the pair difference, leaving +4pi a^2 U^2(R2-R1). The source-free rank-one approximation alone would miss this actual self-return term.

3. The relative-boundary proof of an exposed strict-difference patch is valid even with arbitrary rough wall intersections and hidden fluid. It was supplied independently by R4, without a finite-crossing path or a transversality assumption.

Suggested clarifications sent to R2: explicitly state that an L2 sphere density gives a local H1 layer with the stated trace, allowing weak exterior uniqueness before q is shown physical. For joint real analyticity after reciprocity, H satisfies (Delta_x+Delta_z+2k^2)H=0 on G times G including the diagonal; this is elliptic in six real dimensions and avoids a separate parameter-series discussion.

Original-target boundary: the conclusion is a finite-radius changed-background separation of a HYPOTHETICAL original ambiguous pair. The false promotion would be 'some common ball breaks equality, therefore equality at the original C was impossible.' R2 v1 correctly does not make that inference.
