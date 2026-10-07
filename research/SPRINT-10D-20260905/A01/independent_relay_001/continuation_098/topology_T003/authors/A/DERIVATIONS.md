# Actual K40 axis derivations and certificate method

AUTHOR_A; requested gpt-6-astra/ultra, fork none, backend UNKNOWN;
RH_MODE=RETHLAS_ONLY. This is author evidence, not independent acceptance.

## 1. Fixed field and conventions

Fix k>0 and unit d. The coefficient-one original plane is exp(ik d.x).
Use dimensionless t=kr and K=40. For sigma in{+1,-1},

    F_sigma(t)=exp(sigma*i*t)
        -sum_(l>=0)(2l+1)(sigma*i)^l a_l h_l^(1)(t),
    a_l=j_l(40)/h_l^(1)(40),                         (1)

on 0<t<40. This is the inward mathematical continuation of the actual
sound-soft ball field, not a field physically evaluated in that solid.
All orders l are retained, and no a_l is a control.

With signed physical axial coordinate z, d/dz=sigma*k*d/dt. At an order-n
zero of F_sigma the necessary smooth-wall condition is n odd and

    Im(F_sigma^(n+1)(t) conjugate(F_sigma^n(t)))=0.   (2)

The signed physical product is sigma*k^(2n+1) times (2). Its zero condition
is unchanged, but its sign and signed curvature are not unchanged. A graph
z=z0+a rho^2+... has

    a=sigma*k*F_sigma^(n+1)/[(n+1)^2 F_sigma^n].     (3)

No simple-root hypothesis is imposed. A certificate that F_sigma is nonzero
on an interval excludes all orders there at once. Formula(2) is input from
T003 AppendixA; it is not the contribution of this packet.

## 2. Exact normalizations and point derivatives

Put (-1)!!=1 and

    J_l=(2l+1)!! j_l(40)/40^l,
    H_l(t)=t^(l+1)h_l^(1)(t)/(2l-1)!!,
    W_l(t)=(40/t)(1600/t)^l/(2l-1)!!.

Then the lth scattered summand in(1) is exactly

    (sigma*i)^l W_l J_l H_l(t)/H_l(40).              (4)

H_0=-i exp(it), H_1=-(t+i)exp(it), and the three-term Hankel recurrence gives

    H_(l+1)=H_l-t^2 H_(l-1)/[(2l-1)(2l+1)], l>=1.  (5)

The normalized J_l has the absolutely convergent alternating series

    J_l=sum_(m>=0) (-40^2/2)^m (2l+1)!! /
                         [m!(2l+2m+1)!!].          (6)

For a fixed l the derivative of h_l is

    h_l'=l h_l/t-h_(l+1),
    h_l''=[l(l+1)/t^2-1]h_l-2h_l'/t.              (7)

Multiplying(7) by the unchanged actual source coefficient gives F' and F'';
the incident terms are sigma*i exp(sigma*it) and -exp(sigma*it).
In normalized factors replace h_(l+1)/h_l's scaling by (2l+1)/t.
Higher derivatives may either differentiate the finite polynomial below,
or use the exact local Taylor recurrence in Section5.

The finite Hankel identity is

    h_l(z)=(-i)^(l+1) exp(iz)/z
       sum_(m=0)^l (l+m)!/[m!(l-m)!] [i/(2z)]^m.    (8)

For real K>0 its positive modulus identity is

    |h_l(K)|^2=sum_(m=0)^l
       [(2m)!(l+m)!/(2^(2m)(m!)^2(l-m)!)] K^(-2m-2).

In particular |H_l(40)|>=1. The identities can be verified starting with
h_0,h_1 and the three-term recurrence; multiplying the two finite conjugate
polynomials gives the positive coefficients. No asymptotic denominator
bound or phase assumption is needed.

## 3. Full-tail bounds, including derivatives

The integral identity

    J_l(K)=C_l integral_(-1)^1 exp(iKu)(1-u^2)^l du,
    C_l=(2l+1)!!/[2^(l+1)l!],

has C_l integral(1-u^2)^l=1, hence |J_l(K)|<=1 for real K.
For direct verification, expand exp(iKu), integrate even powers by repeated
integration by parts (or the elementary beta integral), and obtain(6).
Thus this stronger bound has its complete justification here.

Reversing(8) around m=l, the magnitude of the jth reversed coefficient
relative to the last is

    product_(a=0)^(j-1)[(l-a)/(2l-a)] (2|z|)^j/j!
        <=|z|^j/j!.

Consequently

    |h_l(z)| <=(2l-1)!! |z|^(-l-1)
                         exp(|z|+|Im z|).          (9)

For real t in[a,b] with a>0, each scattered summand is at most

    M_l(a,b)=W_l(a) exp(b).                         (10)

If L is the first omitted order and q=1600/[a(2L+1)]<1, then

    sum_(l>=L)|term_l(t)| <= M_L(a,b)/(1-q).         (11)

Indeed W_(l+1)/W_l=1600/[a(2l+1)] is decreasing. This inequality covers
every omitted mode and is used by the certificate executable.

For n derivatives on[a,b], differentiation of exp(it)t^(-m-1) in(8) gives

    |term_l^(n)| <= M_l(a,b) [1+(l+n)/a]^n.         (12)

Each rising factorial (m+1)_q for q<=n is bounded by(l+n)^q;
the binomial sum gives (12). For l>=L the consecutive majorant ratio is
at most

    q_n=1600/[a(2L+1)] * [1+1/(a+L+n)]^n.

When q_n<1, the derivative tail is the l=L expression in(12) divided by
1-q_n. This proves compact punctured convergence of all axis derivatives,
including the derivatives in the odd/degenerate test. Bounds are absolute,
not relative to a possibly highly cancelled sum.

## 4. Entire representation and what is known at t=0

Independently inserting(8) gives the same representation sent by the lead:

    E_sigma(w)=sum_(l>=0) sigma^l(2l+1)a_l
                       sum_(m=0)^l (l+m)!/[m!(l-m)!] w^m,

    F_+(t)=exp(it)[1+(i/t)E_+(i/(2t))],
    F_-(t)=exp(-it)+(i/t)exp(it)E_-(i/(2t)).        (13)

To avoid clashing with H_l, this packet calls the lead's H_eps function
E_sigma. Coefficient interchange is valid: on |w|<=W>0 the absolute lth
term is bounded by a constant times

    (2l+1)40^(2l+1)(2W)^l/(2l+1)!!,

whose consecutive ratio tends0. Thus E_sigma is entire. This is a statement
about the summed field, not a truncated angular polynomial.

For real x>=0 define

    S(x)=sum_(l>=0) x^l/(2l-1)!!
        =1+x integral_0^1 exp[x(1-u^2)/2]du
        <=1+x exp(x/2).                             (14)

Termwise expansion and the beta integral prove the identity. It holds as
an entire identity for complex x. Applying(10) before summing gives the
valid whole-axis upper envelope

    |F_sigma(t)| <=1+(40/t)exp(t)
                       [1+(1600/t)exp(800/t)].      (15)

This is not a nonvanishing lower bound near zero.

Both E_sigma are nonpolynomial. To see this, if E_sigma were a polynomial,
the scattered axis value in(13) would be exp(it)/t times a finite polynomial
in1/t. The finite polynomials in(8), one for each order, form a triangular
basis with nonzero leading coefficients, so this value would be realized
by a finite outgoing axisymmetric multipole sum. Subtract it from the
actual scattered field. The difference is analytic and axisymmetric near
any nonzero point of that ray and is zero on an axis interval. Expanding
in rho^(2m), the Helmholtz recurrence

    4(m+1)^2 A_(m+1)=-(D_z^2+k^2)A_m

forces every coefficient to vanish there. Analytic continuation in the
connected punctured space makes the fields equal everywhere. Spherical
orthogonality then makes all higher multipole coefficients zero. But(6)
is an alternating decreasing series with first ratio1600/[2(2l+3)]<1
for every l>=400, hence j_l(40)>0 and a_l!=0 for every such l. Contradiction.

Therefore the two holomorphic functions F_sigma(t), defined by(13) on
the complex punctured t-plane, have essential singularities at0. Entire
nonpolynomial E_sigma at infinity remains essential after the invertible
changes and analytic factors in(13). This does not imply any real-axis
zero, any fixed-phase asymptotic, or absence of zeros on the positive ray.
The exact first unresolved endpoint arrow is a lower bound or complete
phase obstruction for these summed functions as real t decreases to0.

## 5. Exact local Taylor certificate

Fix rational c>rho>delta>0 and retain modes0..N only for computation. This
partial sum is an approximation; the true field is always (1). For one
source-weighted Hankel mode write g(c+x)=sum_n g_n x^n. Its radial ODE gives

 c^2(n+2)(n+1)g_(n+2)+2c(n+1)^2g_(n+1)
 +[n(n+1)+c^2-l(l+1)]g_n+2c g_(n-1)+g_(n-2)=0,    (16)

with negative-index terms zero. Initial g_0,g_1 come from(4),(7).
The incident Taylor coefficients are exp(sigma*ic)(sigma*i)^n/n!.
Summing the mode coefficients produces P_n,0<=n<=J, of the actual
finite partial sum at c, with exact rounding intervals.

On the complex disk |z-c|<=rho put a=c-rho and x=1600/a. From(9),(14),
both the full function and every such finite partial sum satisfy

    |F_N(z)| <= M=exp(rho)+(40/a)exp(c+2rho)
                                    [1+x exp(x/2)]. (17)

Cauchy's coefficient inequality bounds the finite-sum Taylor remainder
on |t-c|<=delta by

    R_T=M (delta/rho)^(J+1)/(1-delta/rho).          (18)

The omitted-mode error on the real cell is R_L from(11), with
L=N+1,a=c-delta,b=c+delta. Each real or imaginary component differs from
its P_0 component by at most

    B=R_T+R_L+sum_(n=1)^J (|Re P_n|+|Im P_n|)delta^n. (19)

If one component's exact interval distance from0 exceeds B's upper bound,
then the true complex field is nonzero on the entire closed cell.
No sampling-to-continuum inference occurs.

`interval.cjs` implements rational outward enclosures at scale10^-DIGITS
using exact BigInt floor/ceiling. Addition, multiplication, division,
squaring and complex division retain endpoint enclosures. The elementary
series for exp,cos,sin and(6) stop only when their absolute remaining term
ratio is <=1/2, adding twice the next absolute term. Normalized Hankel
factors use(5). Intervals of H_l(40) never divide by0 in the recorded run.
The certificate uses180 decimal places, N=700 and J=64 for the first scan.
Scientific-notation displays are abbreviated; proof decisions are made
with exact integers, and the executable reproduces every inequality.

## 6. Original endpoint t=40

The exact Wronskian gives

    Q_sigma=F_sigma'(40)=(-i/1600)
                      sum_l (2l+1)(sigma*i)^l/h_l(40).

The zero angular trace at40 and the radial PDE give F''=-2Q/40.
For G=F/(t-40), analytic removal gives

    G(40)=Q, G'(40)=-Q/40,
    G''(40)=[(6/1600-1)Q-Delta_S Q/1600]/3.

These agree with the lead's independently provided formulas. The original
sphere satisfies the simple-root phase condition identically; it is not
an interior candidate. Any collar certificate must bound the quotient or
F' with the known boundary zero removed, rather than divide a truncated
small residual by an arbitrarily small distance.

## 7. Sources and exact applicability

All identities used are for integer l>=0 and the displayed real/complex
arguments away from0. Local downloaded sources are `downloads/10.49.html`,
`10.51.html`, `10.53.html`, `10.54.html`; mathematical alt-text was inspected.
paper_id=DLMF-Ch10, theorem_id/equation=10.49.1,10.49.6,10.49.17--18,
10.51.1--2,10.53.1,10.54.1; arXiv id=not applicable. The bounds and summed
identities are proved above. The elementary integral formula was reconstructed,
not used as an unexamined asymptotic result. No theorem from an arXiv search
result or a paper abstract is imported. No C095 realization/degree argument,
C096 contact theorem, or old verifier label enters these calculations.

Scope: the analytic identities and bounds are candidate exact derivations;
individual successful compact cells are validated numerical exclusions subject
to independent code/proof audit. They do not decide the entire seed or CB/SC.
