# 007. Complete growth premises, all-m elimination, and exact source converse

Author check of the proposed M_SOURCE_DOMAIN_004 algebra, not an independent review. The complete estimates in 006 are the carrying source input. No final opposite-point sign assertion is made.

## Exact order of q

The complete Legendre coefficients are (2l+1)i^l Q_l. The fixed-radius multiplier bound and the Legendre polynomial bound yield

    |q(t)| <= C(1+|t|)^2
       exp[(z/2)(|t|+sqrt(1+|t|^2))].

Thus q has order at most one and exponential type at most z. The positive imaginary-ray calculation in 003/005 gives

    |q^*(i tau)| >= c(1+tau)e^(z tau)

for large tau. Therefore order(q)=1 and its exponential type is exactly z. This uses an actual all-degree lower bound on one ray; it does NOT identify the complete indicator or the quotient indicator. Exponentially small coefficient corrections are not discarded in making any other directional claim.

## Three-factorial error and its order

Put q_-(t)=q(-t) and e=q^*-q_-. On the positive real radius z,

    Im Q_l=-k j_l(z)/(z^2 |h_l(z)|^2),
    e(t)=sum_l (2l+1)(-i)^l
                       [2ik j_l(z)/(z^2|h_l(z)|^2)]P_l(t).   (1)

The fixed-z bounds for j_l and 1/h_l imply that the absolute value of the Legendre coefficient in (1) is at most

    C (2l+1) z^(3l)
           /[(2l+1)!!((2l-1)!!)^2]
       = C z^(3l)/((2l-1)!!)^3
       <= C(l+1)^(3/2)(z^3/8)^l/(l!)^3.                    (2)

Summing against the Legendre bound gives

    log^+ max_{|t|<=r}|e(t)| <= C r^(1/3)+O(log(2+r)).     (3)

Here sum x^l/(l!)^3<=exp(3x^(1/3)) follows from the multinomial bound (3l)!/(l!)^3<=3^(3l); polynomial factors do not change the order. Hence order(e)<=1/3. Also e is not identically zero: for every fixed z, j_l(z)>0 for all sufficiently large l, by its convergent leading-term series, so the coefficients in (1) do not all vanish. Star and reflection give the useful exact identity

    e^*=-e_- .                                           (4)

## Algebra and quotient-order argument, without division at common zeros

Let b be any nonzero entire function of order at most 1/2 satisfying

    q b+q^* b^*=0.                                       (5)

The scalar b can be A_0, B_m or C_m from 006. Reflect (5) in t and substitute q^*=q_-+e. Eliminating q_- gives precisely

    q [b b_- - b^* b_-^*]
       =-e b^* b_-+e_- b^* b_-^*.                        (6)

Thus M's displayed elimination has the correct signs. The right side has order at most 1/2. If the bracket were nonzero, q would be an entire quotient of two functions of order at most 1/2. Circle-mean/Jensen and the Poisson bound, after removing any finite origin-zero powers, would give q order at most 1/2, contrary to the exact order proved above. This argument retains all possible common zeros and uses no false pointwise product-growth rule.

Therefore

    b b_- = b^* b_-^*.                                  (7)

A particularly short final elimination avoids dividing by e, e_- or any b value. Multiply (5) by its reflected equation to obtain

    q q_- b b_- = q^* q_-^* b^* b_-^*.

Use (7). Since b b_- is not identically zero, the integral-domain property for entire functions gives

    q(t)q(-t)=q^*(t)q^*(-t).                             (8)

This product is therefore real for every real t. The implication works even without a separate e!=0 premise; that premise has nevertheless been established directly above.

With 006, ANY nonzero actual compact-wall residual source obeying the whole-wall real product condition on the sphere forces (8), including every nonzonal azimuth. Equivalently, if (8) fails as an entire identity for the actual radius, that actual-residual kernel is zero. The truth or failure of (8) for every z remains a separate actual sphere calculation owned by M.

## Exact converse for a genuine smooth compact-wall source

If (8) holds at an actual radius, expansion of e=q^*-q_- gives

    q e+q^* e_- =0.                                     (9)

By (4), the nonzero entire normal

    a=i e

satisfies q a+q^* a^*=0. This is not an arbitrary trace: it has an explicit genuine smooth Herglotz source.

The complete far field of the same sphere under the original plane is

    F_D(t)=(4pi i/k) sum_l (2l+1) [j_l(z)/h_l(z)]P_l(t).  (10)

To check normalization, insert h_l(kr)~(-i)^(l+1)e^(ikr)/(kr) into the complete scattered radial series. Define c_rad=k/(16pi^2) and

    g_0=2c_rad conjugate(F_D).

Its moment-normalized coefficients are exactly

    G_l(g_0)=-2i j_l(z)/conjugate(h_l(z)).                (11)

They have two-factorial decay and hence define a smooth, in fact analytic, L2 source. Applying the COMPLETE normal multiplier gives

    (2l+1)(-i)^l Q_l G_l(g_0)
       =-2k(2l+1)(-i)^l j_l(z)/(z^2|h_l(z)|^2),

which is exactly the coefficient of i e in (1). Thus

    N_D[2c_rad conjugate(F_D)]=i e                       (12)

with all angular degrees, the whole zero wall and an outgoing scattered part retained. It is nonzero by the e argument above.

Accordingly (8), if ever established for an actual radius, would yield a genuine nonzero smooth-source countertest for the one-obstacle source-domain question, without a common-divisor assumption or an inverse-source guess. Conversely the low-order argument proves that any order-at-most-1/2 annihilator would force precisely (8).

## Scope of the converse

g_0 is the far field of ONE actual lawful sphere times a fixed real constant, not an established difference of two distinct lawful obstacles. An empty second object is not substituted into the CB target. No claim is made that (8) holds at any radius; hence this file does not produce an actual counterexample. Its value is to identify the exact nontrivial exceptional condition and an explicit complete source if that condition occurs.

No hard-sphere cross-section monotonicity, indicator shape, or common-zero finiteness is assumed. All claims remain author derivations, with no fresh verification, independent acceptance, or terminal promotion.

## First open arrow

Decide whether the ACTUAL sphere opposite-point product in (8) can be identically real for some z>0, using its full response. If it is never real, 006–007 exclude every actual compact-wall residual annihilator on a sphere. If it is real at some radius, (10)–(12) give the exact smooth-source countertest there, but an actual two-obstacle residual realization is still a separate condition.
