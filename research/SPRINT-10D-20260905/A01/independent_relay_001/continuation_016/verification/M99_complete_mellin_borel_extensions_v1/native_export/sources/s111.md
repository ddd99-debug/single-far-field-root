# Proof of the Mellin representation and exact closure boundaries

AUTHOR_CANDIDATE, not fresh-verified. The abstract results below are
self-contained. The application to complete normalized Y/H symbols depends
on the explicit native growing-truncation theorem in Section 1. That source
is supplied unchanged, with its current hash; its pending fresh review is
not assumed to have succeeded. The root's endpoint theorem is not used.

## 1. Exact input and the sole new Bessel dependency

Gamma on positive arguments is its Euler integral. J is defined by

    J_nu(r)=(r/2)^nu sum_(k>=0) (-r^2/4)^k/[k! Gamma(nu+k+1)].

Y is the usual connection quotient
[cos(pi nu)J_nu-J_(-nu)]/sin(pi nu), with removable limits at integer
nu; H^(1)=J+iY and H^(2)=J-iY. All argument powers are positive-real powers
using the real logarithm. The frozen native Lemma 1 defines

    A=Gamma(nu)(r/2)^(-nu)/pi,
    E=pi(r/2)^(2nu) P/[Gamma(nu)Gamma(nu+1)],
    P=sum_(k>=0)(-u)^k/[k!(nu+1)_k], u=r^2/4,

and proves, away from integer nu and then with the complete removable limits,

    B^Y=-Y/A=S-cot(pi nu)E,
    B^+=H^(1)/(-iA)=S+(i-cot(pi nu))E,
    B^-=H^(2)/( iA)=S+(-i-cot(pi nu))E.               (8)

The separate falling series S is not substituted for the complete functions.
For x=Re nu>=1024, |Im nu|<=2x, 0<r<=8, t=x-1/2 and
128<=N<=t/2, native Theorem 2 states, for all three complete B functions,

    |B^bullet-S_N| <= 2(32/t)^N/N!+5 Bcap(t) exp(16/t),
    Bcap(t)=pi t^(1-2t) exp((6+log16)t+6),
    S_N=sum_(k=0)^(N-1) u^k/[k! product_(j=1)^k(nu-j)]. (9)

Its proof retains the connection terms through cylindrical-integer crossings
and uses removability and the maximum principle there. It also gives
|B^bullet-1|<1/16 on that domain. We invoke precisely (9), not a real-order
leading formula or a claim about the infinite S series. No new verification
of the entire old blueprint is claimed here.

For nu=n+1/2 with integer n sufficiently large, take N=floor(n/2).
This is admissible in (9), with t=n, and uniformly for 0<r<=8 its error is

    exp(-n log n+O(n)).                              (10)

Indeed log N!>=N log N-N follows by comparison with the integral of log x;
the logarithm of the first term is -2N log n+O(n), and that of the second
term is -2n log n+O(n). Adjusting constants for parity and finitely many n
gives (10). Hence this error is O_T(exp(-Tn)/n) for every fixed T>0:
eventually -n log n+C n<=-Tn-log n. This is an explicit consequence of
the whole-function bound (9), and includes radiation and connection terms.

## 2. Exact finite beta representation

For real nu>k>=1 the beta integral gives

    integral_0^1 t^(nu-k-1)(1-t)^(k-1)dt
       =(k-1)! Gamma(nu-k)/Gamma(nu)
       =(k-1)!/product_(j=1)^k(nu-j).                 (11)

One may obtain (11) directly by k-1 integrations by parts starting from
integral_0^1 t^(nu-k-1)dt=1/(nu-k); the endpoints vanish because
nu-k>0. Thus no continuation of a divergent beta integral is used.
For our retained indices k<=N-1<nu, all these hypotheses hold. Set

    K_u(t)=sum_(k>=1) u^k(1-t)^(k-1)t^(-k)/[k!(k-1)!].

Equation (11), with only a finite sum, yields

    S_N=1+integral_0^1 t^(nu-1) K_(u,<N)(t)dt,       (12)

where K_(u,<N) has k=1,...,N-1. The exponent nu-1 outside the kernel
and the factor t^(-k) inside are both necessary.

Fix theta in (0,1), and let U=16 so that 0<=u<=U. Positivity of the
absolute majorant and (1-t)^(k-1)<=1 give

    integral_0^theta t^(nu-1)|K_(u,<N)(t)|dt
      <=sum_(k=1)^(N-1) U^k theta^(nu-k)
                                  /[k!(k-1)!(nu-k)]
      <=(2/n) theta^(n+1/2)
                      sum_(k>=1)(U/theta)^k/[k!(k-1)!]. (13)

The last denominator estimate is valid since nu-k>=n/2, and the displayed
sum is finite for fixed theta. This proves the stronger missing-beta-tail
bound O_theta(theta^n/n), uniformly in the radius. There is no extension
of (11) to the nonretained indices k>=nu.

On [theta,1] the series defining K converges absolutely uniformly. Put
v=U/theta. Its unretained contribution satisfies

    integral_theta^1 t^(nu-1)|K_u-K_(u,<N)|dt
      <=(1/nu) sum_(k>=N) v^k/[k!(k-1)!].            (14)

For N sufficiently large relative to v, the successive ratio
v/[k(k+1)] is at most 1/2, so the sum is bounded by
2 v^N/[N!(N-1)!]. Its logarithm is -n log n+O_theta(n). Equations
(10), (12)--(14) prove

    B^bullet_n=1+integral_theta^1 t^(nu-1)K_u(t)dt
                           +O_theta(theta^n/n).      (15)

Since nu=n+1/2, converting the measure to t^n dt multiplies K by
t^(-1/2), as in the statement. Constants in (13)--(15) are common to
all three complete B functions and every radius 0<r<=8. The estimate
is asymptotic in n; its threshold may depend on theta. The hypothesis
0<r<=8 is retained because it is the exact radius range in (9).

## 3. The rising J series and the exact half-unit powers

For nu>-1 and integer k>=1 the beta identity instead gives

    1/(nu+1)_k = [1/(k-1)!]
                         integral_0^1 t^nu(1-t)^(k-1)dt. (16)

The series with coefficients (-u)^k/[k!(k-1)!] is bounded absolutely
uniformly for 0<=t<=1 and 0<=u<=U. Thus it can be integrated termwise
against the integrable t^nu, giving the exact identity

    P=1+integral_0^1 t^nu J_u(t)dt,
    J_u(t)=sum_(k>=1)(-u)^k(1-t)^(k-1)/[k!(k-1)!].   (17)

The missing interval [0,theta] is at most
C_U theta^(nu+1)/(nu+1), so it is O_theta(theta^n/n). In the t^n dt
convention the kernel is t^(1/2)J_u(t), not t^(-1/2)J_u(t).

Define the entire function

    Phi(z)=sum_(j>=0)z^j/[(j+1)!j!].

Uniform convergence on compact subsets follows from its term ratio
|z|/[(j+2)(j+1)]. Reindexing k=j+1 gives

    K_u(t)=(u/t) Phi(u(1-t)/t),
    J_u(t)=-u Phi(-u(1-t)).                          (18)

These formulas prove local holomorphy at all t>0, including t=1; the
fractional factors are on their branch positive on the positive axis.
Set t=exp(-s). A t^n dt integral has the Laplace kernel
k(s)=exp(-s)K(exp(-s)). Inserting the two fractional powers proves

    k^B_u(s)=exp(-s/2)K_u(exp(-s))
            =u exp(s/2)Phi(u(exp(s)-1)),
    k^J_u(s)=exp(-3s/2)J_u(exp(-s))
            =-u exp(-3s/2)Phi(-u(1-exp(-s))).         (19)

Both are entire in s, and jointly entire in u and s. Their compact-s
bounds are uniform for 0<=u<=16. For a normalization check,

    k^B(0)=u,    (k^B)'(0)=(u+u^2)/2,
    k^J(0)=-u,   (k^J)'(0)=(3u+u^2)/2.              (20)

These match directly the first two inverse-n coefficients of the falling
and rising series, respectively. The exact diagnostic script checks more
orders rationally; (11)--(19), not that diagnostic, prove the identities.

## 4. The right local symbol class

Fix R>0. Let A_R be the sequences modulo arbitrary finite initial entries
admitting a polynomial p and a holomorphic function k on the complex disk
|s|<R such that for every real T in (0,R)

    a_n=p(n)+L_T k(n)+E_T(n),
    L_T k(n)=integral_0^T exp(-ns)k(s)ds,
    |E_T(n)|<=C_T exp(-Tn) for sufficiently large n.  (21)

Constants and thresholds may depend on T. The bounded subclass has p
constant; it is denoted M_R. For entire k and all T>0 write A_ent and
M_ent. No statement here exchanges n->infinity with T->infinity.

The finite Taylor expansion of k and direct integration imply, for each
fixed m>=0 and T in (0,R),

    a_n=p(n)+sum_(j=0)^m k^(j)(0)n^(-j-1)
                                      +O(n^(-m-2)). (22)

To see this, on a smaller positive interval expand through degree m with
bounded Taylor remainder C s^(m+1), whose Laplace integral is at most
C (m+1)! n^(-m-2). The part away from zero is exponentially small.
The integral of each s^j/j! to infinity is n^(-j-1), and its tail after
a fixed positive endpoint is exponentially small times a fixed polynomial
in 1/n. This proves (22) without an infinite asymptotic summation.

If two pairs (p,k) represent the same sequence, (22) first makes the
polynomial difference zero. At the first differing derivative it would
give a nonzero leading inverse power of n. That is impossible for an
exponentially small difference. Every derivative therefore agrees, and
analyticity identifies the germs (and the kernels on any common disk).
This proves uniqueness of the polynomial and germ, not uniqueness of
the exact sequence: a nonzero sequence exp(-n^2) has pair (0,0) in A_ent.

The all-T condition in (21) is deliberate. If only an expansion with
error O(exp(-T0 n)) is known, multiplication by n may turn its error into
n exp(-T0 n), outside the same bound. For example a_n=exp(-T0 n)
has zero analytic germ, whereas n a_n is not O(exp(-T0 n)). Both satisfy
every smaller cutoff T<T0. Equivalently, in Mellin form a slightly larger
theta absorbs a fixed polynomial loss. Our Bessel symbols admit every
T>0, so there is always such a margin.

## 5. Addition, fixed shifts, and multiplication

Addition is immediate, on the smaller common disk. For a fixed integer j,
n+j is eventually positive, and

    a_(n+j)=p(n+j)+L_T(exp(-j s)k(s))(n)+O_T(exp(-Tn)). (23)

The factor exp(-jT) is a fixed constant for the shifted remainder; negative
j changes only the finite threshold. Holomorphy and entirety are preserved.

Termwise complex conjugation replaces every polynomial coefficient by its
conjugate and k by k^sharp(s)=conjugate(k(conjugate(s))). This function
is holomorphic on the same disk, as follows from its conjugated Taylor
coefficients, and is entire when k is entire. On the real integration
segment its value is exactly conjugate(k(s)), so conjugating (21) proves
closure with unchanged error bounds. No antiholomorphic kernel is used.

For analytic k,h define

    (k*h)(s)=s integral_0^1 k(ts)h((1-t)s)dt.         (24)

Local uniform boundedness and differentiability under this fixed finite
integral show holomorphy for |s|<R, and entirety when both kernels are
entire. This is the straight-segment convolution. For real s>=0 it is
the usual Volterra integral.

For bounded symbols with constants c,d, multiply their representations
at a fixed cutoff T. The product L_T k L_T h is a double integral over
[0,T]^2. The triangle v+w<=T is exactly L_T(k*h); its complementary
triangle is bounded by C_T exp(-Tn), since v+w>=T and both factors are
bounded on [0,T]. All products involving one remainder are of that same
exponential size because c+L_T k and d+L_T h stay bounded. Consequently
the product germ is

    (cd, c h+d k+k*h).                               (25)

The assertion is valid for every T<R, proving M_R is an algebra.
Different radii are handled by restriction. Entire kernels stay entire.

## 6. Polynomial multiplication, with the necessary enlarged part

Let Q(n)=sum_(j=0)^d q_j n^j. Fix a desired T<R and choose T1 with
T<T1<R. Integration by parts at the larger cutoff gives

    n L_(T1)k = k(0)+L_(T1)k' -exp(-nT1)k(T1).

Iteration yields

    n^j L_(T1)k
      =sum_(h=0)^(j-1) n^(j-1-h)k^(h)(0)
        +L_(T1)k^(j)
        -exp(-nT1)sum_(h=0)^(j-1)n^(j-1-h)k^(h)(T1). (26)

Every polynomial times exp(-nT1) is O(exp(-nT)); the same holds for
Q(n)E_(T1)(n). Replacing the remaining integral endpoint T1 by T costs
O(exp(-nT)), because the derivatives are bounded on [T,T1]. Therefore
for a bounded (c,k), Q a has exactly the polynomial and kernel in (6).
For general polynomial p replace c Q by p Q; the rest is unchanged.
This proves polynomial multiplication in A_R. It proves the same statement
in A_ent by taking any T1>T. The unique polynomial-part result from
Section 4 shows that Q a is in M_R exactly when that polynomial is constant.

A general product (p+Lk+E)(q+Lh+E) is now handled by pq, the two
polynomial-times-Laplace terms just proved, and the Laplace product (25).
Choose the larger cutoff before multiplying to absorb polynomial times
remainders. This proves A_R and A_ent are algebras. It also explains why
an unqualified claim of bounded closure under n multiplication is false.

## 7. Division by a fixed nonzero polynomial

For a constant nonzero polynomial division is scalar multiplication.
For a polynomial Q of positive degree, it has finitely many complex roots
lambda with multiplicities, and 1/Q admits the proper partial fraction form

    1/Q(z)=sum_(lambda,m) A_(lambda,m)/(z-lambda)^m.

For real n>max Re lambda, direct integration gives

    1/(n-lambda)^m
       =integral_0^infinity exp(-ns) exp(lambda s)
                                      s^(m-1)/(m-1)! ds. (27)

This follows from the elementary Gamma integral after scaling, first for
real n-lambda>0 and then by differentiation or analyticity in that half-plane.
Thus 1/Q(n) has entire kernel

    k_Q(s)=sum_(lambda,m) A_(lambda,m)
                                exp(lambda s)s^(m-1)/(m-1)! .

For each fixed T, the integral tail after T is O_T(exp(-Tn)) for all
sufficiently large n: put s=T+v and use n-max Re lambda>=1 to dominate
the remaining exponential-polynomial integral. Hence 1/Q belongs to M_ent
with constant zero. Multiplication by this symbol and the algebra theorem
prove division by Q in A_R and A_ent. Only finitely many integer poles
can occur, and those entries are explicitly outside the asymptotic claim.
For bounded a, division by a positive-degree Q is still bounded and tends
to zero. This is not an assertion about a polynomial depending on n beyond
the fixed polynomial itself, or about an accumulating family of its roots.

## 8. Nonzero-constant reciprocal by an analytic convolution resolvent

Let a have (c,k) in M_R, with c!=0. Formula (22) shows a_n->c, so
|a_n|>=|c|/2 eventually and its reciprocal is well defined. Let k^{*1}=k
and k^{*(m+1)}=k*k^{*m}. On any closed disk |s|<=r<R put
K=max|k(s)|. The iterated simplex integral gives

    |k^{*m}(s)|<=K^m |s|^(m-1)/(m-1)!.              (28)

For completeness, scale each of the m nonnegative segment coordinates by
s. Their sum is one; the (m-1)-simplex has volume 1/(m-1)!, and all
arguments lie in |s|<=r. Induction using (24) gives the same bound.
Consequently

    h=sum_(m>=1)(-1)^m c^(-m-1) k^{*m}

converges normally on every compact subdisk, with the majorant
(K/|c|^2) exp(K|s|/|c|). The kernel h is holomorphic there, and is entire
if k is entire, since this argument applies on each finite disk. Termwise
convolution is justified by normal convergence and proves exactly

    c h+(1/c)k+k*h=0.                               (29)

Now fix T<R and set b_n=1/c+L_T h(n). Applying the same finite double-
integral decomposition used for (25), together with the actual expansion
of a at T, gives a_n b_n=1+O_T(exp(-Tn)); (29) cancels the whole local
kernel. Dividing the error by a_n, bounded away from zero, proves

    1/a_n=1/c+L_T h(n)+O_T(exp(-Tn)).                (30)

This holds for every T<R, or every T>0 in the entire-kernel case. It
inverts the actual sequence eventually, not merely a formal expansion.
Nevertheless its exponentially flat remainder is not specified by h.

Without c!=0 this particular conclusion fails: the nonzero sequence
a_n=exp(-n^2) belongs to M_ent with zero germ, but its reciprocal grows
exp(n^2) and cannot belong to A_R, whose elements have at most polynomial
growth on positive integers. If a zero-constant symbol has a first nonzero
analytic coefficient, one can separately normalize by a power of n and
apply (30); that additional hypothesis is not needed here and is not
silently presumed for flat symbols.

## 9. Bessel closure, ratios, and the actual flat radiation

Sections 2--3 put every complete normalized B^Y,B^+,B^- and normalized J
integer symbol in M_ent, with constant one and the kernels (19). Finite
sums/products, fixed integer shifts, polynomial weights/divisors and the
eventually defined inverses covered above therefore have the claimed
polynomial/entire-kernel representations. The inverse of each B symbol
is valid for all sufficiently large n, by its constant one, or directly
by the nonzero bound accompanying (9). Constants for the initial Bessel
representations are uniform for r in (0,8]. They remain uniform on fixed
compact radius/parameter sets through finite operations when coefficient
bounds and the constants inverted have common positive lower bounds.

For the spherical functions y_n(r)=sqrt(pi/(2r))Y_(n+1/2)(r), the exact
normalizer contributes to a ratio of radii a,b the factor

    sqrt(a/b) (a/b)^(n+1/2)=(a/b)^(n+1).

The common minus sign for Y, or the common +/-i sign for each H branch,
cancels. This proves the exact normalized ratio identities in the statement.
Since all three B kernels coincide, their ratio germs coincide as well.
No geometric prefactor is claimed to belong to the bounded germ class
when it grows; that prefactor is displayed and factored explicitly.

There is also a concrete denominator consequence. Put alpha=a/b and write
R_n=q_n/alpha^(n+1) for any of the three radial quotient branches. Its
constant is one. For a fixed nonzero integer j,

    (q_(n+j)-q_n)/alpha^(n+1)=alpha^j R_(n+j)-R_n.    (32)

Closure under shifts and addition gives constant alpha^j-1 and an entire
kernel for (32). If a!=b, this constant is nonzero because alpha>0 and
j!=0. Thus (32) is nonzero for all sufficiently large integers and its
reciprocal has the entire convolution-resolvent kernel from Section 8.
No statement on zero-free complex-order regions follows from this integer
argument. Similarly (q_n^+-q_n^-)/alpha^(n+1) has zero entire germ; fixed
polynomial/rational factors and division by these normalized shifted
differences preserve its zero germ whenever the stated eventual divisors
are nonzero. This retains an exponentially flat actual sequence, not a
claim that it vanishes.

The identical germs do not erase radiation. From the COMPLETE identities
(8), for every noninteger nu, and hence for every nu=n+1/2,

    B^+_n-B^-_n=2i E(nu,r).                          (31)

For each fixed r>0, the rising series satisfies
|P-1|<=exp(u/(nu+1))-1<1 for sufficiently large n. Its value is real
there, so P>0. The other factors of E are strictly positive real; hence
(31) is nonzero for all sufficiently large n. The difference nonetheless
has zero Mellin germ and remainder O_T(exp(-Tn)) for EVERY fixed T,
because the two complete B representations share the same kernel. This
provides an actual Bessel counterexample to identifying the complete
integer symbol with its analytic Mellin germ.

Finally, even an ENTIRE kernel does not authorize an integral to infinity.
For u>0 and real s>=log2, all terms of k^B(s) in (19) are positive. Fix
any real n and choose an integer j>=0 with j+1/2>n. The jth term alone is

    >= u^(j+1) 2^(-j) exp((j+1/2)s)/[(j+1)!j!].

Thus exp(-ns)k^B(s) has a positive exponentially increasing lower bound,
and its integral over [0,infinity) diverges. Every representation proved
here is a finite-cutoff identity with a controlled exponentially small
error. No holomorphic interpolation of the actual radiation blocks, no
complete signed contour estimate and no lower bound for the physical
mismatch is supplied. The first unclosed application is still to show
that the COMPLETE desired actual signed combination, including both
radii and every mixed/angular/radial operation needed there, has the
appropriate endpoint representation with a nonzero effective germ.
