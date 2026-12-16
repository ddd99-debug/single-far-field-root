# NPY33-5. Exponential angular loss after exact cancellation of free moments on an entire smooth wall

This countertest addresses a possible transfer of NPY33-4 by canceling all lower free multipoles and retaining a large first angular moment. A single fixed legal analytic outer wall has a loss exponential in the square of the order, even relative to the size of that first available angular moment. No assertion is made that this geometry matches a plane.

Use axial coordinates $(\rho,z)$ with $d=e_z$ after rotation, and take
\[
                   B=\{\,\rho^2+z^2+e^z<2\,\}.
\]
This is a bounded strictly convex analytic body containing zero. Its defining function is strictly convex with minimum below the level, hence the full boundary is regular and connected and its exterior is connected. The two axial poles are regular since the real zeros of $2-z^2-e^z$ are simple. Any sufficiently small concentric ball about zero is a legitimate strictly interior $A$. Write the interval of $z$-values as $[z_c-R,z_c+R]$.

For even $n=2J$ let $V_n$ consist of the restrictions to $\partial B$ of all polynomials in three physical coordinates of total degree less than $n$. Let $\mathcal D_n$ be the smooth wall densities of $L^2(dS)$ norm at most one orthogonal to $V_n$. These densities cancel all Taylor coefficients of order below $n$ at zero frequency in the free far transform, in all directions. Define
\[
 P_n=\sup_{h\in\mathcal D_n}|\langle h,e^{ikz}\rangle|,\qquad
 Q_n=\sup_{h\in\mathcal D_n}
  \left\|\frac{k^n}{n!}\langle h,(\theta\cdot x)^n\rangle
                   \right\|_{L^2(d\theta,\mathbb S^2)}.
\]
Then for each fixed $k>0$ and all sufficiently large even $n$,
\[
          P_n\le (C_k/n)^{J(J+1)},\qquad
          0<P_n\le e^{-c n^2}Q_n                                  \tag{1}
\]
with some $c>0$. The same holds if both suprema use axial densities only. In particular maximizing the remaining full angular coefficient, even to within any factor $e^{o(n^2)}$, cannot yield a comparable axial plane signal. The supremum in $P_n$ is already over **all** possible choices retaining no lower moments.

## Exact polynomial space

Averaging over axial rotations preserves polynomial degree, so for axial targets it suffices to compute the distance to the axial part of $V_n$. That part is the span of $\rho^{2j}z^l$ with $2j+l<n$. Since $\rho^2=2-z^2-e^z$ on the complete wall, and conversely $e^z=2-z^2-\rho^2$, it equals
\[
     W_n=\operatorname{span}\{z^l e^{jz}:0\le j<J,\ 0\le l<n-2j\}.
\]
This is the solution space on the interval of the constant coefficient equation $L(D)g=0$, where
\[
 L(\zeta)=\prod_{j=0}^{J-1}(\zeta-j)^{n-2j},\qquad
 M=\deg L=J(J+1),\qquad D=\frac{d}{dz}.
\]
The coordinate measure for axial integrals is $\omega(z)\,dz$ with
\[
             \omega(z)=2\pi\sqrt{2-z^2-e^z+(2z+e^z)^2/4}.
\]
It is smooth and bounded above and below by positive constants on the closed interval, including both poles. All the distances below equal the suprema over smooth orthogonal densities, by ordinary projection onto the finite-dimensional space of smooth functions.

Choose $g\in W_n$ agreeing with $e^{ikz}$ through derivative order $M-1$ at $z_c$. The remainder solves the inhomogeneous equation with right side $L(ik)e^{ikz}$ and zero initial data. Inverting each factor $D-j$ in turn by the integral from $z_c$ gives
\[
                 P_n\le C |L(ik)|\,e^{JR}\,\frac{R^M}{M!}.           \tag{2}
\]
Indeed on the ordered integration simplex all increments have the same sign and total absolute length at most $R$, and its volume is at most $R^M/M!$. Since $|L(ik)|\le(C_k n)^M$ and $M\asymp n^2$, this proves the first upper bound. Positivity follows since $L(ik)\ne0$. Replacing the target by $z^n$ also gives the first upper bound with another constant, since $L(D) z^n=n!\prod_{j=1}^{J-1}(-j)^{n-2j}$.

## Lower bound on the remaining angular moment

The angular average of $(\theta\cdot x)^n$ is $|x|^n/(n+1)$ since $n$ is even. Moreover $e^{Jz}=(2-|x|^2)^J$ on this wall. Hence
\[
 Q_n\ge \frac{\sqrt{4\pi}\, k^n}{(n+1)n!}
                         \operatorname{dist}(e^{Jz},W_n) .          \tag{3}
\]
Distances use the indicated axial measure. Use on the interval the weight
\[
                w(z)=\left(1-\frac{(z-z_c)^2}{R^2}\right)^M.
\]
Every boundary term vanishes when integrating $M$ derivatives by parts. Therefore $L(-D)w/\omega$ is a smooth axial wall density annihilating $V_n$. Its pairing with $e^{Jz}$ is
\[
        L(J)\int w(z)e^{Jz}\,dz
                    \ge L(J)e^{-C J} c M^{-1/2} ,
\]
by restricting to $|z-z_c|\le R/\sqrt{2M}$. Rodrigues' formula for the Legendre polynomial gives $\|D^M w\|_\infty\le (2/R)^M M!$. For the lower derivatives integrate from the left endpoint to obtain
\[
 \|D^{M-j}w\|_\infty\le\frac{(2R)^j}{j!}\|D^M w\|_\infty.
\]
The coefficient of degree $M-j$ of $L$ has modulus at most $\binom Mj J^j$. Thus
\[
 \|L(-D)w/\omega\|_{L^2(dS)}
 \le C(2/R)^M M!\sum_{j=0}^M\frac{(2R JM)^j}{(j!)^2}
 \le C(2/R)^M M!\exp(2\sqrt{2R JM}).
\]
The latter exponent is $o(M)$. This proves
\[
   \operatorname{dist}(e^{Jz},W_n)\ge
               L(J)(R/2)^M (M!)^{-1}\exp(-o(M)).                   \tag{4}
\]

Finally
\[
 \frac1M\log\frac{|L(ik)|}{L(J)}
   =\frac1M\sum_{j=0}^{J-1} 2(J-j)
                   \log\frac{\sqrt{j^2+k^2}}{J-j}
    \ \longrightarrow\ 2\int_0^1(1-x)\log\frac{x}{1-x}\,dx=-1 .
\]
The $j=0$ term is $O(\log J/J)$ after normalization. For $j\ge1$ replacing $\sqrt{j^2+k^2}$ by $j$ costs $O_k(1/J)$ by summability of $j^{-2}$, and convergence at the endpoints follows by the integrable logarithmic bound. Combining (2)–(4) gives
\[
                    P_n/Q_n\le \exp((\log 2-1+o(1))M).
\]
This proves (1).

## Scope

The identity of $V_n$ with the low free-moment constraints follows by polarization of the polynomials $(\theta\cdot x)^j$. The bounds use genuine three-dimensional surface area and the complete physical wall. They concern only the free part of the attempted construction. The actual numerator in NPY33-2 also contains the inner scattering correction in $\Gamma U_A$ and the bounded Newton subtraction. Those cannot be discarded or controlled at the relative scale in (1) merely by a fixed smoothness estimate. An optimized density with a much smaller total angular moment could still have a different relative axial size. These statements exclude a uniform transfer by maximizing the first surviving free moment. They do not exclude a method using jointly optimized true outgoing traces, and do not imply a physical double wall.
