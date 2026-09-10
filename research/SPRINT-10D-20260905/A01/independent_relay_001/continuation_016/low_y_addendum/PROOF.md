# Complete proof and exact finite certificate interpretation

The notation is that of STATEMENT.md. The source is frozen locally in
snapshot/certify_blocks.py: 8666 bytes, SHA256
6b87f6a3826d6c89ca4783126378da1800156d758f099dda9c1921a654f0cf94.
No call to its main function, block inversion, file writer or verifier is made.
The executable low_y_check.py imports its guarded definitions unchanged and
calls only root_interval and bessel for the finite check.

## 1. Exact root intervals and their designation

The two rational left endpoints used by the current source are

    a0 = 4.4934094579090641753078809272803220822155838722900408028958239619269503
    b0 = 7.7252518369377071641950689330629866263781593046107911866493282167296450.

Each upper endpoint is larger by 10^-70. The full output records strict
opposite signs of f(r)=sin(r)-r cos(r) at the endpoints of each interval,
using the inclusive rational arithmetic and trigonometric remainders below.
Thus continuity supplies a zero inside each interval.

These are exactly the designated first two positive zeros of j1.
For a fully rational check of the branch placement, the checker bounds
pi between 31/10 and 16/5. Indeed atan(1/2)+atan(1/3)=pi/4 by the tangent
addition formula and the fact that both angles are positive with sum below
pi/2. For 0<x<1 the alternating sums of x-x³/3+x⁵/5-... with 8 and 9
terms respectively give a lower and upper bound for atan(x). This follows
also by integrating the finite geometric expansion of 1/(1+x²), whose
remainder has the required sign. The exact rational sums used in the output
satisfy 31/10 < four times the lower sum < four times the upper sum < 16/5.

The rational root intervals then lie respectively inside (pi,3pi/2) and
(2pi,5pi/2): it is enough to use the above coarse rational pi bounds, and
all four resulting rational comparisons are checked explicitly.
On each interval (n pi,n pi+pi/2), n>=1, tan(r)-r increases strictly from a
negative value to positive infinity, since its derivative is tan²(r)>0
except at the left endpoint. There is exactly one zero. On (0,pi/2) that
function is strictly positive, and on each intervening negative-tangent
branch it has no positive zero. At a pole of tangent the original f is
sin(r)=+1 or -1, so it does not vanish. Hence the two isolated roots are
exactly a and b; in particular 0<a<b<8.

## 2. Why the finite real interval calculation is inclusive

The scale is the exact integer Q=10^110. An interval [L,H] denotes the
closed real interval [L/Q,H/Q]; its endpoints are arbitrary-precision
integers. Converting a rational uses floor for the lower endpoint and
ceiling for the upper. Addition and negation are exact. Multiplication
takes the minimum and maximum of all four endpoint products, then divides
by Q with floor/ceiling. Division first rejects an interval containing
zero, reduces negative denominator intervals by sign reversal, and encloses
all four endpoint quotients with the corresponding integer floor/ceiling.
A continuous quotient over a rectangle with positive denominator attains
its extrema at these corners. These rules therefore contain every exact
pointwise result. Repeated occurrences of the same variable may widen an
interval, but cannot make the enclosure exclude a true value.

The method mag returns the exact maximum of the absolute endpoint values.
It is used as an upper bound, not as an assertion that the absolute value
of every enclosed number equals that maximum. In particular widen uses
only the computed upper endpoint of its nonnegative remainder bound.

The trigonometric routine retains the sine series through r^361/361!
and the cosine series through r^360/360!. For |r|<=8, the absolute first
omitted sine term is at most the absolute retained last term times
64/(362*363), and the cosine counterpart uses 64/(361*362).
Every subsequent term ratio is less than 1/2. Twice the first omitted
absolute term is consequently a valid bound for the entire remaining
tail. Every quantity in this bound is itself rounded outward. The routine
therefore encloses sin(r),cos(r) uniformly over each whole root interval.

It then computes exactly the defining formulas for y0,y1 by inclusive
division by the positive root interval and its square, and applies

    y_(l+1)=(2l+1)y_l/r-y_(l-1)

through l=127. Induction on l proves that every resulting interval encloses
the true y_l at the isolated exact root. The same routine computes j_l
intervals as well; those intervals are unused in the finite nonvanishing
test. Its assignment j1=0 uses the root defining equality and does not
alter the already separately computed y recurrence.

The complete raw output LOW_Y_OUTPUT.json stores BOTH endpoints for all
126 degrees at each of the two root intervals, their strict signs and
certified distances from zero. It also records root endpoint f intervals,
source/code hashes, exact scale and interpreter identity. The actual run
f9150a exited 0 and found all 252 intervals separated from zero.

At a, the degree-2 interval is positive and every degree 3,...,127 interval
is negative. At b, exactly degrees 3,4,5 in the checked range are positive;
degree 2 and every degree 6,...,127 are negative. The minimum certified
absolute distances over the finite ranges exceed, respectively, the
rational floors 103873/1000000 and 3407/100000. The exact (larger) rational
minima and every underlying integer endpoint are retained, so the displayed
finite lower bounds can be checked by integer comparison alone.

This proves only the stated finite range. The next argument is independent
of how many additional finite degrees could be computed.

## 3. Analytic nonvanishing and negativity for every l>=128

Write B_l=(2l-1)!! and h_l=j_l+i y_l on the positive real axis.
The regular series is

    j_l(r) = r^l sum_(m>=0) (-r²/2)^m/[m!(2l+2m+1)!!].

Termwise absolute values bound each successive odd denominator below by
2l+3 and give

    |j_l(r)| <= r^l/(2l+1)!! exp(r²/[2(2l+3)]).        (A)

For completeness the outgoing function has the exact finite formula

    h_l(r)=(-i)^(l+1)e^(ir)/r
           sum_(v=0)^l (l+v)!/[v!(l-v)!] (i/(2r))^v.

It follows by checking l=0,1 and the same adjacent-degree recurrence.
The regular series also satisfies that recurrence by comparing its
coefficients; thus these normalizations agree with j_l+i y_l.

The positive modulus identity is

    |r h_l(r)|² = sum_(m=0)^l A_m r^(-2m),
    A_m=(l+m)!/(l-m)! * (2m)!/[m!² 2^(2m)].           (B)

Here is a direct verification. The finite formula makes |r h_l|² a
polynomial in r^-2 with constant term 1: odd powers cancel in the product
with the complex conjugate. Set L=l(l+1) and w=r h_l.
Then w''+(1-L/r²)w=0. Differentiating K=|w|² gives

    K'''+4(1-L/r²)K'+4L K/r³=0.

Substitution of K=sum A_m r^(-2m) gives A0=1 and

    A_(m+1)=(2m+1)[L-m(m+1)]A_m/[2(m+1)],

which is precisely (B). Every coefficient in the allowed range is
positive, and A_l=B_l². In particular

    |h_l(r)| >= B_l/r^(l+1) > 0.                     (C)

For 0<r<=8 and l>=128 the exponent in (A) is less than 1/2.
The elementary inequality exp(1/2)<2 follows by comparing its series
with sum_(n>=0)(1/2)^n=2, strictly at n=2.
Combining (A),(C) gives the uniform bound

    |j_l(r)|/|h_l(r)| < E_l,
    E_l=2*8^(2l+1)/[(2l-1)!!(2l+1)!!].

The checker verifies the exact rational inequalities
E128<10^-100 and

    E_(l+1)/E_l=64/[(2l+1)(2l+3)]
              <=64/(257*259)<1/1000  (l>=128).

The ratio decreases with l. Hence E_l<1 for EVERY l>=128.
Since j_l,y_l are real on the positive real axis,

    y_l(r)² = |h_l(r)|²-j_l(r)²
             > (1-E_l²)|h_l(r)|² > 0.

Thus y_l never vanishes anywhere in the entire interval 0<r<=8 for
these degrees. Its defining recurrence gives
y_l(r)=-B_l r^(-l-1)(1+O(r²)) as r tends to zero from above:
the leading term follows directly from y0,y1 and induction, and the
subtracted lower-degree term has a pole of lower order.
It is therefore negative near zero. Continuity and the absence of zeros
make it negative throughout 0<r<=8. This applies in particular at a,b.

Combining this all-degree tail with Section 2 proves every nonvanishing
and sign assertion in STATEMENT.md. No asymptotic sign is imposed on the
finite low degrees. In particular Q_l<0 for l=2,3,4,5 and Q_l>0 for l>=6.

## 4. The exact denominator of Proposition 6, equation (35)

The missing low-degree definition is now justified: y_l(a)!=0, so
Q_l=y_l(b)/y_l(a) is defined for every l>=2. Algebra then gives

    j_l(b)-Q_l j_l(a)
      = [y_l(a)j_l(b)-y_l(b)j_l(a)]/y_l(a)
      = D_l/y_l(a).                                  (D)

We also record why D_l is nonzero, without using an inverse-uniqueness
theorem. Set z(r)=r j1(r) on (a,b). Because a,b are consecutive zeros,
z is nonzero inside and zero at the two endpoints. It solves
-z''+2z/r²=z. For real f in C_c^infinity(a,b), integration by parts gives

    integral (|f'|²+(2/r²-1)|f|²)
       = integral z² |(f/z)'|² >=0.

Only compactly supported f is used on the right, so no endpoint division
is made. The left quadratic form extends continuously to H1_0(a,b);
density retains its nonnegativity there. For l>=2 the larger form with
2 replaced by l(l+1) is at least

    [l(l+1)-2] b^-2 integral |f|² >0

for any nonzero real f in H1_0(a,b).

If D_l=0, the real function
v(r)=r[y_l(a)j_l(r)-j_l(a)y_l(r)]
would vanish at both a,b and solve
-v''+l(l+1)v/r²=v. It is not identically zero: j_l,y_l have Wronskian
j_l y_l'-j_l' y_l=1/r², obtained from the radial equation and the
l=0 normalizations (or by the adjacent-degree recurrence).
This smooth function belongs to H1_0(a,b). Multiplying its equation by
v and integrating makes the larger quadratic form zero, contradicting
strict positivity. Therefore D_l!=0, and (D) is a nonzero denominator.

Dividing the usual two-by-two scalar formula by y_l(a) yields (35) in
every degree l>=2. This is a finite-degree algebraic legitimacy result.
It does not show that any actual source satisfies QTAIL, or justify
summing arbitrary resulting outgoing coefficients. Proposition 6's
function Phi starts at l=128; the present addendum supplies the explicit
low-degree nonvanishing behind its all-l>=2 displayed formula without
changing that tail definition, bound or source.

