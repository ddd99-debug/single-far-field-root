# Curved incident path with actual second-order far-field agreement

Dependency tag: UNCONDITIONAL_FROM_THE_SPECIFIED_CANONICAL_AUXILIARY_BASE_AND_COMPLETE_CARRYING_PROOFS.
Author-level complete construction. No native status is a premise.

At k=1 let a<b be the first two positive zeros of j_1, let
Psi(theta)=theta_x+i theta_y, U_0(x)=j_1(|x|)Psi(x/|x|), and
p(x)=exp(ix_z). Use the exact canonical first-order field W_p=p+V_p
and real analytic real velocities f_a,f_b from the complete
COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md, with

    W_p(Rtheta)=-kappa_R Psi f_R, kappa_R=j_1'(R), R=a,b.

There exist real analytic real functions g_a,g_b and an entire
Helmholtz function v_2, extending holomorphically to C^3, such that
for the actual smooth radial obstacles

    D_R(epsilon)={rtheta:0<=r<R+epsilon f_R+epsilon^2 g_R}

and common incident field

    v_epsilon=(1-epsilon)U_0+epsilon p+epsilon^2 v_2,

their full complex scattered far fields satisfy

    ||u_a^infinity(epsilon)-u_b^infinity(epsilon)||_(C^m(S^2))
                                                   =O(epsilon^3)

for every fixed nonnegative integer m as real epsilon tends to zero.
Scattered fields are outgoing at wavenumber one and the total fields
vanish on the entire smooth obstacle boundaries. For sufficiently
small epsilon the obstacles are bounded strictly nested deformed
balls with one-sided smooth boundaries and connected exteriors.

One exact construction is as follows. Set Q_R=f_R partial_r W_p(R),
tau=y_1(b)/y_1(a), and write

    P_1(Q_b-tau Q_a)=delta_+ Psi+delta_- bar(Psi).

The actual shell flux implies delta_+ is real. Put

    h_b=0,
    h_a=delta_+/(tau kappa_a)
        +5[delta_- bar(Psi)^2+bar(delta_-)Psi^2]/(4tau kappa_a),
    F_R=-Q_R-kappa_R Psi h_R,
    g_R=h_R+f_R+f_R^2/R.

For l!=1, in orthonormal spherical-harmonic coordinates define

    Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a),
    A_lm=[F_(a,lm)y_l(b)-F_(b,lm)y_l(a)]/Delta_l,
    B_lm=[j_l(a)F_(b,lm)-j_l(b)F_(a,lm)]/Delta_l.

All these determinants are nonzero. At l=1 choose A_1m=0 and
B_1m=F_(a,1m)/y_1(a). The displayed real h corrects all l=1
compatibility equations, including the poles. Then

    v_2=sum_(l,m)(A_lm+i B_lm)j_l(r)Y_lm(theta),
    Z^s=sum_(l,m)(-i B_lm)h_l(r)Y_lm(theta)

have respectively global entire and smooth outgoing convergence.
The complete estimates are |A_lm|<=CH^l and
|B_lm|<=CH^l/(l!)^2. They follow from the actual forcing estimate
|F_(R,lm)|<=CB^l/l! and the all-order radial determinant bound.
No assertion of a finite-measure Herglotz representation or bounded
real-space illumination is made for v_2.

The same graphs and second coefficients also satisfy the same
O(epsilon^3) far-field conclusion for

    v_epsilon^end=(1-epsilon)U_0+epsilon p
                                  +epsilon^2(1-epsilon)v_2.

This second path is exactly p at epsilon=1. Only sufficiently small
epsilon is controlled: neither graph admissibility nor far-field
agreement at epsilon=1 is asserted.

The plane coefficient is epsilon in both paths. This construction
changes the illumination path and therefore does not contradict the
frozen nonexistence theorem for the fixed linear incident path. It
establishes second-order agreement only, not exact data equality at
nonzero epsilon, a convergent all-order scheme, or an original
coefficient-one plane counterexample. The original Goal is unchanged.

