# Independent amplitude-packet audit

Terminal verdict: CHECKPOINT

RH_MODE = RETHLAS_ONLY. History-aware helper, gpt-6-astra / ultra policy. This is an author-side parallel audit requested by the parent, not the native proof-verifier verdict or a blind final nonauthor audit.

## Exact input exposure

Read the complete frozen files:

- ../../amplitude_proof_body.md
- ../../amplitude_statement.md
- ../../sphere_exact_v2.py
- ../../sphere_exact_v2_raw.json

The frozen code was not executed again. No old file was modified. The audit inspected the complete radial series argument, the analytic tail proof, every Fraction/interval operation and the actual preserved output.

## Reconstruction

The Legendre coefficient of the total field is

    i^n(2n+1)[j_n(r)-j_n(3)h_n(r)/h_n(3)].

Using j_n y_n' - j_n' y_n=1/r^2 gives

    j_n' - j_n h_n'/h_n = -i/(r^2 h_n),

so the stated boundary derivative coefficient and its sign are correct. The physical derivative is recovered from its exact Legendre coefficients using the uniform summable bound, rather than by differentiating a truncated approximation.

For z_n=3 exp(-3i)h_n(3), the initial values z_0=-i and z_1=-1-i/3 and the real recurrence match the code. Consequently e^(-3i)q(1)=e^(-6i)C plus the bounded tail. For C=a+ib, the real prefix is a cos(6)+b sin(6), matching the positive sine term in the interval code.

The recurrence gives

    b_2=-2cos(3)/9+sin(3)/3,
    b_3=-13cos(3)/27+2sin(3)/9.

The interval computation of y_2=y_1-y_0 and y_3=(5/3)y_2-y_1 has those signs. Its exact positive lower bounds justify the induction b_{n+1} >= (2n-2)b_n/3. The displayed factorial product and the upper terms t_n are indexed correctly from n=3.

For n=12 the ratio upper bound is exactly 81/550, which is below 1/6, and both positive factors decrease afterward. The complete tail estimate (6/5)t_12=81/1146880 matches the output. There is no gap from n=12 to infinity.

The Taylor code uses degree40 for cosine with error |x|^41/41!, and degree41 for sine with error |x|^42/42!. These are valid global Lagrange bounds at x=3 and x=6; monotone alternating terms are unnecessary. Interval scaling reverses endpoints for negative multipliers. The coarse output uses Fraction floor and ceiling in the outward directions, not floating rounding. The two occurrences of the full tail in the real intensity derivative are included.

The boundary identity s=-p and s_r=q-i exp(3i) gives partial_r|s|^2=-2 Re[exp(-3i)q] with the stated outward orientation. Scaling y=kx preserves the coefficient-one incident plane and produces the factor k in its radial derivative. The asserted derivative lower bound and near-boundary overshoot follow from the reconstructed formula and exact supplied enclosures.

## Finding

No sign, phase, recurrence, interval, tail, indexing, physical normalization or endpoint-consequence defect was found.

There is one presentation dependency issue to repair before final assembly. The frozen tail lemma cites the b_2,b_3 Taylor enclosures from the later exact-rational-sign lemma, while that later lemma cites the tail. The scalar b_2,b_3 enclosure subcalculation is independent of the tail, so this is not evidence that the mathematical inequality is false. Move that independent calculation before the tail lemma, or place its full Taylor enclosure proof in the tail proof before the induction. The parent was informed before submission.

The frozen proof also contains the explicit EXACT_CODE_AND_OUTPUT placeholder. The parent is assembling a new candidate with the complete source and actual output embedded; this audit does not claim the frozen body is already a final packet.

## Scope

The amplitude overshoot is for an actual coefficient-one single-plane obstacle field, and it invalidates the universal |s|<=1 exclusion route. It does not itself produce an additional complete zero boundary, a distinct same-data pair or the original uniqueness theorem.

First open arrow: Exclude, or exactly realize, an isolated distinct admissible same-data pair for the original coefficient-one single plane wave.

## Reproducibility

Read the four frozen inputs above and reproduce the symbolic chain recorded here; the actual arithmetic source/output remain untouched. This audit did not rerun any completed certificate and did not fabricate verification output.

