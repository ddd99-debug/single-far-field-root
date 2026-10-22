started_at_utc: 2026-10-21T16:40:03.063595+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a15f55-8cb9-7e92-a136-5199a86b409e
--------
user
Run_id: 20261021T164003Z_7d3fdac4c0fe. Statement: Fix $k>0$, $\alpha\in\mathbb R$, $d=(\cos\alpha,\sin\alpha)\in\mathbb S^1$, and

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
statement, or uniqueness conclusion is part of this theorem.. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T164003Z_7d3fdac4c0fe/verification.json.
codex
I’ll use the sequential verification, reference checking, and report synthesis skills to check the proof in order, inspect the cited facts, and write the verdict to the requested JSON file.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'cat AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的2维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

2026-10-21 main-session 明确指令已登记：读取 AGENTS.md 并开始执行；当前持续研究授权生效。

## 当前并行预算：用户明确扩容（2026-10-21 12:02UTC）

用户原话与完整执行指令已追加INSTRUCTIONS.md；本项目入口materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md已读。此条**显式取代**此前先两名研究角色、最多四个模型角色以及历史补充中的不扩并行限制。

- 本项目目标且最多同时6名研究角色，证明工人和原生pharos sub助手合计；参考3工人＋3助手，main按独立问题调整。加main1名、在途verifier至多1名，总模型角色上限8。数字为运维实施预算，不冒充用户逐字指定。
- 在当前自然控制点立即实际启动多条非重复任务，不等下一心跳；保留有价值在途工作。工人逐个完整TASK后assign/start，助手只用原生pharos sub，不能批量恢复旧任务。已在途角色计入6名。
- 每个新增任务标出具体历史来源、已付结论、正面机制、已失败路径、新缺口和兄弟任务边界；历史完整原审查仍为高可信基线，无默认整库重证。只对实际新证明依赖作必要gate。
- 同一Goal/PROBLEM/模型/账号、单在途验证、human-closed物理构造限制与共享计算限额不变。main实际安排并写PARALLEL_EXPANSION_ACK_20261021.md。只有真实限流/资源/后端故障才据证据调整，不能沿用旧上限永久退回2名。

## 最新补充：高可信历史基线与正面机制复用（2026-10-21 11:18UTC）

用户强调Rethlas历史成果的投入、重要性和可信度，并指出有限分离障碍反例正是受历史成果启发的突破。原话及本次完整指令已逐字追加INSTRUCTIONS.md。入口：materials/history-preservation-20261021/README.zh-CN.md与USER_CONTEXT.md。

- 对完整且有原审查的旧成果，以原陈述和已知勘误作为**高可信研究基线**。未在本项目登记不等于数学不成立；不默认整库重证。新承重前提按实际调用做必要的本项目gate，仅有具体疑点才定向复查，并说明疑点及影响范围。
- 49项输入的固定提交/Git blob/SHA256核对与18个缺失建议路径修复，以及12份C093/C095原始证明/审查/绑定/修订材料，都是保全来源；不伪称本次重证，也不因此忽略原审查的价值。
- 优先提炼C093—C095的一般局部解析输入双壁逆、同一原单位平面波下有限共同远环面实现局部照射、联合自洽/度数闭合等正面机制。记录当前二维M/W/P及完整比较域路线如何使用、受其启发，或暂不能使用的具体原因与再访条件。不可只写“不直接证明连通边界版本”。
- 既有三维有限分离反例是新普适断言的反检验基准：必须指出连通性/完整边界在哪一步使用，保留共同远材料的完整源。二维只迁移方法并逐项检查维数，不能导入三维反例作为二维事实；二维R001—R017的已完成成果继续保留。
- 写HISTORY_REUSE_ACK_20261021.md，列已读入口、正面机制、纳入记录和还需定向读的原件。此项已完成完整原件阅读与机制接续。不打断在途验证、不新建Goal、不重开物理反例构造仍有效；原不增加角色限制已由12:02UTC新指令取代。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。这是独立二维项目，原生事实图在本次启动时为空、现已产生事实，当前状态以fact graph与ROUTES为准；Rethlas二维R001—R017数学历史始终保留。先从R017精确断点接续，不把三维名称当二维分类。核对Jordan拓扑、全比较域隐藏流体和远场常数。legacy-3d-facts-source仅是可审的三维来源，不是二维接受。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 材料是来源，不是原生接受。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明和真实审查范围、证据等级、第一未证箭头。已固定174个分支；默认main不是全部历史。
5. 新的可用前提须走合法本项目fact_submit。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。ops未手改任何事实图或全局/工人私有记忆。
6. R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. 当前并行采用上述12:02扩容：目标/上限6研究角色、总模型上限8、每项目最多1在途验证。原2研究/4模型配置已被明确取代。工人与原生pharos sub的组合由main依据承重问题决定；逐个更新任务后启动，禁止整批恢复旧任务、过期deadline或旧roundcap。未用容量须写具体原因，不能因为旧限制而空置。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动回执LAUNCH_ACK_20261021.md保留为历史；当前扩容另写PARALLEL_EXPANSION_ACK_20261021.md，列实际角色/问题、历史入口与未用容量的具体原因。回执不是数学结果；随后持续研究，不因完成回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

未指定新公开论文；指定历史仓库与本项目已固定材料。新增重点来源：C093—C095原证明与原审查，materials/history-preservation-20261021/by-id/R014.md、R016.md—R020.md及COUNTEREXAMPLE_EVIDENCE_MANIFEST.json所列原件。用户要求提取正面机制并据原范围复用，不默认重证。原论文/定理按原生prior-work读取和引用。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

### 文献版本审计补记（main检索记录，非新增用户原话）

- 13:22UTC历史覆盖补记（main接续记录，非新增指令）：literature/notes/planar_positive_history_coverage.md以固定平面树a3331d9111f12cbdccee1ec8171929016b26866d逐项绑定R001–R017原成果/审查。除原L1–L12，还须保留R008有限基底规范对数界、R010五阶角点条件、R011完整计数/严格谱界、R012成功的单色全核点极及R014实际重放的固定线性余核证书等正面内容；失败的最终路线不抹去其中成功机制。来源覆盖报告是索引和范围接续，不是新native事实或全库重审。

- Alessandrini–Rondi math/0307004v2 的原 Proposition3.2 排序证明不完整；使用该命题及下游时须配读 math/0601406v1 勘误。原多面体定理不升级为光滑结论。原文及勘误保存在literature/papers/，范围见literature/notes/math-0601406.md。
- Honda–Nakamura–Sini2008预印本只作背景，精确假设和定理号用2013正式版本，尤其“处处非解析”。两版本都保留。
- Griesmaier–Harrach1802.06264采用v2及所附勘误；旧Thm5.3的局域化调用不可使用，详见literature/notes/operator_methods_single_column.md。此文为穿透介质方法类比，不是声软单列定理。

exec
/bin/bash -lc 'cat ../fact_graph/facts/e4c1af8963ee1d40.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: e4c1af8963ee1d40
problem_id: sff2d-connected
author: max3
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "Poltoratskii1993_relative_Poisson", "authors": ["A. G. Poltoratskii"], "title": "The Boundary Behavior of Pseudocontinuable Functions", "year": 1993, "cited_for": "Positive-measure relative non-tangential Poisson limits and the mutually singular zero-ratio statement. Exact source read: English author manuscript dated 24 April 1992; Algebra i Analiz 5:2 (1993), 189-210; English translation St. Petersburg Math. J. 5:2 (1994), 389-406.", "grounding": "Exact primary manuscript definitions and both proofs read; targeted search_arxiv_theorems returned weaker/unrelated results, and no arXiv identifier for this source was found.", "paper_id": "poltoratski-1993-boundary-author", "statement_used": "On T={xi in C:|xi|=1}, let nu be a finite nonzero positive Borel measure and f in L1(nu). With Pnu(zeta)=integral_T (1-|zeta|^2)/|xi-zeta|^2 dnu(xi), P(f nu)(zeta)/Pnu(zeta) tends non-tangentially to f(xi) for nu-almost every xi. If mu and nu are mutually singular finite positive Borel measures and nu is nonzero, Pmu/Pnu tends non-tangentially to zero for nu-almost every xi. Only these positive-measure cases of Lemmas 1.2 and 1.3 are used.", "theorem_id": "Lemmas 1.2 and 1.3", "url": "https://people.math.wisc.edu/~poltoratski/CLARK.dvi"}, {"key": "JonesPoltoratski2004", "authors": ["P. W. Jones", "A. G. Poltoratski"], "title": "Asymptotic growth of Cauchy transforms", "year": 2004, "cited_for": "For a positive real-line measure with integral (1+|t|)^(-1) dnu finite, non-tangential Qnu=o(Pnu) nu-a.e. on a Borel set forces absolute continuity of its restriction. Definitions and complete section 3 proof read in Ann. Acad. Sci. Fenn. Math. 29 (2004), 99-120.", "grounding": "Targeted search_arxiv_theorems attempted; no exact result found. Exact primary journal PDF and author publication list supply source grounding; no arXiv identifier found.", "paper_id": "jones-poltoratski-2004-asymptotic", "statement_used": "Let nu be a positive Borel measure on R with integral_R (1+|t|)^(-1)dnu(t)<infinity. For y>0 set Pnu(x+iy)=integral_R y/((x-t)^2+y^2)dnu(t) and Qnu(x+iy)=integral_R (x-t)/((x-t)^2+y^2)dnu(t). If Sigma is Borel and Qnu/Pnu tends to zero non-tangentially at nu-almost every point of Sigma, then nu restricted to Sigma is absolutely continuous with respect to Lebesgue measure. This is the n=2 positive-measure specialization of Theorem 1.2, with R1=Q and R2=P, not radial Theorem 1.1.", "theorem_id": "Theorem 1.2 (n=2)", "url": "https://www.acadsci.fi/mathematica/Vol29/jones.pdf"}]
---

## statement
Let D be the bounded interior of a C-infinity embedded Jordan curve Gamma in the complex plane. Put G=C\closure(D), and Gstar={conjugate(z):z in G}. Fix k>0, a real angle alpha, a point a0 in D, and rho>0 such that the closed Euclidean disk of center a0 and radius rho is contained in D. Fix a complex density q in C-infinity(Gamma). In the intended application q is the original material's actual normal derivative for the one coefficient-one incident plane wave; the density is fixed throughout this theorem.

Set lambda=(ik/2)exp(-i alpha), eta=(ik/2)exp(i alpha), and

    p(z,w)=exp(lambda z+eta w),          (z,w) in G x Gstar.

For a in Gamma let l_a(z) be the single-valued holomorphic logarithm of (z-a)/(z-a0) on G normalized to tend to zero at infinity. Let lstar_a(w)=conjugate(l_a(conjugate(w))). Define h_j=sum_(ell=1)^j 1/ell for each integer j>=1, and let gamma_E denote Euler's constant. Define the entire functions

    J(t)=sum_(j>=0) (-k^2 t/4)^j/(j!)^2,
    E(t)=[i/4-(log(k/2)+gamma_E)/(2pi)]J(t)
         -(1/(2pi))sum_(j>=1) (-1)^(j+1)h_j(k^2 t/4)^j/(j!)^2,
    Ec(t)=E(t)-(i/2)J(t).

For t_a=(z-a)(w-conjugate(a)), use ordinary positive arclength ds_a on Gamma and define

    H(z,w)=-integral_Gamma J(t_a)q(a) ds_a,
    Hsharp(z,w)=-integral_Gamma J(t_a)conjugate(q(a)) ds_a,
    V(z,w)=p(z,w)-integral_Gamma E(t_a)q(a) ds_a
           +(1/(4pi))integral_Gamma J(t_a)[l_a(z)+lstar_a(w)]q(a) ds_a,
    Vsharp(z,w)=p(z,w)^(-1)-integral_Gamma Ec(t_a)conjugate(q(a)) ds_a
           +(1/(4pi))integral_Gamma J(t_a)[l_a(z)+lstar_a(w)]conjugate(q(a)) ds_a.

Let S be a connected Riemann surface and let n=(z,w):S -> G x Gstar be a nonconstant holomorphic map. The intended S,n are the same normalization and coordinate map of the irreducible determinant component selected by the physical outer-wall germ, not a newly selected component. Assume precisely the following source-normalization conditions:

1. (VHsharp-Vsharp H) o n is identically zero, and H o n is not identically zero.
2. There are s0 in S, a connected open neighborhood O of s0, and a holomorphic function ell on O such that w(s0)=conjugate(z(s0)),

       exp(ell)=(z-a0)(w-conjugate(a0)) on O,
       ell(s0)=log|z(s0)-a0|^2,
       V o n=(H o n)ell/(4pi),
       Vsharp o n=(Hsharp o n)ell/(4pi) on O.

   Thus O is the given physical common-zero germ on its physical sheet.
3. The given based universal covering is pi:Delta -> S, pi(0)=s0, where Delta is the unit disk. This is the original disk covering; it is not replaced in the conclusion.

The meromorphic quotient R=4pi(V o n)/(H o n) extends holomorphically over S and agrees with ell on O. Put Z=z o pi, W=w o pi, and calR=R o pi. Choose any beta in R with exp(i beta)=(Z(0)-a0)/|Z(0)-a0|. Let Lz and Lw be the unique holomorphic logarithms on Delta satisfying

    exp(Lz)=(Z-a0)/rho,       exp(Lw)=(W-conjugate(a0))/rho,
    Lz(0)=log(|Z(0)-a0|/rho)+i beta,
    Lw(0)=log(|Z(0)-a0|/rho)-i beta.

Their real parts are positive, and Lz+Lw=calR-2log rho. Define the finite positive Herglotz measures sigma_z,sigma_w on T=boundary(Delta) by

    L_j(zeta)=i Im L_j(0)+integral_T (xi+zeta)/(xi-zeta) d sigma_j(xi),
    j in {z,w}.

Let m=dtheta/(2pi) be normalized arclength on T, and let sigma_j^s be the singular part of sigma_j relative to m. Then

    sigma_z^s = sigma_w^s

as Borel measures on the SAME circle T. This includes both their atoms and their continuous singular parts. No corner-only hypothesis, finite endpoint map, or replacement boundary measure is used.

## proof
Only two external boundary-measure results carry the proof. Neither is a historical project fact.

(P) A. G. Poltoratskii, *The Boundary Behavior of Pseudocontinuable Functions*, author English manuscript dated 24 April 1992, Lemmas 1.2 and 1.3. Journal records: Algebra i Analiz 5:2 (1993), 189-210; English translation St. Petersburg Math. J. 5:2 (1994), 389-406. Source: https://people.math.wisc.edu/~poltoratski/CLARK.dvi . Local paper_id: poltoratski-1993-boundary-author; no arXiv id found.

Here is the complete positive-measure scope used. If nu is a finite nonzero positive Borel measure on T and f belongs to L1(nu), then

    P(f nu)(zeta)/Pnu(zeta) -> f(xi)

non-tangentially for nu-almost every xi. If mu,nu are mutually singular finite positive measures on T and nu is nonzero, then Pmu/Pnu ->0 non-tangentially for nu-almost every xi. The convention is Pnu(zeta)=integral_T (1-|zeta|^2)/|xi-zeta|^2 dnu(xi). These are the positive cases of the two manuscript lemmas, whose proofs were read: measure differentiation first gives the radial ratio, and positive-harmonic Harnack comparison extends it to each fixed cone. The mutually singular statement follows by applying the first statement with the Radon-Nikodym derivative dnu/d(mu+nu). No normalized *complex* Cauchy-transform ratio is used below.

(JP) P. W. Jones and A. G. Poltoratski, *Asymptotic growth of Cauchy transforms*, Ann. Acad. Sci. Fenn. Math. 29 (2004), 99-120, Theorem 1.2 with n=2. Source: https://www.acadsci.fi/mathematica/Vol29/jones.pdf . Local paper_id: jones-poltoratski-2004-asymptotic; no arXiv id found.

Here is the complete scope used. Let nu be a positive Borel measure on R satisfying integral_R (1+|t|)^(-1)dnu(t)<infinity. For y>0 define

    Pnu(x+iy)=integral_R y/[(x-t)^2+y^2] dnu(t),
    Qnu(x+iy)=integral_R (x-t)/[(x-t)^2+y^2] dnu(t).

If Sigma is Borel and Qnu/Pnu tends to zero non-tangentially at nu-almost every point of Sigma, then nu restricted to Sigma is absolutely continuous with respect to Lebesgue measure. The definitions and all of section 3 were read. Its planar argument combines the boundary-integral obstruction on a union of cones with a positive superharmonic expression in the harmonic gradient; the narrower-cone extension uses a normal-family argument. The radial-only Theorem 1.1 has a different conclusion and is not used.

The local file 2005.02897v2, Liaw-Martin-Treil, section 2, was read to cross-check conventions and singular Poisson divergence. It is not needed as a third carrying result: divergence follows directly from (P) in the proof. Targeted theorem-search queries did not recover the old non-arXiv JP theorem; the exact journal original supplies its grounding. Targeted web correction searches found no correction notice, without claiming such a search proves none exists.

## Proof

### 1. The given germ fixes the global sheet and both zero equations

All source functions in the statement are holomorphic on G x Gstar: on each compact product the compact source curve is separated from both coordinate projections, and the kernel, parameter logarithms, and each fixed-order derivative are uniformly bounded there. Their integrals therefore admit differentiation under the integral sign.

Write h=H o n and v0=V o n. Since h is not identically zero on the connected Riemann surface, its zeros form a discrete set D0. The quotient R=4pi v0/h is holomorphic on S\D0 and meromorphic on S. Removing a closed discrete set from a connected surface leaves a connected surface: a path between two points can be perturbed in finitely many small coordinate disks around the discrete points it meets. On O\D0 we have R=ell, so

    exp(R)=(z-a0)(w-conjugate(a0))                      (1)

there. The identity theorem extends (1) throughout S\D0. Its right-hand side is holomorphic and nonvanishing on S. If R had a pole of order r>=1 at a point of D0, then in a local coordinate its leading term c t^(-r), c!=0, would have real part tending to positive infinity along a suitable ray, so exp(R) would be unbounded near that point. This contradicts (1) and local boundedness of the right-hand side. Thus every singularity of R is removable. It equals ell throughout O, including zeros of h.

The identity V=HR/(4pi) on S follows from the quotient and continuity. Where h!=0 the determinant identity gives Vsharp=Hsharp R/(4pi). Continuity extends the latter identity across D0. Both identities concern this one R.

The nonvanishing coordinate functions on the simply connected disk have holomorphic logarithms with the stated base values. Since Z lies in G and the closed rho disk lies in D, |Z-a0|>rho; the reflected assertion gives |W-conjugate(a0)|>rho. Hence u=Re Lz>0 and v=Re Lw>0. By exponentiating and using (1), Lz+Lw-calR+2log rho is a constant in 2pi i Z. Its value at zero is zero, so

    A:=Lz+Lw=calR-2log rho.                            (2)

This proves that the log used in every subsequent estimate is the actual global sheet, not a pointwise principal logarithm of the coordinate product.

For clarity, the Herglotz representations require no growth hypothesis. For any positive harmonic function u on the disk, the measures u(r xi)dm(xi) have constant total mass u(0). A weak limit as r tends to one exists, and the Poisson formula on smaller disks identifies u with the Poisson integral of that limit. Fourier coefficients make the measure unique. The analytic kernel has this real part, and fixing its imaginary value at zero gives the displayed representation for each L_j.

### 2. Uniform control of the complete original source

Choose A0>=1 exceeding |a0| and all |a| for a in Gamma, and put

    T(z,w)=(|z|+A0)(|w|+A0).

For x>=0, comparison of binomial coefficients yields

    sum_(j>=0) (x^2/4)^j/(j!)^2 <= cosh x <= exp(x).

Also, for b>=0,

    sum_(j>=1) j b^j/(j!)^2
      = b sum_(ell>=0) b^ell/[ell!(ell+1)!]
      <= b sum_(ell>=0) b^ell/(ell!)^2.

Using h_j<=j and the exact definitions of E and Ec therefore gives constants depending only on k with

    |J(t)| <= exp(k sqrt|t|),
    |E(t)|+|Ec(t)| <= C(1+|t|)exp(k sqrt|t|).          (3)

We also need the fixed-geometry bound

    sup_(z in G) integral_Gamma |l_a(z)| |q(a)| ds_a < infinity.       (4)

Here is its justification, including the branch. The winding number of any closed loop in G about a in Gamma equals its winding number about a0: the entire connected set closure(D) lies in one component of the complement of the loop, and the winding number is constant there. Thus the ratio (z-a)/(z-a0) has zero winding on every loop, and its normalized logarithm exists. For sufficiently large |z| its logarithmic series gives l_a(z)=O(1/|z|) uniformly in a. On bounded z sets, Re l_a(z)=log|z-a|-log|z-a0|. The second term is uniformly bounded since a0 has positive distance from G. A compact embedded smooth curve admits finitely many uniform graph charts, implying

    length(Gamma intersect B(z,r)) <= C r

for all sufficiently small r>0 and all z. Layer-cake integration of log^-(|z-a|) is therefore uniformly finite. The positive logarithmic part is bounded on any fixed bounded z set.

The imaginary parts of the normalized l_a are uniformly bounded on those bounded z sets. Away from the compact boundary diagonal z=a the family extends continuously to the exterior closure. This extension is local analytic continuation at points with z!=a and z!=a0; the normalization at a fixed large z and zero winding fix its branch continuously in a. Near a boundary diagonal point, rotate a sufficiently small smooth graph chart so its slopes have absolute value less than, for example, 1/4. If a is in the source subarc and z is on the exterior side of the graph, z-a omits a fixed cone pointing to the interior side. The vectors thus lie in a sector of aperture strictly less than 2pi, on which a bounded argument branch exists. A bounded local argument for z-a0 exists as well. The difference between this local logarithm and the normalized one is a constant multiple of 2pi i on the connected exterior-chart times source-subarc parameter set. Finitely many charts cover the compact diagonal; off-diagonal compact sets are handled by the continuous extension. This gives a uniform bound. Multiplication by the bounded density q proves (4). Replacing z by conjugate(w) gives the identical integral bound for lstar_a(w) with either q or conjugate(q), since their moduli agree.

Define the full source corrections on S, with the values pulled back to the disk when desired, by

    s=V-p-HR/(4pi)
     =-integral_Gamma E(t_a)q ds
       +(1/(4pi))integral_Gamma J(t_a)[R+l_a(z)+lstar_a(w)]q ds,
    ssharp=Vsharp-p^(-1)-Hsharp R/(4pi)
     =-integral_Gamma Ec(t_a)conjugate(q) ds
       +(1/(4pi))integral_Gamma J(t_a)[R+l_a(z)+lstar_a(w)]conjugate(q) ds.

All terms of the actual source are retained. The inequality |t_a|<=T, estimates (3)-(4), and compactness of Gamma imply, for a fixed C>=1,

    |s|+|ssharp| <= C(1+T)(1+|R|)exp(k sqrt T).        (5)

The identities proved in step 1 give s=-p and ssharp=-p^(-1) on this same lifted curve. Consequently both signs of Re(lambda z+eta w) are bounded, and on the original disk

    |Re(lambda Z+eta W)|
       <= k sqrt T+log C+log(1+T)+log(1+|calR|),
    T=(|Z|+A0)(|W|+A0).                               (6)

The constants may depend on the fixed material and full source. No uniformity over obstacles is asserted. Inequality (6) is the full two-phase estimate of historical M001, rederived here rather than assumed as a native fact.

### 3. An absolutely continuous majorant for the actual sheet term

Since Re A>0, the function chi=Log(1+A), with the holomorphic logarithm on the right half-plane, satisfies |Im chi|<pi/2 and Re chi=log|1+A|>=0. This choice of Log acts on 1+A; it does not replace calR.

Write chi(zeta)=c0+sum_(n>=1)c_n zeta^n. Orthogonality on each circle gives

    integral_T |Re(chi(r xi)-c0)|^2 dm
      =integral_T |Im(chi(r xi)-c0)|^2 dm
      =(1/2)sum_(n>=1)|c_n|^2 r^(2n).

Boundedness of Im chi makes these sums uniformly bounded. The coefficients are square summable, and their L2 boundary sum chi_b satisfies chi(r xi)->chi_b(xi) in L2(m). Thus Re chi=P(h0 m), where h0=Re chi_b belongs to L2(m) and is nonnegative almost everywhere. The representation follows either by the Fourier coefficients or by taking the L2 limit in the Poisson formula on smaller disks.

Put c=2log rho. From (2), calR=A+c and |1+A|>=1, so

    1+|calR| <= (3+|c|)|1+A|.

Therefore the positive harmonic function

    B=log(3+|c|)+Re chi=P(b m),
    b=log(3+|c|)+h0 in L2(m),                          (7)

satisfies log(1+|calR|)<=B on the whole disk. Its representing measure is absolutely continuous. This reproduces C005's actual-sheet estimate inside the present proof.

### 4. One joint exceptional set for both singular densities

Set tau=sigma_z+sigma_w, and write tau=tau_ac+tau_s relative to m. If tau_s=0 the conclusion follows. Otherwise choose a Borel carrier N of tau_s with m(N)=0. Let f_z=d sigma_z/d tau and f_w=d sigma_w/d tau, choosing Borel representatives such that 0<=f_j<=1 and f_z+f_w=1 tau-almost everywhere. Then

    sigma_j^s=f_j tau_s.                              (8)

Indeed f_j tau_ac is absolutely continuous and f_j tau_s is singular; uniqueness of Lebesgue decomposition proves (8).

Use (P) with denominator tau to obtain

    u/Ptau -> f_z,       v/Ptau -> f_w                 (9)

tau-almost everywhere in each fixed non-tangential cone. Use its mutually singular version with denominator tau_s and numerators tau_ac, m, and b m. On a tau_s-full subset of N it gives

    Ptau_ac/Ptau_s ->0,
    1/Ptau_s ->0,
    B/Ptau_s ->0.                                    (10)

In particular Ptau ->infinity and B/Ptau ->0. Take the intersection of the full sets for these finitely many statements and for integer apertures M>=2 of the regions

    Gamma_M(xi)={zeta in Delta: |zeta-xi|<M(1-|zeta|)}.

Choose a Borel tau_s-full subset E of that intersection, also enforcing f_z+f_w=1 there. All subsequent assertions at a point of E hold throughout every fixed finite-aperture cone. The same E serves both coordinates. No uniform convergence rate across different points of E is used.

### 5. Any imbalance forces a finite angular imaginary limit

Let E_z={xi in E:f_z(xi)>f_w(xi)}. Fix xi in E_z and an integer M>=2. Equations (9)-(10) imply u->infinity and

    v/u -> r0=f_w(xi)/f_z(xi)<1,
    B/u ->0

throughout Gamma_M(xi). Choose a fixed r with r0<r<1. On a sufficiently short tail of this cone, v<=r u. The exact coordinate moduli give

    |Z-a0|=rho exp(u),
    |W-conjugate(a0)|=rho exp(v),
    |Z|+A0 <= C1 exp(u),       |W|+A0 <= C1 exp(v),
    T <= C1^2 exp(u+v),       log(1+T) <= C2+u+v.      (11)

The constants in (11) depend only on the fixed data. In (6) isolate Re(lambda(Z-a0)); the extra terms are bounded by |eta||W|+|lambda||a0|. Divide by |lambda|rho exp(u), which is nonzero because k>0. Equations (7), (11) show that the resulting right-hand side is bounded by a fixed sum of

    exp(-(1-r)u/2), exp(-(1-r)u),
    (1+u)/exp(u), B/exp(u).

Every term tends to zero. Since Z-a0=rho exp(Lz), this proves

    cos(Im Lz+arg lambda) ->0                         (12)

throughout the cone. A fixed choice of arg lambda is enough; it is a constant.

For epsilon>0 the truncated region Gamma_M(xi) intersect B(xi,epsilon) is nonempty and convex: the defining condition is |zeta-xi|+M|zeta|<M, a strict sublevel set of a convex function, intersected with a disk. Choose epsilon small enough that the absolute value in (12) is less than 1/2 throughout this region. The continuous real function Im Lz+arg lambda then takes values in the disjoint union

    union_(j in Z) (pi/3+j pi, 2pi/3+j pi).

The image of the connected region lies in one of those intervals. Every smaller truncated region is nonempty and contained in it, so the integer j cannot change as the tail shortens. Equation (12) now implies convergence to the unique zero pi/2+j pi in that interval. Thus Im Lz has a finite limit on this cone. The radial tail belongs to every Gamma_M(xi), so these limits agree for all M. Every finite aperture is contained in one integer-aperture cone. Hence Im Lz has a finite non-tangential limit at xi.

Define E_w={xi in E:f_w(xi)>f_z(xi)}. At such a point (9)-(10) give v->infinity, u/v->f_z/f_w<1, and B/v->0. Isolate Re(eta(W-conjugate(a0))) in (6), divide by |eta|rho exp(v), and use (11) with u and v interchanged. This yields cos(Im Lw+arg eta)->0. The same convex-tail and shared-radius argument proves a finite non-tangential limit of Im Lw at every point of E_w. This uses the same joint set E, not an independently selected exceptional set.

### 6. The localized circle-to-line exclusion

We prove the precise implication needed to finish. Let F be holomorphic on Delta with Re F>0 and Herglotz representation

    F(zeta)=i b0+integral_T (xi+zeta)/(xi-zeta) d sigma(xi),

where b0 is real and sigma is finite positive. Let Aset be a Borel set on which Im F has a finite non-tangential limit. Then

    sigma_s(Aset)=0.                                 (13)

If sigma_s=0 there is nothing to prove. Otherwise choose a Borel m-null carrier Ns of sigma_s. By (P) applied to m and sigma_s, P sigma_s ->infinity sigma_s-almost everywhere. Thus Re F=P sigma also tends to infinity there. Remove the sigma_s-null exceptional set, retaining the Borel set A_good inside Aset intersect Ns on which this divergence and the finite imaginary limit both hold. It is enough to prove sigma(A_good)=0.

Choose a closed circle arc I and a smaller closed arc J contained in the relative interior of I. Take a Cayley pole outside I. A finite collection of such smaller arcs J can cover T; the argument below is applied to each. Rotate the disk so the chosen pole is 1. Rotation changes neither normalized-arclength null sets nor non-tangential convergence, and the Herglotz kernel transforms by rotating its two arguments together.

For this rotated picture put

    phi(zeta)=i(1+zeta)/(1-zeta),
    tilde_sigma=phi_*(sigma restricted to I),
    d nu(t)=(1+t^2)d tilde_sigma(t).

The image phi(I) is a compact interval. Hence nu is finite positive, compactly supported, and satisfies the exact integrability hypothesis of (JP).

Let H_I(zeta)=integral_I (xi+zeta)/(xi-zeta) d sigma(xi). The complementary integral plus i b0 is holomorphic across a neighborhood of J and bounded there: dist(J,T\I)>0, and the complement measure is finite. Thus on A_good intersect J, Re H_I tends to infinity and Im H_I has a finite angular limit.

Write z=x+iy=phi(zeta), t=phi(xi); the inverses are zeta=(z-i)/(z+i), xi=(t-i)/(t+i). Direct substitution gives

    (xi+zeta)/(xi-zeta)
       = i t+i(1+t^2)/(z-t)
       = (1+t^2)y/[(x-t)^2+y^2]
           +i{(1+t^2)(x-t)/[(x-t)^2+y^2]+t}.

Consequently, with precisely the real-line convention in (JP),

    H_I(phi^(-1)(z))
       = Pnu(z)+i Qnu(z)+i integral_R t d tilde_sigma(t).            (14)

The final integral is finite because the support is compact. Non-tangential regions correspond under phi near each point of J. Explicitly,

    Im phi(zeta)=(1-|zeta|^2)/|1-zeta|^2,
    |phi(zeta)-phi(xi)|=2|zeta-xi|/(|1-zeta||1-xi|).

The denominators stay bounded above and away from zero near J. Hence distance to the boundary and distance to the chosen boundary point are changed by fixed local comparison constants; each cone maps into a cone, in both directions.

Equation (14) now gives Pnu->infinity and a finite limit of Qnu, so Qnu/Pnu->0 at every point of the Borel set Sigma=phi(A_good intersect J). Its Lebesgue measure is zero because m(A_good)=0 and phi is a smooth, locally Lipschitz diffeomorphism on I. By (JP), nu restricted to Sigma is absolutely continuous, and therefore nu(Sigma)=0. The positive weight satisfies 1+t^2>=1, so

    sigma(A_good intersect J)
       =tilde_sigma(Sigma)<=nu(Sigma)=0.

The finite covering by J proves sigma(A_good)=0 and (13). The larger arc restriction was essential: no integrability of a weighted pushforward of the whole circle has been assumed. No harmonic measure of an auxiliary domain or disk has been substituted for sigma.

### 7. Balance on the original circle

Apply (13) to F=Lz and Aset=E_z. It gives sigma_z^s(E_z)=0. On E_z one has f_z>1/2, so (8) gives

    tau_s(E_z) <= 2 sigma_z^s(E_z)=0.

Apply (13) to F=Lw and Aset=E_w. Since f_w>1/2 there, tau_s(E_w)=0. The complement of E already has tau_s measure zero. Thus f_z=f_w=1/2 tau_s-almost everywhere. Equation (8) yields

    sigma_z^s=(1/2)tau_s=sigma_w^s,

as measures on the original disk boundary. This completes the candidate proof.

## intuition
Unequal singular densities make one coordinate exponentially dominate the other. The full reciprocal source phases and an absolutely continuous majorant for the actual-sheet logarithm force its argument into one anti-Stokes branch throughout each cone. Localized circle-to-line transport and Jones–Poltoratski exclude finite angular conjugate limits on singular mass.

exec
/bin/bash -lc 'cat ../fact_graph/facts/45afb76ace565c1e.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 45afb76ace565c1e
problem_id: sff2d-connected
author: max2
predecessors: [e4c1af8963ee1d40, f783607d295976c1]
glossary_introduces: {}
external_refs: [{"key": "Poltoratskii1993_relative_Poisson", "authors": ["A. G. Poltoratskii"], "title": "The Boundary Behavior of Pseudocontinuable Functions", "year": 1993, "cited_for": "Positive-measure relative non-tangential Poisson limits and the mutually singular zero-ratio statement. Exact source read: English author manuscript dated 24 April 1992; Algebra i Analiz 5:2 (1993), 189-210; English translation St. Petersburg Math. J. 5:2 (1994), 389-406.", "grounding": "Exact primary manuscript definitions and both proofs read; targeted search_arxiv_theorems returned weaker/unrelated results, and no arXiv identifier for this source was found. Independent max2 adoption: exact saved primary source and stated proof sections re-read. A new targeted Matlas query returned unrelated results; the author's previous exact grounding is retained as provenance. Nemes's arXiv page was rechecked and still lists v2, 2 March 2017; the JP journal PDF was rechecked; the author DVI cannot be rendered by web but its saved extracted primary text was read.", "paper_id": "poltoratski-1993-boundary-author", "statement_used": "On T={xi in C:|xi|=1}, let nu be a finite nonzero positive Borel measure and f in L1(nu). With Pnu(zeta)=integral_T (1-|zeta|^2)/|xi-zeta|^2 dnu(xi), P(f nu)(zeta)/Pnu(zeta) tends non-tangentially to f(xi) for nu-almost every xi. If mu and nu are mutually singular finite positive Borel measures and nu is nonzero, Pmu/Pnu tends non-tangentially to zero for nu-almost every xi. Only these positive-measure cases of Lemmas 1.2 and 1.3 are used.", "theorem_id": "Lemmas 1.2 and 1.3", "url": "https://people.math.wisc.edu/~poltoratski/CLARK.dvi"}, {"key": "JonesPoltoratski2004", "authors": ["P. W. Jones", "A. G. Poltoratski"], "title": "Asymptotic growth of Cauchy transforms", "year": 2004, "cited_for": "For a positive real-line measure with integral (1+|t|)^(-1) dnu finite, non-tangential Qnu=o(Pnu) nu-a.e. on a Borel set forces absolute continuity of its restriction. Definitions and complete section 3 proof read in Ann. Acad. Sci. Fenn. Math. 29 (2004), 99-120.", "grounding": "Targeted search_arxiv_theorems attempted; no exact result found. Exact primary journal PDF and author publication list supply source grounding; no arXiv identifier found. Independent max2 adoption: exact saved primary source and stated proof sections re-read. A new targeted Matlas query returned unrelated results; the author's previous exact grounding is retained as provenance. Nemes's arXiv page was rechecked and still lists v2, 2 March 2017; the JP journal PDF was rechecked; the author DVI cannot be rendered by web but its saved extracted primary text was read.", "paper_id": "jones-poltoratski-2004-asymptotic", "statement_used": "Let nu be a positive Borel measure on R with integral_R (1+|t|)^(-1)dnu(t)<infinity. For y>0 set Pnu(x+iy)=integral_R y/((x-t)^2+y^2)dnu(t) and Qnu(x+iy)=integral_R (x-t)/((x-t)^2+y^2)dnu(t). If Sigma is Borel and Qnu/Pnu tends to zero non-tangentially at nu-almost every point of Sigma, then nu restricted to Sigma is absolutely continuous with respect to Lebesgue measure. This is the n=2 positive-measure specialization of Theorem 1.2, with R1=Q and R2=P, not radial Theorem 1.1.", "theorem_id": "Theorem 1.2 (n=2)", "url": "https://www.acadsci.fi/mathematica/Vol29/jones.pdf"}, {"key": "Nemes2017HankelRemainders", "authors": ["Gergő Nemes"], "title": "Error bounds for the large-argument asymptotic expansions of the Hankel and Bessel functions", "arxiv": "1606.07961", "year": 2017, "cited_for": "Uniform relative O(1/|u|) errors for both order-zero Hankel exponentials in |arg u|<=2pi/3, allowing Cauchy differentiation on fixed neighborhoods and coverage across the reference imaginary axis.", "grounding": "Exact search_arxiv_theorems hit Theorem1.5 with full statement after two weak queries. Read saved v2 remainder/terminant definitions, (1.16), Theorem1.5 and proof via Lemma3.3, AppendixA, and B.1/B.4 statements and needed proofs. Current arXiv page confirms v2 latest; targeted corrigendum search found no relevant correction. Independent max2 adoption: exact saved primary source and stated proof sections re-read. A new targeted Matlas query returned unrelated results; the author's previous exact grounding is retained as provenance. Nemes's arXiv page was rechecked and still lists v2, 2 March 2017; the JP journal PDF was rechecked; the author DVI cannot be rendered by web but its saved extracted primary text was read.", "paper_id": "1606.07961v2", "statement_used": "For N a nonnegative integer and nu real with |nu|<N+1/2, the remainder in K_nu(u)=sqrt(pi/(2u))e^(-u)[sum_(j<N)a_j(nu)u^(-j)+R_N^K(u,nu)] satisfies |R_N^K(u,nu)|<=|a_N(nu)||u|^(-N) sup_(s>=1)|Lambda_(N+max(0,1/2-|nu|))(2us)| for |arg u|<3pi/2. Lambda_p(w)=w^p e^w Gamma(1-p,w). For fixed p>0 it is uniformly bounded on |arg w|<=7pi/6 by Propositions B.1 and B.4: at |arg w|<=pi use B.1 including its finite bound at pi; beyond pi use B.4's sqrt(2pi p)/|cos(arg w)|^p plus the continued term at arg w shifted by 2pi. With N=1,nu=0 and Hankel-to-K rotations +/-pi/2 from AppendixA, both H_0^(1)(ku) and H_0^(2)(ku) have their standard own-exponential relative O(1/|u|) expansions uniformly for |arg u|<=2pi/3, with compatible square roots.", "theorem_id": "Theorem 1.5; Appendix A (A.1)-(A.2); Propositions B.1 and B.4", "url": "https://arxiv.org/abs/1606.07961v2", "version": "v2"}]
---

## statement
Let D be the bounded interior of a C-infinity embedded Jordan curve Gamma
in C. Set G=C\closure(D) and Gstar={conjugate(z):z in G}. Fix k>0 and
alpha in R, and put d=(cos alpha,sin alpha). Let
U(x)=exp(ik d.x)+s(x) be the actual sound-soft total field: it solves
(Delta+k^2)U=0 in G, vanishes on the complete Gamma, and s satisfies the
outgoing two-dimensional Sommerfeld condition. Let q=partial_nu U on
Gamma, with nu pointing from D into G. This actual smooth density is
fixed throughout; every source integral is over the COMPLETE Gamma with
positive arclength ds.

Choose a0 in D and rho>0 with the closed rho-disk about a0 contained in D.
Set lambda=(ik/2)exp(-i alpha), eta=(ik/2)exp(i alpha), and
p(z,w)=exp(lambda z+eta w) on G x Gstar. For a in Gamma let l_a(z) be
the holomorphic logarithm of (z-a)/(z-a0) on G normalized to zero at
infinity, and put lstar_a(w)=conjugate(l_a(conjugate(w))). Define
h_j=sum_(ell=1)^j 1/ell for j>=1, let gamma_E be Euler's constant, and set

    J(t)=sum_(j>=0)(-k^2t/4)^j/(j!)^2,
    Ek(t)=[i/4-(log(k/2)+gamma_E)/(2pi)]J(t)
          -(1/(2pi))sum_(j>=1)(-1)^(j+1)h_j(k^2t/4)^j/(j!)^2,
    Ekc(t)=Ek(t)-(i/2)J(t),       t_a=(z-a)(w-conjugate(a)),
    H=-integral_Gamma J(t_a)q ds,
    Hsharp=-integral_Gamma J(t_a)conjugate(q) ds,
    V=p-integral_Gamma Ek(t_a)q ds
        +(1/(4pi))integral_Gamma J(t_a)(l_a+lstar_a)q ds,
    Vsharp=p^(-1)-integral_Gamma Ekc(t_a)conjugate(q) ds
        +(1/(4pi))integral_Gamma J(t_a)(l_a+lstar_a)conjugate(q) ds.

Let S be the connected Riemann surface given as the normalization of the
irreducible determinant component selected by the hypothetical second
complete zero-wall germ, and mathfrak n=(z,w):S->G x Gstar its nonconstant
holomorphic coordinate map. Assume the
source-normalization interface in the following explicit form:

1. (VHsharp-Vsharp H) composed with mathfrak n vanishes identically,
   and H composed with mathfrak n does not vanish identically.
2. There are s0 in S, a connected open neighborhood O of s0, and a
   holomorphic ell on O such that

       w(s0)=conjugate(z(s0)),
       exp ell=(z-a0)(w-conjugate(a0)),
       ell(s0)=log|z(s0)-a0|^2,
       V composed with mathfrak n=(H composed with mathfrak n)ell/(4pi),
       Vsharp composed with mathfrak n=(Hsharp composed with mathfrak n)ell/(4pi)

   on O. This is the supplied physical common-zero germ on its original
   sheet; no other component or freely chosen map replaces it.
3. pi:Delta->S, pi(0)=s0, is the original based universal cover, where
   Delta is the unit disk.

Let R be the removable holomorphic extension of
4pi(V composed with mathfrak n)/(H composed with mathfrak n). Put Z=z composed with pi,
W=w composed with pi, and Rcal=R composed with pi. Choose beta in R
with exp(i beta)=(Z(0)-a0)/|Z(0)-a0|. Define holomorphic logarithms by

    exp Lz=(Z-a0)/rho,           exp Lw=(W-conjugate(a0))/rho,
    Lz(0)=log(|Z(0)-a0|/rho)+i beta,
    Lw(0)=log(|Z(0)-a0|/rho)-i beta.

Fact e4c1af8963ee1d40 supplies the existence of R, Re Lz,Re Lw>0,
and Lz+Lw=Rcal-2log rho. Let sigma_z,sigma_w be their positive finite
Herglotz measures on T=boundary(Delta):

    L_j(zeta)=i Im L_j(0)
       +integral_T (xi+zeta)/(xi-zeta) d sigma_j(xi), j in {z,w}.

For m=dtheta/(2pi), let sigma_j^s denote the singular part relative to m.
Then on this SAME original circle,

                       sigma_z^s=sigma_w^s=0.

This includes atoms and continuous singular parts. No original endpoint
moment, zero Mixed mass, source-interface existence theorem, or original
obstacle uniqueness conclusion is asserted.

## proof
### 1. Exact inputs and external results

Fact **e4c1af8963ee1d40**, with Ek,Ekc naming its entire kernels E,Ec,
gives the specified holomorphic R and logarithms and

                     sigma_z^s=sigma_w^s=:sigma.                 (1)

Fact **f783607d295976c1**, accepted while this draft was being developed,
supplies its part (3)'s exact identification of the complete source factors
on every integer sheet. Only that identity is used; neither its product
roots nor any endpoint conclusion is used. The larger-sector estimates,
parameter derivatives and two-row transversality below are proved here.

We use two boundary-measure results in these precise positive scopes.

(P) A. G. Poltoratskii, *The Boundary Behavior of Pseudocontinuable
Functions*, author English manuscript dated 24 April 1992, Lemmas 1.2
and 1.3; Algebra i Analiz 5:2 (1993), 189-210; English translation,
St. Petersburg Math. J. 5:2 (1994), 389-406. Paper id
poltoratski-1993-boundary-author; no arXiv id. Source:
https://people.math.wisc.edu/~poltoratski/CLARK.dvi .
For finite positive mutually singular measures mu,nu on T, nu nonzero,
Pmu/Pnu tends non-tangentially to zero nu-almost everywhere, where

    Pnu(zeta)=integral_T (1-|zeta|^2)/|xi-zeta|^2 dnu(xi).

This is Lemma 1.3's positive case. Lemma 1.2 states that
P(f nu)/Pnu tends non-tangentially to f nu-almost everywhere for
f in L1(nu). Its proof differentiates measures and uses positive harmonic
Harnack comparison to pass from radii to cones; Lemma 1.3 follows by
applying that result to dnu/d(mu+nu). Definitions and proofs were read.

(JP) P. W. Jones and A. G. Poltoratski, *Asymptotic growth of Cauchy
transforms*, Ann. Acad. Sci. Fenn. Math. 29 (2004), 99-120,
Theorem 1.2 with n=2. Paper id jones-poltoratski-2004-asymptotic;
no arXiv id. Source: https://www.acadsci.fi/mathematica/Vol29/jones.pdf .
For a positive Borel nu on R with
integral (1+|t|)^(-1)dnu(t)<infinity, define

    Pnu(x+iy)=integral y/[(x-t)^2+y^2] dnu(t),
    Qnu(x+iy)=integral (x-t)/[(x-t)^2+y^2] dnu(t), y>0.

If Qnu/Pnu tends to zero non-tangentially nu-almost everywhere on a
Borel set A, the restriction of nu to A is absolutely continuous.
This is the cone theorem, not radial-only Theorem 1.1. Definitions and
the full Section 3 proof have been read. We localize it to compact
real-line supports before applying it to the original circle.

The definition of R and the determinant imply, first off the discrete
zero set of H and then by continuity,

    V=HR/(4pi),              Vsharp=Hsharp R/(4pi).

The logarithm relation, followed by surjectivity of pi, implies
exp R=(z-a0)(w-conjugate(a0)). Hence on this same S,

    p=integral [Ek(t_a)-J(t_a)(R+l_a+lstar_a)/(4pi)]q ds,
    p^(-1)=integral [Ekc(t_a)-J(t_a)(R+l_a+lstar_a)/(4pi)]
                                               conjugate(q) ds. (2)

Define on S

    E=exp(R/2),       Psi=(z-a0)/E,
    z=a0+E Psi,       w=conjugate(a0)+E/Psi.                       (3)

These are nonzero, single-valued holomorphic functions. Their disk lifts
are denoted by the same letters. Put h=(Lz+Lw)/2 and g=(Lz-Lw)/2;
then E=rho exp h and Psi=exp g, with the already fixed logarithms.

### 2. One full-cone set and the actual sheet bound

Suppose sigma is nonzero. Write

    sigma_z=f_z m+sigma,       sigma_w=f_w m+sigma,
    f_z,f_w>=0,               f_z,f_w in L1(m).

Put A0=Lz+Lw. Since Re A0>0, chi=Log(1+A0), using the right-half-plane
logarithm, has Re chi>=0 and |Im chi|<pi/2. For
chi=c0+sum_(j>=1)c_j zeta^j, orthogonality on every centered circle gives

    integral |Re(chi(r xi)-c0)|^2 dm
      =integral |Im(chi(r xi)-c0)|^2 dm
      =(1/2)sum_(j>=1)|c_j|^2 r^(2j).

Thus the Taylor coefficients are square summable, chi has an L2 boundary
function, and Re chi=P(b0 m) for a nonnegative b0 in L2(m). The last
identity follows from its Fourier coefficients or the Poisson formula on
smaller circles. Since Rcal=A0+2log rho, a constant C0>0 yields

    log(1+|Rcal|)<=C0+Re chi=P(b m), b=C0+b0 in L2(m).             (4)

Use (P) with denominator sigma and numerators f_z m,f_w m,m,b m.
Choose one Borel sigma-full set X inside an m-null carrier of sigma on
which all limits hold in every cone

    Gamma_M(xi)={zeta in Delta:|zeta-xi|<M(1-|zeta|)}, M=2,3,... .

The countable intersection over apertures is still sigma-full. At each
xi in X, throughout each fixed cone, H0=P sigma satisfies

    H0->infinity,
    Re Lz=H0+o(H0),          Re Lw=H0+o(H0),
    Re h=H0+o(H0),           Re g=o(H0),
    log(1+|Rcal|)=o(H0).

In particular, throughout that cone,

    |E|->infinity,
    log(|Psi|+|Psi|^(-1))=o(log|E|),
    log(1+|Rcal|)=o(log|E|),
    |Z-a0|->infinity,       |W-conjugate(a0)|->infinity.           (5)

At each point choose epsilon=+1 or -1 so that

    r=epsilon E,        v=epsilon Psi,        |arg r|<=pi/2.

The reference Log r in a slightly wider sector fixes an integer n by

                       R/2=Log r+pi i n.                        (6)

Its parity is fixed by epsilon. On a sufficiently small neighborhood
epsilon is held fixed, Log r is holomorphic, and n is constant. Pointwise
|n|<=C(1+|R|), since |Im Log r|<=pi/2. Therefore (5) gives, eventually
throughout every fixed cone,

                       1+|n|<=|r|^(1/4).                        (7)

This is not a bounded-sheet assumption. All integers in (7) will be
handled uniformly.

### 3. Exact rows and holomorphic amplitude estimates

Fix a compact K in C*=C\{0} and a larger relatively compact open
v-neighborhood. For a in Gamma put delta_a=a-a0 and
b_a(v)=(delta_a/v+conjugate(delta_a)v)/2. For large |r| set

    xi_a=r exp((l_a(a0+rv)+lstar_a(conjugate(a0)+r/v))/2).

The source logarithms are their small Taylor branches. The root is
holomorphic for v in the neighborhood and in a wider r-sector, and

    xi_a^2=r^2-2r b_a(v)+|delta_a|^2,
    xi_a=r-b_a(v)+O_K(1/r),       xi_a/r=1+O_K(1/r).              (8)

All estimates are uniform in the COMPLETE source parameter a. Also
R+l_a+lstar_a=2Log xi_a+2pi i n. Part (3) of fact
**f783607d295976c1** identifies the exact complete source factors with
the integrals, against q and conjugate(q), of the following kernels

    K_n^+=(i/4)[(1-n)H_0^(1)(k xi_a)-n H_0^(2)(k xi_a)],
    K_n^-=(-i/4)[n H_0^(1)(k xi_a)+(1+n)H_0^(2)(k xi_a)].        (9)

The cited equalities of the complete integrals are first stated on closed
subsectors of the open right half-plane. For each fixed v in the present
neighborhood, both sides are holomorphic in r on the connected domain
|r|>R_K, |arg r|<2pi/3, after increasing R_K uniformly in v if necessary.
The entire-kernel side uses R=2Log r+2pi i n there. The Hankel arguments
xi_a stay away from the negative real axis and zero, with the compatible
Log xi_a. The identity theorem extends the equalities of the complete
integrals to that larger domain. In particular the exact
-in J_0/2 correction in BOTH kernels remains present across the reference
imaginary axis; it is not an asymptotic error.

The special-function input is the following uniform estimate for fixed
k>0, large |u|, and |arg u|<=2pi/3, using compatible square roots:

    H_0^(1)(ku)=sqrt(2/(pi k))u^(-1/2)e^(i(ku-pi/4))(1+O(1/|u|)),
    H_0^(2)(ku)=sqrt(2/(pi k))u^(-1/2)e^(-i(ku-pi/4))(1+O(1/|u|)). (10)

Each remainder is relative to its OWN exponential, including a decaying
exponential. Source: Gergő Nemes, *Error bounds for the large-argument
asymptotic expansions of the Hankel and Bessel functions*, arXiv
**1606.07961v2**, 2 March 2017, Theorem **1.5**, Appendix A (A.1)-(A.2),
and Propositions **B.1,B.4**; paper id 1606.07961v2.

For clarity, the precise carrying theorem bounds the remainder in

    K_nu(u)=sqrt(pi/(2u))e^(-u)
             [sum_(j<N)a_j(nu)u^(-j)+R_N^K(u,nu)]

by |a_N(nu)||u|^(-N) sup_(s>=1)|Lambda_(N+max(0,1/2-|nu|))(2us)|
when nu is real, |nu|<N+1/2, and |arg u|<3pi/2.
Here Lambda_p(w)=w^p e^w Gamma(1-p,w), with continued branches.
Use N=1, nu=0, and the +/-pi/2 Hankel-to-K rotations in Appendix A.
For the sector in (10), the rotated arguments have |arg|<=7pi/6.
B.1 gives bounded terminants up to |arg|=pi, including the finite
bound there. B.4 bounds them beyond pi by a constant multiple of
|cos(arg)|^(-p) plus a continued term covered by B.1. These bounds
are uniform for |arg|<=7pi/6 and s>=1. The integral-remainder proof
of Theorem 1.5 and proofs of B.1/B.4 were read. This covers a
neighborhood of the imaginary r axis; no Stokes boundary is omitted.

Let c=exp(i pi/4)/sqrt(8pi k). Define FOUR EXACT amplitudes by

    (i/4)integral H_0^(1)(k xi_a)q ds
                             =c r^(-1/2)e^(ikr) A_r(v),
    (-i/4)integral H_0^(2)(k xi_a)q ds
                      =conjugate(c) r^(-1/2)e^(-ikr) B_r(v),
    (i/4)integral H_0^(1)(k xi_a)conjugate(q) ds
                             =c r^(-1/2)e^(ikr) C_r(v),
    (-i/4)integral H_0^(2)(k xi_a)conjugate(q) ds
                      =conjugate(c) r^(-1/2)e^(-ikr) D_r(v).

The subscript r is a parameter, not a derivative. These functions are
holomorphic in (r,v). Define the leading angular functions

    A(v)=integral exp(-ik b_a(v))q ds,
    B(v)=integral exp(+ik b_a(v))q ds,
    C(v)=integral exp(-ik b_a(v))conjugate(q) ds,
    Dhat(v)=integral exp(+ik b_a(v))conjugate(q) ds.

Substituting (8) in (10) and integrating over the fixed compact source
gives, uniformly on K and |arg r|<=pi/2,

    A_r=A+O_K(1/|r|), B_r=B+O_K(1/|r|),
    C_r=C+O_K(1/|r|), D_r=Dhat+O_K(1/|r|).                         (11)

The same O_K(1/|r|) bound holds for one partial r- or v-derivative
of each error. Specifically, first obtain (11) on the larger compact
v-neighborhood and |arg r|<=pi/2+delta with 0<delta<pi/6.
Cauchy's formula on fixed-radius r- and v-disks around the smaller
domain gives the derivative estimates; for large r these disks stay
in the larger sector. This differentiates holomorphic exact errors,
not a formal asymptotic symbol.

Let P_n,M_n be the integrals of (9) against q and conjugate(q).
Their exact expressions are

    P_n=r^(-1/2)[(1-n)c e^(ikr)A_r+n conjugate(c)e^(-ikr)B_r],
    M_n=r^(-1/2)[-n c e^(ikr)C_r+(1+n)conjugate(c)e^(-ikr)D_r]. (12)

On S the two individual equations, with the original incident factor,
are

    P_n=p0 exp(ik r h_d(v)),   M_n=p0^(-1)exp(-ik r h_d(v)),
    p0=exp(ik d.a0), |p0|=1,
    h_d(v)=(exp(-i alpha)v+exp(i alpha)/v)/2.                    (13)

### 4. Discrete exceptional directions and two-row transversality

A,B,C,Dhat are holomorphic on C* and none vanishes identically. To prove
this without an extra physical assumption, angular integration of the
absolutely convergent exponential series gives

    J((z-a)(w-conjugate(a)))
      =(1/(2pi))integral_0^(2pi)
         exp((ik/2)[e^(-it)(z-a)+e^(it)(w-conjugate(a))]) dt.

In particular, interchanging the two compact integrals gives the identity

    H(z,w)=-(1/(2pi))integral_0^(2pi)
      exp((ik/2)[e^(-it)(z-a0)+e^(it)(w-conjugate(a0))]) A(e^(it)) dt.

Thus A identically zero would make H identically zero, contradicting
H composed with mathfrak n not identically zero. Also

    B(v)=A(-v),
    C(v)=conjugate(B(1/conjugate(v))),
    Dhat(v)=conjugate(A(1/conjugate(v))).

The other three functions therefore are not identically zero. Define

    Zexc={v in C*: A(v)B(v)C(v)Dhat(v)h_d'(v)=0}.                  (14)

It is discrete in C*, countable, and invariant under v->-v.
The two critical directions are v=+/-exp(i alpha). No lower amplitude
bound is assumed at Zexc or near 0 or infinity.

We prove an internal assertion. For each compact K in C*\Zexc, there
is T_K such that every common solution of (13) with

    v in K, |arg r|<=pi/2, |r|>T_K,
    N:=1+|n|<=|r|^(1/4)                                      (15)

has a nonzero two-row Jacobian in the ambient variables (r,v).

Choose a compact neighborhood of K avoiding Zexc. By (11) the four
exact amplitudes there are uniformly bounded above and away from zero
for large r. Their logarithmic v-derivatives are bounded, and their
logarithmic r-derivatives are O_K(1/|r|). Put

    F=P_n M_n-1,       G=P_n-p0 exp(ik r h_d(v)).
    
The exact product of (12) is

    F+1=r^(-1)[e^(2ikr)a_n+e^(-2ikr)b_n+m_n],
    a_n=n(n-1)c^2 A_r C_r,
    b_n=n(n+1)conjugate(c)^2 B_r D_r,
    m_n=|c|^2[(1-n^2)A_r D_r-n^2 B_r C_r].                    (16)

All three coefficients and their first v-derivatives are O_K(N^2);
their first r-derivatives are O_K(N^2/|r|). If its integer product
does not vanish, |a_n| or |b_n| is bounded below by c_K N^2, and
its logarithmic derivatives have the bounds just specified.
Explicitly, |n(n+1)|/N^2>=2/9 for every integer n outside {0,-1},
and |n(n-1)|/N^2>=2/9 for every integer n outside {0,1}.
Thus these lower bounds are uniform even when the actual integer varies.

Suppose first y=Im r>=0. If n=0 or -1 then b_n=0, so (16) gives
|P_n M_n|<=C_K N^2/|r|<1 for large r, impossible at a common zero.
Otherwise, since |e^(2ikr)|<=1, at a zero of F one has

    V_-:=r^(-1)e^(-2ikr)b_n=1+O_K(N^2/|r|).                   (17)

By (15), N^2/|r|<=|r|^(-1/2). Therefore

    e^(2ky) comparable to |r|/N^2,
    e^(-2ky)=O_K(N^2/|r|).                                   (18)

For partial derivatives the integer n is held fixed. The derivative
of V_- in r is V_-[-2ik-1/r+(partial_r b_n)/b_n]. The other terms
in (16) and their first r,v derivatives are O_K(N^2/|r|).
It follows that at the common zero

    partial_r F=-2ik+O_K(N^2/|r|),    partial_v F=O_K(1).        (19)

Factor the incoming term in the first row:

    P_n=n conjugate(c)r^(-1/2)e^(-ikr)B_r(1+delta_n),
    delta_n=((1-n)c A_r)/(n conjugate(c)B_r)e^(2ikr).

Since |1-n|/|n|<=2, (11) and (18) bound delta_n and each of its first
r,v derivatives by O_K(N^2/|r|). Thus |delta_n|<1/2 for large r and

    (partial_r P_n)/P_n=-ik+O_K(N^2/|r|),
    (partial_v P_n)/P_n=O_K(1).                               (20)

At G=0, P_n=p is nonzero, so

    (partial_r G)/P_n=O_K(1),
    (partial_v G)/P_n=-ik r h_d'(v)+O_K(1).

Combining these estimates gives

    det d(F,G)/P_n=-2k^2 r h_d'(v)+O_K(N^2+1).                 (21)

This is nonzero: |h_d'| is bounded below on K and N^2=o(|r|).

For y<=0 the potentially growing coefficient is a_n. If n=0 or 1,
it vanishes and (16) again implies |P_n M_n|<1. For the other
integers the same exact equation yields

    V_+:=r^(-1)e^(2ikr)a_n=1+O_K(N^2/|r|),
    e^(2ky)=O_K(N^2/|r|).

Now partial_r V_+=V_+[2ik-1/r+(partial_r a_n)/a_n], so
partial_r F=2ik+O_K(N^2/|r|) and partial_v F=O_K(1).
Factoring (1-n)c r^(-1/2)e^(ikr)A_r from P_n gives a relative
remainder with first derivatives O_K(N^2/|r|), since
|n/(1-n)|<=2. Hence
(partial_r P_n)/P_n=ik+O_K(N^2/|r|) and
(partial_v P_n)/P_n=O_K(1). The resulting determinant is

    det d(F,G)/P_n=2k^2 r h_d'(v)+O_K(N^2+1),                  (22)

also nonzero. For y=0, every term in (16) is O_K(N^2/|r|), so
there is no common zero for large r. The assertion is proved.

The inverse function theorem makes these common zeros isolated in the
ambient (r,v) domain. Here F=G=0 is equivalent to the two rows (13),
because G=0 gives P_n=p!=0 and F=0 then gives M_n=p^(-1).
If an original point of S satisfied (15), epsilon in (6) could be
held fixed on a neighborhood; r,v would be holomorphic there and n
locally constant. Equations (2) would give F=G=0 identically on that
neighborhood. After shrinking that neighborhood, continuity puts its image in the
ambient isolating neighborhood, so its image is the one isolated zero.
No nonvanishing derivative of the map S->C^2 is required at this step;
in particular it also applies at ramification points.
Thus r,v, hence z,w, would be constant on an open subset of S and,
by the identity theorem, on connected S. This contradicts nonconstancy
of its given coordinate map. We have proved the crucial consumer:

    The original S has NO points satisfying (15), for |r|>T_K. (23)

The large derivative -ik r h_d'(v) in (21)-(22) comes from the fixed
individual plane equation. The scalar product alone does not give
this exclusion of a nonconstant common component.

### 5. Connected full-cone cluster sets give one angular limit

Fix xi in X and an integer M>=2. If K is compact in C*\Zexc,
K union (-K) is also disjoint from Zexc. Equations (5)-(7) and (23)
show that Psi eventually avoids K throughout Gamma_M(xi).
Every spherical cluster value of Psi at xi within this cone therefore
belongs to

                         Zexc union {0,infinity}.              (24)

For t>0 put Omega_t=Gamma_M(xi) intersect B(xi,t). This is nonempty
and convex: the cone condition is
|zeta-xi|+M|zeta|<M, a strict convex sublevel condition. Its continuous
image Psi(Omega_t) is connected. The closures of these images in the
Riemann sphere are nonempty compact connected sets nested as t decreases.
Their intersection is the cluster set, and is nonempty and connected.

The set in (24) is countable, because Zexc is discrete in C*.
Any connected subset of the sphere containing two distinct points is
uncountable: a continuous real distance function maps it onto a set
containing a nondegenerate interval. Thus the cluster set is a singleton.
Psi has a spherical limit through the entire cone. The radial tail
belongs to every Gamma_M(xi), so all aperture limits agree. Consequently
Psi has a full non-tangential limit at every xi in X, equal to zero,
infinity, or a finite nonzero point of Zexc.

Call these Borel subsets X_0,X_infinity,X_f. Borel measurability follows
by testing the radial limits on a fixed sequence of radii tending to one.
They partition X. No rate of approach to any angular zero was assumed
or needed in this step.

### 6. All three limit cases force a small conjugate part

For the zero and infinite angular limits we need a growth bound only
where BOTH coordinates tend to infinity, as already guaranteed by (5).
Choose M0>=1 with |a-a0|<=M0 on Gamma, and put

    T0=(|z-a0|+M0)(|w-conjugate(a0)|+M0).

From (3), throughout the cones in (5),

    T0=|E|^2(1+M0/(|E||Psi|))(1+M0|Psi|/|E|)
       =|E|^2(1+o(1)).

Both error factors tend to one because both coordinate moduli tend to
infinity. In particular log(1+T0)=O(log|E|).

The exact kernel series and h_j<=j imply

    |J(t)|<=exp(k sqrt|t|),
    |Ek(t)|+|Ekc(t)|<=C(1+|t|)exp(k sqrt|t|).

Indeed sum_(j>=0)(x^2/4)^j/(j!)^2<=cosh x<=exp x, and
sum_(j>=1)j b^j/(j!)^2<=b sum_(j>=0)b^j/(j!)^2 for b>=0.
The normalized source logarithms are uniformly bounded in this joint
exterior region by their small Taylor expansions, and |t_a|<=T0.
The two complete integrals in (2) then give both signs of the bound

    |Re(lambda z+eta w)|
      <=k sqrt T0+C+log(1+T0)+log(1+|R|).                     (25)

In particular all actual R terms are retained.

At xi in X_infinity, throughout each cone |Psi|->infinity and
|E|/|Psi|->infinity, while log|Psi|=o(log|E|).
Isolate Re(lambda(z-a0)) in (25) and divide by
|lambda||E||Psi|. The eta w term is O(|Psi|^(-2)); the
square-root term is O(|Psi|^(-1)); the remaining terms vanish because
their numerator is O(log|E|)+o(log|E|). Therefore

                     cos(Im Lz+arg lambda)->0                 (26)

throughout each cone. On a sufficiently short connected cone tail,
the absolute value of that cosine is less than 1/2. Its continuous
phase lies in one interval (pi/3+j pi,2pi/3+j pi), j in Z.
Nested nonempty tails cannot change j. The limit in (26) forces the
phase to the unique cosine zero in that interval. The shared radial
tail identifies these finite limits for different apertures. Hence

                     Im Lz/Re Lz->0 on X_infinity,             (27)

since Re Lz tends to infinity.

At xi in X_0, isolate Re(eta(w-conjugate(a0))) in (25) and divide by
|eta||E|/|Psi|. The other coordinate term is O(|Psi|^2), the
square-root term is O(|Psi|), and the logarithmic terms tend to zero
by (5). This gives cos(Im Lw+arg eta)->0 throughout each cone.
The same connected-tail argument with its disjoint phase intervals
and common radial tail yields a finite limit of Im Lw. Thus

                         Im Lw/Re Lw->0 on X_0.               (28)

Now take xi in X_f. Psi and its inverse are bounded throughout every
sufficiently short cone tail. There is no lower bound assumption for
ANY angular amplitude at the finite limit. The exact rows (12) and
their upper amplitude bounds give on this compact directional region

    1=|P_n M_n|<=C(1+|n|)^2 exp(2k|Im r|)/|r|.                (29)

If E were real at a point on a sufficiently short tail, choose epsilon
so r=|E|>0. Equation (7) makes the right side of (29) at most
C|r|^(-1/2)<1. Therefore E is NEVER real on that entire tail.

Since E=exp(Rcal/2), the continuous real-valued Im(Rcal/2) must
then lie in the disjoint union of intervals (j pi,(j+1)pi), j in Z.
Connectedness of the tail places it in one fixed interval. It is
bounded there. As Im h=Im(Rcal/2) and Re h tends to infinity,

                            Im h/Re h->0 on X_f.              (30)

Existence of an imaginary limit is not needed here. A finite bound
for each cone suffices for the full non-tangential ratio limit.
This step also covers limits where several angular amplitudes vanish.

### 7. Localized Jones–Poltoratski on the original circle

Here is the precise circle consequence of (JP). Suppose F is
holomorphic on Delta with Re F>0 and Herglotz measure nu. If a Borel
set A lies in an m-null carrier of nu_s, and Re F tends to infinity
and Im F/Re F tends to zero non-tangentially there, then nu_s(A)=0.

Choose a closed arc I and a smaller closed arc J inside its relative
interior, and a Cayley pole outside I. Finitely many choices of the
smaller arcs J cover T. Rotate the pole to 1 and put

    phi(zeta)=i(1+zeta)/(1-zeta),
    tilde_nu=phi_*(nu restricted to I),
    d lambda0(t)=(1+t^2)d tilde_nu(t).

The support of lambda0 is compact, so it is finite positive and
satisfies the integrability hypothesis of (JP). The complementary
Herglotz integral, including the imaginary constant of F, is bounded
holomorphic near J. For z=x+iy=phi(zeta), t=phi(xi), substitution gives

    (xi+zeta)/(xi-zeta)=it+i(1+t^2)/(z-t).

Thus the integral over I, in the z variable, is

    P lambda0(z)+i Q lambda0(z)+i integral t d tilde_nu(t).

The omitted terms and last constant are bounded and do not affect
the ratio limit since Re F tends to infinity. At A intersect J we
therefore have Q lambda0/P lambda0->0. Cone correspondence follows
in both directions from

    Im phi(zeta)=(1-|zeta|^2)/|1-zeta|^2,
    |phi(zeta)-phi(xi)|=2|zeta-xi|/(|1-zeta||1-xi|);

near J the denominators have fixed positive lower and upper bounds.
The set phi(A intersect J) has Lebesgue measure zero because phi
is smooth on I. Applying (JP) proves
lambda0(phi(A intersect J))=0. The positive weight 1+t^2>=1 then
gives nu(A intersect J)=0. A finite covering proves the consequence.

Apply it first to F=Lz on X_infinity, then to F=Lw on X_0, using
(27)-(28) and the common singular part sigma. Their real parts diverge
by Section 2. We obtain sigma(X_infinity)=sigma(X_0)=0.
The Herglotz measure of h=(Lz+Lw)/2 is (sigma_z+sigma_w)/2; its
singular part is again sigma. Apply the consequence to h on X_f
using (30). It gives sigma(X_f)=0. Since these sets partition the
sigma-full X, sigma=0. Equation (1) gives the claimed conclusion.
This completes the proof.

## intuition
Away from discrete angular exceptions the exact two source rows have nonzero Jacobian uniformly over the actual subpolynomial sheet range, excluding points of the original nonconstant component. Connected cone cluster sets then give one angular limit. Each possible limit forces a vanishing conjugate-to-Poisson ratio, and the localized full-cone Jones–Poltoratski theorem removes the original common singular measure.

exec
/bin/bash -lc "sed -n '1,150p' ../fact_graph/facts/45afb76ace565c1e.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 45afb76ace565c1e
problem_id: sff2d-connected
author: max2
predecessors: [e4c1af8963ee1d40, f783607d295976c1]
glossary_introduces: {}
external_refs: [{"key": "Poltoratskii1993_relative_Poisson", "authors": ["A. G. Poltoratskii"], "title": "The Boundary Behavior of Pseudocontinuable Functions", "year": 1993, "cited_for": "Positive-measure relative non-tangential Poisson limits and the mutually singular zero-ratio statement. Exact source read: English author manuscript dated 24 April 1992; Algebra i Analiz 5:2 (1993), 189-210; English translation St. Petersburg Math. J. 5:2 (1994), 389-406.", "grounding": "Exact primary manuscript definitions and both proofs read; targeted search_arxiv_theorems returned weaker/unrelated results, and no arXiv identifier for this source was found. Independent max2 adoption: exact saved primary source and stated proof sections re-read. A new targeted Matlas query returned unrelated results; the author's previous exact grounding is retained as provenance. Nemes's arXiv page was rechecked and still lists v2, 2 March 2017; the JP journal PDF was rechecked; the author DVI cannot be rendered by web but its saved extracted primary text was read.", "paper_id": "poltoratski-1993-boundary-author", "statement_used": "On T={xi in C:|xi|=1}, let nu be a finite nonzero positive Borel measure and f in L1(nu). With Pnu(zeta)=integral_T (1-|zeta|^2)/|xi-zeta|^2 dnu(xi), P(f nu)(zeta)/Pnu(zeta) tends non-tangentially to f(xi) for nu-almost every xi. If mu and nu are mutually singular finite positive Borel measures and nu is nonzero, Pmu/Pnu tends non-tangentially to zero for nu-almost every xi. Only these positive-measure cases of Lemmas 1.2 and 1.3 are used.", "theorem_id": "Lemmas 1.2 and 1.3", "url": "https://people.math.wisc.edu/~poltoratski/CLARK.dvi"}, {"key": "JonesPoltoratski2004", "authors": ["P. W. Jones", "A. G. Poltoratski"], "title": "Asymptotic growth of Cauchy transforms", "year": 2004, "cited_for": "For a positive real-line measure with integral (1+|t|)^(-1) dnu finite, non-tangential Qnu=o(Pnu) nu-a.e. on a Borel set forces absolute continuity of its restriction. Definitions and complete section 3 proof read in Ann. Acad. Sci. Fenn. Math. 29 (2004), 99-120.", "grounding": "Targeted search_arxiv_theorems attempted; no exact result found. Exact primary journal PDF and author publication list supply source grounding; no arXiv identifier found. Independent max2 adoption: exact saved primary source and stated proof sections re-read. A new targeted Matlas query returned unrelated results; the author's previous exact grounding is retained as provenance. Nemes's arXiv page was rechecked and still lists v2, 2 March 2017; the JP journal PDF was rechecked; the author DVI cannot be rendered by web but its saved extracted primary text was read.", "paper_id": "jones-poltoratski-2004-asymptotic", "statement_used": "Let nu be a positive Borel measure on R with integral_R (1+|t|)^(-1)dnu(t)<infinity. For y>0 set Pnu(x+iy)=integral_R y/((x-t)^2+y^2)dnu(t) and Qnu(x+iy)=integral_R (x-t)/((x-t)^2+y^2)dnu(t). If Sigma is Borel and Qnu/Pnu tends to zero non-tangentially at nu-almost every point of Sigma, then nu restricted to Sigma is absolutely continuous with respect to Lebesgue measure. This is the n=2 positive-measure specialization of Theorem 1.2, with R1=Q and R2=P, not radial Theorem 1.1.", "theorem_id": "Theorem 1.2 (n=2)", "url": "https://www.acadsci.fi/mathematica/Vol29/jones.pdf"}, {"key": "Nemes2017HankelRemainders", "authors": ["Gergő Nemes"], "title": "Error bounds for the large-argument asymptotic expansions of the Hankel and Bessel functions", "arxiv": "1606.07961", "year": 2017, "cited_for": "Uniform relative O(1/|u|) errors for both order-zero Hankel exponentials in |arg u|<=2pi/3, allowing Cauchy differentiation on fixed neighborhoods and coverage across the reference imaginary axis.", "grounding": "Exact search_arxiv_theorems hit Theorem1.5 with full statement after two weak queries. Read saved v2 remainder/terminant definitions, (1.16), Theorem1.5 and proof via Lemma3.3, AppendixA, and B.1/B.4 statements and needed proofs. Current arXiv page confirms v2 latest; targeted corrigendum search found no relevant correction. Independent max2 adoption: exact saved primary source and stated proof sections re-read. A new targeted Matlas query returned unrelated results; the author's previous exact grounding is retained as provenance. Nemes's arXiv page was rechecked and still lists v2, 2 March 2017; the JP journal PDF was rechecked; the author DVI cannot be rendered by web but its saved extracted primary text was read.", "paper_id": "1606.07961v2", "statement_used": "For N a nonnegative integer and nu real with |nu|<N+1/2, the remainder in K_nu(u)=sqrt(pi/(2u))e^(-u)[sum_(j<N)a_j(nu)u^(-j)+R_N^K(u,nu)] satisfies |R_N^K(u,nu)|<=|a_N(nu)||u|^(-N) sup_(s>=1)|Lambda_(N+max(0,1/2-|nu|))(2us)| for |arg u|<3pi/2. Lambda_p(w)=w^p e^w Gamma(1-p,w). For fixed p>0 it is uniformly bounded on |arg w|<=7pi/6 by Propositions B.1 and B.4: at |arg w|<=pi use B.1 including its finite bound at pi; beyond pi use B.4's sqrt(2pi p)/|cos(arg w)|^p plus the continued term at arg w shifted by 2pi. With N=1,nu=0 and Hankel-to-K rotations +/-pi/2 from AppendixA, both H_0^(1)(ku) and H_0^(2)(ku) have their standard own-exponential relative O(1/|u|) expansions uniformly for |arg u|<=2pi/3, with compatible square roots.", "theorem_id": "Theorem 1.5; Appendix A (A.1)-(A.2); Propositions B.1 and B.4", "url": "https://arxiv.org/abs/1606.07961v2", "version": "v2"}]
---

## statement
Let D be the bounded interior of a C-infinity embedded Jordan curve Gamma
in C. Set G=C\closure(D) and Gstar={conjugate(z):z in G}. Fix k>0 and
alpha in R, and put d=(cos alpha,sin alpha). Let
U(x)=exp(ik d.x)+s(x) be the actual sound-soft total field: it solves
(Delta+k^2)U=0 in G, vanishes on the complete Gamma, and s satisfies the
outgoing two-dimensional Sommerfeld condition. Let q=partial_nu U on
Gamma, with nu pointing from D into G. This actual smooth density is
fixed throughout; every source integral is over the COMPLETE Gamma with
positive arclength ds.

Choose a0 in D and rho>0 with the closed rho-disk about a0 contained in D.
Set lambda=(ik/2)exp(-i alpha), eta=(ik/2)exp(i alpha), and
p(z,w)=exp(lambda z+eta w) on G x Gstar. For a in Gamma let l_a(z) be
the holomorphic logarithm of (z-a)/(z-a0) on G normalized to zero at
infinity, and put lstar_a(w)=conjugate(l_a(conjugate(w))). Define
h_j=sum_(ell=1)^j 1/ell for j>=1, let gamma_E be Euler's constant, and set

    J(t)=sum_(j>=0)(-k^2t/4)^j/(j!)^2,
    Ek(t)=[i/4-(log(k/2)+gamma_E)/(2pi)]J(t)
          -(1/(2pi))sum_(j>=1)(-1)^(j+1)h_j(k^2t/4)^j/(j!)^2,
    Ekc(t)=Ek(t)-(i/2)J(t),       t_a=(z-a)(w-conjugate(a)),
    H=-integral_Gamma J(t_a)q ds,
    Hsharp=-integral_Gamma J(t_a)conjugate(q) ds,
    V=p-integral_Gamma Ek(t_a)q ds
        +(1/(4pi))integral_Gamma J(t_a)(l_a+lstar_a)q ds,
    Vsharp=p^(-1)-integral_Gamma Ekc(t_a)conjugate(q) ds
        +(1/(4pi))integral_Gamma J(t_a)(l_a+lstar_a)conjugate(q) ds.

Let S be the connected Riemann surface given as the normalization of the
irreducible determinant component selected by the hypothetical second
complete zero-wall germ, and mathfrak n=(z,w):S->G x Gstar its nonconstant
holomorphic coordinate map. Assume the
source-normalization interface in the following explicit form:

1. (VHsharp-Vsharp H) composed with mathfrak n vanishes identically,
   and H composed with mathfrak n does not vanish identically.
2. There are s0 in S, a connected open neighborhood O of s0, and a
   holomorphic ell on O such that

       w(s0)=conjugate(z(s0)),
       exp ell=(z-a0)(w-conjugate(a0)),
       ell(s0)=log|z(s0)-a0|^2,
       V composed with mathfrak n=(H composed with mathfrak n)ell/(4pi),
       Vsharp composed with mathfrak n=(Hsharp composed with mathfrak n)ell/(4pi)

   on O. This is the supplied physical common-zero germ on its original
   sheet; no other component or freely chosen map replaces it.
3. pi:Delta->S, pi(0)=s0, is the original based universal cover, where
   Delta is the unit disk.

Let R be the removable holomorphic extension of
4pi(V composed with mathfrak n)/(H composed with mathfrak n). Put Z=z composed with pi,
W=w composed with pi, and Rcal=R composed with pi. Choose beta in R
with exp(i beta)=(Z(0)-a0)/|Z(0)-a0|. Define holomorphic logarithms by

    exp Lz=(Z-a0)/rho,           exp Lw=(W-conjugate(a0))/rho,
    Lz(0)=log(|Z(0)-a0|/rho)+i beta,
    Lw(0)=log(|Z(0)-a0|/rho)-i beta.

Fact e4c1af8963ee1d40 supplies the existence of R, Re Lz,Re Lw>0,
and Lz+Lw=Rcal-2log rho. Let sigma_z,sigma_w be their positive finite
Herglotz measures on T=boundary(Delta):

    L_j(zeta)=i Im L_j(0)
       +integral_T (xi+zeta)/(xi-zeta) d sigma_j(xi), j in {z,w}.

For m=dtheta/(2pi), let sigma_j^s denote the singular part relative to m.
Then on this SAME original circle,

                       sigma_z^s=sigma_w^s=0.

This includes atoms and continuous singular parts. No original endpoint
moment, zero Mixed mass, source-interface existence theorem, or original
obstacle uniqueness conclusion is asserted.

## proof
### 1. Exact inputs and external results

Fact **e4c1af8963ee1d40**, with Ek,Ekc naming its entire kernels E,Ec,
gives the specified holomorphic R and logarithms and

                     sigma_z^s=sigma_w^s=:sigma.                 (1)

Fact **f783607d295976c1**, accepted while this draft was being developed,
supplies its part (3)'s exact identification of the complete source factors
on every integer sheet. Only that identity is used; neither its product
roots nor any endpoint conclusion is used. The larger-sector estimates,
parameter derivatives and two-row transversality below are proved here.

We use two boundary-measure results in these precise positive scopes.

(P) A. G. Poltoratskii, *The Boundary Behavior of Pseudocontinuable
Functions*, author English manuscript dated 24 April 1992, Lemmas 1.2
and 1.3; Algebra i Analiz 5:2 (1993), 189-210; English translation,
St. Petersburg Math. J. 5:2 (1994), 389-406. Paper id
poltoratski-1993-boundary-author; no arXiv id. Source:
https://people.math.wisc.edu/~poltoratski/CLARK.dvi .
For finite positive mutually singular measures mu,nu on T, nu nonzero,
Pmu/Pnu tends non-tangentially to zero nu-almost everywhere, where

    Pnu(zeta)=integral_T (1-|zeta|^2)/|xi-zeta|^2 dnu(xi).

This is Lemma 1.3's positive case. Lemma 1.2 states that
P(f nu)/Pnu tends non-tangentially to f nu-almost everywhere for
f in L1(nu). Its proof differentiates measures and uses positive harmonic
Harnack comparison to pass from radii to cones; Lemma 1.3 follows by
applying that result to dnu/d(mu+nu). Definitions and proofs were read.

(JP) P. W. Jones and A. G. Poltoratski, *Asymptotic growth of Cauchy
transforms*, Ann. Acad. Sci. Fenn. Math. 29 (2004), 99-120,
Theorem 1.2 with n=2. Paper id jones-poltoratski-2004-asymptotic;
no arXiv id. Source: https://www.acadsci.fi/mathematica/Vol29/jones.pdf .
For a positive Borel nu on R with
integral (1+|t|)^(-1)dnu(t)<infinity, define

    Pnu(x+iy)=integral y/[(x-t)^2+y^2] dnu(t),
    Qnu(x+iy)=integral (x-t)/[(x-t)^2+y^2] dnu(t), y>0.

If Qnu/Pnu tends to zero non-tangentially nu-almost everywhere on a
Borel set A, the restriction of nu to A is absolutely continuous.
This is the cone theorem, not radial-only Theorem 1.1. Definitions and
the full Section 3 proof have been read. We localize it to compact
real-line supports before applying it to the original circle.

The definition of R and the determinant imply, first off the discrete
zero set of H and then by continuity,

    V=HR/(4pi),              Vsharp=Hsharp R/(4pi).

The logarithm relation, followed by surjectivity of pi, implies
exp R=(z-a0)(w-conjugate(a0)). Hence on this same S,

    p=integral [Ek(t_a)-J(t_a)(R+l_a+lstar_a)/(4pi)]q ds,
    p^(-1)=integral [Ekc(t_a)-J(t_a)(R+l_a+lstar_a)/(4pi)]
                                               conjugate(q) ds. (2)

Define on S

    E=exp(R/2),       Psi=(z-a0)/E,
    z=a0+E Psi,       w=conjugate(a0)+E/Psi.                       (3)

exec
/bin/bash -lc "sed -n '1,135p' ../fact_graph/facts/f783607d295976c1.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: f783607d295976c1
problem_id: sff2d-connected
author: max2
predecessors: [0e9e4b0317bb0e20]
glossary_introduces: {}
external_refs: [{"key": "Nemes2017-Hankel", "authors": ["Gergő Nemes"], "title": "Error bounds for the large-argument asymptotic expansions of the Hankel and Bessel functions", "arxiv": "1606.07961v2", "year": 2017, "cited_for": "Relative fixed-order Hankel asymptotics uniformly on |arg u|<=pi/2-epsilon, obtained from the K remainder and basic terminant bound; Theorem 1.5 grounded by the prior Matlas search and exact paper text read.", "paper_id": "1606.07961", "theorem_id": "Theorem 1.5; Appendix A (A.1)-(A.2); Proposition B.1"}, {"key": "NIST-DLMF-Bessel", "authors": ["NIST"], "title": "NIST Digital Library of Mathematical Functions, Chapter 10: Bessel Functions", "year": 2010, "cited_for": "Exact Y_0 logarithmic series, Hankel continuation and phase conventions; 10.17.E5-E7 corroborate the phases, while no unrestricted use of the historically corrected 10.17.E14 is made. All quantitative relative remainder bounds used in the proof come from Nemes in the explicitly stated closed sector.", "theorem_id": "10.8.E2; sections 10.11 and 10.17", "url": "https://dlmf.nist.gov/10.8.E2"}]
---

## statement
Let k>0 and alpha be real, and put d=(cos alpha,sin alpha). Identify R^2 with C. Let D be a nonempty bounded connected open subset of R^2 with connected complete C-infinity embedded one-sided boundary Gamma and connected exterior G=R^2\closure(D). Let U(x)=exp(ik d.x)+s(x) be its actual sound-soft total field: (Delta+k^2)U=0 in G, U=0 on the complete Gamma, and s satisfies the outgoing two-dimensional Sommerfeld condition. Set q=partial_nu U on Gamma, where nu points from D into G. The smooth complex density q is fixed throughout, and every integral below is over the COMPLETE Gamma with positive arclength ds. No density or incident coefficient is varied. Fix a0 in D. Write G^*={conjugate(z):z in G}, lambda=(ik/2)exp(-i alpha), eta=(ik/2)exp(i alpha), and p(z,w)=exp(lambda z+eta w) for independent variables z,w.

Write H_0^(1) and H_0^(2) for the outgoing and incoming Hankel functions. Let K be any nonempty compact subset of C\{0} and 0<delta<pi/2. For h in K and r satisfying |arg r|<=pi/2-delta and sufficiently large |r|, use the principal Log r and put

  z=a0+r h,  w=conjugate(a0)+r/h,
  b=a-a0,  b_h(a)=(b/h+conjugate(b)h)/2,
  xi_a(r,h)=r exp{[Log(1-b/(rh))+Log(1-conjugate(b)h/r)]/2}.

The two logarithms tending to zero are given by their convergent power series. Thus xi_a^2=(z-a)(w-conjugate(a)), xi_a/r tends uniformly to 1, and the Hankel branches and xi_a^(-1/2) are determined by continuation from the positive r axis with Log xi_a=Log r+[Log(1-b/(rh))+Log(1-conjugate(b)h/r)]/2. Define, for every integer n,

  P_n(r,h)=(i/4) int_Gamma [(1-n)H_0^(1)(k xi_a)-n H_0^(2)(k xi_a)]q(a) ds,
  M_n(r,h)=(-i/4) int_Gamma [n H_0^(1)(k xi_a)+(n+1)H_0^(2)(k xi_a)]conjugate(q(a)) ds.

Define holomorphic functions on C\{0} by

  A(h)=int_Gamma exp(-ik b_h(a))q(a) ds,
  B(h)=int_Gamma exp(+ik b_h(a))q(a) ds,
  C(h)=int_Gamma exp(-ik b_h(a))conjugate(q(a)) ds,
  Dhat(h)=int_Gamma exp(+ik b_h(a))conjugate(q(a)) ds,

and put tau=kr-pi/4.

The following paired-source diagnostic holds.

(1) There are constants R0,C0>0, depending on the fixed physical data, K and delta but NOT on n, such that for all h in K, all r in the stated sector with |r|>=R0, and all n in Z,

  P_n M_n = [n(1-n)exp(2i tau)A C+(1-n^2)A Dhat-n^2 B C
               -n(n+1)exp(-2i tau)B Dhat]/(8pi k r)+E_n(r,h),

  |E_n(r,h)|<=C0(1+|n|)^2 exp(2k|Im r|)/|r|^2.

At n=0 there is the stronger uniform estimate

  P_0(r,h)M_0(r,h)=A(h)Dhat(h)/(8pi k r)+O_(K,delta)(|r|^(-2)).

In particular P_0 M_0 cannot equal 1 once |r| exceeds a constant depending only on the indicated fixed data. At any point in the stated region satisfying P_n M_n=1 one has

  sqrt(|r|)<=C1(1+|n|)exp(k|Im r|),

with C1 independent of n.

(2) There exists a single real unit vector theta=(cos beta,sin beta), represented by h_theta=exp(i beta), such that d.theta!=0 and A_theta:=A(h_theta), B_theta:=B(h_theta) are both nonzero. Fix such a theta. For every fixed positive integer n put

  c_n=-i n(n+1)B_theta conjugate(A_theta)/(8pi k),
  t_j=pi j/k  (j a positive integer),

and choose any real phi_n with c_n=|c_n|exp(i phi_n). For all sufficiently large integers j the exact scalar equation

  P_n(r,h_theta)M_n(r,h_theta)=1

has distinct simple roots r_j^(n) with

  r_j^(n)=t_j+phi_n/(2k)+(i/(2k))log(t_j/|c_n|)+O_n(log j/j).

Here the constants may depend on the fixed physical data, theta, n and the chosen phi_n. The roots eventually lie in every fixed sector |arg r|<=pi/2-delta with 0<delta<pi/2. They satisfy

  |P_n(r_j^(n),h_theta)|^2 --> n|B_theta|/[(n+1)|A_theta|] in (0,infinity).

For z_j=a0+r_j^(n)h_theta and w_j=conjugate(a0)+r_j^(n)/h_theta, the modulus of p(z_j,w_j) tends to 0 if d.theta>0 and to infinity if d.theta<0. Consequently, for every sufficiently large j, BOTH equalities

  p(z_j,w_j)=P_n(r_j^(n),h_theta),
  p(z_j,w_j)^(-1)=M_n(r_j^(n),h_theta)

fail. For every negative integer sheet -n, with n>0, the conjugate radii conjugate(r_j^(n)) are distinct simple product roots, and both individual equalities with P_(-n),M_(-n) fail there as well. Thus every fixed nonzero integer sheet has infinitely many exact product roots for the SAME actual q that fail the two individual source equations on that prescribed sheet.

(3) The exact interpretation of the integer in the original source interface is as follows. For a in Gamma let l_a(z) be the holomorphic logarithm of (z-a)/(z-a0) on G normalized to tend to zero at infinity, and let l_a^*(w)=conjugate(l_a(conjugate(w))). Define h_m=sum_(ell=1)^m 1/ell for m>=1, Euler's constant gamma_E, and the entire functions

  J(t)=sum_(m>=0)(-k^2 t/4)^m/(m!)^2,
  E(t)=[i/4-(log(k/2)+gamma_E)/(2pi)]J(t)
       -(1/(2pi))sum_(m>=1)(-1)^(m+1)h_m(k^2t/4)^m/(m!)^2,
  E^c(t)=E(t)-(i/2)J(t).

For t_a=(z-a)(w-conjugate(a)) and any R with exp R=(z-a0)(w-conjugate(a0)), define the complete source factors

  Q^+(z,w,R)=int_Gamma [E(t_a)-J(t_a)(R+l_a(z)+l_a^*(w))/(4pi)]q(a) ds,
  Q^-(z,w,R)=int_Gamma [E^c(t_a)-J(t_a)(R+l_a(z)+l_a^*(w))/(4pi)]conjugate(q(a)) ds.

Whenever z,w are as in (1), the integer n=(R-2Log r)/(2pi i) belongs to Z and one has EXACTLY

  Q^+(z,w,R)=P_n(r,h),   Q^-(z,w,R)=M_n(r,h).

In particular this applies conditionally in the original setting and source interface (S) of fact_id 0e9e4b0317bb0e20. For clarity, that setting starts with a hypothetical strictly nested admissible pair having identical complete complex far fields for the fixed coefficient-one plane wave. Its fixed selected surface S is the connected normalization of the reduced irreducible determinant component selected by a physical outer-wall common-zero germ. Its holomorphic coordinates z,w take values in G x G^*, and its canonical holomorphic logarithm R satisfies exp R=(z-a0)(w-conjugate(a0)), agrees with log|z-a0|^2 on that physical germ, and satisfies p=Q^+, p^(-1)=Q^- everywhere on S. These source-interface conditions are explicit hypotheses here, as they are in that predecessor; existence of the interface is not proved here. This surface, its canonical R, and any given original universal covering are retained, without reselection. At an actual point in the region of (1), its ACTUAL R fixes n, and its individual equations are exactly p=P_n and p^(-1)=M_n. Thus reference-sheet exclusion from (1) applies to such original points only when this actual n is zero.

The product roots of (2), with the prescribed value R_j=2Log r_j+2pi i n (and the corresponding negative-sheet value), fail both equations p=Q^+, p^(-1)=Q^-; they therefore cannot represent points of that canonical lift with those prescribed R-values. They are ambient tests of the scalar product weakening. They are NOT asserted to lie on the selected S or to carry its canonical R. No assertion is made that a coordinate pair cannot occur on another sheet. No new obstacle, source, incidence or equal-data physical pair is constructed. The estimates do not establish compactness of h, boundedness of n, or any original-cover endpoint moment or harmonic-arrival bound. In particular exclusion on the reference sheet does not imply global exclusion on the original cover, and this diagnostic is not a physical common-zero counterexample or a proof of fixed-plane-wave uniqueness.

## proof
We prove one diagnostic for the exact complete source. The original-surface application uses only the source interface (S) with its unchanged normalizations in predecessor fact_id 0e9e4b0317bb0e20. Neither its conditional endpoint estimates nor any other native fact is used. All asymptotic estimates below hold with k, the complete Gamma, q and a0 fixed.

1. The special-function identities and estimates used.

The power-series identity for the order-zero Bessel function of the second kind is

  Y_0(v)=(2/pi)(Log(v/2)+gamma_E)J_0(v)
          +(2/pi)sum_(m>=1)(-1)^(m+1)h_m(v^2/4)^m/(m!)^2.

Here J_0(v)=sum_(m>=0)(-1)^m(v^2/4)^m/(m!)^2, and Log v is a specified continuous logarithm on the punctured plane's logarithmic cover. This is NIST DLMF, section 10.8, equation 10.8.E2; the continuation is also consistent with DLMF 10.11, equation 10.11.E4, and H_0^(1)=J_0+iY_0, H_0^(2)=J_0-iY_0. In particular, the formula specifies the logarithmic coefficient, rather than suppressing it by a branch convention.

We also use the following uniform relative estimates: for every fixed real order nu and 0<epsilon<pi/2,

  H_nu^(1)(ku)=sqrt(2/(pi k))u^(-1/2)
       exp(i(ku-pi nu/2-pi/4))(1+O_(nu,epsilon)(|u|^(-1))),
  H_nu^(2)(ku)=sqrt(2/(pi k))u^(-1/2)
       exp(-i(ku-pi nu/2-pi/4))(1+O_(nu,epsilon)(|u|^(-1)))

as |u| tends to infinity in |arg u|<=pi/2-epsilon. The powers use the same sectorial logarithm. Each error is relative to its own displayed exponential, also where that exponential is small.

For precise provenance and applicability, the external result used to obtain this assertion is Gergő Nemes, Error bounds for the large-argument asymptotic expansions of the Hankel and Bessel functions, paper_id/arXiv 1606.07961v2, Theorem 1.5 (equation (1.26)), Appendix A (A.1)--(A.2), and Proposition B.1. The exact part of Theorem 1.5 we use says that for an integer N>=0 and real nu with |nu|<N+1/2, the remainder in

  K_nu(v)=sqrt(pi/(2v))exp(-v)
       [sum_(ell=0)^(N-1)a_ell(nu)v^(-ell)+R_N^K(v,nu)]

satisfies

  |R_N^K(v,nu)|<=|a_N(nu)||v|^(-N)
       sup_(s>=1)|Lambda_(N+max(0,1/2-|nu|))(2vs)|,
       |arg v|<3pi/2.

Here K_nu is the modified Bessel function, a_0(nu)=1, a_ell(nu)=product_(j=1)^ell[4nu^2-(2j-1)^2]/(ell!8^ell), and Lambda_p(v)=v^p exp(v)Gamma(1-p,v), with compatible continuation of the incomplete gamma function and the power. The part of Proposition B.1 used is, for real p>0,

  |Lambda_p(v)|<=1                    if |arg v|<=pi/2,
  |Lambda_p(v)|<=|csc(arg v)|          if pi/2<|arg v|<pi.

The integral Lambda_p(v)=Gamma(p)^(-1) int_0^infinity t^(p-1)exp(-t)/(1+t/v) dt, valid when |arg v|<pi, explains the sector bound: for t>=0, the denominator has modulus at least 1 in the first sector and at least |sin(arg v)| in the second. Theorem 1.5 bounds the K remainder by the supremum of precisely this terminant; it is a relative remainder inside the bracket, not an absolute error on K.

Appendix A gives the connections H_nu^(1)(ku)=(2/(pi i))exp(-pi i nu/2)K_nu(-iku) and H_nu^(2)(ku)=-(2/(pi i))exp(pi i nu/2)K_nu(iku) on sectors containing ours, with consistent powers. Both arguments +/-iku remain at least epsilon away from the negative real axis when |arg u|<=pi/2-epsilon. For nu=0, choose N=1, so a_1(0)=-1/8 and the terminant order is 3/2. The estimates just stated give the required relative O(1/|u|) errors and the phase factors. For any fixed integer order needed later, take a fixed larger integer N>|nu|; the finite sum differs from 1 by O(1/|u|), and the remainder has the stated smaller bound. Thus no large-order uniformity is being asserted or used.

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
codex
The two native facts have explicit hypotheses that match the proposed surface and disk construction. I’m checking the construction itself, especially the exposed-boundary argument, and verifying the cited Bessel formulas and uniformization theorem.

web search: 
web search: site.dlmf.nist.gov/10.5 Wronskian J Hankel 2i pi z 10.5.3 ...
web search: 
web search: 'Definition 3.3.1'
codex
The finite-order and exposed-boundary arguments hold up so far, including their treatment of hidden common-fluid components. The far-field constant and pairing identity also agree. I’m now checking the global normalization and the source-trace formulas at boundary arrivals.

web search: 
web search: https://dlmf.nist.gov/10.5.E3.tex
web search: 
web search: '10.5.3'
codex
The cited formulas and uniformization theorem match their stated uses. The arrival and trace arguments also retain the original disk and the same logarithm branch. The remaining check is that the exact Green means imply positive mass on both mixed faces without adding an endpoint-moment assumption.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

codex
The sequential check and reference audit are complete. I’m assembling the report and saving it to the exact output path.

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T164003Z_7d3fdac4c0fe/verification.json
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T164003Z_7d3fdac4c0fe/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T164003Z_7d3fdac4c0fe/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..caa982c6f2247f493c19491b55c78df5b9248caf
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T164003Z_7d3fdac4c0fe/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified all nine sections in textual order. The statement is self-contained. The distributional source representation, far-field normalization, weighted finite-order argument, accessible-tangency exclusions, exposed-envelope construction, and pairing identity justify the selected analytic zero arc without assuming equality in hidden fluid components. The determinant argument and local normalization construction establish the full component and its proper normalization. Native facts e4c1af8963ee1d40 and 45afb76ace565c1e were read and their hypotheses matched to the actual complete-wall density, physical germ, normalization, and unchanged based disk; no additional nesting hypothesis or inherited P3 defect was found. The finite angular limits, source-face support, one-sided source traces, jump signs, fixed arriving integer, harmonic-measure domination, and reflection invariance are justified. The native absence of singular Herglotz parts yields the exact logarithmic means, hence both Green identities and positive mass on each mixed face. No endpoint power moment or uniqueness conclusion is used. External references were checked by arXiv theorem search followed by primary-source inspection: the Wronskian matches [DLMF 10.5.3](https://dlmf.nist.gov/10.5.E3), the kernel series matches [DLMF 10.8.2](https://dlmf.nist.gov/10.8.E2), and the fixed-order positive-real asymptotics match [DLMF 10.17](https://dlmf.nist.gov/10.17). The bounded holomorphic coordinate meets the hyperbolicity definition used in [Huang, Definition 3.3.1 and Theorem 3.3.4](https://sites.math.rutgers.edu/~sussmann/lectures-on-complex-variables.pdf). Historical review labels supply provenance rather than unproved premises. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T164003Z_7d3fdac4c0fe/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T164003Z_7d3fdac4c0fe/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..caa982c6f2247f493c19491b55c78df5b9248caf
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T164003Z_7d3fdac4c0fe/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified all nine sections in textual order. The statement is self-contained. The distributional source representation, far-field normalization, weighted finite-order argument, accessible-tangency exclusions, exposed-envelope construction, and pairing identity justify the selected analytic zero arc without assuming equality in hidden fluid components. The determinant argument and local normalization construction establish the full component and its proper normalization. Native facts e4c1af8963ee1d40 and 45afb76ace565c1e were read and their hypotheses matched to the actual complete-wall density, physical germ, normalization, and unchanged based disk; no additional nesting hypothesis or inherited P3 defect was found. The finite angular limits, source-face support, one-sided source traces, jump signs, fixed arriving integer, harmonic-measure domination, and reflection invariance are justified. The native absence of singular Herglotz parts yields the exact logarithmic means, hence both Green identities and positive mass on each mixed face. No endpoint power moment or uniqueness conclusion is used. External references were checked by arXiv theorem search followed by primary-source inspection: the Wronskian matches [DLMF 10.5.3](https://dlmf.nist.gov/10.5.E3), the kernel series matches [DLMF 10.8.2](https://dlmf.nist.gov/10.8.E2), and the fixed-order positive-real asymptotics match [DLMF 10.17](https://dlmf.nist.gov/10.17). The bounded holomorphic coordinate meets the hyperbolicity definition used in [Huang, Definition 3.3.1 and Theorem 3.3.4](https://sites.math.rutgers.edu/~sussmann/lectures-on-complex-variables.pdf). Historical review labels supply provenance rather than unproved premises. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T164003Z_7d3fdac4c0fe/verification.json' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified all nine sections in textual order. The statement is self-contained. The distributional source representation, far-field normalization, weighted finite-order argument, accessible-tangency exclusions, exposed-envelope construction, and pairing identity justify the selected analytic zero arc without assuming equality in hidden fluid components. The determinant argument and local normalization construction establish the full component and its proper normalization. Native facts e4c1af8963ee1d40 and 45afb76ace565c1e were read and their hypotheses matched to the actual complete-wall density, physical germ, normalization, and unchanged based disk; no additional nesting hypothesis or inherited P3 defect was found. The finite angular limits, source-face support, one-sided source traces, jump signs, fixed arriving integer, harmonic-measure domination, and reflection invariance are justified. The native absence of singular Herglotz parts yields the exact logarithmic means, hence both Green identities and positive mass on each mixed face. No endpoint power moment or uniqueness conclusion is used. External references were checked by arXiv theorem search followed by primary-source inspection: the Wronskian matches [DLMF 10.5.3](https://dlmf.nist.gov/10.5.E3), the kernel series matches [DLMF 10.8.2](https://dlmf.nist.gov/10.8.E2), and the fixed-order positive-real asymptotics match [DLMF 10.17](https://dlmf.nist.gov/10.17). The bounded holomorphic coordinate meets the hyperbolicity definition used in [Huang, Definition 3.3.1 and Theorem 3.3.4](https://sites.math.rutgers.edu/~sussmann/lectures-on-complex-variables.pdf). Historical review labels supply provenance rather than unproved premises. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T164003Z_7d3fdac4c0fe/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T164003Z_7d3fdac4c0fe/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..caa982c6f2247f493c19491b55c78df5b9248caf
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T164003Z_7d3fdac4c0fe/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified all nine sections in textual order. The statement is self-contained. The distributional source representation, far-field normalization, weighted finite-order argument, accessible-tangency exclusions, exposed-envelope construction, and pairing identity justify the selected analytic zero arc without assuming equality in hidden fluid components. The determinant argument and local normalization construction establish the full component and its proper normalization. Native facts e4c1af8963ee1d40 and 45afb76ace565c1e were read and their hypotheses matched to the actual complete-wall density, physical germ, normalization, and unchanged based disk; no additional nesting hypothesis or inherited P3 defect was found. The finite angular limits, source-face support, one-sided source traces, jump signs, fixed arriving integer, harmonic-measure domination, and reflection invariance are justified. The native absence of singular Herglotz parts yields the exact logarithmic means, hence both Green identities and positive mass on each mixed face. No endpoint power moment or uniqueness conclusion is used. External references were checked by arXiv theorem search followed by primary-source inspection: the Wronskian matches [DLMF 10.5.3](https://dlmf.nist.gov/10.5.E3), the kernel series matches [DLMF 10.8.2](https://dlmf.nist.gov/10.8.E2), and the fixed-order positive-real asymptotics match [DLMF 10.17](https://dlmf.nist.gov/10.17). The bounded holomorphic coordinate meets the hyperbolicity definition used in [Huang, Definition 3.3.1 and Theorem 3.3.4](https://sites.math.rutgers.edu/~sussmann/lectures-on-complex-variables.pdf). Historical review labels supply provenance rather than unproved premises. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified all nine sections in textual order. The statement is self-contained. The distributional source representation, far-field normalization, weighted finite-order argument, accessible-tangency exclusions, exposed-envelope construction, and pairing identity justify the selected analytic zero arc without assuming equality in hidden fluid components. The determinant argument and local normalization construction establish the full component and its proper normalization. Native facts e4c1af8963ee1d40 and 45afb76ace565c1e were read and their hypotheses matched to the actual complete-wall density, physical germ, normalization, and unchanged based disk; no additional nesting hypothesis or inherited P3 defect was found. The finite angular limits, source-face support, one-sided source traces, jump signs, fixed arriving integer, harmonic-measure domination, and reflection invariance are justified. The native absence of singular Herglotz parts yields the exact logarithmic means, hence both Green identities and positive mass on each mixed face. No endpoint power moment or uniqueness conclusion is used. External references were checked by arXiv theorem search followed by primary-source inspection: the Wronskian matches [DLMF 10.5.3](https://dlmf.nist.gov/10.5.E3), the kernel series matches [DLMF 10.8.2](https://dlmf.nist.gov/10.8.E2), and the fixed-order positive-real asymptotics match [DLMF 10.17](https://dlmf.nist.gov/10.17). The bounded holomorphic coordinate meets the hyperbolicity definition used in [Huang, Definition 3.3.1 and Theorem 3.3.4](https://sites.math.rutgers.edu/~sussmann/lectures-on-complex-variables.pdf). Historical review labels supply provenance rather than unproved premises. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T164003Z_7d3fdac4c0fe/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T164003Z_7d3fdac4c0fe/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..caa982c6f2247f493c19491b55c78df5b9248caf
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T164003Z_7d3fdac4c0fe/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified all nine sections in textual order. The statement is self-contained. The distributional source representation, far-field normalization, weighted finite-order argument, accessible-tangency exclusions, exposed-envelope construction, and pairing identity justify the selected analytic zero arc without assuming equality in hidden fluid components. The determinant argument and local normalization construction establish the full component and its proper normalization. Native facts e4c1af8963ee1d40 and 45afb76ace565c1e were read and their hypotheses matched to the actual complete-wall density, physical germ, normalization, and unchanged based disk; no additional nesting hypothesis or inherited P3 defect was found. The finite angular limits, source-face support, one-sided source traces, jump signs, fixed arriving integer, harmonic-measure domination, and reflection invariance are justified. The native absence of singular Herglotz parts yields the exact logarithmic means, hence both Green identities and positive mass on each mixed face. No endpoint power moment or uniqueness conclusion is used. External references were checked by arXiv theorem search followed by primary-source inspection: the Wronskian matches [DLMF 10.5.3](https://dlmf.nist.gov/10.5.E3), the kernel series matches [DLMF 10.8.2](https://dlmf.nist.gov/10.8.E2), and the fixed-order positive-real asymptotics match [DLMF 10.17](https://dlmf.nist.gov/10.17). The bounded holomorphic coordinate meets the hyperbolicity definition used in [Huang, Definition 3.3.1 and Theorem 3.3.4](https://sites.math.rutgers.edu/~sussmann/lectures-on-complex-variables.pdf). Historical review labels supply provenance rather than unproved premises. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
118,755
{
  "verification_report": {
    "summary": "Verified all nine sections in textual order. The statement is self-contained. The distributional source representation, far-field normalization, weighted finite-order argument, accessible-tangency exclusions, exposed-envelope construction, and pairing identity justify the selected analytic zero arc without assuming equality in hidden fluid components. The determinant argument and local normalization construction establish the full component and its proper normalization. Native facts e4c1af8963ee1d40 and 45afb76ace565c1e were read and their hypotheses matched to the actual complete-wall density, physical germ, normalization, and unchanged based disk; no additional nesting hypothesis or inherited P3 defect was found. The finite angular limits, source-face support, one-sided source traces, jump signs, fixed arriving integer, harmonic-measure domination, and reflection invariance are justified. The native absence of singular Herglotz parts yields the exact logarithmic means, hence both Green identities and positive mass on each mixed face. No endpoint power moment or uniqueness conclusion is used. External references were checked by arXiv theorem search followed by primary-source inspection: the Wronskian matches [DLMF 10.5.3](https://dlmf.nist.gov/10.5.E3), the kernel series matches [DLMF 10.8.2](https://dlmf.nist.gov/10.8.E2), and the fixed-order positive-real asymptotics match [DLMF 10.17](https://dlmf.nist.gov/10.17). The bounded holomorphic coordinate meets the hyperbolicity definition used in [Huang, Definition 3.3.1 and Theorem 3.3.4](https://sites.math.rutgers.edu/~sussmann/lectures-on-complex-variables.pdf). Historical review labels supply provenance rather than unproved premises. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
