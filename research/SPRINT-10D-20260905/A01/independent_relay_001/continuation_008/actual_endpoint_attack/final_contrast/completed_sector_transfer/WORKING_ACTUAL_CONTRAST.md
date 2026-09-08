# Working actual next-order contrast calculation

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
Unfrozen research. These calculations preserve the still-unproved sector
steps explicitly. They are not a theorem about actual N growth.

## 1. Completed first-radiation load

Use the full frozen FIRST_BORN_ACTUAL_REDUCTION.md, SHA
e4a4996bea7b595e845a96c51c01cba68f75a4adfc72a257c09ec5eb595d076c.
Its actual I, A5/A7 bounds and exact q_R^B retain the entire load.
The independent symbol author is proving the localized real Mellin
representation of I and its normalized Bessel factors. No verdict or
mere message from that author is used as a mathematical premise here.

Let C=xi/[2b^2(1-xi^2)], A_a=C, A_b=Cxi,
gamma_a=2bC/(1-xi^2), gamma_b=xi^3 gamma_a.
The cubic scales are chi_a^3=b^4/a, chi_b^3=b^3.
Use t=iT exp(i theta), with a small fixed positive theta, and put

    x_R=i chi_R^3 t/4,  w_R=x_R^(1/3),

with the branch of x_R having argument -pi+theta. This selects one of
the two reflected cubic saddles rather than sitting on their equal-real-
part line. Uniform sector estimates at this choice are still required.

## 2. Real normalized first coefficients

Write U_l(R)=-R^(l+1)y_l(R)/(2l-1)!! and
J_l(R)=(2l+1)!!j_l(R)/R^l. Their elementary series give

    U_l(R)=1+R^2/(4l)+O(l^-2),
    J_l(R)=1-R^2/(4l)+O(l^-2).

Set V_l=U_l(b)/U_l(a), D=b^2-a^2, and
Ehat_l=[V_(l-2)-xi^2 V_l]/(1-xi^2).
Then Ehat_l=1+D/(4l)+O(l^-2). The normalized first-radiation factors
in the exact scalar formula satisfy

    vhat_l=1-(a^2+b^2)/(4l)+O(l^-2),
    shat_l=1+(a^2-2b^2)/(4l)+O(l^-2).

All nonleading terms in I_l divided by its exact shifted ideal
coefficient are O(l^-2) or smaller. Thus the leading product
vhat_(l-2)shat_(l-2)/Ehat_l gives

    I_l/ideal_a(l)=1+(a^2-4b^2)/(4l)+O(l^-2).

Multiplying by nu_l and recalling the additional v_l f_l^0 term is
relative O(l^-7), the outer radiation normalization is

    w_(b,l)^0/ideal_b(l)=1-3b^2/(4l)+O(l^-2).       (2.1)

Independently, the normalized outer K_b^0 coefficient has first term
-b^2/(4l), while J_(b,l)^0 has first term -b^2/(2l). Hence the
normalized J_b^0 f_b^0 product has exactly the same first correction
-3b^2/(4l) as (2.1). These are scalar coefficient identities. Their
use in a reflected sector needs the full localized symbols, not an
arbitrary O(l^-2) error sequence.

## 3. The leading outer-plane dominance guess fails

For large t in the candidate forward carrier sector, the known forward
normalizations suggest

    K_b^0(t) ~ 2i A_b b^3 t exp(-ibt),
    (G_b^0)#(t) ~ -2i t exp(-ibt).

The first-radiation part of the actual even load contains both
K_b^0 Q_b^0(K_b^0)# and (W_b^0)#(G_b^0)# after taking Ev.
The highest angular coefficient in Q_b^0(K_b^0)# is
-2l(l-1) J_(b,l)^0 conjugate(alpha_(b,l)^0). Its leading ratio
to the reflected W_b^0 coefficient, after including the two additional
powers of t, is

    -2t^2 [J_(b,l)^0 f_(b,l)^0/w_(b,l)^0],
    J_(b,l)^0 f_(b,l)^0/w_(b,l)^0
                              ~ A_b b^6/(8 gamma_b l^6).

The formal saddle substitution l~w_b, w_b^6=-b^6t^2/16, gives
the ratio 4A_b/gamma_b. The plane ratio is -1/(A_b b^3), and

    4A_b/gamma_b=1/(A_b b^3)
                             =2(1-xi^2)/(bxi^2). (3.1)

Thus these leading outer contributions cancel. The earlier idea that
the outer plane term alone dominates is not valid even at the leading
symbol level. This cancellation is retained here; it is not hidden by
selecting a favorable load term.

## 4. Candidate next coefficient

Let F(x)=0F2(;1/2,3/2;x) and D_x=x d/dx. With every normalization in
the shifted ideal coefficient retained, the leading Taylor kernels are

    (W_b^0)# : -gamma_b [2D_x^4-(7/2)D_x^2+(3/2)D_x]F(x),
    Q_b^0(K_b^0)# : -2A_b[4D_x^4-4D_x^3-D_x^2+D_x]F(x). (4.1)

Here (4.1) describes the principal Taylor kernels. The full angular
functions have exact compact beta representations in the frozen proof;
their replacement by these kernels with the needed sector error is
not yet justified in this working file.

If the localized-symbol Watson expansion is uniform, the identical
first symbol corrections in (2.1) cancel in their ratio. The polynomial
coefficients in (4.1) then give

    Q_b^0(K_b^0)#/(W_b^0)#
         =(4A_b/gamma_b)[1-1/w_b+O(w_b^-2)].       (4.2)

The commutator contributes D_b^0(W_b^0)#/(W_b^0)#
=2/(bw_b)+O(w_b^-2), while D_b^0K_b^0/K_b^0 is O(1/t).
Combining these with (3.1) would yield

    q_b^B ~ K_b^0(W_b^0)#/[kappa_b b xi^2 w_b].    (4.3)

At the inner sphere the analogous Q term has the smaller cubic scale
a b^2, and its plane term has the smaller linear carrier a. The
candidate leading inner load is

    q_a^B ~ K_a^0(W_a^0)#/[kappa_a a w_a].        (4.4)

If completed output transfer has the uniform relative leading action
V[e^(-i beta t)G(t)]~xi^2 e^(-i beta xi t)G(xi t), and the actual
standing/radiation relations obey

    K_b^0(t)~xi^3 K_a^0(xi t),
    (W_b^0)#(t)~xi^3(W_a^0)#(xi t),

then the next completed coefficient is

    Ev N ~ K_b^0(t)(W_b^0)#(t)/w_b
          *[1/(kappa_a a xi^4)-1/(kappa_b b xi^2)]. (4.5)

The bracket is nonzero because kappa_a<0<kappa_b. The inequalities
follow from kappa_R=sin(R)/R=cos(R) at successive j_1 roots. Formula
(4.5) is a concrete target, not a concluded actual asymptotic: its
uniform error bounds, angular corrections and the standing-times-E7
remainders must all be verified before it can be used.

## 5. Completed-sector transfer mechanism to prove

The geometric output S_s has an exact compact beta integral on a pure
exponential, obtained from the Gegenbauer integral and the exact regular
0F1 moment formula. In a sector where Re(wt)>c|t|, direct endpoint
integration should give, uniformly on a fixed complex w disk,

    S_s(exp(wt))/(s^2 exp(swt))=1+O(1/t).          (5.1)

This avoids extending the real Poisson-tail estimate by taking absolute
values on a complex Poisson sum.

To use (5.1) on a completed product e^(w_0t)G(t), define its normalized
analytic multiplier in zeta by replacing w with w_0+zeta. A useful
functional-calculus estimate comes from

    R_zeta G(z)=integral_{arg u=-arg zeta}
                                   exp(-zeta u)G(z+u)du.

For G of global order below one with a nonzero unique-root asymptotic
in a fixed sector and G'/G=O(|z|^-2/3), the short part of this integral
has a uniform relative bound from the logarithmic derivative. The long
part is controlled by exp(-|zeta||u|), which dominates global sublinear
growth. It follows that a uniformly bounded analytic multiplier on a
fixed zeta circle acts on G with a bounded relative norm. This could
justify using the full normalized multiplier in (5.1), rather than
truncating the completed product before its oscillatory tail is bounded.

This mechanism and its application to (4.5) are still to be written and
proved completely. No assertion in this working section is substituted
for the full localized-symbol or sector proof.
