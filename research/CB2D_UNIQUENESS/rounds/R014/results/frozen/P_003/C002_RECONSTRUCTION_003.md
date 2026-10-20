# P003 reconstruction of C002's two complete real systems

Terminal verdict: **CHECKPOINT**.
RH_MODE=RETHLAS_ONLY; MODE=TERMINAL_DUAL_TRACK.
This is a participating cross-check by P, who did not author C002.
It is not a fresh terminal audit, a verifier result, or review of P002.

The reviewed object is the entire 971-line, 40989-byte file
`input/inbox/C_002/PERSONAL_CONSTRUCTION_002.md`, SHA256
`425cd4e4a54098f64aff52da59db3857d2b72849adc38df5be36b16b3f050f97`.
All equation numbers prefixed “C” refer to that exact version.

`FIRST_REPORT_003.md` was frozen at
2026-10-20T16:37:22.7207183Z, SHA256
`766a20e895486f5cf57a9420cf9473848ff0661ed41e6d11ac69f8dfc2586e2a`,
before any repair contribution. It is unchanged.
The only proposed correction is separated in
`PHYSICAL_UNITS_CORRECTION_003.md`; its independent-review status is NONE.
The calculations below reconstruct the normalized mathematical claims.

## 1. Objects, exact source and physical derivative

Use C's coordinates y=k O^T x, Oe1=d. In these coordinates k=1 and the
incident field is exactly exp(i y1). The analysis below uses dimensionless
radii a=exp(-N), b=2a and finally N=10^6. It does not change the original
frequency or introduce another incident field.

The Jacobi–Anger coefficients are i^n J_n(r). They follow by multiplying
the two entire exponential series for exp[(ir/2)(z+z^-1)] on |z|=1.
For H_n=J_n+iY_n the actual disk field is
\[
 U_a(r,\theta)=\sum_{n\in\mathbb Z}i^n
       [J_n(r)-J_n(a)H_n(r)/H_n(a)]e^{in\theta}.
 \tag{1.1}
\]
Every n is present. The Wronskian
\[
 J_nY_n'-J_n'Y_n=\frac2{\pi r}
 \tag{1.2}
\]
implies H_n(a) is nonzero for every real a>0. Differentiating (1.1)
at r=a gives
\[
 a\,\partial_r(U_a)_n(a)=\frac{-2i\,i^n}{\pi H_n(a)}.
 \tag{1.3}
\]
With \(C_a=-2i/[\pi H_0(a)]\) this is exactly
\[
 Q_n=i^nH_0(a)/H_n(a),\qquad Q_0=1.
 \tag{1.4}
\]
Integer parity \(H_{-n}=(-1)^nH_n\) gives \(Q_{-n}=Q_n\),
not \(\overline{Q_n}\). Thus Q is a complex even field, not a real
function. Its pointwise real and imaginary parts are real even functions.
This distinction is respected in the real-operator calculations below.

Let f_n solve C(2.5). Its data at s=1 are zero value and derivative one,
so uniqueness of the radial IVP gives
\[
 T_n=Q_n A_n,\qquad B_n=Q_n D_n,\quad
 A_n=f_n(2),\quad D_n=f_n'(2).
 \tag{1.5}
\]
All A_n,D_n are real and even in n. No division by A_n occurs.
An annular resonance is therefore not removed by this parametrization.

For real dimensionless speeds aH,aG on the two base circles, the inner
shape derivative has boundary value -C_a H Q. Its outgoing transfer is
\[
 (Ef)_n=e_n f_n,\qquad e_n=H_n(2a)/H_n(a).
 \tag{1.6}
\]
Differentiating the moving trace adds C_a G B, yielding exactly
\[
 T-E(HQ)+GB=0.                                             \tag{1.7}
\]
This is a physical shape derivative at the circular base. C001 §9's
full proof was checked: the exact outer DtN has positive imaginary part
in every Fourier mode; the truncated exterior form is Fredholm and
injective; a small real pullback perturbation has a bounded inverse.
Its differentiated boundary trace is -h q. This argument never inverts
an annular Dirichlet kernel. Its local second derivative estimate is
not being used to certify the full Euler step as a nonlinear root.

For the second actual disk its genuine normalized normal derivative is
\[
 Q_n^+=\frac{i^n H_0(a)}{2H_n(2a)}=\frac{Q_n}{2e_n}.
 \tag{1.8}
\]
The full original-source identity is \(Q^+=B-\Lambda_s T\), with
\((\Lambda_s)_n=aH_n'(2a)/H_n(2a)\). It follows either directly from
(1.1)–(1.3), or by subtracting the two actual fields in their common
exterior. Thus the two-actual-field equation is
\[
 T-E(HQ)+GQ^+=0.                                          \tag{1.9}
\]
Its outgoing far-field multiplier on outer trace data is
\(-4i(-i)^n/H_n(2a)\), nonzero for every integer n. The factor -4i
comes from the ratio of the Hankel asymptotic to the original
\(e^{i\pi/4}/\sqrt{8\pi r}\) prefactor. Hence cancelling (1.9) is
equivalent to cancelling the entire far-field derivative.

MAIN001 §5's full Cauchy/source section and R001 §6 were read.
They give the same actual qplus relation, with all outgoing normal
matching and all annular modes. No free normal density is substituted.

## 2. The two real spaces and the inverse-smoothing domain

Define
\[
 X=\{h\in\ell^2(\mathbb Z):h_{-n}=\overline{h_n}\},\qquad
 A_w=\{h:\sum_n w^{|n|}|h_n|<\infty\},\quad w=2,4.
 \tag{2.1}
\]
The real subspaces of A_w have the same conjugacy condition.
The norm on X is the full Fourier norm, including both signs.
Let \(P_n=2^{-|n|}\). For convolution multiplication \(M_v\),
\[
 (P^{-1}M_vP)_{nm}=2^{|n|-|m|}v_{n-m}.
 \]
Since \(|n|-|m|\le|n-m|\), Young's inequality gives
\[
 \|P^{-1}M_vP\|_{X\to X}\le\|v\|_{A_2}.                  \tag{2.2}
\]
For A_2 inputs an additional factor \(2^{|n|-|m|}\) arises from
the norm weights, so
\[
 \|P^{-1}M_vP\|_{A_2\to A_2}\le\|v\|_{A_4}.              \tag{2.3}
\]
Both estimates first hold on trigonometric polynomials and extend
by density. They do not require applying an unbounded P^-1 to arbitrary
L2 data.

Writing \(E=P M_m\), \(m_n=2^{|n|}e_n\), makes the actual compositions
bounded. For the moving-trace rhs,
\(\|P^{-1}v\|_{\ell^2}\le\|v\|_{A_2}\). For the positive system,
\(\|P^{-1}v\|_{A_2}=\|v\|_{A_4}\).
The second equality is precisely the analytic-width cost.
An arbitrary L2 input does not acquire an A_2 norm by this argument.

For a complex analytic boundary function v, “real” and “imaginary”
parts mean parts on the real circle, extended analytically by reflection:
\[
 v^\#(\theta)=\overline{v(\overline\theta)},\quad
 v_R=(v+v^\#)/2,\quad v_I=(v-v^\#)/(2i).
 \tag{2.4}
\]
These projections have norm at most one on every A_w. No nonholomorphic
pointwise real-part operation on the complex strip is required.
All reciprocal and strip arguments below use this convention.

## 3. Limiting recurrence, left inverse and the entire cokernel

Set \(M=N+\log2-\gamma\), \(\epsilon=aM\),
\(c=\Im e_0>0\), \(\tau=c/\epsilon\) and
\(S_a=I-P_0+\tau^{-1}P_0\).
For each fixed a>0 in question, S_a is a bounded invertible real
operator. Its inverse is large but finite; no mean direction is deleted.

The limiting operator is
\[
 {\cal L}_*=P_0+L_*(I-P_0),\qquad
 L_*=2M_{\cos\theta}-\tfrac52P^{-1}M_{\cos\theta}P.
 \tag{3.1}
\]
For n>=1, the two conjugated multiplication ratios are 2 and 1/2.
Thus, for z0=0,
\[
 (L_*z)_n=-A z_{n-1}+B_*z_{n+1},\quad
 A=\tfrac32,\ B_*=\tfrac38,\quad
 (L_*z)_0=2B_*\Re z_1.                                   \tag{3.2}
\]
Negative equations are the complex conjugates. Sine controls are
included, as their positive coefficients are imaginary.

With \(\rho=B_*/A=1/4\), define
\[
 (Sf)_n=-A^{-1}\sum_{j\ge0}\rho^j f_{n+1+2j}\quad(n\ge1),
 \quad (Sf)_0=f_0-2B_*\Re(Sf)_1,
 \tag{3.3}
\]
and impose conjugacy on negative modes. The nonzero-mode norm is
at most \(A^{-1}(1-\rho)^{-1}=8/9\) times that of the nonzero
part of f. The mean estimate then gives \(\|S\|<3\).
For f=Lcal_*z, substitution in (3.3) telescopes:
\[
 -A^{-1}\sum_{j=0}^J\rho^j
     [-A z_{n+2j}+B_*z_{n+2j+2}]
 =z_n-\rho^{J+1}z_{n+2J+2}\longrightarrow z_n.
 \]
The mean definition recovers z0 as well. Hence \(S{\cal L}_*=I\).

Define the complex, real-linear functional
\[
 \Pi f=\sum_{j\ge0}\rho^j f_{2j+1},\qquad\|\Pi\|<2.
 \tag{3.4}
\]
Its norm bound follows from Cauchy–Schwarz and
\(\sum_j\rho^{2j}=16/15\).
For every n>=2, (3.2) applied to Sf gives f_n; the mean gives f0.
At n=1,
\[
 f_1-({\cal L}_*Sf)_1
  =f_1+\sum_{j\ge0}\rho^{j+1}f_{3+2j}=\Pi f.
 \]
Therefore
\[
 f-{\cal L}_*Sf=C(\Pi f),\qquad
 \operatorname{Ran}{\cal L}_*=\ker\Pi.                    \tag{3.5}
\]
C(v) has coefficient v at +1, its conjugate at -1 and zero elsewhere.
Since Pi C(v)=v, this is the **entire two-real-dimensional cokernel**.
It is an infinite Fourier functional, not an infinite-dimensional
cokernel and not a finite-mode truncation.

The original rhs limit is
\[
 f_*=-2\kappa\cos\theta,\qquad
 \kappa=\tfrac52\log2-\tfrac32>\tfrac16 .
 \tag{3.6}
\]
Its only coefficients are -kappa at +/-1, so Sf_*=0 and
Pi f_*=-kappa. This uses the original i^n coefficients; a substituted
radial illumination would not produce this rhs.

## 4. Uniform series estimates: explicit constant checks

This section checks the numerical envelopes, rather than treating
“small a” as a finite-radius proof.

### 4.1 One uniform smallness ledger

For N>=100 put m=N+1 and t=N-1. Integral comparison gives 0<gamma<1,
so t<M<m. Also
\[
 a m^4<2\cdot10^{-22}.                                    \tag{4.1}
\]
Indeed e>2, \(2^{100}>10^{30}\), \(101^4<2\cdot10^8\),
and \((N+1)^4 2^{-N}\) decreases for N>=100 because
4/(N+1)<log2. In particular all denominators involving
10x²m, x=a or 2a, differ from one by far less than 10^-20;
\(\epsilon^2<a\), and all stated algebra inverses converge.
No floating-point evaluation of exp(-10^6) is made.

The only standard special-function inputs are the integer J,Y series
printed in C(4.2)–(4.3) and the Bessel equation. They agree with
[DLMF 10.2.2](https://dlmf.nist.gov/10.2#E2) and
[DLMF 10.8.1–2](https://dlmf.nist.gov/10.8).
Their assumptions here are integer order and positive real argument.
The Wronskian sign agrees with
[DLMF 10.5.2–3](https://dlmf.nist.gov/10.5).
It also follows directly: the ODE gives W'=-W/x, and the leading
integer-order series give xW=2/pi, including order zero.
paper_id=NIST-DLMF; arXiv_id=not applicable.
No asymptotic inverse theorem is imported.

### 4.2 Hankel tails, order zero and the monopole phase

Write \(u=x^2/4\) and
\(H_n(x)=-i(n-1)!(2/x)^n(1+\delta_n(x))/\pi\), n>=1.
The finite negative-power sum divided by its leading term has excess
at most \(e^u-1\le2u=x^2/2\).
The log-J contribution after division is at most
\[
 2|\log(x/2)|\frac{u^n e^u}{n!(n-1)!}\le m x^2.
 \]
The digamma bound \(|\psi(j+1)+\psi(n+j+1)|\le n+2j+2\)
gives a contribution at most
\[
 \frac{u^n(n+2+2u)e^u}{n!(n-1)!}\le 10u=\tfrac52x^2.
 \]
Here \(n u^{n-1}/[n!(n-1)!]\le1\), and u is extremely small.
The J part alone gives
\[
 |\Im\delta_n|
 \le\frac{\pi u^n e^u}{n!(n-1)!}\le2x^2 .
 \]
Adding these estimates proves the claimed
\(|\delta_n|\le10x^2m\), uniformly in *all* n>=1. No large-n
remainder depending on n is hidden in this step.

The order-zero series gives
\[
 H_0(a)=1-\frac{2iM}{\pi}+\zeta,\qquad|\zeta|\le4a^2M,
 \quad M/2<|H_0(a)|<M.                                   \tag{4.2}
\]
For example \(|J_0(a)-1|\le a^2/2\) and the harmonic-number
series has magnitude at most a²/2, which are already stronger
than the displayed zeta bound. The strict lower modulus follows
from \(|1-2iM/\pi|\ge\sqrt{1+M^2/4}\), whose margin above M/2
exceeds the zeta error by (4.1).

Taking the reciprocal of \(1+\delta_1(a)\) now gives
\[
 Q_1=-\pi a/2+i\epsilon+\eta_1,\qquad
 |\eta_1|\le1000a^3M^2,
 \quad |Q_n|\le\frac{8M(a/2)^n}{(n-1)!}\ (n>=2).           \tag{4.3}
\]
For the first error, its direct bound is
\[
 \frac{\pi a}{2}\,
 \frac{4a^2M+M\,10a^2m}{1-10a^2m},
 \]
which is smaller than 1000a³M² for N>=100. The negative n coefficients
are exactly the same, so both signs are counted in every norm below.

For n!=0,
\[
 m_n=\frac{1+\delta_{|n|}(2a)}{1+\delta_{|n|}(a)}
 \]
gives \(|\Re m_n-1|\le100a^2m\) and
\(|\Im m_n|\le100a^2\). For the latter one uses
\[
 \Im m_n=
 \frac{v_2(1+u_1)-v_1(1+u_2)}
      {|1+\delta_{|n|}(a)|^2},\quad \delta=u+iv;
 \]
the logarithmic real part is not charged as an imaginary error.

At n=0 the exact series remainder gives
\[
 e_0=1+\frac{(2i/\pi)\log2}{1-2iM/\pi}+e,\qquad |e|\le100a^2.
 \tag{4.4}
\]
The sign of the leading imaginary part is **positive**:
\[
 \Im\frac{i\alpha\log2}{1-i\alpha M}
       =\frac{\alpha\log2}{1+\alpha^2M^2},\qquad\alpha=2/\pi.
 \]
Using 1/2<alpha<2/3 and 2/3<log2<1 proves
\[
 |r_0-1|\le4/t,\quad
 (10N^2)^{-1}\le c\le10/t^2,\quad
 \|R-I\|\le5/t,\quad \|C-cP_0\|\le100a^2.                 \tag{4.5}
\]
The exponentially small e in (4.4) is absorbed using (4.1).
Consequently
\(\tau^{-1}=\epsilon/c\le10am^3<20am^3<1\).
This checks the phase and normalization that carry both results.

### 4.3 Radial factors and the weight-2 data ledger

For n>=1 the variation-of-constants kernel in C(4.11), after dividing
by s^n, has operator norm at most 3/(4n) on 1<=s<=2.
The free term is at most 1/(2n), so
\(\sup|f_n(s)|/s^n\le1/n\).
Differentiating the kernel and dividing by s^(n-1) bounds its integral
by (3/2) times this supremum. This proves
\[
 |A_n|\le2^n/n,\qquad |D_n|\le2^n.
 \tag{4.6}
\]
For n=0 the kernel is t log(s/t); its integral and its differentiated
integral are at most 2. For n=1 the same direct finite integrals apply.
The perturbation from the free IVP solution therefore gives
\[
 |A_0-\log2|,\ |D_0-\tfrac12|,\
 |A_1-\tfrac34|,\ |D_1-\tfrac58|\le10a^2.                 \tag{4.7}
\]
This is an IVP estimate, not an annular resolvent estimate.

In A_2 the sum of the n>=2 terms of Q, counting both signs, is at most
32Ma². For each of T,B it is at most 128Ma². These follow from
\(\sum_{n>=2}u^n/(n-1)!=u(e^u-1)\le2u^2\).
The first-mode error is bounded by 4000a³M².
Combining this with (4.3), (4.6) and (4.7) gives precisely C(4.14):
\[
 \begin{array}{ll}
 \|Q_R-1\|_2\le10a,&\|Q_I-2\epsilon\cos\theta\|_2\le100\epsilon^2,\\
 \|B_R-D_0\|_2\le100a,&\|B_I-2\epsilon D_1\cos\theta\|_2\le100\epsilon^2,\\
 \|T_R-A_0\|_2\le100a,&\|T_I-2\epsilon A_1\cos\theta\|_2\le100\epsilon^2.
 \end{array}                                                \tag{4.8}
\]
Here and below \(\|\cdot\|_2\) in data-algebra estimates means the
A_2 weighted l1 norm, not the Fourier l2 norm; operator norms and l2
norms are written explicitly where needed.

In particular D0>0.49 and \(\|B-D_0\|_2<7\epsilon\).
Thus B is nonzero at every point in the closed strip
|Im theta|<=log2. Its reciprocal 1/B=X+iY is a convergent algebra series.
The tail after its first-order term has norm at most
\[
 D_0^{-1}\frac{(7\epsilon/D_0)^2}{1-7\epsilon/D_0}
 <500\epsilon^2.
 \]
The real first term is \(-D_0^{-2}(B_R-D_0)\), which retains
the stronger order a rather than epsilon. It follows that
\[
 \|X-D_0^{-1}\|_2\le2000a,\quad
 \|Y+2\epsilon D_1D_0^{-2}\cos\theta\|_2\le10000\epsilon^2,
 \quad\|Y\|_2\le100\epsilon.                               \tag{4.9}
\]
These checks establish the full strip division, not just real-circle
nonvanishing or pointwise samples.

### 4.4 All four operator terms and the actual rhs

Let \({\cal C}_v=P^{-1}M_vP\), and retain the exact decomposition
\[
 K_a={\cal C}_X(RM_{Q_I}+CM_{Q_R})
        +{\cal C}_Y(RM_{Q_R}-CM_{Q_I}).                    \tag{4.10}
\]
After left multiplication by D0/epsilon and right multiplication by S_a,
the following explicit intermediate bounds verify C's table.
They use \(\|{\cal C}_{\cos}\|\le2\), \(\|M_{\cos}\|\le1\),
\(D_0<0.51\), \(\|R\|<1.051\), and (4.1).

| Term | Leading term | Sufficient reconstructed error bound |
|---|---|---|
| first | \(2M_{\cos}S_a\) | \(10/t+2200a+110am\) |
| second | \(P_0\) | \(100/t^3+1030a+101a/M\) |
| third | \(-\tfrac52{\cal C}_{\cos}S_a\) | \(25/t+220a^2+60a+5500am\) |
| fourth | 0 | \(1600am/t^2+16000a^3m\) |

Every entry is below the corresponding displayed C table bound.
For the second row, specifically,
\[
 \tau P_0M_{Q_R}S_a
 =P_0+\tau P_0M_{Q_R-1}S_a,\qquad
 \|\tau P_0M_{Q_R-1}S_a\|\le100/t^3.
 \tag{4.11}
\]
Thus multiplying this expression by \(D_0(X-D_0^{-1})\) costs
at most 1030a; there is no erroneous standalone large tau factor.
For the third row,
\(|2D_1/D_0-5/2|\le100a^2\) follows from (4.7).

Finally \(\|L_*\|\le7\) and \(\tau^{-1}\le20am^3\), so replacing
\(L_*S_a\) by \(L_*(I-P_0)\) costs at most 140am³.
This proves the finite-a operator error on the entire real l2 space.

For the rhs use \(XT_I+YT_R\) before applying P^-1.
The leading normalized term is
\[
 2(A_1-D_1A_0/D_0)P^{-1}\cos\theta
 \longrightarrow -2\kappa\cos\theta.
 \tag{4.12}
\]
The weighted error before normalization is bounded by
18000a epsilon+10210epsilon², using (4.8)–(4.9).
The radial leading-coefficient error adds at most 300a² in l2 after
normalization. Thus the rhs error is below
10000a+6000am+300a², and in particular below C's \(10^6am^2\).
This calculation checks the *actual* rhs; no selectable error is used.

Summing the bounds verifies C(4.19):
\[
 \|{\cal L}_a-{\cal L}_*\|_{X\to X},\
 \|f_a-f_*\|_{\ell^2}
 \le \frac{1000}{N-1}+10^8e^{-N}(N+1)^4=\eta_N.
 \tag{4.13}
\]
At N=10^6 the first term is below 1/500.
Using \(e^N\ge N^{10}/10!\), the second is below 10^-20.
Hence eta_N<1/100, without evaluating the tiny radius numerically.

## 5. Moving-trace contradiction and the solvable scalar condition

If (1.7) had real L2 controls, B's nonvanishing would give
\({\cal L}_aZ=f_a\), Z=S_a^-1 H in X.
Writing E_a=Lcal_a-Lcal_* and d_a=f_a-f_*, application of S yields
\[
 (I+SE_a)Z=Sd_a,\qquad
 \|Z\|\le\frac{3\eta_N}{1-3\eta_N}<3/97.
 \tag{5.1}
\]
Application of Pi then gives
\[
 |\Pi f_a|\ge\kappa-2\eta_N>11/75,\qquad
 |\Pi E_aZ|<3/4850,
 \tag{5.2}
\]
which is impossible. This covers arbitrary finite L2 sizes of H,G,
both mode signs and the complete rhs. It is not just failure of
constant-radius controls.

For the scalar compatibility, \(\lambda_n=aH_n'(2a)/H_n(2a)\)
satisfies \(|\lambda_n|\le|n|+1\).
For n>=2 this follows from \(H_n'=H_{n-1}-nH_n/x\) and (4.4);
n=1 uses \(|H_0(2a)/H_1(2a)|=O(aM)\); n=0 uses H0'=-H1.
The same factorial sums with one extra n factor give
\(\|\Lambda_s^*(T-A_0)\|_\infty\le100\epsilon\).
For
\(\ell=\Im[B\overline{\Lambda_s^*T}]\),
its mean-mean contribution is
\[
 \ell_{\rm radial}
 =D_0A_0\Im\lambda_0
 =\frac{D_0A_0}{\pi|H_0(2a)|^2}
 >\frac1{20m^2}.
 \tag{5.3}
\]
Here D0>0.49, A0>0.69 and \(|H_0(2a)|<m\) suffice.
The remaining products are bounded by 1000epsilon, using
\(\|B-D_0\|_2<7\epsilon\) and the preceding derivative-tail bound.
At N=10^6,
\(\ell>1/(40m^2)>0\) on the entire circle.

R001's actual adjoint identity gives the necessary scalar equation
\[
 \int g\,\Im[b\overline{\Lambda^-T}]\,ds=-Q(T).
 \tag{5.4}
\]
After the consistent constant scaling, its coefficient is ell above.
The flux Q(T)>0 because T0=A0!=0 and every outgoing DtN mode has
strictly positive imaginary part. Therefore a real constant g pays
(5.4). It does not pay the full function equation, which (5.2)
has already disproved. This part of C002 is compatible with R001,
not an extrapolation of the fixed-outer obstruction.

## 6. The two-field inverse: full analytic reconstruction

Define
\[
 C_+=2e_0Q^+,\quad (C_+)_n=Q_n e_0/e_n,\quad (C_+)_0=1,\quad
 V=C_+^{-1}.
 \tag{6.1}
\]
For n>=2 the weight-4 tail of Cplus is bounded by
\[
 64M\sum_{n>=2}\frac{(4a)^n}{(n-1)!}\le2048Ma^2<\epsilon.
 \tag{6.2}
\]
For n=1, the already verified r0,c bounds give |e0/e1|<2.2 and
|Q1|<1.03epsilon for N>=100. Its two-sided weighted contribution
is therefore <19epsilon, in particular below C's 64epsilon.
The analogous Q and T first-mode bounds are below 9epsilon and
7epsilon; their tails are below epsilon.
This verifies the deliberately loose weight-4 ledger
\[
 \|Q-1\|_4\le20\epsilon,\quad
 \|T-A_0\|_4\le100\epsilon,\quad
 \|C_+-1\|_4\le100\epsilon,
 \quad\|V-1\|_4\le200\epsilon,\quad\|V\|_4\le2.
 \tag{6.3}
\]
Thus Cplus, Qplus and their reciprocals are nonzero or analytic as
claimed throughout the closed strip |Im theta|<=log4.
No problematic real quotient or zero-normal point is omitted.

Multiplication of (1.9) by 2e0V gives the real phase equation
\[
 {\mathscr A}_aH=f_a^{\rm ff},\qquad
 G=2\Re[e_0V(E(HQ)-T)],
 \]
\[
 {\mathscr A}_a=\frac1c P^{-1}\Im[e_0VE M_Q],
 \qquad f_a^{\rm ff}=\frac1cP^{-1}\Im[e_0VT].
 \tag{6.4}
\]
The imaginary projection is on the real boundary as in (2.4).
Because division is justified, this scalar equation plus the formula
for G is exactly equivalent to the complex equation, not just necessary.

On the full real A_2 space the baseline diagonal is
\[
 d_n=\frac{\Im(e_0m_n)}c,\qquad
 d_0=2r_0,\quad
 |d_n-1|\le2000a^2m^2\quad(n\ne0).
 \tag{6.5}
\]
Indeed for n!=0,
\[
 |d_n-1|
 \le100a^2m+|r_0|\,c^{-1}\,100a^2
 \le100a^2m+2000a^2N^2\le2000a^2m^2.
 \]
Hence \(\|{\mathscr D}_a^{-1}\|\le2\).
The zero mode has e0 twice, not once; its positive phase has not
been replaced by the limiting real monopole.

Let \(t_a=\epsilon/c\le10am^3\). With (2.3),
\[
 {\mathscr R}_a={\mathscr A}_a-{\mathscr D}_a
 =c^{-1}\Im[e_0{\cal C}_{V-1}M_mM_Q+e_0M_mM_{Q-1}]
 \]
as a real operator, and
\[
 \|{\mathscr R}_a\|\le
 2(200\epsilon\cdot2\cdot2+2\cdot20\epsilon)/c
 =1680t_a<2000t_a.                                      \tag{6.6}
\]
For the rhs one must subtract the constant before estimating:
\(\Im(e_0A_0)/c=A_0\) exactly.
The remainder is
\(c^{-1}P^{-1}\Im[e_0((V-1)T+(T-A_0))]\).
Its A_2 norm is bounded by the A_4 norm before P^-1, and is
<800t_a<1000t_a by (6.3).

At N=10^6, \(4000t_a<1/2\), so the Neumann series
\[
 H=\sum_{j\ge0}(-{\mathscr D}_a^{-1}{\mathscr R}_a)^j
             {\mathscr D}_a^{-1}f_a^{\rm ff}
 \tag{6.7}
\]
converges in the full real A_2 space, uniquely, with inverse norm <=4.
No n cutoff occurs. For unpreconditioned phase data v in A_4 the
cost is at most \(4\|v\|_4/c\le40N^2\|v\|_4\).
This is a weight-4 to weight-2 phase inverse, not an unrestricted
L2 far-field inverse. Returning to an unscaled physical trace also
requires the normalization factors explicitly defined in §1.

Let \(h_0=A_0/(2r_0)\).
Then \(\|H-h_0\|_2\le4(1000t_a+2000t_a|h_0|)<20000t_a\).
The constant reference outer speed is
\[
 g_0=2e_0(e_0h_0-A_0)=-A_0|e_0|^2/r_0\in\mathbb R.
 \tag{6.8}
\]
For G, \(\|E((H-h_0)Q)\|_2\le4\|H-h_0\|_2\) and
\(\|E(h_0(Q-1))\|_2\le40\epsilon\).
Insertion in the exact formula in (6.4), with
|e0|<=2 and ||V||_2<=2, gives
\[
 \|G-g_0\|_2\le640000t_a+3520\epsilon<10^6t_a.
 \tag{6.9}
\]
This verifies the full-tail endpoint bounds. Membership in A_2
gives, for every integer j>=1,
\[
 \|\partial_\theta^j(H-h_0)\|_\infty
 \le20000t_a\left(\frac{j}{e\log2}\right)^j,
 \]
and the analogous bound with 10^6 t_a for G. Thus the controls
are real analytic and C-infinity; no finite-Cm limit is substituted.

## 7. Actual endpoints and exact nonlinear failure

The endpoint radii are a(1+H) and a(2+G). The verified bounds give
positive real analytic functions between a and 2a. A positive radial
graph is injective in polar angle and has nonzero tangent, so both
are embedded smooth Jordan boundaries. Each interior is bounded and
connected and has connected exterior.

At N=10^6, A0 lies between .69 and .71, r0 between .999 and 1.001,
and \((20000+10^6)t_a<.001\). The constants can be checked without
decimals: log2>56/81, log2<7/10, and (4.7).
The signed gap obeys
\[
 1+G-H
 \le1-\frac{A_0}{r_0}(r_0^2+c^2+\tfrac12)+.001
 <1-(.69)(1.498)+.001<-.03.
 \tag{7.1}
\]
The same mean-plus-uniform-tail estimate bounds the maximum of the
outer-labelled radius below the minimum of the inner-labelled radius.
Thus the endpoint reversed nesting is strict with positive geometric
separation. Reversed labels do not make either material illegal.
The interpolating shape path cannot preserve the original ordering;
C does not claim that it does.

If the endpoint far fields were equal, the smaller-material total
field would vanish on the two complete boundaries. Its restriction
to their annulus A would be in H1_0(A) and satisfy
\[
 \int_A|\nabla U|^2=\int_A|U|^2.
 \tag{7.2}
\]
Both materials lie in B_(3a). Zero extension to the square of side
6a, followed by the one-coordinate fundamental theorem of calculus,
gives
\[
 \int|U|^2\le36a^2\int|\partial_1U|^2
             \le36a^2\int|\nabla U|^2.                    \tag{7.3}
\]
Density justifies the inequality for the zero extension. Since
36a²<1, U vanishes in A. Unique continuation in the smaller
material's connected exterior contradicts its unit plane plus
outgoing asymptotic. Therefore the nonlinear endpoint far fields
are different. This is a direct proof, not an estimate of a
possibly overlooked quadratic term.

No extra physical illumination, free source, hidden-fluid deletion,
or mode removal is involved. The exact C001 differentiability
argument supplies the derivative at the base; (7.2)–(7.3) independently
decide the nonlinear endpoint. It is not necessary to assert that the
full step lies in C001's unspecified small remainder ball.

## 8. Findings, repair boundary and next useful input

The normalized-coordinate versions of both C002 scoped claims have
been reconstructed with their full real spaces, all modes and stated
numerical envelopes. No essential constant or function-space gap was
found. The first literal defect is the “physical derivative” wording
after C(2.2); the separate post-first-freeze correction gives its exact
units and does not change either operator.

C002's ancillary erratum E1 is also correct directly from its stated
field: differentiating r_plus and r_minus contributes two terms joined
by a plus, and differentiating 1/H0(a) contributes the displayed second
term with the opposite prefactor sign. This source-parameter derivative
is not used as a physical shape response in either operator theorem.

All other displayed refinements above are expansions of C's existing
inequalities for checking, not altered hypotheses, constants or a new
replacement proof route. They are participating review evidence, not
fresh terminal acceptance.

For a later larger actual trial, the concrete reusable input is
equation (1.9) with the genuine qplus and the full outgoing transfer.
One must recompute both the actual scalar phase operator and its actual
rhs there. Neither the tiny-radius estimates nor coordinator 006/009's
different a=1,b=4 diagnostics establish those bounds.
At a noncircular iterate, a radial-coordinate derivative also needs the
actual normal/tangential transport; the circular-base formulas here
do not license omitting it. R002 was not needed or read for this check.

The first terminal arrow remains: a new seed outside the size exclusion,
with a complete real correction and nonlinear root certificate in a
region protected from material coincidence. C002 does not pay it, and
the computed endpoints explicitly do not satisfy it.

Reproduction consists of the exact series, algebra and norm calculations
in §§1–7. There is no floating-point computation or finite-mode
experiment to reproduce. Hash/JSON/preservation checks are administrative
only. No whole-problem verifier was called.
