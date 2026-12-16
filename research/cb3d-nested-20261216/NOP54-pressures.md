# NOP54-6. Ordered angular recovery of both true transverse pressure profiles from ordinary terminals

Use NOP54-3 and NOP54-4. Given any regular ratio point $(X_0,Y_0)$ on a real oval selected as there, let $r_0=|X_0|=|Y_0|<1$. This time no comparison with $\rho_L$ is needed. Let $C_N(X,Y)$ denote the **first**, unsymmetrized, summand of the filter construction in NOP54-4 with bump power $qN$. It selects this point, before adding the exchanged filter. Put $N=j^4$.

Use physical test arguments $t$ in any fixed compact ordinary subdomain of $D$, with buffered compact subsets throughout. On the product use a test from any fixed finite collection of the following:
\[
     F(X)=
     \left.\partial_t^l\left[W_\sigma(\psi(X),t)
                         W_{\sigma'}(\psi(X),t)\right]\right|_{t=t_0},
          \quad l\ge0,\quad \sigma,\sigma'\in\{+,-\}.                \tag{1}
\]
Here both cosine entries are the true ones of NNT42, in the $z+i\rho$ convention. They change by the same overall sign. One can also use products of derivatives at different compact tests, with an even number of factors and fixed determinations on a common test tube. The constant test and the corresponding entire plane and sine tests may be included. Finite polynomials in these observables are permitted. In particular the following one is available:
\[
 R_\sigma(X,t)=W_\sigma(\psi(X),t)^2-
   \left[e^{\sigma i k(\psi(X)+t)/2}+S_\sigma(\psi(X),t)\right]^2 .  \tag{2}
\]
All these observables are single-valued and holomorphic for $0<|X|<1$ by NRS-8, including at the diagonal by using the unweighted cosine. No weighted square-root singularity is differentiated there.

For two such tests $F,G$ and a fixed $\epsilon>0$, define the ordinary integral
\[
\begin{split}
 A_j(F,G)=\int_M &(H^*(\xi)H(b))^\epsilon(\xi b)^{-j}\\
    {}\cdot &\left[C_{j^4}(\xi,b)\, F^*(\xi)G(b)
                +C_{j^4}(b,\xi)\, F(b)G^*(\xi)\right]d\ell(\xi).
\end{split}                                                        \tag{3}
\]
Use individual holomorphic powers of the two factors of $H$ and $b=b(\xi)$. These are ordinary absolutely integrable expressions. Then
\[
 \lim_{j\to\infty} j^2 r_0^{\,2j} A_j(F,G)=
          \frac{|H(X_0)|^{2\epsilon}}{\sqrt{\pi q}}\,
                         F(X_0)G(Y_0).                            \tag{4}
\]
The order of the two probes is preserved. The convergence is locally uniform in any compact family of holomorphic test arguments used above. For instance setting $G=1$ and dividing by the same measurement with $F=1$ recovers $F(X_0)$ exactly as a limit. With bounded data on the compact family, differentiation in the test variable is allowed there. All joint angular exits, including zero-price ones, contribute exponentially negligibly to the scaled limit. No assumption on pressure zeros or simple angular projections along the rest of the full oval is used.

## 1. Bounds beyond the low-input collar

For low inputs and a compact ordinary test family, (2) of NOP54-3 implies
\[
                         |H(X)|^{\epsilon/2}|F(X)|\le C .
\]
To undo the weight $\sqrt{\psi(X)-t}$ in NOP54-3 use the fixed positive separation on a sufficiently small collar. At an interior input away from zero there is no growth issue. For high physical input $\psi(Y)$ and any fixed compact physical test, use the compact-source single-high estimates of N287 or NNT42, after exchanging the physical coordinates. The compact ordinary test may lie on an interior ordinary chart of the first-inward surface. Continue on a fixed path from a remote anchor to this chart in $D$ with a fixed high coordinate outside a larger circle. The two ordered integrations in the mixed equation cost at most $\exp(C\sqrt{|\psi(Y)|})$ for the separated cosine, apart from a polynomial weight and a possibly larger harmless bound $\exp(C|\psi(Y)|)$. Explicitly use a fixed-length low path and an exterior high path of length $O(1+|\psi(Y)|)$ with a bounded multiplier. The initial compact low anchor at the high starting circle is bounded and the ordinary remote profile in the high coordinate has the compact-source growth of N287. The Volterra terms are bounded by the exponential of a fixed multiple of the square root of the product of the path lengths by the two factorials. Derivatives in compact tests follow on slightly smaller disks by Cauchy. Thus there is a common bound $|F(Y)|\le C\exp(C/|Y|)$ at the pole, including the explicit planes in (2).

On every active pair with $X$ in the outer collar, (7) of NOP54-3 controls this exponential and all Laurent factors in the integrand of (3), **for each fixed $j$**, by $|H(X)|^{-\epsilon/2}$ times a constant depending on $j,\epsilon$. The other factor $H(Y)^\epsilon$ controls low-input growth in $Y$. These estimates also apply with the roles of $F,G$ interchanged, and on the torus the products after weighting are bounded **independently of $j$** since there are no growing Laurent factors on it. The same arguments give angular limits by bounded holomorphic testing in the collars and ordinary projected completion, exactly as in NOP54-5.

## 2. The ordered contour

Use in (2) of NOP54-4 the symmetric expression
\[
 H(X)^\epsilon H(Y)^\epsilon (XY)^{-j}
   [C_{j^4}(X,Y) F(X)G(Y)+C_{j^4}(Y,X) F(Y)G(X)] .
\]
The preceding paragraph passes its left side to (3) plus the joint angular integral. The latter is $O_{\epsilon,F,G}(1)$, and hence is negligible in (4). On the compact ties every test is bounded and $|XY|^{-j}\le e^{Cj}$. The filter error remains exponentially negligible. On the two selected arcs exchange gives identical contributions with the indicated order. Since $XY=|X|^2$ there, in $\theta=\arg(\tau/\tau_0)$
\[
       r_0^{2j}(XY)^{-j}=\exp(O(j|\theta|)).
\]
Changing to $v=j^2\theta$ therefore leaves the Gaussian integral of NOP54-5, now without the $1/2$ from the hyperbolic cosine. This gives exactly (4). The uniform version follows from compact holomorphic bounds and the same dominating function. No passage to the outer limit of an unweighted product of free anchor derivatives has been used.

## 3. Physical interpretation

In particular take the profile (2). Its value at $t=\psi(Y_0)$ is zero. Its derivative there detects the ordinary wall derivative of the actual total field. For clarity, along the chosen real germ write $P_\sigma=e^{\sigma i k(x+t)/2}+S_\sigma$, choose the cosine sign so the true total entry is $U_\sigma=P_\sigma-W_\sigma$ on the real germ, and hence $R_\sigma=-U_\sigma(P_\sigma+W_\sigma)$. Then
\[
            \partial_t R_\sigma=-2P_\sigma\,\partial_t U_\sigma
                       \quad\text{at the true zero}.
\]
The factor $P_\sigma$ is the known entire term for that determination, and (4) also recovers the germ of $W_\sigma^2$. A zero of $P_\sigma$ cannot simply be divided out. One may instead use the recovered full analytic germ of the square and the ordinary physical determination to obtain the corresponding derivatives. Off the axis, the tangential derivative vanishes on the wall so
\[
      \partial_t U_\sigma=\tfrac12(\nu_z+i\nu_\rho)\,
                                    \partial_\nu U_\sigma
\]
in the $x=z+i\rho,\ t=z-i\rho$ convention at a real point. Thus the formulas include the actual transverse normal pressure on both physical rims. This is an identity on the true correspondence, not a second incidence experiment.

The right side of (3) involves both the boundary pressure profile and the interior survivor profile. It is not a measurement from far-field data alone. Even regularity of the limiting real quantity does not permit taking absolute values of the rapidly growing Laurent coefficients on $M$ before their cancellations. The assertion can therefore constrain a proposed terminal model, but does not itself prove the impossibility of the two walls.
