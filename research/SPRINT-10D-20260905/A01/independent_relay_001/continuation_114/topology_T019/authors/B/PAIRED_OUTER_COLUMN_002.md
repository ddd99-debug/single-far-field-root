# B002 — Signed estimate for the actual outer column, and its norm boundary

Author derivation. No service or independent audit has been performed.

## Statement and hypotheses

Fix exactly the shared nonspherical anchor, its actual full plane response and a real ell. Set

    b=b0+ell bP, f=partial_mu fP, L_B=sqrt(J_1),
    B_ell h=b h-ell f D_B h.

The operator is the outer column of the uneliminated physical derivative. Let x=h/L_B. On the complete periodic meridian let H cos(n theta)=sin(n theta), H sin(n theta)=-cos(n theta), H1=0. This is the full Fourier Hilbert transform, restricted to the real even inputs when appropriate. Define

    Bc=L_B b, Cc=ell sin(theta) f,
    R_Q(n)=2Q^(2|n|)/(1-Q^(2|n|)) for n!=0, R_Q(0)=0.

Then the EXACT column is

    B_ell(L_B x)=Bc x-Cc Hx-Cc H R_Q x.                 (B2.1)

All modes remain. The two meridian means have not been set to zero in the full problem. Below Q_N only selects a test subspace for a column estimate; its complementary finite coordinates must remain in the full solve.

Use the explicitly auxiliary norm L2(dtheta/(2pi)), not the physical area norm and not A_H^(1/4). Write

    m=Re(conjugate(Bc)Cc), n=|Cc|^2,
    mu_B=inf_theta (|Bc|^2+|Cc|^2),
    T_N(g)=sum_(|j|>N) |g_hat(j)|,
    r_N=2Q^(2(N+1))/(1-Q^(2(N+1))).

For every real x with Fourier support |j|>N, if

    d_N=mu_B-2T_N(n)-2T_N(m) >= 0,

then

    ||B_ell(L_B x)||_2
      >= [sqrt(d_N)-||Cc||_infty r_N] ||x||_2.         (B2.2)

A positive right coefficient is a sufficient lower estimate for this actual outer column only. It does not control its angle against the actual inner column or the source columns.

## Proof

C_D(n)=1+R_Q(n) for n!=0. H kills the constant, proving (B2.1) with the exact coth multiplier. No normal reciprocal is used except the positive geometry L_B, already part of the legal meridian chart.

Put T x=Bc x-Cc Hx. For real x the mixed coefficient is m, so

    ||Tx||_2^2
     =<x,M_(|Bc|^2)x>+<Hx,M_n Hx>-2<x,M_m Hx>.

H*=-H and H^2=-(I-P_0). For mean-zero x this gives exactly

    ||Tx||_2^2
     =<x,M_(|Bc|^2+|Cc|^2)x>
       +<x,([M_n,H]H-[M_m,H])x>.                     (B2.3)

The formula uses real quadratic forms; the complex physical field is split into two real output channels. In particular its leading sum is |Bc|^2+|Cc|^2. Replacing that by one complex scalar |Bc+i Cc|^2 would incorrectly complexify a real input and discard one real channel.

For a scalar multiplier g, the Fourier matrix of [M_g,H] from input k to output j is -i(sgn(k)-sgn(j)) g_hat(j-k). If |k|>N and this factor is nonzero, |j-k|>N. The factor has modulus at most two. The complete row and column sums are therefore at most 2T_N(g), including all low outputs and the zero output. Schur's inequality yields

    ||[M_g,H]Q_N||_(2->2)<=2T_N(g).

Apply this with g=n,m in (B2.3); H preserves the tail and has norm one there. This proves ||Tx||_2>=sqrt(d_N)||x||_2. Finally ||R_Q Q_N||=r_N, and the triangle inequality proves (B2.2).

If an ACTUALLY PAID strip |Im theta|<=s is available for g, with supremum M_g, Cauchy's Fourier estimate supplies the explicit full tail

    T_N(g)<=2M_g exp(-s(N+1))/(1-exp(-s)).

For the analytic extensions of m,n one uses coefficient reflection: n=Cc^# Cc and m=(Bc^# Cc+Bc Cc^#)/2. No pointwise complex conjugation on a complex contour is used. The strip, multiplier bounds and their cost must lie inside the existing Hg/Hc/eta reserve.

## Actual-field content and first unsupported step

Bc and Cc are the SAME full response coefficients. Their dependence on ell is fixed and no independent forcing is chosen. At ell=1, this lane has no proven value for mu_B or the required actual Fourier tails. At the poles Cc=0; hence even this column estimate needs the actual pole values of b0+bP or some different bound. A nonzero integral of Im b does not bound those values.

More fundamentally, (B2.2) is not a bound for the required analytic two-wall system. The missing transfer is NOT an innocuous norm equivalence: L2 and A_H^(1/4) are not equivalent, and exponential weight conjugation changes the order-zero coefficient symbol. Nor may the positive norm of one column be used as a lower bound on the combined two-column operator. B003 records the full conditional paired symbol; its determinant and finite core remain unpaid.

Thus B2.2 is an exact signed actual-column estimate with an explicit all-input commutator remainder. Its favorable instantiation at ell=1, and any full J_1 consequence, are UNKNOWN. It is not a new carrying theorem, new protected state, or original-plane result.

## Scope and reproduction

Derive (B2.1) directly from C113 packet002 equations (57)–(61); verify the adjoint and Fourier matrix identities on trigonometric polynomials, then pass by density using the displayed absolute sums. These estimates use dtheta only. The actual surface area r^2 M_r sqrt(J_r)dOmega, both source problems and the physical weighted constant are unchanged in the original problem. No Green orthogonality or scalar seed-flux claim is used.
