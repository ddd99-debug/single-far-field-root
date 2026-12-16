# N-AD. The zero-order branch and a joint Pick kernel at every absorption depth

Research extension of NAD-1. Fix the same physical focus and complete-slice range $x>X_A$. The formulas refer to the separated oscillator on a full complementary half-line.

## The scattered field itself

Put $H_0=u-p$. The conclusion of NAD-1 about projected slice norms holds also for $n=0$ and hence for the field with **prescribed nonzero** wall value $H_0=-p$. In this case $H_0$ need not be square integrable at the two-variable infinity. Instead
\[
 (\partial_x-ik/2)H_0\in L^2\big((x_0,\infty)\times(0,\infty)\big)
 \qquad (x_0>X_A).
\]
Indeed the layer expansion of NAD-1 gives $H_0=e^{ik(x+y)/2}$ times a symbol of order $-1$ in $x+y$, and the differential kills the carrier and gains one denominator. The slices and their first two $x$ derivatives belong to $L^2_y$ on compact $x$ intervals.

For $n=0$ the constant regular germ at $y=0$ must be allowed and a minimal-domain assertion at this endpoint is not used. Take the real symmetric expression $-\partial_y y\partial_y-k^2y/4$ initially on compactly supported smooth functions up to zero, with arbitrary value at zero. Symmetry follows from the factor $y$. Real conjugation gives equal deficiency indices, so take a selfadjoint extension of its closure. Each actual slice belongs to this closure by ordinary smoothness at zero and the previous cutoff argument at infinity. Spectral reduction therefore gives (2) of NAD-1 with $n=0$. Now the two independent solutions are (3) and its conjugate because the coefficients are real for real $\lambda$. Their independence follows from the opposite oscillations with the same modulus order $x^{-1/2}$. Only the outgoing one has $(\partial_x-ik/2)g\in L^2$ on the tail. The other derivative has a nonzero leading coefficient of order $x^{-1/2}$ in modulus, so no cancellation by the outgoing derivative is possible. Fubini selects precisely the outgoing branch. Formula (4) still holds since $\Re a=1/2>0$. This proves the zero-order statement. The same conclusion in the exchanged projection $y>Y_A$ follows by interchanging $x,y$ for the outgoing scattered wave, which does not require changing the prescribed incident direction.

## A single analytic family

For $\Im z\le0$ put
\[
 a(z)=1/2+iz/k,\qquad
 g_z(x)=e^{ikx/2}\int_0^\infty e^{-kxt}t^{a(z)-1}(1+it)^{-a(z)}\,dt,\qquad
 M_x(z)=x\,g_z'(x)/g_z(x).
\]
The equation is $(xg_z')'+(k^2x/4-z)g_z=0$. The branch at absorption order $n$ is obtained at $z=\lambda-ink/2$. The proof of the positive density in NAD-1 uses only $\Re a>0$, so it applies **without integrality** with $n$ replaced by $-2\Im z/k\ge0$. Thus $g_z(x)\ne0$ and $\Re M_x(z)<0$ everywhere on the closed lower half-plane. Holomorphy in its interior and sharp local continuation near each boundary value follow by differentiation under the integral and nonvanishing. For $\Im z<0$,
\[
 \Im M_x(z)=-\Im z \int_x^\infty |g_z(s)/g_z(x)|^2\,ds>0.
\]
For $\Im z=0$ the same strict sign holds from the nonzero positive constant outgoing Wronskian at infinity. In particular $M_x$ and $-M_x^2$ both map the open lower half-plane into the open upper half-plane.

Define $P_z(s,x)=g_z(s)/g_z(x)$ for $s\ge x>0$ and
\[
 K_x(z,w)=\int_x^\infty P_z(s,x)\overline{P_w(s,x)}\,ds
          =\frac{M_x(z)-\overline{M_x(w)}}{\bar w-z}
          \qquad (\Im z,\Im w<0).
\]
The equality follows by integrating the polarized Wronskian, whose value at infinity is zero since both absorption depths are positive. Then the following two kernels are positive semidefinite on **all** these parameters jointly, including mixtures of different orders:
\[
 K_x,\qquad
 -(M_x(z)+\overline{M_x(w)})K_x(z,w)
           =x\,(\partial_x K_x(z,w)+1).                        \tag{5}
\]
The first assertion is Gram positivity. The second is the half-plane Pick kernel of $-M_x^2$. For a direct verification of the criterion, if $F$ maps the lower half-plane to the upper half-plane, use $\zeta=(z+i)/(z-i)$ and $S(\zeta)=(F(z)-i)/(F(z)+i)$. Multiplication by the bounded analytic $S$ contracts the Hardy norm on the disk by the concentric-circle definition. Testing $I-M_S M_S^*$ on linear combinations of the geometric-series evaluation vectors gives positivity of $(1-S(\zeta)\overline{S(\eta)})/(1-\zeta\bar\eta)$. Substitution and nonzero diagonal rescaling give positivity of $(F(z)-\overline{F(w)})/(\bar w-z)$. Finally the derivative of the Gram integral has lower-limit contribution $-1$ and the two denominator derivatives contribute $-(M_x(z)+\overline{M_x(w)})K_x/x$. This proves (5). The symbol $+1$ here is a **constant kernel**, not an identity operator. No finite Gram integral at zero absorption is inferred.

In particular, for any finite complex coefficients $c_j$ and any points in the open lower half-plane,
\[
 \frac{d}{dx}\int_x^\infty
         \left|\sum_j c_j P_{z_j}(s,x)\right|^2 ds
              \ \ge\ -\left|\sum_j c_j\right|^2.               \tag{6}
\]
The integrated version against compact finite spectral measures supported strictly inside that half-plane follows by approximation, or directly from continuity on the compact set. At a cancellation of the initial scalar value the right side is zero. This positivity allows arbitrary complex cross terms across the absorbed orders, unlike separate diagonal estimates. It does not require positivity of off-diagonal products of the original fields.

## The freezing issue

The coefficients in (6) must be fixed during differentiation. For an actual separated superposition with fixed physical amplitudes $C_j$, the coefficients at the moving slice are $c_j(x)=C_jg_{z_j}(x)$. Even when $\sum c_j(x_0)=0$ at a slice, their derivatives satisfy $x c_j'=M_x(z_j)c_j$ and exactly cancel the positive kernel in (5). In fact the integrated field is then $\int_x^\infty|\sum C_jg_{z_j}(s)|^2ds$, whose derivative is just $-|\sum C_jg_{z_j}(x)|^2$. There is no automatic contradiction at a zero of the genuine moving solution. A variable physical wall adds further motion of the complementary evaluation point. The compact support of a shell mode likewise does not make it a homogeneous absorbed solution on an entire cut slice.
