# Lane C — exact construction/refutation

## Frozen target and gate ledger

This lane sought an admissible smooth sound-soft \(D\) for which the exact field

\[
u_D=e^{ikd\cdot x}+u_D^s
\]

has a bounded connected \(H_0^1\) pocket.  Every candidate was required to pass, separately:

1. exactly one incoming atom \(\delta_d\) with coefficient one;
2. a classical Sommerfeld-outgoing remainder;
3. exact, not residual, zero trace on \(\partial D\) and the candidate wall;
4. a bounded connected pocket at the frozen \(k\);
5. smoothness and connected-exterior checks for any second obstacle;
6. no use of a numerical or Rethlas certificate.

No attempted construction passed all six gates.

## Plan C1 — radial and spherical construction

For \(D=B_a(0)\), the exact partial-wave expansion is

\[
u_a(r,\omega)=4\pi\sum_{\ell,m}i^\ell\overline{Y_\ell^m(d)}
\left[j_\ell(kr)-\frac{j_\ell(ka)}{h_\ell^{(1)}(ka)}h_\ell^{(1)}(kr)\right]
Y_\ell^m(\omega).
\tag{C1.1}
\]

A second concentric zero sphere \(r=b\) requires

\[
\frac{j_\ell(kb)}{h_\ell^{(1)}(kb)}
=\frac{j_\ell(ka)}{h_\ell^{(1)}(ka)}
\quad\text{for every }\ell.
\tag{C1.2}
\]

For fixed positive \(z\),

\[
\frac{j_\ell(z)}{h_\ell^{(1)}(z)}
\sim\frac{i z^{2\ell+1}}
{(2\ell+1)!!(2\ell-1)!!},
\]

so (C1.2) forces \(a=b\).  This reproduces the already frozen spherical exclusion rather than creating a new theorem.  The exact radial pocket \(j_0(kr)\) fails the first gate: it is a uniform Herglotz incidence, not a single plane wave.

## Plan C2 — separable and symmetry-protected doublets

For axial incidence on a rotationally symmetric obstacle, a regular connected closed zero surface must be rotationally invariant: if \(\xi=d\times x\), then \(\xi\cdot\nabla u=0\); on a regular wall \(\nabla u=q\nu\) with \(q\ne0\), hence \(\xi\cdot\nu=0\), and the complete rotation flow preserves the wall.  This reduces, but does not solve, the outer-ball route.

Exact analytic toroidal shells can have the protected doublet

\[
\operatorname{span}\{F_n(r,z)e^{in\theta},F_n(r,z)e^{-in\theta}\}.
\]

For axial incidence the coefficient-one atom lies in weight zero, so it cannot excite a nonzero-weight doublet.  For nonaxial incidence the group orbit creates infinitely many directions and violates the singleton fixed-pair gate.  Confocal spheroids fail differently: a plane wave excites infinitely many angular modes, while a second confocal wall would force all those modes into a finite-dimensional Dirichlet eigenspace.  Thus symmetry gives exact double zeros and simultaneously defeats atomic matching.  A surviving construction would require a symmetry-neutral accidental doublet.

## Plan C3 — deformation and shape derivative

At a regular moving wall \(\Gamma_t\), differentiating \(U_t|_{\Gamma_t}=0\) gives

\[
\dot U+qh=0,
\qquad q=\partial_\nu U,
\tag{C3.1}
\]

where \(h\) is a **real** normal speed.  Therefore

\[
\boxed{\operatorname{Im}(\dot U\overline q)=0,
\qquad
h=-\frac{\operatorname{Re}(\dot U\overline q)}{|q|^2}.}
\tag{C3.2}
\]

Writing \(h=-\dot U/q\) without the phase condition is invalid.  For two separated walls, the response at one wall to deformation of the other is smoothing; after phase-transverse projection the linearized map is compact and generally has nonclosed range.  Ordinary Banach-space IFT and finite-mode matching therefore do not yield an exact physical branch.

The natural homotopy from a radial Herglotz double-zero seed toward the single plane wave has real inner-wall velocity coefficients satisfying, along an infinite congruence class,

\[
|f_\ell|\ge
c,a\frac{(2\ell+1)(2\ell-1)!!}{A^{\ell+1}}.
\tag{C3.3}
\]

These grow faster than the spherical-harmonic coefficients of any distribution.  Hence no standard \(C^1\) double-zero branch with distributional real velocity leaves that seed along this homotopy.  This does not exclude an isolated root or a nondifferentiable branch.

## Plan C4 — explicit outgoing sources

For a plane wave plus one outgoing monopole,

\[
U=e^{ikd\cdot x}+A\frac{e^{ik|x-y|}}{4\pi|x-y|},
\]

the modulus equation \(U=0\) first fixes \(|x-y|=|A|/(4\pi)\); the phase equation restricts \(d\cdot(x-y)\) to discrete values.  The zero set is a union of latitude circles, isolated points, or the empty set, never an open surface.

There are exact two-atom-plus-smooth-tail entire fields close to \(j_0\) with nested analytic zero surfaces.  Their incoming distribution contains both \(\delta_d\) and \(\delta_{-d}\) plus a smooth tail, so they fail the first gate.  Finite multipoles, finite jets, and numerical residuals fail for the same reason or because exact zero is absent.

## Conditional fill-in bridge

The following bridge is included to enforce the issue's warning that a PWNCE refutation is not automatically a terminal counterexample.

**Lemma C-FILL-IN.**  Suppose a connected compact embedded \(C^\infty\) surface \(\Sigma\Subset X_D\) satisfies \(u_D|_\Sigma=0\).  Let \(G_\Sigma\) be its bounded side and set \(\widetilde D=D\cup G_\Sigma\).  Then \(\widetilde D\) is a bounded open set with smooth boundary and connected exterior, \(\widetilde D\ne D\), and

\[
u_{\widetilde D}=u_D\quad\text{in }X_{\widetilde D},
\qquad
u_{\widetilde D}^{\infty}=u_D^infty.
\tag{C4.1}
\]

**Proof.**  The positive distance between \(\Sigma\) and \(\overline D\) gives disjoint tubular collars.  Components of \(D\) inside \(G_\Sigma\) are swallowed; the remaining boundary components and \(\Sigma\) form a disjoint smooth boundary.  The exterior is \(X_D\cap\operatorname{Ext}(\Sigma)\).  A path in \(X_D\) can be made transverse to \(\Sigma\); replace each finite excursion into the bounded side by a path on a nearby exterior parallel copy of the connected surface.  This proves exterior path-connectedness.  The old field solves the exact direct problem outside \(\widetilde D\), has zero trace on every new boundary component, and retains the coefficient-one incidence and the same outgoing part.  Direct-problem uniqueness proves (C4.1).  Finally, \(\Sigma\subset X_D\) ensures that adding its bounded side changes the open set.  \(\square\)

This bridge is a gate check, not the construction: no such physical \(\Sigma\) was found.  A merely capacitary pocket with singular or nonembedded boundary may not satisfy the lemma's hypotheses.

## Lane conclusion

`LANE_C_FINAL = RIGOROUS_SCOPED_OBSTRUCTIONS_NO_EXACT_PHYSICAL_POCKET`

`EXACT_PHYSICAL_CONSTRUCTION = NONE`

The first construction gate still open is the existence of a symmetry-neutral admissible \(D\) and an exact bounded physical pocket, equivalently exact coefficient-one cross-wall self-consistency for a symmetry-neutral double-zero geometry.  No computation was used and `RETHLAS_REQUIRED = FALSE`.
