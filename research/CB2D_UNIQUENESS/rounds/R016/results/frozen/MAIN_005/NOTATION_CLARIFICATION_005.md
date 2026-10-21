# Present-dated operator-sign and determinant clarification

2026-10-21 UTC, R016 MAIN005. Same original main/problem. This note qualifies frozen text without modifying it. It is author clarification, not a new independently reviewed theorem.

## Positive physical and negative variational operators

MAIN004, SHA256 `3c9d5d15f253870e3781232ef192d827a159b44efe4fa5f150136adbf94b7a19`, defines in normalized coordinates

\[
L_0^-=-\Delta-1,\qquad
L_\varepsilon^-=-\operatorname{div}(a_\varepsilon\nabla)-J_\varepsilon.
\]

The bare `L(ph)=4 eta p h'` in its Section 6.3 must instead explicitly denote the **positive physical** operator. In the original complex coordinates, with \(p_w=\eta p\), \(h=h(z)\), and \(4\partial_z\partial_w p+k^2p=0\), the existing product rule reads

\[
L^+(ph):=(\Delta+k^2)(ph)=4\eta p h',\qquad
L^-(ph):=(-\Delta-k^2)(ph)=-4\eta p h'.
\]

Thus coordinator014's qualification is accepted. No positive-sign forcing is attributed to the negative variational operator. For a physical lift \(f\) and its pullback \(\ell=f\circ\Phi_\varepsilon\), the negative pulled-back operator includes the volume Jacobian: \(L_\varepsilon^-\ell=J_\varepsilon(L^-f)\circ\Phi_\varepsilon\), with the corresponding fixed-k mass term before normalization. This is not an assertion that a general lift is of the special form \(ph\).

The unsimplified MAIN004 off-root identity is unchanged. With \(v=w-\ell\), \(L_\varepsilon^-w=0\), \(\Delta L=L_\varepsilon^--L_0^-\), and the reference character resolvent \(R_2=(L_0^-|_Q)^{-1}\),

\[
L_0^-Qv=-Q\Delta L\,v-Q L_\varepsilon^-\ell,
\]
\[
Qq_\varepsilon=-B_0R_2Q\Delta L\,v+Q\Delta B\,v+E_T,
\qquad
E_T=-B_0R_2Q L_\varepsilon^-\ell+QB_\varepsilon\ell
       -Q\Lambda_{\mathrm{out},\varepsilon}T.
\]

In particular **\(-B_0R_2Q L_\varepsilon^-\ell\) remains exactly as written**. Its sign follows from \(L_\varepsilon^-(v+\ell)=0\); neither convention permits deleting the body forcing, lift, moving operators or outgoing trace. This notation clarification does not provide a new bound or physical correction.

## Comparison-matrix determinant

C003 `PERSONAL_CONSTRUCTION_003.md`, SHA256 `98b7c4fb0c0e1ae0f142a3f8e8d8fd055dc64aa2516ef599029ee6d1c8c8db54`, line 445, incorrectly attaches `.00031436145374` to the determinant of the inverse. The correct reading is

\[
J=\begin{pmatrix}-.0043806&.0148852\\.0052681&-.0896631\end{pmatrix},
\quad \det J=.00031436145374>0,
\quad \det(J^{-1})=(\det J)^{-1}.
\]

The row sums below 333 and 31 belong to \(J^{-1}\). The frozen `final_enclosure_003.js` lines 12–13 explicitly compute `det=J00*J11-J01*J10`, use that denominator for inverse row sums and label the output `J_determinant`. C003's subsequent degree sign and MAIN004's statement already use \(\det J\) correctly. No code or certificate byte is altered, and no numerical program is executed here.

This \(J\) is a comparison matrix. A conditional C0 degree argument still proves neither an invertible actual source Jacobian, uniqueness of the source zero nor nondegenerate symmetry-breaking splitting. The independent source-event execution gate remains incomplete as stated in FINAL_ADJUDICATION_005.md.
