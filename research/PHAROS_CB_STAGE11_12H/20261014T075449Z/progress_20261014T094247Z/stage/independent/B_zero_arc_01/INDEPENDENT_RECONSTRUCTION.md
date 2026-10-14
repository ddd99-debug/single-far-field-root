# Independent reconstruction before author-proof exposure

Checker: sub46, bounded B_zero_arc_01 assignment, activation 20261014T075449Z.
Execution backend: PHAROS. This is advice, not native verification or a fact.
Saved before opening either candidate PROOF.md or WHOLE_ZERO_ARC.md.
The candidate STATEMENT.md was already read completely. Thus this is a
statement-informed reconstruction, not a blind review of the statement.
No B02 ENDPOINT_TRANSFER or main derivation has been read.

Inputs actually read: complete accepted payloads e134fee5ad2d6fa8,
2c98210dc59fde04, and 352e15c5acb74e86 from this stage's baseline/native.
Three fresh native fact_get calls returned errors; they were not retried.
The baseline's complete S/P hashes were independently recomputed and match
ENTRY_FACT_BINDINGS.json. The historical AUTHOR_UNVERIFIED wording inside
accepted proof strings is not their current native status. The binding is
the basis for using them as accepted inputs. No appeal to 5c's divided
nowhere-zero-twist conclusion is needed: 352's undivided finite algebra
and finite-tower construction suffice.

## 1. Actual entrance and zero-twist operator

The fields agree only in E. At an exposed transverse curve point the local
common-fluid quadrant is connected and meets E, giving common full own-fluid
jets by smooth boundary limits. Both wall substitutions hold for this jet;
a smooth extension naming it is not a Helmholtz continuation into material.
For every nonzero constant real phase combination, 2c98 gives a nonzero
finite full boundary jet at every wall point. The real phase space has
dimension two: on Rd any nonzero real combination has a nonzero oscillatory
unit-plane contribution plus O(1/R). This applies independently in each
connected own exterior. It supplies neither hidden-fluid equality nor
nonresonance.

With the candidate's frame, set rho=xX+yY, h=1-rho and W=h^(1/2)u.
On a zero-twist interval the metric is h^2 ds^2+dX^2+dY^2. Direct gauge
conjugation gives

    Delta_perp + partial_s(h^-2 partial_s) + k^2+K/(4h^2)
               +rho''/(2h^3)+5(rho')^2/(4h^4).

Its homogeneous transverse operator degrees 0,1,2 are

    O0=partial_s^2+V0, V0=k^2+K/4,
    O1=2rho partial_s^2+2rho' partial_s+(K rho+rho'')/2,
    O2=3rho^2 partial_s^2+6rho rho' partial_s
          +3K rho^2/4+3rho rho''/2+5(rho')^2/4.

All higher operator degrees are irrelevant to the row at n+4 when the
field starts at n. The undivided old transport sets delta=b+f=0, hence
f=-b, on this interval. This uses no division by tau or amplitude.

## 2. Whole lower state and raw row

Write M=n+1, N=(n+1)(n+3), sigma=(-1)^(n/2), r2=X^2+Y^2.
The two axes and harmonicity force a first normal section to be A H_n,
n positive even. Put

    P=-(A''+V0 A)/(4M), t=M ae-b,
    Ua=(Aa)''+V0 Aa, Ue=(Ae)''+V0 Ae,
    Xop=x A''+x'A'+(Kx+x'')A/4,
    Yop=y A''+y'A'+(Ky+y'')A/4,
    Ac=(n^2+3n-1)/3.

The next two sections are

    W_(n+1)=-nA[a C_(n+1)+e H_(n+1)],
    W_(n+2)=r2 P H_n+n t A C_(n+2)+Z H_(n+2).

For the Z=0 particular column at degree n+3, set

    SplusC=n Ua+Yop, SplusH=n Ue-Xop,
    SminusC=-Yop, SminusH=-Xop,
    P3=r2(SplusC C_(n+1)+SplusH H_(n+1))/(4(n+2))
          +r2^2(SminusC C_(n-1)+SminusH H_(n-1))/(8M),
    T1=n[(-c+M e b-Ac a^3)A-aP],
    T2=n[(-g+M a b-Ac e^3)A-eP].

Thus

    W_(n+3)^0=P3+[T1-P3(1,0)]C_(n+3)
                    +[P3(0,1)/sigma-T2]H_(n+3).

Its two needed wall derivatives are

    Z1=n Ue/2-n Xop/(2M)-(n+3)T2,
    Z2=(n+3)T1-n Ua/2-n Yop/(2M).

The FULL Z response, which must be added to this particular column, is

    -(n+2)Z[a C_(n+3)+e H_(n+3)].

It is not permissible to delete Z from the actual tower. Its total
contribution to the next compatibility is K_(n+2) T_(n+2) Z, with
K_j=j(j+2)/(j+1), T_j=tau partial_s+tau'/2+(j+1)delta.
This is zero here because BOTH tau and delta are identically zero. The
complete wall response is essential for the quadratic products to cancel.
The free H_(n+4) coefficient is also absent from this row and remains free.

Let Bgeom=d1-d2+2(ag+ec)-(2ae+3b)(a^2+e^2). Combining the four
lower-section wall shifts simplifies their difference Sigma to

    Sigma/n=Bgeom A+[(n-1)ae-b](A''+V0 A)/(2M)
                 +(ae)'A'+(a e''+e a'')A/2
                 +(-a Xop+e Yop)/(2M).

The cancellation giving the coefficient -(2ae+3b)(a^2+e^2) is exact:
the b coefficient is
[(n^2+5n-2)+M(n+2)-2M(n+3)]/2=-3,
and the ae coefficient is
[-3M^2(n+2)+nM(n-1)+2(n+3)(n^2+3n-1)]/6=-2.

Define

    Zop=x(Aa)''-y(Ae)''+x'(Aa)'-y'(Ae)'
                   +[(Kx+x'')a-(Ky+y'')e]A/4,
    G=xy A''+(xy)'A'+[Kxy/4+(x y''+y x'')/4+5x'y'/12]A.

The angular projection against sin((n+4)theta) on [0,pi/2] gives

    Rraw/[n(n+4)]=Sigma/n-[(tA)''+V0 tA]/[2(n+3)]
                                  +Zop/[2(n+3)]+G/(2N).

This is the UNDIDVIDED finite raw formula, specialized with tau=delta=0.
It follows as well from O0,O1,O2 above: the radial P H_n part has zero
projection, the C_(n+2) projection is (n+4)/(2(n+3)), and the lower
C_(n-2) projection is (n+4)/(6M), including C_0 when n=2.

Multiplying the last expression by N yields the following coefficients:

    A'': -2ae-b-ax+ey+xy/2 = C,
    A': 2M(ae)'+M b'+M(xa'-ye')-ax'+ey'+(xy)'/2
          =C'+(n+2)D,
    A: N B+M D'/2+V.

For the last equality, the second derivatives of a,e,b first give
M(ae''+ea'')-M^2 a'e'+M b''/2, which equals
-N a'e'+M[2(ae)''+b'']/2. The remaining derivative terms give
M(xa'-ye')'/2. The potential terms are exactly

    (-2ae-b)(k^2+K/4)+[-a(Kx+x'')+e(Ky+y'')]/4
                      +Kxy/8+(x y''+y x'')/8+5x'y'/24
      =(K/4)C-(2ae+b)k^2+(-ax''+ey'')/4
                      +(xy''+yx'')/8+5x'y'/24.

Thus the proposed C,D,B,V and factor n(n+4)/N are obtained independently
from the smooth raw row, with all derivative, wall, curvature and k terms.

## 3. Actual conormal currents and phase alternatives

On wall1 the true normal formula is
q1=h^-1/2 sqrt(1+f1_r^2+f1_s^2/h^2) W_Y|wall1;
on wall2 it is the corresponding real positive factor times W_X|wall2.
This follows by differentiating the zero trace; the derivative of the
gauge contributes zero because W=0 on the wall.
Through degree n+1, all unlisted terms below are real geometric multiples
of A:

    q1=nA r^(n-1)+real*A r^n+[nP+(n+2)Z+real*A]r^(n+1)+O(r^(n+2)),
    q2=-sigma nA r^(n-1)+real*A r^n
                   +[-sigma nP+sigma(n+2)Z+real*A]r^(n+1)+O(r^(n+2)).

Hence longitudinal current starts at n^2 w r^(2n-2), w=Im(bar A A'),
on both walls. The next transverse coefficient is 2Im(bar a c) for
q=a r^p+b r^(p+1)+c r^(p+2) when b is a real multiple of a.
Since Im(bar A P)=-w'/[4(n+1)], this yields exactly

    +2n(n+2)Im(bar A Z)-n^2 w'/[2(n+1)]  (wall1),
    -2n(n+2)Im(bar A Z)-n^2 w'/[2(n+1)]  (wall2).

Taking Im(bar A L_n A) gives (Cw)'+(n+2)D w=0. On C!=0 it integrates
as stated. A two-dimensional leading coefficient image consists of two
independent real solutions of this regular second-order equation, so its
Wronskian is nowhere zero. Otherwise one constant phase rotation removes
the leading imaginary section; finite full boundary order gives a later
finite even origin. No uniform lower bound on the leading amplitude was
assumed. When C=0,D!=0 the leading equation is first order and its real
solution space has dimension one.

For two distinct origins n<m, subtraction of the real equations gives,
with S=n+m+4, Q=A_n A_m and W=A_n A_m'-A_m A_n',

    (CW)'+S D W/2=-(m-n)[(DQ)'+2S BQ]/2.

The forcing is genuine. If C=0,D!=0, set E0=V-B-D'/2. Writing l+2=t,
the logarithmic derivative is -[tB+D'/2+E0/t]/D. Its difference gives
W=(m-n)[E0/((n+2)(m+2))-B]Q/D. Real constant conormal multipliers
scale Q and W by the same factor, preserving these equations.

## 4. Flat-ideal two-index argument

At s0 pass to the differential quotient of smooth germs by germs flat
there, equivalently their formal Taylor series. This does NOT replace
flat germs by zero germs on a neighborhood. Multiplication by smooth
coefficients, finite differentiation, the transverse polynomial right
inverse of Delta, and finite wall substitution all preserve the ideal.
The exact complete tower of accepted 352, proof section6, has precisely
these operations. If tau is flat, accepted 352 also makes delta flat;
the quotient has the same zero-twist raw rows as above.

For each nonzero actual real phase take the least transverse degree n
whose coefficients are not all flat at s0. It exists by 2c98. Lower
sections disappear only in this quotient. The first remaining section
is A H_n with n positive even and nonzero formal A. Write A=a_m t^m+...
with a_m!=0. The raw row is L_n A=0 modulo flat functions, even though
the lower actual section germs and their forced successors may be nonzero.

If C=C'=D=0 at s0, the coefficient of t^m is a_m times

    c m(m+1)+(n+2)d m+(n+1)(n+3)b+(n+1)d/2+v.

Here C=c t^2+..., D=d t+..., B=b+..., V=v+.... Thus each phase gives
one pair (n,m) in the proposed R*. If two independent actual phases
give the same pair, cancel that one nonzero REAL leading coefficient
by a constant real combination. The combination remains a nonzero
actual phase. Its first pair is either (n,m'>m) or (n'>n,m'), hence is
different; finite boundary order guarantees termination. This proves
two DISTINCT pairs, not necessarily two distinct normal degrees.

The coefficient vector of (c,d,b) is
[m(m+1),(n+2)m+(n+1)/2,(n+1)(n+3)]. It is injective on the indicated
integer pairs: its last entry determines n, and its first determines m.
Subtracting two indicial equations therefore gives a NONZERO rational
linear relation among c,d,b, after v cancels.

## 5. Geometric tests and straight-arc arithmetic

Writing e=15b+3d/2+v, the indicial value equals

    e+c m(m+1)+d[(n+2)m+(n-2)/2]+b[(n+1)(n+3)-15].

Under the proposed common sign each summand is nonnegative. Strict e
leaves no roots. If e=0, all m>=1 are excluded by 2c+4d>0 and all
n>=4,m=0 by 20b+d>0. Only (2,0) can remain, which is insufficient
for the two-dimensional actual phase space. The interval C=D=0
test is its special case c=d=0.

On a straight zero-twist arc x=y=0, C=-2ae-b, D=-C', V=k^2 C.
At C=C'=0, d=-2c and v=0. The indicial polynomial factors as

    I_n(m)=c(m-n-1)(m-n-2)+(n+1)(n+3)(b-c).

The first product is nonnegative for integral m. This proves the
proposed sign test. If c!=0, one root already forces

    b/c=1-(m-n-1)(m-n-2)/[(n+1)(n+3)] <=1.

The denominator is odd and the subtracted numerator is even, so after
reduction numerator and denominator are both odd, including negative
numerators. These are point statements. If only tau is flat, the
Taylor-quotient argument extends them, not the exact interval ODEs.

## 6. Whole-loop consumer and exact energy borderline

This part requires tau=0 on the ENTIRE original loop. For real periodic A,
integration by parts of A L_n A gives

    0=-integral C(A')^2+integral[H+(N-15)B]A^2,
    H=15B+V-D'/2.

Under epsilon C>0, epsilon H<=0 and epsilon B<=0 this forces A'=0.
A nonzero origin is therefore a constant, and the original equation
also forces D'=0 once its energy potential vanishes. If H or D' is not
identically zero there is no origin. If H=D'=0 and B is not identically
zero, only n=2 can have an origin, with a one-dimensional constant
leading space. The two real phases cannot both survive there: cancel
their leading constants and use finite order for the remaining phase.

The exact unexcluded first-row case is B=H=D'=0. It gives V=0 and
constant D; the energy identity forces every periodic solution of every
L_n to be constant. The constant kernel is one-dimensional at each
positive even n, so this test supplies no exclusion of that borderline.

## 7. Pending author comparison

The next-row subclass and all-flat limitation have not yet been read in
the author proof. They must be checked after preserving this file.
No conclusion about those parts is recorded here. The reconstruction
above establishes the checks to be compared against the frozen author's
whole object; it is not a new fact or a general uniqueness conclusion.
