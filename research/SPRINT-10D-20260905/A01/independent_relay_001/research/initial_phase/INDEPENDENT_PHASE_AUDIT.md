# Independent scoped phase and multiplicity audit

RH_MODE = RETHLAS_ONLY  
Role: independent reconstruction of three fresh statements; not final global nonauthor certification.  
History visibility: `AGENTS.md`, `data/relay001/main.md`, `data/relay001/original.md`, `results/relay001/main/PRELIMINARY_JUDGMENT.md`, the two relevant local skill files, and fresh work/messages in this assignment. No old project history or Device B access.  
Owned artifact: this file. No canonical control state was edited.

## Audit conclusion and dependency boundary

The physical-field phase-independence deduction and the strictly nested multiplicity deduction are mathematically valid with the standard PDE facts explicitly stated below. The unrestricted claim that every complex Dirichlet eigenfunction has constant phase is false; an exact regular ball example is given below. This does not settle either alternative of the original fixed-incidence problem.

The following standard facts are the dependency boundary of this scoped audit:

1. **Real Helmholtz unique continuation.** If a real-valued classical solution of `(Delta + k^2)v = 0`, with real constant `k`, vanishes on a nonempty open subset of a connected open set, it vanishes on that entire set. One transparent reduction is that `W(x,t) = exp(kt)v(x)` is harmonic on the product with the real line. Harmonic analyticity, followed by the identity principle on a connected set, proves the assertion.
2. **Outgoing exterior decay in three dimensions.** A classical Helmholtz solution outside a ball satisfying the outgoing Sommerfeld condition has the outgoing far-field expansion `v(r omega) = exp(ikr)(v^infinity(omega)/r + O(r^-2))`, uniformly in direction, and in particular is `O(r^-1)`. Only this last conclusion is used for phase independence. A fixed common multiplicative normalization of the far field does not affect any argument here.
3. **Zero-far-field uniqueness.** An outgoing Helmholtz solution outside a ball with identically zero far field vanishes outside that ball. Consequently it vanishes on any connected larger domain on which it solves the equation. To see the exterior assertion, project onto each spherical harmonic. The projected radial solution is a multiple of the outgoing spherical Hankel function; its nonzero leading outgoing coefficient is also the corresponding far-field coefficient. Zero far field forces every multiple to vanish. Completeness on each sphere and then unique continuation give the conclusion.
4. **Smooth sound-soft boundary regularity and trace.** For a smooth obstacle boundary, a physical Helmholtz total field with smooth incident data and zero Dirichlet boundary data is smooth up to that boundary from its exterior on compact local patches. For a bounded smooth domain, a function in `H^1` with zero boundary trace belongs to `H_0^1`. The weak Dirichlet eigenspace at `lambda` consists of the real functions `v` in `H_0^1` satisfying `integral grad(v).grad(phi) = lambda integral v phi` for every real `phi` in `H_0^1`.

“Smooth boundary” is used in its customary domain sense: locally the open set occupies one side of a smooth graph. It is not interpreted as permitting internal zero-thickness cracks that are not adjacent to the physical exterior.

These facts are stated with their relevant assumptions, rather than hidden in a claim of a completed verification. Literature grounding is assigned to the root. The root supplied the fresh source pointer Chandler-Wilde et al., *Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering*, Acta Numerica (2012), DOI `10.1017/S0962492912000037`, with Lemmas 2.5 and 2.7 for asymptotics and Rellich respectively. This auditor did not independently read that paper and does not certify that pointer or theorem numbering. The source pointer is not additional historical mathematical evidence. No `verify_proof_service` call was made because there is no complete global proof.

## Lemma 1: local phase independence of the physical field

### Statement and hypotheses

Fix the original real `k > 0`, unit vector `d`, and an admissible obstacle `D`. Write its physical total field on its connected exterior `G_D` as

`U(x) = exp(ik x.d) + u^s(x)`.

Then `Re U` and `Im U` are linearly independent over the real numbers on every nonempty open subset of `G_D`. Equivalently, no rotation of `U` by a fixed complex phase is real-valued on a nonempty open exterior subset.

### Proof

Suppose real numbers `a,b`, not both zero, satisfy `a Re U + b Im U = 0` on a nonempty open set `O` contained in `G_D`. Set `R = sqrt(a^2+b^2)` and choose real `alpha` so that

`exp(-i alpha) = (b + i a)/R`.

Then `v = Im(exp(-i alpha)U)` is a real Helmholtz solution on `G_D` and vanishes on `O`. Unique continuation gives `v = 0` throughout `G_D`. This use of unique continuation does not assert that the imaginary part of an outgoing solution is itself outgoing.

Since `D` is bounded, `t d` belongs to `G_D` for every sufficiently large positive `t`. Outgoing decay gives

`0 = v(td) = sin(kt-alpha) + O(t^-1)`.

For positive integers `n` sufficiently large, put `t_n = (alpha + pi/2 + 2 pi n)/k`. Then `t_n` tends to infinity and the displayed identity becomes `0 = 1 + O(t_n^-1)`, a contradiction. Therefore no nonzero real relation exists. The argument applies to any nonempty open subset, whether or not that subset is connected. QED.

### Scope and first unsupported line

There is no unsupported implication within the deduction once dependencies 1 and 2 are accepted. Connectedness of the full physical exterior is essential to this proof. A purely interior eigenfunction has no prescribed plane-wave asymptotic, so the final contradiction cannot be transferred to that setting. The incident coefficient remains exactly one throughout; no amplitude normalization is substituted.

## Lemma 2: multiplicity on a strictly nested difference domain

### Statement and hypotheses

Let `D1,D2` satisfy every original admissibility assumption, and add the auxiliary geometric hypothesis

`closure(D1) subset D2`.

Suppose their full complex far-field functions agree for the original fixed `k,d` and coefficient-one plane wave. Let `C` be any nonempty connected component of

`Omega = D2 \ closure(D1)`.

Then `C` is a bounded smooth domain, and the real Dirichlet eigenspace of `-Delta` on `C` at eigenvalue `k^2` has dimension at least two. Its two independent members are the restrictions of `Re U_D1` and `Im U_D1`.

### Proof: exterior equality and the outer trace

Write `Uj = U_Dj`. Strict containment implies `G_D2 subset G_D1`. The difference `U1-U2 = u1^s-u2^s` is an outgoing Helmholtz solution on the connected set `G_D2` and has zero far field. Dependency 3 and unique continuation imply `U1 = U2` throughout `G_D2`.

The compact set `closure(D1)` is contained in the open set `D2`, so it has positive distance from `boundary(D2)` when `D1` is nonempty. Thus `U1` is smooth in an open neighborhood of `boundary(D2)`. At every point of this boundary, approach from `G_D2` and use `U1 = U2` and the sound-soft trace of `U2`. This gives `U1 = 0` on all of `boundary(D2)`. Connectedness of `G_D2` matters: it ensures this field identity in the exterior adjacent to every outer boundary patch. If `D1` is empty, smoothness of `U1` there is immediate and the same argument applies.

### Proof: topology and regularity of each component

The two obstacle boundaries are disjoint, and

`boundary(Omega) = boundary(D2) union boundary(D1)`.

Indeed, near `boundary(D2)` the set `Omega` coincides with `D2`; near `boundary(D1)` it coincides with the exterior side of `D1`, because the whole inner boundary lies strictly inside `D2`. Away from these boundaries, membership in `Omega` is locally constant. Both types of boundary patch are therefore smooth, one-sided domain patches.

For completeness, each component `C` inherits this regularity. A boundary point of a component cannot lie in the interior of `Omega`: a small connected ball contained in `Omega` and meeting that component belongs entirely to that component. Thus `boundary(C) subset boundary(Omega)`. At a point of `boundary(C)`, choose a smooth coordinate neighborhood in which the `Omega` side is connected. It intersects `C` and therefore belongs entirely to `C`. In this neighborhood, `C` is exactly that smooth side. Hence every boundary point of `C` has a smooth domain chart. Boundedness follows from `C subset D2`. This argument does not assume that either obstacle or either boundary is connected, and does not require a global assertion that `Omega` is connected.

The exterior boundary regularity of `U1` on `boundary(D1)`, its smoothness across `boundary(D2)`, and its interior regularity show that `U1` restricted to `C` is smooth up to all its boundary patches. A finite cover of its compact closure gives membership in `H^1(C)`. It has zero trace on both types of boundary. Dependency 4 therefore gives

`Re U1|C, Im U1|C in H_0^1(C)`.

Both parts solve `(Delta+k^2)v = 0` classically inside `C`. Integration against compactly supported smooth test functions and density in `H_0^1(C)` give the real weak Dirichlet eigenvalue identity at `k^2`.

Finally `C` is a nonempty open subset of the connected exterior `G_D1`. Lemma 1 says these two restrictions are real-linearly independent. The real eigenspace therefore has dimension at least two. QED.

### Scope and first unsupported line

No mathematical defect was found in this strictly nested deduction under the stated dependencies. It immediately rules out an equal-data strictly nested pair if even one such component has eigenspace dimension less than two at `k^2`.

The original problem imposes no simplicity or spectral restriction. The step “dimension at least two, therefore impossible” has no justification for arbitrary smooth bounded domains. The topology proof also depends on strict containment; it supplies no smoothness or all-boundary-trace argument for general touching or overlapping obstacles. Neither missing extension is silently assumed.

## Exact counterexample to universal interior constant phase

### Claim being tested

Every nonzero complex solution of a bounded smooth-domain Dirichlet eigenvalue problem is a constant complex multiple of a real solution.

### Construction for the original fixed k

Let `F(z) = sin z - z cos z`. We have `F(pi) = pi > 0` and `F(3pi/2) = -1 < 0`, while `F'(z) = z sin z < 0` on `(pi,3pi/2)`. There is therefore a unique exact number `alpha` in this interval satisfying `F(alpha) = 0`. Set `R = alpha/k`.

For `r > 0` define

`f(r) = k [sin(kr) - kr cos(kr)]/(kr)^3`,

and set `f(0) = k/3`. On the ball `B_R` put

`V(x) = f(|x|)(x_1 + i x_2)`.

Equivalently, for nonzero `x`, this is `j_1(k|x|)(x_1+i x_2)/|x|`, with `j_1(z) = sin(z)/z^2 - cos(z)/z`.

### Exact regularity and equation checks

The convergent power series is

`f(r) = k sum_{m=0}^infinity [(-1)^m 2(m+1)/(2m+3)!] (kr)^(2m)`.

It is an entire power series in `r^2`, so `V` is real analytic on all of `R^3`, including the origin. Let `f(r) = sum c_m r^(2m)`. Its coefficients satisfy

`2(m+1)(2m+5)c_(m+1) + k^2 c_m = 0`.

Consequently termwise differentiation gives `f'' + 4 f'/r + k^2 f = 0` for `r > 0`. The identity

`Delta(x_j f(r)) = x_j(f''(r)+4f'(r)/r)`

then proves `(Delta+k^2)V = 0` away from the origin. Analyticity extends the equation through the origin. Since `F(kR) = 0`, one has `f(R) = 0`, so `V` has zero Dirichlet trace on the analytic boundary of `B_R`.

For sufficiently small positive `s`, continuity and `f(0)=k/3` give `f(s) != 0`. Evaluating a proposed real relation `a Re V+b Im V = 0` at `(s,0,0)` yields `a=0`; evaluating it at `(0,s,0)` yields `b=0`. Thus both real parts are nonzero independent eigenfunctions, and `V` cannot have constant phase.

### What this refutes, and what it does not

The first false line is the assertion that a complex vector in a real eigenspace must be a complex scalar times one real eigenvector. That conclusion does hold when the real eigenspace has dimension one; it fails here because multiplicity permits independent real and imaginary components.

This is an exact auxiliary counterexample to that interior claim, with no numerical root finding or floating-point residual. It is not an obstacle-scattering counterexample. Indeed, the entire continuation of `V` is `O(r^-1)` at infinity: `f(r)=O(r^-2)` and `x_1+i x_2=O(r)`. A physical coefficient-one total field is `exp(ik x.d)+O(r^-1)` and has modulus tending to one. If such a physical field equalled this `V` on an open exterior patch, unique continuation would equate them throughout its connected exterior, contradicting those asymptotics.

## Reproducibility and evidence classification

All computations are symbolic: the intermediate-value and derivative tests define `alpha` exactly; the displayed power series removes the apparent singularity; the coefficient recurrence verifies the PDE; two axial evaluations establish phase independence. No executable or numerical claim is made.

To reproduce the nested-domain audit, check the positive boundary separation, identify the local sides at the two boundary types, use connected exterior equality to obtain the outer zero trace, and apply the weak eigenfunction definition to the two restrictions. This explains every topology and regularity transition used here.

The interior constant-phase assertion is mathematically false. The full original theorem/counterexample and global independent verification are absent; this is missing proof evidence, not evidence that uniqueness is false. Root-side exact source identification is separate from this auditor's direct reconstruction.

Exactly one first global open arrow remains: **exclude, or realize by an exact admissible pair, a second sound-soft obstacle boundary compatible with the same coefficient-one plane-wave physical scattering data in the unrestricted original class, without adding simplicity or special geometry.**

Terminal verdict: **CHECKPOINT**.
