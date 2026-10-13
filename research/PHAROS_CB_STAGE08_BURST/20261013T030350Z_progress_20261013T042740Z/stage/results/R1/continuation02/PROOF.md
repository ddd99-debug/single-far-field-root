# R1 continuation02: exposed Gram, scalar-repair, and wall-fee reconstruction

Author-unverified helper derivation. No native submission or acceptance is
claimed. The original Stage08, T0, account/model and quota-only continuation
are retained. All older bodies are preserved. The current max2 packet is
outside this review. This body is being expanded after explicit MAIN03--05
exposure; it is not a blind review.

## First carrying calculations

Write R=U conjugate(U), L=Delta+k^2, and choose an odd M not smaller than
every |m| in the finite family. For n=|m|, V=U when m>0 and V=conjugate(U)
when m<0, the exact denominator-cleared expression is

    rho^(M+4) L(V^n R^(-n/2))
      = R^((M-n+4)/2) L(V^n)
        -n R^((M-n+2)/2) grad(V^n).grad R
        -(n/2) V^n R^((M-n+2)/2) Delta R
        +n(n+2)/4 V^n R^((M-n)/2)|grad R|^2.             (R2.1)

Every exponent is a nonnegative integer. Thus a finite relation among
L(exp(im arg U)) on one nonzero open set yields an analytic identity on
the entire connected original exterior, including U=0. No shell
eigenfunction is continued across its wall in this argument.

For the actual rank-two zero curve and fixed angular scalar repair
a=A(s,phi)/(kr^2), the transverse leading strain eigenvalues are

    (A+Lphi)/(kr^2), (A-Lphi)/(kr^2),
    Lphi=c sqrt(h''^2+4h'^2)>0.

The complete scalar coefficient is

    V=k^2(div X-a)-Delta a/2
      =-(A''+4A)/(2kr^4)+O(r^-3)+O(r^-2).

With Q(phi)>=m>0, its negative budget has leading coefficient
Q(A''+4A)_+/(2k r^2). Consequently, writing ell=int Lphi and a0=int A,

    int [m(Lphi-A)_+ + Q(A''+4A)_+/2]
       >=m[(ell-a0)_+ +2(a0)_+]>=m ell>0.              (R2.2)

These signs agree with MAIN05 section 4. The full proof must still pay
the H^-1 angular-source entrance, actual tube errors, and the measured
wall tensor; those checks are in progress below.

## Current first unpaid implication

None of these finite necessary inequalities or lower connection costs
supplies the independent actual-source upper bound needed to contradict
the original pair. Their exact quantitative frontiers will be recorded
after the source and nuclear-matrix reconstructions.
