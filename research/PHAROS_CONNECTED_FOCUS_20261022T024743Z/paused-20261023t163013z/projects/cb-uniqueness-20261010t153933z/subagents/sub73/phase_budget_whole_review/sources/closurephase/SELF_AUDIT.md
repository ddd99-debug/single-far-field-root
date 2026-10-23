# Internal stress tests

This is an author self-audit, not independent verification.

1. The residue sign is R=U_B-U_D. Thus R=-E_BT,
   R_D=+E_D(q_Da), R_B=-E_B(qb), and the mixed optical integral has
   the minus sign -2 gamma Re integral F_Dprime-source conj(F_Bprime-source).
2. The material scalar conormal derivative has -H b q; the density adds
   +H b Phi. Curvature cancels in the phase density but remains in
   the |q|^2 density as -H b |q|^2.
3. All kernels use physical area. Transpose reciprocity is bilinear,
   not a Hermitian self-adjoint outgoing DtN assumption.
4. The optical mean is +Pi for Phi and -Pi for ell_B(R).
   The centered analysis source T-i(Pi/m)q is not a legal real velocity.
5. The normalized density rho moves. A-circ includes -Pi beta_b.
   Its order-one symbol is Phi-2Pi rho, not simply Psi.
6. The mixed field derivative of the independent Eulerian residual is
   zero. Its squared radiation norm has a nonzero cross term; no
   contradiction exists between these two facts.
7. At q=0, rho=beta_b=0. Thus centering cannot remove M at that point.
   At q=T=0 the first local phase derivative vanishes, while the
   constructed mixed coefficient does not.
8. Outer zeros are never assumed to exist on ac6's first output.
   The theorem includes every zero present, and its corresponding
   nonvanishing statement is conditional on choosing such a point.
9. The real outer bumps come from the complete singular-plus-radiative
   kernel argument. The m=0 extension is proved internally. The two
   coefficients in the linear combination are real and have the
   explicit determinant cost P14.
10. The inner bump is physical: a source product P_D(y,x)q_D(x)
    is first shown nonzero. No free complex phase is prescribed.
11. The supported outer bumps vanish near their evaluation point.
    The material surface is stationary there; its conormal can still
    change because the full outgoing solver is nonlocal.
12. The newly selected diagnostic b is not the accepted polynomial f.
    There is no claimed computation of that polynomial's mixed value.
13. Full K_D and the small positive inner scales enter the geometric
    and field costs. A tiny permissible parameter rectangle is not
    an affordable residual correction or a nonstagnating step.
14. The finite-loss inverse is open. Forward one-derivative estimates
    and S15 are not upper price bounds. A master-X residual does not
    by itself pay a near-wall Sobolev trace.
15. Full original residual descent additionally needs the negative
    real pairing in P§11's discussion; phase reduction alone does
    not establish it.
16. No symbolic/numerical computation, new literature theorem, verifier
    call, subagent, Goal change, frozen edit or automatic successor.
