# Final two-wall ordering test — exhausted with both Cauchy datasets

AUTHOR_RESEARCH. Same C102_author_C_static_rigidity branch.
This supplements PROOF.md sections 4-5, without broadening its claims.
The single-wall sign crossing is calibration only.

## 1. Complete test on an actual double-zero state, if given

Let A compactly contained in B, and let the SAME physical U=g+s_A,
g=t p+epsilon H, vanish on both complete walls. For fixed real v.d=0 put
h=partial_v H, V_h=h+P_A[-h|boundary A] and W=partial_vU-epsilon V_h.
All evaluations below are in E_A. Set alpha_R=v.nu_R.

The two actual Cauchy datasets of U are
(0,q_A) on A and (0,q_B) on B.
The two actual datasets of V_h are
(0,a_h) on A and (F_h,b_h) on B.
No free selection of a_h,F_h,b_h is permitted: all come from this one
physical response V_h. Define T_R=v_T,R.grad_R q_R-H_R alpha_R q_R.

Then W has the FULL datasets

A: (alpha_A q_A, T_A-epsilon a_h),
B: (alpha_B q_B-epsilon F_h, T_B-epsilon b_h).

The exterior outgoing flux of W and its shell flux are therefore exactly

M_A-epsilon C_A
 =M_B-epsilon C_B-epsilon D_B+epsilon^2 E_B
 =k||ik(v.theta)f_g-epsilon f_h||_2^2,

where
C_A=Im integral_A alpha_A conjugate(q_A)a_h,
C_B=Im integral_B alpha_B conjugate(q_B)b_h,
D_B=Im integral_B conjugate(F_h)T_B,
E_B=Im integral_B conjugate(F_h)b_h.

These equalities include both material normals, actual surface measures,
curvature terms, source fields and every angular mode. They do not use
simple shell spectrum, a chosen lambda branch, or continuation in material.

Green for V_h alone in the shell gives E_B=0.
The polarized Green identity for partial_v U and V_h gives
C_A=C_B+D_B. Substitution leaves exactly M_A=M_B.
At epsilon=0, both are strictly positive for the original unit plane.
There is no ordering term left over.

FIRST FAILED ARROW of this proposed test:
outgoing positivity plus two complete zero walls implies separate
vanishing or strict geometric ordering of M_A and M_B.
The actual calculation supplies equality only. This is failure of the
proposed inference, not a proof that every possible ordering theorem is
false or that a physical endpoint pair exists.

## 2. Exact known auxiliary pair: the outer defect is provably nonzero

This section is an ACTUAL state, not an assumed positive-t pair.
Use the exact t=0 task seed, k=1, d=e3, v=e1:

A=B_a, B=B_b,
U_q=e^(i chi)[phi0+zeta phi3 P3],
q_A=e^(i chi)gamma(1+zeta P3),
q_B=e^(i chi)(alpha0+beta0 zeta P3),

with gamma=-a^-2, alpha0=-1/(ab),
beta0=-1/(b^2 E3), E3=H3(b)/H3(a) real nonzero.
The complete seed determinant and Wronskian proof are in PROOF.md.
In particular both entire material walls are zero and both materials are SC.

For either sphere R, its axisymmetric conormal has the form
e^(i chi)(A_R+B_R zeta P3), A_R,B_R real.
Its phase current is A_R B_R Im(zeta) P3' grad_Gamma mu.
The formula (17) of PROOF.md therefore gives M_A=M_B=0 by parity.

Now h=partial_1 q0 is an ACTUAL entire incident derivative.
Its exact finite angular support is l=1,2,4, including the appropriate
m=±1 components; this statement concerns the specified derivative source,
not a truncation of a general field. It follows equivalently by
multiplying the exact Herglotz density a0 by i omega1.
Write

h=sum_(l,m) h_lm j_l(r)Y_lm(theta),
h_lm=4pi i^(l+1) integral_S2 omega1 a0(omega) conjugate(Y_lm(omega)) domega.

All of these coefficients are fixed by the task source. The response is

V_h(r,theta)=sum h_lm
 [j_l(r)-j_l(a)H_l(r)/H_l(a)]Y_lm(theta).                    (T1)

This formula specifies BOTH Cauchy datasets completely:

a_h=-i/a^2 sum h_lm H_l(a)^(-1)Y_lm,
F_h=sum h_lm [j_l(b)-j_l(a)E_l]Y_lm,
b_h=sum h_lm [j_l'(b)-j_l(a)H_l'(b)/H_l(a)]Y_lm.            (T2)

The sums here are exactly finite because h is exactly finite. No
scattering mode of the original unit-plane field is discarded.

There is a particularly direct nonzero part of F_h. The l=0 piece of q0
is -i e^(i chi)H0(a)j0(r). Since partial_1 j0=-j1(r)theta1,
the l=1 piece of h is

i e^(i chi)H0(a)j1(r)theta1.

The derivative of the degree-three part contributes only degrees two
and four, so it cannot cancel this degree-one component. Thus the
degree-one part of the ACTUAL F_h on B is

i e^(i chi)H0(a)[j1(b)-E1 j1(a)]theta1.                     (T3)

It is nonzero. Indeed H0(a)!=0 and the exact recurrence gives

phi1(b)=(b-a)/(a^2 b^2)!=0,
j1(b)-E1 j1(a)=i phi1(b)/H1(a)!=0.

This establishes that the outer trace defect is present even at the
known exact auxiliary pair; it is not a hypothetical generic concern.

At this seed epsilon=1. On A, W=theta1 q_A is nonzero, since
gamma(1+zeta P3) never vanishes on the real sphere.
Therefore W is a nonzero outgoing solution and its far field is nonzero.
The exact inner flux says C_A=-||f_W||_2^2<0.
The complete outer flux says C_B+D_B=C_A<0, while E_B=0.
Thus both wall datasets yield the same positive outgoing W-flux, balanced
by source terms. Deleting F_h from (T2)-(T3) would change the actual
boundary problem and lose this balance.

## 3. Endpoint and calibration scope

The t=0 seed is AUXILIARY_INCIDENT. It is not a counterexample to a claim
restricted to original-plane double-zero states.
The positive-t moment crossing in PROOF.md concerns ONE actual ball wall;
it is neither a double-zero family nor a strict two-wall ordering
counterexample.

At t=1 the source correction disappears and all that this test yields
for a given hypothetical double-zero pair is two equal positive moments.
No actual original-plane pair has been constructed here. No general
rigidity mechanism, full-class exclusion, or new return is promoted.

The concrete test is exhausted: all terms in its two-wall Green equation
have been evaluated or exactly related, and no ordering inequality remains.
Any further useful attack would require an additional physical estimate
beyond this identity. No new branch is opened.

