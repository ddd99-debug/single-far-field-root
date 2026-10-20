# R014 coordinator 015 — extract the actual positive transfer before estimating tails

2026-10-20 UTC. AUTHOR_RESEARCH, not an independent review or a range
exclusion. This is a concrete refinement for the same 2/6 full operator,
developed while C004's range test and main004's flux attack are in flight.
No extra radius, source or physical incidence is introduced.

## 1. Why the usual comparison loses information

Use the exact notation and full sources of completed C003 and
coordinator010:

    L=(C_(bar q6) M_m M_q2 − C_q6 M_(bar m) M_(bar q2))/(2i),
    C_v=P^−1 M_v P,       m_n=3^|n| H_n(6)/H_n(2).

All formulas are for the natural complexification; they preserve the
actual real subspace. Directly bounding M_m−I after the large shifted
source multiplier charges an O(1/N) tail. Its leading term is actually a
positive real diagonal factor. It need not be paid as an error.

The following calculation makes that distinction quantitative. The
constants are deliberately coarse; no finite-block certification follows
from them alone.

## 2. Complete Hankel control of a positive diagonal

For n>=20 write, as in C003's complete integer-series proof,

    Htilde_n(r)=π(r/2)^n H_n(r)/(n−1)!
              =−i S_n(u)+R_n(r),       u=r²/4,
    S_n(u)=sum_(j=0)^(n−1) (n−j−1)! u^j/[(n−1)! j!],
    D_n=9^n/[n!(n−1)!].

At r=2,6, the bound on each real/regular-imaginary remainder from the
full Bessel series is 2(n+8)D_n. Thus

    |R_n(r)| <= 4(n+8)D_n,
    1 <= S_n(u) <= 19/10.

These inequalities retain the entire regular and logarithmic series.
They are used only at the two specified radii. They follow from C003
section7.1, which is presently undergoing R005's nonauthor check.

Let s_n=S_n(9)/S_n(1). For n>=40, quotient subtraction gives

    |m_n−s_n|
      <= (1+s_n) 4(n+8)D_n/[1−4(n+8)D_n]
      < eps_n :=16(n+8)D_n.                         (1)

The final strict inequality follows from 1+s_n<=29/10 and
4(n+8)D_n<1/100. In particular |Im m_n|<eps_n. The positive coefficients
also give

    s_n−1 >= [8/(n−1)] / [(n−1)/(n−2)]
            =8(n−2)/(n−1)² >= 7/n.

Since eps_n<1/n, Re m_n>=1+6/n>1. The C003 full-series estimate
|m_n|<2 holds for every n>=20. Thus define the exact, even real diagonal

    d_n=1                         if |n|<40,
    d_n=Re m_n                    if |n|>=40.

It satisfies 1<=d_n<2. Consequently D=M_d is boundedly invertible on
the full real L2 space, ||D^−1||<=1. This is a positive radial transfer
factor; it is not an inverse for L.

## 3. Paid discrete derivative, not just an asymptotic symbol

If a_j(n)=(n−j−1)!/[(n−1)! j!], then for 0<=j<n,

    a_j(n+1)=a_j(n)(n−j)/n.

The new j=n term in S_(n+1) is u^n/(n!)². Therefore, for u=1 or9,

    |S_n(u)−S_(n+1)(u)|
    <= u/[n(n−1)(1−u/(n−1))²] + u^n/(n!)².          (2)

To obtain the first term, the adjacent summand ratio in S_n is at most
u/(n−1), so its first-moment sum is bounded by that geometric
first-moment series. For n>=40, the right side in (2) is <17/n²
when u=9 and <2/n² when u=1. The rational prefactors after multiplication
by n² decrease with n; the factorial terms do too, with successive
ratio u/n². Thus checking these numerical constants at n=40 suffices.

Quotient subtraction, S_n(1)>=1 and S_n(9)<=19/10 imply

    |s_(n+1)−s_n| < (17+19/5)/n².

Also eps_n+eps_(n+1)<1/n²: substitute the explicit factorial formulas,
check n=40, and use their decreasing successive ratios. With (1),

    |d_(n+1)−d_n| < 32/n²        (n>=40),            (3)
    |d_l−d_j| <=32 |l−j|/J²     (|l|,|j|>=J>=40).  (4)

For (4), telescope in the absolute indices and use
||l|−|j||<=|l−j|. Both signs are retained.

These elementary rational checks are reproducible by the accompanying
`transfer_factor_015_checks.py`; they do not substitute for the proof
of the Hankel-series inequalities or establish a full operator gap.

## 4. Exact factorization and a complete high-input estimate

Define the untruncated operator with unit radial transfer,

    L0=(C_(bar q6) M_q2 − C_q6 M_(bar q2))/(2i),
    e_n=m_n−d_n.

Then the following is an exact identity, not a principal-symbol equality:

    L−L0D
      =[C_(bar q6)[D,M_q2] − C_q6[D,M_(bar q2)]]/(2i)
       +[C_(bar q6)M_e M_q2
                   −C_q6 M_(bar e) M_(bar q2)]/(2i).     (5)

For |n|>=40, |e_n|<eps_|n|; globally |e_n|<13, using C003's
complete |m_n|<12 for the finite low orders. No low order is deleted.

Let Q_(>=2J) select the two-sided input modes |j|>=2J, J>=40.
Set

    V1=sum_t |t| |q2_t|,       V0=sum_t |q2_t|,
    tau_J=sum_(|t|>=J) |q2_t|.

In the commutator matrix, split the intermediate index l at |l|=J.
For |l|>=J use (4) and the row/column convolution bound, giving
32 V1/J². For |l|<J and |j|>=2J, |l−j|>=J; the coarse
|d_l−d_j|<=4 gives at most 4 tau_J. Likewise the last line of (5)
costs at most eps_J V0+13 tau_J before multiplication by C_q6.
Young/Schur bounds hold on the complete two-sided l2 space, so

    ||(L−L0D) Q_(>=2J)||
       <= W3(q6) [32 V1/J² +17 tau_J +eps_J V0].       (6)

For the actual sources, the already supplied C003 bounds give
W3(q6)<15833, V0<4.174 and V1<=W2(q2)<25. The entire tail tau_J
is bounded by the factorial geometric bound C003(3.19) with r=2,
weight1 and first index J. Thus (6) is an explicit complete
O(J^−2) bound plus factorial errors, rather than a hidden o(1).

The price is still potentially large: its leading coarse constant is
12,666,400/J². This document does not pretend that a modest finite
truncation consequently certifies a gap. In particular it has not
controlled the finite low/high Schur complement, found a left inverse,
or paired the actual f with an exact cokernel.

## 5. Research consequence and limit

The usable input is to retain the actual positive D as part of the base
operator before bounding the compact remainder. The 1/n transfer term
has a paid sign and no inverse cost larger than one; commutation costs
one more order. This could improve a quantitative parametrix attempt.

It does NOT establish ||h||<=2||Lh||, even on the even subspace. The
full low/high interaction remains. No actual pair, whole linear
exclusion, nonlinear inverse, complete N2/X2/X0/M or original U/B/N
follows. This is author-level method work supplied for a concrete
range estimate, not a replacement for the required actual constraint.
