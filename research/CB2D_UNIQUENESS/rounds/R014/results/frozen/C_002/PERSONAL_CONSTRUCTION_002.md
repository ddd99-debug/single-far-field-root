# R014 C — second construction, full real controls

Status: completed stage-002 author derivation; global verdict CHECKPOINT,
grade D. The local propositions below have author proofs, not independent
terminal acceptance.
MODE=TERMINAL_DUAL_TRACK. RH_MODE=RETHLAS_ONLY. Original incident field:
\(p(x)=\exp(ikd\cdot x)\), coefficient one, the originally fixed \(k,d\).
This file is new. No 001 file is changed. This finite stage does not close R014.

## 1. Erratum to frozen 001, equation (6.12)

For that equation only, write
\[
 V_a=e^{ix}-\frac{H_0(r_+)+H_0(r_-)}{2H_0(a)},\qquad
 r_\pm=(x^2+(y\mp a)^2)^{1/2}.
\]
Away from the two sources,
\(\partial_a r_+=(a-y)/r_+\) and
\(\partial_a r_-=(a+y)/r_-\). Consequently the exact derivative is
\[
 \boxed{\displaystyle
 \partial_aV_a=
 -\frac{H'_0(r_+)(a-y)/r_+
       +H'_0(r_-)(a+y)/r_-}{2H_0(a)}
 +\frac{[H_0(r_+)+H_0(r_-)]H'_0(a)}{2H_0(a)^2}.}
 \tag{E1}
\]
There must be a **plus** between the two derivatives in the first numerator.
The frozen display omitted that symbol. This is a correction to a source
parameter derivative, not a new physical boundary control. The fourth-order
midpoint failure in 001 used the field itself and its spatial derivatives,
not the erroneous typography in (6.12). It is not withdrawn or promoted.

## 2. Actual separated trial and its complete control equation

Rotate and scale coordinates, \(y=kO^Tx\), with \(Oe_1=d\). This is just a
coordinate change: the incident field is exactly \(e^{iy_1}\). All radii
below are dimensionless; physical radii are divided by the original \(k\).
Use the actual inner disk of radius \(a>0\), and the separated trial outer
disk of radius \(2a\). Both centers are zero. There is no change of illumination.

Put \(H_n=J_n+iY_n\), and let \(U_a\) be the actual total disk field,
\[
 U_a(r,\theta)=\sum_{n\in\mathbb Z}i^n
 \left[J_n(r)-\frac{J_n(a)}{H_n(a)}H_n(r)\right]e^{in\theta}.
 \tag{2.1}
\]
This includes every positive and negative mode. The outgoing factors are
never replaced by Laplace factors in the exact equation.

Use the scaled radial coordinate \(s=r/a\). Set
\[
 C_a=-\frac{2i}{\pi H_0(a)},\quad
 Q=\frac{\partial_sU_a(a s,\theta)|_{s=1}}{C_a},\quad
 T=\frac{U_a(2a,\theta)}{C_a},\quad
 B=\frac{\partial_sU_a(a s,\theta)|_{s=2}}{C_a}.
 \tag{2.2}
\]
The derivative notation in (2.2) means differentiation of the composite
function \(s\mapsto U_a(as,\theta)\). Thus the actual physical normal
derivatives are \(C_a Q/a\) and \(C_a B/a\).

Let real normal speeds be \(h=aH\), \(g=aG\); \(H,G\) are whole real functions,
not two constants. The outgoing Eulerian response to \(h\) has inner trace
\(-C_a H Q\). Its trace at \(2a\) is
\[
 -C_a E(HQ),\qquad
 (Ef)_n=e_n f_n,\quad e_n=\frac{H_n(2a)}{H_n(a)}.
 \tag{2.3}
\]
Accordingly the exact moving-trace Newton equation is
\[
 \boxed{T-E(HQ)+GB=0,\qquad H,G\ {\rm real}.}                 \tag{2.4}
\]
It is the original equation (001, 2.7), with actual original-plane data and
all coupled modes. Its unprojected form is retained throughout.

This derivative follows by differentiating the complete inner Dirichlet
condition and using exterior outgoing uniqueness. For smooth shape charts
the local quadratic remainder is the one derived in 001, section 9:
the trace map is twice differentiable from sufficiently high real
\(C^m\) graph norms into lower Sobolev trace norms. We do not infer that
its derivative is onto. In fact the calculation below tests precisely that
question. The necessary equation (2.4) also makes sense for real \(L^2\)
speeds, since \(Q,B\) are smooth and \(E\) smooths over a positive radial gap.
The \(L^2\) statement is an extension of the necessary linear equation;
it does not assert differentiability of obstacle geometry in an \(L^2\)
shape chart.

### 2.1 Exact radial factors

For each \(n\), let \(f_{n,a}(s)\) be the real solution
\[
 f''+s^{-1}f'+(a^2-n^2s^{-2})f=0,\qquad f(1)=0,\quad f'(1)=1.
 \tag{2.5}
\]
This is an initial-value problem, not an annular Dirichlet inverse.
Define \(A_n=f_{n,a}(2)\), \(D_n=f'_{n,a}(2)\). Exact Wronskian evaluation gives
\[
 Q_n=i^n\frac{H_0(a)}{H_n(a)},\qquad T_n=Q_nA_n,\qquad B_n=Q_nD_n.
 \tag{2.6}
\]
In particular \(Q_0=1\), \(T_0=A_0\) and \(B_0=D_0\) are real.
Also \(Q_{-n}=Q_n\), \(A_{-n}=A_n\), \(D_{-n}=D_n\).
No coefficient is removed when \(A_n=0\). Thus every annular resonance is
retained by this representation.

### 2.2 Eliminate the complex transfer, not either real control

For the small fixed radius used below, \(B\) is nonzero on the whole real
circle and on a larger complex strip. The exact elimination is
\[
 \Im\!\left(\frac{E(HQ)}{B}\right)=
 \Im\!\left(\frac{T}{B}\right),\qquad
 G=\Re\!\left(\frac{E(HQ)-T}{B}\right).
 \tag{2.7}
\]
These statements together are equivalent to (2.4); neither phase is lost.
At a zero of \(B\) in any other trial, (2.7) cannot be used: one must keep
\(T-E(HQ)=0\) as a complex equation there and require real smooth divisibility
of \(E(HQ)-T\) by \(B\). No assertion below covers such a trial.

Let \(P\) have multiplier \(2^{-|n|}\), and define
\[
 K_a H=P^{-1}\Im\!\left(\frac{E(HQ)}B\right),\qquad
 F_a=P^{-1}\Im\!\left(\frac TB\right).
 \tag{2.8}
\]
Although \(P^{-1}\) alone is unbounded, the operators in (2.8) are bounded
on the real Fourier space \(\ell^2(\mathbb Z)\) with
\(H_{-n}=\overline{H_n}\). This statement requires the strip estimate below;
it is not a license to apply an inverse smoothing map to arbitrary data.

If \(v\) has absolutely summable Fourier coefficients with weight
\(2^{|j|}\), the conjugated multiplication operator satisfies
\[
 \|P^{-1}M_vP\|_{\ell^2\to\ell^2}
 \leq \sum_j 2^{|j|}|v_j|.
 \tag{2.9}
\]
Indeed its matrix entry is
\(2^{|n|-|m|}v_{n-m}\), bounded by
\(2^{|n-m|}|v_{n-m}|\); convolution and the triangle inequality prove (2.9).
Writing \(E=P M_{e_n2^{|n|}}\) verifies the domain assertion in (2.8).
This also verifies the projection formula in an actual space, without
discarding negative modes or presuming a right inverse.

## 3. The limiting whole-function compatibility

Write \(a=e^{-N}\),
\[
 M=-\log(a/2)-\gamma,\quad \epsilon=aM,\quad
 c=\Im\frac{H_0(2a)}{H_0(a)},\quad \tau=c/\epsilon.
 \tag{3.1}
\]
For sufficiently large \(N\), \(M>0,c>0,\tau>1\).
The leading angular term is
\[
 Q=1+2(-\pi a/2+i\epsilon)\cos\theta+\text{controlled tail}.
 \tag{3.2}
\]
The outgoing monopole has the additional phase \(c\), of order \(N^{-2}\).
It is much larger than \(\epsilon\), and must not be dropped in taking this
limit. Introduce the invertible real change of unknown
\[
 H=S_a Z,\qquad S_a=I-P_0+\tau^{-1}P_0,
 \tag{3.3}
\]
where \(P_0\) is the mean projection. It restricts no possible finite \(L^2\)
solution: it merely rescales its real mean.

The normalized exact operator and right side are
\[
 {\cal L}_a=\frac{D_0}{\epsilon}K_aS_a,\qquad
 f_a=\frac{D_0}{\epsilon}F_a.                              \tag{3.4}
\]
Their all-mode limits are
\[
 {\cal L}_*=P_0+L_*(I-P_0),\qquad
 L_*=2M_{\cos\theta}-\frac52P^{-1}M_{\cos\theta}P,
 \tag{3.5}
\]
\[
 f_*=-2\kappa\cos\theta,\qquad
 \kappa=\frac52\log2-\frac32> \frac16.
 \tag{3.6}
\]
The strict bound follows from \(\log2>2/3\), for instance by integrating
the positive series for \(2\,\operatorname{arctanh}(1/3)\).
Here \(f_*\) is the limit of the **actual** plane-wave residual, not a
freely chosen target.

The paired Fourier equations can be solved exactly at this limit.
Put \(A=3/2,\ B_*=3/8,\ \rho=B_*/A=1/4\). If \(z_0=0\),
\[
 (L_*z)_0=2B_*\Re z_1,\qquad
 (L_*z)_n=-A z_{n-1}+B_*z_{n+1}\quad(n\geq1).
 \tag{3.7}
\]
The negative equations are the complex conjugates, so real sine as well as
cosine controls are included. The mean \(Z_0\) contributes separately in
\({\cal L}_*\).

Define a bounded real-linear reconstruction \(S\) by
\[
 (Sf)_n=-\frac1A\sum_{j\geq0}\rho^j f_{n+1+2j}\quad(n\geq1),
 \qquad (Sf)_0=f_0-2B_*\Re(Sf)_1,
 \tag{3.8}
\]
and impose conjugacy on negative indices. Then
\[
 S{\cal L}_*=I,\qquad \|S\|\leq3.
 \tag{3.9}
\]
The geometric series converges in \(\ell^2\); its positive-index norm is
at most \(1/[A(1-\rho)]=8/9\). This proves (3.9), including the displayed
loose norm bound, without a finite truncation.

There remains the complex (two real) compatibility functional
\[
 \Pi f=\sum_{j\geq0}4^{-j}f_{2j+1},\qquad \|\Pi\|<2.
 \tag{3.10}
\]
Telescoping (3.7) proves
\(\Pi{\cal L}_*=0\). More precisely
\[
 f-{\cal L}_*Sf=C(\Pi f),                                  \tag{3.11}
\]
where \(C(v)\) has coefficients \(v\) at \(1\), \(\bar v\) at \(-1\), and
zero elsewhere. This identifies the entire cokernel, not only two sampled
point conditions.

For the original residual,
\[
 Sf_*=0,\qquad \Pi f_*=-\kappa\ne0.                         \tag{3.12}
\]
Thus the limiting real system fails on its actual right side. This is not
yet a finite-radius conclusion until the operator and residual errors are
bounded uniformly over every Fourier mode. The following sections supply
and audit that remaining step.

## 4. Uniform tails and an explicit finite radius

The constants here are deliberately loose. Their purpose is to certify one
fixed positive radius analytically, not to locate the largest failure region.
Let
\[
 \|v\|_{\mathcal W}=\sum_{n\in\mathbb Z}2^{|n|}|v_n| .
 \tag{4.1}
\]
This is a Banach algebra. Its elements extend to
\(|\Im\theta|\leq\log2\), and its norm controls both boundary values there.
All estimates below hold for \(N\geq100\), with \(a=e^{-N}\) and
\(N-1<M<N+1\).

### 4.1 Explicit elementary estimates

The defining integer-order series used here are
\[
 J_n(x)=\frac{(x/2)^n}{n!}
 \sum_{j\geq0}\frac{n!(-x^2/4)^j}{j!(n+j)!},
 \tag{4.2}
\]
\[
\begin{split}
 Y_n(x)={}&-\frac{(x/2)^{-n}}{\pi}
       \sum_{j=0}^{n-1}\frac{(n-j-1)!}{j!}(x^2/4)^j
       +\frac2\pi\log(x/2)J_n(x)\\
 &-\frac{(x/2)^n}{\pi}
       \sum_{j\geq0}\frac{[\psi(j+1)+\psi(n+j+1)](-x^2/4)^j}
                            {j!(n+j)!}.
\end{split}                                                    \tag{4.3}
\]
The finite sum is empty at \(n=0\), and
\(\psi(j+1)=\sum_{\ell=1}^j1/\ell-\gamma\).
These are [DLMF 10.2.2](https://dlmf.nist.gov/10.2.E2) and
[DLMF 10.8.1–2](https://dlmf.nist.gov/10.8).
The Wronskian used in (2.6) is
\(J_nY'_n-J'_nY_n=2/(\pi x)\);
see [DLMF 10.5.2](https://dlmf.nist.gov/10.5.E2).
Only these explicit formulas, not a uniform inverse theorem, are imported.

For \(x=a,2a\), write
\[
 H_n(x)=-i\frac{(n-1)!}{\pi}(2/x)^n[1+\delta_n(x)]
 \quad(n\geq1).
 \tag{4.4}
\]
Termwise absolute summation in (4.2)–(4.3) gives
\[
 |\delta_n(x)|\leq 10x^2(N+1),\qquad
 |\Im\delta_n(x)|\leq2x^2.                                  \tag{4.5}
\]
Here is a uniform way of checking the constants, including arbitrarily
large \(n\). The finite sum divided by its first term has excess at most
\(\exp(x^2/4)-1\): for every \(j\leq n-1\),
\((n-j-1)!/(n-1)!\leq1\). The absolute \(J_n\) series is at most
\((x/2)^n e^{x^2/4}/n!\). In the final series use
\(|\psi(j+1)+\psi(n+j+1)|\leq n+2j+2\).
For \(n=1\), after division by the leading negative-power term these regular
terms are bounded by \(3x^2(N+1)\). For \(n\geq2\) the additional factor
\((x/2)^{2n}/[n!(n-1)!]\) makes the same bound smaller; the factor \(n\)
is absorbed by \(n!\). The imaginary part in (4.5) is just the positive
multiple of \(J_n\) in (4.4), and does not contain the logarithm.
Since \(x\leq2e^{-100}\), replacing the resulting factors \(e^{x^2/4}\)
and denominators \(1-10x^2(N+1)\) by 2 proves the displayed loose bounds.

The order-zero series similarly yields
\[
 H_0(a)=1-\frac{2i}{\pi}M+\zeta,\qquad
 |\zeta|\leq4a^2M,\qquad M/2<|H_0(a)|<M.
 \tag{4.6}
\]
Combining (4.4)–(4.6) gives
\[
 \left|Q_1+\frac{\pi a}{2}-i\epsilon\right|
       \leq1000a^3M^2,\qquad
 |Q_n|\leq\frac{8M(a/2)^n}{(n-1)!}\quad(n\geq2).
 \tag{4.7}
\]
The deliberately large first constant also follows by using the same
bound for \(n=1\) in (4.4) and expanding its reciprocal.

Let \(m_n=2^{|n|}e_n\), \(R=\operatorname{diag}(\Re m_n)\),
\(C=\operatorname{diag}(\Im m_n)\). They preserve real functions.
Writing \(c=\Im e_0\),
\[
\begin{gathered}
 |\Re e_0-1|\leq4/(N-1),\qquad
 \frac1{10N^2}\leq c\leq\frac{10}{(N-1)^2},\\
 \|R-I\|\leq\frac5{N-1},\qquad
 \|C-cP_0\|\leq100a^2 .
\end{gathered}                                               \tag{4.8}
\]
For \(n\ne0\), these follow from
\(m_n=[1+\delta_n(2a)]/[1+\delta_n(a)]\):
its real error is at most \(100a^2(N+1)\), and its imaginary part is at
most \(100a^2\). For \(n=0\), subtract (4.6) at \(a\) and \(2a\):
\[
 e_0=1+\frac{(2i/\pi)\log2}{1-2iM/\pi}+O(100a^2).
 \tag{4.9}
\]
The meaning of the last notation is an absolute error at most \(100a^2\),
by the series remainder in (4.6). Using \(3<\pi<4\),
\(2/3<\log2<1\), and \(N-1<M<N+1\) proves the first line of (4.8);
the exponentially small \(100a^2\) can be absorbed in the stated bounds.
In particular
\[
 0<\tau^{-1}\leq20a(N+1)^3<1.                              \tag{4.10}
\]

For clarity, the radial estimates used for \(T,B\) are also uniform.
For \(n\geq1\), variation of constants in (2.5) reads
\[
 f_{n,a}(s)=\frac{s^n-s^{-n}}{2n}
   -a^2\int_1^s\frac{t}{2n}
       [(s/t)^n-(t/s)^n]f_{n,a}(t)\,dt.                    \tag{4.11}
\]
For \(n=0\) replace the first term by \(\log s\) and the kernel by
\(t\log(s/t)\). On \(1\leq s\leq2\), (4.11) and its first derivative imply
\[
 |A_n|\leq2^n/n,\quad |D_n|\leq2^n\quad(n\geq1),            \tag{4.12}
\]
\[
 |A_0-\log2|,\ |D_0-\tfrac12|,\
 |A_1-\tfrac34|,\ |D_1-\tfrac58|\leq10a^2.                 \tag{4.13}
\]
For (4.12), divide \(f(s)\) by \(s^n\), bound the kernel integral by
\(3/(4n)\) times its supremum, and absorb \(3a^2/(4n)<1/2\).
The differentiated kernel, divided by \(s^{n-1}\), is bounded by \(t\);
its integral is at most \(3/2\). For \(n=0,1\) the same integrals are
bounded by 2, giving (4.13). No annular resolvent appears.

Separate pointwise real and imaginary parts by subscripts \(R,I\).
Equations (4.7), (4.12), and the factorial sums give the following convenient
ledger in the single norm (4.1):
\[
\begin{array}{ll}
 \|Q_R-1\|_{\mathcal W}\leq10a,&
 \|Q_I-2\epsilon\cos\theta\|_{\mathcal W}\leq100a^2M^2,\\
 \|B_R-D_0\|_{\mathcal W}\leq100a,&
 \|B_I-2\epsilon D_1\cos\theta\|_{\mathcal W}\leq100a^2M^2,\\
 \|T_R-A_0\|_{\mathcal W}\leq100a,&
 \|T_I-2\epsilon A_1\cos\theta\|_{\mathcal W}\leq100a^2M^2.
\end{array}                                                  \tag{4.14}
\]
For example the \(n\geq2\) contribution to the \(Q\) norm is at most
\(32Ma^2\); that to each of \(T,B\) is at most \(128Ma^2\), using
\(\sum_{n\geq2}(2a)^n/(n-1)!\leq 8a^2\).
The \(n=1\) remainder from (4.7) is at most \(4000a^3M^2\) times
\(\max(1,|A_1|,|D_1|)\leq1\). These bounds are smaller than the right
sides in (4.14) for \(N\geq100\). The leading real \(n=1\) coefficients
are bounded by \(2a\), which proves the first column.

Since \(D_0>0.49\) and
\(\|B-D_0\|_{\mathcal W}<7\epsilon\), the algebra geometric series for
\(1/B=X+iY\) converges. Thus \(B\) has no zero anywhere in the closed
strip \(|\Im\theta|\leq\log2\), not merely at sampled real points.
The same series gives
\[
 \|X-D_0^{-1}\|_{\mathcal W}\leq2000a,\quad
 \left\|Y+\frac{2\epsilon D_1}{D_0^2}\cos\theta\right\|_{\mathcal W}
       \leq10000a^2M^2,\quad \|Y\|_{\mathcal W}\leq100\epsilon.
 \tag{4.15}
\]
To check the first estimate without losing a factor \(M\), keep the first
real term of the inverse series, \(-D_0^{-2}(B_R-D_0)\); the rest is bounded
by \(500\epsilon^2\). Use \(\epsilon^2<a\).
The imaginary first term is \(-D_0^{-2}B_I\); its tail and (4.14) prove the
second estimate. These arguments are in the algebra norm, so they control
every mode and the entire strip.

### 4.2 Operator error, including the large mean phase

Write \({\cal C}_v=P^{-1}M_vP\), so that
\(\|{\cal C}_v\|\leq\|v\|_{\mathcal W}\). Exact real/imaginary multiplication,
with no asymptotic substitution, gives
\[
 K_a=
 {\cal C}_X(RM_{Q_I}+CM_{Q_R})
 +{\cal C}_Y(RM_{Q_R}-CM_{Q_I}).                            \tag{4.16}
\]
All four terms act on the full real space. The large \(cP_0/\epsilon\)
term is handled using (3.3), rather than put into a small error:
\[
 \tau P_0S_a=P_0,\qquad
 \tau\|Q_R-1\|_{\mathcal W}
       \leq \frac{100}{(N-1)^3}.                           \tag{4.17}
\]
Here (4.8) and \(M>N-1\) were used.

For reproducibility, the following bounds on the four normalized terms
in (4.16) suffice. They follow by inserting (4.8), (4.14), (4.15), using
\(\|S_a\|\leq1\), and using (4.17) specifically for the second term.
Let \(m=N+1\); replacing \(M\) by \(m\) only enlarges a positive bound.

| Term, after multiplication by \(D_0/\epsilon\) and \(S_a\) | Leading term | Bound on the operator error |
|---|---|---|
| \({\cal C}_X R M_{Q_I}\) | \(2M_{\cos}S_a\) | \(30/(N-1)+10^4am\) |
| \({\cal C}_X C M_{Q_R}\) | \(P_0\) | \(200/(N-1)^3+10^4am\) |
| \({\cal C}_Y R M_{Q_R}\) | \(-\tfrac52{\cal C}_{\cos}S_a\) | \(40/(N-1)+10^5am^2\) |
| \(-{\cal C}_Y C M_{Q_I}\) | \(0\) | \(10^5am^2\) |

For the second row, split \(C=cP_0+(C-cP_0)\) first. In the part containing
\(X-D_0^{-1}\), use
\(\|P_0M_{Q_R}S_a\|\leq\tau^{-1}+10a\); estimating this part by
\(\tau\|X-D_0^{-1}\|\) alone would incorrectly create a large error.
For the third row,
\(|2D_1/D_0-5/2|\leq100a^2\).
Finally \(\|L_*\|\leq7\), so replacing \(L_*S_a\) by \(L_*(I-P_0)\)
costs at most \(140am^3\).

The same expansion \( \Im(T/B)=XT_I+YT_R \), followed by (4.14)–(4.15),
gives
\[
 \|f_a-f_*\|\leq10^6am^2.
 \tag{4.18}
\]
Its leading term is precisely
\(2(A_1-D_1A_0/D_0)P^{-1}\cos\theta\); (4.13) gives (3.6).
Use \(\|P^{-1}v\|_{\ell^2}\leq\|v\|_{\mathcal W}\) for the remainder,
so this estimate is not pointwise sampling.

In particular both the operator error and the actual residual error obey
\[
 \|{\cal L}_a-{\cal L}_*\|,\quad \|f_a-f_*\|
 \leq \eta_N:=
 \frac{1000}{N-1}+10^8e^{-N}(N+1)^4.                       \tag{4.19}
\]
This generous common bound follows directly from the table and (4.18).
Choose, once and for all,
\[
 \boxed{N=10^6,\qquad a=e^{-10^6},\qquad b=2e^{-10^6}.}     \tag{4.20}
\]
Then \(\eta_N<1/100\). No floating point evaluation at this radius is used.
For example \(e^N\geq N^{10}/10!\) bounds the second term in (4.19)
by less than \(10^{-20}\), and the first is less than \(1/500\).

## 5. A strict whole-system failure on the actual right side

**Author proposition.** At the fixed disks (4.20), with the original fixed
unit plane wave, equation (2.4) has no pair of real \(L^2(S^1)\) controls
\(H,G\). In particular it has no smooth or real analytic pair.

**Hypotheses and dependencies.** Precisely the two disks (4.20), the original
outgoing Helmholtz problem, and the complete trace Newton equation (2.4).
The proof uses (2.1)–(4.19), the explicit Bessel identities stated above,
and elementary Fourier norm inequalities. It uses no P phase-lift theorem,
3D construction theorem, annular Dirichlet inverse, finiteness theorem, or
assumed far-field Newton equivalence.

**Proof.** Suppose such \(H,G\) exist. Nonvanishing of \(B\) and (2.7) imply
\({\cal L}_a Z=f_a\), with the finite \(L^2\) vector \(Z=S_a^{-1}H\).
Let \(E_a={\cal L}_a-{\cal L}_*\) and \(d_a=f_a-f_*\).
Apply \(S\) from (3.8). Because \(Sf_*=0\),
\[
 (I+SE_a)Z=Sd_a,\qquad
 \|Z\|\leq\frac{3\eta_N}{1-3\eta_N}<\frac3{97}.            \tag{5.1}
\]
This is a valid Neumann estimate since \(3\eta_N<3/100\).
Apply the exact limiting cokernel functional \(\Pi\), retaining the finite
operator error:
\[
 \Pi f_a=\Pi E_aZ.
 \tag{5.2}
\]
The left side has modulus at least
\[
 |\Pi f_*|-\|\Pi\|\|d_a\|>
 \frac16-\frac2{100}=\frac{11}{75}.
 \tag{5.3}
\]
The right side has modulus less than
\[
 2\cdot\frac1{100}\cdot\frac3{97}=\frac3{4850}.
 \tag{5.4}
\]
These strict bounds contradict (5.2). This proves the proposition. \(\square\)

This proves a whole-system obstruction at a concrete separated trial.
It allows arbitrary sizes of real controls and couples every positive and
negative Fourier mode. The Fourier functional (3.10) contains infinitely
many coefficients; all omitted Bessel and angular terms were bounded before
the contradiction. It is therefore stronger than the already failed
two-constant-radius ansatz and different from an arbitrary-target
compactness argument.

### 5.1 Exact scope, geometry, and the off-root correction

The disks in (4.20) are fixed, distinct, and have positive physical gap
\(e^{-10^6}/k\). No sequence of alleged solutions approaches identical
materials: the assertion is nonexistence of a Newton correction at this
one trial. There is one legitimate original inner material; the outer disk
is only a trial wall, and its nonzero trace is the exact \(T\) above.
Consequently this proposition is not an original counterpair or a uniqueness
theorem. It does not obstruct all separated disks, all noncircular trials,
other continuation schemes, or finite nonlinear steps.

All mathematical singularities of (2.1) and its Eulerian multipole response
lie in the closed inner disk (the original series represents an exterior
solution). We assert no new final material, so no singularity has been
silently left in a proposed fluid region. The calculation uses the complete
outgoing transfer and thus already matches the exterior Cauchy data.
The IVP factors retain all annular modes; no resonant eigenfunction was
projected away.

To compare with the actual far-field difference, return to the unnormalized
traces and write \(\Lambda\) for the outgoing exterior DtN map on the outer
circle and \(\mathcal B\) for its full far-field map. The exact relation is
\[
 q_+=b-\Lambda T,\qquad r=\mathcal BT.
 \tag{5.5}
\]
If a moving-trace Newton solution existed, its actual far-field variations
would satisfy
\[
 a_- -a_+=-r-\mathcal B(g\Lambda T).                       \tag{5.6}
\]
That term is retained. The proposition concerns (2.4); it does not replace
its \(b\) by \(q_+\), and does not assert failure of the distinct exact
far-field Newton equation. Without a bound \(g=O(T)\) in compatible spaces,
(5.6)'s extra term has not been paid as a quadratic error.

The finite nonlinear remainder from 001 cannot repair an *exact linear*
equation. Conversely the failure of this linear equation does not make a
nonlinear second wall impossible. A Newton scheme at this trial is blocked;
an entirely different seed remains a separate question.

### 5.2 The scalar optical condition is solvable at this very trial

This obstruction is not just the fixed-outer optical obstruction in R's
draft. Let \(\Lambda_s\) have Fourier multipliers
\(\lambda_n=aH'_n(2a)/H_n(2a)\), and define the normalized real coefficient
\[
 \ell(\theta)=\Im[B(\theta)\overline{\Lambda_s^*T(\theta)}].
 \tag{5.7}
\]
The contribution from the two mean coefficients is strictly positive:
\[
 \ell_0^{\rm radial}
   =D_0A_0\Im\lambda_0
   =\frac{D_0A_0}{\pi|H_0(2a)|^2}
   >\frac1{20(N+1)^2}.                                    \tag{5.8}
\]
Differentiating (4.2)–(4.3), or using their resulting recurrence
\(H_n'=H_{n-1}-nH_n/x\), gives
\(|\lambda_n|\leq|n|+1\) at this radius.
The factorial tail bounds already used in (4.14), with this extra factor,
therefore give
\[
 \|\Lambda_s^*(T-A_0)\|_\infty\leq100\epsilon,\qquad
 \|\ell-\ell_0^{\rm radial}\|_\infty\leq1000\epsilon.
 \tag{5.9}
\]
For the fixed \(N=10^6\) this implies
\(\ell>1/[40(N+1)^2]\) everywhere. Consequently the necessary scalar
condition from coordinator 004 can be satisfied by a real constant outer
speed, namely the negative flux right side divided by the positive integral
of \(\ell\), with the consistent arclength/scaling factors.
The flux is positive because \(T_0=A_0\ne0\) and the outgoing circle DtN
imaginary part is positive on every mode.

Nevertheless section 5 proves that **no** real whole-function pair satisfies
the full moving-trace equation. This explicitly separates the solvable
scalar condition from the unsolvable remaining function equation on the
actual original-plane right side.

## 6. Second attack: the complete two-field equation actually has a real inverse

The first attack uses one actual field and a trial second zero wall. This
attack uses **two different actual total fields**, \(U_a\) and \(U_{2a}\),
both for the original unit plane wave, and moves their two full geometries
to correct their complete far-field difference. The distinction is
substantive off a root: it changes the leading real operator below.
It is not an auxiliary illumination, source-strength control, or replacement
of \(b-\Lambda T\) by \(b\).

The chosen scale was already in the small-size exclusion regime. Thus this
is a diagnostic seed for the two-field inverse and its geometry cost, not
a proposed promising small-obstacle counterexample. The small-size exclusion
is proved directly in 6.4 rather than left implicit.

### 6.1 Complete equation and justified physical endpoint

Keep \(Q,T,E,C_a\) from section 2. The actual outer normal derivative, in
the same normalization, is
\[
 Q^+(\theta)=\frac{a\,q_{2a}(\theta)}{C_a},\qquad
 Q^+_n=\frac{Q_n}{2e_n}.
 \tag{6.1}
\]
The two actual Eulerian fields have boundary values \(-C_aHQ\) on the
inner disk and \(-C_aGQ^+\) on the outer disk. The exact far-field Newton
equation is therefore equivalent to the whole trace equation
\[
 \boxed{T-E(HQ)+GQ^+=0,\qquad H,G\ {\rm real}.}              \tag{6.2}
\]
Indeed on the exterior of the outer disk the difference of these outgoing
variations has trace \(C_a[-E(HQ)+GQ^+]\). The circle far-field map is
injective: its \(n\)-th multiplier on trace data is
\(-4i(-i)^n/H_n(2a)\), in the normalization of the original problem.
Thus (6.2) cancels the entire far-field variation, not finitely many modes.
This derivation includes the outgoing normal jump in (5.5).

For the *nonlinear* two-field map, an exact zero would mean
\(F(D_h)=F(\Omega_g)\) for two actual original forward problems.
If the two resulting Jordan materials were distinct, that would be the
required physical endpoint. In a preserved nested configuration, exterior
uniqueness would give the common inner field and its complete second zero
wall. We do not claim that one linear correction attains that endpoint.

Define the exact entire coefficient function
\[
 C_+(\theta)=2e_0Q^+(\theta)
       =\sum_n Q_n\frac{e_0}{e_n}e^{in\theta},\qquad (C_+)_0=1,
 \quad V=C_+^{-1},\quad r_0=\Re e_0.
 \tag{6.3}
\]
The estimates below show that \(C_+\), hence \(Q^+\), has no zero in the
specified strip. Equation (6.2) is exactly equivalent to
\[
 {\mathscr A}_aH=f^{\rm ff}_a,\qquad
 G=2\Re[e_0V(E(HQ)-T)],
 \tag{6.4}
\]
where
\[
 {\mathscr A}_aH=\frac1cP^{-1}\Im[e_0VE(HQ)],\qquad
 f^{\rm ff}_a=\frac1cP^{-1}\Im[e_0VT].
 \tag{6.5}
\]
At a zero of \(Q^+\) in another trial, one instead retains the complex
unprojected (6.2), just as for (2.4).

### 6.2 Analytic-width cost and an all-mode inverse

Work in the real Banach space
\[
 {\cal A}_{\log2}=\left\{h:\sum_n2^{|n|}|h_n|<\infty,\
                   h_{-n}=\overline{h_n}\right\}.
 \tag{6.6}
\]
For conjugated multiplication \(P^{-1}M_vP\) on this space the analogue
of (2.9) requires \(\|v\|_4:=\sum_n4^{|n|}|v_n|\).
This is the explicit loss of width \(\log2\); it is not an inverse in an
unspecified unchanged analytic width. The present data have factorial
tails, so the extra width is available.

The same series as in 4.1, now with weight 4, give
\[
\begin{gathered}
 \|Q-1\|_4\leq20\epsilon,\qquad
 \|T-A_0\|_4\leq100\epsilon,\\
 \|C_+-1\|_4\leq100\epsilon,\quad
 \|V-1\|_4\leq200\epsilon,\quad \|V\|_4\leq2,\\
 |e_0|\leq2,\qquad \sup_n|m_n|\leq2.
\end{gathered}                                               \tag{6.7}
\]
For the new factor in \(C_+\), use
\(|e_0/e_n|\leq4\,2^{|n|}\), which follows from (4.4), (4.8).
The \(n=1\) term in its weight-4 norm is then at most \(64\epsilon\);
the \(n\geq2\) sum is bounded by a constant times
\(M\sum_{n\geq2}(4a)^n/(n-1)!\), smaller than \(\epsilon\).
For \(Q\) its leading weighted term is at most \(9\epsilon\), and for
\(T\) at most \(7\epsilon\). These prove the loose constants in (6.7).
The inverse \(V\) is an algebra geometric series because
\(100\epsilon<1/2\). All estimates are on the entire closed strip
\(|\Im\theta|\leq\log4\).

Define an exact real diagonal operator \({\mathscr D}_a\) by
\[
 d_n=\frac{\Im(e_0m_n)}c
     =\Re m_n+\frac{r_0}{c}\Im m_n.
 \tag{6.8}
\]
Then
\[
 d_0=2r_0,\qquad |d_n-1|\leq
       2000a^2(N+1)^2\quad(n\ne0),\qquad
 \|{\mathscr D}_a^{-1}\|\leq2.                              \tag{6.9}
\]
This follows directly from (4.8). In particular the same outgoing phase
\(c\) which supplied an isolated mean equation in section 3 supplies a
nonzero diagonal on **every** mode here. Discarding it because \(e_0\to1\)
would produce an incorrect limiting operator.

Let \({\mathscr R}_a={\mathscr A}_a-{\mathscr D}_a\) and \(t_a=\epsilon/c\).
Using (6.7) and conjugated multiplication,
\[
 \|{\mathscr R}_a\|\leq2000t_a,\qquad
 \|f^{\rm ff}_a-A_0\|_{{\cal A}_{\log2}}\leq1000t_a,
 \qquad t_a\leq10a(N+1)^3.                                \tag{6.10}
\]
For example the operator difference is the imaginary part, divided by \(c\),
of
\[
 e_0{\cal C}_{V-1}M_mM_Q+e_0M_mM_{Q-1};
 \tag{6.11}
\]
its norm is at most
\(2[200\epsilon\cdot2\cdot2+2\cdot20\epsilon]/c
 =1680t_a\).
For the right side subtract the constant \(A_0\) before estimating:
\(\Im(e_0A_0)/c=A_0\) exactly. The remaining terms in (6.7) give \(800t_a\).
Thus these estimates do not replace an order-one actual residual by zero.

At the fixed \(N=10^6\), \(4000t_a<1/2\). The **complete** solution is the
convergent real operator series
\[
 \boxed{\displaystyle
 H=\sum_{j=0}^{\infty}
      (-{\mathscr D}_a^{-1}{\mathscr R}_a)^j
      {\mathscr D}_a^{-1}f^{\rm ff}_a,\qquad
 G=2\Re[e_0V(E(HQ)-T)].}                                  \tag{6.12}
\]
This is an executable exact specification with a geometric tail bound.
No angular truncation is part of its definition. Both positive and negative
modes remain coupled in \({\mathscr R}_a\). Uniqueness holds in (6.6).
The inverse norm for the normalized scalar equation is at most 4.
For an unnormalized phase residual the explicit cost includes \(4/c\),
at most \(40N^2\), as well as the width loss \(\log2\).

For actual controls, define
\[
 H_0^{\rm step}=\frac{A_0}{2r_0},\qquad
 G_0^{\rm step}=-\frac{A_0|e_0|^2}{r_0}.
 \tag{6.13}
\]
The inverse estimate and (6.10) imply
\[
 \|H-H_0^{\rm step}\|_{{\cal A}_{\log2}}\leq20000t_a,\qquad
 \|G-G_0^{\rm step}\|_{{\cal A}_{\log2}}\leq10^6t_a.
 \tag{6.14}
\]
For the first inequality apply the inverse, of norm at most 4, to
\((f^{\rm ff}_a-A_0)-{\mathscr R}_aH_0^{\rm step}\).
For the second insert this result and (6.7) into (6.4);
the loose constant absorbs the product bounds and \(\|E\|\leq2\).
The identity for \(G_0^{\rm step}\) follows from
\[
 2e_0(e_0H_0^{\rm step}-A_0)
       =-A_0|e_0|^2/r_0\quad\hbox{(real)}.
 \tag{6.15}
\]
Thus the displayed mean controls and the full tails have both been paid.
For each integer \(m\geq1\), the nonconstant \(m\)-th derivative is bounded
by the corresponding right side of (6.14) times
\((m/(e\log2))^m\). The controls are real analytic and hence \(C^\infty\).

### 6.3 What the real physical correction does

The full step gives two actual graph materials with radii
\[
 a[1+H(\theta)],\qquad a[2+G(\theta)].
 \tag{6.16}
\]
They are complete positive real analytic radial graphs and therefore smooth
embedded Jordan walls. Both remain between radii \(a\) and \(2a\), after
allowing the tiny bounds in (6.14); in particular both are contained in
\(B_{3a}\). Each forward field uses precisely the original \(p\).
For the stated radius bounds, use \(69/100<A_0<71/100\) and
\(999/1000<r_0<1001/1000\) in (6.13)–(6.14).
The upper bound follows from \(\log2<7/10\), since the first four
positive terms of the exponential series already give \(e^{7/10}>2\),
and then (4.13).
No independently imposed source strength or new incoming wave is involved.

However their *signed ordered gap* after the full step is negative:
\[
 \frac{\hbox{outer-labelled radius}-\hbox{inner-labelled radius}}a
 =1+G-H
 =1-\frac{A_0}{r_0}
       \left(r_0^2+c^2+\frac12\right)+\text{error}.          \tag{6.17}
\]
Here the error in the entire real circle is at most \(1{,}020{,}000t_a\),
less than \(1/1000\). Since \(r_0\in(999/1000,1001/1000)\),
\(A_0>69/100\), and
\(r_0+1/(2r_0)>1498/1000\), (6.17) is strictly less than
\[
 \boxed{-3/100\quad\hbox{at every }\theta.}                 \tag{6.18}
\]
The lower bound on \(A_0\) follows from
\(\log2>2/3+2/81=56/81\) and (4.13).
The inequalities involving \(t_a\) follow, without decimals at tiny \(a\),
from \(e^N\geq N^{10}/10!\).

This says that the full step **reverses inclusion**, with a uniform positive
separation at the endpoint. Each endpoint material is individually legal;
we do not mislabel reversed nesting as an illegal obstacle.
The straight shape path loses the original positive ordered gap, so it is
not a protected separated continuation of the first-wall/second-wall
construction. A damped step can preserve that ordering, but it does not
cancel the complete nonlinear residual. The leading ordered-gap formula
is \(1-\tfrac32s\log2\) for damping \(s\), which explains why a step near
one approaches and then crosses the diagonal region.

### 6.4 The nonlinear endpoint is rigorously not a counterpair

For completeness there is a direct exact exclusion for the two materials
in (6.16), independent of any numerical remainder estimate.
They are strictly nested in the reversed order and contained in \(B_{3a}\).
If their full original far fields were equal, the difference of the outgoing
fields would vanish in their common exterior by the circle Fourier expansion
and exterior unique continuation. The total field of the smaller material
would therefore vanish on both complete boundaries. In the bounded annular
fluid region \(A\) between them it would belong to \(H^1_0(A)\) and satisfy
\[
 \int_A|\nabla U|^2=\int_A|U|^2.                            \tag{6.19}
\]
Extend by zero to the square \((-3a,3a)^2\).
For smooth compactly supported functions, the fundamental theorem of
calculus in the first coordinate and Cauchy–Schwarz imply
\[
 \int|U|^2\leq36a^2\int|\partial_1U|^2
             \leq36a^2\int|\nabla U|^2 .
 \tag{6.20}
\]
Density gives the same bound in \(H^1_0\). Since \(36a^2<1\),
(6.19) forces \(U=0\) in \(A\). Unique continuation in the connected
exterior of the smaller material gives \(U=0\) there, contradicting
\(U=p+s\) with \(p\) a unit plane wave and \(s\) outgoing.
Thus the two full nonlinear far fields at (6.16) are **not equal**.

This last elementary size exclusion is a scope check, not claimed as a new
general uniqueness result. It also explains why this diagnostic seed cannot
be promoted into a non-diagonal near-root certificate.
The actual linear correction (6.12) solves the entire original two-field
Newton equation, but its nonlinear remainder is nonzero. No contraction,
degree, or safe non-diagonal continuation has been proved.

### 6.5 Relation between the two attacks

At precisely the same actual original-plane data:

* the moving-trace equation with \(B\) has no real \(L^2\) solution;
* the exact two-field far-field equation with \(Q^+\) has a unique analytic
  real solution with a quantified width and inverse cost;
* that correction does not produce equal nonlinear far fields.

These facts are compatible because
\(Q^+=B-\Lambda_sT\), with the appropriately scaled outgoing DtN map,
and because the term \(\mathcal B(g\Lambda T)\) in (5.6) is not discarded.
The distinction is tested on the actual right side, not merely stated as
an operator convention.

## 7. Dependency synthesis, costs, first unpaid line, and next decision

### 7.1 What was and was not imported from the exchanged drafts

MAIN's complete draft and R's complete challenge were read. Their actual
\(q_+=b-\Lambda T\), outgoing normal jump, real adjoint, and distinction
between a kernel moment and full Cauchy matching were kept. Coordinator
004's off-root term is independently recomputed in (5.5)–(5.6) and then
tested by the different outcomes in sections 5 and 6.

P's phase-lift cutoff proof and result scope were read. A nonzero circulation
is a necessary condition in its stated exact bounded comparison setting;
it is not a theorem forbidding every original pair. Neither actual trial
here has two zero walls, so that exact-zero premise is absent. P's later
boundary-tensor derivation was not read as a carrying dependency and is
not used. The connector note supplies only its conditional local \(H^1\)
cost; it is not used to forbid connected devices.

All new calculations use the original coefficient-one plane wave. Its
Fourier coefficients \(i^n\) enter (2.1), hence the crucial
\(Q_1=-\pi a/2+i\epsilon+\cdots\) and the actual defect
\(\kappa=(5/2)\log2-3/2\). Replacing this illumination by a standing radial
wave would change both of those quantities and would not prove the results
here. The common far field was never frozen while moving both geometries.

No planar carrying theorem is imported from C093/C095. Their historical
illumination/feedback/tail obligations, and C023/R013's fixed-fiber finiteness,
remain exactly as recorded in 001. No missing historical inverse module is
needed for the new Fourier proofs, and none is silently assumed.

### 7.2 Costs and claims

| Obligation | Status in 002 |
|---|---|
| Original fixed \(k,d\), coefficient-one \(p\) | Paid by the coordinate change and actual disk fields; no new physical input. |
| Real shape action | Paid in (2.3)–(2.4) and separately (6.1)–(6.2). |
| Both complex phases | Unprojected equations retained; divisions justified on whole strips for this trial. |
| All positive/negative modes and all \(S^1\) errors | Paid by weighted series bounds and operator identities, not finite sampling. |
| Moving-trace full real solvability | Disproved at the fixed separated trial, even though its scalar optical condition is solvable. |
| Exact two-field Newton solvability | Paid by the convergent all-mode real series (6.12), with width loss and \(N^2\) cost. |
| Complete smooth closed walls after that step | Paid for the two graph materials (6.16); both are individually legal. |
| Positive difference after that step | Paid by reversed nesting with radial separation \(>3a/100\), hence positive set difference. |
| Equality of nonlinear full far fields after that step | **False**, by (6.19)–(6.20). |
| A common field with two zero walls | Not obtained. |
| Common-core source containment at a successful endpoint | No successful endpoint to certify; actual-field formulations introduce no fluid sources. |
| Nonlinear contraction/degree in a ball separated from the diagonal | Not obtained; no such ball is claimed. |
| \(C^\infty\) or analytic limiting counterpair | Not obtained; no limiting candidate is promoted. |
| General uniqueness, including nonnested/hidden-fluid cases | Not proved. |
| Native verifier / Lean / fresh independent reviewers | Not submitted / not run / not claimed. |

There are no numerical discovery claims, meshes, roundoff certificates, or
computational scans in this report. The tiny radius is an exact expression,
not an underflowed floating-point number. The mathematical reproduction is
the explicit Bessel-series bounds, the Fourier identities, and the convergent
operator series. The only machine checks are file hashes and artifact syntax.

### 7.3 First false arrow, first unpaid arrow, and one next decision

For this tested two-field seed, the implication

> exact cancellation of the full far-field derivative
> \(\Longrightarrow\) exact cancellation of the nonlinear far-field difference

is false. Section 6.4 proves its failure at the actual corrected materials.
Refining a truncation or reducing a residual tolerance cannot repair that
particular implication.

**First unpaid arrow toward B/N:** exhibit an actual original-plane seed
outside the proved small-size exclusion, and a ball of complete real
geometries with a fixed positive material difference, on which the full
nonlinear two-field correction has a certified root. The present exact
linear inverse does not supply that ball or its nonlinear remainder bound.
This is the single open terminal arrow recorded in the state delta.

**Single next decision:** discard the tested small-size pair as a B/N seed;
carry the exact \(q_+\)-based two-field formulation to one actual trial
outside that size exclusion before spending further effort on nonlinear
root certification. Do not iterate (6.12) toward an unprotected diagonal
and report it as a second member.

U: not obtained. B: not obtained. N: not obtained. P: no complete general
branch exclusion claimed. D: the two full-system calculations, analytic
inverse/cost, exact endpoint failure, and erratum above.
Second legitimate member with the same original full far field: **NO**.
The old 001 failed families and historical N2/X2/X0/M branches are unchanged.
This finite-stage completion does not close R014 or authorize R015.
