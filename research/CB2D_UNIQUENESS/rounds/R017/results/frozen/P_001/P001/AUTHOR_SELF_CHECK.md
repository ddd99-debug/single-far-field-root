# Author self-check; not independent review

The author rechecked the following before freeze:

1. **Normals and constants.** The inner annular normal is reversed, while the material sources keep their original orientation. The sesquilinear cross-flux coefficient is 1/(4pi), and the bilinear plane evaluation is at -d. The shifted far field is exp(ik theta.h)F, while the incident plane picks up exp(ik d.h).
2. **Translation domain.** The finite-shift identity is restricted to |h|<delta, so the shifted inner material remains inside Omega. The global zero extension explicitly restores the inner surface source. No translated field is put into the fixed Dirichlet kernel without its changed traces.
3. **Both real phases.** In the actual basis, B=M11+M22+i(M12-M21), A=M11-M22+i(M12+M21). This gives the matrix sign and determinant stated in (3.5). Arbitrary bases transform by real congruence.
4. **All Fourier variables.** The source cross-spectrum is Q_D times conjugate(Q_Omega). It is nonnegative only on the physical circle. Compactly supported autocorrelation testing justifies the full off-shell sign reversal and retains all tails. The diagnostic has COMPLETE kernel dimension two by the stated all-mode comparisons.
5. **Physical scope of the diagnostic.** Its source sheets come from a specific annular eigenfield. They are not the original-plane obstacle responses, and their equal source radiation is not B. No numerical or physical forward solve supports a terminal claim.
6. **High-order wall zeros.** The analytic blow-up factors the entire vanishing order, and the directional root of the harmonic leading polynomial is simple. It does not divide by the actual normal trace. Finite outer common zeros are derived at a hypothetical endpoint, not assumed.
7. **Reflection body.** R=-W(x,-y) has LR=(V-V_ref)R, and the correction has the opposite forcing with zero Cauchy data. The curvature formula follows from log f' and Cauchy-Riemann. A partition-of-unity lifting retains partition and cutoff derivatives. The complete spectral complement includes the negative spectrum; no coercivity or missing-mode deletion is claimed.
8. **Evidence scope.** All new results are author-level. Input byte matching is operational evidence only. The paper download and scalar invocation did not produce a read paper or a successful arithmetic log. Neither failure has been turned into acceptance or refutation.

No complete original blueprint exists. No whole-problem verification or two-fresh-nonauthor audit was invoked. The single open arrow in RESULT.md remains open.
