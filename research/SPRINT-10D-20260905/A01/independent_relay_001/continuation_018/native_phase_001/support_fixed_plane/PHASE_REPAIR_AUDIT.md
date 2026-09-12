# Independent bounded audit of the different-phase repair

Terminal verdict: `CHECKPOINT`.

RH_MODE=RETHLAS_ONLY; required model gpt-6-astra/ultra; effective backend identity UNVERIFIED. This is a reused bounded author-side support task, not the final nonauthor audit. No new agent, model session, verifier call, installation, or control-state edit occurred. Only this markdown file was newly written by this follow-up; actual native memory contains the source/tool output and reasoning. The original obstacle problem remains unresolved.

## Audit conclusion and exact scope

The proposed coefficients do define a genuine infinite outgoing series S on all of R^3\{0}. The total field W=p_d+S has exactly coefficient-one incident plane wave, is real-valued on the complete sphere r=1/(2k), and is purely imaginary on the complete sphere r=1/k. The series converges with all derivatives on every compact annulus and satisfies the uniform three-dimensional Sommerfeld condition for S. Both sphere traces are provably nonzero.

Thus changing the two allowed trace phases removes this particular full-series obstruction. This is an auxiliary phase construction, not two zero boundaries, not a sound-soft obstacle counterpair, and not a proof that a common nodal deformation exists. The total field W itself is not asserted to satisfy Sommerfeld; that condition applies to S=W-p_d.

## Statement under audit

Keep the input's exact k>0 and d in S^2, write r=|x| and mu=(x/r)·d, and put t=kr. Set a=1/(2k), b=1/k. For ell=0,1,... write

\[
A_\ell=(2\ell+1)i^\ell=\alpha_\ell+i\beta_\ell,
\quad j_a=j_\ell(1/2),\ n_a=y_\ell(1/2),
\quad j_b=j_\ell(1),\ n_b=y_\ell(1).
\]

The j and y notation denotes the real spherical Bessel and Neumann functions at positive real arguments. Define

\[
D_\ell=n_an_b+j_aj_b,
\quad
x_\ell=\frac{-\beta_\ell j_an_b-\alpha_\ell j_aj_b}{D_\ell},
\quad
y_\ell^{\rm coeff}=\frac{\alpha_\ell n_aj_b-\beta_\ell j_aj_b}{D_\ell},
\quad c_\ell=x_\ell+i y_\ell^{\rm coeff}.
\tag{1}
\]

The superscript distinguishes the imaginary coefficient from the Neumann function y_ell. The proposed field is

\[
S(x)=\sum_{\ell=0}^{\infty}c_\ell h_\ell^{(1)}(kr)P_\ell(\mu),
\qquad W(x)=e^{ikx\cdot d}+S(x).
\tag{2}
\]

The claims proved below concern (1)-(2) exactly, for all orders, without truncating modes.

## Exact formulas and primary-source context

The actual native theorem search queried spherical-Bessel order bounds and the finite spherical-Hankel polynomial. It returned, among other items, Proposition 1 of arXiv:1611.00304, *Regularity results for transmission problems with sign-changing coefficients: a modal approach*. That asymptotic proposition was not imported or used. The proof below instead uses exact identities from the public NIST DLMF and elementary estimates, avoiding an unproved uniform remainder assertion.

The following primary pages, including their local derivation notes, were actually fetched and read. Their complete returned contents were preserved in native memory under tag `support_fixed_plane_phase_repair`.

1. `paper_id=NIST-DLMF-Ch10`, `theorem_id=10.53.1`, arXiv id not applicable: for integer ell>=0,

\[
j_\ell(t)=t^\ell\sum_{m=0}^{\infty}
\frac{(-t^2/2)^m}{m!(2\ell+2m+1)!!}.
\tag{3}
\]

The DLMF derivation note obtains this by inserting the ordinary-Bessel power series into its spherical-Bessel definition. The neighboring Neumann series 10.53.2 was also read but is not needed for the lower bound below. Source: https://dlmf.nist.gov/10.53.

2. `paper_id=NIST-DLMF-Ch10`, `theorem_id=10.49.5`, arXiv id not applicable:

\[
y_0(t)=-\cos(t)/t,\qquad
y_1(t)=-\cos(t)/t^2-\sin(t)/t.
\tag{4}
\]

3. `paper_id=NIST-DLMF-Ch10`, `theorem_id=10.51.1`, arXiv id not applicable: for any spherical Bessel function f and ell>=1,

\[
f_{\ell+1}(t)=\frac{2\ell+1}{t}f_\ell(t)-f_{\ell-1}(t),\quad t\ne0.
\tag{5}
\]

The DLMF derivation note combines the ordinary-Bessel three-term recurrence with the spherical definitions. For the uses here, it can also be checked directly from (3) and the explicit initial values in (4). Source: https://dlmf.nist.gov/10.51.

4. `paper_id=NIST-DLMF-Ch10`, `theorem_id=10.49.1 and 10.49.6`, arXiv id not applicable: for integer ell>=0 and t!=0,

\[
h_\ell^{(1)}(t)=\frac{(-i)^{\ell+1}e^{it}}t
\sum_{m=0}^{\ell}i^m B_{\ell m}t^{-m},
\quad
B_{\ell m}=\frac{(\ell+m)!}{2^m m!(\ell-m)!}.
\tag{6}
\]

The source explains that the half-integer Hankel asymptotic polynomial terminates and is exact. No asymptotic uniformity in ell is inferred from that statement. Alternatively (6) follows by induction from h_0=-ie^{it}/t, h_1=-e^{it}(1+i/t)/t and recurrence (5); the coefficient formula satisfies that recurrence. Source for (4) and (6): https://dlmf.nist.gov/10.49.

5. `paper_id=NIST-DLMF-Ch10`, `theorem_id=10.60.7`, arXiv id not applicable:

\[
e^{it\mu}=\sum_{\ell=0}^{\infty}(2\ell+1)i^\ell j_\ell(t)P_\ell(\mu),
\quad t\in\mathbb R,\ -1\le\mu\le1.
\tag{7}
\]

This is the Rayleigh plane-wave expansion, read at https://dlmf.nist.gov/10.60. One direct derivation computes each Legendre coefficient by integrating exp(it mu) against Rodrigues' formula for P_ell and integrating by parts ell times; the resulting integral is 2i^ell j_ell(t), which can be checked termwise using (3). This proves the coefficient normalization in (7). Series (3) yields absolute convergence on bounded t sets, so the Legendre expansion agrees pointwise with the plane wave.

All arguments below have real positive t, integral ell, and h^(1)=j+i y with the exp(+it) outgoing convention. No large-order theorem from a different dimension, complex branch, or transmission setting is substituted.

## 1. No denominator vanishes

Let c_*=cos(1)>0. For 0<t<=1, the absolute ratio of successive terms of (3), after extracting t^ell, is

\[
\frac{t^2}{2(m+1)(2\ell+2m+3)}\le\frac16.
\]

The alternating-series estimate gives

\[
0<\frac{t^\ell}{(2\ell+1)!!}
\left(1-\frac{t^2}{2(2\ell+3)}\right)
\le j_\ell(t)\le\frac{t^\ell}{(2\ell+1)!!}.
\tag{8}
\]

For a useful elementary lower bound on -y_ell, put f_ell(t)=-y_ell(t). Equations (4) show f_0>0, f_1>0 and

\[
\frac{f_1}{f_0}=\frac1t+\tan t\ge\frac1t.
\]

If f_ell/f_(ell-1)>=ell/t, then (5) gives

\[
\frac{f_{\ell+1}}{f_\ell}
=\frac{2\ell+1}{t}-\frac{f_{\ell-1}}{f_\ell}
\ge\frac{2\ell+1}{t}-\frac t\ell
\ge\frac{\ell+1}{t}>0,
\]

because ell>=1>=t. Induction therefore proves, including ell=0,

\[
-y_\ell(t)=f_\ell(t)\ge\ell!t^{-\ell}f_0(t)
\ge c_*\ell!t^{-\ell-1}>0.
\tag{9}
\]

In particular j_a,j_b>0 and n_a,n_b<0 at all orders. Hence D_ell=n_an_b+j_aj_b>0 exactly. No numerical determinant threshold or omitted exceptional mode is involved.

## 2. Exact phase equations at every order

Write Z_ell(t)=A_ell j_ell(t)+c_ell h_ell^(1)(t). Since h=j+i n,

\[
\operatorname{Im}Z_\ell(1/2)=\beta_\ell j_a+x_\ell n_a+y_\ell^{\rm coeff}j_a,
\]

\[
\operatorname{Re}Z_\ell(1)=\alpha_\ell j_b+x_\ell j_b-y_\ell^{\rm coeff}n_b.
\]

Thus the required real 2-by-2 system is

\[
\begin{pmatrix}n_a&j_a\\j_b&-n_b\end{pmatrix}
\begin{pmatrix}x_\ell\\y_\ell^{\rm coeff}\end{pmatrix}
=\begin{pmatrix}-\beta_\ell j_a\\-\alpha_\ell j_b\end{pmatrix}.
\tag{10}
\]

Its determinant is -D_ell; Cramer's rule gives precisely (1), including both signs. Hence Im Z_ell(1/2)=0 and Re Z_ell(1)=0 for every ell.

## 3. An all-order coefficient bound

Set R_a=j_a/(-n_a)>0 and R_b=j_b/(-n_b)>0. Equations (1) become

\[
x_\ell=\frac{\beta_\ell R_a-\alpha_\ell R_aR_b}{1+R_aR_b},
\qquad
y_\ell^{\rm coeff}=\frac{-\alpha_\ell R_b-\beta_\ell R_aR_b}{1+R_aR_b}.
\]

From (8)-(9),

\[
0<R_a,R_b\le\epsilon_\ell
:=\frac1{c_*\ell!(2\ell+1)!!}\le c_*^{-1}.
\]

Since |alpha_ell|,|beta_ell|<=2ell+1,

\[
|c_\ell|\le(2\ell+1)(2\epsilon_\ell+2\epsilon_\ell^2)
\le\boxed{\frac C{\ell!(2\ell-1)!!}},
\quad C=2c_*^{-1}+2c_*^{-2}.
\tag{11}
\]

The convention (-1)!!=1 includes ell=0. This bound is weaker than the sharp Bessel order asymptotics but already strong enough for convergence at every r>0.

## 4. Full convergence on every compact annulus

In (6), B_(ell,ell)=(2ell-1)!!. For 0<=s<=ell, exact factorial cancellation gives

\[
\frac{B_{\ell,\ell-s}}{B_{\ell\ell}}
=\frac1{s!}\prod_{j=0}^{s-1}\frac{2(\ell-j)}{2\ell-j}
\le\frac1{s!}.
\tag{12}
\]

The empty product is one. Consequently for every t>0,

\[
\sum_{m=0}^{\ell}B_{\ell m}t^{-m}
\le(2\ell-1)!!t^{-\ell}\sum_{s=0}^{\ell}\frac{t^s}{s!}
\le e^t(2\ell-1)!!t^{-\ell},
\]

and

\[
|h_\ell^{(1)}(t)|\le e^t(2\ell-1)!!t^{-\ell-1}.
\tag{13}
\]

On an arbitrary fixed annulus 0<rho<=t<=T, (11)-(13) give

\[
|c_\ell h_\ell^{(1)}(t)|\le\frac{Ce^T}{\rho}\frac{\rho^{-\ell}}{\ell!}.
\tag{14}
\]

For completeness, angular differentiation does not invalidate this estimate. Rodrigues' polynomial formula bounds the sum of absolute coefficients of P_ell by 4^ell: expand (mu^2-1)^ell before ell differentiations, then use binom(2j,ell)<=4^ell. Any fixed number q of mu derivatives adds at most ell^q. Composing with smooth coordinate charts on the sphere introduces only a fixed polynomial factor in ell and fixed chart constants. Any fixed number of t derivatives of the finite polynomial (6) adds at most a fixed polynomial factor in ell on rho<=t<=T. Therefore every differentiated term is bounded by

\[
C_{q,\rho,T}\frac{(1+\ell)^{N_q}(4/\rho)^\ell}{\ell!},
\]

which is summable by its ratio. Thus (2) converges with all derivatives locally on R^3\{0}. Every summand satisfies Helmholtz, and termwise differentiation proves (Delta+k^2)S=0 there. Together with (7) and (10), uniform convergence on both spheres proves the exact full phase traces asserted above.

No assertion is made that the puncture at the origin is removable, or that S is the potential of a distribution supported at a point. An infinite outgoing series can have a more singular puncture. The construction only needs, and proves, a smooth Helmholtz field at every positive radius.

## 5. Uniform Sommerfeld condition for the full sum

Write

\[
Q_\ell(t)=(-i)^{\ell+1}\sum_{m=0}^{\ell}i^mB_{\ell m}t^{-m},
\qquad h_\ell^{(1)}(t)=e^{it}Q_\ell(t)/t.
\]

For t>=1, (12) at t=1 yields

\[
|Q_\ell(t)|\le e(2\ell-1)!!,
\qquad
|Q'_\ell(t)|\le\frac{e\ell(2\ell-1)!!}{t^2}.
\]

It follows that

\[
t|(\partial_t-i)h_\ell^{(1)}(t)|
=|Q'_\ell(t)-Q_\ell(t)/t|
\le\frac{e(\ell+1)(2\ell-1)!!}{t}.
\]

Using the crude |P_ell|<=4^ell bound and (11), the full sum satisfies

\[
\sup_{\widehat x}|t(\partial_t-i)S|
\le\frac{Ce}{t}\sum_{\ell=0}^{\infty}\frac{(\ell+1)4^\ell}{\ell!}
=\frac{5Ce^5}{t}\longrightarrow0.
\tag{15}
\]

Since t=kr, t(partial_t-i)=r(partial_r-ik), (15) is the required three-dimensional uniform Sommerfeld condition. Similarly |S|<=Ce^5/t for t>=1.

Indeed the full far-field expansion is also controlled. The terms of Q_ell with m>=1 are bounded by e(2ell-1)!!/t. Hence uniformly in direction,

\[
t e^{-it}S\longrightarrow
F(\widehat x):=\sum_{\ell=0}^{\infty}(-i)^{\ell+1}c_\ell P_\ell(\widehat x\cdot d),
\]

with error at most Ce^5/t. Thus S=e^(ikr)F/(kr)+O(r^-2), and in the normalization e^(ikr)S^infinity/r the far field is F/k. This is a true outgoing full sum, not merely a sequence of outgoing finite truncations.

## 6. Exact hostile check: neither sphere is a zero wall

For ell=0, alpha_0=1, beta_0=0. Let

\[
K=j_0(1/2)y_0(1)-y_0(1/2)j_0(1)
=2\sin(1/2)>0.
\]

Substitution into (1) gives the nonzero zeroth trace coefficients

\[
\operatorname{Re}Z_0(1/2)=\frac{n_aK}{D_0}<0,
\qquad
\operatorname{Im}Z_0(1)=-\frac{j_bK}{D_0}<0.
\tag{16}
\]

They are the spherical means of the respective traces, since all positive-order Legendre polynomials have zero spherical mean. Therefore W is not identically zero on either sphere. This is an exact obstruction to treating these very spheres as physical sound-soft boundaries, even though both phase constraints hold everywhere.

## Executed exact arithmetic and reproducibility

The installed Python interpreter was executed through stdin with the following standard-library program. It created no extra file. Raw stdout and the tool exit status were persisted in native memory.

```python
from fractions import Fraction
from math import factorial
import json
checks = 0
for ell in range(41):
    top = Fraction(factorial(2*ell), 2**ell * factorial(ell))
    for s in range(ell+1):
        m = ell-s
        coefficient = Fraction(factorial(ell+m),
                               2**m * factorial(m) * factorial(ell-m))
        ratio = coefficient/top
        product = Fraction(1, factorial(s))
        for j in range(s):
            product *= Fraction(2*(ell-j), 2*ell-j)
        assert ratio == product
        assert ratio <= Fraction(1, factorial(s))
        checks += 1
print(json.dumps({'scope':'exact Hankel polynomial coefficient identity and bound',
                  'ell_range':[0,40], 'rational_checks':checks,
                  'all_assertions_passed':True}))
```

Actual output, exit code 0:

```json
{"scope": "exact Hankel polynomial coefficient identity and bound", "ell_range": [0, 40], "rational_checks": 861, "all_assertions_passed": true}
```

The execution checks the arithmetic in (12) on the displayed finite range. The symbolic product argument in (12), not the finite test, proves the all-order bound. No numerical PDE, floating-point residual, or observed convergence is used as an exact theorem.

## First unsupported implication and use by the lead

No unsupported step was found in the auxiliary existence claim after adding the explicit estimates and total/scattered-field distinction above. It remains an author-side proof candidate, with no independent verifier verdict claimed here.

**First open arrow:** convert this exact two-phase construction into a coefficient-one plane-wave field with two distinct complete smooth sound-soft zero boundaries, while preserving the full infinite outgoing series and admissible connected exteriors.

Equations (16) show that the present construction does not already accomplish that conversion. Any proof of impossibility based solely on a common phase on both spheres must account for the fact that different prescribed phases can be realized by a convergent full outgoing field; conversely, this phase freedom supplies no justified geometric deformation to joint zero walls.
