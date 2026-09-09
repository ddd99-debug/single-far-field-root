# Independent full audit of the native flat-correction draft

Reviewer: finite_span_attack, GPT-6 Astra/ultra.
This is a mathematical review and independent proof reconstruction,
not a native-verifier result. No verifier was launched.

## 1. Exact source and complete read

The reviewed native source is the byte-exact
FLAT_CORRECTION_ATTACK_OBSERVED.md in this directory, captured at
2026-09-09T00:28:47.6008783Z. Its original source timestamp was
2026-09-09T00:19:50.8799080Z, length 21,334 bytes, SHA-256
fa726e019f19df5f307991c4cd904064baf5f75e950dc983d4c630e08eb499a3.
OBSERVATION.json records the full private source path. At capture
the review request described the native generation as running;
a later parent message reported its quota exit. Neither status
is evidence for or against the mathematics. FINAL_SOURCE_CHECK.json
records the subsequent actual source observation independently.

Every section of this observed source, including its scope,
dependencies, FC1–FC4, parameter interpretation and reproduction
boundary, was read. For the precise old radial comparison,
the complete retained FINITE_ORDER_REALIZATION.md and
LINEAR_SCALE_DIAGNOSTIC.md were read again. The native reproduction
program was read in full but not run: its nonmathematical part
extracts external HTML into its own source area, which this review
does not need to modify. No replay or new numerical certification
is being claimed.

## 2. Findings

No substantive mathematical error was found in FC1–FC4.
The independent PROOF.md supplies all carrying local analytic
arguments; in particular it does not rely on a prior “correct”
or “PASS” verdict.

FC1: the unnormalized Y_l has norm squared
4pi l(l+1)/(2l+1), so the coefficient criteria are unaffected by
polynomial norm factors. The entire criterion is z_l/E_l
supergeometric, not rapid alone; the Herglotz criterion is
polynomial z_l for distributions, not for arbitrary finite
measures. Smooth outgoing trace gives rapid d_l h_l(a).
The converse does require a uniform outgoing argument, not only
termwise asymptotics. Independent PROOF §3 supplies one directly
from the complete finite Hankel polynomial, with
r(partial_r-i)s=O(1/r) uniformly after summation.

FC2: arbitrary real shapes really do leave the imaginary m=1
block unchanged. Multiplication by Psi shifts the azimuthal
index by one, so the relevant input is exactly the real
azimuthal average of f. Its P_l' coefficients are real.
This remains true with infinitely many other azimuthal modes.
The forced equations and constants are

    Im z_l+Im d_l=-q_l y_l(a)/Delta_l=A_l,
    Re d_l=q_l j_l(a)/Delta_l=B_l,
    A_l/E_l=b^(-l)q_l(1+o(1)),
    B_l=q_l a^(2l+1)/(D_l b^l)(1+o(1)).

Outgoing coefficients cannot cancel the obstruction while
preserving a smooth inner trace: d_l/E_l is supergeometric,
and d_l itself is rapid. Both necessity directions follow.
The explicit choices z=iA, d=B and the real f_R in the source
cancel the complete real traces, hence sufficiency is for the
whole map rather than just its projected equations.
The all-degree phase argument removes every l>=2 determinant
exception; no finite l with y_l(a)=0 creates a problem because
only Delta_l is divided by, with finite coefficients handled
exactly. Vanishing q_l is also harmless.

The Legendre derivative in (7) is correct:
sum_(l>=2)eta^l P_l'=eta(1-2eta t+eta^2)^(-3/2)-eta.
Both countertests therefore have their stated analytic/range
properties and all l=1 coefficients zero.

FC3: the support separation and the n^2 versus 2^n scaling
give flatness in every parameter/sphere seminorm, not merely
pointwise flatness. Each value has only one harmonic.
The contradiction is on a fixed real sphere r>b/eta, with
no use of complex-sector lower bounds or an unproved
compactness claim. The exact inequality (10) follows from
orthogonal projections and the forced imaginary coefficient.
Continuity of v on that sphere and of the outgoing inner
trace implies boundedness; the forced coefficient grows
as (eta r/b)^(n^2) times a polynomial. No continuity of the
shape functions is used. The result is stronger than absence
of a bounded linear right inverse: for this explicit family
there is no continuous nonlinear selection of preimages
in the stated two field topologies.

FC4: the field is a nonzero finite smooth-Herglotz field, and
the density phases i^(-l) match exp(+i x.omega).
The scalar analytic IFT is uniformly valid near the compact
t interval because kappa_R!=0. The identities
j_2=-kappa_R, j_2'=3kappa_R/R, j_1''=-2kappa_R/R give
-9+27=18 in the approximate trace and the correction
-18e^2 t^2/R. The exact scalar equation vanishes on every
boundary point, including the axis/poles where Psi=0.
Small positive radii define genuine smooth one-sided balls;
strict nesting and connected exteriors follow directly.
Zero scattered field is an actual outgoing solution, and
exterior uniqueness makes it the physical one. Thus the
zero far fields are exact. Flat reparametrization preserves
the complete equation and yields a nonzero flat approximate
defect with a real flat exact repair.

## 3. What is new relative to the exact compared old set

The old LINEAR_SCALE_DIAGNOSTIC already excluded some analytic
prescribed two-sphere traces from an entire-plus-outgoing
radial interpolation. It did not allow arbitrary real shape
corrections. FC2 identifies a phase block unchanged by all
such shapes and gives both exact range equivalences.
FC3 is a concrete Helmholtz-range parameter obstruction even
when every value has a finite smooth-Herglotz preimage.
This is distinct from merely pointing to a Frechet inverse
function theorem failure in an unrelated scalar model.
FC4 is an explicit phase-aligned positive flat-correction
example; it is not a novelty claim that variable standing-wave
illuminations can share nodal obstacles.

The complete compared set is recorded in SOURCE_MANIFEST.json.
No repository-wide priority or novelty claim is made.

## 4. Necessary scope boundaries

- The load q_l in FC2–FC3 is chosen for the countertest.
  There is no proof here that the actual Borel residual of
  the canonical plane tangent equals or shares its obstruction.
- FC3 concerns the fixed base linearized map. It does not
  prohibit a nonlinear correction exploiting correlations,
  a better compatible scale, or a specific solution manifold.
- The range topology matters: a finite-Herglotz preimage for
  each parameter does not imply a continuous family of entire
  fields. No lower-bound statement for the specific actual
  second-order defect is needed or claimed here.
- FC4 is exact physical scattering for a different common
  auxiliary incident. Its epsilon tangent is zero and its
  field vanishes on the z axis. It is not the coefficient-one
  plane and does not meet the canonical plane tangent.
- No original fixed-plane uniqueness or distinct-pair
  alternative, and no “flat implies exact” rule for the
  specific proposed assembly, follows.

## 5. Minimal fresh-proof packaging

STATEMENT.md and PROOF.md are the self-contained candidate.
The latter proves all radial and harmonic claims afresh,
including uniform tails and the entire/outgoing distinction.
It does not need the 533 KB M48 packet, the canonical first
derivative certificate, a previous native verdict, the whole
referenced paper, or its extracted text. The older sources
are comparison/provenance only. The exact observed native
draft remains available separately, unedited.

This choice reduces the mathematical dependency closure to
standard spherical harmonic calculus, the finite-dimensional
analytic IFT, and Helmholtz unique continuation; the relevant
specific formulas and the outgoing uniqueness argument are
included in full. The spherical-Bessel series and polynomial
identities are derived rather than imported from a web citation.
No full paper/PDF, extracted paper image, private full native
log, secret, memory, or irrelevant runtime file is copied here.

