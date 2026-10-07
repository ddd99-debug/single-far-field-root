# V2 complete additional proof

This proof depends on the complete, preserved V1 proof, not on any verdict.
All newly claimed bounds are proved here. The definitions are in STATEMENT.md.

## 1. Growing finite head on the punctured sector

First fix an integer q>=1, an order nu with v=Re nu>=S,
|Im nu|<=T v and dist(nu,integers)>=1/4. Assume q<=m(v)=floor(v/2).
The exact identity V1(4) expresses W as F_- minus one connection term.
The first q terms of F_- are exactly P_q. In the head q<=k<m(v),
every denominator factor has modulus at least v/2, exactly as in V1(11).
Consequently

    sum_(k=q)^(m(v)-1) |z^k/[k! product_(j=1)^k(nu-j)]|
       <=sum_(k>=q)(2Z/v)^k/k!
       <=exp(2Z/v)(2Z/v)^q/q!=B_q(v).                   (A1)

The inequality is valid also at q=m(v): the actual head then is empty,
and the displayed positive upper bound remains valid. The COMPLETE infinite
tail k>=m(v) has its original V1(11) bound L(v); it is not replaced by
the coarser exp(-v/4). The connection term has exactly the V1(14) bound
D(v), again without weakening it to exp(-v/4). Hence

    |W-P_q|<=B_q(v)+L(v)+D(v)                            (A2)

on this punctured sector. All series were absolutely bounded before this
decomposition. No cancellation in an unbounded collection of pole terms
near integer nu has been assumed.

## 2. Monotonic bounds needed on an integer circle

For fixed q>=1, B_q(v) is decreasing for v>0. This follows directly
from differentiating its logarithm:

    (log B_q)'=-2Z/v^2-q/v<0.

The function L(v), with m(v)=floor(v/2), is nonincreasing on v>=S.
Within each interval on which m is constant this is immediate from v^(-m).
At a jump where m changes from n-1 to n and v=2n, the ratio of the
new value to the left limiting value is

    (2Z/v)/n = Z/n^2 <=1.                                (A3)

Indeed 2Z/v<=1/8 on this domain and n>=1. Thus there are only downward
jumps, and monotonicity holds globally, including the endpoints.

Finally the logarithmic derivative of D(v) is

    -Z/(v+1)^2+1/v+log K0-2log v-2.                     (A4)

Since v>=4sqrt(K0), log K0-2log v<=-log16; and v>=16.
Thus (A4)<0. Every one of the three right-hand terms in (A2) is therefore
bounded above by its value at any smaller real u>=S, keeping q fixed.

## 3. Filling the positive integer disks with a fixed q

Let now s=Re nu>=S+1/2, |Im nu|<=T s and u=s-1/2, and choose any
integer q with 1<=q<=floor(u/2). If the point is outside the disks
|nu-N|<1/4, (A2) and Section 2 already prove (V2.1).

Otherwise fix its disk center N. Every boundary point zeta has

    v=Re zeta>=u>=S,
    |Im zeta|<=1/4<=T v,
    dist(zeta,integers)=1/4,
    m(v)>=floor(u/2)>=q.                                 (A5)

Thus (A2) applies at every boundary point with this SAME q. The complete
G and K are holomorphic on the disk, as proved directly in V1 Section 1.
P_q is a finite rational function with possible poles only at 1,...,q-1.
Those poles do not touch this disk. For example q-1<=u/2-1, whereas
every point of the disk has real part at least u; and u>=S>0.
Therefore W-P_q is holomorphic on a neighborhood of the closed disk.

Section 2 bounds every boundary value by B_q(u)+L(u)+D(u).
The maximum-modulus principle gives that same bound at nu, including at
the integer center. This proves (V2.1) for all the quantified q.
We did not differentiate a q(nu) or assume it analytic. We fixed q for each
application, and then quantified over all the integers allowed at the
evaluation point. This is why the result permits growing q without creating
a discontinuous function inside a maximum-modulus argument.

## 4. An explicit superexponential remainder at q=floor(u/2)

Assume u>=U as defined in the statement and write m=floor(u/2).
We have m>=u/2-1 and m>=u/4, since u>=16. The elementary integral
estimate for log(m!) gives

    m! >= (m/e)^m.

For completeness sum_(j=1)^m log j>=integral_1^m log x dx
=m log m-m+1>=m log m-m, because log is increasing. Thus

    (2Z/u)^m/m! <= (2eZ/(u m))^m <=(8eZ/u^2)^m.

The threshold u>=(8eZ)^2 implies 8eZ<=sqrt u. Consequently

    log L(u)<=4Z-(3/2)m log u
             <=4Z-(3u/4-3/2)log u.                     (A6)

The conditions u>=16 and u>=32Z imply

    (u/4-3/2)log u >= (u/8)log u >=u/8>=4Z.

Here log u>=1. It follows from (A6) that

    L(u)<=exp[-(u/2)log u].                             (A7)

For q=m, B_m(u)<=L(u), since 2Z/u<=4Z for u>=1/2; all their other
factors coincide. For the connection term use u>=K0, so K0/u^2<=1/u.
The logarithm of its prefactor is at most 3u/8 by V1(15), because u>=S.
Hence

    log D(u)<=-u log u+3u/8<=-(u/2)log u                 (A8)

for u>=16. Combining (A7), (A8), and B_m<=L yields the factor3 in
(V2.2). These bounds are explicit and hold after the integer-disk filling;
no asymptotic interpolation or finite numerical evidence is used.

The cutoff m grows linearly with Re nu, and P_m remains a rational sum
in the inverse falling factors nu-1,nu-2,... . Converting that sum into
ordinary inverse powers, or controlling derivatives of a moving cutoff,
would require additional statements and is not part of this proof.

## 5. The J estimate for arbitrary truncation

In Re nu>=0, V1 Section 2 bounds the absolute value of the kth exact
normalized J term by tau^k/k! for every k>=0. Summing only k>=q,
and using (q+j)!>=q!j!, proves (V2.3) for each integer q>=1. No
denominator becomes small in that half-plane, and no integer disk filling
is necessary for this J statement.

## Scope

This additional foundation theorem does not promote the actual M02 sequence
to an analytic function of complex order or solve its nonlocal recurrence.
It does not control any separate angular combinatorics, mixed-order sums,
or the cancellation in the actual signed source. Those remain independent
obligations. V1's vertical-line counterexample remains valid and unchanged.
