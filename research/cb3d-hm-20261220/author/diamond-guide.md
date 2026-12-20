# Reading the different-degree comparison

HM author results, not a terminal verification. The references
outside this folder are to the HM primary author folder. Use the
corrected diamond-node.md. Its earlier version retained for
history has the wrong factor in the kernel derivative.

## Combined statement

Use the smooth parabolic infinite jet at the visible circular rim,
the narrow holomorphic sector with uniform flatness on the buried
side, and the nonzero smooth flat exposed displacement in
diamond-angles.md. The real apparatus may have arbitrary behavior
away from the required collar and visibility. In particular the
complex angular frequency of the exposed displacement is not
bounded in advance. Take two actual smooth real lower mixed
solutions as in diamond.md with the additional reflected zero
trace. Suppose their transverse degrees differ, $m<l$, and
write $u,v$ for the respective nontrivial angular coefficients
of the leading pressures as in (D4).

The following are necessary.

* All real angular zeros of $u$ and $v$ are simple.
* Let $U$ be the set of zeros of $u$ not shared with $v$ and
  $V$ the zeros of $v$ not shared with $u$. Then $V$ is nonempty.
  If $U$ is nonempty, every open arc between consecutive points
  of $U$ must contain a point of $V$.
* If $u,v$ have common reflection parity, the number of distinct
  real zeros of $v$ is at least that of $u$ **plus two**.
  Indeed neither $U$ nor $V$ can contain a reflection fixed
  point. In even parity neither coefficient can have a simple
  zero there. In odd parity both vanish at each fixed point.
  Both sets are invariant under reflection, so if $U$ is empty,
  nonempty $V$ has at least two members. Otherwise the arcs
  containing the two fixed points are distinct reflection-invariant
  arcs, each containing at least two points of $V$. Every other
  arc contains at least one. Add back the common nodes to obtain
  the stated comparison.

For the real $J$-symmetric first pressure equation the physical
quadratures are independent by propagation of any dependence to
the unique prescribed plane at infinity. They have common even
parity. The equal-degree argument of diamond-angles.md gives a
basis with different degrees by cancelling the common leading
term if necessary. Therefore the preceding necessary conditions
hold for the actual reduced quadratures. They are conditional
constraints on a physical match, without assuming a chamber
return or identifying fields across the hidden fluid.

These statements do not eliminate all pairs at the level of
pressure orders and zeros. For example the abstract angular
functions $u=1,\ v=\cos\phi$ pass them. These functions are
not asserted to solve even the full local problem. Failure
to exclude a simple zero belonging only to the higher-degree
pressure leaves a genuine gap.

## Proof dependencies and order of reading

1. Start with diamond.md §§1–4 for the characteristic product,
   (D3) and (D4), and diamond-weight.md for radial lower moments
   and the Mellin triple. The necessary equal-degree reduction and
   the complex angular root near ordinary angles are in
   diamond-angles.md. The lifting across simple real pressure
   nodes uses diamond-node.md §1. The associated primary
   continuation arguments are in critical.md, critical-shift.md,
   radius.md and turn-transfer.md. See diamond-review.md here
   for the author-side cross-check of the first two primary
   comparison files.
2. **Classification of node orders.** In this folder use
   diamond-variable.md for two weighted derivatives, then
   diamond-gauge.md §1 for the factorization and §3 for the
   nondegenerate complex angular circle. The exact axis trace
   removes the multiple-order zero-slope exception in
   diamond-laurent.md. The remaining order cases with zero
   double-pole coefficient require diamond-moving.md and its
   two proof files diamond-moving-norm.md and
   diamond-moving-energy.md. The extra power of logarithmic
   radius in the moving weight, the associated positive
   mixture of Mellin norms, and the corner term in its energy
   are all needed. This proves the first bullet above.
3. **The real angular domains.** Use diamond-variable.md for
   the slab estimate and diamond-gauge.md §1 for the sign of
   the gauge exponent. The interval coordinate and end estimates
   come from diamond-end.md §§1–3. Then read diamond-sign.md
   with diamond-sign-tail.md, followed by diamond-common.md for
   the additional common simple zeros. If $V$ were empty and
   $U$ also empty, the real circle test would contradict the
   pair. If $U$ is nonempty, any consecutive arc of $U$
   missing $V$ has exactly the interval configuration with
   only common simple interior zeros, again a contradiction.
   This proves the second bullet.
4. The earlier real turning-potential proofs in
   diamond-gauge.md §2, diamond-gap.md, diamond-end.md §4
   and diamond-twin.md give independent estimates on restricted
   types of real potentials. Their spectral gap restrictions
   are superseded by the two-weight signed argument. The
   higher turning point cutoff countertest in diamond-twin.md
   explains the need to move beyond those estimates.

## Specific failure tests

At an isolated simple zero of only $v$, the constant angular
Fourier coefficient in diamond-gauge.md §4 has no large term.
The Laurent argument cannot discard the constant mode. On the
real arc the required gauge radius $\rho=(u/v)^{1/(l-m)}$
grows without bound there. The moment proof near a zero of
$u$ relied on precisely the opposite inequality for the
radial scale. A cutoff at a zero of $v$ is not justified by that
proof. A derivative of an angular cutoff in the signed identity
would have to pay an extra inverse radial power, as explicitly
handled by the uncut end estimates at zeros of $u$. Finally
the correction with the physical derivative $T$ must retain
the cubic kernel term as well as the local cubic jet.
