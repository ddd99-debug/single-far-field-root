# Full mixed-error transfer for the local recurrence approximants

New root author candidate, NOT_FRESH_VERIFIED. This is an actual integer
approximation and error theorem, not a signed lower bound or a physical
obstacle result. The complete earlier proofs named below must accompany a
fresh review; their acceptance records are not premises.

## 1. Abstract product estimate with the necessary gap

For an entire function f(w)=sum f_m w^m define

    ||f||_s = sum_(m>=0) m! |f_m|/s^m,  s>0.

The value may be infinite. Suppose R>0, C>0, A is a nonnegative integer,
and an entire F satisfies

    |F_q| <= C R^q(q+1)^A/q!,  q>=0.                    (1)

For every entire e and s>R,

    ||F e||_s <= C [s/(s-R)]^(A+1)
                   sum_(m>=0) |e_m|(m+A)!/(s-R)^m.    (2)

This is an inequality in the extended nonnegative reals; finiteness of its
right side implies the claimed finite norm. It does not assert that the
same-s norm is a Banach algebra. To prove it, take absolute Taylor products
and use Tonelli. For t=R/s<1,

    sum_(q>=0) (q+m)! (q+1)^A t^q/q!
      <= sum_(q>=0) (q+m+A)! t^q/q!
       = (m+A)!/(1-t)^(m+A+1).

The inequality holds because every factor q+m+h, 1<=h<=A, is at least
q+1. The last identity follows by differentiating the geometric series
m+A times. Substitution gives (2), including A=0. Reflections do not
change these absolute norms. A fixed derivative of F still satisfies (1)
after enlarging A and C, with the SAME R.

## 2. Linear images of a retained-head error

Let L>=2 and let e_l be a sequence with

    e_l=0 (l<L),   |e_l|<=C_c exp(-c l^2 log l) (l>=L),           (3)

where c>0 and C_c do not depend on L. Consider a fixed finite collection
of linear maps of these sequences. Each map is a diagonal multiplier or
an upper-tail map z_n=sum_(l>=n) K_(n,l)e_l, where

    |K_(n,l)|<=C D^l(l+1)^q,  l>=n,                              (4)

with fixed constants; setting some entries to zero includes parity tails
and diagonal maps. A fixed finite composition also has this form after
increasing constants, D and q. Indeed an intermediate index has at most
l+1 choices and every factor at an index <=l is bounded by a constant
times max(1,D)^l(l+1)^q. Complex conjugation and real/imaginary projection
can also be included by taking absolute values; linearity over R is enough.

For a fixed nonnegative derivative order h, let

    Z(w)=sum_(n>=0) z_n S_n^(h)(w),
    S_n(w)=i^(-n)P_n(iw),

or replace S_n by P_n or w^n. All these series define entire functions.
For any fixed nonnegative integer A and C_g>0, put

    B_(A,g)(Z)=sum_(m>=0) |[w^m]Z|(m+A)!/g^m.

For every 0<c'<c, all sufficiently large integers N, and
L=floor(N^(1/3)), one has, uniformly for g^(-1)<=C_g N and 0<g<=1,

    B_(A,g)(Z) <= C exp(-c' L^2 log L).                          (5)

Constants may depend on the fixed maps and c,c',A,h,C_g but not on N,L.
The coefficients below degree L need not vanish after angular expansion.
Equation (5) includes their leakage, rather than deleting it.

Here is a direct proof. Rodrigues' formula shows that the sum of the
absolute coefficients of P_n, and hence of S_n, is at most C_0^n for a
fixed C_0>1. This bound also follows from the three-term recurrence on
the unit circle by induction, with e.g. C_0=3. A derivative of order h
multiplies the absolute coefficient sum by at most (n+1)^h. For 0<g<=1,

    B_(A,g)(S_n^(h))
        <= C_0^n (n+1)^h (n+A)! g^(-n).

Use (4), interchange nonnegative sums, and sum over 0<=n<=l. Increasing
fixed constants bounds the result by

    C sum_(l>=L) D_0^l(l+1)^Q (l+A)! g^(-l)
                                      exp(-c l^2 log l).        (6)

Since N<(L+1)^3<=8L^3 and l>=L, log(g^(-1))<=3log l+O(1).
The logarithm of the other positive factor in (6) is therefore at most
4l log l+O(l+log(l+1)), with fixed constants. For any c'' between c'
and c, all summands beyond a fixed L are at most exp(-c'' l^2 log l).
Their successive ratio tends to zero and is at most 1/2 for large L.
The whole sum is at most 2 exp(-c'' L^2 log L), which implies (5).
This also proves absolute convergence and all fixed derivatives used here.

## 3. Actual local approximant, with exact forcing and retained low degrees

Use the actual first-mode system in complex_order blueprint Lemma4:

    -p_(l-2)x_(l-2)+(1-t_(l-2)+p_l)x_l+t_l x_(l+2)=F_l,
    F_l=f_(l-2)-f_l,  x_0=x_1=0.                               (7)

The functions p,t,f, the specified first two roots a,b of j_1, and the
coefficient-one plane forcing are exactly those in that lemma. Its full
finite inverse certificate and tail proof establish boundedness of x and
the PT bounds in root_local_parametrix/PROOF.md. Write D_l=1-t_(l-2)+p_l
and use the EXACT normalized loads F_l/D_l and neighbors
p_(l-2)/D_l, -t_l/D_l in that proof's path polynomial P_M(l).

For every sufficiently large N put L=floor(N^(1/3))>=260 and define

    x^[N]_l = x_l                         for l<L,
    x^[N]_l = P_floor(l/4)(l)              for l>=L.             (8)

Every high-degree value is a finite expression in the actual coefficients
and forcing. The only unknown actual solution values retained in (8)
are the finitely many x_l with l<L. This definition does not assert that
those head values have a closed form, nor supply their exact numerical
values. The complete finite-path theorem gives, for EVERY c<1/4,

    x_l-x^[N]_l=0 (l<L),
    |x_l-x^[N]_l|<=C_c exp(-c l^2 log l) (l>=L),                (9)

where C_c is independent of N. This is the same actual fixed operator
and forcing; a real-radial forcing replacement is not made.

All uses of floor(l/4) here are at integer l. Neither (8) nor (9) claims
a holomorphic complex-degree interpolation or a holomorphic moving cutoff.
The construction is an infinite sequence of finite expressions, not a
finite-mode approximation and not yet a practical algorithm for large N.

For r=a,b set X_l(r)=h_l(r)x_l/h_l(a) and i^l X_l=U_l+iV_l.
Define U^[N],V^[N] by the same formulas using x^[N]. Define T^[N] by
the exact formula (21) in complex_order Lemma5, replacing U,V by
U^[N],V^[N] and keeping ALL original radial coefficients and the plane term:

    T_n=-2n(n-1)sigma_n U_n-(2n+1)j_n sigma_n
      +2(2n+1)sum_(s>=1)(-1)^s
        [(zeta_(n+2s)-zeta_n)V_(n+2s)
                          +(sigma_(n+2s)+sigma_n)U_(n+2s)],
    sigma_n=1/(r^2|h_n|^2), zeta_n=Re(h_n'/h_n).               (10)

The errors V-V^[N] and T-T^[N] are maps of (9) satisfying (4).
For completeness, the positive-real radial bounds (13) in that blueprint
give |h_l(r)/h_l(a)|<=CD^l at the two fixed radii. The finite Hankel
recurrence h_l'=l h_l/r-h_(l+1) and those same estimates give
|zeta_l|<=C(l+1); also sigma_l is bounded, since |h_l|>=1/r.
Thus every local or upper-tail coefficient in (10), after transport,
is bounded by CD^l(l+1)^q with constants independent of n<=l and N.
The plane term is identical and cancels in the error. Absolute tails
converge. Consequently (5) holds for the full Taylor functions

    e_V=F_V-F_(V^[N]),  e_T=F_T-F_(T^[N]),
    F_Z=sum_l Z_l S_l,

and their fixed derivatives, at both radii. All internal angular shells
are included in this statement.

## 4. Sharp geometric rates for the retained large comparison factors

Let U^0,D^0 be exactly the comparison sequences in complex_order Lemma4,
including their defined finite heads. Put gamma_r=b^2/r, so gamma_a=beta
and gamma_b=b. There are C>0 and a nonnegative integer A, independent of
q, such that for r=a,b, Z=U^0,D^0, and every fixed derivative needed below,

    |[w^q]F_Z^(h)| <= C gamma_r^q(q+1)^A/q!.                  (11)

This needs the specific rate gamma_r, rather than an unspecified larger
type. We give the rate argument. The exact normalized radial formulas
and their real-order estimates in complex_order Theorem2 give

    |j_l(r)|<=C r^l/(2l+1)!!,
    c B_l/r^(l+1)<=|y_l(r)|<=C B_l/r^(l+1),
    B_l=(2l-1)!!,

for all sufficiently large real integer l and r=a,b. Quotient differences
Q_(l+2)-Q_l have modulus at least c alpha^(l+1), where alpha=a/b;
this is Lemma4's high-degree inequality, not a low-degree divisor claim.
Therefore the exact comparison H_l=j_l(b)-Q_l j_l(a) satisfies
|H_l|<=C b^l/(2l+1)!!. Its formula for f^0 gives
|f^0_l|<=C beta^l/(2l+1)!!. The two fixed shifts in x^0_l=f^0_(l-2)-f^0_l
and transport by y_l(r)/y_l(a) then imply

    |U^0_l(r)|<=C(l+1)^a0 gamma_r^l/B_l                     (12)

for some integer a0. Fixed shifts only add polynomial factors, not a
change to gamma_r. All excluded finitely many terms can be absorbed.

In D^0's exact formula (15), the plane contribution (2l+1)/(r^2y_l(r))
has the same bound, since r<=gamma_r. The recurrence for y gives
|lambda^0_l|=|y_l'/y_l|<=C(l+1). Its differences are at most C(l+s+1).
The parity tail in (15) preserves (12), after increasing its polynomial
power: the successive ratio of gamma_r^l/B_l is gamma_r^2/[(2l+1)(2l+3)],
and all fixed polynomial weights give a uniformly summable tail. Hence
(12) holds also for D^0, with a possibly larger exponent.

Now use the EXACT angular coefficient identity (16) of that blueprint:

    [w^q]F_Z=(B_q/q!)sum_(s>=0)(q+1/2)_s Z_(q+2s)/s!.

The convention B_0=(-1)!!=1 is used. The identity
B_(q+2s)/B_q=2^(2s)(q+1/2)_(2s) gives

    |[w^q]F_Z|
     <= C gamma_r^q/q! sum_(s>=0)
       (q+2s+1)^a0 (gamma_r^2/4)^s
                              /[s!(q+s+1/2)_s].

Since (q+s+1/2)_s>=(1/2)^s and
q+2s+1<=(q+1)(2s+1), the sum is at most C'(q+1)^a0.
The remaining exponential series with polynomial factors in s converges.
This proves (11). A fixed derivative preserves the same geometric rate
by cancellation of its factorial shift, proving the last assertion.

## 5. Full radial spectral operator and complete mismatch

The exact radial operator is Q(S_l')=Q_l S_l', Q_l=y_l(b)/y_l(a), l>=1.
Complex_order Theorem6 proves all its inner divisors nonzero and
|Q_l|<=M alpha^(l+1). Its complete divided-difference formula implies

    ||Q f||_(alpha s) <= M alpha^2 exp(s^2/5)||f||_s.           (13)

To verify the norm inequality rather than import a verdict, write its
coefficient formula (29), take absolute values and use

    |Delta_(n,j)|<=M alpha^(n+2)(1+alpha^2)^j/[(4n+10)^j j!].

After setting k=n+2j, each summand relative to k!|f_k|/s^k is at most
M alpha^2[s^2(1+alpha^2)/10]^j/j!. Sum over j and use alpha<1.
Nonnegative rearrangement proves (13), with no finite radial truncation.

Retain U^0,D^0 exactly, and put

    C_r^[N](w)={F_(V^[N])''(-w)F_(D^0)(w)
                 +F_(V^[N])''(w)F_(D^0)(-w)
                 -F_(U^0)''(-w)F_(T^[N])(w)
                 -F_(U^0)''(w)F_(T^[N])(-w)}/A_r,
    Psi^[N]=C_b^[N]-Q C_a^[N], A_r=j_1'(r).                 (14)

This definition keeps both conjugate products, every angular shell and
the whole radial operator. It is an approximant to the exact reduced
mismatch Psi^0 in complex_order Lemma5 and Theorem6. For every

                         0<kappa<1/12,

there is a finite C_kappa such that, for all sufficiently large integers N,

    ||Psi^0-Psi^[N]||_(b+1/N)
       <= C_kappa exp(-kappa N^(2/3)log N).                    (15)

Proof: at the outer radius use (2) and (11) with R=b, s=b+1/N and
gap 1/N. Each error product contains one of e_V'',e_T and one retained
large comparison factor. Equation (5) bounds the required error moment;
the prefactor in (2) grows only as a fixed power of N. At the inner
radius use R=beta=b/alpha, s=beta+1/(alpha N); its gap also satisfies
the hypotheses of (5), and alpha s=b+1/N. Apply (13), whose constant is
bounded independently of N. Add the four terms at both radii.

More quantitatively, choose 3kappa<c'<c<1/4 and apply (9) and (5).
Since L=floor(N^(1/3)), L^2 log L/(N^(2/3)log N)->1/3. The polynomial
prefactors are absorbed by the strict slack c'/3-kappa. This proves (15).
This is an estimate AFTER multiplication and the entire radial image.
No lower bound on any summand or arbitrary interpolation has been used.

## 6. Consequence for the actual complete central coefficient

Let k_N^central be the actual signed coefficient in complex_order (24)--(25).
That complete proof gives Psi^central-Psi^0 in F_3, meaning its Taylor
coefficients are bounded by C K^N/(N!)^3. Thus (15) implies, for all
sufficiently large even N and every kappa<1/12,

    |N! k_N^central - N![w^N]Psi^[N]|
       <= C_kappa b^N exp(-kappa N^(2/3)log N).                (16)

Indeed coefficient extraction from (15) contributes (b+1/N)^N<=b^N e^(1/b).
The F_3 error contributes C K^N/(N!)^2, which is smaller than the stated
right side for large N. Decrease the intermediate slack if necessary.
The same conclusion holds with the coefficient of the full original
Psi in place of the central coefficient, since its overflow is in F_3.

In particular, if on an unbounded sequence of even N one could prove

    |N![w^N]Psi^[N]| >= b^N exp(-C N^(1/3)),                  (17)

then the actual central limsup of |N!k_N^central|^(1/N) would be at least b.
This conditional transfer follows from (16) and the triangle inequality.
Equation (17) has NOT been proved, numerically certified or assumed true.
No bound on the sum of absolute individual amplitude errors is claimed;
(16) is the complete resulting coefficient error and suffices for transfer.

## 7. Counterattacks and unresolved implication

The finite head must be retained: deleting it produces errors at fixed
degrees that can be multiplied by a factor of positive type and violate
(15). The normalized forcing must be exact. Keeping only a factorial
upper bound or the real-radial comparison does not give (9). The gap in
(2) must be positive, and (11) must have the precise rates b and beta;
an unspecified larger geometric constant would overwhelm (16).

The cutoff (8) varies with the output N, and its high-degree path depth
varies with the integer l. No contour estimate or interpolation uniqueness
is inferred. Low Taylor degrees leaking from high Legendre degrees are
explicitly covered by (6). The spectral action (13) includes all indices,
so replacing it by dilation is neither required nor permitted here.

The new first unresolved implication for this auxiliary approach is an
actual signed lower bound such as (17) for the completely defined
approximant, including its retained head and all operations in (14).
The theorem supplies a sufficient full error bound; it does not prove
that the proposed approximation is easier to analyze, that its coefficient
is nonzero, or that cancellations cannot destroy the desired bound.
Even a future positive-type result would only obstruct this particular
auxiliary quadratic continuation, not settle either original obstacle
alternative. No Lean compile, numerical certificate or fresh verdict is
claimed in this author proof.
