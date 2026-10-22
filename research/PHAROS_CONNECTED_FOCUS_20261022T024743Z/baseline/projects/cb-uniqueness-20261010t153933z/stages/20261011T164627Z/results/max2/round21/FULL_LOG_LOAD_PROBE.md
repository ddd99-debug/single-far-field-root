# The third-derivative load in the complete logarithmic boundary equation

Author max2, round21 continuation after the terminal review and release.
AUTHOR PROOF ATTEMPT, UNVERIFIED, NOT SUBMITTED. No second submission is
authorized. The only new accepted fact in this round is 3a277d1db76a1842.
This file is separate from its frozen statement, proof and receipt.

This is an attempt to settle the remaining assigned estimate by locating
the exact term that defeats the direct positive lower-load majorant.
It concerns the full logarithmic equation, not the old raw amplitude
envelope or a new physical source. Both nonresonant characters and the
complete S/J operator are retained throughout.

## 1. Fixed data, the actual formal zero, and the precise test

Keep all hypotheses and notation of accepted 3a277d1db76a1842. In
particular D=a2-eta a<0, b=-8D/(kappa^3 zeta)>0, and there is an
existing origin (q,sigma), q in A_n. FIX any one such origin and set
m=mu(q), F=exp(i sigma m theta)/(2i). No new origin is selected.
Let f be its complete canonical plus-axis log and h=F z^q exp(qf).
This f is a formal series; it is NOT assumed analytic. Every finite
coefficient exists by the accepted formal construction.

The accepted closed nonlinear wall map is B_(q,sigma). Its derivative
at this actual formal zero is the full operator

    Lcal varphi = [S(h varphi)](theta,xi,ups)/Y_-(theta,xi,ups).       (1)

The complete potential, both curved walls, full g=epsilon cos(r theta),
and the branch ratio are part of (1). Angular derivatives in S act
before wall evaluation. Variations varphi have positive excess degree;
their frequencies are offsets from sigma m. They are tests of a
coefficient estimate, not independent canonical seed parameters.

Let P keep positive excess degrees divisible by3 and Q=I-P keep BOTH
other characters. The degree-s diagonal of Lcal is 2i sin(s alpha).
Thus the triangular inverse on Q is defined formally, and the full
linearized character Schur operator is

    Lscr=P Lcal [P-(Q Lcal Q)^(-1) Q Lcal P].                         (2)

An input at resonant excess s has its first retained diagonal at output
excess s+3. Write Lscr_(s+d,s) for its degree-gap d entry. These
definitions fix actual current rows, rather than introducing a new
clean-origin equation at each degree.

Equivalently, solve the two nonresonant coefficient equations of the
nonlinear B=0 formally for Qf as a function of Pf. Each new Q coefficient
has its nonzero constant diagonal and depends only on earlier data.
Differentiating that full elimination at the canonical zero gives (2).
Consequently (2) is the derivative of the actual lower-degree resonant
load after both characters have been retained.

The proposed direct positive method is: use the accepted inverse of the
delayed diagonal on each current row, then dominate every remaining
lower coefficient by its norm, with no further use of correlations
between different resonant rows. When this step is claimed uniformly
for cone variations, it must control the absolute paths of the
linearized lower triangular recursion. Section5a also identifies the
same affine term in the actual nonlinear coefficient equation, so the
test is not just an unrelated arbitrary-forcing construction. No claim
is made that a special bound for one particular zero must imply a
bounded inverse. Signed row preprocessing and the actual canonical
nonlinear cancellations remain available.

## 2. Candidate all-gap coefficient statement

For every fixed integer k>=1 and every fixed angular strip width tau>=0,
as s tends to infinity through positive multiples of3, the proposed
full-row identity is

    Lscr_(s+3k,s) 1
      =e^(i s alpha) [(iD)^k-(-iD)^k] s^k/k!
                                  +O_(q,sigma,k,tau)(s^(k-1)).      (3)

The remainder is in the Fourier l1 norm of offset functions; its support
is finite with a bound depending on k, not on s. The leading term is a
constant angular function. The limit here fixes q and increases excess
degree s. Constants are not claimed uniform in k or q. Even k have
zero displayed leading term. Both alpha values and both signs are
included, with arbitrary a and epsilon. This is an author assertion
to be checked, not an accepted fact.

For k=1 it agrees with the already accepted exact delayed diagonal

    D_s=-i e^(i s alpha) kappa^3 zeta (q+s)
       /[4(q+s+1)(q+s+2)]
       *[partial_theta^2+2i sigma m partial_theta+b s(2q+s+3)].       (4)

On the constant offset it equals 2i e^(i s alpha)D s+O(1).
The new decisive case is k=3:

    Lscr_(s+9,s)1=-i e^(i s alpha)D^3 s^3/3+O(s^2).                (5)

Thus the first raw coefficient carrying this third derivative is at
output excess s+9. Its normalized current unknown is f_(s+6), because
that unknown's own diagonal is delayed to (s+6)+3. This indexing is
essential; treating it as a row for f_(s+9) is incorrect.

## 3. Proof attempt for the fixed-gap growth count

The exact wall coordinates from the accepted inverse Phi expansions give

    xi=e^(i alpha)t[1+iD t^3+i g(theta)t^4+O(t^6)],
    ups=e^(-i alpha)t[1-iD t^3-i g(theta)t^4+O(t^6)].                (6)

Only their degree3 coefficients will supply the leading term. For
example Phi_+^(-1)(Z)=Z-i a Z^4+O(Z^7), and
Z=e^(i alpha)(t+i a2t^4+i g t^5); its t^4 coefficient is
i e^(i alpha)(a2-a e^(3i alpha))=i e^(i alpha)D.
The minus formula follows directly with its minus signs. This uses
the ordered coordinate maps and does not transpose the PDE.

For each fixed d, the coefficient of t^d in a_+^p or a_-^p is a
polynomial in p of degree at most floor(d/3), since every factor
from a_+-1 or a_--1 costs at least three powers of t. At d=3k its
degree-k coefficient is respectively (iD)^k/k! and (-iD)^k/k!.
Exactly k degree3 factors are required to reach this degree and
power of p. Any g factor costs4 and cannot contribute to that top
power; any higher inverse-Phi coefficient likewise lowers the power.
This count is coefficientwise and retains every lower contribution.

Next examine the complete S, not just its leading pure part. For
nonnegative integers A0,B0 its elementary integration is

    R0(x^A0 y^B0)
      =[x^(A0+1)y^(B0+1)-y^(A0+B0+2)]
                                      /[4(A0+1)(B0+1)].           (7)

If A0+B0>=p, then (A0+1)(B0+1)>=p+1. Each R0 step therefore costs
O(1/p), uniformly for all monomials at any fixed excess-degree cutoff.
Multiplication by A or B adds nonnegative degree, and R0 adds two.
There are finitely many coefficient choices and at most floor(d/2)
integrations at fixed gap d. The number of choices depends on d,
not on p. Every L differentiates trigonometric coefficients of bounded
frequency at that fixed gap. The physical central frequency m is
fixed in this argument. Hence those angular derivatives have constants
depending on q,d, not on s. The same is true for every Fourier offset
arising during the finitely many later character eliminations.

It follows that a j-fold integrated term before wall evaluation has
an O(p^(-j)) coefficient and gains at least2j transverse degrees.
After wall evaluation, its remaining binomial factors have degree
at most floor((d-2j)/3). Its fixed-gap coefficient is bounded by

    O(p^(floor((d-2j)/3)-j)), j>=1.                              (8)

For d=3k this is at most O(p^(k-2)). A fixed positive-degree term
of a coefficient multiplier can only decrease the remaining gap and
cannot increase that exponent. Formula(8) explicitly retains all
metric, mixed, angular and first-wall integral terms: they are bounded
as complete sums, rather than replaced by the principal symbol.

To apply this to (1), write the actual formal units

    h=F z^q U_h(theta,z), U_h=exp(qf)=1+O(z^3),
    Y_-|wall=F e^(-i q alpha)t^q U_w(theta,t), U_w=1+O(t^2).        (9)

Their coefficients through any fixed gap are finite trigonometric
polynomials depending on the fixed q and its actual canonical column.
The inverse of U_w is a formal unit; no analytic norm bound is used.
These units multiply the input and output in (1) and have no dependence
on the test exponent s. Every positive-degree term of either unit
lowers floor(d/3) by at least one when d=3k. At a general gap d it
never increases floor(d/3). This remains true when U_h is first
substituted at the wall, since its coefficient functions at a fixed
gap are independent of s.

Consequently, for any fixed finite set of input Fourier offsets, every
entry of Lcal at gap d has norm O(s^floor(d/3)). At a resonant gap3k,
the only possible contribution of power s^k is the zeroth S term,
the constant terms of both units in(9), and k degree3 factors in(6).
The zeroth S term is exactly h(x)-h(y), for arbitrary a; this is part
of the definition of S and invokes no symmetry.

For varphi=z^s, its pure leading input power is p=q+s. After division
by the leading trace, the two phases are
e^(i(p+q)alpha) and e^(-i(p-q)alpha). Since q and s are divisible by3,
these equal e^(is alpha) and e^(-is alpha)=e^(is alpha), respectively.
Thus its top coefficient is

    e^(is alpha)[(iD)^k-(-iD)^k] binom(q+s,k).

Since q,k are fixed, binom(q+s,k)=s^k/k!+O(s^(k-1)).
This establishes (3) for the full Lcal before character elimination.

## 4. Why BOTH character-feedback terms are lower in this power count

Expand (Q Lcal Q)^(-1) around its nonzero degree diagonal. Every
off-diagonal step has a strictly positive degree gap d_i and the
diagonal inverse has norm at most 1/sqrt(3). At a fixed output gap
3k this is a finite expansion. A term in the Schur correction in(2)
has gaps d_1,...,d_l summing to3k, including entry into Q and exit
back to P. At least one d_i is not divisible by3; otherwise the path
could not leave the resonant character. The sum of the remainders
d_i modulo3 is a positive multiple of3. Therefore

    sum_i floor(d_i/3) <= k-1.                                  (10)

The fixed-gap estimate of section3 applies to every step, including
the finitely many shifted angular frequencies generated along it.
All intermediate input exponents are s+O(k), so their large-exponent
bounds use the same s. Ordered angular differentiation introduces
no additional power of s on this fixed Fourier set; it only changes
the constant depending on q,k. Equations(8)--(10) therefore bound the
entire Q Schur correction by O(s^(k-1)). Both nonresonant characters
are inside Q and all their finite paths were counted. No Q path was
deleted or asserted separately zero.

This proves the proposed formula(3) at the level of this author argument.
For k=1 it recovers the leading term of the verified exact diagonal(4),
which is an independent sign and degree check. For k=3,
[(iD)^3-(-iD)^3]/3!=-iD^3/3, giving(5).

## 5. Consequence for the direct positive diagonal-inverse method

In the linearized current-row recursion put, for positive resonant
excess u>s,

    Klog_(u,s)=-D_u^(-1)Lscr_(u+3,s).                            (11)

Each D_u inverse here is only on the offset cone of the fixed earlier
origin. Fact3a277d1db76a1842 proves its inverse is legitimate and
O(1/u). No later independent origin or true kernel is divided.
At the mean offset, (4) and (5) give

    [1]Klog_(s+6,s)1 = D^2 s^2/6+O_(q,sigma)(s).                 (12)

Here [1] means the zero Fourier offset, and e^(i(s+6)alpha)=e^(is alpha)
for both permitted alpha. The sign in (12) includes the minus sign
from moving the old load to the right of its current equation.
Other Fourier coefficients remain in (11), at lower orders in this
fixed-gap calculation; nothing asserts their signed cancellation.

Since D!=0, there is a sufficiently large positive multiple s0 of3,
at least6, such that for every s>=s0 divisible by3,

    |[1]Klog_(s+6,s)1| >= (D^2/12)s^2.                           (13)

In the absolute-path majorant, follow only the zero-offset gap6 path
s0,s0+6,...,s0+6j. Its product is at least

    (D^2/12)^j product_(l=0)^(j-1)(s0+6l)^2
                         >=(3D^2)^j(j!)^2.                      (14)

Multiplying by any fixed positive transverse radius to the excess
s0+6j does not make these terms tend to zero. Thus the direct
positive diagonal-inverse path bound of (11) has no positive analytic
radius. This is a concrete third-derivative load obstruction in the
FULL logarithmic Schur system, not merely the assertion that a
bounded boundary map might lack an inverse.

The test starts an auxiliary variation at a large excess degree with
the SAME original angular center. It is not a new kernel input,
independently attainable canonical coefficient, physical incident
wave, or obstacle construction. It refutes an operator-majorant step
that would apply to arbitrary cone variations. It does NOT show that
the actual canonical f diverges, that its nonlinear load lacks signed
cancellation, or that every possible positive estimate must fail.
In particular a preprocessing that uses complete earlier resonant
equations may rearrange these terms, but must carry their actual
sources. The accepted d4 right reduction is an example of why this
qualification is necessary.

The size in(14) has a useful diagnostic interpretation: a gap6 costs
two powers of the input degree. An ordinary exponential weight cannot
pay it, whereas a factor comparable to (s!)^(1/3) has the matching
fixed-gap quotient s^2. This observation is only a weight comparison,
not a new Gevrey theorem for the complete system.

### 5a. The same coefficient is an actual affine lower-degree load

Let R(Pf) be the nonlinear resonant residual after both Q equations
have been solved, still in the original t wall parameter. Every
coefficient [t^N]R is a finite polynomial in the resonant log
coefficients. Give an input coefficient [z^v]f weight v. Every
monomial in that polynomial has total input weight at most N.
This follows directly through the full construction: exponentials,
logs and products add positive excess degrees; every integration
raises degree; fixed wall substitutions do not lower degree; and
the nonresonant triangular recursion divides only by its constant
diagonal and preserves the same weight inequality.

Take s>9 divisible by3 and N=s+9. Since 2s>N, this entire current
residual is affine in each chosen Fourier coefficient x_s of f_s,
with all other resonant coefficients treated as independent inputs.
Its coefficient of x_s can depend only on input weights at most9.
It cannot depend on x_s itself, or on any still larger unknown.
After those finitely many low coefficients are set to their actual
canonical values, differentiating R with respect to the zero-offset
x_s gives precisely [1]Lscr_(s+9,s)1. Thus (12) is the coefficient
of x_s in the actual update for x_(s+6), not merely a derivative
estimate with unspecified high background. In particular the row
has the exact structural form

    x_(s+6) = c_s x_s + R_s(other lower coefficients),
    c_s=D^2 s^2/6+O_(q,sigma)(s),                              (15)

where the remainder is independent of this chosen scalar x_s.
Other angular coefficients, the nearer resonant coefficient f_(s+3),
and all nonlinear products remain inside R_s. Formula(15) does NOT
say those terms have a favorable sign on the actual column.

If one now constructs a strictly positive coefficient majorant by
taking absolute values of this fully collected affine coefficient
and of the remaining load, it necessarily has

    U_(s+6) >= |c_s| U_s                                    (16)

on this zero-offset chain. Any positive U_s at or beyond the threshold
in(13) gives the factorial-square growth in(14). In particular a
geometric positive input majorant with all large coefficients nonzero
cannot close this recurrence at any positive radius. This specifies
the exact additional cancellation an ordinary analytic proof needs:
it must use signed correlations with R_s, or change the whole residual
using already satisfied earlier rows with their sources. A coefficient
estimate for the one canonical zero could still do this; no inverse
estimate for arbitrary forcing is inferred or required.

## 6. Comparison with MAIN11 and the remaining signed task

MAIN11's proposal keeps excess s fixed and compactifies the origin by
t=1/q. Its exact candidate diagonal is

    -i e^(is alpha) kappa^3 zeta/4
      *(1+s t)/[(1+(s+1)t)(1+(s+2)t)]
      *[t partial_theta^2+2i sigma nu(t)partial_theta
                         +b s(2+(s+3)t)],
    nu(t)=sqrt(b(1+3t+2t^2)+t^2/4).

At t=0 it is a first-order angular operator with a strictly positive
cone symbol in modulus, because sqrt(b)>r/3. This diagonal formula
is just a rewrite of accepted(4); the broader fixed-coefficient
compactification argument in MAIN11 is unverified advice, not a premise
of sections2--5. Even if all its finite-degree induction checks hold,
the constants can grow faster than exponentially in s.

The present calculation takes the other order of limits: it holds q
fixed at any actual existing origin, and sends s to infinity. A
uniform analytic canonical estimate must handle this regime too.
Formula(12) isolates the specific derivative growth missed by treating
the finite-degree compactification as a uniform analytic majorant.
The source of this growth is already the three degree3 wall
displacements, and the complete S/J and both character-feedback
terms cannot cancel their top power inside this particular raw
logarithmic Schur row. Cancellations between different resonant rows
or between the actual nonlinear contributions remain possible.

The first unpaid estimate is therefore sharper than before: construct
a single all-degree bound for the ACTUAL signed nonlinear current-row
loads that removes or compensates this third-derivative mechanism,
while retaining full old forcing. The supplied-data H majorant in
3a277d1db76a1842 controls the forward branches but does not perform
that resonant-row compensation. The ordinary target and general
N/X/CB/SC uniqueness remain OPEN.

## 7. Author checks and limitations

- k=1 reproduces the accepted phase and leading delayed diagonal.
- s=3 is an input whose diagonal is row6; no new f6 is solved in row6.
  The high-degree test uses the same convention: input s contributes
  via raw row s+9 to the current unknown s+6, not s+9.
- The whole R0 integration formula(7) pays one large exponent on
  every term, including its lower-limit pure-axis term. No false
  two-large-denominator estimate is used.
- Angular derivatives cost no large s in this test because q and
  the finite gap are fixed and the input offset is0. The conclusion
  is not a same estimate for arbitrary frequency growing with s.
- Neither a=0 nor epsilon=0 was used in the leading-power proof.
  The leading quartic D is theta independent; all g contributions
  and first-wall nonsymmetry are retained in lower powers.
- The Schur argument counts both Q characters with their full
  differential products; it never freezes L at the initial frequency.
- The canonical logarithm may diverge; only its finitely many
  coefficients needed for a given gap were used.
- No mathematical computation or new review was run. Every assertion
  newly made in this file remains AUTHOR-UNVERIFIED until a future
  authorized whole review, and is not a fact graph predecessor.
