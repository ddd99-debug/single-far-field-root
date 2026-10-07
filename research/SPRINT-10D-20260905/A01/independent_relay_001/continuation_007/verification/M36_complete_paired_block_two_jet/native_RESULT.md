# Independent verification result

Terminal verdict: PROVED.

Run: 20260908T195519Z_1ca4191f5375.
RH_MODE = AUDIT_RH.
Visibility: the complete user-supplied proof packet, local verifier instructions, and primary references. No previous verdict is a premise.
Mathematical roles: gpt-6-astra with ultra reasoning effort.

## Theorem and hypotheses

The accepted result is the complete smooth outgoing formal second-order criterion in the supplied statement. The wavenumber is 1; a and b are the first two positive zeros of j_1 in the exact stated rational brackets; h_l=j_l+i y_l uses the exp(ir)/r outgoing convention. A_R, B_R and M_R are arbitrary entire complex functions, and Q_R=bar(Psi)A_R+Psi M_R+Psi^3 B_R.

There exist a smooth outgoing Helmholtz field Z on r>=a and real smooth h_a,h_b on the whole sphere satisfying the two boundary equations if and only if q_b,1=tau_1 q_a,1 and the actual sequence C_l in equation (3) is rapidly decreasing in every polynomial weight. For the paired sectors, existence and uniqueness hold for arbitrary entire A_R,B_R and the angular amplitudes are entire. For the specified complete first derivative, the scalar l=1 condition is automatic.

## Proof audit

The checks follow the main proof and its carrying dependencies in their written order. Detailed deduction records are in audit_memory/statement_checks.jsonl and the dependency audit.

The exact E identity, its coefficient normalization, both conjugation steps, and the adjacent-residual recurrence agree. The zero d_1,d_2 remove the nonexistent lower variables; residual decay restores the two lowest original rows. The full Hankel estimate is derived from the positive finite identity by an all-order term-ratio bound. The e_j and delta_j estimates imply the complete row bounds.

Both supplied certificate programs were replayed separately using the installed interpreter and python-flint at 768 bits. The new program uses precisely d_j=(j-1)(j-2)/(4(2j+1)) and the 64-dimensional blocks 3,5,...,129 and 4,6,...,130. Every new inverse-row enclosure is below 5, and hence below the asserted 1000. The earlier first-order program uses its own different normalization and blocks; its row enclosures are below 8.

The common exact tail bound 30*130*H*_128 is approximately 4.41028987387e-273. For the new operator it bounds all omitted rows starting at 131, including their lower interface entries, and both omitted upper entries in rows 129 and 130. Monotonicity supplies the entire remaining tail. The stated Neumann argument therefore proves invertibility of the exact infinite operator with inverse norm below 2000.

The bounded solution of the normalized system has supergeometrically decreasing tails. Reconstruction gives outgoing spherical series, recovers every original row, and gives the whole-sphere identity Z_pair+Q_pair=2Psi Re(Psi^2 V_R). The resulting real h_pair is analytic at both poles. Homogeneous smooth paired data yield bounded tail sums, so the same inverse proves uniqueness within the pair.

For the central block, the ground-state comparison on (a,b) excludes a Dirichlet eigenfunction at eigenvalue 1 for every l>=2; this proves every Im(tau_l) denominator is nonzero. The scalar equations give c_l=C_l-iq_a,l. Smooth harmonic traces are equivalent to rapid polynomial decay under these polynomial normalizations. On a<=r<=L the Hankel quotient is bounded by exp(L^2/(l+1)), and each fixed radial derivative costs only powers of l. Thus the central reconstruction requires smooth decay only. Its divided zonal series extends smoothly to both poles. Projection onto m=1 proves necessity even in the presence of arbitrary additional sectors.

The first-order B identity, its different normalized operator, all original rows, full tail, and polar reconstruction were independently checked and its finite computational premise replayed. The exact load factorization, conserved current, integral projection factor 8pi/3, and tau_1=a^2 kappa_a/(b^2 kappa_b) prove automatic scalar compatibility. The Taylor coefficient convention R+epsilon f+epsilon^2 g gives h=g-f^2/R. Replacing W_p by W_p-U_0 is absorbed by h_new=h_old+f, including the additional m=0,2 load terms.

## References and physical topology

ArXiv theorem retrieval was performed first. Unrelated matches were rejected, then the cited primary sources were checked.

The exact coefficient identity, outgoing formulas and recurrences agree with [DLMF 10.49](https://dlmf.nist.gov/10.49), [10.50](https://dlmf.nist.gov/10.50), and [10.51](https://dlmf.nist.gov/10.51). Positive real arguments are used when replacing j_l^2+y_l^2 by |h_l|^2.

[Kirsch, Theorem 2.1 and its proof](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf), printed pp. 83-87, has the required real C^2 shape assumptions. Its fixed-domain variational proof extends to the stated incident perturbation by linearity and continuity. The addendum correctly deduces each C^m far-field seminorm from fixed-collar H^1 convergence, the outgoing exterior DtN map, and smooth observation kernels. The stronger topology is a checked deduction, not misattributed to the theorem statement.

## Findings and scope limitations

Critical errors: none. Gaps: none. First unproved or false line within the submitted scoped theorem: none.

The notation for the central quotient at b includes the tau_l factor from the explicitly defined radial series. The symbol g is the coefficient of epsilon^2 as printed; the literal second derivative of the radial graph would be 2g. These are contextual conventions, not changes to the equations.

The pending computational premise in the separate dependency subreview is discharged by the successful independent first-order replay. All analytic, reference and computational dependencies required for this theorem are closed.

The audit does not decide rapid decrease or nondecrease of the actual C_l, nonlinear convergence, nonzero-epsilon far-field equality, the plane-incidence endpoint, original unrestricted uniqueness, or an actual distinct obstacle pair. No inward extension of Z is used. The original mathematical Goal remains unchanged and unresolved.

## Reproduction and artifacts

Use the existing interpreter:
C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe

From replay/, execute the supplied sources with fresh output names:

- certify_outer_m13.py --output outer_m13_certificate.fresh.json
- certify_complex_dipole.py --output complex_dipole_certificate.fresh.json

The executed environment was CPython 3.12.14 and python-flint 0.7.1. Sources, complete fresh ball certificates, supplementary exact endpoint/interface audit, and raw logs are preserved in replay/. Primary literature, reference retrieval and the independent analytic subreview are in dependency_audit/. The canonical output for this verification run is verification.json.

No runtime, package, branch, control state, other workspace, Device B or Goal was modified. STATE_DELTA.json is an audit artifact only; it is not an applied canonical-state change.

