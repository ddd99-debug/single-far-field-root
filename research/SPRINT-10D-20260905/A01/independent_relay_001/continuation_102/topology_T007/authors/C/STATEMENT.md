# Scoped author claims: transverse phase-current rigidity countertest

Evidence level: AUTHOR_RESEARCH; independent review and verifier NOT_SUBMITTED.
These claims are not a carrying result for the original CB/SC task.

## Physical hypotheses and definitions

Let k>0 and d in S2 be fixed. Let D be a nonempty bounded smooth material
with connected exterior E, and let U=p_d+s be its actual sound-soft total
field, zero on every component of Gamma=boundary D. Only s is outgoing.
Use s(r theta)=e^(ikr) f(theta)/r+O(r^-2); no 4pi is included in f.
The material normal nu points into E. Write q=partial_nu U and
J_q=Im(conjugate(q) grad_Gamma q). For a real constant vector v set

M_Gamma(v)=integral_Gamma (v.nu)(J_q.v_T) dS,
v_T=v-(v.nu)nu.

No division by q or phase lift is used.

## Claim C1: original-plane transverse tensor

For every nonzero real v perpendicular to d,

M_Gamma(v)=k^3 integral_S2 (v.theta)^2 |f(theta)|^2 dtheta >0.

For unit v this implies
||q||_L2 ||grad_Gamma q||_L2 >= 2 k^3 ||(v.theta)f||_L2^2.
This lower bound concerns actual conormal phase variation; it is not a
shape inverse, deformation bound, or quantitative lower bound uniform over D.

## Claim C2: actual source correction and both walls

For g=t p+(1-t)H, epsilon=1-t, let U_g=g+s_g be the actual inner solution.
Set h=partial_v H, v.d=0, V_h=h+P_D[-h|Gamma]=h+s_h. Then

W=partial_v U_g-epsilon V_h=partial_v s_g-epsilon s_h

is genuinely outgoing. With q_h=partial_nu V_h,

M_Gamma(v)-epsilon Im integral_Gamma(v.nu)conjugate(q) q_h
 =k ||ik(v.theta)f_g-epsilon f_h||_L2(S2)^2.                 (S1)

The field V_h is a diagnostic actual response, not an additional incident
control.

If A compactly contained in B and the SAME U_A,g vanishes on both walls,
Green's identity gives M_boundaryB(v)=M_boundaryA(v).
On B, W generally has the extra value -epsilon V_h|boundaryB.
The full two-wall equation, including that value and its cross terms, is
given in PROOF.md. Neither topology nor (S1) makes either separate moment
vanish or gives strict ordering.

## Claim C3: explicit allowed-source sign crossing, one actual inner wall

Use y=k O^T x with O e3=d, normalized k=1. Put

T=(-15+sqrt(160pi^2-375))/4,
a=-pi+sqrt(pi^2+T), b=a+2pi, gamma=-a^-2,
zeta=u+i/10,
q0(u,chi)=e^(i chi)[-i H0(a)j0(r)-i zeta H3(a)j3(r)P3(mu)].

The inner material is the fixed ball B_a and g_t=(1-t)q0+t e^(iy3).
Source center z=0 and both real controls c1=c2=0. All fields below are the
unique actual exterior solutions, not truncated approximations.

Let Q(mu)=partial_r U_p(a,mu)=sum Q_l P_l(mu), where

Q_l=-(2l+1)i^(l+1)/(a^2 H_l(a)).

Define
I0=(4/5)Q_2,
I3=(40/77)Q_5-(4/7)Q_1,
K(u)=gamma[I0+(u-i/10)I3].

At least one of u=2/25 and u=9/100 has K(u)!=0. Choose such a u and choose
the allowed real chi so that e^(-i chi)K(u)=i|K(u)|. Let

P=M_boundaryB_a(e1;U_p)>0, L=pi a |K(u)|>0.

For the complete actual field U_t=(1-t)U_q0+t U_p,

M_boundaryB_a(e1;U_t)=P t^2-L t(1-t).

It is negative for 0<t<t_*=L/(P+L), zero at t_*, and positive for t>t_*,
including t=1. The scalar root t_* is exact but is ONLY a moment root;
it is not a residual root, two-wall state, or near-root for CB/SC.
The endpoint source is exactly the original coefficient-one p_d after
inverse similarity.

At t=0 the known auxiliary U_q0 has the complete second zero sphere B_b.
No complete second zero wall is asserted for t>0. This countertest refutes
a positivity/invariance premise based only on the actual source family,
one complete zero wall and SC topology. It does not refute a statement
with a second exact zero wall among its hypotheses.

## First unproved arrow and terminal scope

A strict geometric ordering or a source-specific obstruction for the TWO
individual conserved moments on an actual distinct double-wall state has
not been established. This is the only open arrow of this competitor.

CB/SC remain UNRESOLVED. No new double-wall state, continuation interval,
tail solver, global uniqueness theorem, or same-far-field pair is produced.

