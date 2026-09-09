# Bounded physical sphere attack

Terminal verdict for this helper assignment: **CHECKPOINT**.

RH_MODE = RETHLAS_ONLY. Allowed history: current input, root task packet,
fresh helper work, and public primary sources. Requested model/effort:
gpt-6-astra / ultra; effective backend unverified. This is author-side research
assistance, not independent verification. No proof verifier was invoked.

The helper read `AGENTS.md` and `data/relay001/continuation_014.md` in full.
No other task's memory, proof, or result was inspected. The initial reference
directory contained no supported reference files.

## Outcome and scope

The physical sound-soft sphere did not produce the requested diagnostic
counterexample. Exact multipole formulas reduce its boundary-zero and
near-boundary current questions to one absolutely convergent Legendre series.
A complete analytic estimate below proves that its normal derivative is
nowhere zero whenever \(0<kR\leq1/4\). No claim is made about all sphere sizes,
all exterior points, or arbitrary smooth obstacles.

Finite double-precision samples found no boundary zero and no negative axial
current. Those samples have no rounding or truncation certificate and provide
neither an exact theorem nor a numerical certificate.

The first unresolved implication for this bounded attack is:

> Does the full physical sphere series, for some \(a>0\), produce either
> \(q_a(\mu)=0\) at a boundary angle, or negative axial current at an exterior
> point?

The boundary-zero branch would require \(a>1/4\) by the theorem below;
the current branch has not been ruled out even for small spheres.
This is a single disjunctive diagnostic task. The original uniqueness versus
exact-counterpair alternative remains wholly unresolved by this report.

## Definitions and hypotheses

Fix the original \(k>0\) and \(d\in S^2\). Let \(D=B_R(0)\), where \(R>0\),
and let \(U=e^{ikx\cdot d}+u^s\) be its physical sound-soft total field.
Set

\[
 a=kR,\qquad s=k|x|,\qquad \mu=\frac{x\cdot d}{|x|}.
\]

The outward obstacle normal is radial. Write

\[
 q(\mu)=\partial_r U(R,\mu),\qquad
 J=\operatorname{Im}(\overline U\nabla U),\qquad J_d=J\cdot d.
\]

The obstacle is bounded, open, real analytic (hence smooth), and has connected
exterior. The incidence has coefficient exactly one. The scattered field
below is outgoing. These are genuine examples in the original physical class;
the smallness condition is explicitly an extra condition for the local bound.
No coordinate transformation or change of incident amplitude is needed.

## Elementary dependencies and public source grounding

The formulas use \(P_n\), the Legendre polynomial with \(P_n(1)=1\), the
spherical Bessel functions \(j_n,y_n\), and the outgoing spherical Hankel
function \(h_n=j_n+i y_n\). All arguments used in estimates are positive real.

Public primary reference: NIST Digital Library of Mathematical Functions,
Chapter 10. This is an online mathematical reference, not an arXiv research
paper: `paper_id = NIST-DLMF`, `arXiv_id = not applicable`.

The exact imported identities are:

1. `theorem_id = equation 10.49.6`, together with 10.49.1:
   \[
   h_n(s)=e^{is}\sum_{m=0}^{n}i^{m-n-1}
       \frac{(n+m)!}{2^m m!(n-m)!s^{m+1}},\qquad n\geq0,
   \]
   for nonzero \(s\). Source: <https://dlmf.nist.gov/10.49.E6>.
2. `theorem_id = equation 10.50.1`:
   \[
   j_n(s)y_n'(s)-j_n'(s)y_n(s)=s^{-2}.
   \]
   Source: <https://dlmf.nist.gov/10.50.E1>. Consequently
   \(j_nh_n'-j_n'h_n=i/s^2\).
3. `theorem_id = equation 10.60.7`:
   \[
   e^{is\mu}=\sum_{n=0}^{\infty}(2n+1)i^n j_n(s)P_n(\mu),
   \qquad s\in\mathbb R,\quad -1\leq\mu\leq1.
   \]
   Source: <https://dlmf.nist.gov/10.60.E7>.

Here a prime on a Bessel function differentiates its scalar argument, not
physical radius. The \(h_n^{(1)}\) convention is outgoing for the problem's
Sommerfeld sign. The finite Hankel formula directly gives that convention.
The Wronskian can also be obtained from the radial ODE, its \(n=0\) values,
and the recurrence. The plane-wave identity follows by projecting onto
Legendre polynomials and using Rodrigues' formula. Thus none of these
identities introduces an obstacle uniqueness theorem or a hidden hypothesis.
The magnitude identity used below is derived here from the radial ODE;
it agrees with DLMF 10.49.17--18 but is not taken on trust from a paper.

The theorem-search query was:
“For a sound-soft spherical obstacle in three dimensions with one incident
plane wave, the total-field normal derivative has a zero or the axial
probability/acoustic current Im\(conjugate(u) partial_z u\) becomes negative.”
Its six results did not settle this diagnostic. In particular, a polyhedral
physical-optics approximation was not substituted for an exact sphere theorem.
The fallback web search located the DLMF identities above. No research-paper
theorem was imported and no literature-download requirement was triggered.

# Lemma: Exact Hankel magnitude bound

## Statement

For every integer \(n\geq0\) and every real \(s>0\), with \((-1)!!=1\),

\[
 |h_n(s)|^2=s^{-2}\sum_{m=0}^{n}
 \frac{(2m)!(n+m)!}{4^m(m!)^2(n-m)!}\,s^{-2m},
 \qquad
 |h_n(s)|\geq\frac{(2n-1)!!}{s^{n+1}}.
 \tag{3}
\]

## Proof

Put \(w(s)=s h_n(s)\) and \(L=n(n+1)\). The radial ODE becomes
\(w''+(1-L/s^2)w=0\). For real \(s>0\), \(v=|w|^2\) satisfies

\[
 v'''+4(1-L/s^2)v'+4L s^{-3}v=0.
\]

The finite Hankel formula implies that \(v\) is a finite polynomial in
\(s^{-2}\), with constant coefficient one. Odd inverse powers cancel
between conjugate terms. Write \(v=\sum_{m=0}^{n}c_m s^{-2m}\).
Equating coefficients in the displayed ODE yields

\[
 c_0=1,\qquad
 c_{m+1}=\frac{(2m+1)(n-m)(n+m+1)}{2(m+1)}c_m.
\]

Induction gives the coefficients in (3). They are nonnegative, and the
highest coefficient is
\(c_n=[(2n)!/(2^n n!)]^2=[(2n-1)!!]^2\).
Keeping that one term gives the lower bound. This calculation is independent
of the scattering series and proves the bound used in its convergence check.

# Lemma: Exact sphere field and normal derivative

## Statement

Under the definitions above,

\[
 U(r,\mu)=\sum_{n=0}^{\infty}(2n+1)i^n
 \left[j_n(kr)-\frac{j_n(a)}{h_n(a)}h_n(kr)\right]P_n(\mu),
 \tag{1}
\]

and

\[
 q(\mu)=-\frac{ik}{a^2}\sum_{n=0}^{\infty}
       \frac{(2n+1)i^n}{h_n(a)}P_n(\mu).
 \tag{2}
\]

The normal-derivative series converges absolutely, uniformly in
\(\mu\in[-1,1]\), together with each fixed angular derivative.

## Proof

The separated radial equation is
\(s^2f''+2sf'+(s^2-n(n+1))f=0\).
The regular incident mode is \(j_n\) and the outgoing scattered mode is
\(h_n\). Since the Wronskian forbids \(j_n(a)=y_n(a)=0\), \(h_n(a)\ne0\).
The Dirichlet boundary value selects the coefficient
\(-j_n(a)/h_n(a)\), giving (1). Each mode vanishes at \(r=R\).
The scattered series is outgoing, and therefore this is the physical
solution by uniqueness of exterior Dirichlet scattering.

For explicit convergence bounds, Rodrigues' formula followed by integration
by parts gives

\[
 j_n(s)=\frac{s^n}{2^{n+1}n!}\int_{-1}^{1}e^{ist}(1-t^2)^n\,dt,
 \qquad |j_n(s)|\leq\frac{s^n}{(2n+1)!!}.
\]

The finite Hankel formula bounds its modulus by
\(e^s(2n-1)!!/s^{n+1}\): after dividing its coefficients by its leading
coefficient, the coefficient \(j\) places below the leading term is at most
(1/j!). Combined with the lower bound for \(|h_n(a)|\) proved in the preceding
lemma, these estimates give normally convergent scattered series, with
derivatives, on each compact annulus \(R\leq r\leq M\).
They also justify the radiation condition: for \(s\geq s_0>a\), bound each
inverse-power polynomial in \(s h_n(s)e^{-is}\) by its value with all
coefficients made positive at \(s_0\). The preceding coefficient estimates
give a summable bound after multiplication by the scattering coefficients,
also after differentiating the inverse-power polynomial. Dominated
convergence then gives the outgoing \(e^{is}/s\) expansion and its derivative.

Differentiating (1) at \(r=R\), the radial factor is

\[
 k\left(j_n'(a)-\frac{j_n(a)h_n'(a)}{h_n(a)}\right)
 =-\frac{ik}{a^2h_n(a)}.
\]

This proves (2). The lower bound in the preceding lemma majorizes the \(n\)th
term by \(k(2n+1)a^{n-1}/(2n-1)!!\). The resulting series converges for
each fixed \(a>0\); any fixed angular derivative only adds a polynomial
factor in \(n\). This proves the stated convergence. The preceding magnitude lemma is independent of this scattering representation.

# Lemma: Boundary current expansion

## Statement

Define \(Q(\mu)=\operatorname{Im}(\overline{q(\mu)}q_\mu(\mu))\).
For fixed \(-1<\mu<1\) and outward radial distance \(t=r-R\downarrow0\),

\[
 J_d(R+t,\mu)=\frac{t^2}{R}(1-\mu^2)Q(\mu)+O(t^3).
 \tag{4}
\]

At either pole \(\mu=\pm1\),

\[
 J_d(R+t,\mu)=\frac{2t^3}{3R^2}Q(\mu)+O(t^4).
 \tag{5}
\]

In particular, a strictly negative value of \(Q\) would rigorously force
negative axial current at nearby exterior points of this physical sphere.

## Proof

Because \(U=0\) on the sphere, its angular derivatives there vanish.
The Helmholtz equation and its radial derivative give

\[
 U_{rr}(R)=-2q/R,\qquad
 U_{rrr}(R)=(6/R^2-k^2)q-R^{-2}\Delta_{S^2}q.
\]

Taylor expansion therefore yields

\[
 \operatorname{Im}(\overline U U_r)
 =-\frac{t^3}{3R^2}\operatorname{Im}(\overline q\Delta_{S^2}q)+O(t^4),
\]

and

\[
 \operatorname{Im}(\overline U\nabla_{S^2}U)
 =t^2\operatorname{Im}(\overline q\nabla_{S^2}q)+O(t^3).
\]

The axial derivative is
\(\partial_d=\mu\partial_r+(1-\mu^2)r^{-1}\partial_\mu\),
which proves (4). At a pole, the second term vanishes and
\(\Delta_{S^2}q=-2\mu q_\mu\), proving (5).
These formulas do not assert that \(Q\geq0\).

# Theorem: Explicit small-sphere normal-derivative lower bound

## Statement

For the coefficient-one incident field \(e^{ikx\cdot d}\), fixed \(k>0\),
and the physical sound-soft obstacle \(B_R(0)\subset\mathbb R^3\), if
\(0<kR\leq1/4\), then

\[
 |\partial_\nu U(R\omega)|\geq\frac{4}{31R}>0
 \qquad\text{for every }\omega\in S^2.
 \tag{6}
\]

## Proof

Put \(a=kR\). The \(n=0\) term of (2) is exactly
\(q_0=k e^{-ia}/a\). Since \(|P_n(\mu)|\leq1\), (3) gives

\[
 \frac{|q-q_0|}{k/a}
 \leq\sum_{n=1}^{\infty}b_n,
 \qquad b_n=\frac{(2n+1)a^n}{(2n-1)!!}.
\]

Here \(b_1=3a\), and for every \(n\geq1\),

\[
 \frac{b_{n+1}}{b_n}
 =a\frac{2n+3}{(2n+1)^2}\leq\frac{5a}{9}.
\]

Consequently

\[
 \sum_{n=1}^{\infty}b_n\leq\frac{3a}{1-5a/9}
 \leq\frac{27}{31}
 \qquad(0<a\leq1/4).
\]

The reverse triangle inequality now gives
\(|q|\geq(k/a)(1-27/31)=4/(31R)\), as claimed.
No floating-point statement enters this proof.

## Computation and reproducibility

The source `helper/sphere_scan.py` uses only Python standard-library
arithmetic, `math`, and `cmath`. It implements upward spherical Hankel
recurrence, a downward recurrence normalized by the elementary \(j_0,j_1\)
values for the incident coefficients, Legendre recurrence and its derivative,
and the exact formulas above truncated at
\(N=\lfloor a+12a^{1/3}+35\rfloor\).

Its boundary scan used \(a=0.2,0.4,\ldots,100\), with
\(\mu=-1,-0.995,\ldots,1\). Its exterior scan used
\(a=0.5,1,\ldots,50\), \(s-a=0.1,0.2,\ldots,10\), and
\(\mu=-1,-0.98,\ldots,1\). It uses dimensionless \(k=1\); for the original
fixed \(k\), the tested sphere has radius (a/k), and axial current is
multiplied by the positive factor \(k\), so this normalization preserves its
sign and coefficient-one incidence.

The boundary samples had positive computed \(Q\); their minimum computed
value was approximately \(4.28059\times10^{-7}\). The smallest sampled
computed \(|q|\) was approximately \(2.14444\times10^{-5}\). The exterior
samples had positive computed axial current, with the smallest approximately
\(5.74016\times10^{-11}\). The latter small value is particularly unsuitable
for interpretation without a rounding analysis. No sample establishes an
infinite-dimensional positivity theorem, and a missed zero or sign change
between samples is not excluded.

Run the two exploratory scans from this workspace in PowerShell:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_014/helper/sphere_scan.py
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_014/helper/sphere_scan.py field
```

The actual raw outputs are preserved in
`logs/relay001/continuation_014/helper/sphere_scan.log` and
`logs/relay001/continuation_014/helper/sphere_field_scan.log`.
The attempted imports of `scipy` and `mpmath` failed in the allowed installed
interpreter. No packages, runtimes, or replacement interpreters were installed.
Attempts to download the three DLMF equation TeX files returned HTTP 403.
The formulas were read on their public HTML pages through the web tool;
no unsuccessful download is represented as an available local source.

## Failed attack and handoff limitation

The attempted diagnostic was to force \(Q<0\), which by (4)--(5) would
immediately falsify pointwise axial-current monotonicity for a physical sphere.
The scan did not furnish such a point. A second finite scan directly searched
the exterior current and also failed to furnish one. This is missing
counterexample evidence, not proof that either sign claim holds.

The exact small-sphere theorem only excludes a boundary-zero counterexample
in the stated small subclass. It does not establish a phase lift in an
arbitrary bounded chamber, does not control winding around interior nodal
sets, and does not construct or exclude an isoscattering obstacle pair.
The root has separately reported a phase-lift route that does not require
pointwise current positivity or boundary-normal nonvanishing; that route was
not independently verified by this helper and is not a dependency here.
