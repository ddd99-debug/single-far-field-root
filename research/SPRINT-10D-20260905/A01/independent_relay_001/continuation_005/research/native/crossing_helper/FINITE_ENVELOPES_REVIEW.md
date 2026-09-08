# Independent dependency check of finite_envelopes_v1

RH_MODE = RETHLAS_ONLY. gpt-6-astra / ultra.
Role: bounded history-aware helper, independently reconstructing the parent's
complete candidate; this is not a blind final audit or a proof-verifier service
response. The helper did not author or edit the reviewed files.

Reviewed files and SHA-256:

- statement.md:
  957a2d0c7a61a029bf7c0cf8542e92ae5403085e2524f64ed67495192559b624
- blueprint.md:
  36aceebf04bad536fcfb4547a0f67b726a512ca1352f9dedb0ba02e7cf35b588

Both are under results/relay001/main/continuation_005/finite_envelopes_v1/.

## Disposition

I found no unsupported implication in the complete scoped argument.
The proof establishes a finite list of common unbounded exteriors, finite
same-data supersets of a fixed obstacle, a finite inclusion-chain bound,
and a finitely generated regular-open envelope. It does not establish
finiteness of all obstacles or original uniqueness, and the final statement
expressly preserves that limitation.

The first open arrow toward the original problem remains exclusion or exact
realization of different admissible fillings behind the possible envelopes.
There is no identified first unsupported line inside the reviewed scoped proof.

## 1. Uniform containing radius and equality domain

The reference scattered field decays uniformly as O(1/r), while the fixed
coefficient-one incident wave has modulus one. A radius a can therefore be
chosen with |U_D0|>1/2 outside B_a.

For a hypothetical competitor H reaching radius rho>=a, a maximum-radius
point q of its compact closure lies on its boundary. Every tq with t>1 is
outside both obstacles and connects to infinity on the same outward ray.
This really puts tq in the unbounded common component, independently of
pockets or hidden intersections. Equality there and continuity at q yield
the contradiction with U_H(q)=0. Thus the same a works for all competitors;
choosing R>a supplies the claimed uniform margin.

No maximum principle for complex Helmholtz fields is used. No equality in a
bounded common component is invoked. The stated spherical-harmonic proof of
the outgoing zero-far-field implication has the correct radial ODE and
nonzero outgoing leading coefficient.

## 2. Localized nodal domains and H_0^1 truncation

The subtle point is compactness of the truncation support inside a possibly
very irregular nodal domain O.

The candidate supplies the needed hypotheses: v is smooth up to the compact
obstacle boundary, with zero trace, and O is contained in B_R. Consequently
v and its exterior gradient are bounded on the relevant compact region.
The zero extension across the smooth obstacle boundary is locally Lipschitz.

Every point of the boundary of O has zero limiting value. At a point in G_D,
a nonzero value would give a connected small ball in the same nodal component.
At a point on ∂D the zero Dirichlet trace applies. There are no other possible
boundary points.

After choosing the sign so v>0 on O, the support of
(v−epsilon)_+ restricted to O has compact closure disjoint from ∂O:
otherwise a sequence with v>=epsilon would converge to a boundary point with
value zero. This argument does not assume regularity of ∂O or finitely many
pieces of ∂O. The support also stays away from ∂Q because closure(O) is
contained in the compact set closure(B_R) inside Q.

The local zero neighborhoods at ∂O and the bounded local Lipschitz estimates
justify the weak gradient formula. Mollification near the compact support
gives H_0^1(O), and zero extension gives H_0^1(Q). Dominated convergence,
using the finite volume and bounded gradient, gives w_O in H_0^1(Q) and
grad(w_O)=1_O grad(v). The argument also yields H_0^1(O), though only the
cube membership is essential to the counting step.

Testing the weak Helmholtz equation with the compact truncation gives
the displayed identity with v(v−epsilon)_+. Passing to the limit yields
the exact Rayleigh quotient k². This is an exact variational identity,
not an approximate eigenfunction assertion.

## 3. Sine-basis dimension count

The normalization L^(-3/2) is correct because the squared sine integral on
each interval of length 2L is L. The eigenvalues are
pi²|n|²/(4L²), with all n_j positive.

The L² and gradient supports of distinct truncated nodal-domain functions
are disjoint almost everywhere. Therefore every linear combination in their
span has energy exactly k² times its squared norm. The proof does not merely
count individual functions with Rayleigh quotient k², which by itself would
not imply a dimension bound.

If there were M+1 such functions, a nonzero combination orthogonal to all
M low sine modes would have energy strictly larger than k² times its squared
norm, by the series identity. This contradicts the exact subspace identity.
The same argument excludes infinitely many nodal domains by selecting M+1.
The bound is uniform over the reference choice D because R,L and k remain fixed.

## 4. Nodal selection and relative regular-openness

For q in ∂E∩G_D, the only possible boundary source is ∂H. A point in G_H
would have a connected ball in the common exterior, while a point in H
cannot be approached from E. Equality on E and the zero trace of U_H
therefore imply U_D(q)=0. This establishes the required nodal barrier for
v=Re U_D inside G_D.

A nonzero nodal domain cannot meet both E and its complement: a path inside
that nodal domain would meet this barrier. A domain excluded from E cannot
meet {|x|>=R}; hence every excluded domain is in the finite bounded list.

The regular-open reconstruction is correctly relative to G_D. At a relative
boundary point, a one-sided H boundary chart has an open inner side excluded
from closure(E). Thus such a point is not in the relative interior of
closure(E). The candidate does not try to pass through ∂D or identify hidden
pockets by analytic continuation.

Since v is a nontrivial real analytic function in connected G_D, its zero set
has empty interior. The union of included nodal domains is consequently dense
in E. Relative regular-openness then reconstructs E exactly, proving that the
finite excluded-index set determines the entire unbounded common component.

This is the key reason the count survives irrational-looking hidden geometry,
rough pocket boundaries and exposed crossings. Only the boundary of E inside
the reference exterior enters the nodal selection.

## 5. Nested supersets and inclusion-chain bound

When D⊂H, connectedness of G_H gives E(D,H)=G_H. A smooth one-sided
regular-open obstacle is determined by its exterior, so finite common
exteriors give finite supersets.

For any finite strictly increasing chain with first member H_0, the reference
field is consistently U_H0 throughout the argument. The corresponding
exteriors strictly decrease. Excluded index sets therefore increase, and
the reconstruction formula forces each increase to be strict. There can
be at most N<=M such steps.

For an arbitrary totally ordered subfamily, selecting and sorting any M+2
distinct members would violate this finite bound. No smallest member of an
infinite chain is assumed. The bound M+1 is therefore valid as stated.

## 6. Finite generating envelope

For a finite family, every boundary point of the unbounded common component
O lies on at least one original obstacle boundary. Every neighborhood of that
point contains an open piece of the corresponding obstacle, disjoint from
closure(O). Hence O is regular open without any Lipschitz assumption on its
boundary.

The complement operation K=R³\\closure(O) then gives a bounded regular-open
set with exterior exactly O. The original obstacles, being open and disjoint
from O, lie in K. This use of interior/complement identities is correct.

At a fixed boundary point q, selecting one owner obstacle A_j gives a single
physical field smooth up to q. Its restriction equals the common field on O,
so it proves continuity and value zero at q. There is no need for a uniform
choice of owner as q varies.

Choose one competitor for each realized E(D_0,H). The unbounded common
exterior E_* of those finitely many representatives is contained in the
representative common exterior matching any H. It is therefore disjoint
from H. Since H is open, H⊂R³\\closure(E_*)=K. This is the precise finite
generating argument and does not presuppose that the family itself is finite.

The limit of the conclusion is respected: K may have corners or more complicated
boundary and is not asserted admissible. A zero boundary value on K is not
used to invoke an unproved nonsmooth scattering existence theorem.

## 7. Dependencies and original-goal scope

No continuation004 contact theorem is needed. The KSS source discussed in the
candidate is correctly labeled diagnostic, with its different Herglotz incident
class and additional hypotheses explicit. No result from it enters the proof.

The substantive imported mathematical background is limited to the smooth
exterior Helmholtz setup, its stated radiation expansion, interior analyticity,
spherical-harmonic completeness and Fourier/Parseval completeness. The candidate
states and instantiates the relevant forms; its new nodal and finite-envelope
arguments are supplied in full.

One cannot infer that the fiber is finite merely from this result: multiple
H contained in a fixed D all have E(D,H)=G_D, and finite envelopes need not
distinguish hidden fillings. The chain bound excludes long nested chains,
but by itself does not exclude an infinite antichain. These limitations are
already stated in the candidate and do not invalidate its theorem.

## Reproducibility and review limitation

Read the two hashed files in full. Reconstruct the proof in the order:
uniform R; compact nodal truncations; exact orthogonal-subspace energy;
relative nodal encoding; finite representative hull; finite-chain argument.
No code, numeric experiment or external theorem search is needed for this
dependency audit. This report is a bounded mathematical review, not a native
verify_proof_service output and not final nonauthor certification.

Terminal verdict: CHECKPOINT

