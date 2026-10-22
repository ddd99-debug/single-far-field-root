# All-gap right reduction: a new cubic obstruction and the complete-column remainder

Author max2, controlled round19, stage20261011T164627Z.
NEW MATHEMATICS BELOW IS AN AUTHOR PROOF ATTEMPT, UNVERIFIED.
The only round19 native submission was the unchanged whole round18 candidate.
It is now accepted as fact11da2d95328e9c19. No result in this file was
included in that payload, and no second submission is authorized.

Accepted mathematical inputs: facts652aba28e912217b,
c3b12ad171482057 and11da2d95328e9c19. All supporting claims below
are internal to this one manuscript; they are not new graph predecessors.

## 1. The full system and the actual closure question

Use all hypotheses and definitions of fact11da2d95328e9c19: the exact
circular two-wall Helmholtz model with k,kappa>0,
alpha in{pi/3,2pi/3}, eta=cos(3alpha), zeta=sin(alpha),
a,a2,epsilon real, g(theta)=epsilon cos(r theta), integer r>=1,
D=a2-eta a<0, b=-8D/(kappa^3 zeta)>0,
mu(p)^2=1/4+b(p+1)(p+2), lambda_p=-kappa^2b(p+1)(p+2),
T_p=kappa^2(partial_theta^2+mu(p)^2).
An existing q in3N with mu(q) a positive integer is retained, together
with both signs and every later independent periodic kernel. The common
strict slope mu'(x)>=r/3+delta holds for x>=n, delta>0, and q>=n.

Let E,S,P,Q,U,H,Gamma,Sigma,N,Tphi and the exact primed conjugates be
those in the accepted fact. In particular E contains the complete
wall substitution and the entire Jwall, not just its geometric part.
Work in the coefficient space of degrees at least n; any forcing below n
must separately vanish. For arbitrary remaining complete forcing f',
retain every coefficient of Gamma'f'
below degree n+3 as a separate compatibility condition: it must vanish
because Sigma' raises the lowest resonant degree n by three. Let Pi_shift
retain resonant degrees at least n+3. Apply N only to that shifted range.
With those bottom conditions retained, the exact normalized system is

  h'=H'a'+U'f',
  (Dcal-Braw')a'=F', Dcal=diag(T_p), F'=N Pi_shift Gamma'f',
  E'=Tphi E Tphi^(-1),  h'=Tphi h.                         (1)

Here Braw' is the accepted Bscr', and the normalized last row needs
the unnormalized residual three degrees higher. The residual conjugacy
is (N T_P N^(-1))(Dcal-Braw)T_P^(-1), not T_P on the left.

Write, at any finite cutoff,

  Dcal-Braw'=(I-Z')(Dcal-R'),      R'=Bred'.                (2)

Every entry R'_(d,p), d>p in3N, has angular differential order at most1.
For a general source with these bottom conditions retained, the reduced
equation and reconstruction are

  (Dcal-R')a'=(I-Z')^(-1)F',
  h'=H'a'+U'f'.                                          (3)

Thus Z' is not discarded, and neither nonresonant character disappears.
For a canonical zero-source column, define K_red'_(j,i)=
T_(q+3j)^(-1)R'_(q+3j,q+3i) on the accepted origin cone, j>i. Then

  h'^(q,sigma)=H'(I-K_red')^(-1)e_(q,sigma)
             =H'(I-K_raw')^(-1)e_(q,sigma).               (4)

All sums in these identities are coefficientwise finite. Equation(4)
does not assert that either factor is bounded on arbitrary analytic data.

The tested sufficient strategy was an ALL-GAP bound
||R'_(p+3h,p)||<=C A^h(p+1)^2 on the complete cones, supplemented
by a genuine estimate of the full h' in(4). Sections4--8 show that
the row bound itself fails in an allowed exact subcase, and generically
in epsilon in the stated subfamily. This is a reduced-row obstruction,
distinct from the already accepted raw-row obstruction.

## 2. The exact noncommutative recursion, at every gap

Put Dtheta=partial_theta. For a finite angular differential operator
W=sum_(m=0)^M w_m(theta)Dtheta^m in left-coefficient form, let

  Rem_p W = sum_j(-mu(p)^2)^j w_(2j)
          +[sum_j(-mu(p)^2)^j w_(2j+1)]Dtheta,           (5)

where absent indices have coefficient zero. Its right quotient is

  Quo_p W =kappa^(-2)sum_(m>=2)w_m
             sum_(j=0)^(floor(m/2)-1)
                 (-mu(p)^2)^j Dtheta^(m-2-2j).           (6)

These finite formulas give W=(Quo_p W)T_p+Rem_p W. Their use involves
no angular inverse and no assumption that a later amplitude solves
T_p a_p=0.

For each row d, in DECREASING order of p<d, define

  W_(d,p)=Braw'_(d,p)+sum_(p<r<d)Z'_(d,r)R'_(r,p),
  Z'_(d,p)=Quo_p W_(d,p),  R'_(d,p)=Rem_p W_(d,p).       (7)

This is the exact all-gap closure recursion. Multiplication in(7)
is operator composition, not scalar multiplication. In particular,

  Dtheta^m(c+d Dtheta)
     =sum_(nu=0)^m binom(m,nu)
           [c^(nu)Dtheta^(m-nu)+d^(nu)Dtheta^(m-nu+1)]. (8)

Thus all derivatives of all previous rows occur, including derivatives
of g and of the coordinate coefficients. Equations(5)--(8) retain them.

To verify(2), the (d,p) entry of its right side is
-R'_(d,p)-Z'_(d,p)T_p+sum_(p<r<d)Z'_(d,r)R'_(r,p).
By(7) it equals -Braw'_(d,p). Diagonal entries are T_p.
Strict triangularity makes (I-Z')^(-1) a finite sum at each cutoff,
which proves the full forcing statement(3).

There is a useful uniqueness statement. If two unit lower differential
matrices times two systems with the same diagonal T_p and remainders
of order<=1 give the same operator, compare the first differing
off-diagonal gap. Its equality says that a differential operator of
order<=1 is Q T_p. If Q is nonzero, its top angular derivative times
the nonzero scalar kappa^2 has order ord(Q)+2>=2, a contradiction.
The gap induction therefore proves equality of the two remainder
systems. Consequently multiplying the ENTIRE normalized residual and
its forcing by any unit lower differential matrix does not change R'.

A state change T_P does change R'. It can be computed, without any
loss of source information, by applying(5)--(8) to
T_P(Dcal-R)T_P^(-1): the other left factors are unit lower and have
just been shown irrelevant to the unique right normal form. They
remain necessary when reconstructing a nonzero source by(3).

This also explains the permissible use of the original linear wall
parameter in the calculation below. If E_t=W E_z with W a tangent-
to-identity output substitution, and their Schur maps use the SAME
resonant state P h, then their Schur residuals differ by a unit lower
left factor. Indeed E_z H_z=P Sigma_z, and

  H_t=H_z-U_t W P Sigma_z,
  Sigma_t=Gamma_t W P Sigma_z.                           (9)

The factor Gamma_t W P has identity diagonal on P; after normalization
the factor is N(Gamma_t W P)N^(-1), again unit lower. This proof
retains the full U_t source correction, rather than identifying
off-shell nonresonant states. Uniqueness of the right normal form
then permits the alternative exact extraction.

## 3. Scope of the scalar test

Specialize ONLY for this test to

  k=kappa=1, alpha=2pi/3, eta=1, zeta=sqrt(3)/2,
  a=0, a2=-zeta b/8, epsilon=0, b>0.                    (10)

The same r,n,delta and all existing admissible origins are retained.
No root, physical field, radius or new mode is selected or searched.
The question is whether the proposed row law can be a theorem for the
whole model class. A necessary subcase is(10).

Write L as a commuting indeterminate xi. Set lambda_p=-b(p+1)(p+2).
Every coefficient is theta independent. The actual joint map becomes

  phi(theta,z)=(theta,z+u z^4),  u=-(b-1)/48.           (11)

Since the first wall is straight, the entire first-wall solution is
antisymmetric in z,w. Its pure part at EVERY degree is A_d H_d,
H_d=(z^d-w^d)/(2i); no cosine coefficient occurs. Therefore its
resonant plus trace is exactly A_p/(2i) for every p. Both angular
signs give the same scalar system, and right reduction has scalar
remainders R_h(p), independent of xi.

The unique right-reduced matrix in these amplitude coordinates is
the same as the Schur right normal form, by(9) and the uniqueness
argument. Thus this calculation is for the ACTUAL R', not for a
clean origin substituted into a later inhomogeneous row.

## 4. Finite exact coefficient prescription for the first superquadratic row

Here is a written finite coefficient identity that fixes every
contribution through the row p+9, including the required wall degree
p+12. It is also a reproducible proof prescription for the scalar
formula below; the machine output is supplementary evidence only.

For a base P=p+t, where t is an integer between0 and12, let
V_s(P;xi) be the coefficient of excess degree s in the full first-wall
solution with pure input H_P. Represent it in the antisymmetric pairs

  (z^(P+a)w^e-z^e w^(P+a))/(2i),   a+e=s,

and write its pair coefficient v_(s;a,e)(P;xi). Set v_(0;0,0)=1,
V_1=0, and coefficients with invalid indices equal zero. Positive-excess
pure coefficients v_(s;a,0) are zero. For s=2,...,12-t and e>=1 use

  v_(s;a,e)=
   -1/[4(P+a)e] sum_(h=0)^(s-2)
      sum_(j=0)^h binom(h,j) Q_h(xi)
             v_(s-2-h; a-j-1,e-h+j-1),                 (12)

where Q_0=1+xi and Q_h=(h+1)xi/2^h for h>=1.
This is exactly the accepted canonical transverse inverse applied
to k^2+(1-(z+w)/2)^(-2)L, with no series omitted.

For j>=0 put

  A_j(P,a,e)=sum_(v=0)^j(-1)^(j-v)binom(P+a,v)binom(e,j-v),
  s_c=sin(2pi c/3)/zeta in{0,1,-1},
  c_c=cos(2pi c/3) in{1,-1/2}.

The coefficient of the wall trace, divided by zeta, at excess
degree s from pure input P=p+t is

  W_(t+s,t)(xi)=sum_(j=0)^floor(s/3)
                    sum_(a+e=s-3j) v_(s-3j;a,e)(P;xi)
                         A_j(P,a,e) M_j(t+a-e),        (13)

where

  M_(2j)(c)=(-1)^j(-b/8)^(2j)(3/4)^j s_c,
  M_(2j+1)(c)=(-1)^j(-b/8)^(2j+1)(3/4)^j c_c.         (14)

To check(13), substitute z=e^(2pi i/3)t(1+i a2 t^3),
w=e^(-2pi i/3)t(1-i a2 t^3) into each antisymmetric pair. Expand
the two units by the binomial theorem. Since p is a multiple of3,
exp(2pi i p/3)=1. Even j selects the sine difference; odd j selects
the cosine sum. Using a2=-zeta b/8 and zeta^2=3/4 gives(14).

Eliminate BOTH nonresonant characters by

  H_(3i,i)=1 and other resonant H entries zero,
  H_(t,i)=-s_t^(-1)sum_(v<t)W_(t,v)H_(v,i),   3 does not divide t.
                                                               (15)

Let kappa_p=p/[8(p+1)(p+2)] denote K_p/zeta in this scalar paragraph.
At resonant row d=p+3j, its complete raw older coefficient is

  Braw_(p+3j,p+3i)(xi)
    =kappa_(p+3j)^(-1)
       sum_(v=3i)^(3j+2)W_(3j+3,v)(xi)H_(v,i)(xi), i<j.
                                                               (16)

The diagonal is the NEGATIVE of this trace divided by kappa_p and
equals xi-lambda_p. This sign follows because the original residual
is required wall value minus actual wall value. It is also checked
directly from(12)--(16) at every one of the four diagonal rows.
For j=1,2,3 apply the scalar specialization of(7): polynomial division
by xi-lambda_(p+3i). This completes the exact finite definition.

The first two reduced scalar rows obtained from(12)--(16) agree with
the accepted first and second rows of652aba:

  R_1(p)=p b[(b-1)p^2+(18b-6)p+29b+10]/[8(p+3)],
  R_2(p)=-b^2(18b^2+b-62)p^2/128+O(p).                 (17)

For the THIRD row the exact rational identity is

  R_3(p)=N(p,b)/[1024 product_(j=1)^9(p+j)],            (18)

where N=sum_(j=1)^12 n_j(b)p^j and the complete coefficient table is

 j | n_j(b)
---|---
12 | -144b^4+144b^3
11 | 308b^5-6615b^4+5523b^3+108b^2
10 | 9522b^5-123273b^4+87750b^3+4923b^2
9 | 129170b^5-1267832b^4+737860b^3+100263b^2+36b
8 | 1013940b^5-7958736b^4+3147903b^3+1176363b^2+1296b
7 | 5117048b^5-31129999b^4+2105783b^3+8490726b^2+13266b
6 | 17432442b^5-72499581b^4-46553220b^3+38796093b^2+9936b
5 | 40790482b^5-80538726b^4-251256258b^3+113722339b^2-353374b
4 | 64867536b^5+25884918b^4-643352409b^3+209388933b^2-934092b
3 | 66934960b^5+186413732b^4-917557108b^3+223380292b^2+1276148b
2 | 40174992b^5+200245392b^4-693348552b^3+116209800b^2+5446008b
1 | 10526464b^5+72078016b^4-214054184b^3+19816864b^2+3597872b

For a smaller check of the cancellations carrying the conclusion,
write Q1(p;xi)=-3p(p+7)xi/[16(p+1)(p+2)(p+3)]+s_p, with
s_p=-p[(b-1)p^2+(18b-6)p+29b+10]/[8(p+3)(p+1)(p+2)].
This is the full first quotient, not a remainder. Let Q2(p;xi)
be the quotient of Braw_2(p;xi)+Q1(p+3;xi)R1(p) by xi-lambda_p.
Then(7) says EXACTLY

  R3(p)=Braw_3(p;lambda_p)
       +Q1(p+6;lambda_p)R2(p)+Q2(p+3;lambda_p)R1(p).    (19)

The contributions of the three terms to powers >=3 are:

 term | p^5 | p^4 | p^3
---|---|---|---
Braw_3(p;lambda_p) | b^4(b-1)/3072 | b^3(25b-9)/4096 | b^2(84b^3-901b^2+250b-12)/6144
Q1(p+6;lambda_p)R2(p) | 0 | 0 | -3b^3(18b^2+b-62)/2048
Q2(p+3;lambda_p)R1(p) | -b^4(b-1)/3072 | -b^3(25b-9)/4096 | b^2(39b^3+23b^2+28b+6)/3072

These are finite rational coefficient identities determined by
(12)--(16) and ordinary synthetic division
q_(m-1)=a_m, q_(j-1)=a_j+lambda_p q_j,
remainder=a_0+lambda_p q_0 for sum a_j xi^j.
Multiplication by the denominators reduces them to polynomial
identities. Their sum has p^3 coefficient
[ -864b^4+864b^3 ]/6144. This supplies the particular cancellation
check missing if one merely evaluated a clean raw column. The
p^5 and p^4 contributions are retained and cancel only after
BOTH complete earlier-quotient terms are included. Equivalently,
(18) has leading numerator -144b^3(b-1)p^12. Therefore

             R3(p)=-9b^3(b-1)p^3/64+O(p^2).           (20)

## 5. Why the actual analytic normalization does not remove this term

In the scalar test the state substitution T_P has exact entries
t_j(p)=binom(p,j)u^j from p to p+3j. Its inverse has entries

  tbar_j(p)=p/(p+3j) binom(p+4j-1,j)(-u)^j.

The reduced system is already scalar in theta. Thus conjugating it
introduces no positive angular differential orders to be reduced.
Put M=diag(lambda_p)+R. The new right normal form is
Dcal-R'=L I-T_P M T_P^(-1).

The contribution of R2 to R3'-R3 is

  u[(p+6)R2(p)-p R2(p+3)],

which is O(p^2), because R2 is a rational function with expansion
c2 p^2+c1 p+O(1). The contribution of R1 is

  (u^2/2)[(p+3)(p+2)R1(p)
          -2p(p+6)R1(p+3)+p(p+7)R1(p+6)],             (21)

also O(p^2). Substitute R1=c2 p^2+c1 p+c0+O(1/p):
the p^4 and p^3 coefficients cancel; the shifted remainder terms
give at most O(p).

For the diagonal, let D_z=z partial_z, w=u z^3 and
a_z=(1+w)/(1+4w). Since T_P D_z T_P^(-1)=a_z D_z,
conjugating lambda(D_z)=-b(D_z^2+3D_z+2) gives at gap9 exactly

                  b u^3(168p^2+900p),                (22)

because [w^3]a_z^2=-168 and [w^3](a_z D_z a_z+3a_z)=-900.
This term is again quadratic. Equations(20)--(22) prove

        R'_(p+9,p)=-9b^3(b-1)p^3/64+O(p^2).          (23)

The first row, including its lower terms, is

  R'_(p+3,p)=p b(12pb+20b+19)/[8(p+3)]>0.             (24)

Its O(p) bound agrees with accepted11da2. The second row remains
quadratic, with leading coefficient
-b(108b^3+11b^2-382b+5)/768. Thus the positive first-row result and
the present cubic third row are consistent statements about the
same fully reduced system.

If an actual origin exists, b cannot equal1: at b=1,
mu(q)=q+3/2 is not an integer for any integer q. Since b>0, the
coefficient in(23) is nonzero under all the hypotheses of(10).
Consequently no fixed C,A can give C A^h(p+1)^2 for EVERY h,p,
even in this allowed exact subfamily: h=3 and p->infinity already
contradict it. The test frequency may remain either frequency
of ANY one existing origin. No infinite set of origins is used.

## 6. This is an obstruction to a genuinely reachable absolute path sum

Fix one existing(q,sigma), set ell=sigma mu(q), and use the exact
canonical reduced recurrence from(4) in the scalar case(10).
The first-neighbor zero-shift coefficient(24) never vanishes and
every relevant T_(q+3j)(ell) is positive. Hence finitely many such
edges give a nonzero bridge from q to p0=q+3i0 as large as needed.

By(23), for p>=p0 we have |R'_(p+9,p)|>=c p^3 for some c>0.
At the unchanged frequency ell,

  0<T_(p+9)(ell)
    =b[(p+10)(p+11)-(q+1)(q+2)]<=C_b p^2

for p>=max(p0,3). Along p_j=p0+9j the absolute weight of a
gap9 edge is therefore >=c1 p_j. The path consisting of the
nonzero finite bridge followed by j such edges has absolute
weight at least c2 c3^j j!. For every rho>0 its radius-weighted
terms contain the factor (c3 rho^9)^j j!, which is unbounded.

Therefore the positive majorant obtained by summing absolute
weights of the COMPLETE reduced path family diverges at every
positive radius for that existing origin. Both angular signs work.
All later actual zero modes remain outside its constant-frequency
path by the accepted strict slope; none is inverted or removed.

This is NOT a lower bound for the signed canonical coefficient:
other paths reaching the same coefficient have not been summed
in this lower bound. It does not establish divergence of the
actual column in(4), and it does not address any physical pair.

## 7. Generic nonzero cosine coefficients: an exact degree/parity extension

Keep k=kappa=1, alpha=2pi/3, a=0, b,r,n,delta and the SAME admissible
origin set fixed, but now let epsilon be arbitrary real. The complete
row R'_(p+3h,p), computed by(5)--(8), has coefficients polynomial
in epsilon of degree at most h. This follows as a graded statement:

* An unnormalized Schur coefficient of gap3s contains at most s-1
  factors of epsilon. Each original g factor costs at least4
  transverse degrees; pure quartic terms cost multiples of3.
  The diagonal s=1 is independent of epsilon.
* A degree3j coefficient of Tphi or its inverse has epsilon degree
  at most j. The inverse recurrence has the same additive grading.
  Thus the conjugated normalized raw row of gap3h has epsilon degree
  at most h.
* Quotient/remainder formulas(5)--(6) do not change epsilon degree.
  The products in(7) add gaps and degrees, preserving this bound.

Every epsilon factor carries exactly one angular Fourier step
+r or-r, including the u and v contributions and all differentiated
coefficients. Thus the zero Fourier coefficient for h=3 is an EVEN
polynomial of degree at most2 in epsilon.

Moreover the full system commutes with theta->-theta:
g and u are even, v is odd, and L commutes with this reflection.
The analytic substitution, Schur maps and unique right normal form
inherit this symmetry. Writing R'=a(theta)+b1(theta)Dtheta, it
forces a to be even and b1 to be odd. Hence the zero Fourier
coefficient of b1 is zero. The same-frequency coefficient of the
third reduced row is a scalar rational function of p, independent
of the input ell, of the form

                 A0(p)+epsilon^2 A2(p).               (25)

Its coefficients are rational in p because all finite transverse
integrations, gind normalizations and right divisions have that
property; their denominators are independent of epsilon.
The Laurent coefficient of p^3 at infinity in(25) is

       -9b^3(b-1)/64 + epsilon^2 c2(b,r),              (26)

where c2(b,r) is a well-defined finite real number. Its explicit
value is not needed for the argument. The possible denominators
9b-r^2 in phi are nonzero by the strict slope. Since b!=1 for the
fixed existing origin, (26) can vanish for at most TWO real values
of epsilon.

It follows that, for all but at most two real epsilon in this
subfamily, the actual same-frequency third reduced row grows with
a power >=3 of p. A nonzero p^3 Laurent coefficient guarantees a
polynomial part of degree at least3, even if higher powers occur.
This refutes the quadratic all-gap envelope for these models too.

The zero-shift first-row bridge(24) is unchanged by epsilon.
The same-frequency gap9 path from section6 therefore still gives
a factorial absolute-path lower bound for all these nonexceptional
epsilon. Nonzero shifted paths and both nonresonant characters
remain in the full system; they are not deleted from the signed
column. The at-most-two exceptional values are NOT investigated,
and are NOT asserted to satisfy any analytic bound. No change of
b, no resonance search and no new physical mode is involved.

## 8. Why the signed full-column route remains credible

A separate compatible-column check exposes where cancellation may
occur. In the scalar case(10), for a symbolic input degree p
satisfying L=lambda_p, compute the ENTIRE canonical column from the
full equations(12)--(16), including the nonresonant pure coefficients.
This is a local algebraic test of the row identities, not a claim
of a new periodic origin at arbitrary p.

Write h'=z^p F/(2i) [1+sum_(s>=1)c_s(p)z^s],
where F has either angular sign when p is an existing origin.
The exact finite recurrence yields the following asymptotic terms:

 s | c_s(p)
---|---
1,2 | 0
3 | b/4+O(1/p)
4 | (b/8)p+O(1)
5 | -b(b-1)p/16+O(1)
6 | -(108b^3+11b^2-382b+5)p/9216+O(1)
7 | b(15b^2-43b+7)p/384+O(1)
8 | b^2 p^2/128+O(p)
9 | -b^2(b-1)p^2/128+O(p)

For an independent finite check, obtain nonresonant c_d directly
from the wall row at degree p+d. At a resonant d>0 use the row at
p+d+3, first computing its degree d+1 nonresonant coefficient;
that coefficient is independent of the degree d amplitude because
the gap1 wall entry vanishes. No later clean-origin approximation
is made. Before phi, the resulting amplitudes satisfy exactly

  R3(p)=(lambda_p-lambda_(p+9))A9
                  -R1(p+6)A6-R2(p+3)A3,

which reproduces(18). Thus the cubic reduced row has also been
checked by full compatible reconstruction, without polynomial
right division.

Put f4=b/8 and f5=-b(b-1)/16. The leading terms at degrees8 and9
are precisely (f4^2/2)p^2 and f4 f5 p^2. In the FORMAL SCALAR
logarithm of this one complete column they cancel:

  [z^8]log(1+sum c_s z^s)=c8-c3c5-c4^2/2=O(p),
  [z^9]log(1+sum c_s z^s)=c9-c3c6-c4c5+c3^3/3=O(p).    (27)

Both nonresonant residues are indispensable in the second identity:
degrees4 and5 sum to the resonant degree9. Omitting their product
leaves exactly the apparently excessive p^2 coefficient associated
with(23). This provides a concrete reason NOT to infer a signed-
column obstruction from the reduced positive-path obstruction.

Equation(27) is only a finite compatible diagnostic. It does not
prove an analytic phase, a two-branch representation, a convergent
operator logarithm, or an all-gap O(p) bound for these scalar log
coefficients. The full theta-dependent problem also requires
noncommuting derivatives and all mixed J words. No such theorem
has been assumed.

## 9. Exact current frontier

The proposed quadratic all-gap RIGHT-reduced-row strategy is refuted
by the author calculation above in the specified subfamily, generically
including nonzero epsilon. The previously accepted raw-row obstruction
alone did not give this conclusion. The full signed criterion remains

  sum_(d=q)^N s0^d ||[H'(I-K_red')^(-1)e_(q,sigma)]_d||_(tau')
             <=C R^q exp(tau mu(q)),                    (28)

uniformly over all EXISTING origins, both signs and every cutoff.
Once(28) holds, accepted11da2 and652aba already pay Tphi^(-1),
the entire first-wall S, both original pure axes, inverse transverse
coordinates and the physical factor. No further synthesis theorem
is inserted after(28).

Worth continuing: YES for a direct complete signed-column organization
that retains both nonresonant characters; NO for the tested universal
quadratic reduced-row envelope or an unsigned path estimate. The
concrete next question is a genuinely uniform all-gap analogue of(27)
with the actual complete field and transformed source retained, not
another isolated coefficient or an assertion that a formal log converges.

The current native turn is already used. All new claims in this
manuscript remain author-unverified pending a later explicit main decision.

## 10. Computation and literature ledger

One framed symbolic test was performed via pharos compute DEFAULT,
script computation/max2_round19_scalar_closure.py. The first invocation
failed before doing mathematics because FracField.convert is not an API.
After replacing it with ground_new, the full h=3 calculation completed;
a third DEFAULT invocation added the independent canonical-column
reconstruction and the full quotient cancellation audit. Both successful
runs took about two seconds. There was no parameter sweep and no
numerical evidence used as proof. The final JSON contains exact rational
functions and both independent checks. This is a test of a quantified
operator claim, not a physical counterexample construction.

Section12 subsequently records a fourth DEFAULT invocation of the SAME
test with K=(k/kappa)^2 symbolic, to resolve the fixed-wavenumber scope.

The focused literature check read Costabel--Dauge--Nicaise,
Analytic Regularity for Linear Elliptic Systems in Polygons and Polyhedra,
arXiv1002.1772v3, latest28Oct2011, author-hosted primary PDF:
https://dauge.pages.math.cnrs.fr/publis/CoDaNi_2011_analytic.pdf.
Definition3.1,Theorem3.2 with its full dyadic proof, definitions4.6/4.8,
Theorem4.4 with its proof, and sections8.1--8.3 were read, with the
introduction. Their starting hypothesis is an existing solution in a
weighted Sobolev space; their analytic seminorms carry powers of the
distance to the corner and admit singular terms. This supplies neither
existence of our formal column nor its unweighted Taylor radius with
uniform origin constants. The paper is an applicability check, not a
premise of any assertion here or of the accepted round18 payload.

## 11. An exact all-order full-branch logarithmic equation in the scalar subcase

This is a direct compatible-column reorganization, not an assumed
two-branch WKB representation. It applies to the SAME scalar subcase
(10), for each existing q and either sigma. No independent new origin
is asserted.

Remove the scalar angular factor F=exp(i sigma mu(q)theta)/(2i).
Write the unprimed canonical plus-axis series as F h_q(z), with
h_q(z)=z^q+... . Let

  G(z,w)=(1-(z+w)/2)^(-2),
  I0 B=(1/4)int_0^z ds int_0^w dt B(s,t),
  Y_q=sum_(j>=0)[-I0(1+lambda_q G)]^j h_q(z).           (29)

Every coefficient is a finite sum. Direct differentiation verifies

  4(Y_q)_(zw)+(1+lambda_q G)Y_q=0,
  Y_q(z,0)=h_q(z),    Y_q(0,w)=0.                      (30)

The coefficientwise uniqueness follows because a zero Goursat
solution must satisfy Y=-I0(1+lambda_q G)Y and the right side
raises total degree by2. Since G is symmetric in z,w,

  V^(q,sigma)(theta,z,w)
       =F [Y_q(z,w)-Y_q(w,z)]                          (31)

has the full PDE, the exact first wall z=w, and the prescribed
plus axis. By accepted first-wall uniqueness it is the entire
canonical field, including all mixed coefficients. The second
wall of the original canonical field says exactly
Y_q(z(t),w(t))=Y_q(w(t),z(t)).

Each term in(29) is divisible by z^q, since I0 increases both
nonnegative exponents. Its quotient has constant term1. Define
the formal scalar logarithm

  chi_q(z,w)=(1/q)Log(Y_q(z,w)/z^q),     chi_q(0,w)=0.   (32)

Log here is the coefficientwise finite scalar series
Log(1+B)=sum_(j>=1)(-1)^(j+1)B^j/j for B of positive degree.
It is not an operator logarithm or a convergence assertion.
Thus (31) is exactly

  V^(q,sigma)=F [
      z^q exp(q chi_q(z,w))-w^q exp(q chi_q(w,z))].      (33)

Formula(33) was derived from the complete Goursat recurrence; no
q-independent phase or analytic amplitude has been assumed.

Substitute Y_q=z^q exp(q chi_q) into(30), using
lambda_q=-b(q+1)(q+2). Multiplying the result by z/q^2 gives the
EXACT nonlinear equation

  4(1+z(chi_q)_z)(chi_q)_w -b zG
    +(4z/q)(chi_q)_(zw) -(3b/q)zG
    +(z/q^2)(1-2bG)=0.                                (34)

Every k^2, curvature and finite-q term is retained. In particular,
the coefficient of zw in chi_q is exactly

  [b(q+1)(q+2)-1]/[4q(q+1)],

which tends to b/4 and agrees with the full PDE's eikonal test.
Deleting the last three terms of(34) gives a necessary candidate
large-q eikonal equation only; it is not our equation for a finite
existing origin.

Put a2=-zeta b/8 and
z(t)=exp(2pi i/3)t(1+i a2 t^3),
w(t)=exp(-2pi i/3)t(1-i a2 t^3).
Using q in3N in the second-wall equality from(31), the constant
factor exp(4pi i q/3) is1. The remaining factors have constant
term1, so the injectivity of the formal logarithm on such units gives

  Log[(1+i a2 t^3)/(1-i a2 t^3)]
       +chi_q(z(t),w(t))-chi_q(w(t),z(t))=0.             (35)

The first wall in(33) is identically zero; (35) is the entire
second wall, not a truncated jet condition. Equations(34)--(35)
and the Goursat boundary in(32) therefore present an exact
all-order scalar compatible test. Every nonresonant coefficient
of h_q is inside chi_q(z,0). In particular the degree4/5 product
in(27) cannot be omitted in this organization.

Here is a precise sufficient analytic target. If there exist
rho>0 and M<infinity independent of all EXISTING q such that

                 ||chi_q||_rho <= M,                  (36)

in the two-variable coefficient l1 algebra, then by its
submultiplicativity

  ||Y_q||_rho<=rho^q exp(q M),
  ||V^(q,sigma)||_(rho,tau)
        <=rho^q exp(q M+tau mu(q))                     (37)

for every tau>=0. The factors2 in(31) cancel |1/(2i)|=1/2.
The accepted fixed-loss Tphi map then bounds the COMPLETE h'
columns, so(37) implies criterion(28), including both angular
signs and every finite array of the independent kernel inputs.
The physical multiplier is handled by the already accepted
reconstruction. There is no additional unpaid synthesis after
(36).

Condition(36) is ONLY sufficient; it is not claimed necessary
for the column norm. Uniform zero-free Goursat branches could
be stronger than analytic column convergence. In particular
neither the algebraic definition(32) nor the finite cancellations
in(27) prove (36).

An even smaller sufficient target is a uniform norm of the COMPLETE
axis logarithm f_q(z)=chi_q(z,0): if ||f_q||_R<=M uniformly, then
||h_q||_R<=R^q exp(qM) directly from h_q=z^q exp(q f_q).
This already gives the complete axis norm and accepted S pays the
whole field, with the fixed-loss Tphi map paying the primed column.
No additional bulk logarithm bound is required after this axis bound.
The two-variable presentation(34)--(35) is a way to determine f_q
from the whole PDE and both walls, not a new synthesis obligation.

Two attempted closures stop at specific places. First, treating
(34) as a Cauchy equation in w leaves the entire unknown boundary
function chi_q(z,0); (35), whose linear leading rotation has
resonant degrees in3N, must still determine it with uniform
analytic bounds. Cauchy estimates for chosen analytic data do
not bound this data. Second, dropping the O(1/q) terms and solving
a limiting phase would leave both the finite-q transport and
the complete two-wall condition uncontrolled. For even one
fixed origin those terms are nonzero; no infinite origin set
is assumed. Thus neither attempt closes(36). This is the exact
next analytic question exposed by the complete scalar field,
not a claim that a convenient asymptotic ansatz already solves it.


## 12. The obstruction holds for every fixed k,kappa>0 in this subfamily

The specialization k=kappa=1 above was only a convenient table.
There is no need to select a new frequency. For arbitrary fixed
k,kappa>0 set Z=kappa z, W=kappa w and K=(k/kappa)^2>0.
In these coordinates the scalar PDE is exactly

  4 V_(ZW)+[K+(1-(Z+W)/2)^(-2)(partial_theta^2+1/4)]V=0,

and the second-wall coefficient is -zeta b/8. The actual phi has
the same dimensionless coefficient u=-(b-1)/48. Thus redo the
SAME finite identities(12)--(16), replacing only Q0=1+xi by K+xi.
The first row becomes

  R1(p)=p b[(b-1)p^2+(18b-6)p+29b+7+3K]/[8(p+3)],
  R1'(p)=p b[12pb+20b+16+3K]/[8(p+3)]>0.               (38)

The p5 and p4 entries of the cancellation table(19) are unchanged.
The p3 entry in its first row is now

  b^2(6Kb+84b^3-901b^2+244b-12)/6144,

and that in its third row is now

  b^2(-3Kb+39b^3+23b^2+31b+6)/3072.

The middle entry is unchanged. The K terms CANCEL in their sum.
Hence(20) and(23) hold for EVERY K>0 with the same leading cubic
coefficient; their O(p2) terms can depend on K. These identities
were checked symbolically with K an indeterminate, through the
same complete recurrence and independent full-column recovery,
not by a frequency sweep. This was the fourth DEFAULT compute
invocation, about two seconds, with script
computation/max2_round19_scalar_closure_k2.py.

Returning to the original variables gives

  R'_(p+9,p)=-9 kappa^11 b^3(b-1)p^3/64+O_(k,kappa,b)(p^2),
  R'_(p+3,p)
    =kappa^5 p b[12pb+20b+16+3(k/kappa)^2]/[8(p+3)]>0.  (39)

Indeed normalized amplitudes scale by kappa^(-p), while the
indicial operator gains kappa^2; a gap3h coefficient therefore
gains kappa^(3h+2). The absolute-path argument in section6 now
holds with those fixed k,kappa. The epsilon grading and parity
argument in section7 also applies unchanged, with
epsilon_hat=epsilon/kappa^4. Thus for ANY fixed k,kappa>0,
a=0,alpha=2pi/3 and a fixed b,r admitting the prescribed origin
and slope, all but at most two epsilon violate the quadratic
all-gap envelope and the corresponding absolute-path bound.

The scalar full-branch equation(34) in the normalized variables
retains its exact form with the final term
(Z/q^2)(K-2bG) in place of (z/q^2)(1-2bG).
Its zw coefficient becomes [b(q+1)(q+2)-K]/[4q(q+1)].
The leading complete-column coefficients displayed in section8
are unchanged. This gives the same surviving signed cancellation
mechanism without changing the original fixed wavenumber.
