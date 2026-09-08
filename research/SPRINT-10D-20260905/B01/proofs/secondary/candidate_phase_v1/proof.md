# Scope and conventions

This is a complete necessary-condition theorem for distinct equal-data obstacles in the original unrestricted smooth class. It does not assert that the condition is impossible and does not resolve either terminal alternative. The proof is independent of the annular plane-forcing calculation. All dot products in the current identity are ordinary real spatial dot products, with complex conjugation displayed explicitly.

# lemma lem:bounded_zero_trace_phase

## statement

Let $W\subset\mathbb R^3$ be a nonempty bounded connected open set. Suppose $U\in C^\infty(W;\mathbb C)$ solves $(\Delta+k^2)U=0$, never vanishes in $W$, and is the restriction of a Lipschitz function on a neighborhood of $\overline W$ which vanishes on $\partial W$. If there is a continuous real function $\theta$ on $W$ with
\[
U/|U|=e^{i\theta},
\]
then $\theta$ is constant and the real and imaginary parts of $U$ are linearly dependent. No smoothness of $\partial W$ and no boundedness of $\theta$ are assumed.

## proof

The phase is smooth: near each point a smooth logarithm of the nonzero smooth function $U$ exists, and the continuous lift differs from its argument by a locally constant integer multiple of $2\pi$. Define the smooth real current
\[
J=\operatorname{Im}(\overline U\nabla U).
\]
The Helmholtz equation, with real $k^2$, gives
\[
\operatorname{div}J=\operatorname{Im}(|\nabla U|^2+\overline U\Delta U)=0,
\qquad J=|U|^2\nabla\theta. \tag{1}
\]
The Lipschitz extension and its zero boundary values give, for some finite $L$,
\[
|U(x)|\le L\operatorname{dist}(x,\partial W),\quad
|\nabla U(x)|\le L
\]
in a sufficiently small interior boundary layer. Uniform local Lipschitz constants suffice; a finite cover of the compact boundary gives the stated uniform bounds in that layer.

Choose a Lipschitz cutoff $\chi_\varepsilon$ equal to zero when $\operatorname{dist}(x,W^c)\le\varepsilon$, equal to one when that distance is at least $2\varepsilon$, with $0\le\chi_\varepsilon\le1$ and $|\nabla\chi_\varepsilon|\le2/\varepsilon$. Its support is compact in $W$. Use $\chi_\varepsilon\arctan\theta$ as a test in (1). This is an allowed compactly supported Lipschitz test; smooth approximation on its compact support justifies integration by parts. It yields
\[
\int_W\chi_\varepsilon\frac{|U|^2|\nabla\theta|^2}{1+\theta^2}
=-\int_W\arctan\theta\,J\cdot\nabla\chi_\varepsilon. \tag{2}
\]
The right side has absolute value at most
\[
2\pi L^2\,\big|\{x\in W:\operatorname{dist}(x,W^c)<2\varepsilon\}\big|.
\]
Indeed $|J|\le2L^2\varepsilon$ on the support of the cutoff gradient and $|\arctan\theta|\le\pi/2$. The layer volumes tend to zero: they are bounded measurable sets decreasing to the empty set. On every compact subset of $W$ the cutoff is eventually one. Nonnegativity in (2) therefore makes the integral of $|U|^2|\nabla\theta|^2/(1+\theta^2)$ vanish on every compact subset. Its smooth nonnegative integrand is zero everywhere. Since $U\ne0$, $\nabla\theta=0$ throughout connected $W$. This proves the lemma.

# lemma lem:phase_lift_and_winding

## statement

Let $W\subset\mathbb R^3$ be connected and open, and let $U$ be smooth and nonzero on $W$. Define the smooth real one-form
\[
\alpha=\operatorname{Im}\left(\frac{\nabla U}{U}\right)\cdot dx.
\]
For every closed piecewise $C^1$ curve $\gamma$ in $W$, $\int_\gamma\alpha\in2\pi\mathbb Z$. If every such integral is zero, there is a smooth global real phase $\theta$ with $U/|U|=e^{i\theta}$. In particular, failure of a global phase implies a closed curve with nonzero integer winding.

## proof

Local smooth logarithms show that $\alpha$ is locally the differential of an argument. Continue that argument along a partition of any piecewise smooth path into finitely many logarithm neighborhoods. Around a closed curve the final argument differs from the initial one by an integer multiple of $2\pi$, and its change is the integral of $\alpha$. This proves the first assertion.

If every loop integral is zero, fix $x_0\in W$ and an argument $\theta_0$ of $U(x_0)$. A connected open subset of Euclidean space is connected by polygonal paths. For any $x\in W$ set $\theta(x)=\theta_0+\int_{x_0}^x\alpha$ along such a path. The loop hypothesis makes this independent of the path. Local integration gives $d\theta=\alpha$, and continuing local arguments along the path gives $e^{i\theta}=U/|U|$. This proves the claim without an external covering-space theorem.

# lemma lem:physical_independence_and_disagreement

## statement

Fix the prescribed $k>0,d\in S^2$. For every admissible obstacle $D$, the real and imaginary parts of its physical coefficient-one total field $U_D$ are linearly independent on every nonempty open subset of its connected exterior.

Suppose two admissible obstacles $D_1,D_2$ have equal full complex far fields. Put $G_j=\mathbb R^3\setminus\overline{D_j}$, let $E$ be the unbounded component of $G_1\cap G_2$, and put $\Omega_j=G_j\setminus\overline E$. Then $\Omega_j$ are bounded open sets, $U_j$ vanishes on their boundaries, and the restriction of $U_j$ to every bounded part of $G_j$ has a Lipschitz extension across $\partial D_j$ obtained by setting it to zero in $D_j$. If $D_1\ne D_2$, at least one $\Omega_j$ is nonempty.

## proof

We use the standard exterior Helmholtz facts in the following exact forms: an outgoing Helmholtz field outside a ball has a uniform $e^{ikr}A(\omega)/r+O(r^{-2})$ expansion; zero far field makes it zero outside the ball; a solution vanishing on an open subset of a connected domain is zero throughout; zero Dirichlet solutions are smooth up to a smooth boundary on the exterior side. The first two follow from outgoing Green representation and its spherical-harmonic projections, whose radial factors are outgoing spherical Hankel functions with nonzero leading coefficient. Unique continuation here also follows by lifting a real Helmholtz solution $u(x)$ to the harmonic function $u(x)e^{kt}$ in four real variables and using harmonic analyticity. The boundary assertion is local smooth elliptic boundary regularity for the constant-coefficient operator and zero smooth data; it imposes no condition on the number of boundary components.

If $b\Re U_D+c\Im U_D=0$ on a nonempty exterior open set, unique continuation makes this identity hold throughout the exterior. Along $x=sd$ for sufficiently large positive $s$, the outgoing estimate gives $b\cos(ks)+c\sin(ks)=O(s^{-1})$. The sequences $ks=2\pi n$ and $ks=2\pi n+\pi/2$ give $b=c=0$.

The difference $U_1-U_2$ is outgoing with zero far field outside a ball containing both obstacles, so it vanishes there and then on $E$. Such a ball also makes both $\Omega_j$ bounded. They are open by definition. If $x\in\partial\Omega_j$ is not on $\partial D_j$, then $x\in G_j\cap\partial E$. It must be on the other obstacle boundary: it cannot be inside that obstacle, whose interior is disjoint from $\overline E$, and if it lay in both exteriors, a small connected ball in their intersection meeting $E$ would lie in $E$. Approaching $x$ from $E$ and using equality there and the other field's zero trace proves $U_j(x)=0$. On its own obstacle boundary the trace already vanishes.

Smooth boundary regularity bounds the exterior gradient uniformly on each bounded region. In a smooth boundary chart the zero extension has bounded weak first derivatives: its zero trace eliminates a jump term. Thus it is locally $W^{1,\infty}$ and has a Lipschitz representative. A finite cover of the compact boundary gives uniform local bounds on a neighborhood of any fixed bounded region. This proves the stated extension assertion.

Finally smooth one-sided open sets are regular open: $D_j=\operatorname{int}\overline{D_j}$. If they differ, after possibly exchanging indices $D_2\cap G_1$ is nonempty. This open set is disjoint from $\overline E$ and is contained in $\Omega_1$, proving nonemptiness.

# theorem thm:disagreement_requires_phase_winding

## statement

At the originally prescribed $k>0,d\in S^2$, let arbitrary admissible smooth sound-soft obstacles $D_1,D_2$ have equal full complex far fields for the same coefficient-one plane wave. No connectedness of the obstacles or boundaries, and no extra geometric or spectral condition, is assumed.

Define $E,\Omega_j$ as in Lemma lem:physical_independence_and_disagreement. For every nonempty connected component $V$ of either $\Omega_j$, and every nonempty connected component $W$ of
\[
\{x\in V:U_j(x)\ne0\},
\]
there is a closed piecewise $C^1$ curve $\gamma\subset W$ with
\[
\frac1{2\pi}\int_\gamma
\operatorname{Im}\left(\frac{\nabla U_j}{U_j}\right)\cdot dx
\in\mathbb Z\setminus\{0\}. \tag{3}
\]
Consequently no such $W$ is simply connected. In particular, if $V$ is simply connected, $U_j$ has a complex zero in its interior. If the obstacles differ, at least one such component $V$ exists. These are necessary conditions, not a uniqueness assertion.

## proof

The preceding physical lemma supplies boundedness, zero boundary traces, the Lipschitz extension, and phase independence on every nonempty exterior open set. A component $V$ of an open set is open, and its boundary lies in the boundary of that open set: an interior ball meeting a component is contained in that component. Thus $U_j=0$ on $\partial V$.

The same observation applied inside $V$ shows that a boundary point of $W$ in $V$ is a zero of $U_j$; all other boundary points lie on $\partial V$. Hence $U_j=0$ on the whole $\partial W$. The smooth physical solution and its zero extension provide exactly the Lipschitz extension required by Lemma lem:bounded_zero_trace_phase. If every loop integral in (3) were zero, Lemma lem:phase_lift_and_winding would provide a global real phase. The bounded-zero-trace lemma would make it constant, contradicting physical phase independence on the nonempty open set $W\subset G_j$. This proves (3).

In a simply connected open set every closed curve contracts; local arguments continued along a contraction have zero total change, so its phase winding is zero. Equivalently the locally exact form in the preceding lemma has zero integrals on contractible curves. Therefore (3) excludes simple connectedness of $W$. If $V$ were simply connected and $U_j$ had no interior zero, $W=V$ would contradict this conclusion. The existence of a component for distinct obstacles was already proved. All conclusions retain the original illumination and all allowed obstacle topologies.
