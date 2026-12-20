# The actual single-body center with a changing sign at the rim

Take length unit $b_{\rm phys}=8$ at physical wave number one, so here $K=8$ and the incident wave is $e^{iKz}$. Write $u=(y,z)$, $r=|u|$, $v=\sqrt{1-r^2}$, $C=2/5$, $a=\sqrt{1-C^2}$. The signed coordinate $t$ on the sphere satisfies $t^2+r^2=1$. Define
$$
 S=t+C,\quad L_e(S)=\exp[-(e/|S|)^{1/3}],\quad
 E(z)=\exp[.074 z/(1+.3z^2)],
$$
$$
 M=(2.32-1.04t)E(z)L_{.001}(S)+
 .2 L_{.0005}(S)\sin((.02/|S|)^{1/3}),\qquad
 X(t,z)=\frac{S(2C-S+S M)}{2a}.                                \tag{W5}
$$
At zero the flat terms are set to zero. The two graphs are $f=X(-v,z)$ and $g=X(v,z)$, with material $f<x<g$ for $r<1$. The symbol $M$ in (W5) denotes a scalar only. The reflection of the question is still $x\mapsto-x$.

## 1. Legal geometry

Here are elementary bounds, with slack. We use $.944<E<1.06$, $|E'|\le .074 E$. The derivative of the oscillating summand $m$ obeys $|S m_S|\le .2(1+40^{1/3})/(3e)<.11$, with $e$ the base of the exponential. At fixed $z$, $X$ is strictly increasing for $0\le S\le .8$. Indeed
$$
 2a X_S\ge .8+2S(M-1)-1.103 S^2-.11 S .
$$
For $0\le S\le .1$ use $M\ge-.2$, for $.1\le S\le .4$ use $M\ge 2.32(.944)(.805)-.2>1$, and for $.4\le S\le .8$ use $M\ge 1.904(.944)(.872)-.2>1.36$. This proves $g>f\ge0$ for $0<v\le C$ with equality $f=0$ only at $v=C$.

For $C<v\le1$, $M$ on the upper sheet exceeds $1.28(.944)(.897)-.2>.88$, so $2ag\ge .8(.8-.12\cdot1.4)>.505$. On the lower sheet put $D=v-C\in(0,.6]$. Then
$$
               2af=D[D(M-1)-.8],\qquad
       M\le 3.36(1.06)(.889)+.2<3.37.
$$
Thus $2af\le .6(.6\cdot 2.37-.8)<.374$ and $2af\ge-.48$ using $M>1$ for $D\ge .1$ and $M\ge-.2$ otherwise. In particular $g>|f|$.

The inner contour is a smooth polar graph. For $D\le .28$, $D(M-1)<.8$. For $.55\le D\le.6$ it exceeds $.55(3.308(.944)(.885)-1.2)>.8$. In between, with $z=\sqrt{1-v^2}\cos\phi$, one has $|dz/dD|\le .95/\sqrt{1-.95^2}<3.05$. The derivative of the nonoscillating part in $D$ is positive because $1.04-3.36(.074)(3.05)>0$. Hence the product $D(M-1)$ is strictly increasing there by the oscillating derivative bound and $M\ge 3(.944)(.858)-.2>2$. The inner radius $r_i(\phi)$ lies strictly between $\sqrt{1-.95^2}$ and $\sqrt{1-.68^2}$. At the outer circle $r=a$, $f_r=1$ and its Taylor series agrees to every order with the paraboloid $(r^2-a^2)/(2a)$.

A fiber affine map of the unit ball gives the actual material by taking the midpoint and positive half-width divided by $v$. These coefficients extend smoothly across the equator, by analyticity in $t,z$ there, with nonzero slope at the fold as just proved. They extend to a global smooth affine change of the fibers by cutting off the midpoint and the logarithm of the slope outside the disk. Thus all legal smoothness and connectedness requirements hold. As in geometry.md the hidden common fluid has $r<r_i(\phi),\, -f<x<f$, and the only visible planar component is $r>a$. All open faces are as there with the new contours. The exterior is connected around the common fold by the fiber inequalities. Both the hidden volume and the material difference are strictly positive.

The surface is $J$-invariant. There is no patch invariant even infinitesimally under a nonzero rigid rotation. The signed components $S<0$, $S>0$ are connected analytic surfaces. A rigid vector field tangent on an open part would be tangent up to the rim on that part's component by analyticity, hence formally tangent to the paraboloid at the rim. The latter identity is analytic and propagates on the paraboloid. For a translation plus a skew matrix field, pairing with $(1,-u/a)$ on $x=(r^2-a^2)/(2a)$ forces first the mixed skew entries by the cubic terms, then all translations by the linear and constant terms. This leaves rotations about the $x$ axis. The strictly increasing factor $E(z)$ forbids them on either component.

## 2. The nonlinear and transfer test on this very wall

In the rim coordinates use $\xi=0,\upsilon=-s$ first. Then $r=\sqrt a(\sqrt a-s)$, and $D=\sqrt{1-r^2}-C=\gamma s(1+O(s))$ with $\gamma=a\sqrt a/C>0$. Put $H=x-(r^2-a^2)/(2a)$, so $H(0,-s)=0$, $H_\xi(0,0)=-2\sqrt a$. The implicit equation of the wall is
$$
         H(\xi,-s)=D(\xi,s)^2 M/(2a).
$$
Its root $\xi=-d$ is obtained to first order by dividing the right side at zero by $H_\xi(0,-s)$. To check the error, first $d$ is flat by the smooth implicit equation. Thus $D(\xi,s)=\gamma s(1+O(s))$ throughout the short interval, and the right side and any fixed finite set of its derivatives are bounded there by powers of $s^{-1}$ times $\exp(-\alpha s^{-1/3})$, $\alpha=(.0005/\gamma)^{1/3}$. This bounds $d$ itself and the first two derivatives by the same type of estimate. Taylor substitution gives an error at most a power of $s^{-1}$ times $\exp(-2\alpha s^{-1/3})$.

This gives exactly (W1) with $b=40^{1/3}$, $\kappa=2^{1/3}$,
$$
 a_{\rm amp}(s)=\frac{.2 D(0,s)^2}{-2aH_\xi(0,-s)}
 \exp\left\{(-1+ib)[(.0005/D(0,s))^{1/3}-\alpha s^{-1/3}]\right\},
\quad B(\phi)=\frac{2.736\gamma^2}{4a\sqrt a}E(a\cos\phi).
$$
The bracket is $O(|s|^{2/3})$ holomorphically on the required sector by choosing the branch from positive $s$. Thus $a_{\rm amp}$ has the required bound. All the constants meet (W1), since $2^{1/3}<1.26$ and $40^{1/3}>3.4$. Consequently this finite legal shape fails the first equation $Ta=\beta$ even for arbitrary complex inputs. **All** changes to the hidden cavity keeping the tested negative collar and the remaining hypotheses of rim-price.md leave that impossibility. The pure incident wave enters by mirror covariance, nontriviality and uniqueness, not by fitting a source in the room.

For the real controls in whole_wave.py the added displacement is $S^2 L_{.001}/(.08+S^2)$ times a finite sum of $r^m\cos(m\phi)P_j^{(m,m)}(t)$ with $m+j\le10$. These are smooth signed-sphere functions, including at the poles, since $r^m\cos(m\phi)=\Re(z+iy)^m$. They change only $B$ in (W1), by addition of a trigonometric polynomial. It cannot cancel the exponential factor identically. For instance the continuation in $\phi$ of $E(a\cos\phi)$ has an essential singularity at the simple complex denominator zeros. Thus the exclusion also applies to any of these finite steps preserving the legal local configuration, regardless of the sampled objective. This last assertion concerns the **nonlinear** full solution after displacement. It makes no claim by itself about Eulerian derivatives.

