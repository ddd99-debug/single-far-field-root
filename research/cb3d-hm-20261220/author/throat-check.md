# Author cross-check and continuation of the two-sign housing test

This note checks the primary files throat.md and throat-sign.md
and indexes the further author proofs here. It is not a terminal
service verification. The experiment uses a real hidden positive
chamber $C$, a true aperture inside a mirror-centered ball of
radius $\epsilon$, all negative material in that ball, and the
full negative even continuation outside it. The actual mixed
domain, boundary description, connectivity and containment
$M C\subset G_A$ in the negative half in throat.md §1 are
important. The statements below do not concern an arbitrary
prescribed interior load.

## Scope of the further results

* **throat-reflect.md** gives $\lambda_1(C)\le1+o(\epsilon^3)$
  unconditionally and $\lambda_2(C)\le1+o(\epsilon^3)$ if
  $1-\lambda_1(C)\gtrsim\epsilon^3$. Under any opposite
  second-level gap $\lambda_2(C)\ge1+c\epsilon^3$, one must
  have $\lambda_1(C)=1+o(\epsilon^3)$ and a divergent chamber
  norm ratio between two signs of the true selected real
  component. A cutoff on the dominant sign converges to the
  ground state in $H^1$ after normalization. The proof allows
  arbitrarily different physical amplitudes, and uses the true
  transmission and reflection of the whole chamber to handle
  local pockets inside the ball.
* **throat-phase.md** treats the remaining second-level gap.
  A real linear combination with modulus-one coefficient can
  be chosen orthogonal to the chamber ground state after the
  fixed cutoff. Its amplitude and chamber norm are controlled
  by the amplitude on the fixed sphere *of that same projection*.
  The reflection argument is used again after a different common
  normalization of both signs. No assumption on the direction
  selected by a large point value of the original complex wave
  is made.
* **throat-far.md** proves the improved second-level bound
  $\lambda_2(C)\le1+o(\epsilon^3)$ whenever the actual FF4
  norm stays bounded, without imposing any uniform limit
  geometry on the opening. A persistent gap forces the full
  far norm to diverge and its normalized fixed angular blocks
  to vanish. The proof uses the nonsquare-summability of every
  nonzero real projection of the prescribed incident atom.
* **throat-orders.md** upgrades the weak projection estimate at
  every intermediate scale. Its chamber norm, core amplitude
  and regular filling jets vanish faster than every power of
  $\epsilon$ relative to its own macroscopic sphere amplitude.
  For the singular real coefficients the bound includes the
  entire $\ell^2$ tail. The regular incident cancellation holds
  at every fixed angular order and need not hold on the full
  sequence in $\ell^2$.

Thus the unrestricted order-three constant in throat-sign.md
has not been removed here. Its possible persistence would require
the extreme ground-state tuning, unbalanced signs and increasingly
concentrated, unbounded far amplitudes simultaneously. These are
necessary conditions only.

## Specific checks on the original argument

1. The extension of the negative total by reflection outside
   $B_\epsilon$ is regular across the exterior plane by its
   actual Neumann condition. The continuation has the same
   complex far field at infinity by equality in the unbounded
   common fluid. Its agreement at the exterior terminal
   segments uses the mirror identity on $E$ separately on
   each side. It does not identify the two hidden fields.
2. At order $l$ the finite Hankel polynomial has last term
   $-i e^{ir}(2l-1)!!r^{-l-1}$ after the prefactor, with
   the other terms at a fixed small $s$ summing in modulus
   to at most $e^{2s}-1$ times the last magnitude. This gives
   (H5). The addition theorem in the $L^1$ argument costs
   $2l+1$ up to $4\pi$, and the resulting geometric tail is
   small uniformly up to the far limit at any fixed exterior
   radius. In the FF4 convention and unit frequency the real
   optical identity is $\|F\|_2^2=16\pi^2\Im F(e_3)$.
   Combining with $M\le C(1+\|F\|_2)+o(M)$ indeed bounds
   both $M$ and $\|F\|_2$ on the hypothetical polynomial
   subsequence of (N2).
3. The nonempty bounded physical Dirichlet piece in
   separator.md §3 gives the positive occupied volume. The
   Faber–Krahn bound at eigenvalue one uses the radius
   $\pi$ in dimension three. The radial argument first bounds
   the outer radius by the absence of exterior zeros there,
   then removes a fixed small central volume. The remaining
   directions have area uniformly bounded below. On their
   limsup the finite limiting multipole has a zero at some
   radius in a common compact interval. No uniform
   parametrization of the exit radii is needed. A countable
   cover of the regular stereographic branch neighborhoods
   and the positive-measure vanishing principle for real
   analytic functions justify the step to one open branch.
   On that branch a nonconstant algebraic line phase cannot
   have an algebraic exponential, by the polynomial relation
   and imaginary-axis argument of throat.md §5. The resulting
   paraboloid of constant phase is unbounded, contradicting
   the actual unit incident modulus. In particular (N2)
   needs the outgoing *complex* total; applying that argument
   directly to an arbitrary one real projection would be
   unjustified.
4. Bounding the signed mean at the small sphere uses just
   the order-zero coefficient controlled at a fixed radius
   and therefore costs $C M/S$. The chosen real projection
   then has each sign integral superpolynomial relative to
   $M$. It is not necessary that its two chamber norms be
   comparable. Positive-part subsolutions can be tested by
   nonnegative bounded energy tests not vanishing on the
   wall by composing with a convex derivative zero at zero.
   The mixed comparison with $j_0$ uses both sides at once,
   so incurs no unproved sign of the aperture flux. The
   positive half-ball comparison at the plane away from
   the window is valid by the Dirichlet boundary description
   and the subharmonic lift. It furnishes the extra $x$
   and hence the factor $\epsilon N$ in (N3).
5. The sign cutoff loses $O(\epsilon^5)$ of the relative
   mass and costs $O(\epsilon^3)$ in relative Dirichlet
   energy. The two nonnegative tests have zero mutual
   energy by disjoint positivity sets and the Sobolev
   derivative property on level sets. Their cutoffs belong
   to $H^1_0$ on their positivity domains by approximation
   with strictly positive level truncations. This checks
   the separate volume applications. The order-three bound
   itself does not show that the first eigenvalue lies
   close to one.

No structural error was found in throat-sign.md. Two potential
overextensions arose in developing the sequel. Projecting just
one sign against a positive ground state drops an interior
nodal-set term. The small signed projection formula in
throat-reflect.md is intentionally for the unsplit actual
solution. Also the resulting spectral bound controls
$(1-\lambda_1+c\epsilon^3)t_s^2$, not
$(1-\lambda_1)t_s^2$. It is therefore invalid to infer a
bounded sign norm ratio when the ground state lies within
$o(\epsilon^3)$ of one. The weak-phase argument keeps this
remaining case explicitly.
