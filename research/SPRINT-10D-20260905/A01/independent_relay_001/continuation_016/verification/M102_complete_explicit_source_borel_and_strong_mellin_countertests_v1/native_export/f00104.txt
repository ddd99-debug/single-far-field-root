# Adverse checks and boundaries

1. Finite-s closure is insufficient. The proof separately proves the
complete compact bound A_R^s/[s!(5s-1)!] and the complete real-axis L1
summability. The same entire output kernel is obtained before choosing T.

2. The polynomial part is NOT preserved unchanged. For P(n)=n^5,
the s=1 rational product is
(n+1/2)(n+2)^2/(n+1)^3, whose polynomial quotient is 1.
All s>=2 are proper. Thus Ptilde(n)=n^5+tau^2.
This independently tests the 5s boundary threshold and the sign of
integration by parts. Higher polynomial degrees produce further finite
boundary terms; the theorem includes all of them.

3. Derivative L1 estimates cannot be obtained from an unweighted compact
kernel bound. They are instead proved by replacing k of the 5s positive
Laplace factors by delta-j exp(-jt), keeping at least one factor
undifferentiated. The restriction k<=5s-1 is explicit. The exceptional
finitely many s for a given P are handled separately, not passed through
an invalid general derivative bound.

4. Treating each numerator factor by a fixed norm 3/2 would still give
an exponential-in-s bound, but it conceals the useful positive-axis
structure. The exact product bound is O(s^(1/2)); the full denominator
norm is s!/((2s)!)^3. No unknown 2^s remainder is dropped.

5. Entire K does NOT imply a convergent full Laplace integral. This is
a nonvacuous concern: take K(t)=exp(t^2) and
c_n=integral_0^(n/4) exp(-nt+t^2)dt.
For a fixed T and n>=4T the error after cutoff T is bounded by
(2/n)exp(T^2)exp(-nT), because the derivative of -nt+t^2 is at most
-n/2 up to n/4. Thus c is in the strong class with P=0 and this
ENTIRE K, although integral_0^infinity exp(-nt)K(t)dt diverges for
every n. The closure proof still applies: it uses only finite
K integrals and global L1 bounds for R_s/H_s, never for K.

6. Strongly flat sequences do not accumulate a missing tail. For example
epsilon_n=exp(-n^2), P=K=0 gives an output with Ptilde=Ktilde=0.
For every fixed T, estimate (15) and summability (8) retain an
O_T(exp(-Tn)) output error. The actual infinite sum is still present.

7. Every shifted epsilon is bounded by the same C_T once n>=N_T,
since n+2s>=n. A threshold depending on s is neither needed nor used.
Finite input heads cannot enter a sufficiently large output index,
because all shifts are upward.

8. The positive-real convolution tail is cut at u+v=T, not at u=T
alone. Formula (14) retains the entire complementary region and gives
the desired exp(-nT), with its full T-dependent K bound. This is the
step that closes the fixed-cutoff error for the infinite sum.

9. On complex compact sets, exp(-2sz) can grow as exp(2sR).
The bound explicitly includes that factor. Together with the possible
growth of R_s it is still beaten by the two factorials. No positivity
of complex convolutions is assumed.

10. The result is for fixed tau, including complex tau. There is no
uniformity as tau or the polynomial degree grows. It does not assert
strong Mellin membership of the actual Bessel data, full source operator
closure, a nonzero joint endpoint germ, or signed growth of actual Psi1.
The original physical alternatives remain open.

These attacks did not identify a counterexample to the stated closure.
They explain why weaker finite-s or formal-asymptotic arguments alone
would not establish it. This remains an AUTHOR proof candidate pending
independent fresh review.

