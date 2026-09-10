# Complete proof and adversarial scope

This note proves T1--T3 of STATEMENT.md. All new results are AUTHOR candidates.
The two exact scalar-to-operator identities below are independent of any
Bessel asymptotic or native verification. The conditional application to
the actual radial quotient retains the supplied Bessel hypotheses explicitly.

## 1. The exact angular matrix

Rodrigues' polynomial formula gives

 S_l(w)=2^(-l) sum_(s=0)^floor(l/2)
          (2l-2s)!/[s!(l-s)!(l-2s)!] w^(l-2s).           (1)

It also follows by substitution into the Legendre recurrence with S_0=1,
S_1=w. In particular every coefficient is nonnegative and

 [w^n]S_(n+2s)/L_n=(n+1/2)_s/s!.                       (2)

One checks (2) by writing the factorial quotient in (1); both sides at
s=0 are one and their ratios at consecutive s are (n+s+1/2)/(s+1).
For convergence it is enough to use the rotated recurrence

 (l+1)S_(l+1)=(2l+1)w S_l+l S_(l-1).

For |w|<=r it implies |S_l(w)|<=(2r+1)^l: the induction step uses
2r+(2r+1)^(-1)<=2r+1, with the exact recurrence coefficients bounded
by 2 and 1. The cases l=0,1 hold directly. Thus factorial decay of Z_l
gives absolute locally uniform convergence of sum Z_l S_l. On the circle
of radius one about each w in a fixed compact disk, Cauchy's derivative
formula gives the same convergence for every fixed derivative d. No
smooth-to-analytic extension assumption is being imported.

Taking the coefficient of w^(n+d) in the undifferentiated sum using (2),
and then differentiating, gives (A). This includes d=1 for the derivative
Legendre radial basis and d=2 for the actual commutator factors. Setting
Z_l=0 for l<2 does not set low Taylor coefficients to zero: every term
Z_(n+d+2s) in (A) still contributes.

## 2. Discrete functional calculus, with no order interpolation

Differentiate the Legendre ODE and rotate its variable to obtain

 L S_l'=l(l+1) S_l',
 L=(1+w^2)D^2+4wD+2,
 L w^N=(N+1)(N+2)w^N+N(N-1)w^(N-2).                   (3)

On either finite parity polynomial space the eigenvalues are distinct.
Given any finite set of values q_l, its interpolation polynomial in these
eigenvalues defines exactly the operator Q S_l'=q_l S_l'. This finite
polynomial construction does not ask for a function q(nu) at noninteger nu.

For completeness, the resolvent matrix entry from input degree n+2j to
output degree n is

 ((n+2j)!/n!) / product_(h=0)^j (z-lambda_(n+2h+1)).    (4)

Indeed solving (z-L)v=w^(n+2j) successively in descending degree gives
(4); the only lower entries in (3) are N(N-1). Partial fractions of (4)
have coefficients 1/product_(k!=h)(lambda_h-lambda_k). Applying polynomial
interpolation to any specified q_l therefore yields exactly the divided
difference in (B). This proves (B) first on all polynomials.

Let x_h=lambda_(n+2h+1), 0<=h<=j. For h!=k,

 |x_h-x_k|=2|h-k|(2n+2h+2k+3)>=(4n+10)|h-k|.          (5)

The lower bound uses h+k>=1 whenever the indices differ. The barycentric
formula and |q_(n+2h+1)|<=M rho^(n+2+2h) give

 |q[x_0,...,x_j]|
 <= M rho^(n+2)(1+rho^2)^j/[(4n+10)^j j!].             (6)

For j=0 the same formula is its trivial endpoint bound. Inserting
|f_(n+2j)|<=C T^(n+2j)/(n+2j)! proves absolute convergence of (B), and

 |[w^n]Qf|
 <=CM rho^2 (rho T)^n/n!
                 exp(T^2(1+rho^2)/(4n+10))
 <=CM rho^2 exp(T^2/5)(rho T)^n/n!.                    (7)

Summing (7) proves (C). Taylor polynomial approximants to f obey the same
coefficient bound. Dominated convergence in the two sums (n,j) gives their
locally uniform Q limit, so (B) is the unique extension obtained this way.
It is therefore a complete operator on this exponential coefficient class,
not a finite spectral cutoff.

It also agrees with the convergent original spectral action. One direct
way to see this is to rotate w=-it and take an antiderivative f. Its Taylor
derivatives on [-1,1] obey bounds C_1 K^l, for a fixed enlarged K, because
|f_n|<=CT^n/n!. Integration by parts in Rodrigues' formula bounds the
Legendre coefficients of that antiderivative by C_2 K_2^l/l!. Differentiating
its Legendre series gives the S_l' series of the original f. More explicitly,
Rodrigues writes P_l=(2^l l!)^(-1)D^l(t^2-1)^l. All boundary terms vanish
in those l integrations by parts, and |t^2-1|<=1 on [-1,1]; the normalization
(2l+1)/2 adds only a polynomial factor, absorbed by enlarging K_2. The lth
derivative of the antiderivative is bounded by C T^(l-1)exp(T) for l>=1,
with the constant term harmless. Thus the asserted factorial estimate is
uniform for all Taylor approximants. Multiplication by q_l and the polynomial
bounds from Section1 preserve local uniform convergence. Passing the finite
polynomial identities to this limit proves spectral agreement.

## 3. The precise spectral Mellin integral

For q_l=t^(l+1), (B)--(C) define P_t on the same entire inputs. Its polynomial
action satisfies P_t P_u=P_(tu). To extend that equality, approximate f by
Taylor polynomials f_N. Formula (7) bounds P_u f_N in a common coefficient
class C' (uT)^n/n!, uniformly in N, and its coefficients converge to those
of P_u f. Applying (B) once more permits dominated convergence. Hence the
semigroup law holds on the whole class. The operator commutes with parity,
since it preserves both polynomial parity sectors and their limits.

For (D), fix T>0 first. If the Mellin formula was initially stated only for
l>=l_0, define epsilon_l,T by that exact formula for every smaller l>=1
and increase C_T to the maximum of finitely many required quantities.
This makes (D) exact at every index without changing its tail estimate.

For each eigenvector S_l',

 exp(s)P_(alpha exp(-s))S_l'
       =alpha^(l+1)exp(-ls)S_l'.                       (8)

Thus (E) follows immediately on polynomials. On 0<=s<=T the multiplier
in (8) is bounded by alpha^(l+1); k is continuous and bounded on this
compact segment. Formula (7) therefore gives an integrable uniform entire
majorant, for f and all its Taylor approximants, so passing to the limit
proves the exact entire identity (E). This argument uses the whole finite
integral and the whole spectral remainder. It never integrates k to infinity.

The remainder bound is

 |alpha^(l+1)epsilon_l,T|
       <=C_T exp(T)(alpha exp(-T))^(l+1).              (9)

Applying (C) with rho=alpha exp(-T) proves the stated type bound, first
with any coefficient rate greater than type(f), then by decreasing that
rate. Such coefficient rates are available by Cauchy's estimate and the
elementary factorial estimate explained in Section6 below.

On polynomial spaces the square root of L+1/4 has eigenvalues l+1/2,
which defines N without an analytic functional calculus beyond these
finite spaces. Equation (3) gives N S_l'=l S_l', and hence P_t=t exp(log(t)N).
It is a spectral semigroup, not the dilation generated by wD. Directly,

 S_1'=1, S_3'=(15w^2+3)/2,
 w^2=(2/15)S_3'-(1/5)S_1'.

This proves (F), and identifies a nonzero lower Taylor coefficient for every
0<t<1. An ordinary Taylor coefficient multiplier cannot produce that term
from w^2 at all. Formula (F) is an exact matrix obstruction; it does not by
itself exclude a special identity on a particular entire carrier.

If the normalized scalar sequence r_l has zero entire germ and zero constant,
then the whole q_l obeys (9) for EVERY fixed T>0. The type of Qf is therefore
at most alpha exp(-T)type(f) for every such T, so it is zero. This is a valid
statement about the complete Qf in that special case. By contrast the
remainder R_T for a general nonzero germ depends on T. Its fixed-T bound
cannot be relabelled as a zero-type bound by changing T. Nor does type-zero
Qf imply that e^(gamma w)Qf has type zero. For example Qf=1 would already
give type gamma for that product.

## 4. What is and is not closed in the scalar theorem

The supplied kernel theorem proves closure of sequences at one index n:
products a_n b_n correspond to composition of ordinary Taylor coefficient
multipliers M_a M_b. It does not assert closure of physical products of
their input fields. Even the entirely elementary symbol a_n=1/(n+1), with
entire Laplace kernel exp(-s), gives

 M_a(z*z)=z^2/3,  (M_a z)(M_a z)=z^2/4.                (10)

Nor are the infinitely many shifts n+2j in (B) among the finitely many
fixed shifts handled by that theorem. A uniform normally convergent
operator argument would be needed to pass an entire family of scalar
representations through (B). Equation (E) gives one rigorous operator
identity; it shows exactly which semigroup takes the place of a guessed
dilation. It does not make the semigroup or the resulting products into a
Taylor multiplier on an arbitrarily selected common carrier.

In particular the complete angular identity used in the supplied actual
source is

 C_r=[F_V''(-w)F_D(w)+F_V''(w)F_D(-w)
           -F_U''(-w)F_T(w)-F_U''(w)F_T(-w)]/A_r.       (11)

Together (A),(B),(11) retain every angular degree, derivative and Taylor
convolution. Applying (E) to (11) gives the exact conditional expression

 C_b-c P_alpha C_a
       -integral_0^T exp(s)k(s)P_(alpha exp(-s))C_a ds
       -R_T C_a.                                      (12)

For the actual Y quotient the scalar theorem supplies c=1, conditional
on its complete Bessel dependency and the actual low denominators. Nothing
in (12) says the first term, the semigroup integral and each product in
(11) act on the same exp(bw)G. Low coefficients have not been discarded.
No exact equality of the different radiation factors or their rescalings
is inferred from their asymptotic comparisons.

One exact conditional simplification does follow: the supplied bound
type(C_a)<=beta=b^2/a and alpha=a/b imply

 type(R_T C_a)<=b exp(-T)<b                            (13a)

for every fixed T>0. Thus a type-b lower bound for the complete retained
operator expression in (12) would survive this particular remainder.
The error is kept in the exact identity; (13a) does not prove any lower
bound for the retained expression and says nothing about deleting a flat
factor before a different multiplication operation. This conclusion uses
only the explicit scalar Mellin expansion and the supplied entire-type
upper bound, not any pending verdict or common-carrier theorem.

## 5. A family meeting every scalar hypothesis without a common carrier

Fix any gamma>0 and 0<p<1/2. Choose an integer d>=3 with 1/d<=p and define
Phi_d as in (G). The power series is entire by its consecutive term ratio
|z|/(m+1)^d. For r>=0, positivity and the product of d exponential series
give

 sum_(m>=0) r^m/(m!)^d <=exp(d r^(1/d)).               (13)

Indeed put x=r^(1/d). In exp(x)^d, the terms with all d summation indices
equal to m are precisely x^(dm)/(m!)^d; all other terms are nonnegative.
It follows that log max(1,M_(Phi_d)(r))<=d r^(1/d)<=C(1+r^p).
Both carriers G_1=1 and G_2=Phi_d are nonzero and satisfy the exact endpoint
growth hypothesis. Their individual complete symbols are a_n=1, with
constant1, kernel0 and remainder0 for every cutoff. Every eventual
denominator, analyticity, flat-error and nonzero-constant requirement of
the scalar closure theorem is satisfied for these symbols. No actual Bessel
identity is asserted for this auxiliary example.

Let h_(j,n)=[z^n]H_j. These coefficients are positive real, and exactly

 h_(1,n)=gamma^n/n!,
 R_n=h_(2,n)/h_(1,n)
    =sum_(m=0)^n (n)_m/[gamma^m(m!)^d],                (14)

where (n)_m=n!/(n-m)! is a falling factorial. Since (n)_m<=n^m,

 R_n<=exp(d(n/gamma)^(1/d)).                           (15)

For a lower bound put m=floor((n/(2^(d+1)gamma))^(1/d)). For all sufficiently
large n, m>=1 and m<=n/2. Each factor of (n)_m is at least n/2, and m!<=m^m.
The single mth term in (14) is therefore at least

 [n/(2 gamma m^d)]^m >=(2^d)^m.                       (16)

For large n the chosen m is at least half its unrounded value. Thus for a
fixed c_d,gamma>0,

 exp(c_d,gamma n^(1/d)) <=R_n<=exp(d(n/gamma)^(1/d)).   (17)

In particular R_n exceeds every fixed polynomial, for all sufficiently
large n, including even n. These are exact all-tail inequalities, not
numerical fits or saddle approximations.

## 6. Proof that no simultaneous local Mellin representation exists

We first record the elementary alternatives for any symbol a in A_R.
Its polynomial part and analytic kernel yield, for every fixed m,

 a_n=P(n)+sum_(j=0)^m k^(j)(0)n^(-j-1)+O(n^(-m-2)).   (18)

To prove this, expand k on a short positive segment about zero and integrate
the Taylor remainder against exp(-ns). Each s^j/j! has integral n^(-j-1)
on the positive half-line; its tail beyond a fixed positive endpoint is
exponentially small. The rest of the original finite segment is also
exponentially small. This gives (18) for each finite m without any infinite
asymptotic summation.

If P is nonzero, a_n has a nonzero polynomial leading term. If P=0 but k
is not zero as a germ, the first nonzero derivative in (18) is a nonzero
inverse-power leading term. If P=0 and all derivatives vanish, analyticity
makes k identically zero on its connected disk, and the defining remainder
gives |a_n|<=C_T exp(-Tn) for every fixed T in (0,R). These exhaust the
possibilities. In either of the first two cases, for some finite integer M,

 |a_n|>=c n^(-M) eventually.                          (19)

Every symbol b in A_R is at most polynomially large, because its polynomial
part is and its finite Laplace integral is bounded. A smaller common R is
enough if the two original radii differ.

Suppose (H) holds, possibly only after some finite degree. Since h_(1,n)>0,
neither a_n nor f_n is zero eventually. If a has zero polynomial and germ,
choose fixed T in (0,R). Then (H) forces

 |f_n| >=C_T^(-1) gamma^n exp(Tn)/n!.                 (20)

This is incompatible with type(F)<=gamma. Here is the coefficient estimate
needed for that statement. If type(F)<=gamma, for each t>gamma there is
C_t with M_F(r)<=C_t exp(tr). Cauchy's bound at r=n/t gives
|f_n|<=C_t (et/n)^n. The integral comparisons for sum_(j=1)^n log j give
log(n!)=n log n-n+O(log(n+1)). Thus for every s>t, the polynomial factor
is absorbed and |f_n|<=C_s s^n/n!. Choose gamma<t<s<gamma exp(T), which
contradicts (20) for arbitrarily large n. The same contradiction holds on
the even subsequence alone.

Consequently a must have a nonzero polynomial or germ, so (19) applies.
The coefficient equations now give

 R_n=h_(2,n)/h_(1,n)=b_n/a_n=O(n^D)                  (21)

for a finite D, contradicting (17). This proves T3 for the expanded class
A_R, and hence also its bounded subclass and entire-kernel versions. It
also proves the assertion for evenized outputs: at positive even n the
two evenizations have coefficients 2h_(j,n), and the common factor2 cancels
in (21). Neither finite modifications nor independent choices of their
size affect the argument. No division by an unproved nonzero sequence is
used: h_(1,n)>0 forces nonvanishing in the assumed representation.

The type hypothesis holds for every proposed carrier exp(gamma z)G in the
endpoint theorem, since its growth is at most exp(gamma r+C(1+r^p)) and
p<1. The example therefore addresses precisely the common-carrier class,
and not merely a choice of an inconvenient preassigned G.

## 7. Necessary limitation of this counterexample and actionable interface

T3 is a simultaneous representation obstruction. It does NOT prove a
nonrepresentation theorem for a single signed sum: in the example,
H_1 plus or minus H_2 equals exp(gamma z)(1 plus or minus Phi_d(z)), with
the identity symbol. Both new G's remain entire of the required growth
and are nonzero. This explicit successful sum prevents interpreting T3
as an obstruction to the actual combined source itself.

Nor is it a physical counterpair. It obeys only the abstract entire-carrier
and scalar symbol hypotheses used in the proposed inference, not the
forced M02 equation or the actual relation between its radiation blocks.
Those additional relations could provide a common representation. Their
actual role must be proved rather than assumed.

One sufficient bridge to the root endpoint theorem is therefore a
complete coefficient identity, on the actual source after all the operations
in (11)--(12), of the form

 Psi(w)=Even[sum_(j=1)^J M_(a_j)(exp(bw)G(w))],         (22)

with one specified nonzero entire G of the required p<1/2 growth, all a_j
having the stated finite-cutoff complete endpoint representations, and a
nonzero combined constant or analytic endpoint germ. Even denotes the sum
of values at w and -w; any factor of two must be fixed in the identity.
Any extra polynomial or small-type remainder must be explicitly included
and bounded, rather than silently dropped from the equality. A direct
representation of the total sum is sufficient; blockwise representations
are not logically necessary. A genuine independently bounded residual of
strictly smaller exponential type would also preserve the endpoint lower
bound, but its bound is an additional statement, not part of scalar closure.

Formula (E) supplies a precise complete radial operator interface that can
be used to attack (22). T3 rules out promoting separate scalar kernels to
(22) by abstract closure alone. The actual signed lower bound remains open;
no mathematical or physical no-go statement for the actual source follows.
