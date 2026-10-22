# First formula: simple-zero matching and the unpaid successor

Author stage11b; execution_backend PHAROS; 2026-10-13 UTC.
Status: AUTHOR_UNVERIFIED, NECESSARY_CONSTRAINT / proof-route obstruction.
No native submission is authorized or made.

Use the swapped frame and factorial-included wall coefficients of accepted
5c672a0e2a039ba2: e1=nu2, e2=nu1, gamma'=nu1 cross nu2,
e1'=-xT+tau e2, e2'=-yT-tau e1, walls (t,f1),(-f2,t), and
delta=[t^3]f1+[t^3]f2. Unlike that theorem, assume tau has a finite
nonempty set of simple zeros s_j and is nonzero elsewhere. The common
actual finite-jet entrance is supplied by e134fee5ad2d6fa8 and
2c98210dc59fde04. Their statements and full carrying proofs have been read.

For a positive even first transverse degree n the un-divided equation is

    T_n A := tau A' + (tau'/2+(n+1)delta) A = 0.

Near a simple zero, t=s-s_j, write tau=t b(t), b(0)!=0. Put

    alpha_nj=-1/2-(n+1)delta(s_j)/tau'(s_j).

Then A'= (alpha_nj/t+c_nj(t)) A with c_nj smooth. A nonzero smooth
solution exists across this zero exactly when alpha_nj is a nonnegative
integer; it is C t^alpha_nj exp(integral_0^t c_nj). Its two one-sided
constants match with sign (-1)^alpha_nj. No nonzero solution is flat,
and no independent constant can start on the other side. Hence a global
nonzero smooth solution is nonzero away from the twist zeros and its
global real solution space is one-dimensional, if it exists.

Define I=PV integral_C delta/tau ds, with symmetric arclength deletions
at every zero. The complete periodic test is

    all alpha_nj in Z_{>=0},
    sum_j alpha_nj even,
    I=0.

Indeed the return multiplier is
(-1)^(sum alpha_nj) exp(-(n+1)I), because
PV integral_C tau'/tau ds=0. Finite matching constants contribute no
unrecorded modulus in this symmetric prescription.

There is an obstruction to the proposed ratio-only consumer: if n passes
this test, so does N=(4h+1)(n+1)-1 for every integer h>=0, since

    alpha_Nj=(4h+1)alpha_nj+2h.

Therefore this leading test permits zero or infinitely many positive even
origins, never exactly one. In particular delta=-tau'/2 gives the exact
smooth periodic solution A=tau^(n/2) for every positive even n. This is a
scalar-equation diagnostic, not a physical obstacle construction.

Original equal-data pair -> common finite jets and two independent real
phases -> two distinct admissible origins after real leading-coefficient
elimination. The first unpaid arrow is a COMPLETE successor restriction
that eliminates all but at most one actual origin in the surviving
arithmetic class. Per-order kernel dimension one does not pay it.

Next: derive the degree n+4 raw residual with no division by tau or A,
retain the degree n+2 amplitude z and its entire odd response, and impose
the local inhomogeneous resonance/matching conditions at the zeros.
