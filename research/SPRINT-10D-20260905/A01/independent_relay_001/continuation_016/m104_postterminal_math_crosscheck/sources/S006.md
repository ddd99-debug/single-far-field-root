# Independent mathematical elaborations of K12 and B8--B17

AUTHOR CROSS-CHECK, not a fresh verifier verdict. These arguments reconstruct
the bearing estimates from the native formulas. They neither import the
separate strong-angular/algebra packages nor assume a previous acceptance.

## E1. A precise all-shift cutoff argument for K12

Fix p>=1, the positive factorial scale rho, and every polynomial degree.
Only finitely many polynomials and products occur in the application.
For the parity transform use weights a_s=(-rho^2/2^(2p))^s, s>=1,
and denominator
  D_s(n)=(n+3/2)_(2s)^p.
Its m_s=2ps linear factors have rates in [3/2,2s+1/2].

For the angular transform, s=0 is the unchanged input. For s>=1,
a_s=(rho^2/2^(2p))^s/s! and the exact cancellation is
  (n+1/2)_s/(n+3/2)_(2s)^p
   =(n+1/2)/[(n+s+1/2)_(s+1)(n+3/2)_(2s)^(p-1)].
There are m_s=(2p-1)s+1 denominator factors in the same rate interval.
This equality follows by cancelling the common factors n+3/2 through
n+s-1/2; the surviving numerator is n+1/2.

Let r_s be the inverse denominator kernel. The finite convolution of
exp(-a_j v), or its compact simplex integral, proves BOTH its entire
extension and its absolutely convergent Laplace transform 1/D_s(n)
for n>=0. On v>=0,
  r_s(v)=v^(m_s-1) integral_simplex exp(-v sum a_j t_j)dt.
For any fixed derivative order k and m_s>k, Leibniz differentiation gives
  |r_s^(k)(v)|
    <=sum_(h=0..k) binom(k,h)(2s+1/2)^(k-h)
             exp(-3v/2) v^(m_s-1-h)/(m_s-1-h)!.       (E1)
The polynomial power is absent when v=0 and its exponent is zero
in the usual limiting sense. This formula follows directly from
differentiating v^(m_s-1); its falling factorial cancels against
the simplex volume 1/(m_s-1)!. There is no differentiation of a
nonuniform asymptotic remainder.

The angular numerator is D+1/2. Fixed polynomial factors in n,n+2s
add a fixed number of derivatives and coefficients bounded by a fixed
polynomial in s. For the finitely many s with insufficient initial
vanishing, repeated integration by parts produces exact finite
polynomial parts in n. Keep those separately. Every other kernel
G_s needed for the rational factor or its polynomially weighted
polynomial-input term satisfies a fixed finite sum of bounds
  C (1+s)^D exp(-3v/2)
                v^(m_s-1-h)/(m_s-1-h)!,
       0<=h<=H, m_s>H,                              (E2)
where D,H are fixed, independent of s,n and the cutoff.

On a complex disk |z|<=R, the analogous differentiated simplex bound
with exp((2s+1/2)R) gives a polynomial in s times
  exp((2s+1)R)(1+R)^(m_s)/(m_s-1-H)!.
After multiplication by a_s, and also exp(2sR) for a shifted input
kernel, this series converges normally for BOTH transforms.
The parity case has a factorial with linearly growing index even
without a factor 1/s!. Thus all output kernels are one entire
function independent of the future choice of cutoff.

The additional REAL estimate needed for actual errors is as follows.
Choose once a sufficiently large n_*>=1 so that
  |rho^2/2^(2p)|/(n_*/2+3/2)^(2p)<1
in the parity case. Increase n_* if necessary. Integrate (E2):
  integral_0^infinity exp(-nv/2)|G_s(v)|dv
    <=C (1+s)^D sum_(h<=H)(n/2+3/2)^(-(m_s-h)).       (E3)
For angular weights the extra 1/s! guarantees summation even at a
fixed positive n; for parity the chosen n_* gives a convergent
geometric series times a polynomial in s. Since m_s-h>=1 for the
unexceptional tail, each term decreases with n. The finitely many
exceptional kernels are exponential polynomials with negative
rates and fixed degree, so their weighted integrals are finite and
also decrease with n. Therefore, for all n>=n_*,
  sum_s |a_s| integral_0^infinity
                  exp(-nv/2)(|G_s(v)|+|H_s(v)|)dv <=C.    (E4)
Here H_s denotes the finitely differentiated kernel associated with
the input's polynomial part. Include any remaining polynomial
coefficient in s in G_s,H_s when applying the argument. An external
fixed n^d factor can be kept explicitly; it will use the cutoff margin.

Now fix ANY desired T>0 and choose U>2T. Apply the input representation
at U to every n+2s. The same threshold works for all upward shifts.
The polynomial-input terms have already been handled by integration
by parts into exact finite boundary polynomials and H_s. Their tails
past U satisfy
  sum_s |a_s| integral_U^infinity exp(-nv)|H_s(v)|dv
    <=C exp(-nU/2)                                 (E5)
by (E4). The same estimate holds for G_s.

For the input-kernel product integrate v in [0,U] and u in [0,infinity):
  exp(-n(u+v)) G_s(u) exp(-2sv) k(v).
The triangle u+v<=U gives the proposed Volterra kernel truncated at U.
On its full complement, remove exp(-nU/2). The remaining integrand
has exp(-n(u+v)/2), and exp(-2sv)<=1 for v>=0. Its complete absolute
sum is at most
  exp(-nU/2) U max_[0,U]|k|
       sum_s |a_s| integral_0^infinity exp(-nu/2)|G_s(u)|du,
which is <=C_U exp(-nU/2) by (E4). This bound covers u near zero,
u>U, and every part of the complement at once. It is the explicit
whole-tail version of the native paragraph after K12.

For the shifted epsilon, its bound is
  C_U exp(-Un)exp(-2sU).
The actual rational weights equal their convergent Laplace integrals
plus the finitely many retained polynomial parts. The weighted
Laplace sum is bounded using (E4); polynomial factors in n add at
most n^d. Thus the actual total input error is bounded by
  C_U(1+n)^d exp(-Un).
Every displayed cutoff error, including any external n^d multiplying
(E5), is O_T(exp(-Tn)) because U/2>T. Finally cut the one summed
entire kernel from U back to T; normal convergence gives
  |integral_T^U exp(-nv) k_out(v)dv|
       <=(U-T)max_[T,U]|k_out| exp(-Tn).
This proves K1 at the exact requested exponent T, with one output
polynomial and one entire output kernel for all T.

Assessment: K12's native cutoff paragraph is compressed but contains
the mechanisms used here. The above is an explicit elaboration of
those mechanisms, not evidence from a finite numerical truncation.
No missing global Laplace integrability of the input kernel is assumed.

## E2. Complete radial identity and its meaning on entire functions

For a monomial of degree N=n+2j, the triangular operator
  L=(1+w^2)D^2+4wD+2
has diagonal eigenvalues (n+2h+1)(n+2h+2), 0<=h<=j, and the
product of its downward steps is N!/n!. The eigenvalues are distinct.
Finite polynomial functional calculus (or solving the triangular
resolvent and taking partial fractions) gives the divided difference
of t^(l+1). The factor difference is exactly
  4(h-k)(n+h+k+3/2).
This proves the barycentric expression in the native B7 derivation.

Its finite beta reduction gives, for j>=1,
  Delta_nj(t)=(-1)^j t^(n+2)(1-t^2)/[4^j j!(j-1)!]
     * integral_0^1 u^(n+3/2)[(1-u)(1-t^2u)]^(j-1)du.
Collecting F^(2j) gives B7, first on polynomials.

The entire extension is the actual diagonal spectral action. One way
to verify this identification, rather than merely define a new operator,
is to take an entire antiderivative G of F. Expand G(-ix) in ordinary
Legendre polynomials on [-1,1]. Rodrigues and l integrations by parts
give a coefficient bound
  |g_l| <= (2l+1) M_R/[2^l(R-1)^l], R>1,
using Cauchy's estimate on a disk containing the imaginary interval.
For each target disk choose R arbitrarily large. The elementary
Legendre recurrence bounds S_l on that target disk geometrically,
and Cauchy gives the same sort of bound for S_l'. Hence
sum g_l S_l' and its t^(l+1)-weighted version converge normally.
The same bounds applied to differences of Taylor approximants of G
show continuity on entire functions. Thus the extension of B7 from
polynomials agrees with the original spectral diagonal action.

For the B7 sum itself, Cauchy on radius 2 supplies
  |F^(2j)(x)| <= (2j)! 2^(-2j) max_(|h|<=2)|F(x+h)|.
Since (2j)!/[16^j j!(j-1)!]<=j/4^j, the complete j sum is normally
convergent on compact sets. This justifies B7 for every entire F,
including all finite spectral modes.

## E3. Explicit phase control and all compact parameter ranges

Write
  f(v)=sqrt((sqrt(1+v^2)-v)/(2(1+v^2))), v>=0.
It has the exact logarithmic derivative
  f'(v)/f(v)=-1/[2sqrt(1+v^2)]-v/(1+v^2).
Thus it is strictly decreasing; on [0,1],
  -f'(v)>=f(1)/(2sqrt(2))>0.
Since
  Re sqrt(-1/(x+iy))=y^(-1/2)f(x/y),
there is a fixed c>0 such that
  phase(x)<=phase(0)-c x y^(-3/2), 0<=x<=y,
and for x>=y the gap is at least c y^(-1/2).
A smaller positive radiation numerator can only decrease the phase.

Near x=0 the arguments stay in one closed sector strictly inside
the slit plane, so B1--B3 apply uniformly. Integrating the displayed
local bound costs integral_0^infinity exp(-c x/y^(3/2))dx=C y^(3/2).
Away from that interval, B2 and its fixed derivatives give the same
phase bound with polynomial losses, which are absorbed by the fixed
exponential gap. A scalar cutoff error is instead bounded by
  C_U K(exp(-U)tau/|x+iy|).
Choose a SINGLE U so large that its square-root exponential constant
is below the maximal endpoint constant. This gives uniform exponential
smallness on the entire fixed parameter interval, even if a parameter
approaches the negative-axis direction. It need not obey the desired
phase bound by itself.

In all applications the radiation scales in the near-endpoint
parameter region lie in a compact subset of (0,infinity): t is in
[alpha exp(-T_Q),alpha], and in the near-u region u>=1/2.
Any extra scalar cutoff interval is finite, so its exp(-s) scale
also has a fixed positive lower bound. Algebraic factors are therefore
uniformly comparable in that near region. Remote scales near u=0
are handled by E4 below, not by that comparability assertion.
Constants may depend on these fixed cutoffs. There is no uniform
claim as they tend to infinity.

## E4. The u=0 issue and the ENTIRE spectral j tail in B8

Take a fixed block F(w)=w^k exp(gamma w)A(-w), k=0 or 1,
whose radiation scalar belongs to the proved class and whose type
is gamma>0. Choose gamma<A_0<2gamma. The factorial Taylor bound
  m!|[w^m]F|<=C A_0^m
follows from its type (or directly from its polynomially bounded
radiation symbols and the exponential coefficient convolution).
It gives, for all j and complex x,
  |F^(2j)(x)|<=C A_0^(2j)exp(A_0|x|).

In B7 suppose gamma t<=b. On 0<=u<=1/2 the REAL Laplace integral
for the whole scaled derivative at zeta=b+iy is absolutely convergent:
  |B(F^(2j)(tu w))(b+iy)|
    <= integral_0^infinity exp(-bv)
                      C A_0^(2j)exp(A_0tu v)dv
    <= C A_0^(2j)/[b(1-A_0/(2gamma))].              (E6)
No finite-subtraction piece of B(F^(2j)) was separated here.
The denominator is uniform for all t<=b/gamma. The factorial
j weights sum (E6) normally, giving a bounded remote contribution.

On u>=1/2 and t in the fixed positive compact interval, put s=tu.
The exact formula is
  B(F^(2j)(s w))(zeta)
   =s^(-1){(zeta/s)^(2j)BF(zeta/s)
       -sum_(m<2j) m![w^m]F (zeta/s)^(2j-m-1)}.      (E7)
Near zeta=b the quantities s^(-1), |zeta/s| are uniformly bounded.
The subtraction sum is bounded by C(1+j)D^(2j) for fixed D.
Its B7 weights 1/[4^j j!(j-1)!] give a convergent bounded sum.

The nonpolynomial term in (E7) is a fixed BF evaluated at a scaled
argument, multiplied by at most C D^(2j). The entire remaining
j majorant is therefore summable, independent of y,u,t in this
region. Its scaled carrier is gamma tu and radiation scale is
scaled by the same tu. The endpoint loss is at least b(1-u)
when gamma t<=b, with any extra loss b-gamma t also retained.
E3 proves a factor y^(3/2) upon the u integral. This gives
  B(P_t F-t^2F(tw))(b+iy)
       =O(y^(3/2)H_(d,k)(y))+O(1)
uniformly on the fixed compact t interval, exactly B8.

Termwise Borel passage is justified first where Re zeta>A_0 t_max,
using the same derivative bound to sum the real Laplace integrals
absolutely. On the right-hand exterior region
  Re zeta>A_0 t_max/2, |zeta|>gamma t_max,
formula (E7), (E6), and their compact majorants give holomorphic
continuation of that identity from large positive Re zeta.
The path b+iy has Re zeta=b>A_0 t_max/2 and |zeta|>b>=gamma t_max.
Thus the argument
does not cross the exterior disk boundary or silently interchange
a merely pointwise convergent j series.

## E5. Full Q and every scalar/spectral remainder

The exact eigenvalue decomposition follows from
  Q_l=alpha^(l+1)[1+integral_0^T exp(-ls)k_Q(s)ds+epsilon_l(T)]:
  QF=P_alpha F+integral_0^T exp(s)k_Q(s)P_(alpha exp(-s))F ds+E_TF.
The exp(s) is necessary: P_(alpha exp(-s)) has eigenvalue
alpha^(l+1)exp(-(l+1)s). Low eigenvalues are retained by defining
epsilon by the exact identity and enlarging its finite constant.

For a multiplier |q_l|<=M rho^(l+1), the node-separation bound
  product_(k!=h)|lambda_h-lambda_k|
     >=(4n+10)^j h!(j-h)!
gives
  |Delta_nj|<=M rho^(n+2)(1+rho^2)^j/[(4n+10)^j j!].
If m!|[w^m]F|<=C A^m, the complete Taylor formula yields
  n!|[w^n]QF|
    <=CM rho^(n+2)A^n
          exp(A^2(1+rho^2)/(4n+10)).
All j are present. Thus type(QF)<=rho gamma by letting A decrease
to gamma. In particular E_T has rho=alpha exp(-T); all its modes
give type at most alpha exp(-T)gamma<b. Its Borel transform is
holomorphic and bounded near b. This assertion concerns a strictly
smaller-type OUTPUT, not arbitrary finite radiation heads.

For the integral over s, the interval [0,T] maps to the fixed positive
compact t interval [alpha exp(-T),alpha]. Its dilation contribution
has carrier loss b(1-exp(-s)) near its maximal endpoint, with nonzero
derivative b at zero. E3 gives the y^(3/2) gain. E4 bounds its entire
spectral correction; integrating over a fixed s interval cannot enlarge
that upper bound. On remote s intervals the type is strictly smaller.
The same estimates survive a finite additional comparison-kernel
integral: all parameter norms are on compact rectangles; the maximal
near corner has the same carrier-loss bound, and all other regions
have an exponential gap or strictly smaller type. This proves B10 for
the actual complete comparison/radiation blocks used in E_a.

## E6. Finite heads: correct bounds, and the wording error

Three different finite objects must not be conflated.

(i) A finite spectral OUTPUT is a polynomial in w. Its Borel transform
is a finite sum of zeta^(-m-1), bounded near the nonzero point b.

(ii) The finite subtraction in (E7) is a polynomial in zeta/s. It is
bounded on u>=1/2 and positive compact t intervals. Near u=0 it
must remain combined with the other term; (E6) supplies the bound.

(iii) A finite RADIATION head w^M multiplied by exp(bw) has
  B(w^M exp(bw))(b+iy)=M!/(iy)^(M+1).
It is unbounded. This is a direct counterexample to a literal
bounded-near-b reading of ADVERSE_CHECKS item 12.

Nevertheless, for each fixed M,N and positive endpoint phase constant,
  y^(-M)=o(y^N exp(c/sqrt(y))) as y decreases to zero.
Thus every fixed-order pole is absorbed by H5 and even by
y^(3/2)H_(d,k). B3 implements precisely this control: choose a large
fixed scalar cutoff; finite entries can be included in epsilon with
a finite enlarged constant, and the resulting core bound has a strictly
smaller square-root exponential constant. No finite head is discarded.

The native main-proof bounded terms can therefore be traced without
using the false reading of item 12: strictly smaller comparison carriers
and comparison cutoff outputs are bounded by smaller type; reflected
carrier blocks have denominator zeta+b; spectral-error heads fall under
(i); derivative subtraction is handled by (ii); radiation heads remain
inside the B3 estimate, as in (iii). This is a clarification required
for an unambiguous presentation, not a counterexample to the H5 bound.

## E7. Independent B13--B14 normalization and the final comparison

Let gamma_r=b^2/r and
  C_r=a^2/[2b^3r(1-c)].
The dominant comparison term is
  U_l^0(r)~C_r gamma_r^l/(2l-3)!!.
At n=l-2,
  theta_n~b^(2l-3)/[(2l-3)!!(2l-5)!!],
  2kappa_n~l/2,
and B11 supplies (a/r)^2/(1-c). Relative to
  (b^4/r)^l/[(2l+1)!!]^3
the three double-factorial ratios have total degree 9 and leading
coefficient 2^9; together with l/2 and the constants this gives
  128 a^4 l^10/[b^10 r(1-c)^2].
Using the exact gamma identity K16 converts this to
  16 pi a^4 n^9/[b^10 r(1-c)^2]
in tau_r^n/[n!Gamma(n+3/2)^2], tau_r=b^4/(4r).
Two derivatives replace n by n+2, contribute tau_r^2, and divide by
(n+3/2)^2(n+5/2)^2. The resulting degree-five coefficient is
  h_r=pi a^4/[b^2 r^3(1-c)^2].
At b this is the native h>0.

For the commutator, the diagonal at b divided by V_(n+2) is
  -2(1-c)(2n+1)^2/(cb)+O(1);
the first lambda-tail is 8n/b+O(1). The exact angular ratio divides
by (2n+1)(2n+3), giving
  -2(1-c)/(cb)+2/(cbn)+O(n^(-2)).
At a it gives 2/(an)+O(n^(-2)). The transport factor is
alpha^n v_(a,n+2)/v_(b,n+2)=alpha^(-3)(1+O(1/n)).
Therefore the degree-five coefficient in W1 cancels and its next
coefficient divided by h is
  kappa=2[-1/A_b+alpha^(-3)/A_a]/(1-c)<0.
The O(1/n) transport correction multiplies an already O(1/n) term,
so it cannot change kappa.

The all-angular correction is relative O(n^(-5)): the complete
two-step cubic ratio is bounded by C/n^6 at every sufficiently
large index, and K15 contributes at most one rising power per step.
This yields a summable majorant of the form
sum_(s>=1)(C/n^5)^s(1+2s)^D/s!. The explicit comparison/radiation
scale decomposition proved in K13--K17 promotes these finite-order
leading data to actual scalar polynomial degrees via K4; it does
not infer a global sum from a single positive term.

The remainder terms E_b and Q E_a have constant comparison polynomial
parts times radiation degree at most five, so E3--E5 give O(H5).
L_a is w times the inner T, whose maximal degree is four; B10 gives
  O(y^(3/2)H_(4,1))=O(y^(1/2)H5).
Thus the claimed complete R1 bound is consistent with every retained
operator and head. Meanwhile the degree-four W symbol gives
  BM1=(h kappa/(2sqrt(pi))) delta^(-2)lambda^(7/2)
                            exp(2lambda)(1+O(sqrt(y))),
delta=iy, lambda=sqrt(-tau/delta), tau=b^3/4.
Its magnitude is comparable to H5/y. The computed R1 bound is
therefore relatively O(y) and cannot cancel this term.

Finally the WHOLE B19 coefficient sum is controlled by
a_0=log(|b+iy|/b) comparable to y^2 and
  sup_(x>=0){K x^(1/7)-a_0 x/2}=O(a_0^(-1/6)).
Enlarge any polynomial exponent to a nonnegative integer first.
The remaining geometric moment is polynomial in 1/a_0. Hence
log max(1,|BE|)=O(y^(-1/3)), strictly below the positive
sqrt(b^3/(2y)) term in log|BPsi1|. The path is outside |zeta|<=b.
The final factorial coefficient limsup equals exponential type:
a coefficient rate A bounds the exponential series by C exp(A|w|);
conversely a global bound C exp(A|w|), Cauchy at radius n/A and
the elementary factorial logarithm give limsup<=A. Let A decrease
to the relevant bound. This step does not assert any physical endpoint.

Conclusion of this elaboration: the bearing estimates can be reconstructed
as above; no fatal counterexample has been found in this bounded audit.
The finite-head wording is a real clarification. This author cross-check
is not a declaration that a fresh verifier has passed the candidate or
that all original forced-solution dependencies have been independently
re-certified here.
