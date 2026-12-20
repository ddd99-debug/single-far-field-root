# Does the full complex column of a single prescribed unit plane determine every legal material?

## Counting true walls by sign changes of a measured angular continuation

We return to the original three-dimensional problem, at any prescribed $k>0$ and unit $d$, with incident wave $e^{ikd\cdot x}$ of coefficient one and FF4 outgoing normalization on the entire own exterior of each legal material. Each is bounded, nonempty, open and path connected with compact connected smooth one-sided embedded whole wall and connected own exterior. A **realizer** of a column $F$ is such a material giving that exact full complex function. Topology and blocked common fluid are unrestricted here.

The starting Laplace identity is in the frozen proof ledger, line 286, branch 39-filter. That record already proves uniqueness under nonnegativity of the self-convolution with conjugation. We give a signed, multiplicity-sensitive test including the imaginary part at the actual forward carrier, then apply it to the compact radiation construction in [saddle-mix.md](saddle-mix.md). The new test counts any number of different true walls, **including a stack of walls at exactly the same axial point**.

### 1. The tests

Let $c\in\mathbb R^3$ and $a\in S^2$ be arbitrary. For $-1<\mu<1$ average
\[
 e^{ik\omega\cdot c}F(\omega)
             \quad\text{over }\omega\cdot a=\mu
\]
in normalized azimuth. Write $f(\mu)$ for the entire continuation. Use
\[
           g(t)=\frac{k}{4\pi} f(1+i t),\qquad t\ge0.
\]
Convolutions below are on the nonnegative half-line. The following are real measures, with densities of at most exponential growth and possibly an atom at zero.

* In **any** direction use $\mathcal B=(g*\bar g)\,dt-\delta_0$.
* In the forward direction $a=d$ use
\[
         \mathcal Z=\delta_0+e^{-ik d\cdot c}g\,dt,\qquad
         \mathcal B=\Im\mathcal Z .                                \tag{199}
\]
Here the density at zero is strictly positive for every realizable column, since the plane optical identity is $\Im F(d)=k\|F\|_2^2/(16\pi^2)>0$. The strict sign uses Rellich uniqueness and the nonzero incident trace. More generally take any real polynomial $P$ in two variables of vanishing order $j\ge1$ at $(0,0)$ and use $\mathcal B=P_*(\Re\mathcal Z,\Im\mathcal Z)$, evaluating the polynomial by real linear combinations and convolutions, with unit $\delta_0$.
* In any direction one may likewise use a real polynomial of vanishing order $j\ge1$ in the single measure $(g*\bar g)\,dt-\delta_0$ using convolution multiplication. In the two initial linear tests $j=1$.

Omit tests for which the density is identically zero on $t>0$. Count the number $V$ of strict changes of sign in increasing order, counting the possible nonzero atom as the first sign, omitting zero values. A continuous analytic density not identically zero has isolated zeros and a definite initial sign. Infinite $V$ is allowed.

**Theorem.** If $V<\infty$ then every realizer must meet the oriented line $c+\mathbb R a$. The number of distinct realizers is at most
\[
                               \lfloor V/j\rfloor .                \tag{200}
\]
In particular a single sign throughout (199) is impossible even for a **single** realizer. One change in that test gives full CB uniqueness at the indicated column. A nontrivial half-turn realization requires at least two, on **every** parallel line. On any line missing its wall, the sign count in every nontrivial test of that line must be infinite. This last conclusion applies on the incident axis of the ring template even without the half-turn measurement assumption. None of these inequalities asserts that any test has small $V$ at general physical columns.

### 2. The measured Laplace formula

Suppose there is at least one realizer. For all large positive $r$ the scattered wave $v$ satisfies
\[
       e^{-ikr}v(c+ra)=\int_0^\infty e^{-krt} g(t)\,dt .           \tag{201}
\]
Here are details, to fix the factors and branches. The measure of the actual compact single layer is minus the complete outward derivative times surface area. Translating its argument by $c$ gives the indicated factor on the far field. For a point of that translated source with axial coordinate $z$ and transverse distance $\rho$, its angular average is
$e^{-ik\mu z}J_0(k\rho\sqrt{1-\mu^2})$, entire by the even power series. It has a uniform exponential-type bound over the compact source. The elementary Laplace identity needed for (201) is
\[
 \int_0^\infty e^{-x u}J_0(\rho\sqrt{u^2-2iku})\,du
 =\frac{e^{ik(\sqrt{x^2+\rho^2}-x)}}{\sqrt{x^2+\rho^2}}\quad(x\text{ sufficiently large}).
\]
Indeed $e^{ikx}$ times the integral solves the axisymmetric Helmholtz equation by the Bessel equation and differentiation under the integral, with value $e^{ikx}/x$ on the axis. It is even analytic in $\rho$ on any required bounded interval for large $x$ by the integral bound on the Bessel series. The even Taylor coefficients are determined from the axial value by $4(n+1)^2 c_{n+1}=-(\partial_x^2+k^2)c_n$. The outgoing fundamental radial factor on the right has the same properties. Put $u=k t$, $x=r-z$ and integrate the identity on the compact source, including its Fourier phase $e^{-ikz}$. This proves (201).

The transform of $\mathcal B$ in (200), evaluated at $k r$, is therefore the corresponding real polynomial of $|v|^2-1$ or of the two entries of $U/p$ on the line for large $r$. In the first case $|v|^2-1=0$ on the whole wall. In the second case $p=e^{ikd\cdot c}e^{ikr}$ on this line, so (199) uses the actual dephased total. All the line functions are bounded at either spatial infinity wherever the line is exterior. No part of (201) requires an experiment with incident direction $a$.

### 3. Real endpoints and the cost of a joint contact

For finite $V$ the density eventually has one sign, is not identically zero on any interval and has a finite upper bound on its abscissa of absolute convergence. Write $\sigma$ for the abscissa, possibly $-\infty$. If finite, the transform cannot continue analytically across the real point $\sigma$. Indeed remove a bounded initial interval with the atom, changing the transform by an entire function, and make the remaining density positive in sign. An analytic extension would give a Taylor disk at $x=\sigma+\delta$ of radius greater than $2\delta$ for some small $\delta>0$. The coefficients for the variable $x-z$ are nonnegative integrals of $e^{-xt}t^n/n!$ against the tail. Summing at $z=2\delta$ contradicts the abscissa by monotone convergence. If $\sigma=-\infty$, as the argument tends to real minus infinity the transform grows without bound in modulus, by comparing the mass on a later fixed interval with the absolute integral on the bounded initial interval.

Thus every realizer must meet the line by real-analytic continuation from positive infinity and the bounded physical values at negative infinity. Its **last** wall hit at signed coordinate $r_i$ satisfies $k r_i\ge\sigma$ since otherwise the physical exterior continues through the alleged singularity. The transform equals the real physical test on $r>r_i$ by continuation. At a terminal point at the abscissa, all the derivatives needed in this argument are moments there. To see this, approach from larger arguments, differentiate under the integral, use smooth one-sided regularity of the physical trace on the line and then monotone convergence of the sign-definite tail with the required power weight.

Take any finite set of distinct realizers. At a terminal point shared by $m$ of them, every pair of these walls is exposed there. The terminal open ray lies in their unbounded joint fluid. Their physical jets agree there up to the endpoint by Rellich uniqueness, continuation and smooth one-sided regularity. The normals at the endpoint of every pair are nonparallel by the exposed-contact proof [R27](../baseline/R27.md), §§1–4. The only use here is that same-sided tangency propagates equality of the two complete connected walls and opposite exposed tangency is impossible. This use is pairwise and needs no identification of the solutions on hidden fluid. For the transverse templates this separation of the two normals is already given geometrically.

Any first nonzero homogeneous term of the common jet of the totals vanishes on all $m$ distinct tangent planes, by the zero traces. The $m$ nonproportional real linear equations divide it, so the jet vanishes through degree $m-1$. This reasoning only needs a finite jet, since if there is no leading term below degree $m$ the required conclusion already holds. Thus $U/p$ vanishes to order at least $m$ on the terminal ray at that endpoint, and so does
\[
             |v|^2-1=|U|^2-2\Re(\bar p U).
\]
The chosen polynomial of order $j$ forces a zero of order at least $jm$ for the measured Laplace transform at $k r_i$, counted with one-sided derivatives if necessary.

### 4. Counting the zeros including an atom

Suppose these orders sum to at least $V+1$. They supply $V+1$ zero pairings of $\mathcal B$ against the real functions $t^l e^{-x_i t}$ for distinct real $x_i=k r_i$ with successive exponents $l$ beginning at zero within each block. Take an initial part of the last block as needed. These functions are independent, and a nonzero linear combination has at most $V$ real zeros counted with multiplicities. Indeed write a combination in exponential-polynomial form, divide by the exponential of the first block and differentiate as many times as that block's length. This kills that polynomial and applies invertible triangular maps on the remaining polynomial spaces. Rolle's theorem with multiplicities and induction give independence and the bound, starting with a single polynomial.

Choose a nonzero real combination vanishing at the sign changes of the density and also at zero if the atom and initial density have opposite signs. These are $V$ homogeneous conditions. Those roots are simple with no others by the bound, so one overall sign makes the product with the density nonnegative and strictly positive on some interval. The atom gives a nonnegative contribution as well. This contradicts the zero pairings, which are absolutely convergent even for an endpoint at the abscissa by §3. The bound (200) follows for every finite choice of distinct realizers and hence for the entire fiber.
