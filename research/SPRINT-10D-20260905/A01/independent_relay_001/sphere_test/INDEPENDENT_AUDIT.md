# Bounded independent audit of M1_finite_multipole_v1

Terminal verdict: **CHECKPOINT**.

RH_MODE = RETHLAS_ONLY. Model policy: inherited Astra/ultra. Visibility:
the full candidate statement and proof, the primary local sources listed
below, the original problem and continuation packet, and this auditor's own
sphere work. No native-verifier output was read or requested. No native
verification call, candidate edit, control edit, or external publication was
made.

**Mathematical finding: no unsupported implication was identified inside
the complete stated scoped candidate.** This is a bounded model audit, not a
substitute for the independent native verifier or root adjudication.

The auditor did not author the candidate's finite-amplitude arguments in
Lemmas 1--3. The auditor previously supplied the sphere estimates used in
Lemma 4. Consequently, the reconstruction below of Lemma 4 is not a nonauthor
audit of that contribution; the separate verifier remains necessary there.

## Exact reviewed bytes

Paths are relative to the workspace.

```text
6d03c99503ba170cacdbdfec3265250d76343a4dd292c118b5ffc56731456056  results/relay001/main/continuation_001/candidates/M1_finite_multipole_v1/statement.md
c40f55501dbe9e99e515582a94e7a10e7e157d9e058fa5a8d8c38c6aea700a76  results/relay001/main/continuation_001/candidates/M1_finite_multipole_v1/blueprint.md
3aec994e4a05d080be02ae0579be174e6a0655dd5c457ef78366799a73bdb914  downloads/relay001/continuation_001/0912.1869.txt
f0183bf8d5a60fe70d87cb4e464e87b10410e2af7f04270225f878e70575e7cd  downloads/relay001/continuation_001/1509.08261.txt
cf2d50e73567c94d0d2c76f4ab7c71540ffa15b7f58f4dbfd3b59d6785d51165  downloads/relay001/continuation_001/1410.3556.txt
2567610970d0228ba414cc38e10f394061a32149935f8b6b62ec04c73650ed2f  downloads/relay001/high_frequency_acoustic_scattering.txt
```

The complete candidate was read. The cited SA, NA, and NE definitions,
statements, and surrounding proofs were independently read from these local
primary texts. The direct-scattering source was checked at Lemmas 2.5 and
2.7, BVP (2.12), Theorem 2.10, and Definition A.2. The spherical formulas
were checked earlier in this lane against the primary NIST DLMF and
reconstructed algebraically during this audit.

## 1. C1 surface to Nash chart

This implication is justified. Its delicate point is that analytic strata
need not be closed, so finite stratification alone does not permit applying
Baire to their intersections. The proof avoids that error: every stratum is
a second-countable, locally compact manifold, hence a countable union of
compact subsets. Each such compact subset is compact, and therefore closed,
in ambient Euclidean space. Intersecting with the compact coordinate disk K
gives a countable closed cover of K. Baire supplies a member with nonempty
relative interior.

A nonempty relatively open subset of the closed disk meets its interior:
the disk boundary has empty relative interior. Consequently one obtains a
genuine open two-dimensional subpatch of the original surface inside a
single stratum. Tangent inclusion excludes dimensions zero and one. A
three-dimensional stratum is excluded because it would be open in the
ambient connected punctured space, forcing A to vanish identically by the
real-analytic identity principle. The remaining stratum has dimension two,
and equal-dimensional C1 inverse-function theory makes the included patch
locally open in it.

The analytic graph chart can be made semialgebraic without assuming the
original C1 surface was globally algebraic. At a point of the stratum,
select the tangent-plane projection. Its inverse is analytic on a small
local graph neighborhood. Choose a sufficiently small ambient ball so that
the stratum's intersection lies in this graph neighborhood. The ball and
stratum are semialgebraic; their projected domain and inverse graph are
semialgebraic by Tarski--Seidenberg. Restriction to a still smaller coordinate
ball preserves these properties. NA then gives Nash inverse coordinate
functions. This supplies the chart actually required by the next lemma.

The cited SA statement exactly permits finite connected analytic
semialgebraic strata. The cited NA lemma exactly identifies analytic
semialgebraic graphs with algebraic analytic functions on a semialgebraic
open set. Neither source imposes algebraic-number coefficients, so the
fixed arbitrary real k, d, and center cause no arithmetic restriction.

## 2. Holomorphic phase rigidity

This implication is justified. Away from the center, the positive real
radius has a local analytic algebraic square-root branch. Composition with
the Nash chart therefore makes r, z=y dot d, and the real and imaginary
parts of q algebraic analytic functions of two real coordinates. Shrinking
the chart gives holomorphic extensions with polynomial relations and
nonzero radius. The identity exp(ik(z-r))=-q extends from the real-open
coordinate ball to a complex polydisk by successive one-variable identity
principles. It is therefore an identity of holomorphic Nash functions on
an open connected complex domain, exactly as required by NE with K=1 and
exponent 1. This does not apply NE merely to an arbitrary real curve.

The cited NE definition and Lemma 2.2 match that special case. Their proof
uses algebraic branching and exponential-versus-algebraic growth; it does
not require the unrelated Hermitian-symmetric hypotheses elsewhere in the
paper. The candidate's supplementary meromorphic proof also checks out:
a generic line preserves nonconstancy and nontrivial polynomial relations;
the resulting algebraic germs lie in a finite extension of C(t), hence are
meromorphic on a common compact normalization. The continued identity of
logarithmic derivatives would equate a differential with a pole of order
at least two to one with only simple poles. A nonconstant meromorphic H
must have a pole on the compact surface. This is a contradiction.

A constant nonzero amplitude q is not a counterexample to the main lemma:
it violates the required uniform O(1/r) decay. Likewise, deleting the
algebraicity hypothesis would invalidate this rigidity step, but the actual
statement explicitly retains that hypothesis.

## 3. Extension along the full paraboloid

This implication is justified. The constant b=z-r is real and nonpositive.
When b=0, equality in Cauchy--Schwarz restricts y to the positive incident
ray, which has no two-dimensional patch. For b=-s<0, direct substitution
verifies the global parametrization

```text
y(v)=v+((|v|^2-s^2)/(2s))d,
r(v)=(|v|^2+s^2)/(2s),     v in d-perp.
```

It parametrizes a connected, unbounded, smooth two-dimensional paraboloid
and has r>=s/2>0. The nodal patch is open in it by the same
equal-dimensional inclusion argument. The nodal relation fixes q to the
nonzero constant -exp(-iks) on that patch. The function q restricted to
the entire paraboloid is analytic because its only allowed denominator is
a power of the radius. The identity theorem extends that constant to the
connected whole paraboloid. Along |v| tending to infinity, uniform decay
requires q to tend to zero. This is the contradiction.

No global continuation of the original arbitrary C1 surface is used, and
no denominator zero is crossed. These are the two natural hostile failure
modes of this step; both are explicitly excluded here.

## 4. All-center far-field corollary

This implication is justified, including centers inside the obstacle,
outside it, or on its boundary. The leading outgoing Hankel coefficient is
(-i)^(l+1)/k, and translating a center to c supplies precisely the factor
exp(-ik theta dot c). Thus finite angular support of
exp(ik theta dot c)F_D can be matched by a finite sum at c without changing
the incident plane-wave coefficient. Each harmonic degree is
finite-dimensional, so finitely many nonzero degrees is exactly the
finite-sum condition needed in this argument.

Rellich is applied only outside a sufficiently large containing ball,
where both scattered fields are regular and outgoing. It is not incorrectly
applied on a domain containing the multipole singularity. Their difference
then extends as zero throughout G_D minus {c} by unique continuation.
An open connected subset of R3 is polygonally path connected, and deleting
one interior point preserves path connectivity by detouring inside a small
ball around that point. If c is not in G_D, no point is deleted there.

A nonempty smooth bounded obstacle has a boundary patch avoiding the one
point c. Under the usual smooth-domain boundary hypothesis retained by the
problem, this patch is approached from the exterior side. The finite
multipole field is analytic through it, so exterior limits and the physical
zero Dirichlet trace produce a C1 nodal patch. This contradicts part (1).
Separate connectedness of D or its boundary is never introduced.

The cited scattering source explicitly defines a Lipschitz open set
without assuming it is connected; it reserves "domain" for a connected
open set. Its exterior hypotheses match the candidate. The zero-far-field
case of Lemma 2.5 gives the vanishing spherical L2 limit used in Rellich
Lemma 2.7. Theorem 2.10 applies to boundary data in H^(1/2), which contains
the smooth incident trace used here. Hence the source's actual assumptions
do not introduce an omitted obstacle-connectedness restriction.

## 5. Infinite sphere limit and exact radiation

The algebra and convergence check out. The last positive coefficient in
the Hankel modulus identity is ((2n-1)!!)^2. The Poisson integral for j_n
and its beta integral give the claimed double-factorial bound. Reversing
the finite Hankel polynomial's index gives a coefficient ratio bounded by
1/j!, including n=0 with the stated conventions. These bounds combine to
the displayed annular majorant, whose successive ratio is exactly
a^2/[s0(2n+1)]. No large-frequency approximation enters this calculation.

Uniform convergence on a slightly enlarged compact annulus makes finite
tails Cauchy in every derivative through the four-dimensional harmonic
lift exp(kt)v(x). The limit solves Helmholtz and is analytic on punctured
space. Importantly, the proof does not infer outgoingness from compact
smooth convergence. It separately bounds each radial Sommerfeld remainder
by (n+1)exp(s0)(2n-1)!!/[s^2 s0^n], producing a uniformly summable
O(s^-2) bound for the entire scattered series. The physical factor k is
restored correctly when s=k|x|.

The exact plane-wave expansion cancels the outgoing series on s=a.
Uniqueness then identifies the exterior restriction with the physical
coefficient-one sound-soft field. Each finite truncation falls within the
already proved finite-multipole class. Thus the candidate's failure of
preservation of nodal exclusion under smooth limits is an exact
counterexample to that proposed extension, not a numerical observation.

As disclosed above, this subsection checks a derivation to which the
auditor contributed earlier; it does not replace an independent nonauthor
review of Lemma 4.

## Expository strengthening, not mathematical repairs

Two short additions could make already valid steps easier to audit:

1. In Lemma 1, say explicitly that the relative interior obtained in the
   closed disk meets its interior, and use an ambient semialgebraic ball
   contained in the local graph neighborhood to construct the Nash chart.
2. In the direct-scattering source boundary, explicitly list the exterior
   Dirichlet datum h in H^(1/2)(Gamma) and the solution class
   C2 intersect H1_loc up to the boundary. The candidate's smooth data and
   solutions satisfy them already.

These points do not change a hypothesis or repair a false implication.
No candidate edits are required by a discovered mathematical error.

## First unsupported implication and scope

**No first unsupported implication was found within the reviewed scoped
statement and its declared dependencies.** The candidate is not a proof
of either original alternative. Its own infinite sphere limit prevents
using finite-multipole nodal exclusion as a general physical uniqueness
theorem. The original first open arrow remains the passage from the
available restrictions on an infinite outgoing field to incompatibility
of two distinct complete admissible sound-soft boundaries.

The native theorem search was additionally called for the punctured-domain
continuation step. It returned unrelated removable-singularity,
path-approximation, and harmonic-approximation results; none was imported.
The step was instead checked by the elementary path-detour argument above.

To reproduce this audit, first check the frozen hashes above, then read
the complete statement/blueprint and the cited local source passages.
The audit produces no computational theorem or formal proof and makes no
canonical claim promotion.
