# Scoped statement submitted for later root review

Fix the original k>0, d in S^2, and coefficient-one incident wave exp(ikx·d). For a component C of a smooth sound-soft configuration with physical total field U and normal nu directed into the exterior, define

F_C=-(1/2)integral_boundary(C)|partial_nu U|^2 nu,

Tau_C,o=-(1/2)integral_boundary(C)(x-o) cross nu |partial_nu U|^2.

There is a fixed radius a>0 such that D=B_a(0) has the following property. Beyond every prescribed distance there is a compact upstream interval [t_-,t_+] and constants epsilon_*,c,C>0 such that for every 0<epsilon<epsilon_* there is t_epsilon in (t_-,t_+) with:

- D_epsilon=D union B_epsilon(-t_epsilon d) has two separated analytic spherical components and connected exterior.
- The exact original physical field for D_epsilon has F_satellite=0 and Tau_satellite,o=0 for every o.
- With one common far-field normalization, c epsilon <= ||f_(D_epsilon)-f_D||_(L^2(S^2)) <= C epsilon.

All parameters and small-radius thresholds are selected in the order k,d; a; a fixed remote interval; epsilon; an exact zero t_epsilon. No uniform threshold over intervals tending to infinity is asserted.

Supporting complete result: for every nonempty original admissible D, including multiple components, its total normalized force satisfies F_D=k^2 integral_(S^2)(d-theta)|f_D(theta)|^2 and F_D·d>0. This sign does not hold separately on each component. See momentum_identity/PROOF.md for its full independent author derivation.

The satellite theorem is a counterexample to a proposed physical component-force obstruction. It is not an equal-data counterexample and is not the original uniqueness theorem. The exact original target appears in full at the end of blueprint.md. No native verification or original completion is asserted.
