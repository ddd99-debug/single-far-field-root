# Remaining signed load after d293f2d5cf2747e2

This is an AUTHOR-UNVERIFIED postreview continuation, not a second
submission and not part of accepted d293f2d5cf2747e2. It uses only that
accepted fact as its mathematical premise. The finite algebra below
organizes the actual remaining source; it does not close an estimate.

Fix the same model and existing origin q,sigma as in that fact. Use its
A_q, Rhat and changed resonant logarithm ell, and write

    E=exp(q ell),
    C(ell)=q^(-1)E^(-1)(A_q-Rhat)E.

The canonical ell satisfies C(ell)=0. The complete source at the zero
state is C(0)=-Rhat1/q, which need not vanish. At any supplied positive
resonant ell, not only at the canonical zero, the derivative is

    DC(ell)varphi=A_q varphi
      +2q kappa^2[ell_theta varphi_theta+b(Dz ell)(Dz varphi)]
      -E^(-1){Rhat(E varphi)-varphi Rhat E}.                 (L1)

To verify this off zero, differentiate the quotient definition: delta E
=qE varphi and delta E^(-1)=-q varphi E^(-1). The product rule for
A_q(E varphi) is

    E A_q varphi+varphi A_q E
      +2q kappa^2 E[ell_theta varphi_theta+b(Dz ell)(Dz varphi)].

The two copies of varphi E^(-1)A_q E cancel without using C(ell)=0.
The Rhat contribution is the displayed commutator. This derives (L1)
directly, rather than extending a zero-state formula without checking it.

Define the strictly lower angular-order-at-most-one matrix B_ell by

    B_ell varphi=E^(-1)Rhat(E varphi)-varphi E^(-1)Rhat E
       -2q kappa^2[ell_theta varphi_theta+b(Dz ell)(Dz varphi)].

All ell coefficients have positive excess degree. Rhat is strictly lower
and already has angular order at most one. Consequently every term in
B_ell is strictly lower, each angular differential entry has order at
most one, and DC(ell)=A_q-B_ell has the unchanged diagonal A_(q,s).
The radial derivative Dz acts as the input degree in a matrix entry;
it does not raise that entry's angular order. This is not an analytic
operator norm assertion.

For an inherited positive resonant state ell0 and correction v, let

    Bav(ell0,v)=integral_0^1 B_(ell0+t v)dt.

At each cutoff this is polynomial integration. The fundamental theorem
for these finite polynomials gives the exact current equation

    C(ell0+v)=0  iff  (A_q-Bav(ell0,v))v=-C(ell0).       (L2)

The source is the ENTIRE residual of the actual inherited state. In
particular, the specified presentation based at ell0=0 is

    (A_q-Bav(0,ell))ell=Rhat1/q.                       (L3)

The seed was neither set to zero nor estimated separately from its
correlated response. Its exponential factors from the pointwise load
have been moved into the state-dependent averaged matrix by an exact
identity. Equation (L3) does not make that matrix bounded and does not
make Rhat1 a known convergent series.

At fixed ell0,v and fixed cutoff, (L2) is already in angular right
remainder form: its off-diagonal entries have order at most one.
Thus the elementary uniqueness argument in accepted d293f2d5cf2747e2
shows why another unit lower left multiplication cannot change its
fully right-reduced matrix or source at that fixed presentation.
It can reorganize an unreduced estimate, but contributes no automatic
improvement of the final recurrence.

In the accepted scalar scope a=epsilon=0, alpha=2pi/3, the fixed-gap
leading terms of B_ell are independent of its finite background values.
At gap6 the only quadratic input-degree contribution is the direct
R2 term c2 s^2, with c2=-kappa^8 bP3(b)/768; at gap9 the only cubic
one is the direct R3 term c3 s^3, with
c3=-9kappa^11 b^3(b-1)/64. All shifted R1, shifted R2 and local cross
terms have lower powers as in the accepted proof. Averaging over t
therefore preserves those leading coefficients, at each fixed gap.
Division by the actual A_(q,s+d)(0) gives the same bounded gap6 and
linear gap9 diagnostics. This paragraph is a deduction inside this
unverified continuation, not a new accepted coefficient theorem.

What remains unpaid is quantitative control of the particular solution
of (L2), with its particular source -C(ell0), and its full H'
reconstruction. If ell0 is a finite canonical truncation, that source
contains all its high residual coefficients; discarding them or
replacing the averaged matrix by DC(ell0) would introduce a new gap.
An arbitrary-forcing inverse is not required just to estimate this
source response. Conversely, the existing formal identities supply no
bound for that particular response. There is no contraction, sign
inequality, common analytic radius or canonical divergence proved here.

The target remains the full signed column norm in the accepted fact.
This note records the exact residual equation on which a future signed
estimate would have to act. It does not replace that estimate with
another scalar principal coefficient or an unsigned path calculation.
