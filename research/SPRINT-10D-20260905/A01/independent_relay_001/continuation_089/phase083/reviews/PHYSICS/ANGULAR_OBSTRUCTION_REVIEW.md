# Independent review of the exact angular-energy obstruction

RH_MODE=RETHLAS_ONLY. NONAUTHOR PHYSICS/GEOMETRY. History exposure is disclosed in INITIAL_JUDGMENT.md. The reviewer neither authored nor repaired the carrying proof. This report audits the complete lead-authored `ANGULAR_ENERGY_OBSTRUCTION.md`, SHA256 `31924e2b92613f2a953f25abc3e0dc9bce1b87c29e9d0621ad48ea3e79960f9d`, and the geometry/source/certificate hashes recorded in `angular_independent_checks.json`. No external verifier label or other review is a premise.

## Exact claim and hypotheses

For the two exact degree8 zonal radial solids listed in the proof, at the original fixed k,d and coefficient-one plane, the normalized directed defect Omega=D_plus minus closure(D_minus) satisfies the full variational bound integral|grad v|²>(1001/1000)integral|v|² for every nonzero complex v in H01(Omega). Consequently this particular admissible pair cannot have equal complete complex far fields. The physical spectral bound is (1001/1000)k². This is neither a family-wide exclusion nor a statement that every width-above-pi geometry remains excluded.

## Independent mathematical reconstruction

The exact endpoint is the same one already checked in `escape_geometry_checks.json`: all18 rational coefficients are in the frozen box, every complete wall remains smooth, the exclusive balls prove the directed defect nonempty, and the original plane is preserved by the stated rotation and scaling. The weaker origin-normal numerator151/145 used in the proof is correct. A positive outward crossing at every wall intersection with an origin ray gives uniqueness of that ray's exit; the start is strictly inside. Thus actual origin radii exist, and the common exterior is connected by outward rays. Local-center mu is not confused with origin cosine eta in the root equations.

For compactly supported v, the substitution w=rv cancels the radial integration-by-parts cross term exactly. The angular term is r^-2|grad_S w|² in dr dS measure. Replacing r^-2 by R^-2 is legitimate because that energy is nonnegative and every point is inside R=49/5. The subsequent whole-sphere positive-weight identity has the correct sign: for phi=exp(2eta), -Delta_S phi/phi=4eta²+4eta-4. The replacement is done BEFORE the signed potential is introduced; no invalid pointwise comparison with a negative potential is used. Zero extension of a compactly supported test function is smooth, so the angular integration covers the full sphere even though each radial slice of the defect may have a boundary. No axial-symmetry restriction is placed on v. The raywise Dirichlet bound and the angular bound can be added with the stated measure because |w|² dr dS=|v|² dx.

The computation gives a uniform strict constant greater than1001/1000, not just pointwise strictness with an uncontrolled infimum. There are finitely many complete covering cells, each with a strict rational lower bound; their minimum is still strictly larger than1001/1000. The uniform energy bound passes to H01(Omega) by its defining compactly supported approximation, preserving the strict assertion for nonzero v. No regularity of the intersection seam is required for this variational step.

## Independent exact arithmetic

`angular_independent_checks.py` does not execute or import the producer. It parses the frozen decimal strings as Fractions, uses separate exact interval operations and square-root rounding at2^-120, and independently reconstructs all four endpoint sign tests on each of the13 angular cells. Every inside upper sign is strictly negative; every outside lower sign is strictly positive. The already proved unique origin crossing therefore encloses the true whole-cell roots without assuming the interval evaluator is monotone.

The checker independently verifies the exact coefficient binding, all Bernstein box bounds, the interval union[-1,1] without gaps, each width subtraction, each quadratic potential minimum (including its vertex), the Machin lower-pi value and each final strict rational inequality. The alternating-series parities are correct:16 terms lower-bound atan(1/5),15 upper-bound atan(1/239). The minimum exact spectral lower bound is stored in `angular_independent_checks.json`; every cell exceeds1001/1000. No decimal display or numerical spectrum is used. Reproduction and stdout are preserved locally.

## Complete physical return

Equal full far fields for the same incident plane make the difference outgoing with zero far field. Its complete exterior expansion and continuation on the connected common exterior give equality of the two actual total fields there. On Omega the field used is U_minus, which is defined throughout Omega because Omega lies outside the minus solid. Its own inner trace is zero. At an exposed plus wall it equals the plus zero trace from the common exterior; at wall intersections the minus zero trace and continuity suffice. No value of U_plus inside its solid is used.

The proof's rough-seam H01 argument is valid. Multiplying U_minus by a large cutoff and extending it by zero through its OWN smooth zero wall gives a global Lipschitz function. Its values vanish on the entire boundary of Omega, hence its size on Omega is bounded by a constant times distance to the complement. In the shrinking boundary layer the cutoff-gradient term is uniformly bounded and has support of measure tending to zero; the original bounded gradient also has vanishing layer norm. Interior mollification then supplies compactly supported H1 approximants. This does not assume a smooth defect normal, finitely many seam components, or an illicit Helmholtz equation for the zero extension across material.

The genuine Helmholtz equation is tested only within Omega, where U_minus is a true solution. It gives energy equal to mass, contradicting the uniform bound unless U_minus vanishes there. Omega is nonempty and open, so continuation on the connected actual minus exterior gives U_minus identically zero, incompatible with the fixed unit plane plus an outgoing scattered wave. This closes the claimed static exclusion for the exact pair.

## Disposition and scope

No unsupported implication was found in this bound proof and physical return at the stated exact input hashes. The existing positive residual certificate is logically independent and unnecessary for the exclusion. Both opposite axial widths exceeding pi are compatible with the stronger exclusion and are not counterevidence to it. The earlier inference that passing those two width tests establishes departure from every thin-defect obstruction is invalid; the carrying proof does not make that inference.

First original open arrow remains: obtain enough controlled actual full-field correction to a distinct admissible zero endpoint, or prove impossibility for every original admissible obstacle pair. This report makes no original-class promotion and supplies no reviewer-authored repair.
