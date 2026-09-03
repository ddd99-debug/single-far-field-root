# Hostile self-audit for the G-002--G-004 bridge

## Verifier verdict

```text
VERIFIER = ADVERSARIAL_DEPENDENCY_PASS
VERDICT = ACCEPT
FIRST_UNPROVED_OR_FALSE_LINE = NONE
FIRST_GAP_CLASS = NONE
SCOPE_END = G-004
```

The verifier checked the exact conclusion, all hypotheses, scalar fields,
ambient connected sets, boundary-layer limits, and every imported
dependency.  The candidate proves only the Issue #75 bridge and requires a
fresh nonauthor Device-A fixed-head audit before promotion.

## Required hostile attacks

| Attack | Adversarial check | Result |
|---|---|---|
| Assume `\(\partial G\)` is Lipschitz | Search all proof steps for charts, normals, traces, extension operators, or tubular coordinates on `\(\partial G\)`. | PASS: none is used.  Smooth charts occur only on the original `\(\partial D_i\)` in the already accepted local field extension. |
| Infer `\(H_0^1\)` from pointwise boundary values | Delete the approximation lemma and see whether the conclusion remains. | ATTACK SUCCEEDS AGAINST THE HISTORICAL LINE, but not this candidate: (H7)--(H24) explicitly approximate by `\(C_c^\infty(G)\)`. |
| Give `\(\partial G\)` positive measure or a fractal structure | Check whether the proof asserts that a boundary neighborhood has vanishing measure because the boundary is null. | PASS: `\(A_\varepsilon\)` lies strictly in `\(G\)`, decreases to the empty set, and has finite measure.  The measure of the boundary is irrelevant. |
| Treat the nonsmooth distance as classically differentiable everywhere | Inspect the cutoff derivative. | PASS: only the a.e. Lipschitz chain rule is used, with `\(|\nabla\delta|\le1\)` a.e. |
| Lose the `\(W\nabla\chi_\varepsilon\)` term | Expand the product derivative independently. | PASS: it appears in (H8), and (H13)--(H14) control it by cancellation of `\(\delta/\varepsilon\)`. |
| Mollify across `\(G^c\)` | Compare the convolution radius with the support distance. | PASS: (H17) gives distance at least `\(\varepsilon\)` and (H18) imposes `\(r<\varepsilon/2\)`. |
| Invoke `\(C_c^\infty(G)\)` density to prove itself | Inspect the approximate-identity proof. | PASS: translation continuity is derived from box-simple functions in ambient `\(L^2(\mathbb R^3)\)`; the only use of the definition of `\(H_0^1\)` is after the explicit sequence exists. |
| Lose complex/real typing | Check every chain rule, weak equation, and independence argument. | PASS: H01 works componentwise; real and imaginary approximants establish real `\(H_0^1\)` membership; complex independence is proved by two real relations. |
| Apply UCP in a disconnected set or through an obstacle | Identify both UCP ambient domains. | PASS: both are the admissible connected physical exterior `\(X_i\)`; no continuation crosses `\(D_i\)`. |
| Omit coefficient-one far-field decay | Set the leading incident coefficient to an unspecified value and inspect the limits. | PASS: (G2.14) and (M8) explicitly use `\(e^{ikt}+O(t^{-1})\)`; the two limits recover exactly `\(a\)` and `\(b\)`. |
| Confuse real and complex independence | Test a relation with complex coefficients. | PASS: (M15)--(M16) take real and imaginary parts and force all four real coefficients to vanish. |
| Advance past G-004 | Search candidate conclusions for later spectral, geometry, nesting, collision, or terminal statements. | PASS: later objects appear only in explicit non-advancement disclaimers. |

## Additional edge-case attacks

### Wildly disconnected arbitrary open set in H01-SELF-001

The lemma itself does not need connectedness.  Each point of any open
component has positive distance from `\(G^c\)`, the support cutoff is global,
and the layer argument uses only boundedness.  Connectedness enters later
only because a valid physical `\(G\)` and each `\(X_i\)` must be connected.

### Boundary with interior accumulation at every scale

There need not be a uniform positive distance between all of `\(G\)` and
`\(G^c\)`.  The proof first removes the layer where that distance is below
`\(2\varepsilon\)`.  Compact containment is asserted only for each fixed
`\(V_\varepsilon\)`, never uniformly as `\(\varepsilon\to0\)`.

### Cutoff support at `\(\delta=\varepsilon\)`

The closure of the nonzero set may meet `\(\{\delta=\varepsilon\}\)`, which
is why (H16) uses `\(\delta\ge\varepsilon\)`.  Since
`\(\varepsilon>0\)`, this entire closed set still lies inside `\(G\)`.

### A relation that holds only almost everywhere on `\(G\)`

The weak eigenspace is an equivalence-class space.  Merged AN-SELF-001 gives
an analytic representative of the ambient Helmholtz solution.  If that
continuous representative were nonzero at a point of `\(G\)`, it would be
nonzero on a ball of positive measure, contradicting the a.e. relation.
Thus the UCP input is a genuine nonempty open zero set.

### Nonzeroity from the wrong contradiction

The sound-soft boundary condition is not used as the contradiction.  After
UCP gives `\(u_i\equiv0\)` in `\(X_i\)`, the contradiction is solely the
large-`\(t\)` identity `\(0=1+O(t^{-1})\)` along `\(td\)`.

### Whole common exterior treated as connected

The merged equality is never extended to every component of
`\(X_1\cap X_2\)`.  It is used only on `\(\Omega_\infty\)` to establish the
boundary value at an exposed `\(\partial K\)` point.  Later UCP runs in one
physical `\(X_i\)`, whose connectedness is an obstacle admissibility
hypothesis.

## Dependency audit

| Dependency | Exact use | Hidden stronger form excluded |
|---|---|---|
| merged G-001 equality | zero boundary value on the relevant part of `\(\partial K\)` | no equality in bounded common-exterior components |
| merged AN-SELF-001/UCP-SELF-001 | analytic representatives and propagation inside connected `\(X_i\)` | no boundary UCP and no crossing of obstacles |
| smooth original obstacle boundary | local `\(C^1\)` field extension near `\(\partial D_i\)` | no regularity of the assembled `\(\partial G\)` |
| coefficient-one FF1 asymptotics | `\(u_i(td)=e^{ikt}+O(t^{-1})\)` | no changed incidence, multiple directions, or phaseless data |
| basic Lipschitz/Sobolev calculus | a.e. derivatives, chain rule, product rule | no capacity or trace characterization |

## Conclusion

Every dependency-ordered implication from the H01 gate through G-004 is
closed.  No new load-bearing gap was found.  The exact candidate verdict is
`SUPPORTED_G002_G004_COMPLETE_DERIVATION`; this is candidate evidence only,
not canonical promotion.
