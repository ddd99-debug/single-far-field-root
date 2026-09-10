# Complete proof of the spectral endpoint and radial Mellin corollary

This is private AUTHOR mathematics. The complete special good-radius theorem
and preceding angular-interface proof are bound in sources/. Neither has
been replaced by a verifier verdict. We retain the full spectral operator,
every finite initial mode, every infinite derivative tail and every scalar
flat remainder throughout.

## 1. An exact formula for every Newton coefficient

For lambda_l=l(l+1), the finite polynomial spectral action is

 P_t(w^N)=sum_(j=0)^floor(N/2)
       N!/(N-2j)! delta_(N-2j,j)(t) w^(N-2j),          (7)
 delta_(n,j)(t)=(l -> t^(l+1))
                    [lambda_(n+1),...,lambda_(n+2j+1)].

The brackets mean the ordinary discrete divided difference, not an assumed
interpolation in complex Bessel order. For reference, the differentiated
rotated Legendre ODE gives

 L=(1+w^2)D^2+4wD+2,
 L S_l'=lambda_l S_l',
 L w^N=(N+1)(N+2)w^N+N(N-1)w^(N-2).

On each finite parity space its eigenvalues are distinct. Solving the
triangular resolvent gives the coefficient across j lower steps as
(N!/(N-2j)!)/product_(h=0)^j(z-lambda_(N-2j+2h+1)). Partial fractions
and finite polynomial interpolation yield (7). This elementary proof uses
only the listed integer spectral values. It is also given with complete
entire-function convergence in the bound interface source.

We now evaluate the coefficients in a form suitable for endpoint estimates.
For j>=1 put a=3/2 and x_h=lambda_(n+2h+1). Exactly,

 x_h-x_k=4(h-k)(n+h+k+a),
 product_(k!=h)(x_h-x_k)
   =4^j (-1)^(j-h) h!(j-h)!
                  (n+h+a)_(j+1)/(n+2h+a).            (8)

Consequently the barycentric divided difference is

 delta_(n,j)=t^(n+2)/(4^j j!) sum_(h=0)^j
   (-1)^(j-h) binom(j,h)t^(2h)
                      (n+2h+a)/(n+h+a)_(j+1).        (9)

All denominators are positive since n>=0. Split the rational factor as

 (n+2h+a)/(n+h+a)_(j+1)
   =1/(n+h+a+1)_j+h/(n+h+a)_(j+1).

The finite beta integral, obtained by repeated integration by parts, gives
these two terms as

 integral_0^1 u^(n+h+a)(1-u)^(j-1)du/(j-1)!,
 h integral_0^1 u^(n+h+a-1)(1-u)^j du/j!.

Substitute into the finite sum (9). The binomial identities needed are

 sum_h (-1)^(j-h)binom(j,h)y^h=(y-1)^j,
 sum_h (-1)^(j-h)binom(j,h)h y^h=j y(y-1)^(j-1).

With y=t^2u the resulting numerator simplifies to

 (1-t^2u)^j-t^2(1-u)(1-t^2u)^(j-1)
               =(1-t^2)(1-t^2u)^(j-1).

Thus the exact all-index identity is

 delta_(n,j)(t)=(-1)^j t^(n+2)(1-t^2)/[4^j j!(j-1)!]
  * integral_0^1 u^(n+3/2)
                   [(1-u)(1-t^2u)]^(j-1)du, j>=1.    (10)

The missing j=0 term is exactly t^(n+2). In particular j=1 has value
-t^(n+2)(1-t^2)/(4n+10), fixing its sign and half-integer normalization.
No large-n approximation has entered this calculation.

## 2. The complete derivative representation and its majorant

Substituting (10) into (7), and collecting coefficients of f^(2j), proves
(1) of the statement on every polynomial. Put

 A_t(u)=(1-u)(1-t^2u), 0<=A_t(u)<=1-u<=1.

For any entire f, Cauchy's derivative estimate on the circle of radius2
about tuw gives

 |f^(2j)(tuw)| <= (2j)! 2^(-2j)
                         max_(|h|<=2)|f(tuw+h)|.

Also

 (2j)!/[4^j j!(j-1)!]=j binom(2j,j)/4^j<=j.

Therefore each absolute j term after its displayed scalar coefficient
is at most

 (j/4^j) A_t(u)^(j-1) max_(|h|<=2)|f(tuw+h)|.         (11)

The sum of j/4^j is finite. On every compact set of w the maximum is bounded
uniformly in 0<=u<=1 and 0<t<=1. This proves normal absolute convergence
of the whole derivative series and its integral. It also permits passage
from the Taylor polynomials of f, uniformly on all the required compact
disks, to the asserted entire operator. Thus the resulting extension agrees
with the actual polynomial spectral action. On finite-type inputs it is
the same extension already established in the complete interface proof.

The exact main term and (11) imply (2), with an absolute constant C_0.
In particular no estimate that replaces all higher derivatives by a single
formal derivative is used. The subtail j>=2 satisfies the sharper bound

 sum_(j>=2) (j/4^j) A^(j-1)<=C A<=C(1-u).             (12)

Both estimates are uniform down to t=0 after the outside t^2 factor.
At t=1 the correction vanishes and the polynomial/entire limit is the
identity, as required. The theorem itself keeps t fixed in (0,1).

For a low-mode check, S_1'=1 and S_3'=(15w^2+3)/2. Formula (1) gives
P_t1=t^2, P_tw=t^3w, and

 P_t(w^2)=t^4w^2+(t^4-t^2)/5.

Thus all low terms are present. This formula already rules out exact
identification of P_t with the dilation t^2 f(tw).

## 3. Good radii and uniform local derivative control

We use the complete bound good-radius proof in its stronger annular form.
For any fixed nonzero entire H with growth at most exp(C(1+R^p)), any
q<1-p and fixed width A>0, it supplies a measurable J_R subset [R,2R],
of measure at least R/4, on whose width A R^q annuli H is zero-free and

 |H'/H|<=K R^(p-1)log R,
 |H|>=exp(-K R^p log R).                              (13)

Its proof includes the needed Jensen, genus-zero factorization, reciprocal
zero-tail sum and radius averaging; no unproved abstract factorization
invocation is being introduced here.

For fixed t apply (13) to H(z)=G(tz) with width A=4/t. This H has the same
allowed exponent p. In the physical argument of G, the resulting annulus
about radius tr has width4 R^q. Write

 rho=tr, h_R=R^q, eta_R=R^(p-1)log R.

On this annulus G is nonzero, |G'/G|<=C eta_R and its minimum modulus
satisfies (13), with constants depending on the fixed t. Notice
eta_R h_R ->0, because p+q<1. For large R and 0<=v<=h_R, all disks
|z-(rho-v)|<=2 lie in that annulus. Integrating the logarithmic derivative
along a line segment, without an annular logarithm, gives

 |G(rho-v)/G(rho)-1|<=C eta_R v,
 max_(|h|<=2)|G(rho-v+h)/G(rho)|<=C.                   (14)

The first estimate follows from |exp(z)-1|<=2|z| when |z| is small;
the second follows by a segment of length at most v+2. Every such segment
remains in the same annulus and its logarithmic-derivative integral tends
uniformly to zero.

In addition, at z=rho-v,

 |G'(z)/G(rho)|<=C eta_R,
 |G''(z)/G(rho)|<=C eta_R.                            (15)

The first uses |G'/G| and (14). For the second, apply Cauchy's second
derivative formula on the unit circle about z to G(z+h)-G(z). Its constant
term contributes zero, and the segment estimate bounds its magnitude by
C eta_R |G(z)| on that circle. This proves (15) without assuming that an
entire function with a small logarithmic derivative has arbitrary small
high derivatives globally.

Since F''=exp(gamma z)(gamma^2G+2gamma G'+G''), equations (14)--(15) imply
uniformly for 0<=v<=h_R,

 F''(rho-v)/F(rho)
    =exp(-gamma v)[gamma^2+O(eta_R(v+1))],             (16)
 max_(|h|<=2)|F(rho-v+h)/F(rho)|<=C exp(-gamma v).      (17)

These estimates quantify derivatives and ratios on a whole growing
endpoint neighborhood. They are not a fixed finite-jet approximation.

For arbitrary 0<=u<=1 the growth upper bound for G and the lower bound
at rho instead give

 max_(|h|<=2)|F(tur+h)/F(rho)|
   <=C exp(-gamma rho(1-u)+K R^p log R).              (18)

Indeed the numerator's argument has modulus O(R), and its exponential
factor has real part at most gamma(tur+2). Thus for rho(1-u)>=h_R the
right side is at most C exp(-gamma R^q+K R^p log R). Because q>p, this
quantity tends to zero faster than every inverse power of R. This is
where the extra restriction p<1/2 and the choice p<q<1-p enter.

## 4. The full first correction and the infinite derivative tail

Divide the complete identity (1) by t^2F(rho). Its j=1 term is

 -(1-t^2)/4 integral_0^1 u^(3/2) F''(rho u)/F(rho)du. (19)

On the portion v=rho(1-u)<=h_R, substitute (16) and du=-dv/rho.
The factor (1-v/rho)^(3/2) differs from1 by at most (3/2)v/rho.
The integrals of exp(-gamma v), v exp(-gamma v), and all fixed
polynomial multiples used here are finite. Extending these scalar
integrals from h_R to infinity costs only an exponentially small tail.
Consequently the integral in (19) is

 gamma/rho+O(eta_R/rho+rho^(-2)
                  +exp(-gamma R^q+K R^p log R)).     (20)

On the complementary portion, Cauchy's bound for F'' and (18) give
the same exponentially small bound for the complete original integral.
No part of that integral is equated to zero.

For all j>=2 together, (11)--(12) bound the normalized integrand by
C(1-u) max_(|h|<=2)|F(rho u+h)/F(rho)|. On the near portion (17) gives

 C integral_0^(h_R) (v/rho)exp(-gamma v)dv/rho
                                                =O(rho^(-2)).

On the far portion (18) gives the same exponential remainder as in (20).
This proves a bound for the ENTIRE j>=2 series at once, not for each
fixed j with an uncontrolled constant. Inserting (20) into (19) proves
precisely (3), because rho=tr is comparable to R. In particular its
first correction is -gamma(1-t^2)/(4tr), with a remainder o(1/r).

## 5. The exact uniformity needed near a Mellin endpoint

For finitely many fixed t, apply the finite-family good-radius theorem to
the functions G(tz); the positive zero-distance construction in that proof
gives a common J_R of measure at least R/4. Taking the maximum of the
finitely many constants proves the simultaneous assertion.

For the shrinking-window assertion fix t_0 and B. Apply (13) to G(t_0z)
with width chosen so that the resulting physical annulus has width
(4B+8)R^q. For |t-t_0|<=B R^(q-1) and r<=2R,
|tr-t_0r|<=2B R^q. All the disks and segments used in Sections3--4,
now based at tr, remain in the same enlarged annulus. Moreover t is
bounded away from0 and1 for large R. The logarithmic-derivative, minimum,
growth, Cauchy and integral constants can all be chosen uniformly. This
proves (3) uniformly on the claimed window, and also gives

 G(tr)/G(t_0r)=1+O(eta_R |t-t_0|r).                    (21)

We have not asked for one radius on which G(tr) is nonzero for every t
in a fixed positive-length interval. That stronger requirement is generally
false for functions with many positive real zeros. The shrinking window,
whose physical argument width is O(R^q), is exactly the width supplied by
the zero-distance construction.

## 6. The complete radial Mellin identity and its retained remainder

Assume (4) of the statement for one fixed T>0. Define the exact spectral
remainder E by E S_l'=alpha^(l+1)epsilon_l S_l'. If (4) was initially
an eventual representation, define its epsilon_l by that equality at each
remaining l>=1 and enlarge C_T over this finite set. This explicitly keeps
the l=1 constant mode and all other low coefficients.

The polynomial eigenvalue calculation gives

 QF=c P_alpha F+integral_0^T exp(s)k(s)
                            P_(alpha exp(-s))F ds+EF. (22)

The factor exp(s) is essential: exp(s)(alpha exp(-s))^(l+1)
=alpha^(l+1)exp(-ls). Formula (2), uniformly in t in the fixed compact
interval [alpha exp(-T),alpha], and the integrability of k justify the
whole integral and passage from Taylor polynomials. The full E remains.

We record a quantitative bound for E. Its eigenvalues satisfy

 |alpha^(l+1)epsilon_l|
       <=C_T exp(T)(alpha exp(-T))^(l+1).

The complete divided-difference estimate from the interface source says
that for |f_n|<=C v^n/n! and multiplier bounded by M rho^(l+1),

 |Ef(w)|<=CM rho^2 exp(v^2/5) exp(rho v|w|).

It follows directly by the barycentric bound
|delta_(n,j)|<=M rho^(n+2)(1+rho^2)^j/[(4n+10)^j j!],
which also includes j=0. For F=exp(gamma w)G, every coefficient rate
v>gamma is allowed by Cauchy's estimate and the factorial integral bound
log(n!)=n log n-n+O(log n). Choose

 v=gamma(1+exp(T))/2,
 d_T=gamma alpha(1-exp(-T))/2>0.

Then for a fixed constant depending on T and F,

 |EF(plus or minus r)|
       <=C_T' exp((gamma alpha-d_T)r).                (23)

The same bound, divided by |F(alpha r)|, gains the good-radius minimum
modulus and is exp(-d_T r+K R^p log R) up to a constant. This proves
strict smallness of the complete remainder, not its vanishing.

## 7. Endpoint asymptotics of the whole radial integral

Choose good radii about alpha r as in Section5. Set s_R=R^q/r, which is
less than T for large R. For 0<=s<=s_R, t=alpha exp(-s) lies in a
shrinking window about alpha. Thus Section5 and (3) yield uniformly

 P_(alpha exp(-s))F(r)
    =alpha^2 exp(-2s) F(alpha exp(-s)r)[1+O(1/r)].     (24)

All ratios are well defined there. Put v=alpha r(1-exp(-s)); on this
range it is O(R^q), so good-radius logarithmic derivative control gives

 G(alpha r-v)/G(alpha r)=1+O(eta_R v).                 (25)

Here eta_R R^q tends to zero. Dividing the integral term in (22) by
alpha^2F(alpha r), (24) and the exp(s) prefactor give near the endpoint
the exact leading integrand

 exp(-s) k(s) exp(-gamma v)
              G(alpha r-v)/G(alpha r) [1+O(1/r)].

The change of variable has the exact Jacobian

 exp(-s)ds=dv/(alpha r).                             (26)

If k(s)=kappa s^m+O(s^(m+1)), then with x=v/(alpha r),
s=-log(1-x)=x+O(x^2) uniformly on this whole shrinking interval, and

 k(s)=kappa (v/(alpha r))^m
                        +O((v/(alpha r))^(m+1)).     (27)

Multiplying (25)--(27), integrating against exp(-gamma v), and using
the finite moments of every fixed power of v gives the near contribution

 kappa m!/(gamma alpha r)^(m+1)
                     [1+O(eta_R+1/r)].               (28)

The upper limit v_R=alpha r(1-exp(-R^q/r)) is at least (alpha/2)R^q
for large R. Extending its scalar moment integrals to infinity therefore
costs only an exponentially small quantity, even after multiplication by
r^(m+1). This is a fixed-order Taylor remainder estimate, not a replacement
of the full original kernel by its first coefficient on all of [0,T].

For the remaining range s_R<=s<=T, the global entire bound (2), growth of G
and the minimum modulus at alpha r give uniformly

 |P_(alpha exp(-s))F(r)/F(alpha r)|
 <=C exp(-gamma alpha r(1-exp(-s))+K R^p log R)
 <=C exp(-(gamma alpha/2)R^q+K R^p log R).             (29)

Multiplication by exp(s)|k(s)| and integration costs only its fixed finite
L1 norm. This proves control of the COMPLETE remote part. The right side
of (29), and the bound from (23), are smaller than every inverse power;
they are absorbed in the error of (28), not set equal to zero. For c=0,
(28) therefore proves (6) with the asserted relative error. If c!=0, the
kernel is bounded near0 and the same calculation bounds its integral by
O(1/r); (3) at t=alpha gives (5), in fact c+O(1/r).

## 8. Type, opposite argument and even coefficients

The scalar r_l in (4) is bounded, including the finitely many initial
entries. Hence the complete spectral divided-difference bound gives
type(QF)<=gamma alpha. In either nonzero case, (5) or (6), together with
the lower modulus of G(alpha r), yields on the same radii

 |QF(r)|>=c_1 r^(-m_0)
                         exp(gamma alpha r-K R^p log R),

where m_0=0 or m+1. Thus its type is at least gamma alpha.

Opposite evaluation is controlled independently, without a good radius
for every intermediate t. For 0<=u<=1, |h|<=2 and t in the fixed interval,

 |F(-tur+h)|<=C exp(-gamma tur+C_1(1+r^p))
             <=C exp(C_1(1+r^p)).

Formula (2) therefore bounds every P_t F(-r) by this subexponential
quantity, uniformly in the integral in (22). The full EF(-r) has the
strictly smaller exponent in (23). Consequently QF(-r)/QF(r)->0 on the
good radii, proving type gamma alpha for both the even and the odd part.

Finally the coefficient/type identity requires no coefficient sign. If
|f_n|<=C A^n/n!, then M_f(r)<=C exp(Ar). Conversely if the type is below
A, Cauchy's estimate on r=n/A, followed by
log(n!)=n log n-n+O(log n), bounds limsup(n!|f_n|)^(1/n) by A. Decreasing
A proves equality with the type. Odd coefficients of the even part vanish
identically, so its positive limsup is realized on an unbounded even
subsequence. This proves the last assertion of T3 for the full QF.

## 9. Exact stopping boundary

These theorems validate the proposed t^2 leading coefficient and quantify
the complete error. They also transfer a nonzero scalar radial Mellin germ
through the exact spectral semigroup on a single given F. They do not
identify the actual C_a or C_b, or a signed combination of their radiation
products, with that F. An exact common-carrier or multi-amplitude identity
and a nonzero combined amplitude remain further statements.

In particular a nonzero germ in one radial block cannot prohibit its
cancellation by another signed block. The theorem does not make an actual
Mellin flat radiation difference zero, does not claim all t in a fixed
interval share a zero-free scaled circle, and does not treat a finite
diagnostic as a signed lower proof. No actual native source, verifier,
model, physical-family construction or original obstacle uniqueness
statement is supplied by this private author packet.
