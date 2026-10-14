# Last zero-order phase test and return to the full-wall arrow

Same T0 and T_N. This is a bounded hostile-input check and a precise route boundary, not a separate theorem submission. Packet001 and its independent acceptance scope are unchanged.

## The useful order-zero distinction

For FIXED smooth h, the elementary latitude integration estimate in CHECKPOINT_006 gives Hh(x)=O(1/|x|), uniformly in direction. Thus

    f=H[a delta_d+b delta_-d+h]
      =a exp(ikd.x)+b exp(-ikd.x)+O(1/|x|)

is bounded and satisfies

    |f(x)| >= ||a|-|b||-C/|x|.

If |a| != |b|, it is bounded away from zero outside a sufficiently large ball. The constants depend on the fixed h; no cap parameter or sequence of smooth corrections is allowed to vary in that conclusion. The actual total field U=f-S_-q has the SAME property on its own exterior because the outgoing single layer is O(1/|x|).

This distinction is absent from packet001: its leading field x_j cos(kz) grows linearly on suitable transverse lines. Its singular-quotient countertest is therefore not a countertest to a bounded order-zero-specific argument.

## Quick hostile input requested by the coordinator

Provenance: this auxiliary formula was supplied by the coordinator in actual STEER_005. It is not an example supplied in the human user's fixed TASK, and it is not an author-discovered formula. The calculation below is the author's exact check of that bounded input.

Let z=d.x, rho=|x-zd| and

    f(x)=exp(ikz)-2 j_0(k|x|),
    alpha=delta_d-2/(4pi).

It is an entire tempered Helmholtz field, |f|<=3, with one zeroth-order atom and a fixed smooth correction. For R>2/k,

    |f(x)|>=1-2/(kR)>0,

and for R>=4/k its modulus is at least 1/2.

There is a unique t_0 in (0,2) with sin(t_0)/t_0=1/2. To check uniqueness, j_0'(t)=(t cos t-sin t)/t^2<0 on (0,pi): the numerator has derivative -t sin t<0 and initial value zero. At t=0 the regular value is 1 and at t=2 it is less than 1/2. The circle z=0, rho=t_0/k is a zero circle of f. At that circle,

    partial_rho Re f=-2k j_0'(t_0)>0,
    partial_z Im f=k,
    partial_z Re f=partial_rho Im f=0.

On a sufficiently small oriented meridian circle rho=t_0/k+s cos theta, z=s sin theta, the map f is homotopic through nonzero values to A s cos theta+i k s sin theta, A>0. The O(s^2) Taylor error is smaller than s min(A,k)/2 for small s. Hence its winding is +1, or integral Im(df/f)=2pi. No numerical root or approximate nodal claim is used.

There is no complete zero wall. Indeed Im f=sin(kz), so zeros require z=n pi/k. For n!=0, R>=pi/k>2/k contradicts the modulus bound. For n=0, the radial equation has just the circle above: beyond t=2, |j_0(t)|<1/2, and on (0,2) it is strictly decreasing. The zero set is exactly one circle, not a surface.

This refutes ONLY the inference 'bounded entire order-zero field, unbalanced atoms, and no zeros at large radius imply all phase periods vanish'. It is NOT asserted to lie in K for any pair, and it supplies no sound-soft full zero wall.

## Return to the correlated complete q/r condition

For a chosen admissible pair and incidence f, let q_alpha be the ACTUAL inner-obstacle normal and define the full outer defect

    t_alpha=(f-S_-q_alpha)|Gamma_+.

Exact compatibility is t_alpha=0 on the ENTIRE outer wall; only then does e=(f-S_-q_alpha)|Omega belong to E with r_e also the actual outer normal. The incident f itself need not vanish on either wall. In particular p is everywhere nonzero, while the hypothetical actual U=p-S_-q would vanish on the full walls. Passing from properties of f at infinity to those complete traces requires the missing source information, not a phase-lift assertion.

When t_alpha=0, the exact paid relations are

    e=S_+r_e-S_-q_e on Omega,
    S_+r_e=S_-q_e on D_- and G_+,
    S_+r_e=f on D_+.

The two-wall flux calculation in CHECKPOINT_005 gives one repeated radiation identity, with no atom determinant bound. The whole-chamber phase argument is the historical necessary-period result and is consistent with the hostile input's local phase behavior. The spectral displacement calculation in CHECKPOINT_007 retains the nonzero nearby-frequency defect; it cannot set that defect to zero based on equality at k. None of these calculations removes the pure-delta possibility at the single original k.

## Exact researched boundary

The first open physical arrow remains:

    For every original admissible fixed nested pair,
    [q,r are the same-e full-shell normals and S_+r=S_-q
     in D_- and G_+]  =>  S_+r is not p throughout D_+.

Equivalently, in the chosen candidate routes one still lacks the actual order-zero rank restriction or a proof that the correction h of a compatible lift delta_d+h cannot lie in K_0. These are not supplied by the tested relaxations. The current checkpoint records this researched boundary, not a new theorem establishing that arrow, not exhaustion of all methods, and not completion of general N.
