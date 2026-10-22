# Source reading and finite complement probe

Status: author exploration, not additional accepted premises.

## Exact source read

Read the stage's convergence_screen/SCREEN.md, then the existing exact
PDF by Zohar Yosibash, Samuel Shannon, Monique Dauge and Martin Costabel,
Circular edge singularities for the Laplace equation and the elasticity
system in 3-D domains, HAL00490971 version2 (8 October 2010).
Publisher reference recorded by the main screen: International Journal
of Fracture168 (2011),31--52. The original author URL is
https://dauge.pages.math.cnrs.fr/publis/YoSaCoDa10.pdf.
The web tool failed to open that URL (Internal Error); the already saved
exact PDF was available and was actually read via its new once-only text
extraction in this directory. No later-version or corrigendum check was
completed and no theorem is imported.

Read the introduction and exact Laplace coordinate setup, pages1--4;
the complete axisymmetric recurrence derivation (11)--(18) and Remark3,
page5; the nonaxisymmetric expansion and its carrying calculation
(28)--(38), pages10--11; and the examples/straight-edge comparison on
pages12--14. The elasticity sections and the appendix were not read.

The carrying mechanism is a separate edge-derivative index and curvature
index in the shadow expansion. The scalar angular equations retain
resonance alternatives; Remark3 expressly distinguishes incompatibility
with logarithmic terms from nonuniqueness, and the no-log result it cites
is specific to cracks. The read derivation constructs asymptotic
coefficients. It supplies no checked uniform normal convergence theorem
for our theta-dependent fifth-order walls, no complete periodic-kernel
Schur inverse, and no analytic family synthesis estimate.

The two targeted Matlas queries on convergence of compatible analytic
corner expansions and polynomial Dirichlet inverses returned no matching
result. One returned arXiv1907.02620 Theorem8.1, whose printed operator
is Ax^2 u_xx+Cy^2 u_yy+xa u_x+yb u_y+c u, under its regular-singularity
and nonresonant indicial assumptions. This is not (C2)/(C8); no proof
from it is used. The other hits were off target. The Mandai screen is
only a lead; its later theorem/proof was not newly read or invoked here.
Thus the frozen candidate still has empty external_refs.

## Finite exact complement test

Framed question: does (I+GJ)^(-1) on arbitrary zero-wall complementary
input have the same analytic behavior already proved on harmonic kernel
input in (C13)--(C15)? This is a test of a possible intermediate estimate,
not a physical counterexample project.

The script computation/max2_round10_complement_probe.py works exactly
over Q(omega), omega=exp(i*pi/3), omega^2=omega-1. It implements (C3)--(C5),
and after EVERY iteration checks both exact wall traces and zero new
H_d parameter at every resonant degree. J is a scalar equal to1; general
Fourier J_ell would contribute its h-th power after h steps.

Three initial inputs: G_2(1), G_4(C_2), and G_5(z^3-w^3) as a radial
control. Each is iterated60 times; no arithmetic parameter, physical mode,
radius, donor or target pair is searched. The coefficient field and all
wall/kernel checks are exact. Reported coefficient norms and logarithms
are numerical diagnostics at80-digit working precision.

At iteration60 the reported values log(||P_h||)+log(h!) are approximately
-278.2732, -199.0090, -291.3581 for those three inputs. The corresponding
values with2log(h!) are -89.6450, -10.3808, -102.7299. In the second
case the latter quantity turns upward after about25 iterations. This
is evidence that the general complement behaves differently from the
single harmonic radial chain; it proves neither its divergence nor an
analytic bound. No asymptotic factorial exponent is inferred from60
steps. The computational test itself was INCONCLUSIVE. Subsequent
written analysis in CONSTANT_COMPLEMENT_WORKING.md sections1--5 gives
the exact scalar residue recurrence and a factorial lower bound, thereby
refuting the narrow arbitrary-analytic-input target for this chosen G.
That argument, not the60-step data, supports the new author claim.

Execution: the first relative-path invocation was rejected by the wrapper
before computation because it resolved relative to the worker directory.
The second invocation used the exact project computation path and ran
successfully under pharos compute DEFAULT (exit0, about0.47 seconds).
No bare Python or heavy tier was used. The script and its JSON output
are copied into this stage directory for readback and operator archiving.

The exact block proof does not rely on these numerical diagnostics.
Its constant-J harmonic resummation is justified by the displayed radial
identity and factorial denominators, not by the probe.

After deriving the all-j factorial obstruction, a second framed DEFAULT
computation checked the new scalar recurrence against the independent
full-polynomial G implementation. max2_round10_residue_identity_check.py
compares21 exact residual coefficients (j=0,...,20) and the corresponding
finite recurrence inequalities. All exact identities passed (exit0,
about0.20 seconds). It reads the helper definitions from the original
probe without rerunning its main table. The script and JSON are copied
here. The proof of the infinite lower bound remains the written induction
(D10)--(D15), not these21 checks.
