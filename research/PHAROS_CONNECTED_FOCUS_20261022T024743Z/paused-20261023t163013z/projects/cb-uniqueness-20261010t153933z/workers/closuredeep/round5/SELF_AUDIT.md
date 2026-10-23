# Author audit of the whole R5 candidate

execution_backend: PHAROS. This is an author stress test, not an
independent correctness verdict or a replacement for fact_submit.

## Carrying checks

1. **Realization and ellipticity.** The conjugated strong operator uses
   D_t=∂t-zχ'∂θ, including -zχ''∂θ in D_t². For z=x+iy the principal
   real part is the expression in P2, not merely the unchanged
   diagonal symbol. The two strict inequalities controlling it hold
   on the whole cutoff support. A steep-cutoff variant fails this
   test; it is excluded by the explicit |χ'|≤4/3 choice.
2. **Fredholm is not inverse.** P3 only obtains index zero and finite
   regularity. P4 separately proves injectivity by analytic kernel
   transport. The actual real full outgoing inverse is used only
   after that transport reaches z=0.
3. **Analytic vectors.** The recursion includes the L² remainder in
   the H² estimate. It is controlled by ||X u_(n-1)||L²≤C_Xq_(n-1),
   not discarded. Dividing by n! gives the displayed recurrence,
   and both terms are included in the A_X choice. Its constants are
   uniform along the fixed imaginary segment. No eigenfunction
   analytic-radius hypothesis is inserted.
4. **Kernel boundary conditions.** X is tangent at the COMPLETE
   torus wall and vanishes near the sphere. Every transported
   vector retains zero Dirichlet data and the exact same full
   outgoing condition. The zeroth term is preserved near the sphere;
   higher terms vanish there. Complex transport is obtained from a
   convergent H² series and the real-flow identity, not by evaluating
   a merely smooth function at complex points.
5. **Actual graph and original source.** The radial cutoff map gives
   exactly r=8+a kf on the whole wall. Its angular complexification
   evaluates the ACTUAL finite polynomial, so all degree and size
   costs occur in C_f and the graph disk. The incident load stays
   coefficient-one exp(i x3); global azimuthal rotations preserve it.
6. **Independent spaces and mode dependence.** The analytic Sobolev
   and Fourier algebra spaces are defined for all periodic input
   data. Finite regularity of the shifted full three-dimensional
   inverse gives the one-derivative DtN bound. A reference single m
   costs |m| for its φ derivative. No modal exponential is hidden
   in that inverse estimate.
7. **Normals/areas.** The graph cross product gives (6.1), q_a is
   the scalar kN_a h_a, and q_a dS_a is separately stated. Formula
   (6.3) retains the two tangential terms for nonzero Dirichlet data.
   Complex square roots use algebraic squares and the branch at one.
8. **Eulerian conversion.** The zero pulled trace is not g_n. The
   old-wall trace is V(a,-a fbar), constructed by an explicit first-
   order normal system with actual h_a. The normal graph coefficient
   A, mixed derivatives, curvature terms and potential in that
   system were expanded and checked directly from (1.2).
9. **Short Cauchy convergence.** Every normal Dyson iterate spends
   2ε/n, and its ordered simplex contributes 1/n!. The resulting
   geometric series is uniform in a. The source of the positive
   normal radius and all angular margins are explicit; the normal
   evolution is not invoked as an unnamed general theorem.
10. **Actual trace growth.** G is bounded on an a disk and on a
    fixed θ strip larger than σ. Its φ margin bounds the sum over
    ALL m by a convergent geometric series. This produces H_n≤CA^n
    directly, with no assumed limsup, and matches the normalized
    actual sound-soft recurrence.
11. **Gauge and deep mode cost.** The potential is exactly
    r²[1+(1/4-m²)/ρ²]. The state uses μ=1+|m|. Fourier algebra
    estimates give linear μ growth, not m² growth. The full
    Galerkin limit and its initial compatibility are included.
12. **No repeated continuation loss.** Bphi=128T1+4 is chosen once.
    Its cost enters the analytic graph radius. The later factor
    exp(128μ|t|) is paid once for each actual mode, never at successive
    Taylor orders. The poloidal margin remains positive at T1>T.
13. **Complete fluid and both periods.** The exterior part of the
    modal layer is connected by radial paths to r=9. This proves
    the overlap needed for actual physical identification. Global
    connectedness alone is not substituted. The rotation axis is
    handled in the original exterior; no toroidal chart crosses it.
14. **All fixed orders.** Uniform field bounds hold on an open fixed
    shell and a larger parameter disk before j,l are requested.
    Interior Helmholtz estimates and parameter Cauchy estimates
    therefore preserve one domain and one a_* for all fixed orders.

## Attempted falsifications and scope limits

Two prepublication clarifications were made after rereading the whole
proof. The graph operator is defined by first pulling back the STRONG
scalar equation and then rewriting it in fixed real volume, so its
a=0 member equals P3's A_z exactly. The preliminary graph radius also
explicitly preserves the positive real principal form, which is needed
for uniform finite regularity in addition to Neumann invertibility.
The common exterior overlap is explicitly connected by radial fibers.

The analytic inverse would fail to follow from coefficient holomorphy
alone; P4 addresses precisely this possibility. A positive-real-part
bound of ρ is likewise insufficient for the φ principal coefficient;
the stronger Re ρ>|Im ρ| is proved. A normal component in the flow
would create boundary defects in the kernel recursion; the chosen
flow is exactly tangent and constant in t near the wall. A noninvariant
incident wave under the azimuthal rotation would alter the load; the
frame e3=d makes the actual prescribed incident plane invariant.

The old flat-sequence counterexample does not satisfy the shape
recurrence and is not repeated or used here. No concrete counterexample
to this actual distorted-operator proof was found in the author audit;
that absence is not an independent proof of correctness.

The new sub65 DEEP_DATA_STRIP_ADVICE was initially absent, then read
in full when available. It supplies first-order/fixed-mode membership
but expressly leaves uniform spectral pricing open. It is not a
predecessor. The new argument takes a different route through a full
shifted inverse and does not infer an operator bound from that advice.

No mathematical computation, verifier call or actor was used. A few
initial documentary apply_patch attempts had unmatched contexts and
changed no files; the intended edits were then applied with exact
single contexts. No mathematical result or frozen file was altered by
those failed patch attempts.

The candidate's main independent-review risk is the whole elliptic
realization/kernel-transport argument and its connection to the
actual graph. It must be assessed together with the width consumer,
not accepted through this checklist. No correctness promotion occurs
in this round.
