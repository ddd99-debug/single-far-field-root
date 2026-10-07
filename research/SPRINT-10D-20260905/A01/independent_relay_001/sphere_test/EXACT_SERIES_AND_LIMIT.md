# Sphere series, rigorous tails, and the finite-multipole limit

RH_MODE = RETHLAS_ONLY. History visibility: original problem, continuation packet,
the selected current-physical-bridge source audit, and fresh work in this lane.
This is a scoped mathematical derivation, not a resolution of alternatives A/B.
No native verifier was run by this subagent.

## Definitions and source identities

Use dimensionless coordinates, so the wavenumber is one, the sphere radius is
`a>0`, incidence is exactly `exp(i r mu)`, and `mu` is the dot product of the
radial unit vector with the incident direction. Write `h_n=j_n+i y_n` for the
outgoing spherical Hankel function, `P_n` for the Legendre polynomial, and
`A_n=(2n-1)!!`, with `A_0=1`.

The following standard identities are used with integer `n>=0` and positive
real arguments. Their definitions and hypotheses coincide with these choices.
Source identifier for all: **NIST DLMF, Chapter 10**; no arXiv id applies.

1. DLMF 10.49.1 and 10.49.6:

   \[
   h_n(z)=e^{iz}\sum_{m=0}^n
       i^{m-n-1}\frac{(n+m)!}{2^m m!(n-m)!z^{m+1}}.
   \]

   <https://dlmf.nist.gov/10.49#E6>

2. DLMF 10.49.17--18:

   \[
   |h_n(a)|^2=\frac1{a^2}\sum_{m=0}^n
   \frac{(2m)!(n+m)!}{2^{2m}(m!)^2(n-m)!a^{2m}}.
   \]

   <https://dlmf.nist.gov/10.49#E18>

3. DLMF 10.50.1: `j_n(a)y_n'(a)-j_n'(a)y_n(a)=a^{-2}`.
   <https://dlmf.nist.gov/10.50#E1>

4. DLMF 10.54.1, after `t=cos(theta)` and using parity:

   \[
   j_n(a)=\frac{a^n}{2^{n+1}n!}
      \int_{-1}^1e^{iat}(1-t^2)^n\,dt.
   \]

   <https://dlmf.nist.gov/10.54#E1>

5. DLMF 10.60.7:

   \[
   e^{ir\mu}=\sum_{n=0}^{\infty}(2n+1)i^nj_n(r)P_n(\mu),
   \qquad -1\leq\mu\leq1.
   \]

   <https://dlmf.nist.gov/10.60#E7>

The finite Hankel formula can also be verified directly from `h_0=-i e^{iz}/z`,
`h_1=-e^{iz}(1+i/z)/z`, and the three-term spherical recurrence. For an
independent check on the positivity in identity 2, let `f=a h_n(a)` and
`L=n(n+1)`. Then `f''+(1-L/a^2)f=0`. A product of two solutions of
`f''+Qf=0` satisfies `M'''+4QM'+2Q'M=0`. Apply this to `M=|f|^2`, which is a
finite Laurent polynomial by identity 1, with leading constant 1. The coefficient
recursion is

\[
C_m=\frac{2m-1}{2m}(n+m)(n-m+1)C_{m-1},\qquad C_0=1.
\]

This gives precisely identity 2 and the vanishing of coefficients after `m=n`.

## Lemma: explicit estimates

For `a>0`, `r>0`, and `n>=0`,

\[
 |h_n(a)|\geq A_n a^{-n-1},\qquad
 |j_n(a)|\leq\frac{a^n}{(2n+1)!!},\qquad
 |h_n(r)|\leq e^r A_n r^{-n-1}.
\]

The first inequality keeps the highest positive term of identity 2. For the
second, take the absolute value in identity 4 and evaluate the beta integral:

\[
\int_{-1}^1(1-t^2)^n\,dt
=\frac{2^{2n+1}(n!)^2}{(2n+1)!}.
\]

For the third, put `m=n-j` in identity 1. The ratio of its coefficient to `A_n`
is

\[
 \frac{2^j n!(2n-j)!}{(n-j)!j!(2n)!}
 =\frac1{j!}\prod_{\ell=0}^{j-1}\frac{2(n-\ell)}{2n-\ell}
 \leq\frac1{j!}.
\]

Taking absolute values and summing the exponential majorant proves the result.
All inequalities are exact; the estimates do not depend on a scan.

## Lemma: full physical sphere series and smooth punctured continuation

Define

\[
 U(r,\mu)=e^{ir\mu}
 -\sum_{n=0}^{\infty}(2n+1)i^n
       \frac{j_n(a)}{h_n(a)}h_n(r)P_n(\mu),\qquad r>0.
\]

The sum converges in `C^infinity` on each compact subset of `R^3\{0}`. On
`r>=a` it is the coefficient-one physical sound-soft sphere field, and it
vanishes exactly on the entire sphere `r=a`.

For the convergence proof, `|P_n(mu)|<=1`, and on any annulus `r0<=r<=R`, the
absolute value of its nth scattered summand is at most

\[
 B_n=\frac{e^R a^{2n+1}}{r_0^{n+1}(2n-1)!!},
 \qquad \frac{B_{n+1}}{B_n}=\frac{a^2}{r_0(2n+1)}\longrightarrow0.
\]

This proves uniform convergence on every compact annulus. Each tail is a
Helmholtz solution. Interior derivative estimates give convergence of all
derivatives on smaller compact sets. This last step can be seen directly
without a scattering theorem: for a tail `v`, the function `e^t v(x)` is
harmonic in four variables, so the differentiated Poisson formula on a ball
bounds each derivative on a smaller ball by a constant times its sup norm on
the larger ball. The annular uniform bounds therefore imply `C^infinity`
convergence, including across `r=a`.

Each term solves Helmholtz away from 0. To check the outgoing condition for the
infinite sum, fix any `r0>0`. The positive coefficient sum in identity 1 gives,
for all `r>=r0`,

\[
 |h_n(r)|\leq\frac{e^{r_0}A_n}{r r_0^n},\qquad
 |r(\partial_r-i)h_n(r)|
 \leq\frac{(n+1)e^{r_0}A_n}{r r_0^n}.
\]

After multiplication by `(2n+1)|j_n(a)/h_n(a)|`, the resulting numerical
majorants are summable in `n`, even with the factor `n+1`. Thus the scattered
sum is `O(1/r)` and its Sommerfeld expression is `O(1/r)` uniformly in direction.
At `r=a`, identity 5 gives exact cancellation of the incident field. The usual
uniqueness of the outgoing exterior Dirichlet problem identifies this explicit
solution with the physical one specified by the original task.

Every finite truncation retains the same coefficient-one incident plane wave
and adds only finitely many outgoing spherical multipoles centered at 0.
Therefore, **if an independently established theorem rules out C1 nodal
surfaces for all those finite sums, that no-surface property cannot be passed
to the infinite physical series by compact smooth convergence alone**. The
limit constructed here has the nodal sphere. This conditional observation
does not itself prove the separate finite-sum rigidity theorem.

## Lemma: exact boundary derivative and usable tail bounds

Differentiating the full series at `r=a`, justified by the preceding convergence,
and applying identity 3 gives

\[
 q(a,\mu):=\partial_r U(a,\mu)
 =-\frac{i}{a^2}\sum_{n=0}^{\infty}
       \frac{(2n+1)i^nP_n(\mu)}{h_n(a)}.
\]

Put `s_n=h_n(a)/h_0(a)`, `c_n=(2n+1)i^n/s_n`, and

\[
 g(a,\mu)=a e^{ia}q(a,\mu)=\sum_{n=0}^{\infty}c_nP_n(\mu).
\]

These are exactly the coefficients used by the computation:
`s_0=1`, `s_1=1/a-i`, and `s_(n+1)=(2n+1)s_n/a-s_(n-1)`.
On `0<a<=A` set

\[
 b_n(A)=\frac{(2n+1)A^n}{(2n-1)!!}.
\]

Then `|c_n P_n(mu)|<=b_n(A)`. For truncation through `N`, let `M=N+1` and
`rho=A(2M+3)/(2M+1)^2<1`. Since successive ratios decrease in `n`,

\[
 |g-g_N|\leq \frac{b_M(A)}{1-\rho}.
\]

Explicit derivative majorants, for `a in [alpha,A]`, `alpha>0`, are available
as well. For `n>=1`, the positive modulus identity implies
`|h_(n-1)/h_n|<=1`, hence

\[
 |c_n'|\leq L_n b_n(A),\quad L_n=2+n/\alpha.
\]

Indeed `s_n'/s_n=h_(n-1)/h_n-n/a-i`. The differential equation
`s_n''+2i s_n'-n(n+1)s_n/a^2=0` then yields

\[
 |c_n''|\leq\left(2L_n^2+2L_n+\frac{n(n+1)}{\alpha^2}\right)b_n(A).
\]

The standard Legendre derivative identity
`P_n'=sum_{j=n-1,n-3,...}(2j+1)P_j` gives
`|P_n'|<=n(n+1)/2`; applying it once more gives
`|P_n''|<=(n-1)n(n+1)(n+2)/8`. Thus all first and second derivative tails
are bounded by the corresponding polynomial-in-`n` multiple of `b_n(A)`.
For example,

\[
 |\partial_a(g-g_N)|\leq b_M(A)
 \left[\frac{2+M/\alpha}{1-\rho}
       +\frac{\rho}{\alpha(1-\rho)^2}\right],
\]

\[
 |\partial_\mu(g-g_N)|\leq\frac{b_M(A)}2
 \left[\frac{M(M+1)}{1-\rho}
 +\frac{(2M+1)\rho}{(1-\rho)^2}
 +\frac{\rho(1+\rho)}{(1-\rho)^3}\right].
\]

These estimates can support a future two-variable interval root test. They
do not imply a root exists.

## Theorem: an exact small-radius exclusion

### Statement

For a sound-soft sphere with the coefficient-one incident plane wave, if
`0<a<=3/5` then its normal derivative never vanishes on the boundary. More
precisely,

\[
 |q(a,\mu)|\geq\frac1a
 \left(\frac5{\sqrt{34}}-\frac{75}{104}\right)>0,
 \qquad -1\leq\mu\leq1.
\]

### Proof

Retain degrees zero and one together:

\[
 c_0+c_1\mu=1+\frac{3ia\mu}{1-ia},\qquad
 |c_0+c_1\mu|^2
 =\frac{1+9a^2(\mu-1/3)^2}{1+a^2}
 \geq\frac1{1+a^2}.
\]

For degrees `n>=2`, the initial majorant is `b_2=5a^2/3` and all successive
ratios are at most `7a/25`. Therefore at `a<=3/5`,

\[
 \left|\sum_{n=2}^{\infty}c_nP_n(\mu)\right|
 \leq\frac{5a^2/3}{1-7a/25}\leq\frac{75}{104}.
\]

The first two terms have modulus at least `5/sqrt(34)`. The difference is
strictly positive, since `25*104^2>75^2*34`. Finally `|q|=|g|/a`.

For the fixed original wavenumber `k`, the physical sphere radius is `a/k`
and the physical normal derivative is `k q`. Rotating to the given direction
preserves coefficient one and all the displayed absolute-value inequalities.

## Scope and first open arrow

The small-radius theorem addresses spheres only. It does not exclude critical
circles for spheres at larger `a`, nor on general smooth obstacles. No root
existence theorem has been obtained. The first open arrow for the tested
sphere bridge is: **the physical coefficient-one sphere constraints at
`a>3/5` imply absence of simultaneous real/imaginary normal-derivative zeros
for `-1<mu<1`**. The scan has neither established nor refuted this implication.

The original alternatives A/B remain outside this result's coverage.
