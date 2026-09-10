# Complex-order remainder control and a reduction of the actual signed source

Terminal verdict: CHECKPOINT.

RH_MODE=RETHLAS_ONLY; DEVICE=A. Single lead, no helper/model delegation, no
verifier call. Required configured role: gpt-6-astra/ultra; effective backend
identity UNVERIFIED. This is author mathematics for the root's independent
review, not a verified blueprint.

The new results are a uniform **growing-truncation theorem for the actual
radial functions**, quantitative zero-free bounds on a full right cone,
an explicit continuation of the large comparison block, and a reduction of
the **complete actual mixed mismatch** modulo an entire function of order
at most 1/3. The actual radiation blocks are retained. The central signed
lower bound and the original physical alternatives are not decided.

## Definitions and dependency boundary

The physical variables remain r=k|x| and t=x dot d/|x|; the incident wave is
exp(irt) with coefficient one. Let a<b be the first two positive roots of
j_1, A_r=j_1'(r), alpha=a/b, c=alpha^2, beta=b^2/a, gamma_r=b^2/r.
These are auxiliary radii, not a pair of physical obstacles.

The native first assessment was saved before matching references were read.
All source paths in this proof are matching staged copies under
data/relay001/continuation_016_complex_order.refs/. No embedded author
acceptance is a premise. Fresh exact finite M02 arithmetic is in
logs/relay001/continuation_016_complex_order/block_02_certificate.json.
The copied certificate source was changed only in its output destination;
both byte versions and the precise diff are archived.

Throughout, an entire function belongs to F_p if its Taylor coefficients
satisfy |f_n|<=C K^n/(n!)^p for some finite C,K. F_3 functions have order
at most 1/3 and have zero exponential type. Finite polynomials are included.
A sequence has the corresponding bound when this inequality holds in its
degree index. Constants may depend on a,b and a fixed polynomial weight.

# lemma 1: exact complex-order normalization and an elementary Gamma bound

## statement

For positive real r, set nu=z+1/2 and define
\[
 j_z(r)=\sqrt{\pi/(2r)}J_\nu(r),\quad
 y_z(r)=\sqrt{\pi/(2r)}Y_\nu(r),\quad
 h_z^\pm(r)=\sqrt{\pi/(2r)}(J_\nu(r)\pm iY_\nu(r)).
\]
Use the real logarithm of r/2, the positive square root, and the principal
logarithm on Re nu>0. These functions match the prescribed integer-degree
radial functions; h_l^+=h_l and h_l^-=conj(h_l).

Write x=Re nu, y=Im nu, u=r^2/4, and
\[
 A(\nu,r)=\Gamma(\nu)(r/2)^{-\nu}/\pi,\qquad
 P(\nu,r)=\sum_{k\ge0}\frac{(-u)^k}{k!(\nu+1)_k},
\]
\[
 E(\nu,r)=\frac{\pi(r/2)^{2\nu}}{\Gamma(\nu)\Gamma(\nu+1)}P(\nu,r).
\]
For nu not an integer put
\[
 S(\nu,r)=\sum_{k\ge0}
       \frac{u^k}{k!\prod_{s=1}^k(\nu-s)}.
\]
Empty products equal one. Exactly,
\[
 \frac{J_\nu}{A}=E,\quad
 B^Y:=-\frac{Y_\nu}{A}=S-\cot(\pi\nu)E,
\]
\[
 B^+:=\frac{H_\nu^{(1)}}{-iA}=S+(i-\cot(\pi\nu))E,\quad
 B^-:=\frac{H_\nu^{(2)}}{iA}=S+(-i-\cot(\pi\nu))E.                 (1)
\]
The B functions, unlike the separate S and cotangent terms, are holomorphic
through every positive integer nu.

For x>=1, |y|<=2x, and 0<r<=8,
\[
 |P|\le e^{16/x},\quad
 |E|\le B(x)e^{16/x},\qquad
 B(x)=\pi x^{1-2x}\exp((6+\log16)x+6).                            (2)
\]

## dependencies and primary definitions

The defining series is
J_nu(r)=(r/2)^nu sum_{k>=0}(-r^2/4)^k/[k!Gamma(nu+k+1)].
The connection identity is
Y_nu(r)=[cos(pi nu)J_nu(r)-J_{-nu}(r)]/sin(pi nu), with its removable
limits at integer nu. H^(1)=J+iY and H^(2)=J-iY.
Source: paper_id=NIST-DLMF-Ch10; theorem_id=10.2.2, 10.2.3, 10.4.3;
arXiv id=not applicable; https://dlmf.nist.gov/10.2 and
https://dlmf.nist.gov/10.4. Spherical normalization is DLMF 10.47.3--6:
https://dlmf.nist.gov/10.47. The arguments are positive real, so no
argument-plane cut is crossed. The DLMF spherical formulas are stated at
integer degree; the displayed complex-degree definition is ours, with its
integer agreement checked below.

Gamma reflection is Gamma(nu)Gamma(1-nu)=pi/sin(pi nu) for noninteger nu
(paper_id=NIST-DLMF-Ch5; theorem_id=5.5.3; no arXiv id;
https://dlmf.nist.gov/5.5#E3). Gamma's Euler integral is
Gamma(v)=integral_0^infinity t^(v-1)e^(-t)dt for Re v>0
(DLMF 5.9.1 specialized to mu=1 and its exponential coefficient equal to
one; https://dlmf.nist.gov/5.9). These identities, not an external
large-order theorem, are used. Relevant pages were downloaded and extracted
in matching refs/retrieval before use. DLMF 10.19 was read and expressly
not used for a complex-order estimate: its fixed-argument leading formulas
assume positive real order.

## proof

The J series converges locally normally in degree, because reciprocal Gamma
is entire and its shifted denominators give factorial decay in the summation
index on compact degree sets. At integer N>=0, shifting the series for
J_{-N} past its first N zero reciprocal-Gamma terms gives
J_{-N}=(-1)^N J_N. This removes the apparent singularity of the Y connection
formula at every integer; negative integers are treated identically.
For degree zero and one, the half-integer J and Y series give the specified
sine/cosine formulas. Their three-term recurrence follows by subtracting
adjacent J series and using Gamma(v+1)=v Gamma(v), then applying the same
identity to Y. After multiplication by sqrt(pi/(2r)) this is precisely
the spherical recurrence in the staged definitions. Thus integer agreement
is literal, for all degrees, not asymptotic.

Reflection can also be checked without a large-order result: the product
of the two Euler integrals, followed by their beta-variable substitution,
gives integral_0^infinity t^(nu-1)/(1+t)dt when 0<Re nu<1. A keyhole
contour with the same branch gives pi/sin(pi nu); meromorphic continuation
proves the stated reflection identity. Combining it with the J_{-nu}
series uses
Gamma(k+1-nu)=Gamma(1-nu) product_{s=1}^k(s-nu).
The two factors (-1)^k cancel, proving (1). The Gamma normalizer is nonzero
in the right half-plane.

Here is a direct quantitative Gamma estimate, avoiding a sector version of
Stirling. Integrating the beta integral by parts N times gives
\[
 \int_0^1 t^{v-1}(1-t)^Ndt
   =\frac{N!}{v(v+1)\cdots(v+N)}.
\]
After the substitution t=s/N, dominated convergence, with dominating
function s^(Re v-1)e^(-s), gives Euler's limit for Gamma(v).
Taking its modulus relative to the same limit at x proves
\[
 \frac{|\Gamma(x+iy)|}{\Gamma(x)}
   =\prod_{k\ge0}\left(1+\frac{y^2}{(x+k)^2}\right)^{-1/2}.
\]
This product is positive; use log(1+t)<=t and
sum_{k>=0}(x+k)^(-2)<=x^(-2)+x^(-1). Also integration on [x,x+1]
alone gives Gamma(x)>=x^(x-1)e^(-x-1), for x>=1. Therefore
\[
 |\Gamma(x+iy)|\ge x^{x-1}
       \exp(-x-1-y^2/(2x^2)-y^2/(2x)).
\]
Since Gamma(nu+1)=nu Gamma(nu), |nu|>=x, |y|<=2x and r/2<=4,
this gives
\[
 \left|\frac{\pi(r/2)^{2\nu}}{\Gamma(\nu)\Gamma(\nu+1)}\right|
 \le \pi x^{1-2x}e^{6x+6}16^x=B(x).
\]
Finally |nu+s|>=x for s>=1 bounds the absolute P series by e^(16/x).
All operations above are on absolutely convergent integrals, products or
series on their stated domains. This proves (2).

## scope limitations and first unsupported extension

No assumption that S alone is holomorphic at integer order is made.
No interpolation of the forced M02 solution follows from this radial
normalization alone. Reproducibility: inspect the downloaded definitions
and the exact algebra above; no numerical premise is used.

# theorem 2: growing truncation through the real-order crossings

## statement

Let x=Re nu>=1024, |Im nu|<=2x, 0<r<=8, and t=x-1/2. For every integer
128<=N<=t/2 define the finite rational-order expression
\[
 S_N(\nu,r)=\sum_{k=0}^{N-1}
       \frac{(r^2/4)^k}{k!\prod_{s=1}^k(\nu-s)} .
\]
Its displayed denominators are nonzero on this domain. For each
bullet in {Y,+,-},
\[
 |B^\bullet(\nu,r)-S_N(\nu,r)|
 \le {\cal R}_N(x):=
       2\frac{(32/t)^N}{N!}+5B(t)e^{16/t}.                         (3)
\]
In particular
\[
 |B^\bullet(\nu,r)-1|<1/16.                                     (4)
\]
Choosing N=floor(t/2) makes the right side of (3)
at most exp(-x log x+O(x)), uniformly in this cone and r.
It is a growing falling-factorial truncation, not a claim of a convergent
ordinary power series in 1/nu.

## proof

First exclude open radius-1/4 disks about positive integers. On their
complement, |nu-s|>=1/4 for every positive integer s. For k<=N,
|nu-k|>=x/2. Thus the k=N term of S has magnitude at most
(32/x)^N/N!. For k>=N the next-term ratio is at most
16/[(k+1)/4]=64/(k+1)<1/2. The entire remaining infinite series is
therefore bounded by twice its first term. This proves
|S-S_N|<=2(32/x)^N/N!.

On the same excluded-disk domain, |cot(pi nu)|<4. To check this
elementarily, if |Im nu|>=1/8, use |cot(pi nu)|<=coth(pi/8)
<=1+8/pi<4. Otherwise the real part is at distance at least
sqrt(3)/8>1/5 from an integer. The identity
|sin(pi nu)|^2=sin^2(pi Re nu)+sinh^2(pi Im nu), together with
sin(pi s)>=2s for 0<=s<=1/2, then gives |cot|<3.
Insert these bounds and (2) in the three exact identities (1).
This proves (3) off the disks, even with x in place of t.

Now fix a point inside one of the deleted disks centered at an integer L.
Throughout that disk the real part is at least x-1/2=t. The poles of
S_N lie only among 1,...,N-1, far outside this disk because N<=t/2.
The actual normalized B functions are holomorphic there by Lemma 1.
Apply the maximum-modulus principle to B^\bullet-S_N on the closed
disk. Its boundary remains in the cone |Im nu|<=2Re nu, and is at
distance >=1/4 from every positive integer. On that boundary the
previous estimate applies with the same N. The functions
(32/s)^N and e^(16/s) decrease with s, and B(s) decreases for s>=1023:
its logarithmic derivative is -2log s+4+log16+1/s<0 there.
Replacing the boundary real part by t proves (3) inside the disk as well.
This explicitly keeps the pole-cancelling connection terms until after
their cancellation.

For (4) choose N=128, which is always allowed. The absolute partial sum
minus one is bounded by e^(32/t)-1<=32/(t-32). At t>=1023 this is
at most 32/991. Also
\[
 B(1023)
 < 4\,3^6\,1023\left(\frac{16\,3^6}{1023^2}\right)^{1023}
 <2^{-6500},
\]
using pi<4 and e<3. The first remainder term is less than 2^(-511).
Since e^(16/t)<2, their sum together with 32/991 is less than 1/16.
The two nontrivial rational comparisons are reproduced exactly in
radial_interval_tests.py; alternatively clear their integer denominators.
For the growing choice N=floor(t/2), the elementary bound
log N!=N log N-N+O(log N) in the first term of (3), and the explicit
formula for B, give exp(-x log x+O(x)). This proves the theorem.

## quantitative scope

Both radii a,b lie in (0,8), so the constants are common to them.
Every shift nu+2s, s>=0, remains in the cone and has a larger real part;
the estimates are uniform over all such shifts, not sampled shifts.
The theorem includes the real axis and the boundaries |Im nu|=2Re nu.
It asserts no zero-free region in the finite part Re nu<1024 and no
extension to a Stokes boundary Re nu=0. There is no extrapolation from a
positive-real-order asymptotic.

# corollary 3: actual quotient denominators and holomorphic conjugation

## statement

For nu=z+1/2 in the preceding cone, y_z(r), h_z^+(r), h_z^-(r) are nonzero
for every 0<r<=8, with the lower bound
\[
 |y_z(r)|,\ |h_z^\pm(r)|
 \ge \frac{15}{16}\sqrt{\frac{\pi}{2r}}\,
       \frac{|\Gamma(\nu)|}{\pi}(r/2)^{-x}.                       (5)
\]
For q^+(z)=h_z^+(b)/h_z^+(a), q^-(z)=h_z^-(b)/h_z^-(a), and
Q(z)=y_z(b)/y_z(a), write R for any one of these three quotients. Then
\[
 \frac{15}{17}\alpha^{x+1/2}
 \le |R(z)|\le\frac{17}{15}\alpha^{x+1/2},\qquad
 \left|\frac{R(z+2)}{R(z)}\right|<1/2,
\]
\[
 |R(z+2)-R(z)|>\tfrac12|R(z)|.                                (6)
\]
All these bounds hold simultaneously after every nonnegative even shift.

On this domain q^-(z)=overline(q^+(\bar z)). This is the holomorphic
continuation of conjugate(q_l). Pointwise overline(q^+(z)) is not that
continuation.

## proof

Equation (5) is (4) with the exact normalizers restored. Every R(z) is
alpha^(z+1) times the ratio of two normalized B factors. Equation (4)
bounds each factor between 15/16 and 17/16 in modulus. Thus (6) follows,
since
\[
 |R(z+2)/R(z)|\le
   \alpha^2(17/15)^2<(9/25)(17/15)^2<1/2.
\]
The reverse triangle inequality gives the difference bound. Reflection
of the J series and Y connection formula at real positive argument gives
the Schwarz relation. It also explains why complex conjugation in the
original degree equations must be replaced by q^-.

For reference the truly radiative coefficient is controlled as well.
The identity B^+-B^-=2iE, with (4), gives
\[
 |(q^+-q^-)/q^+|\le6 B(x)e^{16/x}.                             (7)
\]
For example, cross-multiply the two ratios; their numerator is
2i(E_b B^-_a-E_a B^-_b), their denominator for this relative quotient
is B^-_a B^+_b, and use |E_a|+|E_b|<=2B(x)e^(16/x).
Together with (6) and kappa(z)=z(z-1)/(2(2z+1)), this bounds the exact
continued recurrence coefficients p(z),t(z) by a polynomial in |z|
times B(x)e^(16/x), respectively B(x+2)e^(16/(x+2)).
No pointwise conjugation occurs in those formulas.

## adverse test

At every integer L>=32 and either actual radius,
\[
 \mathop{\rm Res}_{\nu=L} S(\nu,r)
 =\frac{(r^2/4)^L}{(L-1)!\,L!}P(L,r)>0.                        (8)
\]
Indeed the terms k=L+j have residue
u^(L+j)(-1)^j/[(L+j)!(L-1)!j!], whose sum is (8).
The alternating P series has decreasing terms and
P(L,r)>=1-16/(L+1)>0. The residue of cot(pi nu)E is exactly E(L,r)/pi,
the same number. Thus deleting this apparently small term would introduce
nonremovable poles at actual radii. The normalized Y/H functions have
none. Fresh integer intervals certify (8) at L=32 for both root intervals.

This is a counterexample to a proposed radial replacement, not a
counterexample to the actual signed sum or to QTAIL.


# lemma 4: the actual integer data and an explicit comparison continuation

## statement

Retain the forced M02 definitions, without changing the forcing:
\[
 q_j=h_j^+(b)/h_j^+(a),\quad \delta_j=q_j-\bar q_j,\quad
 d_j=\bar q_{j+2}-\bar q_j,\quad
 \kappa_j=\frac{j(j-1)}{2(2j+1)},
\]
\[
 p_j=\kappa_j\delta_j/d_j,\quad
 t_j=-(\kappa_{j+2}+1)\delta_{j+2}/d_j,\quad
 G_j=\frac{(-i)^j}{2}\{j_j(b)-\bar q_j j_j(a)\},\quad
 f_j=(G_j-G_{j+2})/d_j.
\]
The bounded solution has x_0=x_1=0 and, for l>=2,
\[
 -p_{l-2}x_{l-2}+(1-t_{l-2}+p_l)x_l+t_lx_{l+2}
          =f_{l-2}-f_l.                                         (9)
\]
It exists uniquely and is factorial. Put X_l(r)=h_l^+(r)x_l/h_l^+(a)
and i^l X_l(r)=U_l(r)+iV_l(r).

For j>=128 define
\[
 Q_j=y_j(b)/y_j(a),\quad
 G^0_j=\frac{(-i)^j}{2}(j_j(b)-Q_jj_j(a)),\quad
 f^0_j=(G^0_j-G^0_{j+2})/(Q_{j+2}-Q_j).
\]
Set x^0_l=f^0_{l-2}-f^0_l for l>=130 and x^0_l=0 for l<130;
X^0_l(r)=y_l(r)x^0_l/y_l(a) in the high degrees and zero otherwise.
The definition never divides by a low-degree y_l(b).
Let U^0_l(r)=i^l X^0_l(r), which is real. Then
\[
 U-U^0,\quad V \quad\hbox{have factorial-cubed bounds}.            (10)
\]
Both U and U^0 are factorial.

The high comparison data have an explicit holomorphic interpolation.
Use the actual complex radial functions from Lemma 1 and set
\[
 H(z)=j_z(b)-Q(z)j_z(a),\qquad
 F^0(z)=\frac{H(z)+H(z+2)}{2[Q(z+2)-Q(z)]},
\]
\[
 {\mathcal U}^0_r(z)=\frac{y_z(r)}{y_z(a)}
                     [-F^0(z-2)-F^0(z)].                        (11)
\]
It is holomorphic on the interior of Re(z+1/2)>=1026,
|Im z|<=2(Re(z+1/2)-2), including neighborhoods of its boundary
points on which the denominator bounds hold. It equals U^0_l(r)
at every integer l in that domain, for both parity classes.
Its finite head is retained separately as specified above.

## dependencies, proof of the actual data, and fresh exact arithmetic

The angular identity
\[
 (1-t^2)P_l''=-l(l-1)P_l+
       2\sum_{j\le l-2,\ l-j\ {\rm even}}(2j+1)P_j
\]
follows by differentiating the Legendre recurrence and telescoping.
Rodrigues' formula and integration by parts give the coefficient-one
plane coefficients (2j+1)i^j j_j(r). Eliminating the outgoing zero-sector
coefficients at the two walls therefore gives exactly
\[
 \sum_{l\ge j+2,\ l-j\ {\rm even}}(q_l-\bar q_j)x_l
       =\kappa_j\delta_jx_j+G_j.                                 (12)
\]
Taking two same-parity differences yields (9).

Here are all inverse premises needed, reconstructed from the selected
M02_COMPLETE_PROOF and TAIL_PROOF. The finite spherical Hankel formula
follows by induction from the radial recurrence. Multiplying it by its
conjugate gives
\[
 |h_l(r)|^2=r^{-2}\sum_{v=0}^l
   \frac{(l+v)!}{(l-v)!}\frac{(2v)!}{v!^2(2r)^{2v}}.
\]
One can verify the multiplication identity independently by substituting
the finite polynomial into the third-order equation for |r h_l|^2:
its coefficients have C_0=1 and
C_{v+1}=(2v+1)[l(l+1)-v(v+1)]C_v/[2(v+1)].
The top coefficient is B_l^2 with B_l=(2l-1)!!. Descending-term ratios
and the J series give
\[
 \frac{B_l}{r^{l+1}}\le |h_l(r)|
 \le\frac{B_l}{r^{l+1}}e^{r^2/(l+1)},\quad
 |j_l(r)|\le\frac{r^l}{(2l+1)!!}e^{r^2/[2(2l+3)]}.                (13)
\]
The designated roots satisfy 4<a<9/2, 77/10<b<8 and alpha<3/5.
For j>=128, writing
epsilon_j=2*8^(2j+1)/[(2j-1)!!(2j+1)!!], (13) proves
\[
 |q_{j+2}/q_j|<3/4,\quad |d_j|>|q_j|/4,\quad
 |p_j|\le4j\epsilon_j,\quad |t_j|\le4(j+6)\epsilon_{j+2}.
\]
Indeed the first ratio is bounded by
(9/25)exp(64/130+81/512)<(9/25)exp(2/3)<18/25<3/4;
the remaining statements follow by cross-multiplication and the reverse
triangle inequality. Also epsilon_{j+1}/epsilon_j
=64/[(2j+1)(2j+3)]<1/1000.

The separately adapted certify_blocks.py 02 was executed in this lane.
It encloses both roots in intervals of width 10^-70, verifies opposite
signs of sin r-r cos r at the endpoints, certifies d_0,...,d_131 nonzero,
and bounds the inverse of the principal block 2,...,129 by 13 in the
complex coefficient-l1 sup norm. Endpoints are integers divided by
10^110; every multiplication/division rounds outward. Each LU reciprocal
is tested, and explicit forward/backward row bounds enclose the inverse
norm. The exact rational calculation also proves
10^5 epsilon_128<10^-100. The root branches (pi,3pi/2) and (2pi,5pi/2),
and strict monotonicity of tan r-r there, identify exactly the first two
positive roots. This is not a floating-point root or residual premise.

Let A_0 be this finite block plus identity on degrees >=130. The displayed
tail bounds, including both joining couplings, give
||A-A_0||<=10^5 epsilon_128. Thus
||A_0^(-1)(A-A_0)||<13*10^-100<1.
The convergent geometric operator series inverts the full bounded-sequence
operator. The forcing f is factorial by (13) and the geometric reciprocal
bound on q. Rearranging (9) bounds x_l by its factorial forcing and
||x|| times the factorial-small p,t, proving factorial decay.

For reconstruction put Y_j=p_jx_j+t_jx_{j+2}+f_j.
Equation (9) gives Y_j-Y_{j+2}=x_{j+2}, and Y_j tends to zero.
Summation recovers the genuine parity tails, including j=0,1.
The residual of (12) is constant on each parity and tends to zero.
The eliminated zero-sector coefficients are then
\[
 \bar c_j=
 \frac{-j(j-1)x_j+2(2j+1)\sum_{l\ge j+2,\ {\rm parity}}x_l
              -(2j+1)(-i)^j j_j(a)}{\overline{h_j(a)}}.
\]
This restores the prescribed plane forcing and both walls in every degree.
No hidden compatibility at infinity or omitted low degree is used.

Explicitly the reconstructed fields are u=exp(irt)+sum_j c_j h_j(r)P_j(t)
and v=(1-t^2)sum_{l>=2}X_l(r)P_l''(t). Factorial traces and the radial
recurrence give convergence with all derivatives on every compact annulus
away from r=0, so the radial differentiations used below are legitimate.

For high real degrees, (13) and |j/h|<epsilon_l imply y_l<0 at both
radii and comparable to h_l. The normalized Y formula of Theorem 2
also gives y_l(r)=-B_l r^(-l-1)(1+O(1/l)). Consequently
Q_{j+2}/Q_j tends to c. Its nonvanishing difference holds already for
every j>=128: the identity |y/h|=sqrt(1-|j/h|^2) and (13) give
|Q_{j+2}/Q_j|<=(18/25)/(1-epsilon_128^2)<3/4. Thus that difference
is bounded below by Q_j/4 throughout the comparison's stated integer
domain, not merely beyond an unspecified asymptotic threshold.
Let eta_j(r)=j_j(r)/y_j(r) and
theta_j=eta_j(a)-eta_j(b). Direct quotient algebra gives
\[
 q_j-Q_j=-Q_j\theta_j/(\eta_j(a)+i),\quad
 \delta_j=2iQ_j\theta_j/(1+\eta_j(a)^2).                          (14)
\]
Both eta and theta have factorial-square bounds. The denominators in
the comparison f^0 and actual f are comparable to Q_j, so writing their
difference over a common denominator shows f-f^0 is factorial-cubed.
This uses only factorial forcing and (14), not a sharp sign asymptotic.

Subtract the comparison from (9):
\[
 x_l-x_l^0=(f_{l-2}-f^0_{l-2})-(f_l-f_l^0)
    +p_{l-2}x_{l-2}+(t_{l-2}-p_l)x_l-t_lx_{l+2}.
\]
Each product on the right is factorial-cubed; fixed shifts and polynomial
weights are absorbed by increasing its geometric constant. The exact
analogue of (14) for h_l(r)/h_l(a)-y_l(r)/y_l(a), times x_l^0,
proves the same bound after transport. Since i^lX_l^0 is real,
(10) follows. All finitely many excluded degrees are kept and absorbed
in the constants.

For (11), note that G^0(z)=exp(-i pi z/2)H(z)/2, and the phase changes
by -1 under a two-degree shift. Hence
f^0(z)=exp(-i pi z/2)F^0(z), and
i^z[f^0(z-2)-f^0(z)]=-F^0(z-2)-F^0(z).
This proves exact matching, including both parities. Corollary 3 proves
every radial and shifted-difference denominator in (11) nonzero in the
specified domain. There is no uniqueness assertion from integer data.

## comparison commutator and its analytic meaning

For n>=130 and r=a,b define
\[
 D_n^0(r)=\frac{2n+1}{r^2 y_n(r)}
 +2(2n+1)\sum_{s\ge1}(-1)^s
    [\lambda^0_{n+2s}(r)-\lambda^0_n(r)]U^0_{n+2s}(r),\quad
 \lambda^0_j=y_j'/y_j,                                         (15)
\]
and set D_n^0=0 for n<130. This is an explicit factorial sequence.
Radial derivatives are taken before wall restriction.

There is also a holomorphic high-degree interpolation of (15), obtained by
replacing n by z and U^0 by (11), using the same sum over s>=1.
Here is the convergence check, rather than an interpolation of an
asymptotic sequence. On any compact subset of the displayed z-domain,
the J series, (3), and the exact Gamma shift identities bound
U^0(z+2s) by C K^(2s)/|Gamma(z+2s-1/2)|, allowing a fixed polynomial
in s. Differentiating the radial defining series on r in [a,b] gives
lambda^0(z+2s)=-(z+2s+1)/r+O(1/s). This last bound can be obtained
directly by differentiating the finite sum in (3): each term gains
2k/r, its tail is bounded by a constant times (N+1)(32/t)^N/N!,
and the E term gains at most C(|nu|+1) in (2). The same disk argument
applies to the radial derivative, since it too is holomorphic in degree.
Thus the differences of lambda^0 grow at most linearly in s. The series
in (15) converges normally on those compact degree sets.

To retain internal angular shells, put S_l(w)=i^(-l)P_l(iw) and
L_l=(2l-1)!!/l!. Direct Rodrigues expansion gives
\[
 [w^n]\sum_l Z_l S_l(w)
       =L_n\sum_{s\ge0}(n+1/2)_sZ_{n+2s}/s!.                  (16)
\]
For Z=U^0,D^0 use
L(z)=2^z Gamma(z+1/2)/(sqrt(pi)Gamma(z+1)) and the same infinite
sum, with (11) or (15), to interpolate its high Taylor coefficients.
Normal convergence follows from the preceding Gamma bound: on compact
z sets, (z+1/2)_s/s! grows polynomially in s, while Gamma(z+2s-1/2)
in the denominator supplies a (2s)! scale. This interpolation matches
the actual comparison Taylor values, with every internal shell retained.

This proves existence of these particular high comparison interpolants.
It does NOT prove a uniform growing-truncation bound after all angular
shells, nor interpolate the actual V,T data, nor authorize a saddle
contour deformation. These distinctions are needed in the final open arrow.

# lemma 5: replacing only the large real block in the complete actual source

## statement

For the actual first field put
E_r(t)=sum_{l>=2}X_l(r)P_l''(t),
B_r(t)=v_r-(u_r)^*, and
i^n[P_n]B_r=D_n+iT_n.
The source is the literal quadratic source
G_r=g_r/rho=(E_r^*B_r-E_r B_r^*)/(i A_r).

In addition to (10),
\[
 T\text{ is factorial-cubed},\qquad D-D^0\text{ is factorial-cubed}.
                                                                    (17)
\]
Let F_Z(w)=sum_l Z_l S_l(w), with its indicated radius. The complete even
rotated source is exactly
\[
 C_r(w)=\frac{F_V''(-w)F_D(w)+F_V''(w)F_D(-w)
              -F_U''(-w)F_T(w)-F_U''(w)F_T(-w)}{A_r}.            (18)
\]
Define C_r^0 by replacing only F_U,F_D in (18) by F_{U^0},F_{D^0},
and retain the ACTUAL F_V,F_T. Then
\[
 C_r-C_r^0\in F_3.                                             (19)
\]
Every low degree, both conjugate products, and every internal angular shell
remain in this equality.

## proof

Put sigma_n=1/(r^2|h_n|^2), zeta_n=Re(h_n'/h_n).
The Wronskian j_n y_n'-j_n' y_n=1/r^2 follows from the radial ODE
and the degree-zero normalization, then the recurrence. Applying the
angular identity in Lemma 4 before wall restriction gives
\[
 [P_n]B_r=-n(n-1)(\lambda_n-\bar\lambda_n)X_n
   +2(2n+1)\sum_{j\ge n+2,\ {\rm parity}}(\lambda_j-\bar\lambda_n)X_j
   -\frac{i(2n+1)(-i)^n}{r^2\bar h_n},
\]
where lambda_n=h_n'/h_n and Im lambda_n=sigma_n.
Rotating by i^n proves the exact formulas
\[
 D_n=2n(n-1)\sigma_n V_n+(2n+1)y_n\sigma_n
 +2(2n+1)\sum_{s\ge1}(-1)^s
    [(\zeta_{n+2s}-\zeta_n)U_{n+2s}
                  -(\sigma_{n+2s}+\sigma_n)V_{n+2s}],            (20)
\]
\[
 T_n=-2n(n-1)\sigma_n U_n-(2n+1)j_n\sigma_n
 +2(2n+1)\sum_{s\ge1}(-1)^s
    [(\zeta_{n+2s}-\zeta_n)V_{n+2s}
                  +(\sigma_{n+2s}+\sigma_n)U_{n+2s}].            (21)
\]
All sums are absolute; the factorial estimates justify each operation.

In high degrees sigma is factorial-square, 1/y and j are factorial,
and |zeta_n|+|lambda_n^0|<=C(n+1). With eta=j/y the exact real-radius
identities are
\[
 \eta'=-1/(r^2 y^2),\quad
 \sigma=\frac{1}{r^2y^2(1+\eta^2)},\quad
 \zeta-\lambda^0=\frac{\eta\eta'}{1+\eta^2}.                    (22)
\]
Thus zeta-lambda^0 has a factorial-fourth-power bound. Subtract (15)
from (20). The plane difference is
-(2n+1)eta_n^2/[r^2y_n(1+eta_n^2)], factorial-quintic.
The sigma V terms and the (zeta-lambda^0)U^0 terms are also
factorial-quintic or better. The remaining terms contain U-U^0
and are factorial-cubed by (10). This proves the D assertion.

For (21), sigma U and j sigma are factorial-cubed; the zeta V
tail is factorial-cubed. In a term containing sigma_n times a parity
tail of U, the tail of U is bounded by its factorial bound at n,
so the product is again factorial-cubed. The other sigma U terms
are even more directly bounded. This proves the T assertion.

For clarity, polynomially weighted parity tails preserve each of these
bounds: beyond a fixed n the ratio of consecutive terms in
K^j/(j!)^p is bounded by 1/2, even after any fixed polynomial weight.
The tail is then bounded by a geometric sum; finitely many degrees are
absorbed into C,K. Products of degree sequences add their factorial
exponents. This accounts for every unbounded index in (20)--(21).

Rodrigues expansion gives nonnegative coefficients for S_l, and (16)
follows by comparing its coefficient with L_n. The bound
|S_l(1)|<=C_0^l also shows that a factorial-cubed degree sequence
produces a Taylor sequence in F_3: sum_{l>=n} C K^l/(l!)^3
has that same bound after enlarging K. Factorial degree sequences
produce entire functions of finite exponential type.

Coefficient conjugation gives
E_r(iw)=-(F_U''(w)+iF_V''(w)),
B_r(iw)=F_D(w)+iF_T(w),
E_r^*(iw)=-(F_U''(-w)-iF_V''(-w)), and
B_r^*(iw)=F_D(-w)-iF_T(-w).
Insert these in the source and take the even part to obtain (18);
the other phase products cancel in that part. This verifies (18)
from the literal source, not from a truncated product.

Finally F_3 is closed under reflection, fixed derivatives and multiplication.
For multiplication, use n!/[k!(n-k)!]=binom(n,k) and
sum_k binom(n,k)^3<=8^n; derivatives add only fixed shifts and polynomial
factors to coefficient bounds. In C_r-C_r^0 each product is either
F_V'' times F_{D-D^0} or F_{U-U^0}'' times F_T, with reflected versions.
Both factors of each product belong to F_3. This proves (19).

## scope and the deliberately retained terms

The actual radiation components V,T, including their forced finite head
and every higher radiative correction, have not been replaced by leading
asymptotic sequences. An F_3 first-field error multiplied by an F_1 factor
need not remain in F_3; that invalid shortcut is not used. The exact phase
decomposition (18) is what makes (19) valid.

The source normalization itself follows from the literal eps^2/2
boundary derivative: the imaginary m=1 source is
g_r=2 Im(u v_r+v u_r)/(A_r rho).
At a wall v=rho^2 E and u=rho^2 E^*, which gives the displayed G.
This preserves the coefficient-one incident forcing and both conjugate
products. It is only an auxiliary derivative equation, not a physical
endpoint construction.


# theorem 6: an equivalent reduction of the actual complete central sum

## statement

For l>=1 let Q_l=y_l(b)/y_l(a) and let the exact radial spectral operator
be Q(S_l')=Q_l S_l'. Define
\[
 \Psi=C_b-QC_a,\qquad \Psi^0=C_b^0-QC_a^0.
\]
Then
\[
                         \Psi-\Psi^0\in F_3.                    (23)
\]
This retains the full radial operator; it is not dilation.

In the source's Taylor notation
u_{r,n}=[w^n]F_U, v_{r,n}=[w^n]F_V,
d_{r,n}=[w^n]F_D, t_{r,n}=[w^n]F_T, define
\[
 J_r(m,q)=m(m-1)v_{r,m}d_{r,q}
           -(q+2)(q+1)u_{r,q+2}t_{r,m-2},\quad m\ge2,\ q\ge0.
\]
Let lambda_l=l(l+1) and
Delta_{n,j}=Q[lambda_{n+1},lambda_{n+3},...,lambda_{n+2j+1}]
be the divided difference at these discrete nodes. No interpolation is
used in this definition. The actual matched amplitude is exactly
\[
 M_n(m)=\frac{{\bf1}_{m\le n+2}}{A_b}J_b(m,n+2-m)
 -\frac1{A_a}\sum_{j\ge\max(0,\lceil(m-n-2)/2\rceil)}
   \frac{(n+2j)!}{n!}\Delta_{n,j}J_a(m,n+2j+2-m).                (24)
\]
For even n define
k_n^central=2 sum_{m=2}^{n+2}(-1)^m M_n(m) and let
Psi^central=sum_{n even} k_n^central w^n. Then
\[
                    \Psi^{central}-\Psi^0\in F_3.               (25)
\]
Consequently the exact objective
\[
 \limsup_{n\ {\rm even}\to\infty}
       |2n!\sum_{m=2}^{n+2}(-1)^m M_n(m)|^{1/n}>0               (26)
\]
is equivalent to positive exponential type of Psi^0, or equivalently
limsup_{n even}|n![w^n]Psi^0|^(1/n)>0. No positivity is asserted.

## proof, including low radial divisors and every radial index

First Q_l is defined for all l>=1. At a root of j_1,
sin a=a cos a and cos a<0. Thus y_1(a)>0,
y_2(a)=-cos a(3/a^3+2/a)>0, and
y_3(a)=-cos a(15/a^4+9/a^2-1)<0.
The bracket is less than -97/256 since a>4.
Then y_4=(7/a)y_3-y_2<0 and y_4/y_3>7/a>1.
If l>=4 and y_l/y_{l-1}>1 with both negative, then
y_{l+1}/y_l=(2l+1)/a-y_{l-1}/y_l>9/a-1>1.
This proves all remaining inner divisors nonzero. Large-degree
Corollary 3, and a finite increase of the constant, give
|Q_l|<=M alpha^(l+1) for every l>=1. Zeros of y_l(b) in the finite
head are allowed; no quotient divides by them.

The differentiated Legendre equation gives the exact triangular operator
\[
 {\cal L}=(1+w^2)\partial_w^2+4w\partial_w+2,\quad
 {\cal L}S_l'=\lambda_l S_l',\quad
 {\cal L}w^N=(N+1)(N+2)w^N+N(N-1)w^{N-2}.
\]
Finite polynomial interpolation on its distinct diagonal eigenvalues,
or partial fractions in its triangular resolvent, therefore proves
\[
 Q(w^N)=\sum_{j=0}^{\lfloor N/2\rfloor}
 \frac{N!}{(N-2j)!}\Delta_{N-2j,j}w^{N-2j}.                    (27)
\]
The distance between two nodes indexed by h,k is
2|h-k|(2n+2h+2k+3)>=(4n+10)|h-k|. Barycentric divided differences give
\[
 |\Delta_{n,j}|\le
 M\alpha^{n+2}\frac{(1+\alpha^2)^j}{(4n+10)^j j!}.              (28)
\]
It follows, for every finite-type entire f, that
\[
 [w^n]Qf=\sum_{j\ge0}\frac{(n+2j)!}{n!}
                         f_{n+2j}\Delta_{n,j}                 (29)
\]
converges absolutely. To identify it with the infinite spectral action,
approximate by Taylor polynomials. A primitive of these polynomials
has derivatives on [-1,1] uniformly bounded by C K^l; Rodrigues'
formula gives a common factorial bound for its Legendre coefficients.
Differentiating recovers the Legendre-derivative coefficients.
Multiplication by Q_l and the local exponential bound on S_l'
permit dominated convergence. Thus (29) is the actual operator.

If f belongs to F_3, (28)--(29) bound its nth image coefficient by
\[
 \frac{CM\alpha^{n+2}K^n}{(n!)^3}
 \sum_{j\ge0}\frac{[K^2(1+\alpha^2)/(4n+10)]^j}{j!}
                 \left(\frac{n!}{(n+2j)!}\right)^2.
\]
The sum is bounded uniformly in n. Therefore Q preserves F_3, and
Lemma 5 proves (23). Notice that (27) is not literal dilation; lower
monomials are in general present even for Q_l=alpha^(l+1).

Taylor multiplication in (18) gives, exactly,
[w^n]C_r=(2/A_r)sum_{m=2}^{n+2}(-1)^m J_r(m,n+2-m) for even n,
and zero for odd n. Substitution in (29) gives (24), with all j and all
internal angular shells included.

Here is also the infinite overflow estimate, so it has not been deleted.
For k=n+2j and q=k+2-m, factorial/cubic bounds from Lemmas 4--5 imply,
after absorbing fixed shifts and polynomial factors in H,
\[
 k!|J_a(m,q)|\le C H^k\binom{k+2}{m}/(m!)^2.                   (30)
\]
For example the first product uses v_m bounded by C K^m/(m!)^3 and
d_q by C K^q/q!; the second uses the two shifted analogues.
Their shift factors are polynomial in k+2 and can be absorbed in H.

For m>n+2 use (m!)^(-2)<=((n+3)!)^(-2), and sum the binomial factors
by 2^(k+2). Together with (28), the absolute overflow contribution to
n![w^n]Psi is at most
\[
 \frac{CM\alpha^{n+2}(2H)^n}{((n+3)!)^2}
 \sum_{j\ge0}\frac{[(2H)^2(1+\alpha^2)/(4n+10)]^j}{j!}.
\]
After division by n!, this is a bound C K^n/(n!)^3. The same estimate
without the restriction on m proves absolute convergence of the full
reindexing. Thus Psi-Psi^central is in F_3; combine with (23) for (25).

If e_n has a factorial-cubed bound, |n!e_n|^(1/n) tends to zero.
The triangle inequality in both directions implies that adding e_n
cannot change a positive limsup of |n!k_n|^(1/n). Finally this limsup
equals the exponential type of a finite-type entire function: Taylor
majorants prove one inequality, and Cauchy's estimate on radius n/T,
with log n!=n log n-n+O(log n), proves the reverse after allowing any
T larger than the type. This proves the equivalence claimed in (26).

## scope

Equation (25) is only a reduction of a positive exponential-type test.
Neither the overflow estimate nor (23) establishes the positive rapid
weighted estimate required by QTAIL. The complete actual M_n has not
been replaced by one matched summand, a top-shell source, or a finite
radial truncation. No sharp asymptotic sign estimate for M_n is a premise
of this theorem.

# proposition 7: exact signed contour test, a sufficient remainder, and its obstruction

## statement and exact contour

For each fixed even n, let P_n(z) be the Lagrange polynomial interpolating
the actual n+1 values M_n(m), m=2,...,n+2. If Gamma_n is any positively
oriented simple contour enclosing exactly these integer poles and no
other integer, then the actual central sum has the exact representation
\[
 2n!\sum_{m=2}^{n+2}(-1)^m M_n(m)
   =\frac{2n!}{2\pi i}\int_{\Gamma_n}
                           \pi\csc(\pi z)P_n(z)\,dz.            (31)
\]
More generally an interpolation holomorphic inside and on the contour
can replace P_n if it matches those actual integer values. Residues of
pi csc(pi z) are (-1)^m, proving (31) directly.

This identity does not supply a useful bound on P_n off the integers.
The radial interpolation (11), by itself, supplies no such interpolation
of the ACTUAL M_n: that amplitude also contains the actual V,T blocks,
all their internal angular transforms and all radial j.

## the cubic phase, distinguished from a justified saddle theorem

In the supplied matched-amplitude candidate the factorial scales give a
principal amplitude proportional, up to fixed powers and subleading
terms, to (b^2 n/4)^m/(m!)^3. The signed phase is not its unsigned
maximal-term phase. If a controlled interpolation of the actual
amplitude allows this principal phase to be used in (31), then in the
upper/lower half-plane
pi csc(pi z) is asymptotic to -2pi i exp(i pi z), respectively
2pi i exp(-i pi z). The corresponding formal stationary equations are
\[
 \log(b^2n/4)-3\Log z\ \pm i\pi=0.
\]
Their right-half-plane roots are
z=(b^2n/4)^(1/3) exp(+-i pi/3).
Both lie inside the radial cone proved here, unlike a positive-real
unsigned maximal term. The principal Log is legitimate at those points.

This is a conditional identification of the principal phase from an
exact residue kernel, not an actual contour deformation or a proof that
the full amplitude has that saddle expansion. Neither the matched
amplitude's sign nor this phase calculation is used to prove (26).
The rest of the contour, low indices, and any interpolation singularities
would have to be controlled before such a calculation was decisive.

## an explicit sufficient quantitative remainder

Suppose that on an unbounded sequence of even n an approximation
M_n^app to the ACTUAL complete central amplitudes satisfies, for some
tau,c,C>0,
\[
 |2n!\sum_{m=2}^{n+2}(-1)^m M_n^{app}(m)|
            \ge \tau^n e^{-C n^{1/3}},\qquad
 2n!\sum_{m=2}^{n+2}|M_n(m)-M_n^{app}(m)|
            \le \tau^n e^{-c n^{1/3}\log n}.                    (32)
\]
Then (26) holds with limsup at least tau. For large n the second
quantity is at most half the first; apply the triangle inequality and
take nth roots. This proves the transfer theorem.

The radial theorem's exp(-x log x+O(x)) remainder has enough decay on
the proposed x comparable to n^(1/3) range to be relevant to (32).
It has NOT been carried through the forced radiation solution, both
mixed products and all angular/radial indices to give the second line
of (32). Nor has the first line been proved for any actual approximation.
Thus (32) is a precise sufficient target, not an additional premise
assumed true for the physical problem.

## first counterattack: integer interpolation is still not unique

On Re z>0 let
h(z)=sin(pi z)exp(-z^(4/3)), with the principal power.
It vanishes at all positive integers and is not identically zero.
Because arctan(2)<3pi/8,
Re(z^(4/3))>=c|z|^(4/3)>0 on |arg z|<=arctan(2).
Thus
\[
 |h(z)|\le \exp(\pi|\Im z|-c|z|^{4/3})
             =o(\exp(-C_0|z|\log|z|))
\]
for every fixed C_0>0, uniformly in that cone.
Adding h preserves integer data and arbitrarily strong fixed-constant
superfactorial remainder estimates there. Those conditions alone cannot
select a unique analytic interpolation. This does not solve the forced
recurrence and is not a counterexample to recurrence-plus-growth
uniqueness. It isolates the missing extra argument correctly.

In (31), adding sin(pi z) times a holomorphic function changes the
integrand by a holomorphic function, so its CLOSED integral is unchanged.
However, after splitting/deforming a contour, unjustified neglect of
its boundary pieces can destroy that cancellation. Hence interpolation
ambiguity is a contour-bound issue, not an objection to the exact finite
residue identity.

## second counterattack: head-dependent homogeneous recurrence data

The actual large-degree recurrence (9) is a second-order difference
equation. Analytic radial coefficients and small p,t do not identify its
head-dependent solution at noninteger arguments. A homogeneous
solution, when available on a shift-invariant domain, can be multiplied
by any holomorphic period-two function and remains homogeneous.
The integer conditions x_0=x_1=0 constrain the real parity chains;
they do not prescribe values on every noninteger chain.

A useful warning from the recurrence itself is that propagation from
a finite head is much smaller than factorial-cubed along integer
degrees: a minimal homogeneous forward ratio is naturally of size p_l,
whose logarithm is -2l log l+O(l). Products over a parity chain suggest
a scale -l^2 log l/2+O(l^2). This last complex-growth discussion is
a HEURISTIC, not a proved asymptotic of the actual homogeneous solution.
It explains why a tiny integer correction cannot be assigned a complex
saddle bound by size on the integers. No vanishing of that correction
has been proved or assumed.

## first open arrow and direct screening outcome

There is exactly one active first open arrow for continuation:

> The actual forced, head-dependent integer radiation blocks V,T
> -> a recurrence-justified analytic interpolation, or equivalent
> growing-order remainder mechanism, controlling their COMPLETE
> reduced mismatch Psi^0 on an admissible signed contour strongly
> enough to prove the positive-type test (26).

The radial denominator obstruction and a radial growing-truncation
estimate have been resolved in the stated high cone. The explicit
large comparison block has an actual-value continuation. The full-source
equivalence (25) is proved. What is still missing is precisely the
radiation-block-to-complete-signed-transform implication above, including
its interactions, finite head, angular shells and radial tails.
No claim that it is false follows from the missing evidence.

Three mechanisms were screened by this single lead:

1. Direct complex-order recurrence and signed contour: radial factors and
   comparison continuation advanced; the actual radiation interpolation
   and contour bounds remain open after the ambiguity counterattack.
2. Growing-truncation control in the original sum: (3) supplies a genuinely
   growing radial remainder, and (32) gives a sufficient full norm;
   transfer to the actual mixed norm and its lower bound remain open.
3. Borel singularity: by (25), the actual central function and Psi^0 differ
   by exponential type zero. A nonremovable nonzero Borel singularity
   of Psi^0 would suffice, but no such continuation/singularity was proved.

These are screening results, not alternative successes. No helper or
verifier was called to fill the gaps.

## reproduction and limitations

Run the commands in RESUME.md with the permitted installed Python and -B.
Fresh exact outputs are the M02 finite inverse certificate and
radial_interval_tests.json. The latter contains five finite complex-order
rectangle instantiations and two positive actual-radius residues, plus
exact rational checks for the uniform constants. Its enclosures explicitly
use Theorem 2 as an analytic premise; finite samples do not prove that theorem.

The planned mpmath diagnostic failed before any tests because mpmath is not
installed in the permitted interpreter. Its source, failure JSON, stdout
and stderr are preserved unchanged. No package or runtime was installed.
The successful replacement uses the existing standard-library integer
interval implementation and separate fresh source; it is not represented
as a successful run of the failed program.

All proof premises used here have their derivation above or their exact
source statement and normalization specified. No live review, outside-lane
history, hidden model run, verifier JSON, formal proof, or physical
same-plane-wave obstacle pair is asserted.


# final target: original fixed-incidence obstacle alternatives

## statement

# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## Independent research protocol

Use only this mathematical problem, the separately provided lane objective, public primary literature, and fresh work generated in this lane. Do not seek private project history or another lane's output. You may cite standard mathematical theorems with exact statements, hypotheses and justified instantiation; you need not reconstruct elementary foundations. Retrieval failure is missing evidence, not proof that the referenced theorem is false.

Identify up to three genuinely different mechanisms, not merely new names for equivalent formulations. Select one and make a substantive proof or counterexample attempt. For its critical implication H => C, independently try to satisfy H while violating C. Maintain a clear distinction between a proved intermediate lemma, a conjectural bridge, a heuristic and a numerical observation.

A success must provide an end-to-end dependency chain and all original admissibility checks. Otherwise record the strongest exact result actually justified and one explicit first unresolved implication. Specify which terminal assumptions that result still does not address. Do not replace an unresolved bridge by an extra assumption and label the terminal problem solved.

Run a fresh proof verifier on the normalized statement and actual proof. Its output is author-side evidence, not final certification. Freeze the pre-reveal candidate, public-source list, real verifier output, and execution provenance. Never fabricate a verifier run, theorem source, interval certificate, model identity, or completed formalization.

## proof status and scope limitations

No proof of alternative A and no construction for alternative B has been obtained.
The original statement and its quantifiers above are unchanged. The task-specific
single-lead instruction overrides the quoted protocol's internal verifier step
for this run; no verifier was called and no verification result is asserted.

The scoped results in this blueprint concern the actual selected auxiliary
quadratic source. Even a future proof of its positive central exponential type
would only exclude that selected affine auxiliary route. It would not prove
uniqueness for every original admissible obstacle or exhibit a physical pair
with the same coefficient-one plane wave and exactly equal far fields.

The one first open arrow is the radiation-block-to-complete-signed-transform
implication stated in Proposition 7. Terminal verdict: CHECKPOINT.
