# Does the full complex far field of a single prescribed unit plane determine every legal three-dimensional Dirichlet obstacle?

## Complex repairs of the saddle construction and the cost of just one equatorial zero

Use the original problem and notation of [saddle-mix.md](saddle-mix.md), including the FF4 normalization and the choice $d=e_3,k=1,p=e^{iz}$. Keep $m$ fixed and $a$ sufficiently large. We drop **all** positivity in (203). Let $\Lambda$ be a compactly supported finite complex measure of mass one in $(\alpha\bmod\pi,b)$ and set
\[
 M=\|\Lambda\|_{\rm TV}\ge1,\quad B=\max_{\operatorname{supp}\Lambda}|b|,\quad
 F(\omega)=\int\frac{-4\pi i q}{u}
     e^{-ia(2-u)\cos(2\phi-2\alpha)}e^{ibu}\,d\Lambda,\qquad u=1-\omega_3.
                                                                  \tag{210}
\]
All constants below may depend on fixed $m$ but not on angular orders, support, mass norm or unknown wall slopes. No angular tail cutoff is imposed.

**Theorem.** Suppose (210) is the column of a true compact outgoing wave $v$ outside the centered sphere of radius $r_c$ and has the required optical identity. If $p+v$ has **one** real zero on the equatorial plane at radius $r>r_c$, then
\[
 a+B\le r_c<r\le C a M,\qquad
 (1+\log M)M\ge c\sqrt a .                                        \tag{211}
\]
For a real signed axial marginal one must have $M\ge c\sqrt a$. In particular uniformly bounded complex controls fail to produce even a single enclosing wall for arbitrarily large curvature scales. This addresses a direct attempt to change the sign pattern in (206). The forward intensity and optical identity here are those of the entire column, without allowing any other incident component.

The support estimate uses **all** angular orders, including ones with zero axial marginal. The equatorial estimate uses the actual finite-distance wave. Pairwise formal agreement of spherical asymptotic expansions is insufficient, and a continuation argument below provides the missing equality.

### 1. Axial type and the power paid at small angles

For an integer $n$ put $d\nu_n(b)=\int e^{-2in\alpha}d\Lambda(\alpha,b)$ and $\widehat\nu_n(u)=\int e^{ibu}d\nu_n(b)$. At polar coordinate $\omega_3=1-u$, the azimuthal row of index $2n$ is
\[
 -4\pi i q(-i)^n J_n(a(2-u))\widehat\nu_n(u)/u .                    \tag{212}
\]
For negative integer orders the formula uses $J_{-j}=(-1)^jJ_j$. The compact wave has a far representation by the values and normal derivatives on every sphere of radius $r'>r_c$, via Green's identity. Thus it extends holomorphically to the complex quadric $\omega\cdot\omega=1$ with bound $C_{r'}(1+|\omega|)e^{r'|\Im\omega|}$. Continue (212) in $\omega_3$ through the imaginary axis by first keeping $\phi$ real and using the continued square root in the transverse coordinates. At $\omega_3=\pm i T$ those coordinates are real. For each fixed $n$,
\[
        |J_n(a(1\pm i T))|\ge c_{n,a}e^{aT}/\sqrt T\quad(T\gg_{n,a}1).
\]
Indeed apply the exponential Fourier integral for $J_n$. The growing maximum is at a single angle modulo $2\pi$, and multiplication by $\sqrt{aT}e^{-aT}$ followed by scaling around that angle gives a nonzero unit factor times a positive Gaussian integral by domination. Therefore
\[
 \left|\int e^{\pm Tb}e^{ib}\,d\nu_n(b)\right|
       \le C_{n,a,r'}(1+T)^3 e^{(r'-a)T}.
\]
For a complex measure the support consequence can be seen directly. Push the measure $e^{ib}\nu_n$ by $b\mapsto y=e^{\pm b}$. The Cauchy transform $\int(z-y)^{-1}d\mu(y)$ has a Laurent series at infinity converging for $|z|>e^{r'-a}$ by the integer moment bounds. It agrees with the original transform from both half-planes there by continuation. Taking the difference of the two boundary values against a smooth compact test on $(e^{r'-a},\infty)$ recovers $2\pi i$ times the measure up to sign by the Poisson kernel, so that measure vanishes there. Thus $|b|\le r'-a$ in the support of every $\nu_n$. Density of trigonometric polynomials in the angular variable and products with continuous axial functions gives the bound for $\Lambda$. Send $r'\downarrow r_c$.

Continuity of (212) with $n=0$ and $\widehat\nu_0(0)=1$ gives $J_0(2a)=0$. The optical identity gives
\[
 \|F\|_2^2=16\pi^2\Im F(e_3)\asymp a^{3/2},\qquad
           \int_0^{c_0/a}|\widehat\nu_0(u)|^2du\le C a^{-3/2}.      \tag{213}
\]
For the first equality and the size at the zero see (204)–(205). For the second estimate, $|J_0(a(2-u))/u|\ge c\sqrt a$ on this interval by the derivative asymptotics used in [saddle-mix.md](saddle-mix.md), taking $c_0$ small. In particular, $B>0$ for large $a$.

Take $j=\lceil C_0(1+\log M)\rceil$ and $h=\min(c_0 B/a,\delta j)$, where $C_0$ is a large numerical constant and $\delta>0$ small. On $0\le x\le h$, the Taylor polynomial $P$ of $\widehat\nu_0(x/B)$ through degree $j$ has $P(0)=1$ and uniform error at most
\[
              M h^{j+1}/(j+1)!\le 1/(10(j+1))
\]
by the real interval exponential remainder. In the orthonormal Legendre basis on $[0,h]$, the sum of squared endpoint values through degree $j$ is $(j+1)^2/h$. Thus $\|P\|_2\ge\sqrt h/(j+1)$. For real signed $\nu_0$ use $[-h,h]$ instead, since opposite values of the transform are conjugate. The sum of squared values at zero is now at most $C(j+1)/h$, by the central binomial formula $|P_{2n}(0)|=4^{-n}\binom{2n}n\le(n+1)^{-1/2}$ and vanishing for odd orders, with normalization at one before orthonormalizing. The error bound can be made as small a multiple of $1/(j+1)$ as needed. Hence (213) implies
\[
         c h/j^\gamma\le C B a^{-3/2},\quad
     \gamma=2\ \text{in general},\qquad \gamma=1\ \text{for a real marginal}.
\]
If $h=c_0 B/a$ this already forces $j^\gamma\ge c\sqrt a$, more than enough for the mass inequality in (211). Otherwise
\[
                      B\ge c a^{3/2} j^{1-\gamma}.                 \tag{214}
\]

### 2. Recovering the actual wave in a backward region

For $X=(X_1,X_2)$ rotated into the frame of angle $\alpha$, let $t$ be the far real root of
\[
 z-b=\frac{X_1^2}{4(t+a)}+\frac{X_2^2}{4(t-a)}-t,\qquad t>a.
\]
In a conical neighborhood of any equatorial ray this root exists at all sufficiently large positive radii. The compact wave there is **exactly**
\[
                 v(X,z)=-e^{iz}\int J(t)/(iQ)\,d\Lambda .            \tag{215}
\]
Here $X$ inside the integral is taken in each moving frame, and $J$ and $Q$ are as in §1 of [saddle-mix.md](saddle-mix.md). In fact the formula holds near infinity on every closed set of directions missing $e_3$. We provide details since there is no such assertion for an individual (203).

For each $(\alpha,b)$, the elementary field solves the Helmholtz equation near infinity in such a cone. The calculation in (190) continues algebraically to $t>a$ away from $t=\pm a$. Explicitly if $S=1+X_1^2/[4(t+a)^2]+X_2^2/[4(t-a)^2]$, then
\[
 t_z=-1/S,\qquad |\nabla t|^2=1/S,\qquad
 \Delta t=\frac1{2S}\left(\frac1{t+a}+\frac1{t-a}\right)
\]
by implicit differentiation. Hence the equation follows from $J'(t)=-e^{2it}/\sqrt{1-t^2/a^2}$. Its leading spherical coefficient is (203). The translated root has $t=ru/2+O(1)$ with $t-ru/2$ analytic in $1/r$ at zero by the implicit equation, uniformly on the compact parameter set and on a slightly smaller open angular chart. Use the sector
\[
                  -\pi/4\le\arg r\le 5\pi/4,\qquad |r|>R_0 .
\]
After removing $e^{ir}$ the elementary fields are analytic there and have expansions in $1/r$ whose remainders after degrees $<N$ have bound
\[
                      C^{N+1}N! |r|^{-N},                         \tag{216}
\]
with $C$ allowed to depend on the chosen parameters and cone. To see this let $y=1/r$ and use the vertical integral for $J(t)$ with $t+i s$, $s\ge0$. After extraction, the exponential factor other than $e^{-2s}$ is analytic at $y=0$ because $z+2t-r=O(1)$. Throughout this sector $|t+i s\pm a|\ge c(|r|+s)$, since the sector stays a fixed angle from the negative imaginary ray. The branch of the square root is obtained by continuation through the upper half-plane. For fixed $s$, the remaining integrand without $e^{-2s}$ is analytic and bounded in $|y|\le c_1/(1+s)$, using the factors $y(t+i s\pm a)$, both near $u/2$. Cauchy bounds give a Taylor remainder $C(C_1(1+s)|y|)^N$ in the half disk. Outside this disk in the sector the same estimate, increasing $C_1$, follows from boundedness of the integrand and the geometric bound for the partial sum. Integration against $e^{-2s}$ gives (216). The argument holds in a small complex neighborhood of real directions on the chart, so the expansions can be differentiated to any fixed angular order, and radially on a slightly smaller sector.

The spherical expansion coefficients of any such solution are uniquely fixed by the leading coefficient on the chart. Indeed writing $v=e^{ir}\sum_{n\ge0} r^{-1-n}d_n$ gives
\[
      2i(n+1)d_{n+1}=(\Delta_{S^2}+n(n+1))d_n.
\]
The average and the actual outgoing solution have the same leading coefficient and hence all coefficients equal. For the actual solution the dephased series converges at $1/r=0$ by expansion of the compact sphere kernels. The analytic difference after dephasing thus satisfies $|H(r)|\le C e^{-c|r|}$ by (216) with $N$ proportional to $|r|$, sufficiently small proportion. To prove it vanishes, fix $Y>R_0$. For any $\xi>0$,
\[
              \int_{\mathbb R+iY} e^{i\xi r}H(r)\,dr=0,
\]
since we can move the line upwards without changing the integral and it tends to zero. At fixed $Y$ this integral is analytic for $|\Im\xi|<c$, hence zero for all real $\xi$. Fourier uniqueness gives $H=0$. This proves (215) using only sectorial analyticity in the complex radius, without separately continuing a singular far response across a focal set.

### 3. The actual zero constraint

On the ray $z=0$, $r\ge B$, with $r\ge100a$, the elementary root obeys $t\ge r/10$. Indeed the right side of the equation for $z-b$ at $t=r/10$ exceeds $r$ and decreases strictly on the remaining interval. Thus (215) continues down the ray to any such $r>r_c$ by analyticity. For real $t\ge10a$ the vertical integral gives $|J(t)|\le C a/t$. Since $|Q|\ge c$, we obtain
\[
                         |v(r\omega)|\le C a M/r,\qquad \omega_3=0 .
\]
A zero of $p+v$ forces $r\le C a M$, which also holds if $r<100a$ because $M\ge1$. Use $r>r_c\ge a+B$ and (214) or its alternative to conclude (211).

Even without a common source ball, (215) gives a spatial restriction for every actual realization of (210). With an absolute sufficiently large constant $C_2$ put $T=C_2 a M$. No part of any such material can lie in
\[
                     z< -B-T+\frac{|X|^2}{4(T+a)}.                \tag{217}
\]
In this region the root exceeds $T$ for every parameter, so the right hand side of (215) is analytic there and has modulus strictly less than one. Follow each fixed vertical line from $z=-\infty$. Equality with the actual scattered wave starts near that end by the same proof around the negative axis using local Cartesian angular charts. A first material point in (217) would have to cancel a unit plane, which is impossible. No star or accessibility of any other exterior component is needed here.

This calculation eliminates a broad bounded-strength signed repair. It does not bound the total variation of an arbitrary exact inversion of (210), nor does it show that an arbitrary physical column must be of this form. The full zero set requirement is stronger than (211).
