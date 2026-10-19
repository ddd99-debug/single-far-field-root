# Every physical nonaxial aligned fold has strict Schur ingress

AUTHOR_RESEARCH. Complete new algebraic argument, not yet independently reviewed. This uses the original Q equation and support inequalities, not a generic fold or a numerical calibration. It remains outside frozen reviews001--003.

## Statement and exact hypotheses

Let f(z)=z^4+z^2, P=sum_j f(z_j)-1. Let S=(r,s2,s3) be real, r>0, |s2|,|s3|<r, and P(S)<0. Let t=(0,t2,t3) be real unit tangential, nu=e1, l=(0,-t3,t2). Suppose

Y=S+h(nu+i t), h=u+i w, u>0,
P(Y)=0, P_a(Y)=P_s(Y)=0,

where a=z_n-i z_t, b=z_n+i z_t, s=z_l in the original null frame. Put lambda=P_b(Y). Then lambda is nonzero because Q is smooth. If t2*t3!=0 and P_aa(Y)!=0, set

J=P_ss-P_as^2/P_aa, A=2u.

The conclusion is

|1-A J/lambda|>1.

Thus no physical nonaxial aligned fold in this original support geometry can belong to the non-strict class excluded by accepted F. The axial case is handled separately by the exact exclusion already saved. No algebraic root lacking these physical premises is claimed to satisfy this conclusion.

## 1. The full-Q Euler identity

Alignment in the null frame is grad P(Y)=lambda(nu+i t), with lambda=P_n=P_b. Put

p=S·t, q=S·l, c=r+i p, C=4-2|S|^2.

Since P(S)<0, |S|^2<1 and C>2. The complex bilinear null identity gives Y·Y=|S|^2+2hc and Y·grad P=lambda c. The exact quartic Euler identity is

Y·grad P=4 sum_j f(Y_j)-2 sum_j Y_j^2.

Using P(Y)=0 therefore gives

(lambda+4h)c=C.                                      (1)

In particular

Re lambda+4u=C r/(r^2+p^2)>0,
Im lambda+4w=-C p/(r^2+p^2).                          (2)

This is where the full Q equation enters. Gradient alignment alone would not supply the positive real constant C.

## 2. A strict physical sign: Re lambda>2u

Write X=r+u and Y_j=B_j+i u t_j for j=2,3, with B_j=s_j-w t_j real. The normal coordinate is Y_1=X+i w, so

Re lambda=2X(1+2X^2-6w^2),
Im lambda=2w(1+6X^2-2w^2).                           (3)

Assume for contradiction Re lambda<=2u. For every nonzero t_j, the imaginary part of f'(Y_j)=i lambda t_j gives

1+6B_j^2-2u^2 t_j^2=Re lambda/(2u)<=1.

Hence B_j^2<=u^2 t_j^2/3. When t_j=0, Y_j=s_j is real and alignment gives f'(s_j)=0, hence s_j=B_j=0. Thus

|(B_2,B_3)|<=u/sqrt(3), |B·t|<=u/sqrt(3).             (4)

The first equation of (3), together with X>u, gives

6w^2>=1+2X^2-u/X>2X^2.

Therefore |w|>X/sqrt(3)>u/sqrt(3), and in particular w is nonzero. Since p=B·t+w, (4) implies p has the same strict sign as w.

On the other hand, the original coordinate support gap gives

|p|<=sqrt(s2^2+s3^2)<sqrt(2)r.

Consequently

|w|<=|p|+|B·t|<sqrt(2)r+u/sqrt(3)<sqrt(3)(r+u)=sqrt(3)X.

So w^2<3X^2. By (3),

Im lambda+4w=2w(3+6X^2-2w^2)

has the same sign as w. But the second equation of (2), with C>0 and p having the same sign as w, has the opposite sign. This contradiction proves

Re lambda>2u.                                        (5)

The proof covers all real unit t; no nonzero-coordinate division is made when a component vanishes.

## 3. The exact shifted-Hessian Schur identity

For the remainder assume t2*t3!=0 and P_aa!=0. Let H_j=f''(Y_j)=12Y_j^2+2 and D_j=H_j+4=12Y_j^2+6. The exact cubic identity is

D_j Y_j=3lambda v_j, v=nu+i t.                       (6)

Every D_j is nonzero. If D_j=0, then Y_j=+/-i/sqrt(2), f'(Y_j)=0 and lambda v_j=0. Here all v_j are nonzero and lambda!=0, a contradiction. Define omega_j=lambda/D_j. Equation (6) gives

omega_1=(r+h)/3,
omega_j=(h-i s_j/t_j)/3, j=2,3.                      (7)

Set

omega_t=t2^2 omega_2+t3^2 omega_3=(h-i p)/3,
omega_l=t3^2 omega_2+t2^2 omega_3,
omega_tl=t2 t3(omega_3-omega_2)=-i q/3.

Then omega_t-omega_1=-c/3!=0, and

omega_t omega_l-omega_tl^2=omega_2 omega_3.             (8)

Write H_t=t2^2 H_2+t3^2 H_3, H_l=t3^2 H_2+t2^2 H_3, H_tl=t2 t3(H_3-H_2). Direct null-coordinate differentiation gives

4P_aa=H_1-H_t, 2P_as=i H_tl,
J=H_l+H_tl^2/(H_1-H_t).

Replacing H by D=H+4I leaves H_1-H_t and H_tl unchanged and replaces J by J+4. The elementary two-by-two Schur identity therefore gives

J+4=(D_1 D_l-D_2 D_3)/(D_1-D_t).

The denominator is nonzero by P_aa!=0. The numerator is nonzero as well: after division by D_1D_2D_3 it is

t2^2/D_2+t3^2/D_3-1/D_1=(omega_t-omega_1)/lambda=-c/(3lambda)!=0.

Thus J+4!=0. Inverting the displayed Schur expression and using (8) gives exactly

lambda/(J+4)
 = [omega_2 omega_3-omega_1 omega_l]/(omega_t-omega_1)
 = omega_l+3omega_tl^2/c
 = omega_l-q^2/(3c).                                 (9)

For clarity, omega_l=(h-i p_l)/3 with the real number

p_l=t3^2 s2/t2+t2^2 s3/t3.

Define the nonzero complex number

Z=3lambda/(J+4)=h-i p_l-q^2/c.                        (10)

Its real part satisfies the decisive bound

Re Z=u-q^2 r/(r^2+p^2)<=u.                           (11)

All inversions have been justified; Z cannot vanish because lambda and J+4 are nonzero. The source coordinate s, source foot q and target parameter remain distinct objects.

## 4. Completed-square strict inequality

From (10), J=(3lambda-4Z)/Z. Let d=Re Z and K=Re lambda+4u. By (5), K>6u. Multiply the desired scalar inequality u|J|^2>Re(J conjugate(lambda)) by |Z|^2. Its left-minus-right becomes

F=u|3lambda-4Z|^2-Re[(3lambda-4Z)conjugate(lambda)conjugate(Z)]
 =3(3u-d)|lambda|^2-24u Re(lambda conjugate(Z))+4K|Z|^2.

Using d<=u and Re(lambda conjugate(Z))<=|lambda||Z| gives

F>=6u|lambda|^2-24u|lambda||Z|+4K|Z|^2
 =6u(|lambda|-2|Z|)^2+4(K-6u)|Z|^2>0.                 (12)

Strictness follows from K-6u>0 and Z!=0. Finally

|1-2u J/lambda|^2-1
 =4u [u|J|^2-Re(J conjugate(lambda))]/|lambda|^2>0.

This proves the corrected strict Schur test. It also excludes J=0 at a physical nonaxial aligned fold, without dividing by J.

## Consequence and scope

Together with the exact axial exclusion, this removes every remaining non-strict fold among actual physically lifted endpoints of the original quartic. Accepted R/G/H/F/X then provide an actual ambient seed for every point of the whole original M, with all original directions and quantifiers retained. The complete whole K_M and hard-graph source consequences are written in WHOLE_SUPPORT_CLOSURE.md; no Xi root-cover connection follows from (12).

The proof uses the exact full-Q Euler constraint of coordinator note013, reconstructed in section 1, and elementary algebra. It uses no numerical root certificate, no parameter scan, no genericity assertion and no smoothness-to-analyticity inference. It makes no claim that an arbitrary aligned algebraic root is physical.
