# Actual phase connection pays a thin-layer source cost

Main independent calculation after reading C1 continuation01 P1--P3,
2026-10-13T03:50UTC. UNVERIFIED. This is a scoped cost of that concrete
field-dependent implementation; it does not refute all source comparisons.

On one original smooth wall use physical normal distance n>0 into its
own fluid, q=partial_nu U, Q=|q|, and j=Im(conjugate(q)grad_Gamma q).
For epsilon>0 the regularized actual-phase vector is

  H_epsilon=Im(conjugate(U)grad U)/(k(|U|^2+epsilon^2)).

Consider a multiplier X_epsilon=X_base+c H_epsilon, with fixed smooth
X_base, fixed smooth scalar a, and fixed smooth c>=0. All fixed
coefficients and their derivatives are bounded on the wall collar.
C1's local implementation has c=(1-eta)kappa. No field on the material
side is used in the calculation.

## 1. The full leading matrix on a noncritical patch

First restrict to a compact wall patch where Q>=q0>0. The real collar
equation gives U=nq-Hn^2q/2+O(n^3). In particular

  Im(conjugate(U)grad_Gamma U)=n^2 j+O(n^3),
  Im(conjugate(U)partial_n U)=O(n^3).

Put v=j/Q^2 and a_epsilon(n)=n^2 Q^2/(n^2 Q^2+epsilon^2).
Uniformly on this patch,

  (H_epsilon)_T=a_epsilon v/k+O(n a_epsilon),
  partial_n(H_epsilon)_T=a_epsilon' v/k+O(1),
  a_epsilon'=2n Q^2 epsilon^2/(n^2 Q^2+epsilon^2)^2.

Tangential derivatives and partial_n(H_epsilon)_nu are O(1).
For the latter statement the normal component has the form
O(n^3)/(n^2 Q^2+epsilon^2); differentiating its Taylor representation
gives a uniform O(1) bound on a fixed noncritical patch. Coefficient
derivatives in the tangential bounds are also uniformly bounded there.

Consequently the ENTIRE strain
M=2sym DX_epsilon+(a-div X_epsilon)Id has the form

  M=(c a_epsilon'/k)(nu tensor v+v tensor nu)+O(1).       (M4.1)

The divergence has no term of size a_epsilon': the singular mixed
matrix is trace-free since v is tangential. Thus the full scalar
potential k^2(div X_epsilon-a)-Delta a/2 is O(1) on this patch.
The nonsingular connection and all scalar terms have not been deleted;
their integrals over a shrinking collar tend to zero.

## 2. Integrate the actual negative part

For b tangential the matrix nu tensor b+b tensor nu has eigenvalues
|b|,-|b|,0 and nu.M_-nu=|b|/2. Also grad U=q nu+O(n). Applying this to
(M4.1) yields the leading negative density

                 c a_epsilon' |j|/(2k).

This is a mixed normal/tangential strain cost even though H_epsilon
vanishes on the wall itself. The replacement of M_- by the displayed
leading matrix has O(1) norm error: in an eigenbasis-pair expansion,
the scalar1-Lipschitz function lambda->lambda_- is1-Lipschitz in
Frobenius norm. The gradient and volume-Jacobian errors are bounded by
O(n a_epsilon'+1). For fixed small delta,

  int_0^delta a_epsilon' dn -> 1,
  int_0^delta n a_epsilon' dn = O(epsilon),

uniformly where Q>=q0. Therefore, for every such compact patch B,

  lim_{delta->0} lim_{epsilon->0}
    int_{B x(0,delta)} grad conjugate(U) M_- grad U
                  = (1/(2k)) int_B c|j| dS.             (M4.2)

The same limit includes the scalar negative budget because that part
is O(delta). No uniform estimate at critical points q=0 is claimed.

## 3. Retain critical sets and the complete measured source

Exhaust the noncritical set by compact patches with Q bounded below.
The full negative budget is nonnegative, so (M4.2) supplies the complete
wall LOWER bound

       liminf N_epsilon >= (1/(2k)) int_Gamma c|j|.      (M4.3)

Here the integral on {q=0} is exactly zero because j=0 there. This is
not omission of an uncontrolled negative term: extra costs near that
set can only increase N_epsilon. Global equality would require a
separate uniform critical-set estimate and is not asserted.

MAIN02's independently reconstructed full-wall Green identity gives
2 int(Pnu).j=B=2k Fgap, with P=Id-d tensor d. Hence

             int_Gamma |j| >= k Fgap.

If c=1 on the complete wall, this implementation therefore pays at
least Fgap/2 in its vanishing-width phase transition. For the actual
collar-matching coefficient c=1-eta on the wall, only the exact bound

  (1/(2k)) int c|j|
       >= Fgap/2-(1/(2k))int eta|j|                     (M4.4)

is justified. The collar subtraction must remain. Each original wall
uses its OWN q_j,j_j; no hidden-fluid equality is assumed.

This calculation identifies a concrete nonzero source fee in C1's
field-dependent attempt. It gives neither the requested complete upper
budget nor an exclusion of every possible compact connection. The
remaining fixed-volume and cutoff terms still require their actual
source estimate. General N/X/CB/SC remain OPEN.
