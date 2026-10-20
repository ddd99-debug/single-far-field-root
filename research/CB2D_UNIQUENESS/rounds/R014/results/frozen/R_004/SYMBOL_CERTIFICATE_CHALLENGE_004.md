# R014 R — full actual-source symbol and contour challenge 004

**CHECKPOINT.** The coordinator's source-specific symbol calculation and
its stated conditional computer-assisted certificate check in the scope
specified below. The complete symbol has winding 6, and the desmoothed
real phase operator has Fredholm index -12. This excludes a right inverse
onto arbitrary real phase data at this particular trial. It does **not**
decide solvability for the actual residual, let alone the nonlinear problem.

This is participating nonleading checking of coordinator mathematics.
The additional exact integer endpoint audit in section 9 is R author work,
verified here, not independently accepted new mathematics. Neither this
packet nor agreement with another floating winding is two-fresh terminal
acceptance.

FIRST_REPORT_004 was frozen at 2026-10-20T16:48:15.4000435Z, before
adaptation, execution or repair. Its SHA-256 is
`b0e0af715f54eeacba3670f3c27529d8fa5d99973e3f8d27bac29179b4117ffd`.
The unchanged hard end is 2026-10-20T21:03:52Z.
RH_MODE=RETHLAS_ONLY; requested Astra/ultra, actual backend UNKNOWN.

## 1. Versions, scope and the physical equation

The following are the exact carrying versions. Full paths, reading scope,
byte lengths and hashes are also in READ_INDEX_004.json.

| Input | SHA-256 |
|---|---|
| Coordinator 010 | 9835565bd271f44647988c4cfa1c578f2fb6e5302d085375ce9a0f95e19a1f63 |
| Coordinator 012 | 308ddd1f1e1fcdad616cd0b22f71f4b0dafa4251ae8d66f72e2e099422da06bd |
| Uncertified 010 diagnostic | f3a5eaa20cb35ef3bcfbf8f54c4d620b1f91167df767fe40bca8cc3f5c499ea9 |
| 012 certificate JSON | f0cf0230d6bc39cd292034839d94c95c1a6aaf4dfee9bc34b19c74041a2f9b14 |
| Failed script 011 | 2460187bf51a2a4620e4c007dd9f90ae7f902767b730e878b691da1ae60ad885 |
| Executed script 012 | 191452e72dae8524965c3d972c1dbf7c19c6afb3aedc6f2c5c68985f502878ad |
| Failure/repair receipt | 7a2c59ee66d4298c2ff72274aa93d843d39f1c861c9f0399a171d2753dad9ac8 |
| C002 complete construction draft | 425cd4e4a54098f64aff52da59db3857d2b72849adc38df5be36b16b3f050f97 |

C002 is used here for the exact disk and source conventions and its
explicit Bessel series, not as inherited acceptance of all its small-radius
inverse estimates. Its complete text was read, recovering the missing
middle of an initially truncated display. Likewise, the large certificate
JSON was fully parsed and every mathematical field compared; no claim is
made that an initially truncated display showed all its rational digits.

Let the original fixed parameters be k>0 and d in S¹. Choose a rotation O
with Oe1=d and set y=k O^T x. Then

\[
 p(x)=e^{ikd\cdot x}=e^{iy_1}.
\]

The disks with dimensionless radii 2 and 6 are physical disks of radii
2/k and 6/k, centered at zero. Their positive gap is 4/k. No frequency,
incidence or amplitude is selected after choosing a different problem.
Normal derivatives scale as q_physical=k q_dimensionless; dimensionless
normal displacements are k times physical displacements. The fixed
far-field normalization

\[
 s(r\widehat x)=\frac{e^{i\pi/4}e^{ikr}}{\sqrt{8\pi kr}}
                  F(\widehat x)+O(r^{-3/2})
\]

is preserved by this rotation and scaling, with the observation direction
rotated. The outgoing fundamental solution remains (i/4)H0^(1).

In the remaining calculations k=1 means these dimensionless coordinates.
Put H_n=J_n+iY_n. The actual original-plane disk solution is

\[
 U_r(R,\theta)=\sum_{n\in\mathbb Z}i^n
  \left[J_n(R)-\frac{J_n(r)}{H_n(r)}H_n(R)\right]e^{in\theta}.
 \tag{1.1}
\]

This is the full Fourier expansion of the coefficient-one plane wave plus
an outgoing scattered field. The Wronskian gives

\[
 J_nH'_n-J'_nH_n=\frac{2i}{\pi r},\qquad
 q_{r,n}=i^n\left(J'_n-\frac{J_nH'_n}{H_n}\right)
       =-\frac{2i\,i^n}{\pi r H_n(r)}.                         \tag{1.2}
\]

In particular the minus sign, the factor 2, the radial factor r, and i^n
all survive. J_n,Y_n cannot simultaneously vanish at a positive real
argument because their Wronskian is nonzero. No H_n denominator is zero.
From H_-n=(-1)^n H_n and i^-n=(-1)^n i^n,
q_r,-n=q_r,n. This is evenness of the actual complex source, not the
conjugacy condition for a real source.

Let E transfer an outgoing inner-circle trace to the outer circle:

\[
 E_n=\frac{H_n(6)}{H_n(2)}=:e_n,\qquad
 T_n=i^n\left[J_n(6)-\frac{J_n(2)}{H_n(2)}H_n(6)\right].
 \tag{1.3}
\]

The outer trace-to-far-field map \(\mathcal B\) has multiplier

\[
 (\mathcal B v)_n=-\frac{4i(-i)^n}{H_n(6)}v_n.                \tag{1.4}
\]

Indeed H_n(R) has leading term
\(\sqrt{2/(\pi R)}e^{i(R-n\pi/2-\pi/4)}\); dividing it by the
original far-field factor gives exactly \(-4i(-i)^n\). This also proves
injectivity of \(\mathcal B\). The common original incident field cancels
in the difference, so \(F_2-F_6=\mathcal B T\).

For real speeds h,g, the actual Eulerian scattered variations have inner
and outer boundary data -h q2 and -g q6. Thus the Newton equation for
the difference of the TWO actual far fields is exactly

\[
 0=\mathcal B T-\mathcal B E(hq_2)+\mathcal B(gq_6)
 \quad\Longleftrightarrow\quad E(hq_2)-gq_6=T.               \tag{1.5}
\]

This equation checks. It is different from the moving trace equation
with \(b=\partial_R U_2(6)\). The exact relation is
\(q_6=b-\Lambda T\). Consequently the old conversion term
\(\mathcal B(g\Lambda T)\) is retained by (1.5); no off-root replacement of
b by q6 has been silently made. A fixed-outer obstruction does not rule
out this joint equation or joint nonlinear motion.

The circle transfer is outgoing, and (1.1)–(1.5) contain every integer
mode. They never invert an annular Dirichlet problem. Zeros of annular
radial factors and all resonant kernel modes therefore are not discarded.
The represented singularities lie inside the inner material; there is
no extra physical illumination or fluid point source.

## 2. Real projection and analytic sharp

Write \(\rho=1/3,\ L=\log3\), and \(P_n=\rho^{|n|}\). Taking the imaginary
part after multiplying (1.5) by \(\overline{q_6}\) gives the necessary
equation

\[
 Ah=f,\qquad
 A=P^{-1}\Im[M_{\overline{q_6}}E M_{q_2}],\qquad
 f=P^{-1}\Im(\overline{q_6}T),\quad h\ {\rm real}.           \tag{2.1}
\]

It does not divide by q6. If q6(theta)=0, (1.5) still requires the entire
complex equality E(hq2)=T there, while (2.1) loses that pointwise
condition. Even away from isolated zeros, recovering g requires real
smooth divisibility of E(hq2)-T by q6, not merely an L² phase solution.
Nonvanishing of the symbol below does not assert that q6 has no real
zeros.

For a periodic analytic function v define

\[
 v^\sharp(z)=\overline{v(\overline z)}
      =\sum_j\overline{v_{-j}}e^{ijz}.
 \tag{2.2}
\]

For the even q_r this is \(\sum_j\overline{q_{r,j}}e^{ijz}\).
It is the analytic continuation of the real-circle conjugate.
In particular \(q^\sharp(\theta-iL)\) is **not**
\(\overline{q(\theta-iL)}\); the latter equals
\(q^\sharp(\theta+iL)\).

If \(\mathcal Jv=\overline v\) on the real circle, the complex-linear
extension of the real operator is

\[
 A_{\mathbb C}=\frac1{2i}P^{-1}
  \left(M_{q_6^\sharp}E M_{q_2}
             -M_{q_6}\overline E M_{q_2^\sharp}\right).
 \tag{2.3}
\]

Here \(\mathcal J E\mathcal J=\overline E\), because e_-n=e_n.
The imaginary-part operation in (2.1) is only used on real h;
(2.3), not that nonlinear-looking notation on arbitrary complex h,
defines its natural complexification. Conjugating (2.3) changes both
the sign of 1/i and the order of its two terms. Hence
\(\mathcal J A_{\mathbb C}\mathcal J=A_{\mathbb C}\).

## 3. Bounded desmoothing and the complete principal symbols

For each fixed positive r the integer series in section 5 give factorial
decay of q_r,n. Thus for every finite \(\sigma\),
\(\sum_j e^{\sigma|j|}|q_{r,j}|<\infty\). Equation (1.3) similarly gives
factorial decay of T: J_n(6) is bounded by a constant times 3^n/n!,
and the second term has still smaller factorial size. Products with
q6sharp preserve every finite exponential weight. Therefore the actual
f in (2.1) is in L² and indeed in every finite Fourier exponential
weight. This does not establish its membership in Ran(A).

For \(C_v=P^{-1}M_vP\), its matrix entry is

\[
 (C_v)_{nm}=\rho^{|m|-|n|}v_{n-m},\qquad
 |(C_v)_{nm}|\le e^{L|n-m|}|v_{n-m}|.
 \tag{3.1}
\]

Young's convolution inequality gives
\(\|C_v\|_{\ell^2\to\ell^2}\le\sum_j e^{L|j|}|v_j|\).
This proves boundedness of the composite operator; it does not call
P^-1 bounded on arbitrary L² data.

For completeness, the fixed-radius Hankel asymptotic used here follows
from the same full series, with no large-radius approximation. Divide
the negative-power finite sum by its leading term. It becomes

\[
 1+\sum_{j=1}^{n-1}
   \frac{(n-j-1)!}{(n-1)!}\frac{x^{2j}}{j!},\qquad x=r/2.
 \tag{3.2}
\]

For j<=n/2, the factorial quotient is at most (2/n)^j,
giving excess O(1/n). For j>n/2 it is at most 1/j!,
so the remaining tail is bounded by the tail of
\(\sum_j x^{2j}/(j!)^2\), which is smaller than O(1/n).
The regular and logarithmic series divided by the leading term have
factor \(x^{2n}/[n!(n-1)!]\) times at most a polynomial in n.
Consequently

\[
 H_n(r)=-\frac{i(n-1)!}{\pi}(2/r)^n[1+O_r(1/n)],
 \quad m_n:=\rho^{-|n|}e_n\longrightarrow1.                 \tag{3.3}
\]

The finitely many small orders are finite and nonzero. Hence
E=P M_m, M_m-I is compact diagonal, and the same holds for its conjugate.

Let P+ project onto n>=0 and P- onto n<0. For n,m>=0 the weight in
(3.1) is \(e^{L(n-m)}\), exactly the multiplier for v(theta-iL).
For n,m<0 it is \(e^{-L(n-m)}\), exactly the multiplier for
v(theta+iL). In each opposite-sign block, for a fixed j=n-m there
are at most |j| matrix positions. Their errors are bounded by
2 e^{L|j|}|v_j|. Thus

\[
 C_v=M_{v(\theta-iL)}P_+ +M_{v(\theta+iL)}P_-+K_v,
 \quad \|K_v\|_{\rm HS}^2\le
       4\sum_j|j|e^{2L|j|}|v_j|^2<\infty.                 \tag{3.4}
\]

The analogous calculation without the exponential proves
[P±,M_w] compact for smooth w. Multiplying bounded operators by the
compact M_m-I or the compact remainders in (3.4) remains compact.
Substituting into (2.3) and commuting P± through the right multiplier
therefore gives

\[
 A_{\mathbb C}\equiv M_{a_+}P_+ +M_{a_-}P_-\pmod{\mathcal K},
 \tag{3.5}
\]
\[
 a_+(\theta)=
 \frac{q_6^\sharp(\theta-iL)q_2(\theta)
                 -q_6(\theta-iL)q_2^\sharp(\theta)}{2i},
 \qquad a_-(\theta)=\overline{a_+(\theta)}.                 \tag{3.6}
\]

The conjugate relation uses (2.2), including its reversal of the complex
shift. Every cross-frequency block was bounded before being discarded
as compact. No finite Fourier truncation establishes (3.5).

These arguments work on the full L² space. They do not give an analytic
inverse with an unspecified unchanged width. On weighted Fourier spaces,
conjugated multiplication consumes the extra shift L; the source
coefficients here supply it, but a nonlinear continuation would still
need its own quantified widths, inverse cost and remainders.

## 4. Fredholm index and the real dimension

Suppose a+ is nowhere zero and has counterclockwise winding w. Both
symbols in (3.5) are then invertible smooth functions. For
\(B=M_{a_+}P_++M_{a_-}P_-\), use
\(Q=P_+M_{1/a_+}+P_-M_{1/a_-}\). Commuting projections and
multipliers modulo compact operators proves QB=I+compact and
BQ=I+compact.

This implies finite-dimensional kernel, closed range and finite
cokernel. For example, an orthonormal kernel sequence would be fixed
up to sign by a compact error. If the range were not closed, choose
unit vectors perpendicular to the kernel with images tending to zero;
the parametrix gives a convergent subsequence, whose nonzero limit is
both in and perpendicular to the kernel. The adjoint parametrix
similarly bounds the cokernel.

Remove the winding: a+ e^-iwtheta has a smooth periodic logarithm g,
obtained by integrating its logarithmic derivative. The path
\(e^{iw\theta}e^{tg(\theta)}\), together with its conjugate negative
symbol, stays nonzero. The Fredholm index is locally constant: split
domain and codomain into kernel/complement and range/cokernel.
The complementary invertible block remains invertible under small
perturbations; the remaining finite Schur block has fixed dimension
difference. Compact perturbations and the continuous path preserve
the index by the same parametrix and finite-block argument.

The endpoint model is
\(e^{iw\theta}P_++e^{-iw\theta}P_-\). For w>=0, its image modes are
n+w>=w from the positive half and n-w<=-w-1 from the negative half.
It is injective and misses precisely -w,...,w-1, hence has index -2w.
For w<0 the two image ranges cover every mode and overlap in 2|w|
modes, giving kernel dimension 2|w| and the same formula. Therefore

\[
 \operatorname{ind}_{\mathbb C} A_{\mathbb C}=-2w.           \tag{4.1}
\]

P+ assigns the zero mode asymmetrically, so the simple model need not
itself commute exactly with conjugation. This causes only a finite-rank
difference and does not justify guessing the real index from that
model's real vectors. Instead use the actual commutation proved in
section 2: kernel and cokernel of A_C are complexifications of the
real kernel and cokernel. Their complex dimensions equal the
corresponding real dimensions. Hence

\[
 \operatorname{ind}_{\mathbb R} A=-2w.                       \tag{4.2}
\]

There is no additional doubling to -24. Restoring physical units
multiplies A by k² and f by k, with h_dimensionless=k h_physical.
Nonzero scalar rescaling does not alter the index.

## 5. Exact constants and integer Hankel intervals

The certificate uses exact rational interval arithmetic, not decimal
approximations declared exact. Its class I implements endpoints for
addition, sign reversal, four-product multiplication, monotone
reciprocal on an interval separated from zero, and a squared interval
that includes zero whenever the original interval does. The final
denominator intervals are asserted strictly positive. floor_rat and
ceil_rat widen to multiples of 10^-50 using integer floor division;
negative endpoints are rounded in the correct outward direction.

### 5.1 Constants, including the gamma inequality

Machin's formula is
\(\pi=16\arctan(1/5)-4\arctan(1/239)\). Tangent addition gives angle
pi/4, and the elementary angle bounds put the expression in the correct
principal range. The alternating next-term enclosures for 50 and
16 terms are valid. Their interval difference reverses the second
interval endpoints as required.

For t=(x-1)/(x+1) in [0,1),

\[
 \log x=2\sum_{j=0}^{N-1}\frac{t^{2j+1}}{2j+1}+R_N,\quad
 0\le R_N\le\frac{2t^{2N+1}}{(2N+1)(1-t^2)}.               \tag{5.1}
\]

Thus the 110-term log3 and 400-term log10 enclosures are valid.
The script's H_10000 sum is an exact rational, and log10000=4 log10.

To check the gamma bound without assuming an asymptotic remainder,
write

\[
 t_j=\frac12\left(\frac1j+\frac1{j+1}\right)
                   -\log(1+1/j),\qquad x_j=\frac1{2j+1}.
\]
\[
 t_j=4\sum_{m\ge1}\frac{m}{2m+1}x_j^{2m+1},\quad
 \frac{j^{-2}-(j+1)^{-2}}{12}
       =\frac43\sum_{m\ge1}m x_j^{2m+1}.                   \tag{5.2}
\]

The first coefficients agree at m=1; every later first coefficient is
strictly smaller. Therefore \(0<t_j<[j^{-2}-(j+1)^{-2}]/12\).
Summing j>=n and telescoping the trapezoidal sum gives

\[
 0<\gamma-H_n+\log n+\frac1{2n}<\frac1{12n^2}.             \tag{5.3}
\]

This is exactly the script's sign and enclosure. In particular it does
not interchange the lower and upper Euler constant bounds.

### 5.2 Full integer series and finite-order remainders

For n>=0 and x=r/2, put
\(t_{n,j}=(-1)^j x^{n+2j}/[j!(n+j)!]\). Then

\[
 J_n(r)=\sum_{j\ge0}t_{n,j},
\]
\[
 \pi Y_n(r)=
 -\sum_{j=0}^{n-1}\frac{(n-j-1)!}{j!}x^{2j-n}
 +2(\log x+\gamma)J_n(r)
 -\sum_{j\ge0}(H_j+H_{n+j})t_{n,j}.                       \tag{5.4}
\]

The finite sum is empty at n=0. These are C002's explicit identities,
also obtained directly from
\(J_\nu(r)=\sum_j(-1)^j x^{2j+\nu}/[j!\Gamma(j+\nu+1)]\)
and
\(Y_\nu=(\cos\pi\nu J_\nu-J_{-\nu})/\sin\pi\nu\).
Taking the integer limit, the j<n reciprocal-gamma zeros contribute
the displayed negative finite sum; differentiating the remaining
terms gives \(\psi(j+1)=H_j-\gamma\) and the logarithmic term.
The factorial majorants justify the termwise limits on compact positive
r intervals. This derivation fixes both signs in (5.4); no arbitrary
normalization of Y is permitted.

The script retains j=0,...,80 for n=0,...,40. Let tnext be
\(|t_{n,81}|\) and
\(\eta=x^2/[82(n+82)]<1\). Every subsequent term ratio is at most eta.
Thus

\[
 |J-J_{\le80}|\le\frac{t_{\rm next}}{1-\eta}.
\]

For the harmonic series, \(H_j+H_{n+j}\le n+2j\). Its tail is bounded by

\[
 t_{\rm next}\left(\frac{n+162}{1-\eta}
                         +\frac{2\eta}{(1-\eta)^2}\right)
 \le\frac{2(n+82)t_{\rm next}}{(1-\eta)^2}.                \tag{5.5}
\]

The last inequality follows after multiplication by (1-eta)^2:
the left numerator is n+162-(n+160)eta, at most 2n+164.
This checks the script's perhaps loose but valid factor
2(n+NSERIES+2). The full finite negative-power sum is retained exactly.
Interval products with the same J may overestimate correlations;
they do not exclude any true value.

The code then calculates the real and imaginary parts of

\[
 -\frac{2i}{\pi r(J+iY)}
   =\frac{-2Y-2iJ}{\pi r(J^2+Y^2)},                       \tag{5.6}
\]

and rotates them n times modulo four by (re,im)->(-im,re).
This is precisely (1.2). Both source radii and all retained orders have
strictly positive interval denominators in the reproduced calculation.

### 5.3 Every omitted source mode and angular derivative

At the two actual radii r=2,6, x=1,3. For n>=41 let
\(L_n=(n-1)!x^{-n}/\pi\). The finite terms in (5.4) are all negative
in Y and have magnitude at least L_n. The remaining regular part is
bounded in absolute value using

\[
 |J_n|\le\frac{x^n}{n!}e^{x^2},\quad
 \sum_j(H_j+H_{n+j})|t_{n,j}|
      \le\frac{x^n}{n!}(n+2x^2)e^{x^2},\quad
 |\log x+\gamma|<3.
\]

After division by L_n the combined bound is at most

\[
 \frac{(n+24)e^9\,9^n}{n!(n-1)!}
 <\frac{(n+24)3^9\,9^n}{n!(n-1)!}<\frac12.                \tag{5.7}
\]

The last inequality is an exact rational test at n=41, followed by
the ratio
\(9(n+25)/[(n+24)n(n+1)]<1\). The elementary positive factorial series
gives e<3. Thus no negative-power cancellation can destroy
\(|Y_n|\ge L_n/2\), and

\[
 |q_{r,n}|\le\frac4r\,\frac{(r/2)^n}{(n-1)!}.             \tag{5.8}
\]

The proof as needed is for r=2,6. Coordinator 012's shorthand “r<=6”
must not be justified by \(|\log(r/2)+\gamma|<3\) near r=0: that
inequality is false there. This does not affect the actual certificate,
which uses only x=1,3. If a uniform all-small-r version were wanted,
the logarithmic factor would have to be bounded together with x^(2n).
No such extension is needed or promoted here.

For the omitted moment of order s=0,1,2, include both signs and use
z=(r/2)shift, with z=1 for q2 and z=9 for the shifted q6. The first
majorant at n=41 is

\[
 \frac8r\,\frac{n^s z^n}{(n-1)!}.
\]

Its successive ratio is \(z(n+1)^s/n^{s+1}\), decreasing with n
for these s and less than one at 41. The script's first-term divided
by one-minus-ratio therefore bounds the complete remaining series.
For finite modes it uses the exact shift weights 3^n+3^-n and the
safe norm \(|\Re q|+|\Im q|\). For the tail it overbounds these by
2*3^n, already included in (5.8)'s two-sign factor.

If ma,mb are the retained source moments and ta,tb their tail bounds,
the r-th product-tail bound is

\[
 \sum_{j=0}^r {r\choose j}
   [tb_j\,ma_{r-j}+mb_j\,ta_{r-j}+tb_j\,ta_{r-j}].
 \tag{5.9}
\]

It covers “only outer omitted”, “only inner omitted”, and “both omitted”.
The two products in (3.6) have identical bounds, and their factor 1/2
cancels the factor two; there is no missing tail factor.
All infinite source and first/second derivative tails are paid.

## 6. Polynomial intervals and all monomial terms

By evenness, the Laurent coefficient of (3.6) at ell is real:

\[
 s_\ell=\sum_{j+m=\ell}3^j
                 \Im(\overline{q_{6,j}}q_{2,m}).           \tag{6.1}
\]

The shift is 3^j, not 3^-j or 3^|j|. The latter appears only in an
upper bound for tails. The code sums j,m=-40,...,40 into interval
coefficients for ell=-80,...,80, widening each interval outward.
Real interval multiplication produces
\(\Re q6_j\Im q2_m-\Im q6_j\Re q2_m\), with the correct sign.

Let K=80, let c_n be the midpoint of the interval for ell=n-K,
and r_n its radius. Define the exact rational-coefficient polynomial
\(P_*(z)=\sum_{n=0}^{160}c_n z^n\), and the true full contour
\(S(\theta)=e^{iK\theta}a_+(\theta)\).
Writing tail_j for (5.9), the certificate uses

\[
 \|S-P_*(e^{i\cdot})\|_\infty
       \le E_s=\sum_n r_n+tail_0,
\]
\[
 \|S'-(P_*(e^{i\cdot}))'\|_\infty
       \le E_{s,1}=\sum_n n r_n+tail_1+K\,tail_0,
\]
\[
 \|S''\|_\infty\le M_2=
  \sum_n n^2\max(|s_{n-K}^{lo}|,|s_{n-K}^{hi}|)
                 +tail_2+2K\,tail_1+K^2tail_0.             \tag{6.2}
\]

These are exactly the three code expressions. In particular the
monomial's first and second derivatives are included; using only the
derivative of a+ would have been incorrect.

The reproduced displays, not substitutes for the exact stored rationals,
are:

| Bound | Approximate display |
|---|---:|
| tail0 | 1.1624028146883316e-8 |
| tail1 | 4.991630213967e-7 |
| tail2 | 2.1456835245637827e-5 |
| E_s | 4.665543210203331e-6 |
| E_s,1 | 4.234314902173611e-4 |
| M2 | 3.661623757732959e7 |
| C0=sum abs(c_n) | 4679.133441594669 |
| C1=sum n abs(c_n) | 413709.240885096 |

The reality of ALL the coefficients in (6.1), including omitted modes,
gives \(S(-\theta)=\overline{S(\theta)}\).
Reflection is legitimate for the true contour, not only the midpoint
polynomial.

## 7. Binary64 assumptions and their conservative error allowance

The frozen script checks radix=2 and mant_dig=53. These checks alone
are not a proof of the semantics of all complex operations or that every
intermediate is normal. Coordinator 012 explicitly states its binary64
arithmetic assumption. Under rounded finite binary64 arithmetic its
budget is valid; the following reconstruction gives its needed scale.

Set u=2^-53 and d=160. The rational nodes below have modulus one.
Their real/imaginary integer numerators and denominator are exactly
representable at the successful mesh. Correctly rounded divisions give
a complex node error less than 4u. Multiplication by i only swaps and
changes signs. Rational midpoint conversion has relative error at most
u, apart from a possible tiny absolute underflow term. Forming
the derivative coefficients i*n*c_n introduces one further real
multiplication; allow 3u|n c_n| plus an absolute underflow term.

For one complex multiplication computed from real products and sums,
componentwise error bounds and Cauchy–Schwarz give a norm error at most
5u|v||z| at this degree of accuracy; allowing 8u covers the subsequent
complex addition. Including the node error yields a Horner error
recurrence with multiplier no greater than 1+16u and local contributions
bounded by 16u times the size of the exact suffix and its next coefficient,
plus an absolute underflow allowance. Each exact suffix at a unit node
is at most its coefficient absolute sum. Summing the recurrence for
d<=160, with (1+16u)^161<2, bounds the total by

\[
 64(d+1)u(C+1),                                           \tag{7.1}
\]

for either the value or angular derivative polynomial. The +1 dominates
the finitely many subnormal absolute errors as well. Coefficients,
suffixes and final results have bounds far below overflow at the recorded
C0,C1. The stated allowance

\[
 E_H=1024(d+1)^2u(C+1)                                    \tag{7.2}
\]

is much larger. The exact audit additionally checked that the stored
binary64 budgets are at least the exact rational right side of (7.2).
They are approximately 1.37918e-5 and 1.21915e-3.

The integers 1024 and (d+1)^2 and multiplication by u are exactly
representable here; upperfloat(C+1) compares its binary64 result to the
exact Fraction and moves upward if needed. The final nextafter covers
the remaining product rounding. Subsequent positive sums/products in
E0,E1 and the radius use nextafter at the relevant additions/products.
Multiplication by 2 or the dyadic h does not cause an unaccounted
positive-sum rounding. The apparent “normal operands” limitation in the
comment does not justify ignoring an underflow term; (7.1)'s +1 allowance,
and independently section 9's exact enclosures, cover it here.

Thus there is no carrying arithmetic gap within the explicitly stated
model. This is not a claim of formally verified CPython/hardware
semantics. Section 9 goes further for the particular executed nodes by
checking each actual dyadic output against an exact integer interval;
that addition is separately identified as R author evidence.

## 8. The complete contour, seams, and exact winding

For N=8192 the upper semicircle uses

\[
 z_j=\frac{N^2-j^2+2ijN}{N^2+j^2},\quad 0\le j<N,
\]

then i*z_j in the next quadrant, and finally -1. The exact identity
\((N^2-j^2)^2+(2jN)^2=(N^2+j^2)^2\) puts every node on the unit circle.
Its angle is 2 arctan(j/N); the derivative of arctan is at most one,
so every adjacent angular spacing, including the last step to the
quadrant endpoint, is at most h=2/N.

The first quadrant excludes i, which is the next quadrant's first node.
The second excludes -1, which is appended exactly. There are no omitted
quarter seams. The upper list has 2N+1 vertices. Reversing its interior
and conjugating gives the lower semicircle in increasing angle, omitting
duplicate +/-1. Thus the full closed polygon has 4N=32768 vertices,
oriented counterclockwise in its parameter. Each lower arc is the
reflection of an upper one and may use that arc's endpoint as the
comparison center; no assumption that it is the lower arc's initial
endpoint is required.

Let v_j be a computed polynomial vertex and v'_j its computed angular
derivative. The latter uses coefficients i*n*c_n, rather than the
unmultiplied complex derivative dP/dz. Put

\[
 E_0=E_s+E_H,\quad E_1=E_{s,1}+E_{H,1},\quad
 D_j=|\Re v'_j|+|\Im v'_j|+E_1.
\]

With outward-rounded versions of these quantities, the code uses

\[
 R_j=2E_0+D_j h+\tfrac12 M_2h^2.                          \tag{8.1}
\]

Taylor's formula for S on the true arc gives
\(|S(\theta_j+\delta)-v_j|\le E_0+D_j\delta+M_2\delta^2/2\).
The adjacent computed endpoint is within another E0, so both the
true arc and the straight segment from v_j to v_{j+1} lie in the ball
of radius R_j centered at v_j. The certificate checks

\[
 \max(|\Re v_j|,|\Im v_j|)>R_j.                            \tag{8.2}
\]

Since that maximum is <=|v_j|, each ball excludes zero. Interpolating
between the true arc and polygon segment point by point remains in
the convex ball. The local homotopies agree at their common endpoints,
giving a closed full-contour homotopy avoiding zero. Reflection supplies
all the lower balls, including the arc at -1 and the closing arc at +1.
The appended -1 value has its own evaluation error bound; it is covered
by the preceding upper ball and the reflected ball.

The first mesh N=4096 fails (8.2); its minimum comparison margin is
-1.4003808768847819. This is a failure of that sufficient bound, not
a zero of the symbol. The N=8192 mesh passes. Section 9 verifies the
minimum margin as the exact dyadic rational

\[
 \frac{4536614649359799}{2251799813685248}
       >\frac{20146}{10000}=2.0146.                       \tag{8.3}
\]

The worst upper node is quadrant 0, j=36.

For exact polygon winding, consider an edge p->q crossing the real
axis with the half-open convention
p_y<=0<q_y or q_y<=0<p_y. Its x-coordinate at the crossing is

\[
 x_{\rm cross}=\frac{p_xq_y-q_xp_y}{q_y-p_y}.              \tag{8.4}
\]

An upward crossing of the positive ray contributes +1 and a downward
crossing -1. Thus the frozen script's det>0 upward / det<0 downward
tests are correct. All stored floating coordinates are exact dyadic
rationals under Fraction.from_float, so the determinant signs are exact.
The ball test already excludes an origin intersection. The half-open
convention counts vertices on the ray once, including the initial
positive-real vertex; horizontal edges do not create a missing origin
crossing.

The reproduced polygon has 172 real-axis crossing events, of which
86 cross the positive ray, all with positive increment. The exact sum
is 86. Therefore

\[
 \operatorname{wind}S=86,\qquad
 \operatorname{wind}a_+=86-80=6,\qquad a_+\ne0\text{ on }S^1.
 \tag{8.5}
\]

The monomial subtraction has the correct sign because the parameter
theta increases counterclockwise. A finite-mode plot or angle unwrapping
is not used for (8.5).

## 9. Executed reproduction and added exact endpoint audit

The original 012 script was not executed in its supplied location or
modified. A reproduction copy at
`results/R014_R/certify_symbol_reproduction_004.py` has only these
two path-line substitutions:

1. ROOT becomes the current isolated cwd and DEST becomes
   `results/R014_R/reproduction_004`.
2. The clock path becomes `input/RUN_CLOCK.json`.

REPRODUCTION_PATH_CHANGES_004.json records the exact old/new lines and
their reversible byte equality. The adapted source hash is
`73575c07871256f0f9bc2df097301107ddb8b782331a763f16ca7d4dfaaade05`.
It ran under the expressly supplied Python executable, with exit code
zero and no escalation or alternate runtime. No output was written
outside this lane.

Every mathematical field of the reproduced JSON equals the original
certificate exactly, including every source interval, all 161 polynomial
intervals, both attempted meshes and all 86 crossing records. Only the
two timestamps and the expected adapted-script hash differ.
The failed 011 script and failure receipt remain unchanged. A decoded
source diff verifies that 012 differs only by its destination and the
missing `return out`; the original 011 failure is not rerun or
retroactively labeled a certificate.

### Additional R computation: exact intervals at every used endpoint

To test the operation/error allowance directly, `audit_certificate_004.py`
also evaluates the exact rational midpoint polynomial and its exact
angular derivative at all exact upper nodes using integer intervals.
This is a new R-authored computation; it is not a silent edit of 012.

Choose Q=2^192. Represent an interval by integer endpoints [l,u]/Q.
For exact rational alpha=n/d with d>0, multiplication uses

\[
 [l,u]/Q\mapsto
 [\lfloor\min(ln,un)/d\rfloor,\,
        \lceil\max(ln,un)/d\rceil]/Q.                     \tag{9.1}
\]

Real and imaginary Horner products use four such scalar operations
and exact interval addition/subtraction. Each rational coefficient is
initially enclosed using floor and ceiling of Q*c; derivative coefficients
use the exact rational n*c, not the rounded derivative coefficients.
Induction over the 160 Horner steps proves enclosure at each exact node,
with no binary64 assumption. The node components are the exact integers
over N²+j², including the exact quadrant swap.

The actually computed binary64 vertices and derivatives are treated as
arbitrary exact dyadic points. The maximum distance of each component
from its enclosing interval endpoints gives an exact L¹ error bound,
which also bounds the complex modulus error. The audit checks:

* all 16385 upper value nodes, including the appended -1;
* all 16384 derivative nodes used in (8.1);
* every actual floating radius against the EXACT rational required
  radius \(2(E_s+E_H)+(|\Re v'|+|\Im v'|+E_{s,1}+E_{H,1})h+M_2h^2/2\);
* every exact dyadic comparison margin against 20146/10000;
* every ray crossing by (8.4), and equality of the crossing records
  with the coordinator certificate.

The largest enclosed L¹ errors are approximately 2.78473e-11 for values
and 2.76240e-9 for angular derivatives, far below the stated budgets.
All radius outward-slack tests are nonnegative as exact Fractions.
EXACT_ENDPOINT_AUDIT_004.json stores the exact rational maxima, minimum
margin, minimum slack and a hash of the upper vertex stream.

This additional check removes the need to infer the particular
evaluated-node errors from radix/mantissa assertions alone. It still
trusts Python's arbitrary-precision integer/Fraction semantics; it is
neither a Lean certificate nor a hardware formalization. It does not
replace the source and full-tail proof in sections 5–6. It is explicitly
participating author evidence and requires a separate reviewer before
being called independently accepted new work.

Reproduction instructions: run the path-only reproduction copy once
in a fresh `reproduction_004` destination, then run the audit script,
using the supplied Python path. The reproduction intentionally refuses
an existing output directory and observes the original deadline.
Do not delete or overwrite a frozen output to rerun it; use a separately
bound future destination if authorized. The audit script can reproduce
its checks from the existing fixed inputs, but after freeze its reports
must likewise be preserved. Logs and actual exit-code receipts accompany
both executions.

## 10. Consequence, keep/drop decisions, and the first unpaid arrow

Combining (4.2) and (8.5) gives the specific conclusion

\[
 \operatorname{ind}_{\mathbb R}A=-12,\qquad
 \dim_{\mathbb R}\operatorname{coker}A
      =\dim_{\mathbb R}\ker A+12\ge12.                    \tag{10.1}
\]

The operator is bounded Fredholm on the full real L² circle space.
It cannot have a right inverse onto arbitrary desmoothed real phase
data. This is the actual q2,q6 operator, not one made from freely
chosen surface densities. The small-radius Neumann inverse cannot be
transferred to this 2/6 trial as an unrestricted inverse.

The exact scope is essential. An index does not provide a nonzero
pairing of the actual f with any element of ker(A*). An infinite-
dimensional closed range of codimension at least 12 can still contain
this particular analytic f. No finite least-squares result or
dimension count fills that gap. Even membership in Ran(A) would still
require full complex reconstruction of real g, all normal-zero
conditions, adequate smoothness/analytic widths, nonlinear bounds and
a positive distinct geometric endpoint.

| Test | Decision and exact reason |
|---|---|
| Actual q normalization and fixed physical k,d | KEEP: (1.1)–(1.4), with radii 2/k,6/k and unit plane |
| Use q6 in the joint far-field equation | KEEP: actual two-field derivative; b-q6=Lambda T remains |
| Replace this by a fixed-outer trace obstruction | DROP: different off-root equation |
| Analytic sharp and shift sign | KEEP: (2.2), (3.6), exact weights 3^j |
| Bounded desmoothing and compact-block reduction | KEEP on the stated full L² space |
| Full source and derivative tails | KEEP at the two specified radii; no arbitrary-small-r log shortcut |
| Nonzero complete symbol / winding 6 | KEEP within the stated certificate model; exact endpoint addition separately authored |
| Real Fredholm index -12 | KEEP; no extra doubling |
| Universal right inverse at this trial | EXCLUDED by the exact Fredholm index |
| Actual f is outside Ran(A) | UNPAID; no pairing has been computed or proved here |
| q6 has no real zeros | NOT ASSERTED; original no-division equation retained |
| One Newton step gives a nonlinear root | DROP as an inference |
| General U/B/N, N2/X2 or nonlinear no-go | NOT OBTAINED |

No repair of the coordinator's carrying formulas is needed for this
specified trial. The only narrowing noted is that the displayed simple
log bound is used at r=2,6, not as a proof for every r<=6.
The exact endpoint enclosure is additional evidence, not a newly
accepted universal theorem.

Old statements and new statements remain separate:

* R001/R002's real phase, Green, off-root and radial-tangential identities
  are retained; the present disk calculation has zero graph tangential
  velocity at its reference circles but does not erase the general term.
* R003's transverse two-monopole family exclusion and MAIN002's failed
  sufficient smallness test are unchanged and do not imply (10.1).
* C002's small-radius full-real-system calculations remain their own
  author result; this report uses its conventions, not an inherited
  acceptance of those inverse bounds.
* C003's independently reported floating winding is corroborating
  discovery only; it is neither this certificate nor an actual-rhs
  pairing. No unseen C003 or MAIN003 proof has been promoted.
* R013/C023 finite-fiber statements are not re-proved or promoted.
  C093/C095 do not acquire planar acceptance. All hidden-fluid and
  general nonnested branches remain outside this one disk trial.

**Exactly one first open physical arrow for this mechanism:** decide
whether the same actual
\(f=P^{-1}\Im(\overline{q_6}U_2|_{r=6})\) admits an admissible full real
correction, including (1.5) at all q6 zeros. A rigorously nonzero
actual cokernel pairing could reject this linear correction; a full
solution with costs could support further nonlinear work. Neither
outcome is supplied by the index.

U absent; B absent; N absent. No new complete P branch exclusion;
the new result is D-scope full-source operator and certificate evidence.
Earlier scoped P/D findings are preserved. N2, X2, X0 and M remain
unproved. Original illumination was retained throughout.
No whole-problem verifier, fresh terminal audit, service or Lean claim
is made. No nested model, Git, Goal, configuration/shared-service,
memory/search retry or shared-store change occurred.
This completes only R's 004 challenge and does not close R014.
