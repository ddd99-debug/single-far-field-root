# Nonlinear height and pressure tests for a real return

These are author necessary conditions at $k=1$. The first uses the actual pair on $I$ obtained from the lower solution, and requires no chamber eigenbasis. The second uses only the actual exterior pressure, a fixed bounding box and the graph orientation.

## 1. A scalar comparison for every real phase of the input

Use $Q_+=\{(x,u):u\in I,\,0<x<f(u)\}$, where $f>0$ in $I$, $f=0$ on the rim, and the positive graph continues the real negative wall smoothly there. Write $H_*\ge\max f$. For a putative nonzero return with aperture value $g$ and derivative $h=\partial_x w$ in the direction of positive $x$, first allow any fixed real combination of its two phases. Use that combination in every quantity below. The same test applies directly to complex data by using squared moduli and the real part of the scalar product. A true return is already smooth up to the rim, because the assembled field is an interior Dirichlet mode with smooth wall there. Denote
\[
 X_0=\|g\|_2^2,\quad S_0=\operatorname{Re}\int_I\bar g h,\qquad
 F_0=\|h\|_2^2+\|g\|_2^2-\|\nabla_u g\|_2^2 .
\]
$F_0>0$ for every nonzero returning field. If $X_0>0$ define
\[
        p_0=S_0/X_0,\qquad \omega_0= F_0/X_0-p_0^2 .
\]
A necessary condition is that
\[
        y(t)=\cos(\sqrt{\omega_0}\,t)+
                    p_0\,\frac{\sin(\sqrt{\omega_0}\,t)}{\sqrt{\omega_0}}
                 \quad\text{has a positive zero at or before } H_* .
 \tag{N1}
\]
Use $y=1+p_0t$ at zero frequency and the real hyperbolic interpretation for $\omega_0<0$. In particular $\omega_0\le0$ and $p_0\ge0$ forbid **all** finite heights. A lower solution for which $g=0$ has no test (N1) on that phase. It would instead require a genuine positive-chamber Dirichlet mode.

Here is the proof. At $0\le t\le H_*$ put $D_t=\{u:f(u)>t\}$ and
\[
 X(t)=\int_{D_t}|w(t,u)|^2,\quad
 F(t)=\int_{D_t}\big(|w_x|^2+|w|^2-|\nabla_u w|^2\big).
\]
Use the divergence-free vector with components
$2\operatorname{Re}(\bar w_x\partial_jw)-\delta_{xj}(|\nabla w|^2-|w|^2)$.
For almost every $t$ the divergence theorem on $x>t$ in the chamber gives
\[
 F(t)=\int_{\Gamma_h\cap\{x>t\}} n_x|\partial_n w|^2\le F_0.
\]
At $t=0$ the same formula holds by the smooth meeting of the faces. Here $n$ points out of $Q_+$, so $n_x>0$ and $F_0=0$ would give zero wall Cauchy data and hence a zero field. Equivalently the almost-everywhere identity follows by slicing the divergence equation against scalar functions of $x$.

The first two derivatives of $X$ can be obtained by fixing $u$ and extending $|w(t,u)|^2$ by zero beyond $f(u)$. The function and its first derivative vanish at the cutoff, so no surface delta occurs. For almost every $t$ integration by parts in $u$ on the section, with zero trace on its sides, gives
\[
 X'(t)=2\operatorname{Re}\int_{D_t}\bar w w_x,\qquad
 X''(t)=4\int_{D_t}|w_x|^2-2F(t).
\]
Thus on the first interval where $X>0$ the function $l=\tfrac12\log(X/X_0)$ satisfies
\[
 l''\ge-\frac{F_0}{X_0}e^{-2l},\qquad l(0)=0,\quad l'(0)=p_0 .
\]
Indeed $|X'|^2\le4X\int |w_x|^2$. The logarithm of $y$ solves the equality while $y>0$, since $y'^2+\omega_0 y^2=F_0/X_0$. The right side of the log equation increases with its argument. Hence $l\ge\log y$ as long as both are defined. For example, on each compact common interval the difference solves $d''=a(t)d+b(t)$ with zero initial data, bounded $a\ge0$ by the mean value formula and $b\ge0$ integrable. Twice integrating and iterating the positive Volterra kernel gives $d\ge0$. Continuity and $X(H_*)=0$ now force (N1).

In fact the first positive zero of $y$ is strictly before $H_*$ when $X_0>0$ for a graph meeting the rim as here. To see this let $T$ be the first zero of $X$. For every $t>0$ the wall strip $0<f<t$ contains a nonempty open piece, and its pressure cannot vanish throughout. Hence $F(t)<F_0$ for almost every $0<t<T$. Start the comparison at zero with a slightly decreased constant $F_1<F_0$ **only after** some fixed $0<t_1<T$, choosing $F_1>0$ larger than the remaining wall integral above $t_1$. To avoid relying on strict log comparison at the endpoint, suppose $y$ first vanishes at $T$. Compare from $t_1$ with the scalar equality solution for $F_1/X_0$ initialized at $\log y(t_1),y'(t_1)/y(t_1)$, which are no larger than the corresponding $l,l'$ by the preceding integral argument. Exponentiation gives the linear scalar solution with the same initial $y,y'$ at $t_1$ and frequency squared reduced by $(F_0-F_1)/(X_0y(t_1)^2)$. Its first zero is strictly later, or absent. Indeed the Wronskian of the two scalar solutions, in the order $y\tilde y'-y'\tilde y$, is strictly increasing while both stay positive. They therefore cannot have the same first zero, and $\tilde y/y$ increases. This contradicts $X(T)=0$. The strict conclusion concerns a smooth nonzero return and not an arbitrary weak limit.

## 2. External tests before choosing the return

Suppose the **whole** match holds, so the room mode $w$ is the restriction of the actual smooth physical total, with pressure $\beta$ on $\Sigma$. Write $\Gamma=\Gamma_-\cup\Gamma_h$ for the real wall on the room. Its outward normal always has $n_x>0$. For each nonzero real combination use $\beta,w$ for that same phase, or take the two phases together by summing. Classical pressure integrals on these faces are legitimate under the matching hypothesis, because the own total is smooth up to its own smooth wall, including both seams, and smooth across the open $\Sigma$.

Set
\[
 B=-\int_\Sigma n_x|\beta|^2,\qquad
 D_*=\int_\Sigma x n_x|\beta|^2 .
\]
By translation and dilation in $x$,
\[
 B=\int_\Gamma n_x|\partial_n w|^2>0,\qquad
 0<2\int_Q |w_x|^2=D_*+\int_\Gamma x n_x|\partial_n w|^2
                           \le D_*+H_* B .                         \tag{N2}
\]
For the first identity integrate the same divergence-free vector as in §1, now on $Q$. The boundary term on every face is $n_x|\partial_n w|^2$. For the second multiply this vector by $x$, and use the homogeneous Dirichlet energy equality. Positivity uses Cauchy uniqueness, the independence of the two physical phases and vertical Poincaré. In particular for a bound $L_*$ on the lengths of the vertical intervals of $Q$,
\[
  \|w\|_{H^1(Q)}^2=2\|w\|_2^2\le (L_*/\pi)^2(D_*+H_*B).            \tag{N3}
\]
The bound depends only on the actual outer pressure and chosen room height and width bounds. The weak aperture budget follows by the fixed lower trace estimate, and for positive wall motions with a fixed clear aperture neighborhood there is also an $L^2(I)$ budget as in [rooms-compression.md](rooms-compression.md) §5.

A related family uses plane exponential weights. For real $\lambda=(-c,\eta)\in\mathbb R\times\mathbb R^2$ put $V=e^{\lambda\cdot X/2}w$, $\tau^2=1+|\lambda|^2/4$, $\alpha=\pi/L_*$. Then
\[
 \int_{\partial Q}e^{\lambda\cdot X} n_x|\partial_n w|^2
     = 2\operatorname{Re}\int_Q\bar V_x\,\lambda\cdot\nabla V,\qquad
 \|\nabla V\|_2^2=\tau^2\|V\|_2^2 .
\]
The second identity follows by testing the equation with $e^{\lambda\cdot X}\bar w$. For the first integrate the same stress multiplied by $e^{\lambda\cdot X}$. Substitute $w=e^{-\lambda\cdot X/2}V$, discard integrated total derivatives of $|V|^2$ by zero trace, and cancel the scalar mass terms by the second identity. In particular $\tau\ge\alpha$ and $\|\nabla_u V\|_2/\|V_x\|_2\le\sqrt{\tau^2/\alpha^2-1}$. Whenever $c>|\eta|\sqrt{\tau^2/\alpha^2-1}$,
\[
 -\int_\Sigma e^{-cx+\eta\cdot u} n_x|\beta|^2
    > B \inf_{u\ \text{in the footprint}} e^{-cH_*+\eta\cdot u}.   \tag{N4}
\]
The strict inequality follows because the weighted full boundary flux is then negative, while the real wall pays at least the displayed amount. These are matrix positivity conditions if applied to every real phase. They provide tests of data on the physical $\Sigma$ before knowing a candidate $a$. No universal incompatibility with an arbitrary exterior pressure has been proved.
