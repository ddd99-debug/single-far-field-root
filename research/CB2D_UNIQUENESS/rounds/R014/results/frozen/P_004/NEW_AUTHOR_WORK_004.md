# NEW_AUTHOR_WORK — full pure-band cancellation after constant acceleration

P004, 2026-10-20 UTC, written after FIRST_REPORT_004 was frozen at
2026-10-20T16:59:57.5892734Z, hash
`9a25cafce21c764be0a0d48e975330a05070c21ff0656a2f4322756b3b6497fa`.
Same P identity. This is a new scoped P derivation, not a correction
needed by MAIN003 and not a nonauthor acceptance of this addition.
It has received **no independent check**.

## Statement

Use the two actual coefficient-one plane-wave disk fields of normalized
radii 2 and 6, at the unchanged original k,d after scaling and rotation.
Let
\[
 h=A\cos N\theta+B\sin N\theta,\quad
 g=C\cos N\theta+D\sin N\theta,\quad N\ge256,
\]
\(S_2=A^2+B^2,\ S_6=C^2+D^2,\ S=S_2+S_6\).
For each fixed finite rho>=1 define the complete far-field norm
\[
 \|f\|_{\mathcal A_\rho}=\sum_{n\in\mathbb Z}\rho^{|n|}|f_n|.
 \tag{A1}
\]
There is a finite explicit series-defined constant K_rho, depending
only on rho and these actual disk fields, such that the **same unique
real constant accelerations** a,c in MAIN003 (7.4) satisfy
\[
 \left\|D^2\mathcal R[(h,g)^2]+a\,DF_2(1)-c\,DF_6(1)
 \right\|_{\mathcal A_\rho}\le K_\rho\,S/N.
 \tag{A2}
\]
Their compensated mean is exactly zero, and
\[
 \left|a+\frac{N-\tfrac12}{2}S_2\right|
 +\left|c+\frac{N-\tfrac12}{6}S_6\right|
 \le K_{\rm acc}\,S/N
 \tag{A3}
\]
for a fixed finite constant given below.

Thus their action cancels the leading O(N) response as a **whole
far-field function**, not only in its mean. (A2) does not assert zero
remaining output, a solution of the base residual, or a nonlinear
root. In particular it supplies no lower bound on the remaining
response and no inverse estimate in a data space with factorial
weights.

## Dependencies and exact scope

MAIN003 at SHA256
`0b3ed383c7c935bfa4e1fc70eb305f4e2a6fbeb0614dd13e684201c38c873939`,
specifically actual source/multiplier (1.1)–(1.2), Hessian (4.1)–(4.2),
large-order bound (5.6)–(5.8), and determinant (7.3)–(7.4).
These were independently reconstructed in MAIN003_RECONSTRUCTION_004.
C001 §9, whole-file hash
`d000d1b71b036c2209a6a8acaafc826dd04ed9d85946391c09559788e950bf09`,
supplies actual local twice differentiability.

Only the already checked identities
\[
 q_{r,n}=-2i\,i^n/(\pi rH_n(r)),\quad
 \beta_{r,n}=-4i(-i)^n/H_n(r),\quad
 \lambda_{r,n}=H_n'(r)/H_n(r)
 \tag{A4}
\]
are used. No additional incident wave, free complex boundary control,
annular inverse or deletion of a normal zero is introduced.
All sums below extend over all integer field modes.

## Proof: complete coefficient identity

Fix r=2 or 6, set S_r=A^2+B^2 for its two real amplitudes, and
write u=(A-iB)/2, so |u|^2=S_r/4. Direct multiplication in the
actual Hessian gives its boundary source at output index n:
\[
 Z_{r,n}=
 \frac{S_r}{2}(\lambda_{n-N}+\lambda_{n+N}+1/r)q_n
 +u^2(2\lambda_{n-N}+1/r)q_{n-2N}
 +\bar u^2(2\lambda_{n+N}+1/r)q_{n+2N}.
 \tag{A5}
\]
This is an exact full-function identity. In particular no high q mode
has been discarded.

Choose first the approximate real acceleration
\[
 a_r^0=-(N-\tfrac12)S_r/r.
 \tag{A6}
\]
Since DF_r(1)=-B_r q_r, the complete accelerated response has
coefficients beta_{r,n} times
\[
 \frac{S_r}{2}(\lambda_{n-N}+\lambda_{n+N}+2N/r)q_n
 +u^2(2\lambda_{n-N}+1/r)q_{n-2N}
 +\bar u^2(2\lambda_{n+N}+1/r)q_{n+2N}.
 \tag{A7}
\]
The acceleration sign in (A7) is from Z-a_r^0 q, not Z+a_r^0 q.

## Explicit finite constants

Set \(p_{r,n}=|\beta_{r,n}|=4/|H_n(r)|\) and let
\[
 L_r=\max\left\{1/r+r,\
 \max_{0\le m\le127}\frac{|\lambda_{r,m}|}{1+m}\right\}.
 \tag{A8}
\]
Every denominator is nonzero. For |m|>=128, the checked recurrence
and Hankel-ratio bound give
\[
 \lambda_{r,m}=-|m|/r+\eta_{r,m},\quad
 |\eta_{r,m}|\le r/(|m|-1),\quad
 |\lambda_{r,m}|\le L_r(1+|m|).
 \tag{A9}
\]
The last inequality holds at all integers by (A8) and parity.

Define complete, nonnegative sums
\[
 M_{r,\rho,j}=\sum_n\rho^{|n|}(1+|n|)^j p_{r,n}|q_{r,n}|,
 \quad j=0,2,
\]
\[
 P_{r,\rho,2}=\sum_n\rho^{|n|}(1+|n|)^2p_{r,n},\qquad
 Q_{r,2}=\sum_n(1+|n|)^2|q_{r,n}|.
 \tag{A10}
\]
All are finite by the reciprocal-Hankel factorial bound for the actual
q and beta, including the finitely many low orders. This also proves
absolute convergence of every series used here for every fixed rho.
The constants are specified by actual data, not by a field truncation.
They can be enclosed by a finite exact part and the same proved
factorial tails; no such numerical enclosure is claimed in this file.

Put
\[
 C_{r,\rho}=
 3r M_{r,\rho,0}
 +2(3L_r+2/r)M_{r,\rho,2}
 +\frac{2L_r+1/r}{4}P_{r,\rho,2}Q_{r,2}.
 \tag{A11}
\]

## Bound the diagonal term of (A7)

When |n|<=N/2, both |n±N|>=128, and
|n-N|+|n+N|=2N. Hence the large principal terms in (A9)
cancel *exactly*. The modulus of the diagonal factor in (A7) is
at most
\[
 \frac{S_r}{2}\frac{2r}{N/2-1}|q_n|
 \le \frac{3r S_r}{N}|q_n|.
 \tag{A12}
\]
After multiplication by the complete beta sequence and summation with
rho weights, this is <=3r S_r M_{r,rho,0}/N.

When |n|>N/2, write a=|n|, so N<2a. By (A8),
\[
 \tfrac12|\lambda_{n-N}+\lambda_{n+N}+2N/r|
 \le L_r(1+a+N)+N/r
 \le (3L_r+2/r)(1+a).
\]
Also \(1\le2(1+a)/N\) in this range. Thus the remaining diagonal
sum is <=\(2(3L_r+2/r)S_r M_{r,\rho,2}/N\).
This uses the full high-output tail; it does not omit it.

## Bound both shifted terms of (A7)

For the q_{n-2N} term let a=|n| and b=|n-2N|. Then
a+b>=2N and
\(|n-N|\le(a+b)/2\). Consequently
\[
 2|\lambda_{n-N}|+1/r
 \le(2L_r+1/r)(1+a+b),
\]
\[
 N(1+a+b)\le\tfrac12(1+a+b)^2
             \le\tfrac12(1+a)^2(1+b)^2.
 \tag{A13}
\]
Multiplying by rho^{|n|}p_{r,n}|q_{r,n-2N}| and summing,
the sum is bounded by
\[
 \frac{2L_r+1/r}{2N} P_{r,\rho,2}Q_{r,2}.
\]
Indeed the sum over the shifted pairs is a subset of the full
nonnegative product of the two sums. No unjustified boundedness of
inverse radial continuation or conjugated multiplication is used.
The q_{n+2N} term has the identical estimate, using b=|n+2N|.
Since |u^2|=|bar u^2|=S_r/4, their joint contribution is the
last term of (A11) times S_r/N.

Together the three regions prove the full-function estimate
\[
 \|D^2F_r(h,h)+a_r^0DF_r(1)\|_{\mathcal A_\rho}
 \le C_{r,\rho} S_r/N.
 \tag{A14}
\]
This is stronger than the angular-mean estimate but only for the
specified pure band and specified acceleration.

## Pass to the exact mean-canceling accelerations

Let \(C_\rho=C_{2,\rho}+C_{6,\rho}\),
\(a^0=-(N-\tfrac12)S_2/2\),
\(c^0=-(N-\tfrac12)S_6/6\), and
\[
 E=D^2\mathcal R[(h,g)^2]+a^0DF_2(1)-c^0DF_6(1).
\]
Then \(\|E\|_{\mathcal A_\rho}\le C_\rho S/N\).
Set d_r=[DF_r(1)]_0 and
\(\Delta=\Im(d_2\bar d_6)>0\), as in MAIN003.
There are unique real delta a, delta c with
\[
 E_0+\delta a\,d_2-\delta c\,d_6=0.
\]
The explicit solution and its cost are
\[
 \delta a=-\Im(E_0\bar d_6)/\Delta,\quad
 \delta c=-\Im(E_0\bar d_2)/\Delta,\quad
 |\delta a|+|\delta c|\le\kappa|E_0|,
 \quad \kappa=(|d_2|+|d_6|)/\Delta<3.
 \tag{A15}
\]
Using the rho=1 bound gives (A3) with
\(K_{\rm acc}=\kappa C_1\).
By uniqueness, a=a0+delta a and c=c0+delta c are exactly
MAIN003's accelerations computed from the uncompensated joint mean.

Furthermore \(\|DF_r(1)\|_{\mathcal A_\rho}=M_{r,\rho,0}\).
Therefore (A2) holds with the explicit finite constant
\[
 K_\rho=C_\rho+\kappa C_1
                   \max(M_{2,\rho,0},M_{6,\rho,0}).
 \tag{A16}
\]
This proves the statement, with an exactly zero mean and a bound on
every other coefficient simultaneously.

## Geometry, limits and first unpaid implication

The accelerations are real and O(NS). For each fixed N and amplitudes,
the paths
\[
 r_-(t)=2+t h+t^2a/2,\qquad r_+(t)=6+t g+t^2c/2
\]
are positive smooth embedded radial Jordan curves with separation >2
whenever each displacement has supremum <1. Physical displacements and
accelerations are divided by k. No fixed-F path is imposed.

In C^m, the first velocity cost can grow like N^m sqrt(S);
the mean acceleration cost grows like NS. These are real geometric
costs even though the accelerated second far-field response in (A2)
decreases. The two disks initially have different actual far fields.
Neither that residual nor the first derivative is canceled by this
calculation. No claim is made at t=1 or uniformly over nonlinear
paths to a root.

This result does not contradict MAIN003's failure of (6.6). That
estimate is about the straight graph remainder after subtracting
the first derivative. A curved path has the additional
t^2 D R(a,c)/2 term, which is precisely what performs the
cancellation here.

The first unsupported further implication would be:
small complete far-field response in a fixed A_rho norm => a
controlled real shape correction in the actual next inverse's
domain. That implication is not proved. An inverse may demand
factorial coefficient weights or a separate physical trace norm,
and (A2) cannot be passed through an unbounded inverse for free.
Nor is a multiband version asserted; its interactions require
their own calculation.

The useful construction input is specific: do not treat MAIN003's
positive pure-band mean curvature as an unavoidable O(N) cost
after low constant accelerations are permitted. Its leading full
far-field term is removable, with paid O(N) shape acceleration
and an O(1/N) complete analytic far-field remainder in every fixed
finite-width output strip. The actual mixed control and nonlinear
iteration still require separate quantitative estimates.

## Reproducibility and evidence level

Reproduce (A5) by two shifts in the exact Hessian convolution, subtract
the real acceleration (A6), and check (A12)–(A13) before summing.
All constants are the explicitly convergent series (A8)–(A11),
(A15)–(A16). No floating-point experiment, finite angular sampling,
solver, additional source, or new external theorem is used.

Evidence: NEW_AUTHOR_WORK, scoped candidate, no independent acceptance.
No U/B/N, general P, N2/X2/X0/M or whole-round conclusion is asserted.
The companion binding records the completed file's hash and time.
