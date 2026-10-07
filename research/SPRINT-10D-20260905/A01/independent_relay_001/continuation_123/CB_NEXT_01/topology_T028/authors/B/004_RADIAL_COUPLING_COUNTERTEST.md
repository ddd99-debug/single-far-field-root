# B004: the same physical coupling also defeats radial termwise positivity

AUTHOR_RESEARCH. This continues B003; it does not create a new source, shape or frequency scan. All K below are symbolic parameters of the SAME exact sphere response. The current trial is K=7.

## Claim tested

Could the radial factors in(B4) restore a simple positive-sum argument despite the sign conflict in the actual source matrix? The next attempted estimate would require the integrated radial pairing to be nonnegative, at least for the lowest adjacent pair whose source coefficient D_01 is strictly positive.

## Exact full-source pair calculation

Let delta=K-s, with0<s<K. The exact standing radial functions belonging to the actual response are

    w_0=sin(delta)/(s K),
    w_1=[(1+s K)sin(delta)-delta cos(delta)]/(s^2 K^2).

They have the same prescribed zero at K and derivative -1/K^2. No coefficient, density or incidence is varied. Put g_l=s w_l. Direct differentiation gives

    g_0 g_1'-g_1 g_0'
      =[K sin(delta)cos(delta)-sin(delta)^2-s delta]/(s^2 K^3).

Because (s^2(w_0 w_1'-w_1 w_0'))'=2 w_0 w_1 and the Wronskian vanishes at K,

    int_s^K w_0(v)w_1(v)dv
      =[s delta+sin(delta)^2-K sin(delta)cos(delta)]/(2s^2 K^3).   (B6)

Near K the integral is positive, with leading (K-s)^3/(3K^4). On the other hand, whenever

    sin(K)^2-K sin(K)cos(K)<0,                              (B7)

it is negative for every sufficiently small positive s. Thus even the integrated radial pairing can change sign.

Condition(B7) holds at the ACTUAL K=7 without numerical sampling. Put eta=7-2pi. The elementary bounds3<pi<22/7 give0<eta<1. Then sin eta>0, cos eta>1/2 and sin eta<1, so tan eta<2<7. Hence sin7(sin7-7cos7)<0. These inequalities are only an exact check of the symbolic criterion(B7), not an interval sweep or a far-field numerical calculation.

Consequently the positive actual source coefficient D_01 multiplies an integrated radial factor that changes sign on0<s<7. The (0,1) contribution to Psi therefore changes sign. This does NOT say the complete Psi changes sign: every remaining physical mode/pair stays in(B4) and could dominate or cancel this contribution. It does disprove the second proposed positive-term estimate on the actual source, after the first had already failed by D_03<0.

## What remains after both actual tests

The exact source phases do not make the coupling matrix entrywise positive, and the actual radial factors do not make its simplest positive entry sign-preserving after integration. Cauchy-Schwarz supplies upper magnitude bounds only. A useful sign estimate now requires a genuinely coherent estimate of the COMPLETE double sum; no finite pair, sign of radiation flux or shell multiplicity supplies it.

I have not found an identity reorganizing that complete sum into signed squares, nor a bound on its competing all-order contributions that works uniformly along the required ray. The first unpaid arrow for this attempted current mechanism is the strict-sign control of the complete actual integral(B3) on0<s<K. No ray sign, enclosing-wall exclusion, matching state or quantified near-root is asserted.

## Reproducibility and scope

All algebra is elementary differentiation of the two exact spherical formulas and the radial ODE. It is printed in full above; no algebra program or numerical service was needed. It is a countertest of an estimate, not an arbitrary-density model. It applies symbolically on the open parameter set(B7), in particular K7. It is not a proof that the original CB target is false, or that a sphere return is possible.

This bounded route is now at a concrete mechanism boundary. Repeating the K40 finite equatorial certificate at7, or extending old phase-lift exclusions, would not repair the missing coupled estimate and is not proposed as a new stage result.
