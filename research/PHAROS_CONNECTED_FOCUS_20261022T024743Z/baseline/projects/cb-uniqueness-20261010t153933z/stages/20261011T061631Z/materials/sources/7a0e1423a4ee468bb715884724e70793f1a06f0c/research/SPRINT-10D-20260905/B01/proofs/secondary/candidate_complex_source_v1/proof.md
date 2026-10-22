# Scope

This is a complete auxiliary theorem, not alternative A or B. It addresses one aligned complex-source monopole and a proposed continuation argument. The construction in the last theorem preserves the prescribed coefficient-one plane wave, smooth obstacles with connected exteriors, the exterior Helmholtz equation, and identical outgoing far fields. It deliberately fails the sound-soft boundary condition, and the preceding obstruction proves that this particular monopole cannot be repaired by choosing a compact zero boundary on another branch.

The public background is A. M. Tagirdzhanov, A. S. Blagovestchenskii and A. P. Kiselev, *“Complex Source”: Singularities in Real Space*, PIERS Proceedings, Moscow, 2009, pp. 1527–1529; `paper_id=TagirdzhanovBlagovestchenskiiKiselev2009_ComplexSource`, `theorem_id=equations (1)–(5), Sections 1–3`, `arXiv_id=not applicable`. The primary PDF is <https://www.piers.org/pierspublications/PIERS2009MoscowProceedings04.pdf>, downloaded and read locally. Its complex distance is the square root of a complexified Euclidean quadratic form, not the modulus of a complex vector. Its cut has real distributional sources and is not a source-free sound-soft interface. We use its formula as motivation; all assertions needed here are proved below, without using its distributional-source calculations as a theorem.

# definition def:complex_distance

## statement

Fix the originally prescribed $k>0$ and $d\in S^2$. For a real number $a>0$ write
\[
z=x\cdot d,\quad r=|x|,\quad \rho=|x-zd|,\quad
Q(x)=\rho^2+(z-ia)^2=r^2-a^2-2iaz.
\]
On an open set avoiding the ring $Q=0$, a branch $R$ means a single-valued real-analytic function satisfying $R^2=Q$. Necessarily $R\ne0$. For $C\in\mathbb C$ put
\[
w_R(x)=C\frac{e^{ikR(x)}}{R(x)},\qquad U_R(x)=e^{ikz}+w_R(x).
\]

# lemma lem:complex_distance_helmholtz

## statement

For every such branch, $(\Delta+k^2)w_R=0$ on its domain. If the branch agrees at infinity with the square root having positive real part, then
\[
w_R(r\omega)=\frac{e^{ikr}}r C e^{ka\omega\cdot d}+O(r^{-2}),\qquad
(\partial_r-ik)w_R=O(r^{-2}),
\]
uniformly in $\omega\in S^2$.

## proof

Differentiating $R^2=(x-iad)\cdot(x-iad)$ gives
\[
\nabla R=(x-iad)/R,\quad \nabla R\cdot\nabla R=1,\quad \Delta R=2/R.
\]
The dot products here are complex bilinear. For $f(s)=e^{iks}/s$, direct differentiation yields $f''+2f'/s+k^2f=0$. The chain rule proves the differential equation. At infinity the specified branch has the uniformly convergent square-root expansion
\[
R=r-ia\omega\cdot d+O(r^{-1}),\qquad \partial_rR=1+O(r^{-2}).
\]
Substitution and differentiation prove both expansions, including the outgoing Sommerfeld condition.

# lemma lem:no_compact_complex_source_node

## statement

Let $O\subset\mathbb R^3$ be open, let $R$ be any branch in Definition def:complex_distance on $O$, and let $C\in\mathbb C$. The zero set of $U_R$ contains no nonempty compact embedded $C^1$ two-dimensional manifold without boundary in $O$.

## proof

If $C=0$ the assertion is immediate. Suppose $C\ne0$ and such a surface $S$ exists. A compact boundaryless embedded two-dimensional manifold cannot be contained in the plane $z=0$: its inclusion in that plane would be locally open by the inverse function theorem, and its compact image would also be closed, contradicting connectedness and noncompactness of the plane. Thus $S$ has a point with $z\ne0$. A relatively open surface patch cannot be contained in the one-dimensional axis $\rho=0$, so there is a point of $S$ with both $z\ne0$ and $\rho>0$.

Write $R=\xi+i\eta$ near this point. Its defining equation gives
\[
2\xi\eta=-2az,\qquad z=-\xi\eta/a.
\]
In particular $\xi\ne0$. Local cylindrical coordinates are $(\rho,z,\phi)$. The real Jacobian of $(\rho,z)\mapsto(\Re Q,\Im Q)$ equals $-4a\rho\ne0$, and complex squaring at $R\ne0$ is a real local diffeomorphism. Consequently $(\xi,\eta,\phi)$ are local coordinates.

The zero equation is equivalent to
\[
H:=\frac{e^{ik(R-z)}}R=-1/C.
\]
A local argument of $R$ defines
\[
A(\xi,\eta)=\log|H|=-k\eta-\tfrac12\log(\xi^2+\eta^2),\qquad
B(\xi,\eta)=\arg H=k\xi(1+\eta/a)-\arg(\xi+i\eta).
\]
On $S$, $A=-\log|C|$ and, after shrinking to a connected patch, $B$ is constant modulo a fixed integer multiple of $2\pi$, hence constant. Since $A_\xi=-\xi/(\xi^2+\eta^2)\ne0$, the level surface of $A$ is parametrized by $(\eta,\phi)$ and an analytic function $\xi=\xi(\eta)$. The inclusion of the $C^1$ surface patch $S$ into this regular level surface is locally open, again by the inverse function theorem. Therefore $B(\xi(\eta),\eta)$ is constant on a nonempty open interval of $\eta$.

Put $t=\xi^2+\eta^2$. Direct differentiation gives
\[
A_\xi=-\xi/t,\quad A_\eta=-k-\eta/t,\quad
B_\xi=k(1+\eta/a)+\eta/t,\quad B_\eta=k\xi/a-\xi/t,
\]
and hence
\[
at\det\frac{\partial(A,B)}{\partial(\xi,\eta)}
=a+2ka\eta+k(\eta^2-\xi^2)+k^2(a+\eta)t.
\]
Constancy of both $A$ and $B$ on the analytic curve makes this determinant zero. The modulus equation gives $t=|C|^2e^{-2k\eta}$, so on that interval
\[
a+2ka\eta+2k\eta^2+
k\big(k(a+\eta)-1\big)|C|^2e^{-2k\eta}=0. \tag{1}
\]
The left side is entire as a function of the complex variable $\eta$. The identity theorem makes it zero for every real $\eta$. As $\eta\to+\infty$, its exponential term tends to zero while its quadratic term has positive leading coefficient $2k$. This is impossible. The surface does not exist.

# lemma lem:two_smooth_cut_enclosures

## statement

Set $\varepsilon=\delta=a/10$ and define the smooth function
\[
g(z)=\begin{cases}\exp(1-\delta^2/z^2),&z<0,\\0,&z\ge0.\end{cases}
\]
The following are distinct bounded open sets with $C^\infty$ one-sided boundaries and connected exteriors:
\[
D_1=\{\rho^2/(a+\varepsilon)^2+z^2/\varepsilon^2<1\},
\]
\[
D_2=\{r>0:(r-a)^2/\varepsilon^2+g(z)<1\}.
\]
The flat disk $\Sigma_0=\{z=0,\rho\le a\}$ is compactly contained in $D_1$, and the upper hemisphere $\Sigma_+=\{r=a,z\ge0\}$ is compactly contained in $D_2$. The point $p=(a/2)d$ is in a bounded component of the common exterior.

## proof

$D_1$ is an ellipsoid containing the disk in its interior, and its exterior is connected. The smoothness of $g$ at zero follows from the vanishing of every derivative of $e^{-\delta^2/z^2}$ there. Also $g'(z)<0$ for $z<0$, and $g(-\delta)=1$.

Every point of $\overline{D_2}$ satisfies $a-\varepsilon\le r\le a+\varepsilon$ and $z\ge-\delta$. The origin is consequently disjoint from a neighborhood of its closure. Write $F=(r-a)^2/\varepsilon^2+g(z)$. At a point of $F=1$ with $z\ge0$ the radial derivative is nonzero. At a point with $z<0$, the axis cannot occur because on that axis $r=-z\le\delta<a-\varepsilon$. If $r\ne a$, the horizontal component of $\nabla F$ is nonzero. If $r=a$, then $z=-\delta$ and $g'(z)\ne0$. Thus $1$ is a regular level near the closure, and the boundary is a compact smooth one-sided surface. The hemisphere has $F=0$, so is compactly contained in $D_2$.

To check the connected exterior of $D_2$, any point in it at fixed radius can be rotated toward the negative $d$ axis by a path along which $z$ is nonincreasing. Then $g(z)$ is nondecreasing, so a point with $F>1$ stays outside the closure. Radii outside $[a-\varepsilon,a+\varepsilon]$ are outside the closure in every direction. On the negative axis, radii in this interval have $z<-\delta$ and $g(z)>1$. Therefore each exterior point can reach the negative axis and then infinity without meeting the closed obstacle. The origin is handled by the same negative-axis path. This proves connectedness.

Let $H=\{r<a,z>0\}$. Its boundary is $\Sigma_0\cup\Sigma_+$, contained in $D_1\cup D_2$. The point $p$ is outside both closures, because $a/2>\varepsilon$ and $a/2<a-\varepsilon$. It lies in $H$, so its common-exterior component cannot leave the bounded set $H$. The obstacles are distinct since $0\in D_1$ but $0\notin\overline{D_2}$.

# lemma lem:two_branches

## statement

There are branches $R_1$ on $\mathbb R^3\setminus\Sigma_0$ and $R_2$ on $\mathbb R^3\setminus\Sigma_+$ agreeing outside $\overline H$ and satisfying $R_2=-R_1$ in $H$. The latter identity is asserted away from the removed cuts. Both agree with the outgoing branch at infinity.

## proof

For $R_1$ take the principal square root of $Q$. The preimage of the nonpositive real axis is exactly $\Sigma_0$. Define $R_2=R_1$ outside $\overline H$ and $R_2=-R_1$ in $H$, initially away from both cuts. Across an interior point of $\Sigma_0$, the limits of $R_1$ from $z<0$ and $z>0$ are respectively $+i\sqrt{a^2-\rho^2}$ and $-i\sqrt{a^2-\rho^2}$. Thus the two prescribed values of $R_2$ agree. The local analytic square root with that nonzero value is unique and supplies an analytic continuation through the disk. The rim is excluded by $\Sigma_+$. This constructs $R_2$ on the stated whole domain and verifies every assertion.

# theorem thm:complex_source_continuation_test

## statement

For every originally prescribed $k>0,d\in S^2$ there exist explicit distinct bounded smooth obstacles with connected exteriors, and fields $V_j=e^{ikx\cdot d}+v_j$ smooth up to those exteriors, such that $v_j$ are outgoing exterior Helmholtz solutions with exactly identical full complex far fields, but $V_1\ne V_2$ on a bounded component of their common exterior. Neither field is the physical sound-soft total field of its stated obstacle.

Moreover, on every analytic branch of the aligned complex distance in Definition def:complex_distance, the field $e^{ikx\cdot d}+C e^{ikR}/R$, with any constant $C$, has no nonempty compact embedded $C^1$ boundaryless nodal surface. Thus this single-monopole mechanism cannot be made into a sound-soft counterexample by choosing different compact zero boundaries.

## proof

Take any $a>0$, the explicit $D_j,R_j$ above, and $C=ae^{-ka}/4$. Set $v_j=C e^{ikR_j}/R_j$. Each cut is compactly inside its obstacle, so the fields are analytic on neighborhoods of the closed exteriors locally at every finite point. Lemma lem:complex_distance_helmholtz proves the exterior equations and radiation condition. They agree outside a ball, and their common far field in the $e^{ikr}/r$ convention is $C e^{ka\omega\cdot d}$. Any other fixed common normalization preserves this equality.

At the point $p=(a/2)d$ in the bounded common-exterior component, put $R_*=a/2-ia$. Then $R_1(p)=R_*$ and $R_2(p)=-R_*$. Hence
\[
v_2(p)-v_1(p)=-\frac{2C\cos(kR_*)}{R_*}\ne0.
\]
The cosine is nonzero because its argument has nonzero imaginary part, whereas all zeros of complex cosine are real, as follows immediately from its exponential formula.

At the top boundary point $\varepsilon d$ of $D_1$,
\[
|v_1(\varepsilon d)|=\frac{a}{4\sqrt{a^2+\varepsilon^2}}<\frac14.
\]
At the top boundary point $(a+\varepsilon)d$ of $D_2$,
\[
|v_2((a+\varepsilon)d)|=\frac{a}{4\sqrt{a^2+(a+\varepsilon)^2}}<\frac14.
\]
Since the incident wave has modulus one, neither corresponding total trace is zero. These are not sound-soft fields. The final assertion is exactly Lemma lem:no_compact_complex_source_node and applies to both branches and to every other analytic branch in its stated domain. No rotation, scaling, illumination change, or numerical equality was used.
