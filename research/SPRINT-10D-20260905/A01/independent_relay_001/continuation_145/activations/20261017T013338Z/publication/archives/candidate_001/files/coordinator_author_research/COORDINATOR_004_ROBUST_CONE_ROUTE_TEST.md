# Coordinator 004: quantitative robustness of the same-cone forward-coordinate obstruction

AUTHOR_RESEARCH, not independently reviewed. This sharpens only the geometry in Coordinator003. It supplies neither a new field domain nor T_QN. It is a directed failure test of the proposed second-intersection shortcut, not a continuation result.

Use the same adapted real orthonormal coordinates, canonical Y0=(z,b,ib) on Q, b>0. Set
L0=min(b,b^3),
R0=|Y0|+1+sqrt(2)(b+1),
H0=2+12R0^2, G0=2R0+4R0^3,
C0=(5sqrt(2)+2)H0+4G0/b,
delta0=min(1,b/2,L0/(2C0)).

Let Y=R+iI satisfy P(Y)=0 and |Y-Y0|<delta0. Write B=|I|, e=I/B. For every 0<tau<=B and every real v with v.e=0, |v|<=1 and v1>=0,

Re P(Y+tau(v-i e)) >= (L0/2) tau >0.

Thus the entire closed real-Wick past cone of this perturbed apex has NO Q point, other than the apex, whose first real coordinate is >=Re Y1.

Proof of the canonical lower bound. Put tau0=u b, 0<u<=1, w0=v0-i e3, v0=(v1,v2,0), |v0|<=1 and v1>=0. Then x=z+tau0 v1>=z, s=b+tau0 v2, T=b-tau0. In Coordinator003's exact decomposition the first and fourth terms are nonnegative.
If v2>=0, s+T>=b and s-T=tau0(1+v2), so s^2-T^2>=b tau0.
If v2<=0, put Delta=tau0(1-v2), 0<=Delta<=2b. Then
[2b^4-(2b-Delta)^4/8]/Delta
 =[(2b)^3+(2b)^2(2b-Delta)+2b(2b-Delta)^2+(2b-Delta)^3]/8 >= b^3,
with the continuous value used at Delta=0. Therefore the third term is >=b^3 tau0.
Together Re P(Y0+tau0 w0)>=L0 tau0. The bound also holds for its directional quotient at u=0 by continuity.

Perturbation payment. Let delta=|Y-Y0|<delta0, u=tau/B. Then |B-b|<=delta and |e-e3|<=2delta/b. Define v0=v-(v.e3)e3; it has v01=v1, |v0|<=1 and |v-v0|<=|e-e3|. Consequently |w-w0|<=4delta/b, with w=v-i e and |w|,|w0|<=sqrt(2). For 0<=s<=1 the two interpolation points
xi=Y+s u B w, xi0=Y0+s u b w0
have norm at most R0 and distance at most (5+sqrt(2))delta.

The adapted P is obtained from sum(y_i^4+y_i^2)-1 by a real orthogonal map. Its complex Hermitian gradient and Hessian bounds are G0,H0 on that ball. Using P(Y)=P(Y0)=0, the fundamental theorem of calculus gives the directional quotients
Re P(Y+u B w)/(u B)=Re integral_0^1 grad P(xi).w ds,
and the analogous canonical quotient. Their difference has absolute value at most
H0 sqrt(2)(5+sqrt(2))delta+G0(4delta/b)=C0 delta<=L0/2.
This proves the stated strict bound, including every v and every positive tau, without a hidden minimum or floating scan.

Actual scope. C144002 allows an all-transverse same-Q apex arbitrarily close to Y0 within the fixed C143005 germ. It may therefore be chosen to satisfy this explicit geometric neighborhood. One must state such a choice transparently; a previously fixed, unspecified apex is NOT retrospectively asserted to meet the bound. Its old field-germ arguments would then apply exactly in their old scope. This result shows why refining that apex does not make a forward-x second intersection appear inside its own cone.

This does not rule out leaving the cone, retreating in x and then advancing through a new source chart, or a new incoming-period constraint. No original competitor is excluded. It does not justify ending the research or replacing the main goal by a geometric lemma.

