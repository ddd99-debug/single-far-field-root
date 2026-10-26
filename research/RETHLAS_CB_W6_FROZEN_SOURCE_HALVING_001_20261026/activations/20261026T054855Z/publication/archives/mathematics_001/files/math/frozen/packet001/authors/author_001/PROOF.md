# W6 proof packet and elementary dependency repair

Status: AUTHOR_ONLY, NOT_INDEPENDENTLY_REVIEWED. This is a record of limited derivations and an explicit unproved target, not a submitted proof of a second half or of CB.

The full source-bound comparison proofs are in ACTUAL_COMPARISON.md §§1–7. The exact frozen assumptions and selection rules are in WITNESS_AUDIT.md. No historical W5 assertion is accepted by citation to its review's favorable discussion.

## Lemma: elementary logarithmic comparison

### Statement and hypotheses

Let \(e_0>0\), and let real sequences \(e_j,\tau_j\), \(j\ge0\), satisfy
\[
 0<\tau_j\le1/4,\qquad
 (1-49\tau_j/32)e_j\le e_{j+1}
                  \le(1-15\tau_j/32)e_j .
\]
Then every \(e_j>0\),
\[
 \frac{15}{32}\tau_j
 \le\log\frac{e_j}{e_{j+1}}
 \le\frac{196}{79}\tau_j,
\]
and \(e_j\to0\) if and only if \(\sum_{j=0}^\infty\tau_j=\infty\).

### Proof

The lower factor is at least \(1-49/128=79/128>0\). Induction proves positivity of every \(e_j\); the upper factor is less than one, so the sequence is decreasing.

For \(0\le x<1\), the integrand \(1/(1-u)\) lies between \(1\) and \(1/(1-x)\) on \([0,x]\). Consequently
\[
 x\le-\log(1-x)=\int_0^x\frac{du}{1-u}
                         \le\frac{x}{1-x}.
\]
Dividing the two decrement inequalities by \(e_j\), then taking logarithms of reciprocals, gives
\[
 -\log(1-15\tau_j/32)
 \le\log(e_j/e_{j+1})
 \le-\log(1-49\tau_j/32).
\]
The integral bounds imply the stated lower bound, and
\[
 -\log(1-49\tau_j/32)
 \le\frac{49\tau_j/32}{1-49\tau_j/32}
 \le\frac{49\tau_j/32}{79/128}
 =\frac{196}{79}\tau_j .
\]
Summing for \(j=0,\ldots,N-1\) telescopes:
\[
 \frac{15}{32}\sum_{j<N}\tau_j
 \le\log(e_0/e_N)
 \le\frac{196}{79}\sum_{j<N}\tau_j .
\]
If the series diverges, the left side tends to infinity, so \(e_N\to0\). If the series converges to \(T<\infty\), the upper bound implies \(e_N\ge e_0e^{-196T/79}>0\) for all \(N\). This proves both directions.

### Dependencies, limitations and reproduction

Only the stated sequence assumptions and the displayed elementary integral are used. There is no appeal to a task as a theorem. The historical defective argument is in W5's appended W3 §9, at SUBMITTED_PROOF.md:4266; its bytes and the original wrong review remain untouched. This lemma does not assert that an actual physical schedule satisfies a divergent sum, does not construct any next body, and does not prove the W6 second half.

To reproduce the other derivations, follow ACTUAL_COMPARISON.md in order: (2.1) from the actual selector and parity; (2.3) by expanding the complete norm; (2.5)–(2.6) from the two original radius-1/8 balls; (3.1) from original-plane reciprocity; (4.1)–(4.3) from the retained caps; (5.1)–(5.14) from the exact source, loaded and complete-operator equations. No numerical solver or truncated mode computation is used.

## Target left unproved

The frozen target is to find on the SAME remaining original source family \(t\in[3/5,1]\), with \(B=B_a\) fixed, a finite actual endpoint with
\[
 0<\|\operatorname{Obs}(U_B-U_{D_t})\|_X\le e_{\rm in}/2,
\]
and to supply its full physical reentry data, costs and stopping certificate. The exact complete original task remains data/W6.md; this paragraph is a scope reminder, not a replacement statement submitted as proved.

The single first open arrow is (OPEN) of ACTUAL_COMPARISON.md: existence of \(t>3/5\) with the complete aperture signed gain at least \(3e_{\rm in}^2/4\). No proof is asserted for this arrow. The downstream endpoint obligations have therefore not been claimed discharged.
