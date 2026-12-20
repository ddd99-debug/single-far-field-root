# Does the full complex far field at one fixed unit plane determine every legal material?

## A continuous synthesis of the saddle responses, its compact outgoing wave, and a forbidden angular average

We use the same actual three-dimensional problem and FF4 normalization as in [axis-filter.md](axis-filter.md). Normalize lengths by $k$ to frequency one, $d=e_3$, $p=e^{iz}$ of coefficient one. A candidate with even azimuthal indices has the desired measurement symmetry if a nonsymmetric legal body actually scatters with this column. We try to obtain such a candidate from the nonlinear construction [saddle.md](saddle.md), §5, by allowing translation and rotation averaging. Importantly we synthesize the **far coefficients** and reconstruct their genuine three-dimensional outgoing solution. We do not glue the local sheets or pretend that their zero property survives averaging.

### 1. The elementary response and its forward singularity

In physical units write $a>0$ for the reciprocal double curvature parameter in (190), so $D(t)=1-t^2/a^2$. For large $a$ and any fixed $m\ge1$ take $s$ near $\pi m$ such that
\[
 \int_{-s/2}^{s/2} \frac{e^{2it}}{\sqrt{1-t^2/a^2}}\,dt=0,\qquad
       J(t)=\int_t^{t+i\infty}\frac{e^{2i v}}{\sqrt{1-v^2/a^2}}\,dv .
\]
The real, simple choice of $s$ follows from (189) or directly by the implicit function theorem at $1/a=0$. In these units the two-sheet model is $p(1-J(t)/J(-s/2))$. The denominator is pure imaginary since $J(0)$ is pure imaginary and the real part of the half interval integral vanishes. Write
\[
               J(-s/2)=i Q,\qquad q=a/Q.
\]
Here $Q=(-1)^m/2+O(a^{-2})$ by the decaying vertical integral and $s=\pi m+O(a^{-2})$. The uppercase $J(t)$ without a subscript denotes this primitive. $J_n$ denotes the Bessel function.

The inverse leaf coordinate is a root of
\[
             z=\frac{X_1^2}{4(t+a)}+\frac{X_2^2}{4(t-a)}-t.          \tag{202}
\]
For a fixed direction different from $e_3$ take the far root $t>a$ at $X=r\omega$, $r$ sufficiently large. Put $u=1-\omega_3$ and write $\phi$ for the azimuth. Direct expansion of (202) gives
\[
                t=ru/2-\tfrac a2(2-u)\cos(2\phi)+O(r^{-1}).
\]
To verify the constant, set $t=r u/2+c$. The order-zero terms on the right are $-2c/u-a(2-u)\cos(2\phi)/u$. At the negative pole use the limiting expression. The root is simple on this end by strict decrease in $t$. Continue the square root from the middle interval through the upper half-plane, so at large positive $t$ it is asymptotic to $-it/a$. The vertical integral is then
$J(t)=-a e^{2it}/(2t)+O(t^{-2})$ by exponential decay in the vertical variable. With rotation of the saddle by an angle $\alpha$ and translation through $b e_3$ (restoring the unit incident coefficient), the corresponding FF4 coefficient away from the forward pole is
\[
              \frac{-4\pi i q}{u}\,
                  e^{-ia(2-u)\cos(2\phi-2\alpha)} e^{i b u}.        \tag{203}
\]
The choice of the exterior root is a design choice. Formula (203) alone is not a continuous far field, and it gives no continuation through the focal sets. We use its angular superpositions as **new input data** to the exact spherical outgoing problem.

### 2. A direct impossibility for the whole class

First take one $a$, one $m$ and integrate (203) against any real probability measure in $(\alpha,b)$ with compact support in $b$. Unknown or arbitrary angular correlations are allowed. The azimuthal mean, in terms of the marginal probability measure $\nu$ in $b$, is
\[
               f(1-u)= -4\pi i q\,
                    \frac{J_0(a(2-u))}{u}\,\widehat\nu(u),\qquad
                    \widehat\nu(u)=\int e^{i b u}\,d\nu(b).
                                                                    \tag{204}
\]
**No such average is the far field of any legal sound-soft material under the prescribed plane.** Indeed continuity at the forward pole requires $J_0(2a)=0$. Simplicity follows from the real ordinary equation away from zero. The optical identity forces
\[
                    -q J_1(2a)>0,                                 \tag{205}
\]
since $f(1)=-4\pi i q a J_1(2a)$ and the entire column is not identically zero. On the vertical continuation,
\[
              f(1+i t)=4\pi q\,J_0(2a+i a t)
                                  \widehat\nu(-i t)/t,\qquad t>0 . \tag{206}
\]
The real factor $\widehat\nu(-it)$ is positive, and the imaginary part in (206) is strictly positive for all $t>0$ by the following sign argument. This contradicts (199)–(200) for just one realizer. In particular a change of all nonzero azimuthal orders leaving the mean intact cannot succeed.

#### 2.1. Vertical Bessel signs

For $x>0$, $g(y)=J_0(x+i y)$, the equation is
\[
     ((x+i y)g')'=(x+i y)g,\qquad
                g(0)=J_0(x),\qquad g'(0)=-iJ_1(x).
\]
Integrating twice gives
\[
  g(y)=J_0(x)-i J_1(x)\int_0^y\frac{x}{x+i t}\,dt
             +\int_{0<s<t<y}\frac{x+i s}{x+i t}\,g(s)\,ds\,dt .    \tag{207}
\]
The Neumann expansion converges absolutely on every bounded interval by the exponential series, since the ratio factors have modulus at most one and one integrates on ordered simplices. Set $\theta(t)=\arg(x+i t)$. In each term multiplying $J_0(x)$ the complex product is a product of ratios for disjoint ordered intervals in $[0,y]$. Its argument is the negative sum of the corresponding increments of $\theta$, therefore between $-\theta(y)$ and zero. The same holds for the terms multiplying $-iJ_1(x)$, now including the earliest interval beginning at zero. As $\theta(y)<\pi/2$, the coefficient of $-iJ_1(x)$ has positive real part for $y>0$. The coefficient of $J_0(x)$ has strictly negative imaginary part there, by its first iterated term and absence of opposite signs. This proves the required strict sign at $x=2a$ under (205).

In particular the exclusion also applies to positive mixtures over different scales and branches with real $q$, provided $q J_0(2a)\le0$ and $q J_1(2a)\le0$ on the support and the averages are finite over a compact parameter set with $a>0$, $Q\ne0$. Indeed (207) gives the same strictly positive imaginary part term by term. A forward pole that does not cancel already fails. At a fixed scale with the pole canceled by $J_0(2a)=0$, a signed real axial law of mass one with at most $n$ sign changes costs at most $n$ distinct realizers even after arbitrary changes outside the mean, by (200) and (206). Here the sign convention for a measure is a decomposition into consecutive intervals of alternating nonzero signs, with the endpoints assigned to one side or taken as separate point intervals. For the simplest density case, the zero-count proof in §4 of [axis-filter.md](axis-filter.md) applies directly to the transform $\widehat\nu(-i t)$ of a signed compactly supported density with $n$ sign transitions. For measures with atoms the sign-change bound on the transform follows by first smoothing each interval part inside successively ordered disjoint intervals, splitting adjacent endpoints by displacements tending to zero. This preserves at most $n$ changes in the approximants and gives uniform convergence of their transforms on every compact real interval. A strict alternation at finitely many arguments passes to all sufficiently close approximants. Thus the bound holds for these measures as well. With finite sign count any realizer has to meet the axis, excluding even a single toroidal-template realizer.

### 3. Simultaneously paying the entire tail and the optical identity

It is important that the pole and flux tests can be passed together, even with **every** positive and negative even azimuthal order present. We construct such an example. Standard Bessel formulas used below are the real large-argument expansion [DLMF 10.17.3](https://dlmf.nist.gov/10.17.E3), the [Poisson integral](https://dlmf.nist.gov/10.9.E4) and [Jacobi–Anger expansion](https://dlmf.nist.gov/10.12). Equivalently the last two follow by expanding the exponential in the indicated Fourier integral.

Take $m=1$ and arbitrarily large positive $a$ with $J_0(2a)=0$ and $J_1(2a)>0$. These exist by the cosine asymptotics of $J_0,J_1$, using small fixed neighborhoods of their alternating successive sign transitions for $J_0$. In particular $J_1(2a)\asymp a^{-1/2}$ there. We have $q\sim-2a$. Take $B>0$ to be selected. Put $b=B t$, $-1\le t\le1$, $0\le\alpha\le2\pi$, and use the probability measure
\[
    \frac{dt\,d\alpha}{4\pi}
        \left[1+\sum_{n=1}^{\infty}2^{-n-2} P_{n+1}(t)\cos(2n\alpha)\right]
                                                                    \tag{208}
\]
where $P_j$ are the Legendre polynomials normalized at one. It is positive since $|P_j|\le1$. The angular mean in (204) is
\[
                   -4\pi i q J_0(a(2-u))\frac{\sin(Bu)}{Bu^2}.
\]
For $n\ge1$ the two azimuthal coefficients at indices $\pm 2n$ of the proposed column are
\[
        \frac{-4\pi i q}{u}\,(-i)^n J_n(a(2-u))\,2^{-n-3}h_n(u),
       \qquad h_n(u)=\frac12\int_{-1}^1P_{n+1}(t)e^{i Btu}\,dt .      \tag{209}
\]
No such order is identically zero, since $h_n$ has exact order $n+1$ at zero by orthogonality and the nonzero leading polynomial coefficient.

#### 3.1. A source sphere strictly inside the trial radii

Writing $\omega_\pm=\omega_1\pm i\omega_2$, the numerator for each angular contribution in (209) uses
\[
        e^{\pm2in\phi}u^n(2-u)^n=\omega_\pm^{2n}.
\]
In fact $h_n(u)/u^{n+1}$ is entire with bound
$B^{n+1}e^{B|\Im u|}/(n+1)!$ by the integral Taylor remainder. The other entire factor $J_n(a(2-u))/(2-u)^n$ has bound $(a/2)^n e^{a|\Im u|}/n!$ by the Poisson integral. The constant order has a removable singularity at zero and at most exponential growth by (204). Thus taking $u=1-\omega_3$ in these factored coefficients gives an entire function on $\mathbb C^3$ with bound
\[
                      C_{a,B}\exp(C_{a,B}|\omega|).
\]
Use $\sum X^{2n}/(n!)^2\le e^{2X}$ for $X\ge0$. By Cauchy on the complex lines $\xi\omega$ for real unit $\omega$, the homogeneous terms of degree $l$ restricted to the sphere cost at most $C(C'/l)^l$ by taking radius $l/C_{a,B}$. Only degrees at least $l$ can contribute to spherical harmonics of order $l$ in the sense of total degree. It follows that the $L^2$ norm of the degree-$l$ row of this column $F$ has the same type of bound.

For its coefficients in real orthonormal harmonics set
\[
             c_{lj}=\frac{i^{l+1}}{4\pi}h_l^{(1)}(r_c)F_{lj}.
\]
Take a fixed sphere radius $r_c$ for each choice of the parameters, sufficiently large compared with $C'$ before proposing any walls outside it. The finite Hankel polynomial or the estimates in [roots.md](roots.md) give $|h_l^{(1)}(r_c)|\le C(r_c)(2l-1)!!/r_c^{l+1}$, so the coefficients have exponential decay in degree in row norm, as fast as any preassigned geometric rate by enlarging $r_c$ before fixing it. Thus the full column gives an actual outgoing series (4) of the request, with only even azimuths. Differentiation up to any fixed order is legitimate on every exterior compactum. For example use the highest-power Hankel factor as in [roots.md](roots.md) with any fixed complex radial enlargement sufficiently small compared with $r_c$, together with the angular polynomial bounds. Equivalently take the exterior Dirichlet solution of these analytic spherical data. Separation and the exterior uniqueness theorem identify the series and the radiating solution, whose FF4 is exactly $F$. This construction provides a genuine wave outside a compact inner sphere, but **no** enclosing sound-soft wall has yet been supplied. In particular the sphere is not asserted to be an admissible obstacle with this total field.

#### 3.2. Tuning one parameter exactly

For fixed $a$ the proposed column is continuous in $L^2$ with respect to $B\in[0,\infty)$, with the concentrated-translation limit at $B=0$. This follows from (204), (209) and the uniform entire bounds on compact parameter intervals. Its forward value is independent of $B$ and has positive imaginary part $-4\pi q a J_1(2a)\asymp a^{3/2}$. At $B=0$ the nonconstant orders vanish and
\[
       \int_0^2|J_0(a(2-u))/u|^2 du\ge c>0 .
\]
Indeed on $1/(4a)\le u\le1/(2a)$ the cosine expansion at the chosen zero gives $|J_0(2a-au)|\ge c a^{-1/2}$. Thus $\|F\|_2^2\ge c a^2$ and exceeds $16\pi^2\Im F(d)$ for sufficiently large $a$.

For $B\to\infty$ the integrated squared modulus of the constant order tends to zero, by domination with fixed $a$ and decay of the sinc. The other orders can grow in a shrinking interval at zero, because of the factor $1/u$. To handle this cost choose a **fixed finite** $B_1$ large enough to make the constant-order power less than half the optical target. Multiply the whole series after the one in brackets in (208) by a scalar $0<\lambda\le1$ so small that the nonconstant power at $B_1$ is below half the target. Thus all the nonconstant coefficients in (209) are now multiplied by this same positive $\lambda$. The positivity, marginal law and nonzero orders are unchanged. One can use the first negative power of two meeting the strict bound, with convergence of the norm already proved. On $0\le B\le B_1$ the total power for this fixed choice is continuous. Choose its first crossing of the target. This gives $B>0$ with the full optical identity
\[
                        \|F\|_2^2=16\pi^2\Im F(d).
\]
There is no limiting-illumination step and no finite set of orders in the identity.

Despite this exact normalization, (206) has one strict imaginary sign. It follows that no change of the candidate walls outside the chosen sphere, and no enlargement of the admissible field representation retaining the same angular mean, can supply the missing compact match. The calculation gives no such impossibility for general joint complex weights or for a new mean with sufficiently many changes of sign.
