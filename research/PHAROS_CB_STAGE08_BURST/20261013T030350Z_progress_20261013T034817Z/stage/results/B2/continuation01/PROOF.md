# B2 continuation01 — first phase-breaking resonant origin

AUTHOR CANDIDATE IN PROGRESS. No native submission. The prior complete body,
including section 10 and Appendix A, is preserved byte-for-byte in
`frozen_prior/PROOF.md`; this file is the new principal mathematical body.

## First saved identities

Use B1's actual periodic wall-adapted frame, angle alpha=p*pi/q in lowest
terms, homogeneous transverse sections P_j, and H_j=Im(X+iY)^j. At EVERY
resonant degree j in q*N the exact reconstruction has the form

    P_j=R_j F_(j-2)+B_(1,j) C_j+A_j H_j.

The scalar A_j is the new resonant coordinate; all operators and geometric
coefficients are real. At nonresonant degrees use the full B1 formula (2.5).
Consequently there are finite real differential operators Q_(d,j) such that

    P_d=sum_(j<=d, q|j) Q_(d,j) A_j,  Q_(j,j)A=A H_j,
    L_j A_j= -sum_(h<j, q|h) T_(j,h) A_h =: f_j.        (I)

Here L_j is precisely B1's complete first-resonance operator; T_(j,h) is
the degree-(j+q) defect of the complete reconstructed h-origin column.
All lower states, k terms, metric derivatives, and wall-composition terms
remain in T. Neither f_j nor the independent homogeneous coordinates may
be dropped.

On wall 1, with its original unit normal and graph parameter t,

    [t^(j-1)]q_1=j A_j + sum_(h<j) S_(j,h) A_h,         (II)

with real finite differential operators S. Taking every s derivative makes
this a triangular equivalence between ALL mixed (s,t) source jets and ALL
resonant amplitude derivative jets. A rank-one statement about A_n alone
is therefore inadequate.

For a regular finite transport Y'=B Y+f, B real, the full exterior matrix is

    W=Im(conj(Y)Y^T),
    W'=BW+WB^T+Im(conj(f)Y^T+conj(Y)f^T).              (III)

When the earlier rows are included as state variables, their forcing is
part of a block lower triangular REAL homogeneous system, not discarded.
The full W then satisfies W'=BW+WB^T. New origin coordinates are part of
the state and can make W nonzero even when an earlier diagonal block has
rank one. A complete derivation and first nonzero source coefficients follow.

The direct human override has been read: the old wallclock cutoff is
cancelled in this same Stage08; the current subscription/native hardlimit/
user stop remains controlling. max36 owns native review. This helper has no
submission or descendant authority.
