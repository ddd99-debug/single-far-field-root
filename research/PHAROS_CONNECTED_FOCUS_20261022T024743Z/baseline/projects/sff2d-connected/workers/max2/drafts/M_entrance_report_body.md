## Complete submitted statement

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

## Complete submitted proof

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

## Complete submitted structured references

```json
[
  {
    "key": "HIST_G1_BO",
    "authors": [
      "Rethlas CB2D R001 lane C"
    ],
    "title": "Boundary finite order and its planar Helmholtz bridge",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-G1_BO",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R001/results/math/C/BOUNDARY_ORDER_AND_TRANSFER.md",
    "git_blob": "29c64822cc7eb200e34c44ebe620c3416909a8fa",
    "sha256": "d64cb362dcdfa74ddf74120229916edd58dd3ffbe8c8a6746b6e1f5ee218926e",
    "cited_for": "Full finite-order input for accessible tangency exclusion; internal reconstructed step in §2.",
    "actual_read": "full",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package",
    "author_package_read": "full"
  },
  {
    "key": "HIST_G1_EXPOSED",
    "authors": [
      "Rethlas CB2D R001 lane C"
    ],
    "title": "Exposed comparison boundary as a finite arc graph",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-G1_EXPOSED",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R001/results/math/C/EXPOSED_GEOMETRY_DRAFT.md",
    "git_blob": "a01892619a6a47c0cf6d5e8006890d0bdad14d63",
    "sha256": "408e35a9fcea89f2db7d6999c027a0713424c014e6eedd6d007720970b0c77d3",
    "cited_for": "Full arbitrary equal-data-pair exposed geometry, with hidden fluid retained; §2.",
    "actual_read": "full; obsolete BO-missing prose is superseded by G1_BO",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package",
    "author_package_read": "full; obsolete BO-missing prose is superseded by G1_BO"
  },
  {
    "key": "HIST_G2_ACTIVE",
    "authors": [
      "Rethlas CB2D R001 lane C"
    ],
    "title": "Complete active comparison domains and filled envelope",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-G2_ACTIVE",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R001/results/math/C/ACTIVE_FILLED_CELLS.md",
    "git_blob": "907f5547201231d667fae99b3ae2f18c7a53e57c",
    "sha256": "a4fa7516f7641f013c7a6740c4af76efa4bd06ca3d348d31e3c5e717c5aed990",
    "cited_for": "Strict-nested/nonnested dichotomy and complete L2 envelope density, no vertex point source; §§2–3.",
    "actual_read": "full, especially §8",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package",
    "author_package_read": "full, especially §8"
  },
  {
    "key": "HIST_G3_PAIRING",
    "authors": [
      "Rethlas CB2D R001 lane B"
    ],
    "title": "Exact monodromy defect paid by the original source",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-G3_PAIRING",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R001/results/math/B/MONODROMY_SOURCE_PAIRING_001.md",
    "git_blob": "a08db29830a40280b2c768caffe7baa3c99c4a55",
    "sha256": "87a517d2dd9d04b4e9741f1f38370bf79e0c46c54b1eaf061bb4ade5a4390d42",
    "cited_for": "Common entire H, full far-field pairing and F nonzero; §§1,3. No wall/deck return imported.",
    "actual_read": "full",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package",
    "author_package_read": "full"
  },
  {
    "key": "HIST_G_REVIEW_PDE",
    "authors": [
      "Rethlas CB2D R001 PDE reviewer"
    ],
    "title": "Independent R001 first report",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-G_REVIEW_PDE",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R001/results/reviews/pde_review/FIRST_REPORT.md",
    "git_blob": "5dcdb4adca3f839c5d02f609ee1fc4970aa18348",
    "sha256": "431b211dac8f00626bc6138f39893b96f995bbd1d3bcea0274f9878b3eacc6b8",
    "cited_for": "Actual S3 and S6 review scope supporting the historical baseline; no native acceptance implied.",
    "actual_read": "§5 S3 lines90–108 and §8 S6 lines148–170",
    "evidence_status": "historical scoped informal review, not native fact",
    "author_package_read": "§5 S3 lines90–108 and §8 S6 lines148–170"
  },
  {
    "key": "HIST_G_REVIEW_PHYS",
    "authors": [
      "Rethlas CB2D R001 physics reviewer"
    ],
    "title": "Independent R001 first report",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-G_REVIEW_PHYS",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R001/results/reviews/physics_review/FIRST_REPORT.md",
    "git_blob": "e44c9e6a22614c35d545d76d463d5675a1697ed5",
    "sha256": "e2a81cd53aeecf9804283681c7aa6e0548f6642600d371c4e91efb6502875eb0",
    "cited_for": "Independent full-geometry/envelope/source-pairing review scope, S3 and S6.",
    "actual_read": "S3 lines87–110 and S6 lines140–154",
    "evidence_status": "historical scoped informal review, not native fact",
    "author_package_read": "S3 lines87–110 and S6 lines140–154"
  },
  {
    "key": "HIST_L_LOG",
    "authors": [
      "Rethlas CB2D R002 lane M"
    ],
    "title": "Actual-source logarithmic lift of the full wall component",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-L_LOG",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R002/results/math/M_GLOBAL_LOG_LIFT_004.md",
    "git_blob": "0355b07c29d7201d04760a243a0c7b0b7ea97df1",
    "sha256": "780edeb09f6c76a107cc8198fedcbe8857633cd24c04445bf3806caab5e0e1ea",
    "cited_for": "Single-source determinant nontriviality, full selected component and local finite normalization. Canonical R is consumed through native e4; §§4–5.",
    "actual_read": "full",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package",
    "author_package_read": "full"
  },
  {
    "key": "HIST_L_INTERFACE",
    "authors": [
      "Rethlas CB2D R002 lane I"
    ],
    "title": "Independent reconstruction of three original interfaces",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-L_INTERFACE",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R002/results/lanes/I/INTERFACE_CHECK.md",
    "git_blob": "4b8be7a4ebfa574f8df09f8b6ada7f12da99061c",
    "sha256": "82b26f58160a90051dbec1908afb752260b5b0a3645b7dd232d411afd61fdb72",
    "cited_for": "Local analytic zero germ in actual open fluid; physical complete-source normalization and all-mode Wronskian. Complete annular-kernel equivalence is not needed for nonnested entrance.",
    "actual_read": "full",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package",
    "author_package_read": "full"
  },
  {
    "key": "HIST_SRC_GROWTH",
    "authors": [
      "Rethlas CB2D R002 lane I"
    ],
    "title": "Global characteristic product domain and exact source-growth boundary",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-SRC_GROWTH",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md",
    "git_blob": "9cf11d74d937a29e2cb816b7fb737f0efc677e3d",
    "sha256": "e6f55def0a64e49d7b0180d9492a5f66aed21187eb769c8b5eb896824da801dc",
    "cited_for": "Exact J/E/log kernels, full reciprocal source rows, exterior winding topology; §§4,7.",
    "actual_read": "full; no infinity-exclusion assertion imported",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package",
    "author_package_read": "full; no infinity-exclusion assertion imported"
  },
  {
    "key": "HIST_SRC_JUMP",
    "authors": [
      "Rethlas CB2D R002 lane N2b"
    ],
    "title": "Full characteristic boundary jumps from the original interior identity",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-SRC_JUMP",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md",
    "git_blob": "a3c5602254a419544e56e7e60d09bb06f4a5c681",
    "sha256": "f2f9683713a76ecf89fe7ea2d066152b1ed5b9d6e0161aa29a50f127988890e3",
    "cited_for": "Single-log one-sided traces, full mixed reference and arc terms, actual sheet periods; §7.",
    "actual_read": "full",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package",
    "author_package_read": "full"
  },
  {
    "key": "HIST_A3_ARRIVAL",
    "authors": [
      "Rethlas CB2D R003 lane M"
    ],
    "title": "Angular realization of the actual source-boundary arrival measure",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-A3_ARRIVAL",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R003/results/math/M_ANGULAR_ARRIVALS_001.md",
    "git_blob": "8a3e263ce9393098287f4b095ffe14bb54e881fd",
    "sha256": "5af2132d1a9fe2d31d9995a744b34f2e4fa7e910b13ff5c48ea9d8063f3c3ffe",
    "cited_for": "Original based disk, finite angular triples, local normalization properness and reflection; §§5–8. The present proof supplies nonzero bounded boundary values directly by harmonic log means and Fatou.",
    "actual_read": "full",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package",
    "author_package_read": "full"
  },
  {
    "key": "HIST_GA_GENERIC",
    "authors": [
      "Rethlas CB2D R003 lane M"
    ],
    "title": "Generic source phase and source-diagonal arrivals",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-GA_GENERIC",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R003/results/math/M_GENERIC_SOURCE_ARRIVALS_003.md",
    "git_blob": "f5c9fac57ffa3a263039c866023b494e4965d1b0",
    "sha256": "a532186f0cf18e7154f716290ae635503cc6f06f256ac1246f3b907e6738e9e8",
    "cited_for": "ONLY same-angular-measure harmonic marginal domination and source-point nonatomicity; §8.",
    "actual_read": "full read; q-zero and physical-diagonal claims NOT imported",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package",
    "author_package_read": "full read; q-zero and physical-diagonal claims NOT imported"
  },
  {
    "key": "HIST_SRC_REGULARITY",
    "authors": [
      "Rethlas CB2D R002 lane M"
    ],
    "title": "Physical diagonal corner barrier for the actual lifted component",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-SRC_REGULARITY",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R002/results/math/M_DIAGONAL_CORNER_BARRIER_008.md",
    "git_blob": "067402bdd62a5fd88edb0be7443c541d7be9aa2f",
    "sha256": "1bda437630ff3671790a918fe82fb9d48010cbab29efc9c1dc4c75798f790e6f",
    "cited_for": "ONLY separate-single-log joint one-sided smooth regularity in §7; no physical-diagonal exclusion is imported.",
    "actual_read": "full98 lines read, regularity subsection alone used",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package",
    "author_package_read": "full98 lines read, regularity subsection alone used"
  },
  {
    "key": "HIST_SRC_LOCAL",
    "authors": [
      "Rethlas CB2D R004 lane A"
    ],
    "title": "Reconstruction of actual one-sided source charts",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-SRC_LOCAL",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R004/results/lanes/R004_A_SOURCE_CONSTANT/LOCAL_SOURCE_CHART_003.md",
    "git_blob": "dec24d28fbfdeef5d0aff03b863713eb97e965aa",
    "sha256": "052a026c12c7c69175a4cbe0aa4dd0e6b7bf5be555cd045bc8573e98deb8f316",
    "cited_for": "ONLY the complete reference fields on a genuine one-sided product chart in §7; action and isolated-zero claims are excluded.",
    "actual_read": "lines1–95 read; §1 and reference u0/v0 definitions used; action/isolated-triple assertions excluded",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package",
    "author_package_read": "lines1–95 read; §1 and reference u0/v0 definitions used; action/isolated-triple assertions excluded"
  },
  {
    "key": "HIST_A_BOUNDARY",
    "authors": [
      "Rethlas CB2D R003 lane A"
    ],
    "title": "Finite-source finite-sheet boundary measure for the actual component",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-A_BOUNDARY",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R003/results/reviews/joined_scope/frozen/A_BOUNDARY_MEASURE_001.md",
    "git_blob": "f9bcaa6bf19f6a69aee36ca82a889c7b8cbe99c1",
    "sha256": "8d1b0caa1b2babee5718bf20466f82c22933fb7d5280142c2a3452ddf2e00208",
    "cited_for": "ONLY the smooth bounded-domain Perron/barrier proof in Lemma A.1, used by inversion for §8. No exhaustion law is used.",
    "actual_read": "lines1–122 read; Perron/barrier portion in LemmaA.1 used",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package",
    "author_package_read": "lines1–122 read; Perron/barrier portion in LemmaA.1 used"
  },
  {
    "key": "NIST_DLMF",
    "authors": [
      "NIST Digital Library of Mathematical Functions"
    ],
    "title": "Chapter 10: Bessel Functions",
    "year": 2026,
    "arxiv": null,
    "paper_id": "NIST-DLMF",
    "version": "1.2.8, release2026-09-15",
    "url": "https://dlmf.nist.gov/10",
    "theorem_id": "10.5.3; 10.8.2; 10.17.3, 10.17.5 and 10.17(iii)",
    "cited_for": "Exact integer Wronskian; exact J0/Y0 logarithm decomposition; fixed-order positive-real Bessel/Hankel asymptotics for the planar far-field normalization and four-frequency determinant proof.",
    "actual_read": "Fresh primary HTML §10.5, §10.8, §10.17(i),(iii), and current index version1.2.8 release2026-09-15; exact formulas and conditions checked.",
    "search_grounding": "Historical primary references read first; public primary current pages checked directly. DLMF is not an arXiv paper.",
    "author_package_read": "Primary web10.5,10.8,10.17 formula/context. The direct .tex endpoint returned unsupported-content-type; the full HTML formula was read instead."
  },
  {
    "key": "Huang_Uniformization",
    "authors": [
      "Xiaojun Huang"
    ],
    "title": "Lectures Notes on Complex Variables II",
    "arxiv": null,
    "paper_id": "Huang-Complex-Variables-II",
    "url": "https://sites.math.rutgers.edu/~sussmann/lectures-on-complex-variables.pdf",
    "theorem_id": "Definition3.3.1, Lemma3.3.3, Theorem3.3.4 with §3.2",
    "cited_for": "A simply connected Riemann surface admitting a bounded nonconstant holomorphic function is biholomorphic to the disk. The actual coordinate rho/(z-a0) supplies the hypothesis. Uses corrected Green-pole and conjugate-period signs, not the false arbitrary-hyperbolic-surface bounded-harmonic converse.",
    "actual_read": "Fresh full §§3.2–3.3, local downloads/Huang_Complex_Variables_II.txt lines2726–3040; PDF downloaded/extracted once in this round.",
    "search_grounding": "Fresh search_arxiv_theorems exact uniformization query returned unrelated math/0701302,1703.07243,2104.14162; none used. Exact Rutgers primary text supplies the statement and proof with corrected displayed typos.",
    "author_package_read": "Full §3.2–3.3, local extracted text2726–3040, PDF pp57–63. Downloaded and extracted once this round."
  }
]
```

## Independent critical audit and exact reading ledger

# Independent adoption audit — max2, general physical-source application

Status before native gate: COMPLETE ADOPTED CANDIDATE, UNVERIFIED.
This is the one whole application assigned in the active TASK.md. No separate
geometry, Poisson, trace or logarithm lemma is submitted.

## Exact adopted scope and change from the author package

The statement keeps every physical and analytic conclusion of the requested
application: arbitrary distinct hypothetical admissible equal-full-far-field
pairs, nested or nonnested; one fixed complete original smooth source; one
selected exposed physical open zero germ; the full reduced irreducible
determinant component and connected normalization; the physical basepoint;
one original based universal disk; canonical R and both individual source
rows; a single full set of finite angular triples; original probability,
source faces, true arriving integers, all one-sided source terms, harmonic
marginal domination and reflection; zero singular parts and the two exact
strictly positive Green means. Neither half-order moments nor zero Mixed nor
uniqueness is asserted.

The ONLY statement-level removal is the redundant additional sentence claiming
that the historical C-v2 proof independently extends to the new entrance.
TASK expressly permits the short direct Green-mean proof from accepted45.
The full original §§10–14 and their scope paragraph are preserved verbatim in
M_entrance_historical_appendix.md with all 25 original reference records.
The original C-v2 and both old full reviews remain a high-confidence nested
baseline. Their mathematical status is not downgraded because they are not
native facts. Their independent extension is not a premise or additional
claim of this submission.

Internal proof refinements:
- Expanded the weighted-center ball comparison, exact logarithmic radius
  ratio and dyadic product establishing finite boundary order.
- Made nontriviality of every fixed real phase explicit along cd+Re,
  with e perpendicular to d, to avoid a far-field cancellation shortcut.
- Replaced unnecessary no-growth angular uniqueness by the finite mean of
  -log|F| for each of the three nowhere-zero bounded coordinates and Fatou.
  All angular limits still come from the full bounded-function Fatou argument.
- Defined both source-cut logarithms and all four reference fields. Retained
  both ie/ei source-face formulas, opposite jump signs, both phases, and
  both explicit corner arc-plus-full-period equations with the actual integer.
- Stated the exact order-zero outgoing Hankel asymptotic used in the
  far-field conversion. No constants or physical hypotheses changed.

## Critical mathematical checks

1. R001 finite-order and exposed geometry. The weighted harmonic lift is in
dimension three only as an auxiliary PDE proof for the original planar
solution. The boundary sign is positive after moving the Rellich term;
the center displacement Ar² works up to s=r-Ar². The two center weight
comparisons have the required directions. The dyadic product converges.
Tangential divided differences use actual fluid segments on accumulating
open gap sets. Their jets force both planar harmonic Cauchy jets to vanish,
contradicting finite order. Both same- and opposite-normal accessible
tangencies are treated. Common-arc propagation uses the connected original
wall. Compact transverse accessible intersections are finite; hidden
intersections and hidden common fluid are not removed or equated.

2. Filled envelope and selection. Disjoint closed materials would let the
actual fields glue to an entire outgoing perturbation of the same unit
plane. The all-integer Bessel/Hankel Wronskian excludes it. Hence the filled
union is connected and its finite exposed degree-two graph has one Jordan
boundary. Its conormal is the inherited actual q_i on every exposed arc;
both original gradients vanish at each accessible transverse vertex.
Zero trace and weak integration by parts leave only the L² wall density,
with no delta derivative or vertex point mass. The nonzero pairing is
-int|F_old|²/(2pi)=-4k int|F_new|². It selects H_F q_other nonzero on an
exposed open arc in the chosen source's actual open fluid. The envelope
ends its role there. It is never substituted for the complete smooth source.

3. Germ and determinant. A nonzero physical normal derivative gives an
analytic zero arc via a real phase and the analytic implicit theorem.
Its two characteristic derivatives are nonzero, and BOTH phases vanish
on its complexification. The four-frequency determinant proof excludes
identical vanishing for the one coefficient-one plane at directions with
d.theta outside {-1,0,1}; continuity fills the four exceptional directions.
No old whole outer-wall statement is applied to a nonnested hidden wall.

4. Full normalization and universal cover. The reduced global irreducible
component carrying the open germ is retained. Finite local branch disks
give normalization properness only over AMBIENT product-interior compact
sets. No global coordinate degree or coordinate properness is asserted.
The universal cover has the explicit bounded nonconstant holomorphic
coordinate rho/(z-a0); thus the correctly scoped hyperbolic uniformization
theorem supplies the disk. Huang's bounded-subharmonic definition is met.
The typo-laden arbitrary-surface bounded-harmonic converse is not used.
The corrected Green pole and period signs are recorded.

5. Fresh native statement comparison. Fact e4c1af8963ee1d40 and fact
45afb76ace565c1e were freshly fetched. Both explicit interfaces are matched
object by object: exact q,k,d,p,J,E,Ec, complete source wall, connected
normalization, determinant zero, H not identically zero, open physical germ,
physical conjugate basepoint, calibrated local logarithm, original cover.
The phrase “second complete zero-wall germ” in45 is instantiated by an
open germ originating on the second complete ORIGINAL wall. Its explicit
interface requires that germ, not containment of the entire second wall.
The proof invokes no altered version of inherited f783607d295976c1.
No decisive independent adoption gap was found; the native verifier remains
the sole promotion gate.

6. Original arrivals and true traces. The SAME cover is used throughout.
The bounded f,g,h have almost-everywhere nontangential limits and nonzero
boundary values by their positive harmonic log means. Their inverse formulas
give finite Z,W,R on one full set. Local normalization properness and an
evenly covered disk exclude interior product limits. The late connected
tail fixes n=(R-L0)/(2pi i) before passage to the endpoint. The smooth
single-log integral proof gives joint one-sided traces; no holomorphic
continuation through a smooth wall or generic-point substitution is used.
The complete ie/ei, arc and full-period terms survive on both source rows.

7. Original law and marginal domination. Bounded Dirichlet means are pulled
back to this disk and passed by bounded convergence at its finite angular
limits. Nonnegative interior contributions give inequalities, not an
unjustified identification with harmonic measure or an exhaustion limit.
The point-capacity logarithmic barrier gives nonatomicity. Reflection
preserves the selected component, canonical real-start logarithm and the
based disk law. No new component or probability is selected.

8. Direct positive Mixed consumer. Accepted45 removes each singular
Herglotz part. Therefore each coordinate-log boundary mean equals its
full mass at the physical base. Subtract the bounded exterior Dirichlet
mean to obtain exactly int g_G(b)=int g_G(bar c)=g_G(x0)>0.
Source-face support places these positive integrands only on their
respective opposite Mixed faces. This proves BOTH faces have positive
mass. No half-moment, uniform Hardy estimate, source-free example, or
historical corner-only contradiction is needed.

## Exact reading ledger

- Current TASK, fixed PROBLEM, current expert_guidance/GUIDANCE, and the
  launch/history START_HERE files. The newer active assignment and current
  guidance supersede the quoted old operational limits in historical entries.
- Own local notes/events recalled. Indexed gm_search and fact_search used;
  full GM de9b90e91fe73c7c and current author payload were retrieved.
- Complete 1116-line author manuscript, including §§10–14; complete author
  audit; all 25 reference records; report header, completion addendum and
  embedded bodies. A byte-level inclusion check confirms the exact manuscript
  and audit are embedded in the current 1410-line report155739. Their full
  read text is reused for the embedded copies, rather than pretending to
  reread duplicate text. The final payload's only post-GM proof change was
  the documented Markdown composition wording.
- Fresh full native predecessor STATEMENTS read. Their proof bodies were
  fetched for availability, but no claim is made to have freshly reread
  their complete proofs; they were independently adopted in earlier rounds.
- Exact fixed-tree originals fully read: R001 BO, EXPOSED_GEOMETRY_DRAFT,
  ACTIVE_FILLED_CELLS, MONODROMY_SOURCE_PAIRING; R002 M004, I/INTERFACE_CHECK,
  I/GLOBAL_PRODUCT_SOURCE_GROWTH, N2b/CHARACTERISTIC_BOUNDARY_JUMPS; R003
  M_ANGULAR_ARRIVALS and M_GENERIC_SOURCE_ARRIVALS.
- Original R001 reviewer passages freshly read: PDE S3 lines90–108 and S6
  lines148–170; physics S3 lines87–110 and S6 lines140–154. Other portions of
  these complete reports are not described as freshly read.
- R002 M008 fully read, only its one-sided source regularity used. R004
  LOCAL_SOURCE_CHART lines1–95 read, only §1/reference fields used.
  R003 A_BOUNDARY lines1–122 read, only its bounded Perron/barrier construction
  used; no exhaustion-law theorem is imported.
- The complete old C-v2, R1 and R2 original files are preserved and their
  supplied hashes freshly verified. They are not carrying dependencies of
  this gate. This round reads their author's full §§10–14 reconstruction,
  provenance and scope ledger; it does not claim a fresh line-by-line reread
  of all eight alternative-only historical files.
- Fresh public primary DLMF §10.5, §10.8, §10.17(i),(iii), including the
  all-index Wronskian, exact order-zero log series, positive-real asymptotic
  remainder conditions. Current root confirms version1.2.8,2026-09-15.
- Fresh public Huang PDF downloaded once and text extracted once:
  downloads/Huang_Complex_Variables_II.txt lines2726–3040, full §§3.2–3.3.
  Definition3.3.1, Lemma3.3.3 and Theorem3.3.4 were checked with proof and
  corrected signs. The fresh exact Matlas query returned unrelated
  math/0701302,1703.07243,2104.14162; none is cited as supplying uniformization.
- Initial combined tool outputs were too long and truncated. The affected
  candidate/source passages were reread individually. The ledger counts
  the completed repaired reads, not the initial truncated response.

## Fixed-source identity preservation

All 23 historical records in the original25-reference package were extracted
from exactly tree a3331d9111f12cbdccee1ec8171929016b26866d using their listed
paths. Both their Git blob SHA1 and SHA256 values were recomputed and matched.
This is document provenance, not mathematical computation or a renewed corpus
proof. Exact records and copies are in downloads/M_entrance_provenance.json
and downloads/M_entrance_sources/.

C-v2: b856878f894902e69864163a3562f9f5e6eb9c2ba9b390b88d0d23e14624fafb.
R1: f9616ac5a541c753f654132c3fd707dbdebace50ae203e0984276a89a640ca1a.
R2: 6812876bc941d51e80a9ccce358327019ade58021e496efd6e7c41e173ca1246.

## Remaining target and operational boundary

Route worth continuing: yes. This theorem supplies the general physical
consumer of45 that was previously an explicit interface hypothesis.
It does not establish the original half-order endpoint moment or any
source estimate incompatible with positive Mixed mass. Those remain the
first terminal obligations toward fixed-one-plane uniqueness.

Connectedness is used at own-exterior continuation, full-wall common-arc
propagation, Jordan winding/logarithms and the complete normalization.
C093–C095 remain positive methodological benchmarks for local analytic
inputs, finite same-unit-plane realization and joint self-consistency;
no three-dimensional construction or formula is imported here.

No actors, mathematical computation, physical counterexample construction,
external messaging/upload, Goal/model/account changes, or other workers'
private-memory reads occurred. The assigned gate is one complete candidate
and necessary same-candidate repairs, followed by a full report, explicit
RELEASE and end of this round. No autonomous successor is authorized.

## Complete preserved historical alternative and original references

# Preserved historical C-v2 mechanism and scope audit

This file preserves the author's §§10–14 and terminal scope discussion verbatim.
The original C-v2 statement and both complete historical reviews are strictly
nested. They remain a high-confidence historical baseline with their exact
fixed-tree and hash identities. The author proposed a general-entrance scope
transfer below; this round's adopted theorem does not assert or require that
independent transfer. Its positive Mixed conclusion is proved directly by
accepted45 and the exact Green means. This appendix is retained research
material, not an additional submitted theorem or native proof premise.

## Verbatim author alternative

### 10. One fixed detector, regular mixed collars and good corners

At a regular point of the starting physical complexification write
$\mathcal D=a(z,w)(w-s(z))^{m_0}$, with $a\ne0,s'\ne0$.
Choose the integer $m_0\ge1$ once and put

\[
\mathcal T=\partial_z^{m_0-1}\mathcal D.
\]

Its first transverse term is
$m_0!a(-s')^{m_0-1}(w-s(z))$. Hence
$\mathcal T|_S=0$ by identity continuation, while
$\mathcal T_z|_S$ and $\mathcal T_w|_S$ are not identically zero.
The fixed finite derivative regularity in §7 and angular uniqueness in
§6 imply $\mathcal T_z\mathcal T_w\ne0$ at almost every arrival.
Also $H,H^\#\ne0$ almost everywhere, since both are nonzero at the
physical starting germ. These are finitely many fixed exceptional sets.

At a good mixed endpoint, a real extension of $\mathcal T$ across the
one source wall and the real implicit theorem give $w=\phi(z)$,
holomorphic on the true fluid side with smooth one-sided derivatives
and $\phi'=-\mathcal T_z/\mathcal T_w\ne0$. For any fixed order $r$,
one obtains the extension by finite normal reflection with coefficients
$\sum_{h=1}^{r+1}c_h(-h)^q=1$, $0\le q\le r$.
Implicit uniqueness identifies the graphs for different $r$ on their
actual side. The arriving branch supplies an open subset of this graph
belonging to $C$. Both phase functions on its fixed local integer
sheet vanish there and hence on the connected actual collar. Closedness
of $C$ and analytic continuation retain the same component and its
regular normalization lift. No curve is continued through material.

For corners choose a **single $C^2$** extension in both normal
variables. Let $\gamma$ be counterclockwise arclength, $\tau=\gamma'$,
$\nu=-i\tau$. The real implicit graph has complex-linear differential
$-\mathcal T_z/\mathcal T_w$ at the corner, because its one-sided
Cauchy-Riemann jets are those of the holomorphic function. The two real
columns of the source-pair map are
$\mathcal T_z\tau(t),\mathcal T_w\overline{\tau(u)}$.
Transverse zeros are isolated and hence countable. Their source-point
projections are null by §8. At the remaining good corners

\[
\lambda=-\frac{\mathcal T_z\tau(t)}
 {\mathcal T_w\overline{\tau(u)}}\in\mathbb R\setminus\{0\}.
\]

Write $z=\gamma(s)+r\nu(s)$, and let $\delta_*(w)$ be signed
distance positive on $G^*$. Along the graph,
$\partial_r\delta_*(\phi(z))=-\lambda$ at the contact.
If $\lambda>0$, the true fluid graph region is $0<r<h(s)$.
The open set ${h>0}$ is a countable union of intervals. A late
continuous radial arriving path stays in one of their strips and can
reach $r=h(s)=0$ only at that interval's endpoint. Countably many
charts therefore give countably many such accessible source points;
their mass is zero. Accumulating distinct strips do not provide an
accessible path switching among them.

It follows that $\lambda<0$ at almost every corner. Its actual graph
domain is the connected Lipschitz epigraph

\[
r>\max(0,h(s)),\qquad h(s_*)=h'(s_*)=0,                 \tag{15}
\]

where $s_*$ is the z-source parameter of the corner, truncated at a
small common upper height. Both phases, the same
component, and the same arriving local integer continue from the
actual open branch throughout this connected true-fluid graph. This
is exactly the fixed-$C^2$ M005_v2 result. It assumes neither finite
source contact sets nor a global circle correspondence.

### 11. High-sheet good corners force an entire critical point

Let good corner bases $b_j\to b$ have actual integers
$|N_j|\to\infty$, where
$N=(R_b-\operatorname{Log}P(b))/(2\pi i)$ and
$\operatorname{Arg}\in(-\pi,\pi]$. Here $b_j,b$ denote base pairs;
write $b=(\gamma(s_*),\overline{\gamma(t_*)})$.
Fix one product source chart around $b$, one local $L_0$, and the
reference fields $u_0,v_0$ from §7. The local actual $n_j$ differs from $N_j$ by a bounded
amount. The full equations give

\[
u_0(b_j)-\tfrac i2n_jH(b_j)=0,\qquad
v_0(b_j)-\tfrac i2n_jH^\#(b_j)=0.
\]

Bounded reference traces imply $H(b)=H^\#(b)=0$.
Suppose both $H_z(b),H_w(b)$ are nonzero. Extend $u_0$ once as a
real $C^2$ function and apply the parameter implicit theorem to

\[
H+2i\varepsilon u_{0,\rm ext}=0.
\]

It gives graphs $w=\phi_\varepsilon(z,\bar z)$ on one common
neighborhood, converging in $C^1$ to the holomorphic regular $H$-zero
graph at $\varepsilon=0$. Put $\phi_j=\phi_{1/n_j}$.
On the actual fluid part the graph equation is exactly
$(2i/n_j)\mathcal U_{n_j}=0$; hence the graph is holomorphic there.
Implicit uniqueness matches it with the actual good-corner graph on an
open arriving piece. Their continuous first derivatives therefore
agree at the endpoint. The actual negative tangent ratios converge to

\[
\lambda_0=-\frac{H_z(b)\tau(s_*)}
 {H_w(b)\overline{\tau(t_*)}}<0,
\]

where nonzero finite numerator and denominator make the limit strictly
negative. No regularity of the old detector at $b$ is assumed.

For $a_j(s,r)=\delta_*(\phi_j(\gamma(s)+r\nu(s)))$, uniform $C^1$
convergence gives $\partial_ra_j\ge c>0$ on one fixed rectangle.
Its roots $r=h_j(s)$ converge uniformly to $h_0$. Shrink one common
interval and choose a fixed height $\eta>0$ so
$|h_j|<\eta/2$. The true-fluid graph domains are exactly

\[
E_j=\{(s,r):s\in I,\ \max(0,h_j(s))<r<\eta\}.
\]

They are connected and contain the common rectangle
$I\times(3\eta/4,7\eta/8)$. On that rectangle both coordinates
have fixed positive distance from their source walls. A fixed $z_*$
there yields bases $(z_*,\phi_j(z_*))$ in a common compact subset
of $\mathscr P$.

Each late actual arriving tail enters its $E_j$. The second full
phase is holomorphic and zero on its open actual branch, so is zero
throughout $E_j$. The connected graph stays in the selected $C$
and lifts through its normalization, including across any other-branch
crossing. Since $H$ is not identically zero on an open subset of $C$,
the quotient identifies its canonical $R=L_0+2\pi i n_j$ on that
lift. These unbounded $R$-values over one product-interior compact
contradict properness of the normalization and continuity of $R$.
Thus every such high-sheet limit lies in

\[
\mathcal Z=\{H=H^\#=0,\ H_zH_w=0\}\subset\mathbb C^2.   \tag{16}
\]

### 12. The critical set is discrete, including multiplicities

The entire source satisfies

\[
H_{zw}=-(k^2/4)H,
\qquad H^\#(z,w)=\overline{H(\bar w,\bar z)}.
\]

If a local irreducible curve $B$ lay in (16), at its generic regular
point write $H=\chi^m a$, with $\chi$ reduced, $a\ne0$,
$d\chi\ne0$. For $m=1$, the critical-product condition gives
$\chi_z\chi_w=0$ on $B$. For $m\ge2$, the lowest-order term of
the displayed PDE after division by $\chi^{m-2}$ gives
$m(m-1)a\chi_z\chi_w=0$. One factor therefore vanishes identically
on the irreducible branch, making it a segment of a characteristic
horizontal or vertical line. Both entire $H,H^\#$ vanish on that
full line by the one-variable identity theorem. Reflection makes
$H$ vanish on the transverse conjugate line as well. At their crossing
write $H=\sum c_{pq}Z^pW^q$. The axis coefficients vanish and

\[
(p+1)(q+1)c_{p+1,q+1}=-(k^2/4)c_{pq}
\]

kills every coefficient by reduction to an axis, contradicting
$H\not\equiv0$. Accumulation at a singular point also creates such
a curve: the finite normalization branch disks of $H=0$ give a disk
with accumulating preimages, on which the pullbacks of $H^\#$ and
$H_zH_w$ then vanish identically. Thus $\mathcal Z$ is locally
discrete, and

\[
E_c=\mathcal Z\cap(\Gamma\times\Gamma^*)
\]

is finite. Curved components of $H=H^\#=0$ are allowed; only the
added critical set is discrete. By compactness and §11, actual
$|N|$ on the one fixed set of good corners is bounded outside every
neighborhood of $E_c$.

### 13. The original Green defect and positive weighted moments

This paragraph deliberately does not use (7). Suppose for the historical
C contradiction that $\mu(\mathrm{Mixed})=0$. Set

\[
A_0=R-2\log\rho,\quad a=A_0(s_0)>0,\quad
(A_0)_b=x+iy,\quad D_0=a-\int x\,d\mu.
\]

On $S$, $\Re A_0\ge\delta>0$, because
$\rho<\operatorname{dist}(a_0,\Gamma)$. On the compact source torus
also $x\le M$. Positive harmonic Fatou gives $\int x\le a$.
For each $t>0$, $tA_0/(t+A_0)$ is bounded holomorphic, so its mean
on the original disk is $ta/(t+a)$. Taking real parts gives

\[
\frac{ta}{t+a}=\int\frac{tx(t+x)}{(t+x)^2+y^2}\,d\mu
+\int\frac{ty^2}{(t+x)^2+y^2}\,d\mu.
\]

The first integrand is bounded by $x$ and converges to it. If
$f_t(y)=ty^2/(t^2+y^2)$, then

\[
0\le f_t(y)-\frac{ty^2}{(t+x)^2+y^2}
\le\frac{tx}{2t+x}\le x/2.
\]

The difference tends pointwise to zero. Dominated convergence gives

\[
\int f_t(y)\,d\mu\longrightarrow D_0.
\]

The bounded means for $h_G$ give the exact original defect identity

\[
D_0=2g_G(x_0)-\int[g_G(b)+g_G(\bar c)]\,d\mu.
\]

Under corner-only support its last integral is zero, so

\[
\int f_t(y)\,d\mu\longrightarrow2g_G(x_0)>0.            \tag{17}
\]

Write $\xi=e^{-(A_0)_b}=\rho^2/P(b,c)$, a continuous nonzero
function of the source-torus base. For an integer $m\ge1$ and
$t>2M+a+1$, put

\[
Q_t(z)=\frac{tz^2}{z^2-t^2},\qquad
B_{t,m}(z)=Q_t(z)(e^{-mz}-e^{-mt}).
\]

The positive pole $+t$ is removed, with value
$-mt^2e^{-mt}/2$; the pole $-t$ is outside $\Re z\ge\delta$.
For each fixed $t,m$, $B_{t,m}$ is bounded holomorphic there. Its
disk mean equals $B_{t,m}(a)\to0$. Moreover

\[
Q_t(iy)=f_t(y),\quad
Q_t'(z)=-\frac{2t^3z}{(z^2-t^2)^2},\quad
|Q_t'(s+iy)|\le16\quad(0\le s\le M<t/2).
\]

For the derivative bound use
$|(z-t)(z+t)|\ge t^2/4+y^2$ and
$|z|\le t\sqrt{1/4+(y/t)^2}$. Consequently
$|Q_t(x+iy)-f_t(y)|\le16M$, with pointwise limit zero.
Multiply by $\xi^m$ and use the fixed bound $16Me^{-m\delta}$ for
dominated convergence. The remaining correction obeys

\[
e^{-mt}\left|\int Q_t((A_0)_b)\,d\mu\right|
\le e^{-mt}(t+16M)\to0.
\]

Expanding the bounded mean therefore proves

\[
\int f_t(y)\xi^m\,d\mu\longrightarrow0\quad(m\ge1).     \tag{18}
\]

No absolute moment of $N$ was assumed and $f_t$ itself was not
used as a dominated-convergence majorant.

### 14. Finite-cluster contradiction and the scope transfer

Outside any neighborhood of $E_c$, good actual $|N|$ is bounded,
so $y=2\pi N+\operatorname{Arg}P$ is bounded there and $f_t(y)\to0$
uniformly. By (17) the positive measures $f_t(y)d\mu$ have uniformly
bounded total mass. Splitting near and away from $E_c$ now shows

\[
\int f_t(y)B(b,c)\,d\mu\to0
\]

for every continuous $B$ on the torus vanishing on $E_c$.
If $E_c$ is empty this already contradicts (17). Otherwise let
$\xi_1,\ldots,\xi_r$ be the distinct nonzero values of $\xi$ on
$E_c$, and put $P_*(X)=\prod_{j=1}^r(1-X/\xi_j)$.
Then $P_*(0)=1$, while $P_*(\xi)$ vanishes on $E_c$. The last
limit is zero for this $B$, but its finite polynomial expansion,
(17), and (18) give the strictly positive limit $2g_G(x_0)$.
This contradiction proves $\mu(\mathrm{Mixed})>0$.

Every step of §§10–14 consumed only: the complete single original
smooth source; the nonzero determinant and an $H\ne0$ open physical
common-zero germ; the full connected normalization proper over ambient
fluid compact sets; the canonical $R$; the original based disk and
its finite angular triples; actual one-sided source jets and source
marginal nonatomicity; the reflected entire Helmholtz pair; and the
physical basepoint $x_0\in G$. All were supplied in §§1–8 for either
geometry. No step consumed a closed second oval, a complete surrounding
annulus, equality in hidden common fluid, global finite coordinate
degree, or the extra physical-diagonal barrier. This is the precise
new application of the complete historically reviewed C proof.

## Scope and first unpaid arrow

The result is an existence-and-application theorem for one selected
original source and one selected full component. It does not assert
that every exposed germ has nonzero $H$, or that every determinant
component is physical. Selection occurs once, using (11). The original
finite-angle law is always $\beta_*m$, not an exhaustion law or an
arbitrarily chosen source-torus probability. The inequalities (6) are
domination, not marginal equality.

Finite physical exposed vertices are used only for the envelope
geometry and (11). They do not account for all complex source corners.
Corners remain in the measure; the proof never removes them by counting
physical vertices. The canonical logarithm has no asserted global sheet
bound, and normalization properness never becomes coordinate-projection
properness. All source corrections and actual endpoint integers remain.

The package supplies an actual general-pair consumer for native
45afb76ace565c1e and retains the full historical positive-Mixed mechanism.
The first unpaid terminal implication is still a quantified original
source argument excluding positive mass of these same Mixed arrivals,
or another contradiction on this same source/component. An original
half-order endpoint moment or the previous terminal-event energy estimate
has not been established here. The fixed single-plane-wave uniqueness
problem remains open in the present fact graph.

## Original complete reference ledger (author reading scopes)

```json
[
  {
    "key": "HIST_G1_BO",
    "authors": [
      "Rethlas CB2D R001 lane C"
    ],
    "title": "Boundary finite order and its planar Helmholtz bridge",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-G1_BO",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R001/results/math/C/BOUNDARY_ORDER_AND_TRANSFER.md",
    "git_blob": "29c64822cc7eb200e34c44ebe620c3416909a8fa",
    "sha256": "d64cb362dcdfa74ddf74120229916edd58dd3ffbe8c8a6746b6e1f5ee218926e",
    "cited_for": "Full finite-order input for accessible tangency exclusion; internal reconstructed step in §2.",
    "actual_read": "full",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_G1_EXPOSED",
    "authors": [
      "Rethlas CB2D R001 lane C"
    ],
    "title": "Exposed comparison boundary as a finite arc graph",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-G1_EXPOSED",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R001/results/math/C/EXPOSED_GEOMETRY_DRAFT.md",
    "git_blob": "a01892619a6a47c0cf6d5e8006890d0bdad14d63",
    "sha256": "408e35a9fcea89f2db7d6999c027a0713424c014e6eedd6d007720970b0c77d3",
    "cited_for": "Full arbitrary equal-data-pair exposed geometry, with hidden fluid retained; §2.",
    "actual_read": "full; obsolete BO-missing prose is superseded by G1_BO",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_G2_ACTIVE",
    "authors": [
      "Rethlas CB2D R001 lane C"
    ],
    "title": "Complete active comparison domains and filled envelope",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-G2_ACTIVE",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R001/results/math/C/ACTIVE_FILLED_CELLS.md",
    "git_blob": "907f5547201231d667fae99b3ae2f18c7a53e57c",
    "sha256": "a4fa7516f7641f013c7a6740c4af76efa4bd06ca3d348d31e3c5e717c5aed990",
    "cited_for": "Strict-nested/nonnested dichotomy and complete L2 envelope density, no vertex point source; §§2–3.",
    "actual_read": "full, especially §8",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_G3_PAIRING",
    "authors": [
      "Rethlas CB2D R001 lane B"
    ],
    "title": "Exact monodromy defect paid by the original source",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-G3_PAIRING",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R001/results/math/B/MONODROMY_SOURCE_PAIRING_001.md",
    "git_blob": "a08db29830a40280b2c768caffe7baa3c99c4a55",
    "sha256": "87a517d2dd9d04b4e9741f1f38370bf79e0c46c54b1eaf061bb4ade5a4390d42",
    "cited_for": "Common entire H, full far-field pairing and F nonzero; §§1,3. No wall/deck return imported.",
    "actual_read": "full",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_G_REVIEW_PDE",
    "authors": [
      "Rethlas CB2D R001 PDE reviewer"
    ],
    "title": "Independent R001 first report",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-G_REVIEW_PDE",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R001/results/reviews/pde_review/FIRST_REPORT.md",
    "git_blob": "5dcdb4adca3f839c5d02f609ee1fc4970aa18348",
    "sha256": "431b211dac8f00626bc6138f39893b96f995bbd1d3bcea0274f9878b3eacc6b8",
    "cited_for": "Actual S3 and S6 review scope supporting the historical baseline; no native acceptance implied.",
    "actual_read": "§5 S3 lines90–108 and §8 S6 lines148–170",
    "evidence_status": "historical scoped informal review, not native fact"
  },
  {
    "key": "HIST_G_REVIEW_PHYS",
    "authors": [
      "Rethlas CB2D R001 physics reviewer"
    ],
    "title": "Independent R001 first report",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-G_REVIEW_PHYS",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R001/results/reviews/physics_review/FIRST_REPORT.md",
    "git_blob": "e44c9e6a22614c35d545d76d463d5675a1697ed5",
    "sha256": "e2a81cd53aeecf9804283681c7aa6e0548f6642600d371c4e91efb6502875eb0",
    "cited_for": "Independent full-geometry/envelope/source-pairing review scope, S3 and S6.",
    "actual_read": "S3 lines87–110 and S6 lines140–154",
    "evidence_status": "historical scoped informal review, not native fact"
  },
  {
    "key": "HIST_L_LOG",
    "authors": [
      "Rethlas CB2D R002 lane M"
    ],
    "title": "Actual-source logarithmic lift of the full wall component",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-L_LOG",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R002/results/math/M_GLOBAL_LOG_LIFT_004.md",
    "git_blob": "0355b07c29d7201d04760a243a0c7b0b7ea97df1",
    "sha256": "780edeb09f6c76a107cc8198fedcbe8857633cd24c04445bf3806caab5e0e1ea",
    "cited_for": "Single-source determinant nontriviality, full selected component and local finite normalization. Canonical R is consumed through native e4; §§4–5.",
    "actual_read": "full",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_L_INTERFACE",
    "authors": [
      "Rethlas CB2D R002 lane I"
    ],
    "title": "Independent reconstruction of three original interfaces",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-L_INTERFACE",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R002/results/lanes/I/INTERFACE_CHECK.md",
    "git_blob": "4b8be7a4ebfa574f8df09f8b6ada7f12da99061c",
    "sha256": "82b26f58160a90051dbec1908afb752260b5b0a3645b7dd232d411afd61fdb72",
    "cited_for": "Local analytic zero germ in actual open fluid; physical complete-source normalization and all-mode Wronskian. Complete annular-kernel equivalence is not needed for nonnested entrance.",
    "actual_read": "full",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_SRC_GROWTH",
    "authors": [
      "Rethlas CB2D R002 lane I"
    ],
    "title": "Global characteristic product domain and exact source-growth boundary",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-SRC_GROWTH",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md",
    "git_blob": "9cf11d74d937a29e2cb816b7fb737f0efc677e3d",
    "sha256": "e6f55def0a64e49d7b0180d9492a5f66aed21187eb769c8b5eb896824da801dc",
    "cited_for": "Exact J/E/log kernels, full reciprocal source rows, exterior winding topology; §§4,7.",
    "actual_read": "full; no infinity-exclusion assertion imported",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_SRC_JUMP",
    "authors": [
      "Rethlas CB2D R002 lane N2b"
    ],
    "title": "Full characteristic boundary jumps from the original interior identity",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-SRC_JUMP",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md",
    "git_blob": "a3c5602254a419544e56e7e60d09bb06f4a5c681",
    "sha256": "f2f9683713a76ecf89fe7ea2d066152b1ed5b9d6e0161aa29a50f127988890e3",
    "cited_for": "Single-log one-sided traces, full mixed reference and arc terms, actual sheet periods; §7.",
    "actual_read": "full",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_A3_ARRIVAL",
    "authors": [
      "Rethlas CB2D R003 lane M"
    ],
    "title": "Angular realization of the actual source-boundary arrival measure",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-A3_ARRIVAL",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R003/results/math/M_ANGULAR_ARRIVALS_001.md",
    "git_blob": "8a3e263ce9393098287f4b095ffe14bb54e881fd",
    "sha256": "5af2132d1a9fe2d31d9995a744b34f2e4fa7e910b13ff5c48ea9d8063f3c3ffe",
    "cited_for": "Original based universal disk, finite angular triples, no-growth angular uniqueness, interior normalization properness and reflection; §§5–8.",
    "actual_read": "full",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_GA_GENERIC",
    "authors": [
      "Rethlas CB2D R003 lane M"
    ],
    "title": "Generic source phase and source-diagonal arrivals",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-GA_GENERIC",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R003/results/math/M_GENERIC_SOURCE_ARRIVALS_003.md",
    "git_blob": "f5c9fac57ffa3a263039c866023b494e4965d1b0",
    "sha256": "a532186f0cf18e7154f716290ae635503cc6f06f256ac1246f3b907e6738e9e8",
    "cited_for": "ONLY same-angular-measure harmonic marginal domination and source-point nonatomicity; §8.",
    "actual_read": "full read; q-zero and physical-diagonal claims NOT imported",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_MC_COLLAR",
    "authors": [
      "Rethlas CB2D R003 lane M"
    ],
    "title": "Almost-everywhere regular mixed-source branch collar",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-MC_COLLAR",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R003/results/math/M_MIXED_COLLAR_004.md",
    "git_blob": "9559a92892fb9ebe9b081dff44bf2b713ffb6a84",
    "sha256": "9f561c4c99ed541d19839d99f5f064d5a3e16ed750d741556ce2ef57de62062a",
    "cited_for": "One fixed multiplicity detector and global derivative genericity; same-component, true-sheet one-sided collars; §10.",
    "actual_read": "full; no common-action dependency imported",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_CO_ORIENT",
    "authors": [
      "Rethlas CB2D R003 lane M"
    ],
    "title": "Almost-everywhere orientation of actual corner arrivals, v2",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-CO_ORIENT",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R003/results/reviews/final_source_scope/frozen/M_CORNER_ORIENTATION_005_v2.md",
    "git_blob": "3ff48cd73b5bfe9d02e6c50470149ea7639de39c",
    "sha256": "982ee4eafe7f73d375e1f636595bef9350bcf77bf41eb7a688d4ba7e939b4cb9",
    "cited_for": "Exactly one fixed C2 extension, negative tangent ratio, countable inaccessible strip endpoints, true-fluid epigraph; §10.",
    "actual_read": "full fixed v2; older C-infinity wording not imported",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_HD_DEFECT",
    "authors": [
      "Rethlas CB2D R003 lane M"
    ],
    "title": "Logarithmic mean defect and actual-sheet tails",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-HD_DEFECT",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R003/results/reviews/final_source_scope/frozen/M_HARMONIC_DEFECT_006.md",
    "git_blob": "24d0856c6ac0c579ba6f2a88538bba1a1edfb5b9",
    "sha256": "1aa95dd9133b328b8a27834d3b291e3ccaa7629bbadd6001eea87d754149b964",
    "cited_for": "Exact original angular bounded-resolvent/Green defect identity; §13. Old detector-critical concentration not needed.",
    "actual_read": "full",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_C_CORNER",
    "authors": [
      "Rethlas CB2D R005 C-chain authors"
    ],
    "title": "Complete corner-only exclusion candidate C, version 2",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-C_CORNER",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R005/results/reviews/corner_scope/frozen/C_CORNER_EXCLUSION_CANDIDATE_004_v2.md",
    "git_blob": "add5107172a25cac28d7eb77117aabe9eabb48c1",
    "sha256": "b856878f894902e69864163a3562f9f5e6eb9c2ba9b390b88d0d23e14624fafb",
    "cited_for": "Full historically nested C proof: good corners, uniform high-sheet escape, entire critical set discreteness including multiplicity, weighted moments and finite polynomial contradiction; §§10–14 explicitly adopt general entrance.",
    "actual_read": "full",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_C_DEPS",
    "authors": [
      "Rethlas CB2D R005 root"
    ],
    "title": "Frozen complete C-chain dependencies",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-C_DEPS",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R005/results/reviews/corner_scope/frozen/DEPENDENCIES.md",
    "git_blob": "7ac48a9337d966d30ce6a9ceeebe4f55b136c076",
    "sha256": "08e046b538b0b6c9ca25491f24336a9a4a30ae3702ce13e285299344ca54e4d6",
    "cited_for": "Exact dependency boundary and excluded adjacent assertions for C-v2.",
    "actual_read": "full",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_C_R1",
    "authors": [
      "Rethlas CB2D R005 independent reviewer R1"
    ],
    "title": "Independent complete-chain audit R1, frozen C v2",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-C_R1",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R005/results/reviews/corner_scope/R1/FIRST_REPORT.md",
    "git_blob": "56fe6a6c9718b9fbeb9cc548967d9d07a8785f20",
    "sha256": "f9616ac5a541c753f654132c3fd707dbdebace50ae203e0984276a89a640ca1a",
    "cited_for": "Full first report binding exact C-v2 hash; accepted informal scope STRICT NESTING only. No review approval is transferred to the new general-pair package.",
    "actual_read": "full265 lines",
    "evidence_status": "historical scoped informal review, not native fact"
  },
  {
    "key": "HIST_C_R2",
    "authors": [
      "Rethlas CB2D R005 independent reviewer R2"
    ],
    "title": "Independent complete reconstruction R2, frozen C v2",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-C_R2",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R005/results/reviews/corner_scope/R2/FIRST_REPORT.md",
    "git_blob": "aa574d7e6be8a2be42e8a70701425023926e3019",
    "sha256": "6812876bc941d51e80a9ccce358327019ade58021e496efd6e7c41e173ca1246",
    "cited_for": "Full first report binding exact C-v2 hash; accepted informal scope STRICT NESTING only. No review approval is transferred to the new general-pair package.",
    "actual_read": "full294 lines",
    "evidence_status": "historical scoped informal review, not native fact"
  },
  {
    "key": "HIST_C_ADJ",
    "authors": [
      "Rethlas CB2D R005 root"
    ],
    "title": "Root adjudication of exact complete corner obligation C",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-C_ADJ",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R005/results/reviews/corner_scope/ROOT_ADJUDICATION.md",
    "git_blob": "fef7ba20c1f0c3930599b1575ed52aec3a266a28",
    "sha256": "5e7e8417010cb6f5faca4fa72978c58bfc3c60fcc57dd139e4d71fb431b94514",
    "cited_for": "Records two whole-chain independent reconstructions and exact nested C scope; M/N2/X2 remain open.",
    "actual_read": "full45 lines",
    "evidence_status": "historical scoped informal review, not native fact"
  },
  {
    "key": "HIST_SRC_REGULARITY",
    "authors": [
      "Rethlas CB2D R002 lane M"
    ],
    "title": "Physical diagonal corner barrier for the actual lifted component",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-SRC_REGULARITY",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R002/results/math/M_DIAGONAL_CORNER_BARRIER_008.md",
    "git_blob": "067402bdd62a5fd88edb0be7443c541d7be9aa2f",
    "sha256": "1bda437630ff3671790a918fe82fb9d48010cbab29efc9c1dc4c75798f790e6f",
    "cited_for": "ONLY single-log joint one-sided smooth regularity and finite-order normal extension; §§7,10–11. The additional physical-diagonal barrier is NOT imported.",
    "actual_read": "full98 lines read, regularity subsection alone used",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_SRC_LOCAL",
    "authors": [
      "Rethlas CB2D R004 lane A"
    ],
    "title": "Reconstruction of actual one-sided source charts",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-SRC_LOCAL",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R004/results/lanes/R004_A_SOURCE_CONSTANT/LOCAL_SOURCE_CHART_003.md",
    "git_blob": "dec24d28fbfdeef5d0aff03b863713eb97e965aa",
    "sha256": "052a026c12c7c69175a4cbe0aa4dd0e6b7bf5be555cd045bc8573e98deb8f316",
    "cited_for": "ONLY genuine bounded product chart and complete reference fields, fixed real extension; §§7,11.",
    "actual_read": "lines1–95 read; §1 and reference u0/v0 definitions used; action/isolated-triple assertions excluded",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_A_BOUNDARY",
    "authors": [
      "Rethlas CB2D R003 lane A"
    ],
    "title": "Finite-source finite-sheet boundary measure for the actual component",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-A_BOUNDARY",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R003/results/reviews/joined_scope/frozen/A_BOUNDARY_MEASURE_001.md",
    "git_blob": "f9bcaa6bf19f6a69aee36ca82a889c7b8cbe99c1",
    "sha256": "8d1b0caa1b2babee5718bf20466f82c22933fb7d5280142c2a3452ddf2e00208",
    "cited_for": "ONLY bounded smooth-domain exterior Dirichlet/Perron barrier construction. No exhaustion law substituted for original angular mu; §§8,13.",
    "actual_read": "lines1–122 read; Perron/barrier portion in LemmaA.1 used",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "NIST_DLMF",
    "authors": [
      "NIST Digital Library of Mathematical Functions"
    ],
    "title": "Chapter 10: Bessel Functions",
    "year": 2026,
    "arxiv": null,
    "paper_id": "NIST-DLMF",
    "version": "1.2.8, release2026-09-15",
    "url": "https://dlmf.nist.gov/10",
    "theorem_id": "10.5.3; 10.8.2; 10.17.3, 10.17.5 and 10.17(iii)",
    "cited_for": "Exact integer Wronskian; exact J0/Y0 logarithm decomposition; fixed-order positive-real Bessel/Hankel asymptotics for the planar far-field normalization and four-frequency determinant proof.",
    "actual_read": "Primary web10.5,10.8,10.17 formula/context. The direct .tex endpoint returned unsupported-content-type; the full HTML formula was read instead.",
    "search_grounding": "Historical primary references read first; public primary current pages checked directly. DLMF is not an arXiv paper."
  },
  {
    "key": "Huang_Uniformization",
    "authors": [
      "Xiaojun Huang"
    ],
    "title": "Lectures Notes on Complex Variables II",
    "arxiv": null,
    "paper_id": "Huang-Complex-Variables-II",
    "url": "https://sites.math.rutgers.edu/~sussmann/lectures-on-complex-variables.pdf",
    "theorem_id": "Definition3.3.1, Lemma3.3.3, Theorem3.3.4 with §3.2",
    "cited_for": "A simply connected Riemann surface admitting a bounded nonconstant holomorphic function is biholomorphic to the disk. The actual coordinate rho/(z-a0) supplies the hypothesis. Uses corrected Green-pole and conjugate-period signs, not the false arbitrary-hyperbolic-surface bounded-harmonic converse.",
    "actual_read": "Full §3.2–3.3, local extracted text2726–3040, PDF pp57–63. Downloaded and extracted once this round.",
    "search_grounding": "Matlas exact statement query returned unrelated math/0701302 and1703.07243; neither used. Fallback is the exact named primary source, not a fabricated arXiv theorem match."
  }
]
```

## Exact historical source identity manifest

```json
[
  {
    "key": "HIST_G1_BO",
    "path": "research/CB2D_UNIQUENESS/rounds/R001/results/math/C/BOUNDARY_ORDER_AND_TRANSFER.md",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "git_blob": "29c64822cc7eb200e34c44ebe620c3416909a8fa",
    "sha256": "d64cb362dcdfa74ddf74120229916edd58dd3ffbe8c8a6746b6e1f5ee218926e",
    "local": "downloads/M_entrance_sources/HIST_G1_BO.md"
  },
  {
    "key": "HIST_G1_EXPOSED",
    "path": "research/CB2D_UNIQUENESS/rounds/R001/results/math/C/EXPOSED_GEOMETRY_DRAFT.md",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "git_blob": "a01892619a6a47c0cf6d5e8006890d0bdad14d63",
    "sha256": "408e35a9fcea89f2db7d6999c027a0713424c014e6eedd6d007720970b0c77d3",
    "local": "downloads/M_entrance_sources/HIST_G1_EXPOSED.md"
  },
  {
    "key": "HIST_G2_ACTIVE",
    "path": "research/CB2D_UNIQUENESS/rounds/R001/results/math/C/ACTIVE_FILLED_CELLS.md",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "git_blob": "907f5547201231d667fae99b3ae2f18c7a53e57c",
    "sha256": "a4fa7516f7641f013c7a6740c4af76efa4bd06ca3d348d31e3c5e717c5aed990",
    "local": "downloads/M_entrance_sources/HIST_G2_ACTIVE.md"
  },
  {
    "key": "HIST_G3_PAIRING",
    "path": "research/CB2D_UNIQUENESS/rounds/R001/results/math/B/MONODROMY_SOURCE_PAIRING_001.md",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "git_blob": "a08db29830a40280b2c768caffe7baa3c99c4a55",
    "sha256": "87a517d2dd9d04b4e9741f1f38370bf79e0c46c54b1eaf061bb4ade5a4390d42",
    "local": "downloads/M_entrance_sources/HIST_G3_PAIRING.md"
  },
  {
    "key": "HIST_G_REVIEW_PDE",
    "path": "research/CB2D_UNIQUENESS/rounds/R001/results/reviews/pde_review/FIRST_REPORT.md",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "git_blob": "5dcdb4adca3f839c5d02f609ee1fc4970aa18348",
    "sha256": "431b211dac8f00626bc6138f39893b96f995bbd1d3bcea0274f9878b3eacc6b8",
    "local": "downloads/M_entrance_sources/HIST_G_REVIEW_PDE.md"
  },
  {
    "key": "HIST_G_REVIEW_PHYS",
    "path": "research/CB2D_UNIQUENESS/rounds/R001/results/reviews/physics_review/FIRST_REPORT.md",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "git_blob": "e44c9e6a22614c35d545d76d463d5675a1697ed5",
    "sha256": "e2a81cd53aeecf9804283681c7aa6e0548f6642600d371c4e91efb6502875eb0",
    "local": "downloads/M_entrance_sources/HIST_G_REVIEW_PHYS.md"
  },
  {
    "key": "HIST_L_LOG",
    "path": "research/CB2D_UNIQUENESS/rounds/R002/results/math/M_GLOBAL_LOG_LIFT_004.md",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "git_blob": "0355b07c29d7201d04760a243a0c7b0b7ea97df1",
    "sha256": "780edeb09f6c76a107cc8198fedcbe8857633cd24c04445bf3806caab5e0e1ea",
    "local": "downloads/M_entrance_sources/HIST_L_LOG.md"
  },
  {
    "key": "HIST_L_INTERFACE",
    "path": "research/CB2D_UNIQUENESS/rounds/R002/results/lanes/I/INTERFACE_CHECK.md",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "git_blob": "4b8be7a4ebfa574f8df09f8b6ada7f12da99061c",
    "sha256": "82b26f58160a90051dbec1908afb752260b5b0a3645b7dd232d411afd61fdb72",
    "local": "downloads/M_entrance_sources/HIST_L_INTERFACE.md"
  },
  {
    "key": "HIST_SRC_GROWTH",
    "path": "research/CB2D_UNIQUENESS/rounds/R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "git_blob": "9cf11d74d937a29e2cb816b7fb737f0efc677e3d",
    "sha256": "e6f55def0a64e49d7b0180d9492a5f66aed21187eb769c8b5eb896824da801dc",
    "local": "downloads/M_entrance_sources/HIST_SRC_GROWTH.md"
  },
  {
    "key": "HIST_SRC_JUMP",
    "path": "research/CB2D_UNIQUENESS/rounds/R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "git_blob": "a3c5602254a419544e56e7e60d09bb06f4a5c681",
    "sha256": "f2f9683713a76ecf89fe7ea2d066152b1ed5b9d6e0161aa29a50f127988890e3",
    "local": "downloads/M_entrance_sources/HIST_SRC_JUMP.md"
  },
  {
    "key": "HIST_A3_ARRIVAL",
    "path": "research/CB2D_UNIQUENESS/rounds/R003/results/math/M_ANGULAR_ARRIVALS_001.md",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "git_blob": "8a3e263ce9393098287f4b095ffe14bb54e881fd",
    "sha256": "5af2132d1a9fe2d31d9995a744b34f2e4fa7e910b13ff5c48ea9d8063f3c3ffe",
    "local": "downloads/M_entrance_sources/HIST_A3_ARRIVAL.md"
  },
  {
    "key": "HIST_GA_GENERIC",
    "path": "research/CB2D_UNIQUENESS/rounds/R003/results/math/M_GENERIC_SOURCE_ARRIVALS_003.md",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "git_blob": "f5c9fac57ffa3a263039c866023b494e4965d1b0",
    "sha256": "a532186f0cf18e7154f716290ae635503cc6f06f256ac1246f3b907e6738e9e8",
    "local": "downloads/M_entrance_sources/HIST_GA_GENERIC.md"
  },
  {
    "key": "HIST_MC_COLLAR",
    "path": "research/CB2D_UNIQUENESS/rounds/R003/results/math/M_MIXED_COLLAR_004.md",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "git_blob": "9559a92892fb9ebe9b081dff44bf2b713ffb6a84",
    "sha256": "9f561c4c99ed541d19839d99f5f064d5a3e16ed750d741556ce2ef57de62062a",
    "local": "downloads/M_entrance_sources/HIST_MC_COLLAR.md"
  },
  {
    "key": "HIST_CO_ORIENT",
    "path": "research/CB2D_UNIQUENESS/rounds/R003/results/reviews/final_source_scope/frozen/M_CORNER_ORIENTATION_005_v2.md",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "git_blob": "3ff48cd73b5bfe9d02e6c50470149ea7639de39c",
    "sha256": "982ee4eafe7f73d375e1f636595bef9350bcf77bf41eb7a688d4ba7e939b4cb9",
    "local": "downloads/M_entrance_sources/HIST_CO_ORIENT.md"
  },
  {
    "key": "HIST_HD_DEFECT",
    "path": "research/CB2D_UNIQUENESS/rounds/R003/results/reviews/final_source_scope/frozen/M_HARMONIC_DEFECT_006.md",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "git_blob": "24d0856c6ac0c579ba6f2a88538bba1a1edfb5b9",
    "sha256": "1aa95dd9133b328b8a27834d3b291e3ccaa7629bbadd6001eea87d754149b964",
    "local": "downloads/M_entrance_sources/HIST_HD_DEFECT.md"
  },
  {
    "key": "HIST_C_CORNER",
    "path": "research/CB2D_UNIQUENESS/rounds/R005/results/reviews/corner_scope/frozen/C_CORNER_EXCLUSION_CANDIDATE_004_v2.md",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "git_blob": "add5107172a25cac28d7eb77117aabe9eabb48c1",
    "sha256": "b856878f894902e69864163a3562f9f5e6eb9c2ba9b390b88d0d23e14624fafb",
    "local": "downloads/M_entrance_sources/HIST_C_CORNER.md"
  },
  {
    "key": "HIST_C_DEPS",
    "path": "research/CB2D_UNIQUENESS/rounds/R005/results/reviews/corner_scope/frozen/DEPENDENCIES.md",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "git_blob": "7ac48a9337d966d30ce6a9ceeebe4f55b136c076",
    "sha256": "08e046b538b0b6c9ca25491f24336a9a4a30ae3702ce13e285299344ca54e4d6",
    "local": "downloads/M_entrance_sources/HIST_C_DEPS.md"
  },
  {
    "key": "HIST_C_R1",
    "path": "research/CB2D_UNIQUENESS/rounds/R005/results/reviews/corner_scope/R1/FIRST_REPORT.md",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "git_blob": "56fe6a6c9718b9fbeb9cc548967d9d07a8785f20",
    "sha256": "f9616ac5a541c753f654132c3fd707dbdebace50ae203e0984276a89a640ca1a",
    "local": "downloads/M_entrance_sources/HIST_C_R1.md"
  },
  {
    "key": "HIST_C_R2",
    "path": "research/CB2D_UNIQUENESS/rounds/R005/results/reviews/corner_scope/R2/FIRST_REPORT.md",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "git_blob": "aa574d7e6be8a2be42e8a70701425023926e3019",
    "sha256": "6812876bc941d51e80a9ccce358327019ade58021e496efd6e7c41e173ca1246",
    "local": "downloads/M_entrance_sources/HIST_C_R2.md"
  },
  {
    "key": "HIST_C_ADJ",
    "path": "research/CB2D_UNIQUENESS/rounds/R005/results/reviews/corner_scope/ROOT_ADJUDICATION.md",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "git_blob": "fef7ba20c1f0c3930599b1575ed52aec3a266a28",
    "sha256": "5e7e8417010cb6f5faca4fa72978c58bfc3c60fcc57dd139e4d71fb431b94514",
    "local": "downloads/M_entrance_sources/HIST_C_ADJ.md"
  },
  {
    "key": "HIST_SRC_REGULARITY",
    "path": "research/CB2D_UNIQUENESS/rounds/R002/results/math/M_DIAGONAL_CORNER_BARRIER_008.md",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "git_blob": "067402bdd62a5fd88edb0be7443c541d7be9aa2f",
    "sha256": "1bda437630ff3671790a918fe82fb9d48010cbab29efc9c1dc4c75798f790e6f",
    "local": "downloads/M_entrance_sources/HIST_SRC_REGULARITY.md"
  },
  {
    "key": "HIST_SRC_LOCAL",
    "path": "research/CB2D_UNIQUENESS/rounds/R004/results/lanes/R004_A_SOURCE_CONSTANT/LOCAL_SOURCE_CHART_003.md",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "git_blob": "dec24d28fbfdeef5d0aff03b863713eb97e965aa",
    "sha256": "052a026c12c7c69175a4cbe0aa4dd0e6b7bf5be555cd045bc8573e98deb8f316",
    "local": "downloads/M_entrance_sources/HIST_SRC_LOCAL.md"
  },
  {
    "key": "HIST_A_BOUNDARY",
    "path": "research/CB2D_UNIQUENESS/rounds/R003/results/reviews/joined_scope/frozen/A_BOUNDARY_MEASURE_001.md",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "git_blob": "f9bcaa6bf19f6a69aee36ca82a889c7b8cbe99c1",
    "sha256": "8d1b0caa1b2babee5718bf20466f82c22933fb7d5280142c2a3452ddf2e00208",
    "local": "downloads/M_entrance_sources/HIST_A_BOUNDARY.md"
  }
]
```
