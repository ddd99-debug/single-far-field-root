Fix $k>0$, $\alpha\in\mathbb R$, $d=(\cos\alpha,\sin\alpha)\in\mathbb S^1$, and

\[
p(x)=e^{ikd\cdot x}.
\]

Let $D_1,D_2\subset\mathbb R^2\simeq\mathbb C$ be nonempty, bounded,
connected open sets with connected complete $C^\infty$ one-sided embedded
boundaries and connected complete exteriors. Put

\[
\Gamma_i=\partial D_i,\quad G_i=\mathbb C\setminus\overline{D_i},\quad
U_i=p+s_i,\quad q_i=\partial_{\nu_i}U_i,
\]

where $U_i$ is the actual sound-soft total field in $G_i$, $s_i$ is
outgoing in the two-dimensional Sommerfeld sense, and $\nu_i$ points from
material into fluid. Assume $D_1\ne D_2$ and equality of their complete
complex far fields in the fixed convention

\[
F_{\rm new}(\theta)=\lim_{r\to\infty}\sqrt r\,e^{-ikr}s_i(r\theta).
\]

Then there exist an ordering $(j,\ell)$ of $(1,2)$, an open arc

\[
A\subset\Gamma_\ell\cap G_j,
\]

and a point $x_0\in A$, with the following properties. Select this ordering
once and put $D=D_j,\Gamma=\Gamma_j,G=G_j,U=U_j,q=q_j$,

\[
G^*=\{\bar z:z\in G\},\qquad
\Gamma^*=\{\bar a:a\in\Gamma\}=\partial G^*,\qquad
\mathscr P=G\times G^*.
\]

The arc $A$ belongs to the complete other original wall. It is an actual
analytic zero arc of $U_j$ in its open physical fluid; $q_\ell$ and the
common entire source field defined below are nonzero on a sufficiently small
choice of $A$. The conclusion does not require the rest of $\Gamma_\ell$
to lie in $G_j$.

Choose any $a_0\in D$ and $\rho>0$ with
$\overline{B(a_0,\rho)}\subset D$. For $a\in\Gamma$, let

\[
l_a(z)=\log\frac{z-a}{z-a_0}\quad(z\in G),\qquad
l_a^*(w)=\overline{l_a(\bar w)},
\]

where the first logarithm is the single-valued holomorphic one tending to
zero at infinity. Set $h_n=\sum_{r=1}^n1/r$, let $\gamma_E$ be Euler's
constant, and define

\[
\begin{split}
J(t)&=\sum_{n\ge0}\frac{(-k^2t/4)^n}{(n!)^2},\\
E_k(t)&=\left[\frac i4-\frac{\log(k/2)+\gamma_E}{2\pi}\right]J(t)
-\frac1{2\pi}\sum_{n\ge1}
 \frac{(-1)^{n+1}h_n(k^2t/4)^n}{(n!)^2},\\
E_k^c(t)&=E_k(t)-\frac i2J(t),\qquad
t_a=(z-a)(w-\bar a),\\
p(z,w)&=\exp\left[\frac{ik}2(e^{-i\alpha}z+e^{i\alpha}w)\right],\\
H(z,w)&=-\int_\Gamma J(t_a)q(a)\,ds_a,\\
H^\#(z,w)&=-\int_\Gamma J(t_a)\overline{q(a)}\,ds_a,\\
V(z,w)&=p(z,w)-\int_\Gamma E_k(t_a)q(a)\,ds_a
+\frac1{4\pi}\int_\Gamma J(t_a)[l_a(z)+l_a^*(w)]q(a)\,ds_a,\\
V^\#(z,w)&=p(z,w)^{-1}-\int_\Gamma E_k^c(t_a)\overline{q(a)}\,ds_a
+\frac1{4\pi}\int_\Gamma J(t_a)[l_a(z)+l_a^*(w)]\overline{q(a)}\,ds_a.
\end{split}                                                    \tag{1}
\]

All integrals in (1) use positive arclength on the **complete original smooth
wall $\Gamma$** and its fixed actual density $q$.

There is a full reduced irreducible component

\[
C\subset\{\mathcal D=0\}\subset\mathscr P,\qquad
\mathcal D=VH^\#-V^\#H\not\equiv0,
\]

carrying the complexification of $A$, with connected normalization
$\mathfrak n=(z,w):S\to C$. This normalization is finite and proper over
compact subsets of $\mathscr P$. Both $z,w$ are nonconstant and
$H\circ\mathfrak n\not\equiv0$. There is a physical lift $s_0\in S$
of $(x_0,\bar x_0)$, and a based universal cover

\[
\pi:\Delta\longrightarrow S,\qquad \pi(0)=s_0.
\]

This is the original disk used for every subsequent object. The removable
quotient

\[
R=4\pi\frac{V\circ\mathfrak n}{H\circ\mathfrak n}
\]

is holomorphic on $S$, equals $\log|z-a_0|^2$ on the physical starting
arc, and satisfies

\[
e^R=(z-a_0)(w-\bar a_0),\qquad
4\pi V=HR,\quad 4\pi V^\#=H^\#R\quad\hbox{on }S.             \tag{2}
\]

In particular the complete two original source equations hold on this same
lift. Explicitly, writing $T_a=R+l_a(z)+l_a^*(w)$, they are

\[
\begin{split}
p(z,w)&=\int_\Gamma
 \left[E_k(t_a)-\frac{J(t_a)}{4\pi}T_a\right]q(a)\,ds_a,\\
p(z,w)^{-1}&=\int_\Gamma
 \left[E_k^c(t_a)-\frac{J(t_a)}{4\pi}T_a\right]\overline{q(a)}\,ds_a.
\end{split}                                                    \tag{3}
\]

Put $Z=z\circ\pi,W=w\circ\pi,\mathcal R=R\circ\pi$, and let
$m=d\theta/(2\pi)$ on $\mathbb T=\partial\Delta$. On a single
$m$-full set the nontangential limits $(Z_b,W_b,\mathcal R_b)$ are
finite. Extend their measurable limit map $\beta$ arbitrarily on its null
complement. It defines the original probability $\mu=\beta_*m$, carried by

\[
\mathcal F_z\cup\mathcal F_w,
\quad\mathcal F_z=\{(b,c,r):b\in\Gamma,c\in\overline{G^*}\},\quad
\mathcal F_w=\{(b,c,r):b\in\overline G,c\in\Gamma^*\},             \tag{4}
\]

with $e^r=(b-a_0)(c-\bar a_0)$. Its endpoints satisfy both equations
(2), or (3), with the actual one-sided source traces and the same limiting
logarithm. For each local logarithm $L_0$ of this product, the late
connected arriving tail has one fixed integer

\[
n=\frac{R-L_0}{2\pi i};                                  \tag{5}
\]

it is not chosen at the endpoint. The source-face marginals satisfy, for
every Borel set $B\subset\Gamma$ and $B^*\subset\Gamma^*$,

\[
\mu\{b\in B\}\le\omega_G^{x_0}(B),\qquad
\mu\{c\in B^*\}\le\omega_{G^*}^{\bar x_0}(B^*).           \tag{6}
\]

Here $\omega$ denotes actual exterior harmonic measure, including the
bounded extension at infinity. In particular, inverse images of countable
source-point sets have zero mass. The same $\mu$ is invariant under
$(b,c,r)\mapsto(\bar c,\bar b,\bar r)$.

Choose $\beta_0\in\mathbb R$ with
$e^{i\beta_0}=(x_0-a_0)/|x_0-a_0|$. The holomorphic logarithms

\[
e^{L_z}=(Z-a_0)/\rho,\quad e^{L_w}=(W-\bar a_0)/\rho,
\quad L_z(0)=\log\frac{|x_0-a_0|}{\rho}+i\beta_0,
\quad L_w(0)=\log\frac{|x_0-a_0|}{\rho}-i\beta_0
\]

have positive real parts and $L_z+L_w=\mathcal R-2\log\rho$.
Let $\sigma_z,\sigma_w$ be their finite positive Herglotz measures, so

\[
L_t(\zeta)=i\Im L_t(0)+\int_{\mathbb T}
\frac{\xi+\zeta}{\xi-\zeta}\,d\sigma_t(\xi),\quad t=z,w.
\]

Then, by the explicitly matched native consumer 45afb76ace565c1e,

\[
\boxed{\sigma_z^s=\sigma_w^s=0}\qquad\hbox{on this same }\mathbb T. \tag{7}
\]

Finally define

\[
\begin{split}
\mathrm{Corner}&=\mathcal F_z\cap\mathcal F_w,\\
\mathrm{Mixed}_z&=\{b\in\Gamma,c\in G^*\},\qquad
\mathrm{Mixed}_w=\{b\in G,c\in\Gamma^*\},\\
\mathrm{Mixed}&=\mathrm{Mixed}_z\cup\mathrm{Mixed}_w.
\end{split}
\]

Let $h_G$ be the bounded harmonic extension to $G\cup\{\infty\}$ of
$\log|b-a_0|$ on $\Gamma$, and set

\[
g_G(z)=\log|z-a_0|-h_G(z).
\]

Then $g_G>0$ in $G$, $g_G=0$ on $\Gamma$, and

\[
\int g_G(b)\,d\mu=\int g_G(\bar c)\,d\mu=g_G(x_0)>0.       \tag{8}
\]

Thus both mixed faces have positive mass, and in particular
$\mu(\mathrm{Mixed})>0$. No half-order endpoint moment, zero-Mixed
statement, or uniqueness conclusion is part of this theorem.

