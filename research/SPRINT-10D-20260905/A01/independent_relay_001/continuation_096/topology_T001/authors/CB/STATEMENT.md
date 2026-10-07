# CB author: a finite connector obstruction that survives retuning

Latest carrying extension: `SMOOTH_SEAM_SUCP.md` proves the same conclusion for a regular one-sided C∞ detachment strip without assuming either wall is analytic. The planar theorem below is retained as the first self-contained special case. The extension is the preferred review target.

Role: one bounded author, `RH_MODE=RETHLAS_ONLY`, branch `CB_connector_author`.
Requested configuration: `gpt-6-astra / ultra`, fork none; hidden backend identity is not independently attested.
This is an author candidate, not fresh independent acceptance. CB and SC remain UNRESOLVED.

## Scope and dependencies

The result concerns a specified positive-thickness ball-to-torus connector family. It rules out an exact common physical field for that family, including fields re-solved after arbitrary global shape retuning that preserves the local collar hypothesis below. It is not a uniqueness theorem for the whole CB class. No old candidate verdict, spectral monotonicity theorem, axisymmetric reduction, or old degree enters the proof.

The proof uses convergent analytic power series, local odd reflection proved in `PROOF.md`, the outgoing spherical-harmonic expansion proved/identified there, and elementary topology of the explicit geometry in `GEOMETRY.md`. The complete physical system, including every resonant port mode, is recorded in `PHYSICAL_MATCHING.md`.

## Lemma: a flat graph is an analytic uniqueness set

Let `F(t,y,z)` be a complex-valued real-analytic function on a neighborhood of a box `(-a,a) × I × {0}`, where `I` is an open interval. Suppose `F(t,y,0)=0`. Let `h` be smooth on `(-a,a)×I`, zero for `t<=0`, strictly positive for `t>0`, and sufficiently small that its graph remains in the analytic neighborhood. Then

`F(t,y,h(t,y))=0` for `0<t<a`

implies `F=0` in an open neighborhood of the seam. Local uniformity on smaller boxes suffices. No nonvanishing-gradient hypothesis is imposed.

## Lemma: local flat-wall physical obstruction

Let a nonzero Helmholtz solution `u` be defined on the positive side of the plane `z=0` in a box, with homogeneous Dirichlet trace on the plane. It cannot also have zero trace on a smooth graph `z=h(t,y)` satisfying the previous lemma. This holds for arbitrary complex solutions and all tangential/angular dependence.

## Theorem: no equal far field in the specified nested connector family

Fix `k>0` and `d in S²`, and use precisely `p(x)=exp(ik d·x)` with coefficient one. Let `D1⊂D2` be bounded smooth one-sided materials with connected exteriors. Suppose that, in some rigid Cartesian coordinate chart around a boundary point, for positive constants `a,b,c`,

* `D1` has boundary `z=0` and material side `z<0` throughout the chart;
* `D2` has boundary `z=h(t,y)` and material side `z<h(t,y)` there;
* `h` is C∞, `h=0` for `t<=0`, and `h>0` for `0<t<a`, `|y|<b`;
* both graph pieces remain inside the chart.

Then their full complex far fields for that prescribed plane wave are different, in the normalization

`s_j(rθ)=exp(ikr) f_j(θ)/(4πr)+O(r^-2)`.

In particular this holds for the actual finite CB materials constructed in `GEOMETRY.md`. Each is a ball-like central body connected by one positive-width tube to a solid torus, each has boundary homeomorphic to `T²`, each has fundamental group `Z`, and the two are distinct. The connector crosses the sphere `Σ=∂B_3((-4,0,0))`; only the complement of its solid cap is the fluid port. Thus this is an obstruction on legal CB geometries, rather than on zero-thickness or unphysical endpoints.

The conclusion persists under any retuning of the central bodies, distant torus, or other walls, and under any change of the physical total fields, provided nesting, connected own exteriors, and the stated local collar/flare remain. There is no bound on `k`, no nonresonance hypothesis, and no symmetry hypothesis.

## First unsupported extension after the smooth-seam argument

`SMOOTH_SEAM_SUCP.md` replaces the constant-coefficient reflection with a four-dimensional harmonic lift and Lipschitz reflected metric, closing the regular C∞ detachment-strip case. What remains unsupported is extension to arbitrary C∞ contact sets without a full-sided strip, and to pairs with no shared collar or globally nonnested inaccessible walls. Merely making both collars nonanalytic does not escape the proved regular-strip obstruction.

## Reproducibility

Read `GEOMETRY.md`, then the lemmas and theorem in `PROOF.md`, and the necessary matching equations in `PHYSICAL_MATCHING.md`. All statements are symbolic and have positive fixed dimensions; no floating-point scattering computation is used. No author-side verifier request was made; the lead owns any scoped whole carrying submission.
