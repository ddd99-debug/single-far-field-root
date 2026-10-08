# B004 — actual star-shaped source bound and complete farfield tail

AUTHOR_RESEARCH; all formulas here are proved below, rather than imported from an unavailable literature proof. Coordinates y=kx, so frequency is one and physical FF4 is the dimensionless FF4 divided by k. Both own-exterior problems remain separate.

## 1. Exact outgoing multiplier inequality

Let s be a smooth outgoing Helmholtz field on the exterior of a smooth bounded material, let Gamma be its boundary, nu the material-outward normal, beta=y.nu>=c>0, and |y|<=R on Gamma. Let s|Gamma=f, q_s=partial_nu s and X_T=y-beta nu. Set

M s=y.grad s+s-i|y|s,
J=2 Re(conj(Ms) grad s)-y(|grad s|^2-|s|^2).

Direct differentiation using (Delta+1)s=0 gives

div J=|partial_r s-is|^2+|grad s-e_r partial_r s|^2 >=0.

The outgoing full spherical expansion gives integral_{|y|=L}J.e_r ->0 as L->infinity. Applying divergence to the true exterior (whose inner normal is -nu) therefore gives integral_Gamma J.nu<=0. With A_f=X_T.grad_Gamma(conj f)+(1+i|y|)conj f this is

integral beta |q_s|^2 <= integral beta(|grad_Gamma f|^2-|f|^2) -2 Re integral A_f q_s.        (1)

No outgoing condition was imposed on a total incident field. The complete outgoing s is the field to which the multiplier is applied.

Writing Qw=||sqrt(beta) q_s||_2 and Af=||A_f/sqrt(beta)||_2, (1) gives Qw^2<=R||grad f||_2^2+2Af Qw. Since Af<=[R||grad f||_2+sqrt(1+R^2)||f||_2]/sqrt(c),

||q_s||_2 <= (2/c)[R||grad_Gamma f||_2+sqrt(1+R^2)||f||_2]+sqrt(R/c)||grad_Gamma f||_2.       (2)

This is an explicit H1-to-L2 outgoing boundary estimate for every smooth f and the stated actual geometry; it includes every angular mode.

## 2. Specialization to the original unit plane

Now U=p+s is the ACTUAL sound-soft response, p=exp(i d.y), U|Gamma=0, f=-p. Then |grad_Gamma f|^2-|f|^2=-(d.nu)^2<=0. Also

A_f=[1+i(|y|-X_T.d)]conj f,
|A_f|<=sqrt(1+4R^2).

Equation (1) improves to Qw<=2Af. Thus the actual total normal derivative Q=partial_nu U satisfies

||Q||_L2(Gamma) <= sqrt(A)[1+2sqrt(1+4R^2)/c],
||Q||_L1(Gamma) <= A[1+2sqrt(1+4R^2)/c] =: L_Q.                    (3)

For B003 take A=A_x, R=r_+, c=c_x. There is no guessed density, inverse-operator constant or old acceptance label in this bound. It is intentionally conservative but explicit. For the exact sphere x>=pi, the angular pullback obeys ||Q(x,.)||_L2(S2)<6sqrt(4pi).

## 3. Exact all-mode response and uniform tail

The exterior Green representation, using U=0 on the entire wall and the whole-space plane p, is

U(y)=p(y)-integral_Gamma exp(i|y-z|)/(4pi|y-z|) Q(z)dS(z),
F(theta)=-integral_Gamma exp(-i theta.z) Q(z)dS(z).                 (4)

Equation (4) is valid on the own exterior only. Expanding its entire plane kernel in orthonormal Y_lm gives

F_lm=-4pi(-i)^l integral_Gamma j_l(|z|)conj(Y_lm(z/|z|))Q(z)dS(z).

The elementary Rodrigues plane projection gives |j_l(r)|<=r^l/(2l+1)!!: integrate exp(irt)P_l(t) by parts l times and use the beta integral of (1-t^2)^l. The addition identity sum_m |Y_lm|^2=(2l+1)/(4pi), followed by the vector triangle inequality, yields

sum_{m=-l}^l |F_lm|^2 <=4pi L_Q^2 (2l+1)R^(2l)/[(2l+1)!!]^2.     (5)

Thus if q_N=R^2/[(2N+3)(2N+5)]<1,

||(I-Pi_N)F||_L2(S2) <= sqrt(4pi)L_Q *
sqrt{(2N+3)R^(2N+2)/([(2N+3)!!]^2(1-q_N))}.                     (6)

The ratio of successive positive summands from l=N+1 onward is R^2/[(2l+1)(2l+3)], so (6) encloses the whole infinite tail. For the pair add the two bounds (x=a and b) and divide by k in physical units. For every fixed n these constants are uniform on the SAME K_n and tend to zero as N grows. Increasing n increases support and changes K_n; n->infinity cannot serve as an output limit within one K.

All m appear in (5)-(6). For the axisymmetric physical family, rotational invariance plus exterior uniqueness makes every m!=0 coefficient exactly zero; this is not a mode omission in the PDE or data.

## 4. Explicit all-degree Hankel denominator and source cost at the anchor

Set v_l=x h_l(x). It solves v_l''+(1-l(l+1)/x^2)v_l=0. Its finite Hankel polynomial implies M_l=|v_l|^2 is a polynomial in x^-2 with constant term one. Squaring the equation gives

M_l'''+4(1-l(l+1)/x^2)M_l'+4l(l+1)M_l/x^3=0.

For M_l=sum_{j=0}^l c_j x^-2j, coefficient comparison yields

c_0=1, c_j=(2j-1)[l(l+1)-j(j-1)]c_{j-1}/(2j)>0 (1<=j<=l).

Its top coefficient is [(2l-1)!!]^2. Therefore

|h_l(x)|>=max(x^-1,(2l-1)!! x^(-l-1)),
|Q_l(x)| <= (2l+1)/x * min(1,x^l/(2l-1)!!).                     (7)

This includes ALL actual Q_l. For a sphere, the FF4 Legendre tail also has the sharper coefficient bound |F_l|<=(4pi)x^(2l+1)/[(2l-1)!!]^2. Its squared L2 tail is bounded by the positive sum

64pi^3 sum_{l>N} x^(4l+2)/[(2l+1)((2l-1)!!)^4],

with successive ratio x^4/[(2l+3)(2l+1)^3]. This is a full forward bound, not a finite solve.

## 5. Actual high-output inverse cost, and its limit

At the pair of anchor spheres, use the normalized G=F/(4pi), wall norm max(||g_a||_infinity,||g_b||_infinity), and output norm L2(S2). B001 and (3) give, for every orthonormal degree-N coefficient,

|D(G_a-G_b)_Nm[g_a,g_b]| <=6sqrt(4pi)||g|| *
[a^(N+1)+b^(N+1)]/(2N-1)!!.

Hence any real right inverse that genuinely realizes every retained real/imaginary axisymmetric output through degree N has operator norm at least

(2N-1)!!/[6sqrt(4pi)(a^(N+1)+b^(N+1))].                         (8)

This diverges for fixed a,b. It is an ACTUAL source-specific row bound on the complete two-sphere derivative, not a free matrix example. It rules out an N-uniform right inverse for arbitrary retained output data in these norms. It does NOT rule out correction of the actual source-correlated residuals, which also have strong tails, nor a non-Newton degree argument. Such a conclusion would require comparing the actual residual direction to the inverse and nonlinear budget.

## Dependency/scope and first open arrow

Used: original-p exterior uniqueness/Green formula, directly differentiated multiplier identity, elementary complete spherical expansions, Legendre plane projection and addition identity, and B003's explicit radial geometry. Literature search identified related Rellich estimates but no inaccessible external theorem is a premise. The published DLMF squared-Hankel identity is provenance only; (7) is proved here from its ODE.

Uniform geometry and a quantitative FULL tail are now paid for this explicit family. Neither finite projected zeros nor a nonlinear correction is supplied. The first open arrow is actual source-aligned finite feasibility inside this protected K_n.
