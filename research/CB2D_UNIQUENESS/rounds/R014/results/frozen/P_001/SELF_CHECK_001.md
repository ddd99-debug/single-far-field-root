# Author self-check — not independent acceptance

The same author checked the following steps before the first freeze:

1. The nonzero-set component need not have a smooth boundary. Amplitude
   cutoffs are compactly supported within it because the complete cell
   has continuous zero boundary values. The proof does not integrate
   directly over the complex zero set.
2. A global phase lift is assumed only after all its integer periods
   are assumed zero. The lift may be unbounded. The bounded test
   `arctan(phi)` avoids an unproved phase bound.
3. The cutoff error is at most
   `2*pi*M*integral_{epsilon<|U|<2epsilon}|grad U|^2`.
   This tends to zero by finite energy. No tubular-area estimate,
   boundary analyticity, finite zero count or nonvanishing q is used.
4. Constant phase on one nonempty open component propagates in the
   original connected exterior. The transverse-at-infinity test
   retains the same original unit plane, fixed k and d.
5. Nonnested simple connectivity is used only for the complete actual
   cells provided by the full supplied R001 proof. Hidden fluid is
   included and its two fields are not equated.
6. A zero-free annulus can carry nonzero integer phase degree. The
   radial ODE example pays the exact positive cut-flux cost. It fails
   the original incoming condition, so it is only a diagnostic.
7. The source identity uses the two-dimensional coefficient
   `gamma=1/(8*pi)`. The optical and force signs were recomputed,
   not copied from a three-dimensional formula.
8. With `tau=J nu`, the boundary Hessian signs are
   `U_tautau=kappa q`, `U_nunu=-kappa q`, and
   `U_nutau=partial_s q`. The curvature term in the outgoing flux
   is real, and division by q never occurs.
9. The boundary phase tensor has trace zero. Its transverse
   contraction is strictly positive and its longitudinal
   contraction is its negative, consistently with the displayed
   far-field tensor.
10. The annular inner outward normal is `-nu_in`. The imaginary
    derivative-field flux and the stress tensor each give equality
    of the two wall values, not a sign contradiction.
11. The illustrative boundary density with nonzero winding and
    positive transverse tensor is only an algebraic non-implication
    check. It is not declared to be an actual scattering density.
12. No full U/B candidate, exact counterpair, certified near-root,
    real correction mechanism, tail certificate, nonlinear endpoint,
    or independent proof acceptance is asserted.

Remaining mathematical limitation: the original full physical realization
has not been shown to exclude the necessary nonzero phase periods.
The phase-period result is a derived refinement of the pre-existing
bounded eigenfield condition; its practical usefulness and grading must
be assessed by the coordinator and a separate reader.
