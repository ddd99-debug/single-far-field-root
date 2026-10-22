# 62d3bf00a06845a8

## Statement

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

## Proof

## Proof, part I: complete comparison geometry and the actual germ

### 1. Physical normalization and common entire source

Each admissible complete boundary is a compact connected embedded smooth
one-manifold and hence a Jordan curve. Jordan separation, boundedness and
connectedness identify its obstacle with the bounded interior.

Use $\Phi_k=(i/4)H_0^{(1)}(k|x-a|)$, for which
$(\Delta+k^2)\Phi_k=-\delta_a$, and write
$S_\Lambda f(x)=\int_\Lambda\Phi_k(x,a)f(a)\,ds_a$ for a complete-wall
single-layer integral. Zero extension of $U_i$ through its
zero Dirichlet wall belongs locally to $H^1$, and integration by parts
with the material-to-fluid normal gives

\[
(\Delta+k^2)\widetilde U_i=q_i\delta_{\Gamma_i},\qquad
\widetilde U_i=p-S_{\Gamma_i}q_i.
\]

The second identity follows because their difference is an entire outgoing
homogeneous solution. Expanding such a solution in regular Fourier-Bessel
modes and outgoing Fourier-Hankel modes on a surrounding circle, the
Wronskian
$J_n(t)(H_n^{(1)})'(t)-J_n'(t)H_n^{(1)}(t)=2i/(\pi t)$,
for every $n\in\mathbb Z$ and $t>0$, forces every coefficient to vanish.
This is [DLMF 10.5.3](https://dlmf.nist.gov/10.5.E3), also derived
from Abel's identity and the integer Bessel expansions in the R002
interface source. Negative orders obey the same identity.
The positive-real fixed-order Hankel formula used here is
$H_0^{(1)}(t)=\sqrt{2/(\pi t)}\,e^{i(t-\pi/4)}(1+O(t^{-1}))$
as $t\to+\infty$ [NIST-DLMF, formulas 10.17.5 and 10.17(iii)].
Because the source is compact, its substitution at $t=k|r\theta-a|$
is uniform in $a$ and $\theta$. It gives

\[
F_{\rm old}(\theta)=-\int_{\Gamma_i}e^{-ik\theta\cdot a}q_i(a)\,ds_a,
\quad F_{\rm new}=c_kF_{\rm old},\quad
c_k=\frac{e^{i\pi/4}}{\sqrt{8\pi k}}.                     \tag{9}
\]

All fixed frequencies and amplitudes are unchanged. Equality of the full
far fields gives $U_1=U_2$ on the unbounded component $E$ of
$G_1\cap G_2$: the outgoing difference has zero Fourier-Hankel
coefficients outside a circle and then vanishes by unique continuation in
$E$. No equality is asserted in bounded common-fluid components.

The common far field is nonzero. Otherwise the same argument in the
connected $G_i$ makes $s_i=0$, whereas its complete wall would require
the nowhere-zero $p$ to vanish. The Bessel plane-wave average shows that

\[
H_F(x)=\frac1{2\pi}\int_{\mathbb S^1}
F_{\rm old}(\theta)e^{ik\theta\cdot x}\,d\theta
=-\int_{\Gamma_i}J(|x-a|^2)q_i(a)\,ds_a.             \tag{10}
\]

Thus the two original source transforms $H$ are the same entire
function of the independent characteristic variables: equality on an
open real physical slice identifies their complexified Taylor series.
This identifies
their entire transforms, not their densities or hidden physical fields.

### 2. The full R001 geometry, including the finite-order input

Here we adopt the R001 BO/exposed/filled proofs as internal steps of this
single application. Their original two S3 reviews cover arbitrary allowed
hidden geometry. The following reconstruction states the ingredients used.

A nonzero real Helmholtz solution with zero smooth one-sided wall trace
has finite vanishing order at every wall point. The R001 weighted proof
can be written as follows. For the harmonic lift $v(x,t)=e^{kt}u(x)$,
write its smooth boundary as $X_n=f(X')$, with $f(0)=Df(0)=0$ and
fluid $O=\{X_n>f(X')\}$ locally. In dimension $n=3$ put, with
$w=s^2-|X-y|^2$,

\[
H_y=\int_{O\cap B_s(y)}v^2w,\quad
I_y=\int_{O\cap B_s(y)}|\nabla v|^2w^2,\quad
J_y=\int_{O\cap B_s(y)}((X-y)\cdot\nabla v)^2w.
\]

Integration of $\operatorname{div}(v\nabla v\,w^2)$ and the weighted
Rellich vector gives

\[
I_y=4\int v((X-y)\cdot\nabla v)w,\quad
H_y'=(n+2)H_y/s+I_y/(2s),
\quad sI_y'=(n+2)I_y+8J_y+B_y,
\]

where
$B_y=\int_{\partial O\cap B_s(y)}((X-y)\cdot\nu_O)|\nabla v|^2w^2$.
Dirichlet trace and the vanishing weights remove the other boundary terms.
Cauchy-Schwarz gives $I_y^2\le16H_yJ_y$; hence
$(I_y/H_y)'\ge0$ when $B_y\ge0$.

If the graph has Hessian bounded by $M$, take $y=Ar^2 e_n$ on the
fluid side, $A>M+1$. On the graph inside $B_r(0)$,
$(X-y)\cdot\nu_O\ge0$. Weighted ball comparison for centers a distance
$a=Ar^2$ apart gives, for $G(r)=\int_{O\cap B_r(0)}v^2(r^2-|X|^2)$,

\[
\log\frac{G(r/2)}{G(r/4)}
\le(1+CAr)\log\frac{G(r)}{G(r/2)}.
\]

Here is the full ball comparison. Choose $r$ small enough that
$a=Ar^2<r/16$. Put $s_1=r/4-a$, $s_2=r/2+a$, $s_3=r-a$.
All $B_{s}(y)$ with $s\le s_3$ lie in the chart region where
$(X-y)\cdot\nu_O\ge0$. The preceding identities give convexity of
$\log H_y(s)$ as a function of $\log s$. The pointwise weight inequality
$(s^2-|X-y|^2)_+\le((s+a)^2-|X|^2)_+$ and its center-swapped version give
\[
 H_y(s_1)\le G(r/4),\quad H_y(s_2)\ge G(r/2),\quad H_y(s_3)\le G(r).
\]
Consequently convexity bounds the first logarithmic ratio by the second
times
\[
 \frac{\log(s_2/s_1)}{\log(s_3/s_2)}
 =\frac{\log[(1/2+Ar)/(1/4-Ar)]}{\log[(1-Ar)/(1/2+Ar)]}
 \le1+CAr.
\]
Let $r_j=2^{-j}r_0$ and
$F_j=\log[G(r_j)/G(r_{j+1})]\ge0$. Then
$F_{j+1}\le(1+CAr_j)F_j$, so
$F_j\le F_0\exp(CA\sum_{h\ge0}r_h)<\infty$ uniformly in $j$.
Multiplying the resulting lower ratios and using monotonicity of $G$
between successive $r_j$ gives $G(r)\ge c r^B$ for some $c>0$ and
finite $B$ at small radii. Infinite-order flatness would give
$G(r)=O(r^N)$ for every $N$, a contradiction. The lowest nonzero jet
of $u$ is consequently a nonzero harmonic homogeneous polynomial and
vanishes on the wall tangent line. Each real phase $h=\Re(e^{-i\vartheta}U_i)$ is nontrivial for every
$\vartheta\in\mathbb R$: with $e$ a unit vector perpendicular to $d$,
take $x=cd+Re$ and let $R\to\infty$. If $h$ were identically zero in
the connected exterior, the scattered decay would give
$\cos(kc-\vartheta)=0$ for every real $c$, which is impossible.
Interior unique continuation also excludes local identically zero
germs. Thus finite boundary order applies to such a phase at every
wall point.

This finite-order conclusion excludes tangential departure of another
smooth zero graph into the fluid on any open gap set accumulating at a
wall point. Write the wall $y=f(s)$, the other graph $y=g(s)$, and
take a smooth extension only for naming jets. The divided difference

\[
B(s)=\int_0^1\partial_yu(s,f(s)+t(g(s)-f(s)))\,dt
\]

vanishes on the positive-gap open set. All its derivatives vanish at an
accumulation point. Its first possible homogeneous term is the normal
derivative of the first harmonic jet $P_m$. That derivative and the
tangential zero trace of $P_m$ would both vanish. The polynomial
recursion from $\Delta P_m=0$ then makes $P_m=0$, a contradiction.
Only values on true fluid segments were used.

Let $X=\Gamma_1\cap\Gamma_2\cap\partial E$. At a same-normal
accessible tangency, the region above the maximum of the two wall graphs
is connected and belongs to $E$. The preceding argument forbids either
wall from departing from the other there. Such an exposed common patch
propagates by an open-and-closed argument along the connected original
wall, forcing $D_1=D_2$. At opposite normals, use only those positive
gap intervals whose connected fluid strips meet $E$. They accumulate at
the proposed accessible tangency and give the same divided-difference
contradiction. Hidden strips are not assigned to $E$.

Thus $X$ consists of transverse points. It is compact and each of its
points is isolated, so it is finite. On each original-wall arc left after
removing $X$, exposure to $E$ is relatively open and closed; hence the
whole arc is exposed or none is. At each transverse accessible vertex
exactly two exposed half-arcs, one of each color, bound the common-fluid
sector. The exposed boundary is a finite embedded degree-two graph,
thus a union of disjoint piecewise smooth Jordan curves.

The closed materials must intersect. If disjoint, their common exterior
is connected (paths can be detoured around disjoint smooth collars), and
their actual fields glue on $G_1\cup G_2=\mathbb R^2$. The entire
outgoing difference from $p$ vanishes by the all-mode argument above,
contradicting a zero wall. Filling the bounded complementary components
of the connected union of closed materials leaves a connected compact
set $K=\mathbb R^2\setminus E$. The exposed Jordan curves cannot be
nested, since each touches the same unbounded $E$. Their bounded closed
interiors are its components; connectedness leaves one such curve.

Consequently $\Omega_E=\operatorname{int}K$ has one finite piecewise
smooth Jordan wall $\Sigma=\partial E$. If $X=\varnothing$, it is one
complete original wall. The other obstacle lies strictly inside it:
contact would be an excluded accessible tangency. If $X\ne\varnothing$,
both colors have exposed open arcs and neither material contains the
other. These are exactly the strict nested and genuinely nonnested cases.
No finiteness of all hidden intersections was used. Every bounded common
fluid component stays in both complete comparison regions
$Q_i=G_i\cap\Omega_E$, and no new zero trace is imposed on a hidden
other-wall arc inside $Q_i$.

At $x\in X$, differentiation of the other exposed zero half-arc gives
$\nabla U_i(x)\cdot\tau_{3-i}=0$. Together with
$\nabla U_i=q_i\nu_i$ and transverse tangents this yields
$q_1(x)=q_2(x)=0$. The common $E$ sector angle is strictly between
zero and $\pi$, so $\Sigma$ is Lipschitz. These facts suffice for
the envelope source used next.

### 3. Envelope pairing selects one nondegenerate original germ

The common field $U_*=U_1=U_2$ in $E$ has zero trace on the full
$\Sigma$, and $U_*-p$ is the original outgoing field. Its actual
conormal $q_\Sigma$ equals $q_i$ on an exposed arc of color $i$.
The original gradients are bounded near the finite envelope, and tend to
zero at every vertex. Therefore $q_\Sigma\in L^2(\Sigma)$. Zero
extension and the weak Green formula give

\[
\widetilde U_*=p-S_\Sigma q_\Sigma,\qquad
F_{\rm old}(\theta)=-\int_\Sigma e^{-ik\theta\cdot a}q_\Sigma(a)\,ds_a.
\]

There is no vertex point source: the zero trace removes derivative
distributions, and the Lipschitz conormal distribution is precisely the
displayed $L^2$ density. Fubini with (10) now gives

\[
\int_\Sigma q_\Sigma\overline{H_F}\,ds
=-\frac{\|F_{\rm old}\|_{L^2(\mathbb S^1)}^2}{2\pi}
=-4k\|F_{\rm new}\|_{L^2(\mathbb S^1)}^2<0.              \tag{11}
\]

These far-field norms use ordinary angular arclength $d\theta$.
Finite vertices carry no arclength in (11). Hence some exposed open arc
of color $\ell$ contains a point with $H_Fq_\ell\ne0$. Select that
color once, set $j=3-\ell$, and shrink to an arc $A$ on which both
are nonzero. This arc lies in $G_j$: an exposed point off the other
wall cannot lie inside the other material, since it is approached from
$E$. In the nested case the selected arc is on the outer wall and the
chosen source is the inner original obstacle.

The actual $U_j$ is analytic in a full physical neighborhood of $A$.
Taking its values and first derivatives from the $E$ side gives

\[
U_j|_A=0,\qquad \partial_{\nu_\ell}U_j|_A=q_\ell\ne0.
\]

A real projection of $U_j$ has nonzero gradient at $x_0$. Its analytic
implicit zero curve is exactly the local smooth arc $A$, after
shrinking. Thus $A$ is analytic. Its characteristic complexification
has nonzero $z$- and $w$-derivatives, because on a real arclength
parameter they are $\tau$ and $\bar\tau$. Both complexified phases
vanish on this germ by the one-variable identity theorem. The entire
source $H$ is nonzero there.

The envelope has finished its role. Every later integral uses only
$\Gamma_j,q_j$; neither $\Sigma$ nor its piecewise density replaces
the original smooth source.

## Proof, part II: the full original component and its based disk

### 4. Exact source functions and nonzero determinant

Every exterior loop has the same winding about $a\in\Gamma$ and
$a_0\in D$, by Jordan separation. Thus the logarithms in (1) exist and
have the stated normalization. The exact $Y_0$ series gives

\[
\Phi_k(t)=E_k(t)-\frac1{4\pi}J(t)\log t.
\]

Here $J(t)=J_0(k\sqrt t)$ means its entire even power series. This is
[DLMF 10.8.2](https://dlmf.nist.gov/10.8.E2) with
$H_0^{(1)}=J_0+iY_0$; no square-root branch is used
in (1). On the logarithm cover of $P=(z-a_0)(w-\bar a_0)$, the branch
$\log t_a=L+l_a+l_a^*$, $e^L=P$, agrees with the positive physical
distance logarithm when $w=\bar z$, $L=\log|z-a_0|^2$. Integration
against the full actual source gives

\[
\mathcal U=V-HL/(4\pi),\qquad
\mathcal U^\#=V^\#-H^\#L/(4\pi).                         \tag{12}
\]

These are the original field and its reflected physical conjugate on
their physical germ. In particular $V^\#(z,w)=\overline{V(\bar w,\bar z)}$
and similarly for $H$. The second phase is not assumed outgoing.

The determinant $\mathcal D$ is nonzero for any nonempty actual source
obstacle. If it vanished identically, (12) on the physical slice would
give $U\bar H-\bar U H=0$. Uniformly over the compact source,
[DLMF 10.17.3](https://dlmf.nist.gov/10.17.E3) at fixed order zero
on the positive real axis gives

\[
H(r\theta)=\frac{A_\theta e^{ikr}+B_\theta e^{-ikr}}
 {\sqrt{2\pi kr}}+O(r^{-3/2}),\quad
A_\theta=e^{-i\pi/4}F_{\rm old}(\theta),\quad
B_\theta=e^{i\pi/4}F_{\rm old}(-\theta).
\]

Since $U(r\theta)=e^{ikrc}+O(r^{-1/2})$, $c=d\cdot\theta$, the
assumed identity implies, with $t=kr$,

\[
\bar A_\theta e^{i(c-1)t}+\bar B_\theta e^{i(c+1)t}
-A_\theta e^{i(1-c)t}-B_\theta e^{-i(1+c)t}=O(t^{-1/2}).
\]

For $c\notin\{-1,0,1\}$ these four frequencies are distinct. Multiply
by each inverse frequency and average over $[T,2T]$. The other terms
are $O(T^{-1})$, and the error is $O(T^{-1/2})$; hence $A_\theta$
and $B_\theta$ vanish. Continuity fills the four excluded directions,
contradicting nonzero far field. This is the precise use of the single
coefficient-one incident atom in the determinant argument.

### 5. Full component, normalization and native hypotheses

Choose a regular point of the analytic starting germ, still with
$Hq_\ell\ne0$, away from intersections with other local determinant
branches, and relabel it $x_0$. The full reduced analytic zero set of
$\mathcal D$ has a unique irreducible component $C$ carrying that
local germ. We use that whole component inside $\mathscr P$, not an
open collar or a new continuation surface.

For completeness the local normalization construction used in the
historical proof is finite. A generic transverse coordinate makes a
nonzero equation have a finite root count on a small transverse circle.
Contour integrals of its logarithmic derivative give holomorphic root
power sums; Newton identities produce a monic polynomial with those
roots. Cauchy division leaves a nonzero holomorphic factor. Remove
repeated polynomial factors over the field of meromorphic germs. Away
from the center the discriminant is nonzero, so its bounded roots have
finite monodromy. Each primitive cycle of length $e$ is resolved by
the substitution $u=t^e$; boundedness removes the puncture of the root
$v(t)$. The maps $t\mapsto(t^e,v(t))$ give separate disks for the
local branches, also at crossings and singularities. They glue along
regular points to a Riemann surface. Smaller bidisks have preimage in
finitely many compact branch subdisks. Finite covers of ambient compact
sets prove normalization properness there. Irreducibility makes the
normalization connected, since otherwise its locally finite analytic
component images split $C$. This proves exactly the normalization
properties used here; it supplies no coordinate-projection degree.

The starting arc lifts to an open set $O\subset S$, its physical
point to $s_0$. Both coordinates are nonconstant there, and hence on
$S$. On $O$ use its physical holomorphic logarithm $\ell_0$; then

\[
e^{\ell_0}=P\circ\mathfrak n,\quad
\ell_0(s_0)=\log|x_0-a_0|^2,\quad
4\pi V=H\ell_0,\quad4\pi V^\#=H^\#\ell_0.              \tag{13}
\]

The ordinary topological universal cover of $S$ inherits complex
charts. The pullback of $\rho/(z-a_0)$ is a bounded nonconstant
holomorphic function. The classical uniformization theorem therefore
identifies that cover with $\Delta$; choose its origin over $s_0$.
The precise external statement is: a simply connected Riemann surface
admitting a bounded nonconstant holomorphic function is biholomorphic
to the unit disk. Huang,
[*Lectures Notes on Complex Variables II*](https://sites.math.rutgers.edu/~sussmann/lectures-on-complex-variables.pdf),
Definition 3.3.1, Lemma 3.3.3 and Theorem 3.3.4, supplies the hyperbolic
case. Here the real part of the exhibited holomorphic function supplies
the nonconstant bounded subharmonic function in his definition. Its
Perron/Green proof uses the positive pole $-\log|t|$, conjugate period
$-2\pi$, and the disk automorphism with its complex conjugate in the
denominator. Those corrected signs and names are used; the unrelated
bounded-harmonic converse is not. No finite topology of $S$ is needed.

Now every hypothesis of native **e4c1af8963ee1d40** is present:

| Native interface | Actual object in this proof |
|---|---|
| Complete smooth Jordan source and the functions in its statement | $D_j,\Gamma_j,q_j$, exactly (1), with the fixed $k,d,p$ |
| Connected $S$, nonconstant coordinate map into $G\times G^*$ | The full normalization just constructed; both coordinates are nonconstant |
| Determinant zero and $H\circ\mathfrak n\not\equiv0$ | Selection of $C$ through the $H\ne0$ physical arc |
| Open physical common-zero germ and calibrated logarithm | $O,s_0,\ell_0$ in (13), originating on the other complete original wall |
| Given original based universal disk | The single cover $\pi(0)=s_0$ just fixed |

That fact supplies the removable $R$, the positive logarithms $L_z,L_w$,
and $L_z+L_w=\mathcal R-2\log\rho$. The latter identity gives $e^R=P$.
The definition of the quotient and the determinant give both equalities
in (2) off the discrete zeros of $H|_S$, then everywhere by holomorphy.
Thus (3) retains both full source rows on the original lift.

Native **45afb76ace565c1e** has the same explicit three interface
conditions and in addition asks that $q$ be the actual sound-soft
normal density. It is $q_j$ here. Its selected normalization is exactly
our $S$, its physical germ is (13), and its original based disk is
exactly $\pi$. Every kernel, center, scale and logarithm agrees with
its statement. Applying it gives (7), including diffuse singular parts.
No nesting, endpoint-moment, corner-only, or complete-oval containment
condition is added to that fact's explicit interface.

## Proof, part III: original arrivals, full traces and marginals

### 6. Finite angular triples and source-face support

On $S$ the functions

\[
f=\frac\rho{z-a_0},\qquad g=\frac\rho{w-\bar a_0},\qquad
h=\frac1{1+R-2\log\rho}
\]

are bounded, holomorphic and nowhere zero. Their pullbacks to the fixed
disk have nontangential limits almost everywhere by the bounded-function
Fatou argument: Parseval supplies an $L^2$ boundary Fourier series,
the function is its Poisson integral, and the cone estimate
$P_\zeta(t)\le C\delta/(\delta^2+t^2)$, $\delta=1-|\zeta|$,
gives convergence at Lebesgue points by dyadic arc splitting.

For each of these three nonvanishing bounded functions $F$ on the
disk, $-\log|F|$ is nonnegative harmonic. Its circle mean is the
finite number $-\log|F(0)|$. If the nontangential boundary value of
$F$ were zero on a set of positive $m$-measure, its radial values
would also tend to zero there. Fatou's lemma applied to
$-\log|F(r\xi)|$ would then force its circle means to be infinite,
a contradiction. Thus each boundary value is nonzero almost
everywhere. Taking the intersection of these three full-measure
sets retains a single full set for all three functions.


Inversion gives finite nontangential limits of
$Z,W,\mathcal R$, on one fixed $m$-full set. They lie in
$\overline G\times\overline{G^*}$ and satisfy $e^{\mathcal R_b}=P(Z_b,W_b)$.

If such a base limit lay in $\mathscr P$, normalization properness
would trap the late radial tail in one of the finitely many branch
neighborhoods over that point. Connectedness of the tail prevents a
switch between disjoint neighborhoods. Shrinking them makes its lift
converge to an interior point of $S$. An evenly covered coordinate
disk there would then force the radial path in $\Delta$ to converge
to an interior point of $\Delta$, a contradiction. Thus at least one
coordinate reaches its original source wall. This is (4). Only
properness over product-interior compact sets was used.

### 7. One-sided full source traces and true sheet

Every finite product-closure point has a local holomorphic logarithm
$L_0$ of $P$. The actual reference fields
$u_0=V-HL_0/(4\pi)$, $v_0=V^\#-H^\#L_0/(4\pi)$ are sums of
entire terms and **separate single-logarithm** integrals. There is no
product of two singular logarithms. A source interval of length
$\varepsilon$ contributes
$O(\varepsilon(1+|\log\varepsilon|))$ uniformly to a log integral.
For its derivatives, write a smooth density $a(s)$ against $d\gamma$, subtract
its nearest-point value, and use

\[
|\gamma(s)-z|\ge c\sqrt{(s-s_0)^2+t^2},\qquad
|a(s)-a(s_0)|\le C|s-s_0|.
\]

The subtracted Cauchy integral is uniformly continuous up to the actual
side, and the constant part is its index plus a smooth cutoff term.
Repeated integration by parts using
$\partial_z(z-\gamma)^{-1}=-\gamma'^{-1}\partial_s(z-\gamma)^{-1}$
transfers every fixed further singular derivative to smooth densities.
The other coordinate and its fixed derivatives remain smooth parameters.
This proves joint one-sided $C^r$ regularity for every finite $r$,
also at simultaneous source corners. It neither continues the field
holomorphically through the wall nor invokes the additional M008
physical-diagonal barrier.

Consequently $V,V^\#,H,H^\#$ have the required one-sided traces.
Since $R-L_0\in2\pi i\mathbb Z$ on the late connected tail, it has
one fixed value there. Passing to the finite limits in (2) proves the
two complete endpoint equations, including at $H=0$.

Here is their explicit relation to the original jump formulas. Fix a
counterclockwise unit-speed source parameter $\gamma:[0,T]\to\Gamma$
and a cut $a_*=\gamma(0)$ outside the chart. For local choices
of $\log(z-a_*)$ and $\log(w-\bar a_*)$ set
\[
 \ell_z(s;z)=\log(z-a_*)+\int_0^s\frac{\gamma'(v)}{\gamma(v)-z}\,dv,
 \quad
 \ell_w(s;w)=\log(w-\bar a_*)+
 \int_0^s\frac{\overline{\gamma'(v)}}{\overline{\gamma(v)}-w}\,dv .
\]
The source derivatives of these functions are precisely those of
$\log(z-\gamma(s))$ and $\log(w-\overline{\gamma(s)})$.
Their source increments are $2\pi i$ and $-2\pi i$ on the two
interior coordinate domains and zero on the exterior domains.
Their exterior-minus-interior traces are respectively

\[
-2\pi i\,1_{s>t},\qquad +2\pi i\,1_{s>u}
\]

at $z=\gamma(t)$, $w=\overline{\gamma(u)}$. For $\sigma,\tau\in\{i,e\}$ define the full reference field by
\[
 U^{\sigma\tau}(z,w)=p(z,w)-\int_0^T E_k(t_{\gamma(s)})q(s)\,ds
 +\frac1{4\pi}\int_0^T J(t_{\gamma(s)})
       [\ell_z^\sigma(s;z)+\ell_w^\tau(s;w)]q(s)\,ds.
\]
The reflected field $U^{\#;\sigma\tau}$ replaces $p,E_k,q$ by
$p^{-1},E_k^c,\bar q$ and uses the SAME source logarithms.
Here $q(s)=q(\gamma(s))$. These define the mixed reference fields
$U^{ie},U^{ei}$ explicitly; a mixed branch has a source-cut
increment and is not replaced by a physical field. Put
$A_t[q](z,w)=\int_t^T J(t_{\gamma(s)}(z,w))q(s)\,ds$.
For this comparison choose $L_0$ to be the exterior product logarithm
determined by those compatible cut branches; its relation to the fixed
canonical $R$ is still exactly (5). The z-source reference trace is

\[
U^{ee}=U^{ie}-\frac i2A_t[q],\qquad
U^{\#;ee}=U^{\#;ie}-\frac i2A_t[\bar q].                 \tag{14}
\]

On a w-source face the complementary full relations are
\[
 U^{ee}=U^{ei}+\frac i2 A_u[q],\qquad
 U^{\#;ee}=U^{\#;ei}+\frac i2 A_u[\bar q].
\]
The signs follow by the oriented source winding: interior-minus-exterior
for the positive z contour is $2\pi i$, while the conjugate w contour
has the opposite orientation. The logarithmic singularities are integrable,
so the jump identities may be integrated even when both coordinates arrive.

The actual arriving sheet adds $-inH/2,-inH^\#/2$ to these same
reference expressions. Both resulting fields equal zero, with the
single integer already fixed by the arriving tail. At a corner choose the interior cut branches
conjugately on the physical interior, and use their compatible exterior
branch as the reference $L_0$. This determines, rather than frees, the
integer in (5). The full interior identity
$p=S_\Gamma q$ in $D$ complexifies to $U^{ii}=U^{\#;ii}=0$ on
$D\times D^*$; this uses uniqueness on the open real physical slice.
Thus the reference corner expressions are

\[
\frac i2\int_u^t J((\gamma(t)-\gamma(s))
(\overline{\gamma(u)}-\overline{\gamma(s)}))q(s)\,ds
\]

and its $\bar q$ companion. Explicitly the actual two equations there are
\[
 0=\frac i2\int_u^t J((\gamma(t)-\gamma(s))
   (\overline{\gamma(u)}-\overline{\gamma(s)}))q(s)\,ds-\frac{in}2H,
\]
\[
 0=\frac i2\int_u^t J((\gamma(t)-\gamma(s))
   (\overline{\gamma(u)}-\overline{\gamma(s)}))\overline{q(s)}\,ds
   -\frac{in}2H^\#.
\]
Since $-iH/2=(i/2)\int_0^T Jq\,ds$, and with the same identity
for $H^\#$, these retain precisely the oriented arc integral and its
actual integer number of full turns. Neither is a physical-diagonal norm.
The full $U^{ie}$ and $U^{ei}$ terms, both arc corrections, every
full-wall period and both phases remain present.

### 8. Marginals and reflection of the same angular measure

For nonnegative continuous $b_0$ on $\Gamma$, solve the bounded
exterior Dirichlet problem and call its solution $u_{b_0}$. Inversion
about $a_0$ makes this a bounded smooth Jordan-domain problem, including
the image of infinity as an interior point. Perron harmonic replacement
gives a harmonic solution; exterior tangent-disk logarithmic barriers
give continuity at every boundary point. Constants and the maximum
principle give positivity and boundedness. The disk mean for
$u_{b_0}(Z)$ and bounded convergence at the finite angular limits give

\[
\int u_{b_0}(b)\,d\mu=u_{b_0}(x_0)
=\int_\Gamma b_0\,d\omega_G^{x_0}.
\]

Define $\nu_z(B)=\mu\{b\in B\}$ for $B\subset\Gamma$.
The source-face contribution is $\int b_0\,d\nu_z$; all other
contributions are nonnegative. This proves (6) first for continuous
tests and then for Borel sets by regularity of finite Borel measures.
The same argument treats $w$.

In the inverted bounded domain, for a boundary point $a$, choose
$R_0$ greater than the domain diameter. The function
$\log(R_0/|y-a|)/\log(R_0/\varepsilon)$ bounds harmonic extensions
of $[0,1]$-valued boundary data supported near $a$, outside the
$\varepsilon$-disk. At an interior pole it tends to zero. Hence
harmonic measure has no point atoms. Domination proves the countable
source-point assertion for this actual $\mu$.

Reflection $(z,w)\mapsto(\bar w,\bar z)$ preserves the selected
component: it preserves the real starting germ and
$\mathcal D^\#=-\mathcal D$. It lifts to an antiholomorphic involution
of the normalization fixing $s_0$; the canonical logarithm transforms
to its conjugate by the identity theorem on the physical germ. Its
lift to the disk fixes zero and is an antiholomorphic disk automorphism.
It is a rotation followed by conjugation and preserves $m$. This proves the
stated reflection of $\mu$, without changing the original disk law.

## Proof, part IV: the exact original Green means and positive Mixed mass

### 9. Direct Green mean after the native zero-singular conclusion

The Poisson-kernel approximation at Lebesgue points identifies the
Herglotz density of $\sigma_z$ with respect to $m$ with the
nontangential boundary value of $\Re L_z$, and likewise for $w$.
At our finite endpoints those values are

\[
\log\frac{|b-a_0|}{\rho},\qquad
\log\frac{|c-\bar a_0|}{\rho}.
\]

Equation (7) says no singular part remains. Their integrals therefore
equal the full respective Herglotz masses, both
$\log(|x_0-a_0|/\rho)$. These are exact logarithmic means, not
power-moment estimates. The bounded harmonic pullback means from §8
give $\int h_G(b)\,d\mu=\int h_G(\bar c)\,d\mu=h_G(x_0)$.
Subtracting proves (8). The function $g_G$ vanishes at the wall,
has logarithmic growth at infinity and is strictly positive in $G$
by the minimum principle on large truncations and the strong principle.

Source-face support now implies that $g_G(b)>0$ only on
$\mathrm{Mixed}_w$, and $g_G(\bar c)>0$ only on
$\mathrm{Mixed}_z$, up to the fixed null set. Their positive finite
integrals force positive mass of both faces. This proves the positive
Mixed conclusion directly from the accepted native consumer and the
entrance, even without the historical corner contradiction.

This completes the stated general-pair application. The original author's
full historical C-v2 alternative is preserved in the companion historical
appendix, with its nested original statement and review scope. No conclusion
here depends on an independently asserted extension of that alternative.


### Proof-source scope

The reconstructed physical steps use the fixed historical tree
a3331d9111f12cbdccee1ec8171929016b26866d:
R001 BO/exposed/active geometry and the full source pairing
[HIST_G1_BO, HIST_G1_EXPOSED, HIST_G2_ACTIVE, HIST_G3_PAIRING];
R002 exact kernels, determinant and local normalization
[HIST_L_INTERFACE, HIST_SRC_GROWTH, HIST_L_LOG];
R002 complete source jumps and one-sided regularity
[HIST_SRC_JUMP, HIST_SRC_REGULARITY, HIST_SRC_LOCAL];
and R003 original angular arrivals, marginal domination and the bounded
Dirichlet construction
[HIST_A3_ARRIVAL, HIST_GA_GENERIC, HIST_A_BOUNDARY].
Their full paths, Git objects and SHA256 identities accompany the submission.
Each bearing argument is supplied inside this proof. Historical review
passages [HIST_G_REVIEW_PDE, HIST_G_REVIEW_PHYS] describe the earlier scope;
they are not additional mathematical premises.

The ONLY native predecessor invocations are fact_ids e4c1af8963ee1d40
and 45afb76ace565c1e, at the exact interface in §5. The latter's predecessor
f783607d295976c1 is inherited through that fact, not reapplied with a changed
geometric statement. The public inputs are the fully stated DLMF
Wronskian, order-zero series and positive-real asymptotics, and Huang's
hyperbolic uniformization statement with the exhibited bounded holomorphic
coordinate; their source identifiers are given at the corresponding steps.
No statement from the historical C-v2 alternative is a premise.

