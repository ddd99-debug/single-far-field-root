# N05 exact original-source comparison

Version 02, AUTHOR_UNVERIFIED. Full proofs: PROOF §§2--9.
No source below replaces the canonical w=R_-^out(a Q_a p).

## The whole row, with both potentials computed from the same source

Let N=(-Delta)^(-1), P_T=curl N curl and P_L=-grad N div.
For the actual complete current C0,

    A_w=N curl C0,
    V_w=N(t_a bar r delta_Gamma+)-N(f_a bar U 1_Omega).

The outer delta is essential, even though its integral and the
integral of the volume term are each zero by full resonance
orthogonality. Zero total mass is not a zero distribution.

At every positive epsilon the two exact source loads are

    h_e^T=2grad bar U.P_T beta_e,
    h_e^L=2grad bar U.P_L beta_e+bar U div beta_e.

The full pairings, including the original outer trace in V_w, are

    int A_w.omega_e=int f_a R_-^out h_e^T,
    -int V_w div beta_e=int f_a R_-^out h_e^L.

Their sum is evaluated pointwise:

    h_e^T+h_e^L
      =epsilon² J.grad S/[U(S+epsilon²)²]
          -2i a bar vartheta S/(S+epsilon²).

The first term tends to zero when tested against EACH fixed H¹
function. Its absolute pairing is controlled by

    2 (int a|z|²)^(1/2)
      (int epsilon^4 rho³|grad rho|²/(rho²+epsilon²)^4)^(1/2),

and the second factor is bounded by the total accepted amplitude
regularization mass. Splitting rho<eta and rho>=eta proves convergence
without assuming an unproved global vector-vorticity measure.

Therefore the entire row is

    lim [int A_w.omega_e-int V_w div beta_e]
      =-2i (Q_a p,Q_a R_-^in(a vartheta))_a.             (S1)

This identifies the dependent row: the Hodge equality is the same
forced Green pairing after exact full-space projection. There is no
additional equation setting its value to zero. In particular the
positive original-current work int mu is a different pairing.

## The actual critical line enters both sides of the local comparison

On the precise simple-divisor, |gamma|>0 patch, the vorticity limit is

    (-nu_+ cross grad_Gamma arg b_0)dS
       +pi sign(gamma) tau_c dH¹|Z_c.

For a cutoff chi, let W_chi denote its full pairing with A_w. The
ENTIRE longitudinal limit is

    lim int chi V_w div beta_e
      =W_chi+int A_w.(grad chi cross alpha)
           -int V_w grad chi.alpha
           -int w bar vartheta (J/rho).grad chi
           +2i int chi a w bar vartheta.               (S2)

Thus deleting the line or deleting V_w would change the actual
source identity. S2 includes the smooth regular-wall term as well
as the half-line coefficient. Smooth cutoffs remain inside the
formula; no shrinking-cutoff estimate is presumed.

The line itself is not an unspecified trace. With
lambda=pi sign(gamma)chi|Z_c, put

    B_lambda=curl N(lambda tau_c dH¹),
    h_lambda=2grad bar U.B_lambda,
    z_lambda=R_-^out h_lambda.

The original grad U vanishes along Z_c, so h_lambda is bounded even
though B_lambda has a 1/distance singularity. Exact source reciprocity gives

    line contribution=(Q_a p,Q_a conjugate(z_lambda))_a,
    |line contribution|<=C delta_a ||lambda||_infinity. (S3)

This is a full-source quantitative estimate on that fixed original
patch. It has no sign and does not set the line contribution to zero.

## Concrete remaining comparison actually executed

After S1--S3, the next specific attempted elimination was the
subspace claim R_-^in(a vartheta) in T_a+E. It is false under the
hypothetical original-pair assumptions, by a direct own-fluid proof.

The original q has nonconstant phase on every noncritical open patch.
Choose a smaller inner collar with phase coordinates (theta,y_2,n),
U=nQ, a>0, and a vartheta=nQ|grad theta|² nonzero. The incoming
response z_phi has zero inner trace and is smooth on this collar.
If it were e+H(vartheta), local averaging makes H smooth on the
phase interval. Its wall trace is zero, so H=0 on the whole interval.
Then z_phi=e on an open collar and Lz_phi=0 there, contradicting
Lz_phi=-a vartheta!=0. Consequently

    ||Q_a R_-^in(a vartheta)||_a>0.                    (S4)

This is a source-specific nonpreservation result, not a new physical
counterpair. It proves that the dual response in S1 cannot be dropped
by the canonical orthogonality to T_a+E. It does not prove that its
cross correlation with the particular vector Q_a p is nonzero.

## Exact first remaining arrow

An independent estimate would have to control the actual correlation

    (Q_a p,Q_a R_-^in(a vartheta))_a

and, if one isolates a critical line, its separate correlation in S3,
with all regular-wall, cutoff, longitudinal, and other critical terms
retained. No forced sign, vanishing, reverse trace bound, canonical
nonradiation, or opposite inner-plane return has been established.
General N/X/CB/SC remain OPEN.
