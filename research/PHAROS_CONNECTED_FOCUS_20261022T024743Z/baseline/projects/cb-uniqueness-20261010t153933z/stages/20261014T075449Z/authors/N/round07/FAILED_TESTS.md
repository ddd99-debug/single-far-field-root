# Full-source tests and the precise failure

AUTHOR_UNVERIFIED. These checks concern the two calculated implementations,
not a counterexample to the physical problem. No geometry, source, radius,
donor, incident column, material continuation or numerical model is varied.

| Test | Exact result | Status |
|---|---|---|
| Smooth pi-periodic phase inverse with all sources | R_tau D=V+2is R_tau f_s-R_tau B, with both original conormals in the ambient equation | Proved inside this object |
| Discard the phase cut because h is bounded | sqrt(delta)||R_tau D||_H¹ tends to a strictly positive explicit constant | Refuted for this same source |
| Norm divergence forces divergent canonical work | The complete pairing is uniformly O(delta_a) and has the finite limit in PROOF (4.5) | Refuted for this same source |
| Finite cut work can be set to zero | Its exact value retains -2is X_s and the explicit primitive term | Not justified; no zero proved |
| Vary cut center to determine the desired scalar | All nonconstant terms cancel as in PROOF (4.6); the two homogeneous coefficients are precisely the mixed works | This implementation is dependent |
| Phase-source full resonance disappears as for f0 | F_+(U)=M and F_-(bar U)=M; the reverse work retains the resonance sum in (7.3) | Refuted for these actual sources |
| Incoming equals outgoing in mixed work | Their exact difference is -2i Rcal_s, equal to the radiation cross term | No such equality proved |
| Positivity of a reduced Helmholtz inverse | The literal expansion retains every lambda_n<k² and all wall-lift terms | The proposed positivity premise is absent |
| Two-channel positive block bounds full rank by two | The original outer observation makes rank three exactly when A0!=0 | No rank upper bound obtained |
| Zero radiation cross vector would imply nonradiation | Even orthogonality to a two-dimensional span does not imply zero norm; the canonical diagonal remains | Invalid algebraic inference, not a physical counterpair |

The minimal logical countercheck of the angular inference is completely
explicit. For a fixed forcing F on T_pi with the two compatible moments,
the functions C and C+alpha+beta exp(-2ist) satisfy the same equation
C''+2is C'=F. The calculated cut identity holds for both, and its mean
changes by pi alpha. This refutes the claim that this ODE AND its cut
tests algebraically determine the mean. It does not assert that either
modified C is the pushforward of a different physical response. The actual
response and its coefficients are kept fixed throughout the proof.

Two genuine direct attempts at the target comparison were carried through:

1. The full cut/coarea route computes every limiting term, including
   boundary atoms and the actual radial covariance. Its kernel is precisely
   the desired mixed work, so it cannot supply a second equation for it.
2. The incoming/outgoing route retains the common q/r source, complete
   wall flux, full lift and signed spectral sums. It identifies the exact
   cross correlation before Schwarz, but provides only finite same-source
   bounds and the known radiation positivity, without a contrary sign.

The common failure is not an undefined source or a hidden distribution.
It is the absence of a further relation on the fixed canonical projection
and the imaginary part of the actual exterior Green response. In particular
the normal equations remove F0(E) but do not remove F_s(E) or the outgoing
wall correction. Nonradiation, its nodal image companion and the positive
inner return's opposite estimate are not proved or refuted.

Route recommendation: **no** for further phase-cut centers or finer cut
widths as an independent comparison. **Uncertain** for the broader canonical
radiation route; an additional spatial/source estimate must control the
explicit S4 quantity in SOURCE_COMPARISON.md together with its diagonal.
No new stage or automatic author round is authorized at this return.
