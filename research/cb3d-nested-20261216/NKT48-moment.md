# NKT48-1. A true pressure cone controls every small-translation moment

Let $u\ne0$ be **any** Dirichlet shell eigenfunction at $k^2$ in the smooth strict shell $\Omega=B\setminus\bar A$ of the problem, without assuming it matches or is axial. Use its extension by zero as a compact $H^1(\mathbb R^3)$ function. Write $q_D$ for its derivative on $\Gamma_D$ from the shell along the material-outward normal $n_D$. The distributional identity is
\[
    (-\Delta-k^2)u=Q_B-Q_A,\qquad Q_D=q_D\,dS_D .                    \tag{1}
\]
Use ordinary three-dimensional Lebesgue and surface measures and $\hat f(\xi)=\int e^{-i\xi\cdot x}f(x)\,dx$. For a finite complex measure $\eta$ on the closed translation ball of radius $\epsilon$, let $w=\eta*u$. There exist $C\ge1,\epsilon_0>0$ depending on this fixed true shell and mode such that for every $0<\epsilon<\epsilon_0$,
\[
 \begin{split}
 |\hat\eta(0)|&\le C\|w\|_{H^1},\\
 \sup_{n\in S^2}\left|\int(n\cdot h)^j\,d\eta(h)\right|
       &\le C^{j+1}\epsilon^{j-1/2}\|w\|_{H^1},\qquad j\ge1 .          \tag{2}
 \end{split}
\]
There is no bound on the mass or total variation of the measure. In particular these inequalities apply to arbitrarily ill-conditioned finite sums of shifted shell states. The constants need not be uniform in the geometry.

## 1. The pressure has a full cone of real radial test intervals

The shell is connected: near $\Gamma_A$ there is a connected outer collar lying in $B$, and every point of $B\setminus\bar A$ has a path to that collar by first approaching $A$ along a path in $B$. The pressure of a nonzero eigenfunction cannot be identically zero on an open piece of either wall by zero extension there with vanishing Cauchy data and unique continuation. Smooth boundary regularity provides smooth pressure.

There is an open spherical disk $V$ on whose closure the critical points of $x\mapsto n\cdot x$ on the union of the walls are nondegenerate, vary smoothly, and have distinct critical heights, with at least one having pressure bounded away from zero. Indeed choose a regular value for both signs of both Gauss maps by Sard's theorem, and work on a small disk of such values. There are finitely many critical points, at least a maximum, and the inverse function theorem with compactness gives their smooth branches. Two distinct critical heights cannot coincide on any open set: the spherical gradient of each height is the tangential projection of its critical point, thus equality of values and gradients gives the same point. The nonzero pressure condition holds on a smaller disk by local diffeomorphism and the preceding observation.

For $n\in V$ and $|t|$ large,
\[
    t\, \widehat{(Q_B-Q_A)}(tn)
       = \sum_\ell a_{\ell,\operatorname{sgn}t}(n)e^{-it b_\ell(n)}
                                 + O(1/|t|).                         \tag{3}
\]
Here $b_\ell$ are the distinct heights, the coefficients are bounded, and for at least one index their modulus is bounded below for either sign. For a direct leading-term justification use a smooth partition near these finitely many points. Off the patches repeat integration by parts with the surface gradient divided by its squared norm. In each patch the smooth Morse coordinates with parameter $n$ put the phase into $b_\ell+\frac12(\sigma_1 y_1^2+\sigma_2 y_2^2)$, $\sigma_j=\pm1$, with nonzero coordinate Jacobian and uniformly bounded cutoff amplitude derivatives. These local coordinates follow also by the Taylor integral Hessian and smooth congruence reduction to the constant signature matrix near the center. Fourier inversion of the amplitude against the quadratic oscillatory factor gives a constant of modulus $2\pi/|t|$ times its value at zero plus an $O(|t|^{-2})$ remainder: in the Fourier integral the remaining phase is $\exp(i\sum_j\sigma_j \xi_j^2/(2t))$, whose difference from one costs $|\xi|^2/(2|t|)$. The formula follows from the Gaussian integral with positive damping sent to zero. This proves (3) including uniformity.

By the positive minimum spacing of the heights, the square mean of the leading sum on **every** interval of a sufficiently large fixed length is bounded below uniformly. The cross terms in its integrated square are bounded by constants independent of the initial point, while the diagonal is a positive multiple of length. Its sup is uniformly bounded. Thus on each such interval in either sufficiently distant tail there is a subset of uniformly positive relative measure on which
\[
                           |\hat u(t n)|\ge c |t|^{-3}              \tag{4}
\]
by (1). Partition the line into these intervals, keeping one larger bounded middle interval including at least one distant good interval. In the middle use only the corresponding distant good subset. The lengths are uniformly bounded above and below, the weights $\langle t\rangle=(1+t^2)^{1/2}$ are uniformly comparable on each interval, and all good subsets avoid $t=0$.

## 2. Removing the bad subsets without a bound on the translation coefficients

Write $F(t)=\hat\eta(t n)$ for a fixed $n$. It is bounded with one-dimensional Fourier support in $[-\epsilon,\epsilon]$. Let $N(F)=\|F/\langle t\rangle\|_2$. On each interval compare to values on its good subset by the fundamental theorem of calculus and Cauchy–Schwarz. Summing gives
\[
             N(F)^2\le C\int_{\rm good}|F|^2\langle t\rangle^{-2}dt
                                      +C N(F')^2 .
\]
We have $N(F')\le C\sqrt\epsilon\,N(F)$. Indeed take a Schwartz convolution kernel $K$ whose Fourier transform is one on $[-1,1]$, $K_\epsilon(t)=\epsilon K(\epsilon t)$. Write $F'=K_\epsilon'*F$. In the weighted convolution use
$\langle s\rangle/\langle t\rangle\le 1+|t-s|/\langle t\rangle$.
The first term costs $\|K_\epsilon'\|_1=O(\epsilon)$ by Young's inequality. The second uses Cauchy–Schwarz in $s$ and then $\|\langle t\rangle^{-1}\|_2$ with $\|tK_\epsilon'\|_2=O(\sqrt\epsilon)$. This proves the estimate. Absorb the derivative term and integrate over $V$. Equations (4) and $\hat w=\hat\eta\,\hat u$ yield
\[
     \int_V N(\hat\eta(\,\cdot\, n))^2\,dn
       \le C\int_V\int_\mathbb R (1+t^2)t^2|\hat w(t n)|^2dt\,dn
       \le C_1\|w\|_{H^1}^2 .                                       \tag{5}
\]
The polar Jacobian $t^2$ is essential to the power of $\epsilon$ in (2).

## 3. From one cone to all directions

Point evaluation at zero uses convolution with a fixed Schwartz kernel of bandwidth one, giving $|F(0)|\le C N(F)$ when $\epsilon<1$. For $j\ge1$ use $K_\epsilon^{(j)}$ and Cauchy–Schwarz, obtaining
\[
       |F^{(j)}(0)|\le C^{j+1}\epsilon^{j-1/2}N(F).
\]
Here $K$ can have smooth Fourier transform supported in $[-2,2]$, so $\|K^{(j)}\|_2+\|tK^{(j)}\|_2\le C^{j+1}$ by Plancherel and one differentiation. Thus (5) bounds the $L^2(V)$ norm of the homogeneous polynomial in (2).

For completeness its sup on the whole sphere costs at most another $C^{j+1}$ times this local norm. In a rotated frame parameterize a smaller disk in $V$ by $n=(x,y,1)/\sqrt{1+x^2+y^2}$ with $(x,y)$ in a fixed square about zero. Passing to the polynomial evaluated at $(x,y,1)$ costs a geometric factor. On a square the coefficients of a degree-$j$ polynomial are at most $C^{j+1}$ times its $L^2$ norm there, by tensor expansion in normalized Legendre polynomials. Indeed their coefficient sums are bounded geometrically by the three-term recurrence, with the normalization and fixed affine rescaling absorbed by enlargement of the constant. Homogeneity recovers the full coefficients in three variables. This proves (2).

The argument also gives the equivalent estimate for the coefficients of each moment polynomial, with a changed geometric constant. No spherical far-field equality was used, and no asymptotic curvature is assumed beyond existence of one regular open patch forced by the full compact smooth walls.
