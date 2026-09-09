# Author input, scope and non-claims

Root's bounded task supplied the following explicit construction to test:

    U0=j1(r)(x+i y)/r,
    V_n=exp(i phi) I1(n rho) cos(sqrt(1+n^2)z),
    U_epsilon=U0+sum_(n>=1)epsilon^n V_n,

at frequency one, with a,b the first two positive j1 roots. The proposed
mechanisms were a scalar radial implicit-function theorem after using
the entire amplitude, positive-term divergence at rho=-log epsilon on
z=0, and zero outgoing coefficients by regularity inside a sphere.
These were input conjectures, not proof premises or verifier results.

The complete PROOF.md now derives every mechanism. In particular it
uses the entire compact angular integral for each V_n, supplies an
explicit positive lower bound for I1 and for the actual blowup, and
proves an exact C^m(B_R) parameter radius e^(-R). It handles amplitude
zeros at the poles without dividing by x+i y on a punctured surface.

The only retained comparison actually used is Section7 of
continuation_009/flat_correction_review/PROOF.md, the finite entire
Herglotz family with two exact zero surfaces. No full repository
novelty audit was performed. That comparison does not carry any step
of the new proof, which includes its own whole-surface and exterior
representation arguments.

Boundaries of this result:

* The entire Eulerian jets are jets at epsilon=0. Derivatives at every
  nonzero parameter are not claimed globally entire.
* Exact nonexistence of a global extension is proved for positive
  epsilon only. At negative epsilon the terms on z=0 alternate;
  dropping that alternation would not be a valid lower bound. No
  such extension of the statement was attempted or claimed.
* A divergent Taylor series in a global norm alone would not rule
  out alternative continuation. The positive-parameter real blowup
  and unique Cauchy outgoing extraction supply the stronger proof.
* The first field V1 and zonal first graph velocities differ from the
  canonical plane-minus-base tangent. This example cannot be inserted
  as if it were the canonical higher-order sequence.
* The two radial balls are geometrically admissible, but at positive
  parameter there is no globally entire illumination producing this
  common local total field. They are not an original fixed-plane
  physical pair. The result is a countertest of a proposed sufficiency
  implication, not an obstacle-uniqueness counterexample.

No new numerical or symbolic probe, native request, recursive worker,
installation, Git operation, B/Goal action, or publication occurred.
Root retains responsibility for any subsequent complete fresh check.
Root separately mentioned DLMF10.32.2/.3 as an independent source check;
this author did not claim a new primary-page read. Equations(2.1) and
(5.1) are derived from their full convergent series in this packet.
