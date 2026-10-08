# Full carrying Hankel and outgoing multiplier derivations

Exact mathematical sections1 and4 of the fully preserved B004 original; original source hash is bound separately. Other B004 applications are NOT claims of this packet.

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

