# Positive resolvent and two entropy tests for a fixed-collar mode

## Lemma. A logarithmic estimate for the complementary resolvent

### Statement

Let $D=W\cup M\cup C$ be a smooth bounded connected Dirichlet domain in a fixed ball in $\mathbb R^3$, $\Gamma=\partial K$ a fixed smooth closed interface, $M=D\cap\Gamma$ nonempty, $W=D\cap K$, and $C$ the fixed thin exterior collar with $\lambda_1(C)>1$ for full Dirichlet data. Let $\gamma$ denote the trace on $\Gamma$ after extension by zero. Suppose
\[
 L=-\Delta-V,\qquad V=\lambda 1_W+1_C,\qquad |\lambda|\le V_0
\]
has lowest eigenvalue zero with positive ground state $\psi$ normalized by $\int_W\psi^2=1$, and next eigenvalue at least $g_0>0$. Write $m=\int_M\psi\,dS>0$ and $J_m=1+|\log m|$. For real $g$ with $|g|\le1$ on $\Gamma$, set
\[
 \alpha=\int_M g\psi\,dS,\qquad f=g\,\delta_\Gamma-\alpha 1_W\psi,\qquad
 h=L_\perp^{-1}f .
\]
Here the surface load acts on $v\in H^1_0(D)$ by $\int_M g\gamma v$, and the inverse imposes $h\perp\psi$ in $L^2(D)$ on the whole domain. The load annihilates $\psi$ by the stipulated normalization. With constants depending on the ball, $\Gamma$, $C$, $V_0$ and $g_0$, not on the geometry of the openings,
\[
 \int_D\psi|h|+\int_D|\nabla\psi|\,|\nabla h|\le C_* m J_m .             \tag{H}
\]
Complex tests follow by real and imaginary parts with at most a factor of two.

### Proof

First $\|\psi\|_{L^2(D)}$ is bounded uniformly. Otherwise along a sequence the $L^2(D)$-unit versions tend to zero in $L^2(W)$. Their zero extensions bounded in $H^1$ by the energy identity converge along a subsequence strongly in $L^2$ to a unit function supported on $\overline C$, hence belonging to $H^1_0(C)$. Its gradient norm squared is at most one by that identity and weak lower semicontinuity, contradicting $\lambda_1(C)>1$.

Trace to $\Gamma$ is bounded uniformly on the zero extensions in $H^1$ of the ball. Thus $m$ is bounded by the energy identity, and $|\alpha|\le m$. On the orthogonal complement, the gap and $\|\nabla v\|_2^2\le\langle Lv,v\rangle+(1+V_0)\|v\|_2^2$ give uniform coercivity, proving $\|h\|_{H^1_0(D)}\le C_*$. We also have $\|\psi\|_\infty+\|h\|_\infty\le C_*$, by comparison of both signs with positive free Newton potentials. For $\psi$ use $|V\psi|$ as load and for $h$ use $|Vh|+|\alpha|\psi$ and the surface area measure of $M$. The potentials belong locally to $H^1$ by the trace bound (or the finite Newton energy of the surface measure), dominate both boundary traces and are supersolutions by the distribution equations. Testing negative parts proves the comparison. Uniform bounds follow from square integrability of $|x-y|^{-1}$ in the ball for volume loads and uniform integrability on the fixed smooth surface.

**First weighted bound.** Choose $B>1+V_0$ and put $R=B(L+B)^{-1}$. The maximum principle for the shifted form gives positivity even on nonnegative surface loads, $R\psi=\psi$, and $Rf$ has uniformly bounded $L^2$ norm. The identity
\[
 h=B^{-1}\sum_{j\ge1}R^j f
\]
holds in $L^2$ by eigenfunction expansion since $f$ annihilates the ground state. On the orthogonal complement $R$ has norm at most $\vartheta=B/(B+g_0)<1$. Each summand has weighted absolute integral at most $2m$, since $|R^j f|\le R^j(1_M\delta_\Gamma+|\alpha|1_W\psi)$ and pairing the latter with $\psi$ gives $m+|\alpha|$ by symmetry. The tail after $N$ terms has $L^2$ norm at most $C_*\vartheta^N$. Taking the first $N\ge1$ with $\vartheta^N\le m$ proves $\int\psi |h|\le C_*m J_m$.

**First entropy test.** Kato's inequality in the weak form
\[
 \langle L|h|,v\rangle\le \int_M v\,dS+|\alpha|\int_W\psi v
\]
holds for the nonnegative bounded tests in $H^1_0(D)$ used below. Indeed test the equation with $v h/\sqrt{h^2+\delta^2}$, drop the nonnegative convexity term and pass to the limit. Choose $A>1+\|\psi\|_\infty$ uniformly, $0<\epsilon<1$, and $v=\psi\log(A/(\psi+\epsilon))$. The chain rule gives
\[
 Lv=\frac{\psi+2\epsilon}{(\psi+\epsilon)^2}|\nabla\psi|^2
                         -V\frac{\psi^2}{\psi+\epsilon}.
\]
This identity against $|h|$ follows by testing the ground equation with $|h|$ times the derivative of the scalar function defining $v$. The potential term costs at most $(1+V_0)\int\psi |h|$. Jensen's inequality bounds $\int_M\psi\log(A/\psi)$ by $m\log(A|\Gamma|/m)$, and $\int_W\psi^2\log(A/\psi)$ is bounded. Fatou's lemma thus gives
\[
            \int_D|\nabla\psi|^2 |h|/\psi\le C_*m J_m .             \tag{H1}
\]

**Second entropy test.** Put $u=h/\psi$ in the interior and $T_n(t)=\operatorname{sgn}(t)\min\{\log(1+|t|/m),n\}$. In the $h$ equation test by $\psi T_n(u)$ and in the $\psi$ equation by $h T_n(u)$. Both tests are in $H^1_0(D)$: the two scalar compositions as functions of $(h,\psi)$ on the half-space $\psi\ge0$ extend as Lipschitz functions vanishing at the origin for each fixed $m,n$. Indeed $T_n$, $t T_n'$ and $t^2 T_n'$ are bounded there. Subtraction cancels the potential and all undifferentiated $T_n$ terms, giving
\[
 \int_D \psi^2 T_n'(u)|\nabla u|^2
 =\int_M g\psi T_n(u)-\alpha\int_W\psi^2 T_n(u).
\]
The first absolute contribution is bounded by
\[
 m\log\left(1+\frac{\int_M |h|}{m^2}\right)
\]
by Jensen with probability $\psi\,dS/m$. The second is bounded by
$m\log(1+\int_W\psi|h|/m)$ by the same argument with probability $\psi^2 1_W\,dx$. Both are at most $C_*m J_m$. Let $n\to\infty$; the derivative at truncation levels is immaterial since the weak gradient vanishes almost everywhere on each level set. We obtain
\[
 \int_D\frac{\psi^2|\nabla u|^2}{m+|u|}\le C_*m J_m .
\]
Finally $|\nabla h|\le |u|\,|\nabla\psi|+\psi|\nabla u|$. The first term paired with $|\nabla\psi|$ is covered by (H1). Cauchy–Schwarz for the second uses the last bound and $\int_D(m+|u|)|\nabla\psi|^2\le C_*m J_m$. This proves (H).
