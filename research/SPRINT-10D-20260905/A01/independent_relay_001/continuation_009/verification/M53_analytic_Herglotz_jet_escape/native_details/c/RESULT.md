# Independent first-order certificate audit

RH_MODE = AUDIT_RH. Allowed history: current user-supplied mathematical packet only. Model policy: inherited gpt-6-astra / ultra. This report covers the bounded subtask assigned by the root verifier; it does not issue the complete proof verdict.

## Statement and hypotheses checked

For k=1, the first two positive roots a,b of j1, Psi=theta_x+i theta_y, U0=j1(r)Psi, and p=exp(i x_z), the supplied construction produces real analytic real velocities f_a,f_b and one smooth outgoing V on r>=a with (p+V)(R theta)=-j1'(R)Psi f_R on both spheres. The exact first-order coefficients X_l,Y_l satisfy a factorial bound C A^l/l!, as required by the later M47 construction.

## Sequential proof checks

1. Sections 1–2: the stated plus-sign density Psi/(4 pi i) gives U0. The roots are simple. The boundary derivative has the stated sign and incident part p-U0. The physical shape theorem is supplied elsewhere in the packet and audited separately.
2. Section 3: the all-degree Legendre identity gives the displayed triangular B. Complex conjugation in X=conj(BY)-p(a) gives exactly B diag(tau)-diag(conj(tau)) B at b. Keeping modes 0 and 2 is sufficient for this existence construction.
3. Section 4: direct expansion of L_(j-2)-L_j gives the three coefficients e_j+d_j delta_j+d_(j-2)delta_(j-2), -d_(j-2)delta_(j-2), and -(1+d_j)delta_j. Thus H and its low-row recovery are correct.
4. Section 5: the positive Hankel-square formula, beta integral bound for j_l, transfer ratio, denominator estimate and both delta/e bounds are valid. In particular 40(a/b)^2<15. The row bound <=30j H*_(j-2) and exact ratio H*_(l+1)/H*_l imply the stated monotone infinite-tail bound.
5. Section 6: the exact code was extracted from the current input packet and replayed using only the installed permitted interpreter. It completes with PASS. Every field, including all 128 inverse row-sum enclosures, equals both supplied JSON certificates. The independent analytic check confirms that all rows j>=130 and the two omitted finite-to-tail entries are bounded by 3900 H*_128<10^-200. The finite inverse norm <1000 therefore gives the full ell-infinity inverse by the Neumann series with norm <2000.
6. Section 7 and the later M47 A1 strengthening: R_j is bounded by C b^j/(2j+1)!!; dividing the adjacent forcing by e_j gives |q_j|<=C16^j/(2j-3)!!. Since (2j-3)!!>=(j-1)!, this has the form C A^j/j! after absorbing j. Also H*_(j-2)<=8^(2j-3)/[(j-2)!(j-1)!], so the actual whole-row estimate |S_j|<=|q_j|+30j H*_(j-2)||S||_infty proves the same factorial class for S. Shifts, multiplication by fixed polynomials and factorial tail summation preserve that class, proving |X_j|+|Y_j|<=C A^j/j!. This conclusion is stronger than, and is not inferred merely from, qualitative rapid decay.
7. Sections 7–8: the modal sums converge on real radial compact sets with all derivatives. Their identification with the outgoing spherical Poisson solution is valid. At either sphere the whole trace is |Psi|^2 K# + Psi^2 K = 2 Psi Re(Psi K). Thus f=-2 Re(Psi K)/kappa is real analytic and real on the entire sphere and vanishes at both poles. No division by Psi occurs.
8. Sections 9–11: sufficiently small real graph parameters give positive, nested radial graphs with connected exteriors. W=p+V-U0 has the exact incident derivative and both required traces. Outgoing uniqueness gives the common scattered first derivative, with the stated small-parameter scope.

## Findings and scope

No critical error or gap was found in this bounded algebraic, convergence and certificate subtask. No prior certificate status was used as a premise: the exact replay and finite-to-infinite argument were both checked. The result does not assert exact equality at nonzero parameter, graph admissibility at one, or a fixed-plane obstacle counterexample. The complete physical proof and external references are assigned to the root verifier and its other helper.

First unproved or false line in this audited subtask: none identified.

## Reproduction

From the verification workspace run:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260909T000405Z_5cb243a43a91/certificate_audit/certify_complex_dipole.py' --output 'results/20260909T000405Z_5cb243a43a91/certificate_audit/reproduced_certificate.json'
```

The source is extracted verbatim from the input fenced code, with a final LF. `fresh_certificate.json` is the independent replay, `replay.log` its raw output, and `comparison.json` records exact equality of all parsed JSON fields with both supplied certificates. No package or runtime was installed, replaced, upgraded or downloaded.

Terminal verdict for the finite certificate replay: CERTIFIED_NUMERIC.
