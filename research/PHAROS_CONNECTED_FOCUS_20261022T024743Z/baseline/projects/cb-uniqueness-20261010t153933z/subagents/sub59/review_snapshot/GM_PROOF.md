# Complete author proof of the fixed-tube strict-inner consumer

AUTHOR_UNVERIFIED. All steps below belong to the one theorem in
STATEMENT.md; none is represented as a separately accepted lemma.
The proof consumes the exact historical C139 P1/P2 and C043 phase031(B)
identified there. No new fact graph verdict is claimed.

## 1. Fix the center radius and the domains before any shape

Use C043 phase031(B) with the fixed containing-ball radius $R=a$, and
choose $\rho$ by (4) of the statement. This fixes the center branch
before $f$ and $B$; it does not assume either one's capacity is small.
The cutoff in (4) will be used only after deriving a containment for $B$.

Fix $L,\sigma,\tau_+$ as in the statement. Write $z=c+u+iv$, with
$u,v\in\mathbb R^3$. If $z\in T_{\tau_+}$, comparison with a point of
$K_{\rho,L}$ gives $ |u|>\rho-\tau_+$ and $ |v|<\tau_+$. Consequently
\[
 \operatorname{Re}((z-c)\cdot(z-c))
       =|u|^2-|v|^2>\rho^2-2\rho\tau_+>0.
 \tag{9}
\]
The principal square root is therefore a single-valued holomorphic
function (r(z)), never zero, positive on the real annulus, and obeying
$r(\bar z)=\overline{r(z)}$. The same conjugation relation holds for
$\omega(z)=(z-c)/r(z)$. P1 gives the asserted $H_0$ on this tube.
Its Helmholtz equation on the real annulus extends holomorphically;
the tube is connected, being the union of intersecting balls along the
connected real annulus. No continuation through $c$ is used.

We next specify a bounded polar product inside the supplied larger tube.
For $b>0$, let
\[
 \mathcal R_b=\{r\in\mathbb C:
                    \operatorname{dist}(r,[\rho,L])<b\}.
\]
It is a convex open stadium. Choose fixed $s,t>0$ so small that
\[
 4s<\rho/4,\quad 4t<\sigma,\quad
 4s\sqrt{1+32t^2}+L(4t+8t^2)<\tau_+/2.
 \tag{10}
\]
Such choices exist. Define
\[
 \Phi(r,\omega)=c+r\omega,\qquad
 \Omega_j=\Phi(\mathcal R_{js}\times Q_{jt}),\quad j=2,3,4.
 \tag{11}
\]
For $\omega=u+iv\in Q_{4t}$, the bilinear equation gives
$u\cdot v=0$, $|u|^2=1+|v|^2$, and
$|\omega|^2=1+2|v|^2$. Put $e=u/|u|\in\mathbb S^2$. Then
\[
 |\omega|\leq\sqrt{1+32t^2},\qquad
 |\omega-e|\leq4t+8t^2.
\]
For $r\in\mathcal R_{4s}$, choose $r_0\in[\rho,L]$ with
$|r-r_0|<4s$. The last inequality in (10) bounds
$|r\omega-r_0e|<\tau_+/2$. The corresponding non-strict estimates
hold on the closures. Thus
\[
 \overline{\Omega_4}\Subset T_{\tau_+}.
 \tag{12}
\]
These closures are compact: $r$ is bounded and the displayed formula
for $|\omega|^2$ bounds every $Q_{jt}$.

The map $\Phi$ is biholomorphic on each displayed product. Indeed
$\operatorname{Re}r>3\rho/4$, $|\operatorname{Im}r|<\rho/4$, so
the principal square root of $r^2$ is $r$. Its inverse is precisely
$z\mapsto(r(z),\omega(z))$. The differential is invertible: dotting
$\delta r\,\omega+r\,\delta\omega=0$ with $\omega$, using
$\omega\cdot\delta\omega=0$, first gives $\delta r=0$ and then
$\delta\omega=0$. In particular $\Omega_j$ are open neighborhoods
of the entire real compact annulus, with
$\overline{\Omega_2}\Subset\Omega_3$ and
$\overline{\Omega_3}\Subset\Omega_4$.

All these domains are invariant under conjugation. Each $Q_b$ is
connected: the path
\[
 \lambda\longmapsto
 \sqrt{1+\lambda^2|v|^2}\,e+i\lambda v,\quad 0\leq\lambda\leq1,
\]
joins $u+iv$ to $e\in\mathbb S^2$ inside $Q_b$, and the real sphere
is connected. No full unbounded complex quadric domain is asserted for
the perturbed field: (11) is a fixed **bounded** product inside (12).

## 2. The exact sphere quotient has no common hypersurface

By P1 and the complete zero trace at $t=A$, both $W_A(A,\mu)$ and
$W_A^\sharp(A,\mu)$ vanish for all complex $\mu$. One may first
use the full series on the real interval and then the one-variable
identity theorem. Therefore
\[
 R_A(t,\mu)=\frac{W_A(t,\mu)}{t-A},\qquad
 R_A^\sharp(t,\mu)=\frac{W_A^\sharp(t,\mu)}{t-A}
 \tag{13}
\]
extend holomorphically across $t=A$ on $\mathbb C^*\times\mathbb C$.

We must check the multiplicity along this divisor. The full radial
Wronskian supplied with P1 is
$j_\ell y_\ell'-j_\ell'y_\ell=A^{-2}$; it also gives
$h_\ell(A)\ne0$. Direct differentiation, for every degree, gives
\[
 \left.\frac d{dt}
 \left(j_\ell(t)-\frac{j_\ell(A)}{h_\ell(A)}h_\ell(t)\right)
 \right|_{t=A}=-\frac{i}{A^2h_\ell(A)}.
 \tag{14}
\]
Full derivative convergence from P1 permits integration of the complete
Legendre expansion over $\mu\in[-1,1]$. Orthogonality gives
\[
 \frac12\int_{-1}^1 R_A(A,\mu)\,d\mu
   =\frac12\int_{-1}^1\partial_tW_A(A,\mu)\,d\mu
   =-\frac{i}{A^2h_0(A)}\ne0.
 \tag{15}
\]
Thus $R_A(A,\cdot)$ is not identically zero. The same assertion follows
for its sharp. This is generic multiplicity one along the wall divisor,
not a pointwise nonzero-gradient statement.

For every $b>0$ and $\eta\in\mathbb C$, the common-zero germ of the
two functions in (13) at $(b,\eta)$ is empty or zero dimensional.
Here is the full use of P2. A nonisolated common zero in two complex
variables supplies a nonconstant holomorphic common-zero curve germ,
allowing a finite power reparametrization. The local construction is
the one explicitly recorded in the reviewed C139 PROOF §2.2: prepare a
nonzero defining function as a finite monic polynomial in one variable,
separate its finitely many local branches after a power substitution,
and restrict the other defining function to each disk. On each disk
that restriction either vanishes identically or has an isolated zero.
Finitely many isolated restrictions cannot account for a nonisolated
common zero. A defining function here is not identically zero, by (15)
and holomorphic identity. This argument retains singular and multiple
branches.

Such a curve is also a common-zero curve of $W_A,W_A^\sharp$.
If $b\ne A$, P2 excludes it. If $b=A$ and its $t$-coordinate is
nonconstant, the open mapping theorem applied to that holomorphic
coordinate shows that its image contains a positive real
$b'\ne A$ close to $A$. At a preimage of $b'$, the same curve,
restricted and recentered, is a nonconstant common-zero germ prohibited
by P2. A nonconstant analytic map cannot be constant on a neighborhood
of this new point. If instead $t\equiv A$, its angular coordinate
is nonconstant. Then $R_A(A,\mu)$ vanishes on an open angular set,
contradicting (15) by identity. This proves the assertion at every
positive $b$, including $b=A$.

Let $g_0(z)=r(z)-a$. The quotients
\[
 P_0=H_0/g_0=e^{ikd\cdot c}k R_A(kr,\omega\cdot d),
 \qquad
 Q_0=H_0^\sharp/g_0=e^{-ikd\cdot c}k R_A^\sharp(kr,\omega\cdot d)
 \tag{16}
\]
are holomorphic on $\Omega_4$, with removable values at the known wall.
At a real point $x\in K_{\rho,L}$, put
$(b,\eta)=(k|x-c|,(x-c)\cdot d/|x-c|)$.
If the meridional pair is nonzero there, its pullback has empty zero germ.
Otherwise its zero is isolated in a complex two-variable neighborhood
by the preceding paragraph. Shrink a spatial neighborhood so its
coordinate image remains there. The common-zero set in that spatial
neighborhood is then contained in the single fiber $(kr,\omega\cdot d)
=(b,\eta)$.

To check the dimension of that fiber, translate by $c$ and make a real
orthogonal change taking $d$ to the third coordinate vector. With
the new spatial coordinates denoted $z_1,z_2,z_3$, it is given by
\[
 z_3=b\eta/k,\qquad
 z_1^2+z_2^2=(b/k)^2(1-\eta^2).
 \tag{17}
\]
This is a plane conic of complex dimension one, not a surface: its
second polynomial is nonconstant in its two remaining coordinates.
When $\eta=1$ or $-1$, it is the union of the lines
$z_1+i z_2=0$ and $z_1-i z_2=0$ in that plane. Both branches at the
axis are retained. Since $b\ne0$, no exceptional center fiber occurs.
It follows that
\[
 \dim_{\mathbb C}(\{P_0=Q_0=0\},x)\leq1
              \quad(x\in K_{\rho,L}).
 \tag{18}
\]
This is a three-variable absence of common hypersurfaces. It does not
assert absence of common complex curves.

## 3. Fixed side-boundary margins preserve (18)

We give the needed stability argument, rather than invoking a
parameter-family theorem with unverified parameter hypotheses.
Its primary source is Demailly, *Complex Analytic and Differential
Geometry*, version 2012-06-21, Chapter II, the proof of Proposition 8.2
and Lemma 8.1(a), pp.116–117, using Theorem 5.9 on p.104.
In that source an analytic set is locally a common holomorphic zero set,
a finite holomorphic map means a proper map with finite fibers, and
dimension is complex analytic dimension, including at singular points.
The source results used are: a compact analytic subset of a complex
space whose holomorphic functions separate points is finite; and a
finite holomorphic map $X\to Y$ has $\dim X\leq\dim Y$.
The proof of Proposition 8.2 constructs the side boundary below by
linear slicing. We apply that proof to a perturbed pair of functions,
not merely its statement about the fibers of one fixed map.

At a point $x\in K_{\rho,L}$ where the pair $P_0,Q_0$ is nonzero,
choose a sufficiently small ball with compact closure in $\Omega_2$
on which its joint modulus has positive minimum. A perturbation smaller
than half that minimum has no common zero there.

At a common zero $x$, use (18). There are finitely many irreducible
germ components. Choose a complex linear form $w$, centered at $x$,
which is not identically zero on any one-dimensional component.
The slicing argument in Demailly II-8.2 then gives an isolated
intersection with $w=0$; if the germ is zero dimensional this holds
for any suitable coordinate. Complete $w$ to coordinates
$(w,\zeta)\in\mathbb C\times\mathbb C^2$. Choose a fiber ball
$B_\beta\subset\mathbb C^2$ so small that the baseline zero set on
$\{0\}\times\overline{B_\beta}$ consists only of the central point,
and that a neighborhood of this closed fiber is in $\Omega_2$.
Continuity on its compact boundary permits a disk $\Delta_\alpha$
with
\[
 \overline{\Delta_\alpha}\times\overline{B_\beta}\Subset\Omega_2,
 \qquad
 m_x:=\min_{\overline{\Delta_\alpha}\times\partial B_\beta}
                  (|P_0|^2+|Q_0|^2)^{1/2}>0.
 \tag{19}
\]
The coordinate transformations in (19) are understood; all are fixed
baseline choices. The slice may be singular and $d(P_0,Q_0)$ may have
any rank.

Suppose $P,Q$ are holomorphic on $\Omega_2$ and
$\sup_{\Omega_2}(|P-P_0|+|Q-Q_0|)<m_x/2$.
Their joint zero set $Z$ misses the fixed side boundary in (19).
The projection
\[
 Z\cap(\Delta_\alpha\times B_\beta)\longrightarrow\Delta_\alpha
 \tag{20}
\]
is proper. For a compact subset $C\Subset\Delta_\alpha$, its inverse
image is closed in $C\times\overline{B_\beta}$, compact there, and
disjoint from the fiber boundary, which proves properness in the open
product. Each fiber is a compact analytic subset of $B_\beta$.
Coordinate functions separate its points, so Demailly II-5.9 makes
the fiber finite. Lemma II-8.1(a) gives complex dimension at most one
for the whole zero set in this product. Equivalently, at a regular
point of any component of dimension at least two, maximal rank of
the projection is at most one, and the constant-rank theorem would
give a positive-dimensional fiber, contradicting finiteness. This
explains why critical and multiple zeros do not invalidate the step.

Choose smaller open chart neighborhoods of the respective center
points with closures in the products or balls just used. Finitely many
cover the compact $K_{\rho,L}$. Their union is an open set $V$ with
$K_{\rho,L}\subset V\Subset\Omega_2$. Taking the minimum of the
finitely many positive boundary tolerances produces a fixed
$\eta_*>0$ such that
\[
 \sup_{\Omega_2}(|P-P_0|+|Q-Q_0|)<\eta_*
 \quad\Longrightarrow\quad
 \dim_{\mathbb C}(\{P=Q=0\},z)\leq1\quad(z\in V).
 \tag{21}
\]
There is a fixed $\tau_->0$, smaller than $\tau_+$, with
$\overline{T_{\tau_-}}\subset V$, by compactness and positive
distance of $K_{\rho,L}$ from the closed complement of $V$.
This preserves the entire real annulus, not a shape-dependent collar.

## 4. Exact known-wall division and the uniform quotient estimate

Write $\epsilon=\|f\|_\sigma$ and
$\delta=\|H_f-H_0\|_{L^\infty(T_{\tau_+})}$, and initially require
\[
 \epsilon<\min\{s/2,a/4,(L-a)/4\}.
 \tag{22}
\]
Since $f$ is real analytic on the real sphere and $a+f>3a/4$,
its positive radial graph is embedded and smooth: its derivative on
a tangent vector $v$ is $(a+f)v+(df(v))\omega$, whose tangential
component vanishes only for $v=0$. The resulting body is open and
star shaped, with connected material and boundary. Its exterior is
connected by radial paths to a sufficiently large sphere. Its maximum
radius is at most $a+\epsilon<L$. Thus it is legal CB.

Reality of $f$ extends to $f(\bar\omega)=\overline{f(\omega)}$
on $Q_\sigma$. To justify this identity, the difference of these two
holomorphic functions vanishes on the real sphere. Around any real
point, a real orthogonal chart is
$(y_1,y_2)\mapsto(y_1,y_2,\sqrt{1-y_1^2-y_2^2})$, with its specified
local square-root branch. A holomorphic function vanishing for real
$(y_1,y_2)$ in a rectangle vanishes in a complex polydisk, by applying
the one-variable identity theorem successively. It vanishes throughout
the connected $Q_\sigma$. This also proves every maximally real
identity step used below, without an additional uniqueness assumption.

On the fixed polar product for $\Omega_4$, put
\[
 h_f(r,\omega)=H_f(c+r\omega),\qquad
 h_0(r,\omega)=H_0(c+r\omega).
\]
The function $\omega\mapsto h_f(a+f(\omega),\omega)$ is holomorphic
on $Q_{4t}$: by (22) its radial argument lies in
$\mathcal R_s$, and (12) supplies the required domain for $H_f$.
For real $\omega$, approach the actual known wall from
$r>a+f(\omega)$. The assumed agreement (7), the actual zero
Dirichlet trace, and continuity of $H_f$ give
\[
 h_f(a+f(\omega),\omega)=0\quad(\omega\in\mathbb S^2).
\]
The chart identity just proved and connectedness of $Q_{4t}$ give
this equality on the whole $Q_{4t}$. The identical argument gives
it for $H_f^\sharp$, since on real points this is the conjugate
of the same actual zero field, not an independent illumination.

Define on $\Omega_4$
\[
 g_f(z)=r(z)-a-f(\omega(z)).
 \tag{23}
\]
It is real under sharp, and in the product coordinates its radial
derivative is one. Thus its zero set is a smooth complex wall. On
$\mathcal R_{2s}\times Q_{2t}$, the following **exact** division
formula holds:
\[
 \begin{split}
 P_f(\Phi(r,\omega))
 &=\int_0^1\partial_r h_f\bigl(a+f(\omega)
              +u(r-a-f(\omega)),\omega\bigr)\,du,\\
 H_f&=g_fP_f.
 \end{split}
 \tag{24}
\]
Convexity of the radial stadium keeps every integration segment in
$\mathcal R_{2s}$. Differentiating under this finite integral on
compact subdomains shows it defines a holomorphic quotient, including
where $g_f=0$. The same formula defines a holomorphic $Q_f$ with
$H_f^\sharp=g_fQ_f$; its sphere version is (16).
This is the elementary Hadamard division method, also recorded in
Denkowski, *A c-holomorphic effective Nullstellensatz with parameter*,
arXiv:1406.5310v1, Lemma 2.1, p.5. We have written the proof and bounds
for the present fixed domains, and do not apply that paper's
parameter-space theorem. In local angular charts (24) is exactly
division by the moving graph $r-a-f(y)$. Transition functions of
other wall defining factors are holomorphic units; neither these nor
zeros of the physical normal derivative affect the common-zero claim.

Here is a quantitative estimate before any unknown $B$ is chosen.
The supremum of $|h_f-h_0|$ on the product for $\Omega_4$ is at
most $\delta$, by (12). At every radial point of
$\mathcal R_{2s}$, a disk of radius $s$ remains inside
$\mathcal R_{3s}$. Cauchy's derivative estimate therefore gives
\[
 |\partial_r(h_f-h_0)|\leq\delta/s
                  \quad\hbox{on }\mathcal R_{2s}\times Q_{2t}.
\]
Let
\[
 M_2=\sup_{\overline{\mathcal R_{3s}}\times\overline{Q_{2t}}}
                       |\partial_r^2h_0|<\infty.
\]
Finiteness follows from compact containment in the holomorphic product
for $\Omega_4$. Subtract (24) from its sphere version. The first
derivative error is at most $\delta/s$. The two baseline integration
points differ by $(1-u)f(\omega)$; their connecting segment lies in
the same convex stadium. Integrating the second derivative estimate
over $u\in[0,1]$ gives
\[
 \sup_{\Omega_2}|P_f-P_0|
       \leq\delta/s+(M_2/2)\epsilon.
 \tag{25}
\]
All domains are conjugation symmetric, so the identical bound holds
for $Q_f-Q_0$. No lower bound for $|g_f|$ or for a physical normal
derivative was used, even on the known wall.

For example, now choose the fixed thresholds
\[
 \epsilon_*=
 \min\left\{s/2,a/4,(L-a)/4,
                     \frac{\eta_*}{4(M_2+1)}\right\},
 \qquad \delta_*=\eta_*s/8.
 \tag{26}
\]
If the strict bounds in the statement hold, the sum of the two bounds
in (25) is less than $\eta_*$. Apply (21) to obtain
\[
 \dim_{\mathbb C}(\{P_f=Q_f=0\},z)\leq1
                      \quad(z\in T_{\tau_-}).
 \tag{27}
\]
This proves the entire fixed-domain stability and division portion.

## 5. Actual field equality and the accessible farthest wall patch

Suppose, toward contradiction, that a legal $B$ satisfies (8).
Set $R_B=\max_{x\in\overline B}|x-c|$, which exists by compactness
and is positive because $B$ is nonempty and open. Since
$\overline B\Subset D_f$, we have $R_B<a+\epsilon<L$.
Strict containment gives $G_{D_f}\subset G_B$, so their unbounded
common exterior is exactly the connected $G_{D_f}$.

Equal complete FF4 data give equality of the actual fields on
$G_{D_f}$. More explicitly, outside a common enclosing ball the
outgoing difference has zero far field. In the complete spherical
harmonic expansion each outgoing radial coefficient is a nonzero
fixed multiple of its far-field coefficient, hence all vanish.
The difference is zero there, and interior real analyticity of
Helmholtz solutions continues this equality through connected
$G_{D_f}$. This is the Rellich/unique-continuation mechanism recorded
in the exact C043 foundation F and C139 PROOF §3; no equality in an
unexamined bounded common-fluid component is being asserted.

The supplied $H_f$ also glues to actual $U_{D_f}$ on
\[
 \mathcal E=G_{D_f}\cup(T_{\tau_+}\cap\mathbb R^3):
\]
on the intersection the two functions agree by (7). Thus this union
carries one real-analytic homogeneous Helmholtz continuation, equal
to the actual outgoing total field outside the tube. This gluing
does not declare the physical zero extension across material to be
homogeneous. We use the glued continuation only on actual $B$-fluid
patches reached next.

Assume first $R_B>\rho$. Choose $x_*\in\overline B$ attaining
the maximum. It lies on the complete boundary: if it were in the open
material, a sufficiently short outward radial displacement would still
belong to $B$ and increase the radius. The connected spherical shell
\[
 S_B=\{x:R_B<|x-c|<L\}
 \tag{28}
\]
is contained in $G_B\cap T_{\tau_+}\cap\mathbb R^3$. Both $U_B$
and $H_f$ solve Helmholtz there. The subannulus
$\max\{R_B,a+\epsilon\}<|x-c|<L$ is nonempty and belongs to
$G_{D_f}$, where their equality is already established. Unique
continuation in (28) yields $U_B=H_f$ throughout (28).

Choose a sufficiently small original smooth boundary coordinate box
$C$ about $x_*$ whose closure lies in
\[
 D_f\cap\{\rho<|x-c|<L\}\cap V\cap\mathbb R^3.
\]
In this box the actual one-sided boundary is a smooth graph separating
material from its connected fluid side $C_+$. We can shrink such
a graph box while preserving these properties. The short ray
$x_*+u(x_*-c)/R_B$, $u>0$, lies outside the closed ball of radius
$R_B$ and hence outside $\overline B$. Its initial segment lies
in $C_+\cap S_B$, which contains an open subset of the fluid box.
Unique continuation on the connected $C_+$ gives
\[
 H_f=U_B\quad\hbox{on }C_+.
 \tag{29}
\]
The full one-sided smooth trace of $U_B$ is zero. Taking its value
and first derivative limits in (29) gives, on the relatively open
wall patch $M=\partial B\cap C$,
\[
 H_f=0,\qquad \nabla H_f=q_B\nu_B,\qquad
             q_B=\partial_{\nu_B}U_B.
 \tag{30}
\]
Here $\nu_B$ points out of the material. The tangential derivatives
vanish because the actual Dirichlet trace is identically zero.
All regularity in this paragraph concerns the single original smooth
obstacle $B$; no uniform chart, reach, or norm is inferred. In
particular no connectivity of $G_B\setminus\overline{B_\rho(c)}$
has been assumed.

## 6. A genuine Cauchy point supplies a common complex hypersurface

The actual $q_B$ cannot vanish identically on $M$. If it did,
extend $U_B$ by zero to the material side in a smaller box. The zero
Dirichlet trace makes this an $H^1$ function. Green's formula
against a compactly supported smooth test shows that its distributional
$(\Delta+k^2)$ is zero: both possible interface terms are the zero
Dirichlet and zero normal traces. If the extension is denoted $w$,
then $e^{kv}w(x)$, with one extra real variable $v$, is distributionally
harmonic. The local Weyl lemma and harmonic analyticity make $w$
real analytic. Since $w$ is zero on a nonempty open material side,
it vanishes in a whole smaller neighborhood. Continuation in connected
$G_B$ would force $U_B\equiv0$. This contradicts
$U_B=e^{ikd\cdot x}+O(|x|^{-1})$ at infinity. This is the complete
local Cauchy argument, as in reviewed C139 PROOF §4, with the actual
one-sided field retained.

Thus choose $y\in M$ with $q_B(y)\ne0$. A fixed unit complex
number $\alpha$ can be chosen so that
$\operatorname{Re}(\alpha q_B(y))\ne0$. Define the real-analytic
function $h(x)=\operatorname{Re}(\alpha H_f(x))$. By (30),
\[
 \nabla h(y)=\operatorname{Re}(\alpha q_B(y))\nu_B(y)\ne0.
\]
The real analytic implicit function theorem represents $\{h=0\}$
near $y$ as an analytic graph over its tangent plane. The actual
smooth wall lies in this graph and has the same tangent plane there.
Projection of the smooth wall onto that plane is a local diffeomorphism,
so the wall is also a graph on an open real set. Uniqueness in the
implicit-function representation makes these two graphs coincide
after shrinking. We have obtained a genuine real-analytic patch of
the original $B$-wall, rather than assuming its analyticity.

Its complexification can be exhibited directly. The holomorphic
function
\[
 A_h(z)=\frac{\alpha H_f(z)+\overline\alpha H_f^\sharp(z)}2
\]
has nonzero differential at $y$, and is real under sharp. A real
orthogonal coordinate change followed by the holomorphic implicit
function theorem gives a smooth complex hypersurface
$\mathcal H=\{A_h=0\}$ near $y$, written as a holomorphic graph
of one coordinate over the other two. Its defining graph is real on
the real two-dimensional open base, by uniqueness and conjugation.
That real graph is exactly the actual wall patch just obtained.
Both $H_f$ and $H_f^\sharp$ vanish on that real patch by (30).
Restricting them to the graph and applying the successive
one-variable identity theorem in the two base coordinates makes
both vanish identically on $\mathcal H$ near $y$.

Finally the known-wall factor is nonzero at $y$. Indeed $y\in D_f$,
$r(y)>\rho>0$, and the defining radial inequality says exactly
\[
 g_f(y)=|y-c|-a-f((y-c)/|y-c|)<0.
\]
It stays nonzero in a complex neighborhood of $y$. Dividing the
last two vanishing identities there by $g_f$ puts the complex
hypersurface $\mathcal H$ inside $\{P_f=Q_f=0\}$.
But $y\in K_{\rho,L}\subset T_{\tau_-}$, so (27) forbids a
two-dimensional complex zero germ at $y$. This contradiction
excludes the entire branch $R_B>\rho$.

The selected regular point and all boxes in §§5–6 can become arbitrarily
small as $B$ varies. They are used only to exhibit one prohibited
germ at a point of the already fixed tube. None contributes to
$\rho,s,t,\tau_-,\eta_*,\epsilon_*,\delta_*$.

## 7. The actual small-center branch

Only $R_B\leq\rho$ remains. This implies
$\overline B\subset\overline{B_\rho(c)}\subset B_a(c)$.
The scaled real cutoff
$\chi_\rho(x)=\chi((x-c)/\rho)$ equals one on a neighborhood of
$\overline{B_\rho(c)}$, and a change of variables gives
\[
 \int_{\mathbb R^3}|\nabla\chi_\rho|^2
       =\rho J_\chi<\epsilon_{043}(k,a).
\]
By the definition (3), or by capacity monotonicity followed by this
test,
\[
 \operatorname{cap}_N(\overline B)<\epsilon_{043}(k,a).
 \tag{31}
\]
Apply the exact historical C043 phase031(B) with **reference $B$**,
fixed containing radius $a$, center $c$, original $k,d,p$, and
arbitrary competitor $D_f$. Both are legal CB and hence in the
historical admissible class. Equality in (8) is precisely its
complete complex same-plane far-field premise; FF4 is a common
nonzero normalization and leaves equality unchanged. C043 gives
$B=D_f$, contradicting strict compact containment. No estimate
for the unknown inner response, and no new small-body theorem, is
inserted here.

Both possibilities for $R_B$ have been excluded. This completes
the stated conditional strict-inner consumer. All constants were
chosen in §§1–4 before $f,H_f,B$. The source of the continuation
and norm in (7) remains the separate FC problem; its existence has
not been proved, inspected, or inferred in this argument.
