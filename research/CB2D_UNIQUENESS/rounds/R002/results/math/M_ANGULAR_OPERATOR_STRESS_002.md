# M / R002 / exact angular-operator stress test

Status: AUTHOR_DRAFT, AUDIT_FINDING_ONLY scope, not a physical counterexample and not N2 or X2 exclusion. No independent final audit yet.

## The tested implication

Does an analytic smoothing comparison operator with a finite-dimensional distributional kernel, even with positive comparison generator, unitary scattering normalization, reciprocity, nonzero common fixed-source column, and strict translation–rotation Gram matrix, necessarily have a smooth angular nullspace?

The answer is no for this precisely specified abstract class. The construction below keeps the original angular source exactly delta_d. It does not claim realization by smooth sound-soft obstacles. Such realization would be an additional and decisive physical hypothesis.

## Statement

For every fixed incident angle alpha and every k>0, there exist two distinct bounded unitary operators S_1,S_2 on L²(S¹,dtheta), each I plus an integral operator with an entire periodic angular kernel, such that, with beta=1/(4pi) and F_j=(S_j-I)/(i beta):

1. The reciprocity identity F_j(theta,phi)=F_j(phi+pi,theta+pi) holds.
2. F_j-F_j*=i beta F_j*F_j, including the optical identity Im F_j(alpha,alpha)=||F_j(.,alpha)||²/(8pi).
3. (S_2-S_1)delta_alpha=0 and F_1(.,alpha)=F_2(.,alpha) is nonzero.
4. ker_{D'}(S_2-S_1) has complex dimension four and contains delta_alpha, which is not L².
5. S_1* S_2=exp(i epsilon K) with K nonnegative self-adjoint, infinite rank, and analytic smoothing.
6. For the common column F and every real center o, the two functions
   A_o(theta)=ik(1-cos(theta-alpha))exp(ik o·theta_vec)F(theta),
   H_o(theta)=partial_theta[exp(ik o·theta_vec)F(theta)]
   are linearly independent. Thus the full two-channel radiation Gram determinant is strictly positive.

All assertions concern an abstract angular operator pair. There are no material domains, wall densities, hidden fluids or exterior fields in this construction.

## Construction

Set h(theta)=sin²(theta-alpha), f(theta)=2+cos(2(theta-alpha))>0. Both are real trigonometric polynomials of period pi. Define the real differential operator

    B u=h(f u'-f' u).

Let T be the positive Fourier multiplier T e_n=exp(-n²)e_n, where e_n=exp(in theta)/sqrt(2pi), n in Z. It is injective on periodic distributions and maps them into entire periodic functions. Put

    K=B* T B.

This expression, initially on smooth functions, extends to an analytic smoothing, bounded self-adjoint nonnegative operator on L², and continuously from D' to C∞. Positivity follows from (u,Ku)=(Bu,TBu) for smooth u and continuity. Its kernel is proved below.

Let P_f be the orthogonal projection onto span{f}. Since Bf=0, Kf=0; hence K commutes with P_f and K P_f=P_f K=0. Fix 0<eta<pi and choose epsilon>0 with epsilon||K||<2pi. Set

    S_1=I+(exp(i eta)-1)P_f,
    S_2=S_1 exp(i epsilon K).

## Exact distributional kernel

For a smooth v,

    B* v=-(h f v)'-h f' v
         =-f^(-1)(h f² v)'.

Thus B*v=0 implies h f² v is constant. It vanishes at theta=alpha, so the constant is zero and v=0 by continuity. Therefore B* is injective on C∞.

If Ku=0 for u in D', then B*(TBu)=0. The smoothness of TBu and this injectivity give TBu=0; injectivity of T on D' gives Bu=0. Conversely Bu=0 implies Ku=0.

Write u=f w, legitimate because f never vanishes on the real circle. Then

    Bu=h f² w'.

Hence h w'=0. Since h has exactly two zeros, alpha and alpha+pi, each of order two, a distribution annihilated by h is a linear combination of deltas and their first derivatives at these two points. The mean of w' is zero, so integration gives precisely

    w=c_0+c_1 chi_(alpha,alpha+pi)+b_0 delta_alpha+b_1 delta_(alpha+pi).

Consequently

    ker_{D'} K
      =span{f, f chi_(alpha,alpha+pi), delta_alpha, delta_(alpha+pi)}.

These four distributions are independent. In particular K is not zero and has infinite rank. Its L² kernel has dimension two, while its distributional kernel also contains two Dirac masses.

For E=exp(i epsilon K)-I, write E=Q(K)K with
Q(t)=(exp(i epsilon t)-1)/t, Q(0)=i epsilon.
Q is nonzero on [0,||K||] by the choice of epsilon, so Q(K) is boundedly invertible on L². If Eu=0 with u in D', then Ku is smooth and Q(K)Ku=0 implies Ku=0. Conversely Ku=0 implies Eu=0 by the convergent smoothing expansion. Since S_1 is invertible on D', ker(S_2-S_1)=ker E=ker K.

## Analyticity, reality and reciprocity

B has trigonometric-polynomial coefficients. Its Fourier matrix has finite bandwidth and polynomial growth. The Gaussian multiplier T therefore makes K's matrix entries decay faster than every factorial in both indices, with a fixed-width band for K itself. The kernel extends holomorphically to every finite complex strip in both angular variables.

For powers K^r, r>=2, the matrix bound
|(K^r)_{mn}| <= ||row_m(K)|| ||K||^(r-2) ||column_n(K)||
shows that the exponential series has the same entire periodic kernel property. P_f is a trigonometric-polynomial kernel. Hence both S_j-I have entire periodic kernels.

K is real and symmetric under transposition, and it commutes with angular shift by pi. P_f has the same properties. The two commuting factors defining S_2 are symmetric under transposition. Their kernels are thus symmetric and invariant under simultaneous shifts (theta,phi)->(theta+pi,phi+pi). These two properties give the stated reciprocity identity.

## Unitarity, full source column, and optical constant

Both S_j are unitary, because K is self-adjoint and S_1 is the phase exp(i eta) on span{f} and identity on its orthogonal complement. Also S_1*S_2=exp(i epsilon K).

Since K delta_alpha=0,

    F_2(.,alpha)=F_1(.,alpha)
      = C f(alpha) f(.) / ||f||²,
    C=(exp(i eta)-1)/(i beta) !=0.

This is the response to the full unit source delta_alpha, not a freely rescaled source. Unitarity of S=I+i beta F gives

    0=i beta(F-F*)+beta² F*F,
    F-F*=i beta F*F.

The continuous-kernel diagonal gives 2 Im F(alpha,alpha)=beta integral|F(theta,alpha)|² dtheta. Since beta=1/(4pi), the coefficient is exactly 1/(8pi), as in the CB2D convention. No physical realization is inferred from this algebraic match.

## Strict Gram calculation

The common column is a nonzero constant times the positive nonconstant f. Suppose H_o=zeta A_o. Dividing by the nowhere-zero exp(ik o·theta_vec)F gives

    f'/f + ik o·theta_vec' = ik zeta(1-cos(theta-alpha)).

Integrate over the full circle. The left side integrates to zero; the right side equals 2pi i k zeta. Therefore zeta=0. Then the real part of the displayed identity gives f'=0, a contradiction. Also A_o is not zero. This proves linear independence and strict positivity of the Gram determinant for every real o.

## Dependencies and scope boundary

The proof is direct Fourier and distribution algebra. It uses no imported obstacle uniqueness result. The standard facts used have been expanded in the argument: nonzero Fourier multipliers are injective on distributions; distributions supported at a point have finite derivative order; a zero of order two annihilates only delta and delta'; spectral functional calculus for a bounded self-adjoint operator makes Q(K) invertible when Q has no spectral zeros. These facts do not introduce any physical assumptions.

Native theorem search was performed and its actual response saved in runtime/M_angular_regularity_search_002.json. Returned scattering-matrix/DtN results concern other systems and almost-everywhere spectral representations; no returned theorem is imported.

The construction rules out a shortcut from the listed abstract operator properties to angular regularity. It does NOT rule out a stronger theorem using the exact obstacle boundary-to-angular map, the complete annular Cauchy geometry, or an additional physical support theorem. That stronger physical step remains an active N2 research obligation.

## Reproducibility

Compute B(fw), B*v, the four-dimensional distributional kernel, and the spectral factor Q. Check symmetry and antipodal shift directly. Check the optical identity with beta=1/(4pi), and integrate the Gram equality after division by the nonzero f. No numerical truncation is used.

