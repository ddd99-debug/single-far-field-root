# 006. Actual compact-wall residual sources: complete double-factorial normal bound

Author derivation under ROOT_SOURCE_FACTORIAL_INPUT_001. This is the selected actual-source sharpening. No common-zero or indicator hypothesis is used.

## Read and hypothesis binding

Read in full: prompt_lineage/ROOT_SOURCE_FACTORIAL_INPUT_001.md and route_A/M_SOURCE_DOMAIN_004.md, both under results/c018_topology/T033. They are unproved author/root proposals. The latter is used for an algebraic reduction checked independently in 007.

Let D_1,D_2 be actual bounded smooth lawful materials, with their original coefficient-one plane responses U_j=p+s_j in their own complete exterior domains and q_j=partial_nu U_j on their own entire walls Gamma_j. Let

    s_j(r omega)=e^(ikr) F_j(omega)/(4pi r)+O(r^(-2)),
    g=conjugate(F_1-F_2).

No field is evaluated in the other material. Choose L>0 with Gamma_1 union Gamma_2 contained in B_L(0), and put K=kL and M=sum_j integral_Gamma_j |q_j| dS. These constants are finite for the actual fixed geometry. The receiving background is the actual lawful sphere D=B_R(0), z=kR>0, under the unchanged original p=exp(ik x_3).

## Exact physical source coefficients, with conjugations

The outgoing fundamental solution is Phi(x,y)=e^(ik|x-y|)/(4pi|x-y|). Green representation and the zero-wall condition give

    s_j(x)=-integral_Gamma_j Phi(x,y)q_j(y)dS_y,
    F_j(theta)=-integral_Gamma_j q_j(y)e^(-ik theta.y)dS_y.       (1)

The incident contribution cancels by the interior Green identity for the known entire plane p, not by continuing an unknown physical exterior field into material. Formula (1) uses only each own-wall normal.

Use complex orthonormal spherical harmonics with the harmless phase choice Y_l,-m=conjugate(Y_lm). The exact plane expansion is

    e^(ik theta.y)=4pi sum_lm i^l j_l(k|y|)
                         Y_lm(theta) conjugate(Y_lm(yhat)).

Thus, with sigma_1=1 and sigma_2=-1,

    g_lm=-4pi i^l sum_j sigma_j integral_Gamma_j
       conjugate(q_j(y)) j_l(k|y|) conjugate(Y_lm(yhat)) dS_y.  (2)

At y=0 the combined expression is defined by its regular homogeneous limit. All degrees and orders are present. The plane identity follows by spherical harmonic projection; in the zonal case Rodrigues' formula and integration by parts give the spherical Bessel coefficient, and rotation/addition gives all m.

The regular Bessel series gives, for 0<=s<=K,

    |j_l(s)| <= s^l/(2l+1)!!
       exp[s^2/(2(2l+3))]
       <= exp(K^2/6) K^l/(2l+1)!!.                         (3)

Indeed its n-th series term relative to the leading one is

    (-1)^n s^(2n)/[2^n n! product_{r=1}^n(2l+2r+1)].

The addition identity sum_m |Y_lm(yhat)|^2=(2l+1)/(4pi), followed by the vector triangle inequality in (2), yields the complete degree-wise estimate

    (sum_{m=-l}^l |g_lm|^2)^(1/2)
       <= 4pi M exp(K^2/6) sqrt((2l+1)/(4pi))
                             K^l/(2l+1)!!.                (4)

This is stronger than a separate bound with an unaccounted sum over m. It is an actual wall-source estimate, not an arbitrary analytic density assumption.

## The complete receiving sphere normal

For H_g(x)=integral_S2 g(theta)e^(-ik theta.x)dtheta, its actual zero-wall exterior response on B_R has

    a_lm=4pi(-i)^l Q_l g_lm,
    Q_l=-ik/[z^2 h_l^(1)(z)].                              (5)

The fixed-z finite Hankel calculation in 002 proves

    |Q_l|<=C_z z^(l-1)/(2l-1)!!

for every l, with (-1)!!=1 and finitely many low degrees absorbed into C_z. Combining (4) and (5) gives

    (sum_m |a_lm|^2)^(1/2)
       <= C sqrt(2l+1) (zK)^l
                    /[(2l-1)!!(2l+1)!!]
       <= C (l+1)^(1/2) (zK/4)^l/(l!)^2.                 (6)

All constants may depend on the two actual fixed walls, k and R. The last step is the elementary central-binomial factorial bound. No uniform geometry estimate is asserted.

## Exact fixed-m conversion on the complex t-plane

Set t=cos(theta) on the receiving sphere. For m in Z put mu=|m| and choose

    Y_lm(t,phi)=kappa_lmu (1-t^2)^(mu/2)
                     P_l^(mu)(t)e^(im phi),
    kappa_lmu=sqrt[(2l+1)/(4pi) * (l-mu)!/(l+mu)!].

Here P_l^(mu) denotes the mu-th ordinary derivative, not an associated polynomial with an unrecorded phase. This convention is orthonormal and has Y_l,-m=conjugate(Y_lm).

Define the entire coefficient

    A_m(t)=sum_{l>=mu} kappa_lmu a_lm P_l^(mu)(t).          (7)

On the physical open strip -1<t<1, the full normal has the exact Fourier expansion

    a(t,phi)=sum_{m in Z}(1-t^2)^(|m|/2) A_m(t)e^(im phi). (8)

The factor removed in (7) is purely the standard azimuthal factor. No complex square-root branch is used in defining A_m. It is not a continuation of a physical field through material.

For fixed m, Cauchy's derivative formula on a unit circle around t and the Legendre bound give

    |P_l^(mu)(t)| <= mu! [C(1+|t|)]^l.

Use this, kappa_lmu<=C sqrt(l+1), and (6) to sum (7):

    max_{|t|<=r}|A_m(t)|
       <= C_m (1+r)^C exp[C_m sqrt(1+r)].                 (9)

For instance sum x^l/(l!)^2<=exp(2sqrt(x)), since (2l)!/(l!)^2<=4^l; polynomial l factors are absorbed by differentiating the series or increasing a polynomial prefactor. Therefore EVERY fixed-m coefficient A_m is entire of order at most 1/2, with finite type at that order. This is valid for each m; no fixed finite azimuthal cutoff replaces the field.

## All azimuths in the real wall equation

The original q is zonal. For an entire function f set f^*(t)=conjugate(f(conjugate(t))). Taking Fourier coefficients of the undivided whole-wall identity gives, on -1<t<1 and hence everywhere by entire continuation,

    q A_m+q^* A_-m^*=0, for every m.                      (10)

The removed real azimuthal factor is nonzero on the open strip, which is sufficient for analytic uniqueness. Normal zeros of q are never divided out.

For m>0 set

    B_m=(A_m+A_-m)/2,
    C_m=(A_m-A_-m)/(2i).

Combining the m and -m equations gives TWO scalar entire equations

    q B_m+q^* B_m^*=0,
    q C_m+q^* C_m^*=0.                                  (11)

Both functions have order at most 1/2 by (9); m=0 already has the scalar form. If the full normal is nonzero, at least one of these scalar functions is nonzero. This is an exact treatment of the full azimuthal family, not a reduction by rotational averaging.

## Precise meromorphic complete-range consequence

If (10) has a nonzero A_m, then A_-m is also nonzero and

    q/q^* = -A_-m^*/A_m                                 (12)

as meromorphic functions, with every common zero retained. By the circle-mean/Jensen estimate, the Nevanlinna characteristic of the right side is O(sqrt(r)+log r). Thus an actual nonzero residual annihilator forces q/q^* to have meromorphic order at most 1/2 and the displayed characteristic bound. No inference from the exponential type of q alone is made. Common factors could reduce quotient order.

## Scope and first unpaid arrow

Equations (4), (6), (9), (10) and (12) are the complete source/growth result. They establish the proposed two-factorial bound, including every conjugation and all fixed azimuths. The order of q/q^* has not yet been bounded below; no common-factor exclusion or indicator shape is inferred from a leading coefficient ratio. File 007 gives the exact conditional elimination available from these estimates.

No two-obstacle equality, stationary condition, actual correction, or global CB/SC result has been established. Geometry and fields in (1) remain their actual finite lawful objects.

## Reproducibility

Reproduce from the own-wall Green formula, full plane harmonic expansion, Bessel series (3), the exact multiplier (5), and ordinary polynomial/Cauchy estimates. No numerical approximation, radius scan, search or fresh verification was performed.
