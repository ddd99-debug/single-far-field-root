# Independent review of the incident-topology countertest

Reviewer: /root/final_scope_audit, Device A, requested GPT-6 Astra / ultra.
Contract: A_INDEPENDENT_RELAY_V1_20260908. This is an independent mathematical
review, not a native-verifier response. The original fixed coefficient-one
plane-wave inverse-obstacle Goal remains unresolved.

## Result and exact input scope

No outstanding mathematical error was found in the five items of the final
STATEMENT.md, the complete PROOF.md, or EXPLICIT_ESCAPE_EXAMPLE.md. The final
proof corrects the only wording defect reported during review: a bump positive
throughout (1/2,2) has closed support [1/2,2], not support strictly contained in
that open interval. The author preserved the earlier bytes. This clarification
does not alter the interpolation argument.

The reviewed final inputs are:

- PROOF.md: c27072c68e29a281a5881e31b44d2d19d35db6e209a4c05ad18f1d3294a4078e.
- STATEMENT.md: 4fa7530484c66865a1240f5b02594966d1738950419513aec457dd3ba7f06f05.
- EXPLICIT_ESCAPE_EXAMPLE.md: bdc3cd5133f5e7a5168f494cb0a5fab02423761e1b9d14a10ffb0987bf43caed.

SOURCE_BINDING.json and the byte-exact input_snapshots directory record these
versions, the preserved preliminary proof, the complete M47 source and statement,
and its carrying mathematical sources. The final five-item statement was read
in full. No native verdict is a mathematical premise of this review.

## Item 1: Fourier representation and its strength

The normal-derivative step is valid. From gT=0, g=|xi|^2-k^2, one first obtains
support on the sphere, then obtains the stronger fact that T annihilates every
test function whose restriction to that sphere is zero. The latter follows
from smooth divisibility by g in a collar, with a cutoff equal to one near
the support. It is what excludes normal derivatives of arbitrary order.
It leaves arbitrary tangential distributions, as required.

The extension f -> chi(g) f(xi/|xi|) is continuous from C-infinity(S^2) into
test functions with fixed compact support. Thus the induced sphere functional
is genuinely a distribution. The Fourier normalization produces the factor
(2pi)^(-3), absorbed into the density; no omitted surface-area factor remains
because the density is defined through the actual pushforward pairing.

Finite distribution order on the compact sphere gives exactly the asserted
polynomial factor times exp(k|Im z|). Holomorphy follows in the test-function
Frechet topology, or directly by the uniformly convergent differentiated
power series on complex compact sets. Uniqueness follows from Fourier
injectivity and arbitrary extensions of sphere tests. The statement that
tempered global smooth Helmholtz fields are pointwise polynomially bounded
therefore follows from the PDE, not from a false statement about arbitrary
smooth tempered functions.

## Items 2 and 3: the dyadic path and the two topologies

The spherical-wave density formula has the correct sign and no missing complex
conjugate. With complex-linear distribution pairing, Funk--Hecke acts on each
complex harmonic by the same scalar 4pi i^l j_l. In a complex orthonormal basis,
the conjugates in the addition formula and in harmonic orthogonality cancel
to give precisely the author's displayed integral. The solid-harmonic integral
has eigenvalue 4pi l!/(2l+1)!!, also with the stated normalization.

Only at most three adjacent dyadic indices are active. The denominator in the
partition has a positive lower bound after reduction to one compact dyadic
fundamental interval. All parameter derivative estimates are uniform in the
active index. At parameter zero, each spatial seminorm and each finite number
of parameter derivatives is controlled by 2^(-n^2) times a fixed dyadic power.
This is flat to every prescribed order, on both sides of zero. It proves a
C-infinity curve into the real local smooth-field topology. It is not a proof
of continuity, let alone differentiability, of its density curve at zero.

The strong continuity of E_k follows from bounded families of exponential
tests and their spatial derivatives in C-infinity(S^2). A strong distribution
second derivative would therefore give a sphere-distribution representation
of 2v, contradicting the stated hypothesis. For the uniform finite-order bound,
the compactness argument in the dual of the separable Banach space C^M(S^2)
is valid; alternatively uniform boundedness on the Frechet test space gives
the same equicontinuity interpretation. The proof concerns the normalized
second correction, not unnormalized densities or a quantitative blow-up rate.

In particular no inference of the form

    pointwise distribution-Herglotz values + C^2_loc field dependence
        => distribution-Herglotz second jet

is valid. The candidate correctly asserts the opposite, with an explicit
example in item 4. It does not assert that every field-valued path lifts to a
continuous density-valued path.

## Item 4: explicit escape is unconditional

For zeta=(sqrt(2),0,i), the bilinear square is one and
v(x)=exp(i sqrt(2)x_x-x_z) solves (Delta+1)v=0 globally and holomorphically.
Its exponential growth along the negative z axis excludes a sphere-distribution
representation by item 1. An independent translated-test proof that v is not
tempered is included in INDEPENDENT_DERIVATIONS.md, so this check does not rely
solely on a pointwise growth heuristic.

For each l, r^l P_l(zeta dot x/r) is a homogeneous harmonic polynomial. The
Legendre equation verifies this even for complex zeta because its square is
one. The regular plane-wave expansion has uniform compact convergence and
all derivatives by the factorial bound, including the regular extension at
the origin. Thus the explicit example meets the approximation hypothesis of
item 2. Its second jet is unconditionally outside the distribution-Herglotz
class. This has no dependence on any pending actual-v2 growth analysis.

## Item 5: complete M47 and actual scattered far fields

The complete M47 PROOF.md and STATEMENT.md were read, not inferred from a
verification result. The complete canonical first-order proof, shell range
proof, transfer-sign proof, fixed-domain physical two-jet proof, and smooth
far-field topology addendum were also read. The normalized Bessel source was
checked for the actual whole-tail U_l(R)->1 input needed by M47. The finite
Arb first-order source and its stored certificates are bound as carrying
computer-assisted evidence; no new numerical or native run occurred here.

The M47 chain relevant to this application checks as follows:

1. The exact first-order row estimate upgrades the canonical amplitudes to
   A1 factorial angular decay. Multiplication, fixed radial multipliers and
   the polynomial angular factors keep the complete quadratic load in A1;
   no finite angular cutoff is substituted for that load.
2. The exact shell flux supplies Im(delta_+)=0, with
   tau=a^2 kappa_a/(b^2 kappa_b). The real polynomial h_a removes delta_+
   and the complete complex delta_- using the exact 4/5 projection. The m=0
   resonance is zero by azimuthal support. No division by Psi at a pole is
   required.
3. Every nonresonant radial determinant is nonzero. The all-degree outgoing
   phase sign proof gives this for l>=2; l=0 is nonresonant because b-a is
   not a multiple of pi. The complete normalized Bessel tail yields the
   stated lower bound and consequently geometric regular coefficients and
   A2 outgoing coefficients. Hence v2 is entire, admits the required finite
   regular-wave approximants, and the outgoing coefficient is a genuine
   exterior solution.
4. Substituting g=h+f+f^2/R and W=W_p-U0 into the actual second boundary
   Taylor equation gives exactly the constructed two-boundary trace. The
   interpolation term is not lost.
5. The fixed-annulus operator with exact spherical outgoing DtN has an
   invertible base form. Small real graph perturbations give uniformly
   bounded inverses. The trace-to-far-field operator on the fixed outer
   sphere is bounded into each fixed observation C^m norm.

For D, only the last uniform bound and the already constructed M47 polynomial
path are needed after replacing v2 by V(epsilon). The difference in incidents
is epsilon^2[V(epsilon)-v2], flat in every fixed spatial norm on a ball
containing all the graphs and a fixed outer sphere. Applying the same uniformly
bounded physical solution operators separately to the two obstacles preserves
flatness. Their old O(epsilon^3) far-field difference is therefore preserved.
A complete operator estimate is derived independently in the companion note.

There is no need for a uniform density norm, any control at real-space infinity
of the changing incident family, or a common finite harmonic cutoff. Each
individual incident is a legitimate globally smooth Helmholtz incident field,
and only its scattered part is required to be outgoing.

## Limitations that remain explicit

This packet does not prove the actual M47 v2 non-tempered. The no-distribution-
jet statements for that particular v2 remain conditional until such a proof
is supplied. Its physical item 5 is unconditional from the complete M47
construction and does not require that extra conclusion.

The paths vary the incidence near an auxiliary dipole base. The plane has
coefficient epsilon, not a fixed coefficient one. Actual O(epsilon^3)
agreement is not equality at any nonzero parameter. No extension of the
graphs to parameter one, convergent infinite-order continuation, or original
same-plane counterexample follows. The current proof respects all these
boundaries.

Fresh native verification was not requested or performed by this reviewer.
No theorem build or Lean axiom check occurred. No frozen author source, Git
state, B task, or public application was modified.
