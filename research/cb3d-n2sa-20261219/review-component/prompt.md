Run_id: 20261219T094703Z_b8ad490290b0. Statement: 
Fix any $k>0$, any real unit direction $d$, and the single coefficient-one incident field $p(x)=\exp(ikd\cdot x)$. Let $A,B$ be nonempty bounded connected open materials in $\mathbb R^3$, each with compact connected embedded one-sided $C^\infty$ full boundary and connected own exterior, $\overline A\subset B$. The open material $A$ meets its axis of revolution parallel to $d$. In the own exterior of $D=A,B$ let $(\Delta+k^2)U_D=0$, $U_D=0$ on the entire wall, and $v_D=U_D-p$ be three-dimensional Sommerfeld outgoing with far term $e^{ikr} f_D(\omega)/r$ for $r=|x|$. Assume $f_A=f_B$ as complete complex far fields. Then $B$ is coaxial and meets the axis. Assume exactly one axisymmetric Dirichlet eigenvalue of $\Omega=B\setminus\overline A$ below $k^2$, counted with multiplicity.

Use $\rho$ about this axis and $z=d\cdot x$. Let $S_A$ be the stream of $U_A$ with current extended by zero across the material and stream zero on the axis. In the positive-radius exterior meridian of $A$, the shell meridian $M$ is precisely the component of $\{S_A\ne0\}$ entered by a short outward normal from any one open generating-arc point of $A$. In particular there is at most one such outer material $B$ for fixed $A,k,d$ under the one-lower-eigenvalue assumption.

For $u=U_A|_\Omega$, $S=S_A|_M$, the hypotheses and conclusions of Lemmas 1–3 hold with $O$ the unique zero in $M$, $P=4\pi^2|S_A(O)|$, $s=|S_A|$ in $M$, and $m=\int_\Omega|U_A|^2\,dV$. In the positive-radius exterior meridian of $A$ there is exactly one component $D_*$ of $\{|v_A|>1\}$ adjacent to $O$, with $O$ on its boundary. Then $C_0\subset D_*\subset M$. This one component meets every $\Gamma_t$ and realizes all angles of $I_0$ there. Its closure meets $\partial M$ in a set whose continuous limiting relative phase image contains the closed negative semicircle. The component need not be assigned in advance to any particular boundary arc. Its relative closure in the open positive-radius fluid cannot contain a second isolated zero of $U_A$, and its interior contains neither a zero nor a critical point of $S_A$.

Use $D_*$ also for its open rotation, $\Lambda=\lambda_1(D_*)$ the full three-dimensional variational Dirichlet bottom, $V=|D_*|$, and $H=(|v_A|-1){\bf1}_{D_*}$. For any $\kappa,c$ as in Lemma 3,
\[
 \|H\|^2>mB_\kappa(\eta)^2,\qquad
 \Lambda\le\frac{2ck^2}{B_\kappa(\eta)},\qquad
 \int_{\{s\in I\}\cap D_*} H^2\,dV\ge 8\pi\int_I\frac{dt}{L(t)}. \tag{8}
\]
Here $\eta=P/(k^2m)\in(0,1)$ and $I,L$ are as in Lemma 2. Also
\[
 (\Lambda-k^2)\|H\|^2+
 \int_{D_*}H |v_A|\,|\nabla\arg v_A|^2\,dV
 \le k^2\int_{D_*}H\,dV. \tag{9}
\]
For $\Lambda>k^2$ this entails $\|H\|\le k^2\sqrt V/(\Lambda-k^2)$.

All tests admit single-$A$ use. For any independent upper bound $m^+\ge m$, set $\eta_+=P/(k^2m^+)$. Necessarily $0<\eta_+<1$, and
\[
 \|H\|^2>m^+ B_\kappa(\eta_+)^2,\qquad
 \Lambda\le 2ck^2/B_\kappa(\eta_+). \tag{10}
\]
One may use the following independent lower bounds on $\Lambda$:
\[
 \pi^2(4\pi/(3V))^{2/3},\qquad \pi^2/W^2,\qquad
 2\pi^2 j_{0,1}^2 r_0/V-1/(4r_0^2).
 \tag{11}
\]
The second requires containment in a slab of width $W$ and the third requires $\rho\ge r_0>0$ on $D_*$, with $j_{0,1}$ the first positive zero of $J_0$. Thus any lower bound exceeding the upper limit in (10), or any independent upper bound for $\|H\|^2$ at or below its strict lower threshold, excludes that candidate. These are necessary conditions for the original shell at the given frequency, with no restriction on either real rank of the wall far-field maps. They do not decide whether all such matches are impossible.. Proof:
# Lemma 1. Coordinates between the physical boundary and the vortex

## statement

Use cylindrical coordinates about a fixed line, with axial coordinate $z=d\cdot x$ for a unit vector $d$, and meridian order $(\rho,z)$. The following are the structural hypotheses for Lemmas 1–3. The smooth bounded connected three-dimensional shell $\Omega$ is rotationally invariant. Its open positive-radius meridian $M$ is a Jordan disk. The smooth axial field $u$ up to the walls solves $(\Delta+k^2)u=0$, $k>0$, with full Dirichlet trace zero. Its only zero in $M$ is a simple zero $O$ (invertible real derivative). Put
\[
 R=|u|,\qquad j=\Im(\bar u\nabla u),\qquad
 S_\rho=\rho j_z,\qquad S_z=-\rho j_\rho.
\]
Suppose $S$ is continuous with value zero on $\partial M$, and $s=\varepsilon S$ for some $\varepsilon=\pm1$ is positive in $M$ with only critical point $O$. Let $s_*=s(O)$. The phase $\theta=\arg u$ takes values modulo $2\pi$. All masses and energies use three-dimensional volume, reduced to $dV=2\pi\rho\,d\rho\,dz$ for axial integrands.

For every $0<t<s_*$, the level $\Gamma_t=\{s=t\}$ is a single smooth Jordan curve surrounding $O$. Orient it along $j$. The pair $(s,\theta)$ gives a diffeomorphism of $M\setminus\{O\}$ onto $(0,s_*)\times(\mathbb R/2\pi\mathbb Z)$, with
\[
 \oint_{\Gamma_t} d\theta=2\pi,\qquad
 |\nabla s|=\rho R^2|\nabla\theta|,\qquad
 P:=\int_\Omega R^2|\nabla\theta|^2\,dV=4\pi^2s_* . \tag{1}
\]

## proof

The maximum of $s$ on the compact closure is positive, attained inside, and therefore attained only at $O$. Continuity and connectedness give all intermediate levels. Each such level is compactly contained in $M$, including separation from the axis and poles, since every boundary value is zero. It is a compact regular one-manifold without boundary, a finite union of embedded circles. The bounded disk enclosed by each circle lies in $M$ by simple connectivity. The function with constant boundary value on that disk must have an interior critical point, by taking an extremum if nonconstant. Thus each circle surrounds $O$. Two disjoint circles at that level would be nested and would force a further critical point on the open annulus by the same argument. This proves the assertion about levels.

Off $O$ the real one-form $d\theta$ is globally defined by $j/R^2$, in gradient notation. Its magnitude is positive there by the critical point assumption and the stream equations. The oriented unit tangent is $\nabla\theta/|\nabla\theta|$, so $d\theta/dl=|\nabla\theta|$ in arclength $l$. The absolute winding is one, by the unique zero and its invertible derivative, using homotopy to a small circle and then to the invertible linearization. The specified orientation gives the positive sign. Hence $\theta$ on each circle is a diffeomorphism, regardless of its orientation relative to the plane. Since $\nabla s$ and $\nabla\theta$ are orthogonal and nonzero, the resulting bijection is locally a diffeomorphism and thus globally one. Its absolute Jacobian is $\rho R^2|\nabla\theta|^2$. Consequently
\[
 dV=\frac{2\pi\,ds\,d\theta}{R^2|\nabla\theta|^2}.
\]
The first factor $2\pi$ is rotation about the axis. Integrating over the phase gives the second. This calculation uses only open coordinates, with exhaustion if necessary. The axis and the ring over $O$ have zero volume. No limit map on the collapsed ends is required.

# Lemma 2. Signed phase on each component and each streamline

## statement

Under Lemma 1's hypotheses put
\[
 Z=e^{-ikz}u,\quad \beta=\arg Z,\quad
 w_\gamma+i y_\gamma=e^{-i\gamma} Z,\quad
 I_\gamma=\{b\bmod 2\pi:\cos(b-\gamma)<0\}.
\]
For every real $\gamma$ there is a unique component $C_\gamma$ of $\{w_\gamma<0\}$ in $M$ adjacent to $O$. For any individual component $C$ of that set write $\delta_C=1$ if $C=C_\gamma$ and $0$ otherwise. For every bounded Borel $g$ on $I_\gamma$, every $0<t<s_*$ and every Borel $I\subset(0,s_*)$,
\[
 \int_{\Gamma_t\cap C}g(\beta)\,d\beta
   =\delta_C\int_{I_\gamma}g(b)\,db, \tag{2}
\]
\[
 \int_{C\cap\{s\in I\}}g(\beta)R^2\nabla\theta\cdot\nabla\beta\,dV
   =2\pi |I|\,\delta_C\int_{I_\gamma}g(b)\,db. \tag{3}
\]
In volume integrals a meridian set denotes its rotation. Every angle in $I_\gamma$ occurs in $\Gamma_t\cap C_\gamma$. With $h=-w_\gamma$ on $C_\gamma$ and zero elsewhere, there is also the band estimate
\[
 \int_{\{s\in I\}} h^2\,dV
 \ \ge\ 8\pi\int_I\frac{dt}{L(t)},\qquad
 L(t)=\oint_{\Gamma_t}\left(|\nabla\theta|-k\,\frac{dz}{dl}\right)_+^2d\theta . \tag{3a}
\]
Here $a_+=\max(a,0)$.

## proof

At $O$, the derivative of $e^{-i\gamma}Z$ is an invertible rotation times the derivative of $u$. In a neighborhood mapped diffeomorphically to a disk the negative side is connected. This defines $C_\gamma$. For $g$ smooth and compactly supported in $I_\gamma$, extend $g(\beta)d\beta$ from $C$ by zero to $M\setminus\{O\}$. An interior frontier point in that punctured domain must have $w_\gamma=0$, since a small negative ball meeting $C$ would belong entirely to $C$. Its phase is an endpoint of $I_\gamma$, so the extended form vanishes in a neighborhood of the point. Thus the form is smooth and closed, with no assumption on contacts or on the number of arcs. Stokes on the compact band between two levels gives equal integrals along the levels. Their orientations along $j$ differ from the two induced boundary orientations by opposite signs, since $j$ is a fixed signed quarter-turn of $\nabla s/\rho$.

For levels tending to $s_*$ the entire curve is in the chosen neighborhood of $O$, by uniqueness of the maximum on the compact closure. All negative portions there belong to $C_\gamma$. On the whole circle $\beta=\theta-kz$ has degree one because $z$ is single-valued. The integral of the pullback of $g(b)db$ extended by zero on the target circle is therefore $\int_{I_\gamma}g(b)db$. This proves (2) for these tests. No monotonicity of $\beta$ is used. For each fixed curve and component the left side defines a finite signed measure on $I_\gamma$ by pushforward of the restricted smooth differential on a compact curve. Uniqueness of measures from smooth compactly supported tests gives (2) for bounded Borel functions. The phase image of $\Gamma_t\cap C_\gamma$ is relatively closed in $I_\gamma$ by compactness of $\Gamma_t$ and the frontier observation. By (2) it is dense there and therefore equals the interval.

The preceding coverage argument uses topology and smoothness, once the oriented foliation and simple vortex are given. For the volume identity use the stream relation and Lemma 1:
\[
 \frac{d\beta}{d\theta}
 =\frac{\nabla\theta\cdot\nabla\beta}{|\nabla\theta|^2}
 =1-k\frac{dz}{d\theta}.
\]
The product is integrable in (3) because $R|\nabla\theta|\le|\nabla u|$ and $R|\nabla\beta|\le|\nabla Z|$. Change variables and integrate (2). With $g=(-\cos(b-\gamma))_+$, the angular integral is $2$ and the full band on $C_\gamma$ gives $4\pi s_*=P/\pi$. The whole-room signed phase law of R2158 (X4) has no component selector. Here the closed form localizes it before any integration in $s$, giving individual cancellation on each other component even if it reaches the axis or wall.

Finally (2) with this same $g$ reads
\[
 2=\oint_{\Gamma_t}\frac{h}{R|\nabla\theta|}
       \left(|\nabla\theta|-k\,\frac{dz}{dl}\right)d\theta.
\]
Keeping the positive part of the last factor can only increase the integral. Cauchy–Schwarz gives $4\le L(t)\oint h^2/(R^2|\nabla\theta|^2)\,d\theta$, so $0<L(t)<\infty$ at each interior level. The volume formula proves (3a), with nonnegative integration up to the ends.

# Lemma 3. Energy required on the chosen negative component

## statement

Use Lemmas 1–2 and write $m=\int_\Omega R^2\,dV$, $\eta=P/(k^2m)$, $Q=\eta/\pi$, $T=\|h\|/\sqrt m$. All norms here are full three-dimensional $L^2$ norms over the shell unless restricted. Take any $0\le\kappa<1$ for which
\[
 \|\nabla_\perp f\|^2\ge\kappa k^2\|f\|^2\qquad(f\in H^1_0(\Omega)),
\]
where the gradient is perpendicular to $d$, and put $c=\sqrt{1-\kappa/4}$. For $0<\eta\le1$ define
\[
 a=\sqrt{2c(1-\eta)},\qquad e=\sqrt{1+\eta}-Q^2/5,\qquad
 B_\kappa(\eta)=\left(\frac{2Q}{a+\sqrt{a^2+4eQ}}\right)^2 .
\]
Write $b(\eta)$ for the same formula with $a=\sqrt{2(1-\eta)}$ and $e=\sqrt{1+\eta}$. Then $0<\eta<1$, $h\in H^1_0(C_\gamma)$ with zero extension in $H^1_0(\Omega)$, and
\[
 \|\nabla w_\gamma\|^2=\|\nabla y_\gamma\|^2=k^2m,\qquad
 \int_\Omega\nabla w_\gamma\cdot\nabla y_\gamma\,dV=0,
 \qquad
 \|\nabla h\|^2\le 2ck^2mT,\qquad
 \|\nabla h\|\le 2k\|y_\gamma\|_{C_\gamma}. \tag{4}
\]
Moreover,
\[
 P/\pi=-\int_\Omega\nabla h\cdot\nabla R\,dV
       -k\int_\Omega hR\,\partial_z\beta\,dV, \tag{5}
\]
\[
 Q\le a\sqrt T+eT,\qquad T\ge B_\kappa(\eta)>b(\eta), \tag{6}
\]
\[
 \frac{\|R\|_{C_\gamma}}{\sqrt m}
 \ge\frac{Q}{\sqrt{5-3\eta-4Q^2/5}}>\frac{Q}{\sqrt{5-3\eta}}. \tag{7}
\]
Both $B_\kappa(\eta)/\sqrt\eta$ and $b(\eta)/\sqrt\eta$ increase strictly on $(0,1]$ for fixed $\kappa$.

## proof

The identity $\operatorname{div}j=0$ follows from the Helmholtz equation, and $j$ vanishes on the Dirichlet boundary. Thus $\int_\Omega j_z\,dV=0$ by integrating $\operatorname{div}(zj)$. The full equation, including $\rho^{-1}\partial_\rho$ on positive-radius axial functions, and the Dirichlet data give $\|\nabla u\|^2=k^2m$. Since $R$ is Lipschitz, belongs to $H^1_0(\Omega)$ and is nonzero as a function,
\[
 \|\nabla R\|^2=k^2m-P>0,\qquad
 \|R\nabla\beta\|^2=P+k^2m,\qquad \|\nabla Z\|^2=2k^2m.
\]
Indeed the decompositions into modulus and angular energy hold off the volume-null zero ring and axis, and the integrated cross term for $\beta$ is $-2k\int j_z\,dV$. Positivity of $P$ follows from (1).

Temporarily set $w=w_\gamma$, $y=y_\gamma$. Conjugation gives $\Delta w=2k y_z$, $\Delta y=-2k w_z$. Both have zero trace. Integrating by parts,
\[
 \|\nabla w\|^2=-2k\int w y_z\,dV
 =2k\int y w_z\,dV=\|\nabla y\|^2,\qquad
 \int\nabla w\cdot\nabla y\,dV=-2k\int y y_z\,dV=0.
\]
Their equal energies sum to $2k^2m$. In particular $\int y w_z\,dV=km/2$ implies $\|y\|\ge\sqrt m/2$. The transverse estimate gives $\|y_z\|^2\le k^2m-\kappa k^2\|y\|^2\le c^2k^2m$.

Here and below $H^1_0$ of an arbitrary open set means closure of compactly supported smooth functions. On $C_\gamma$ take $(-w-\delta)_+$ for $\delta>0$, extending by zero elsewhere. Off the axis it vanishes near every frontier point, by continuity, including at the walls and at $O$. After cutting off the axis it has compact support in $C_\gamma$ and can be approximated there by mollification. Use a radial cutoff zero up to $\rho=r^2$, one from $\rho=r$ on and linear in $\log\rho$ between. Its squared gradient integrates to $O(1/|\log r|)$ on a bounded slab. The truncated function and its gradient away from the axis are bounded, the latter equal almost everywhere to $-\nabla w$ on the portion with $w<-\delta$ in that component and zero elsewhere. Consequently the cutoff approximants converge in $H^1$ as $r\downarrow0$, and then dominated convergence gives the $H^1$ limit as $\delta\downarrow0$ with the corresponding restricted gradient. This proves the assertion about $h$ without any frontier regularity. In particular $\|\nabla h\|\le k\sqrt m$. Testing the first conjugated equation gives
\[
 \|\nabla h\|^2=2k\int h y_z\,dV=-2k\int h_z y\,dV .
\]
Cauchy–Schwarz gives both remaining bounds in (4).

Where $R>0$ one has $\Delta R=R(|\nabla\theta|^2-k^2)$. Test by $(h-\delta)_+$, first with the axis cutoff as above. The support away from the axis avoids zeros since $R\ge h$; after taking the cutoff limit take $\delta\downarrow0$. On the right $R^2|\nabla\theta|^2+k^2R^2$ is an integrable majorant, while the left converges in the gradient pairing. This excludes any extra contribution from the ring, walls or axis. Since
\[
 \nabla\theta\cdot\nabla\beta=|\nabla\theta|^2-k^2-k\,\partial_z\beta ,
\]
the full-band instance of (3) with $g=(-\cos(b-\gamma))_+$ gives (5). The derivative of $\beta$ occurs with the weight $R$.

To quantify the energy unavailable on $C_\gamma$, use
\[
 A_0=\frac{\|\nabla h\|}{k\sqrt m},\quad Y=\frac{\|y\|_{C_\gamma}}{\sqrt m},
 \quad X=\frac{\|\nabla R\|_{C_\gamma}}{k\sqrt m},\quad
 F=\frac{\|R\partial_z\beta\|_{C_\gamma}}{k\sqrt m}.
\]
Use primes for the corresponding quantities at $\gamma+\pi$. From (4)–(5),
\[
 Q\le A_0 X+T F,\quad A_0\le\min(1,\sqrt{2cT},2Y),\quad 0<T\le1 .
\]
The opposite negative component is disjoint and obeys the same estimates, so
\[
 X'+F'\ge Q,\qquad X^2+X'^2\le1-\eta,\qquad F^2+F'^2\le1+\eta .
\]
First $Q\le\sqrt{Y^2+T^2}\sqrt{4X^2+F^2}$, where $Y^2+T^2=\|R\|_{C_\gamma}^2/m$. Since $4X'^2+F'^2\ge4Q^2/5$, this gives (7).

For (6), put $U=\sqrt{2cT}$, $x=\sqrt{1-\eta}$, $f=\sqrt{1+\eta}$. Then
\[
 Ux+Tf-Q\ \ge\ U(x-X)+T(f-F)
 \ \ge\ \frac{UX'^2}{2x}+\frac{TF'^2}{2f}
 \ \ge\ \frac{Q^2}{2(x/U+f/T)}
 \ \ge\ \frac{Q^2T}{5}.
\]
Indeed $Tx/U\le1$ since $T\le1$ and $2c\ge1$, and $f\le\sqrt2$. This proves the required stronger inequality. The right side of (6) increases strictly from zero as a function of $T$ since $e>0$. Solving by rationalizing the quadratic root in $\sqrt T$ gives $B_\kappa$. Dropping the positive loss $Q^2T/5$ and using $c\le1$ gives the weaker inequality whose positive root is $b$. The improvement is strict for $\eta>0$. To verify monotonicity, set $T=r\sqrt\eta$ in the equality and divide by $\eta$. The right side becomes
\[
 \sqrt{2c(1-\eta)}\,\eta^{-3/4}\sqrt r
   +\left(\sqrt{1+1/\eta}-\eta^{3/2}/(5\pi^2)\right)r.
\]
For fixed $r>0$ it decreases strictly; for fixed $\eta$ it increases strictly in $r$. The left side is $1/\pi$. The same reasoning applies with $c=1$ and the subtracted term omitted. This proves both monotonicities including the endpoint by continuity.

# Theorem. A single component of the actual scattered amplitude and an inner-obstacle test

## statement

Fix any $k>0$, any real unit direction $d$, and the single coefficient-one incident field $p(x)=\exp(ikd\cdot x)$. Let $A,B$ be nonempty bounded connected open materials in $\mathbb R^3$, each with compact connected embedded one-sided $C^\infty$ full boundary and connected own exterior, $\overline A\subset B$. The open material $A$ meets its axis of revolution parallel to $d$. In the own exterior of $D=A,B$ let $(\Delta+k^2)U_D=0$, $U_D=0$ on the entire wall, and $v_D=U_D-p$ be three-dimensional Sommerfeld outgoing with far term $e^{ikr} f_D(\omega)/r$ for $r=|x|$. Assume $f_A=f_B$ as complete complex far fields. Then $B$ is coaxial and meets the axis. Assume exactly one axisymmetric Dirichlet eigenvalue of $\Omega=B\setminus\overline A$ below $k^2$, counted with multiplicity.

Use $\rho$ about this axis and $z=d\cdot x$. Let $S_A$ be the stream of $U_A$ with current extended by zero across the material and stream zero on the axis. In the positive-radius exterior meridian of $A$, the shell meridian $M$ is precisely the component of $\{S_A\ne0\}$ entered by a short outward normal from any one open generating-arc point of $A$. In particular there is at most one such outer material $B$ for fixed $A,k,d$ under the one-lower-eigenvalue assumption.

For $u=U_A|_\Omega$, $S=S_A|_M$, the hypotheses and conclusions of Lemmas 1–3 hold with $O$ the unique zero in $M$, $P=4\pi^2|S_A(O)|$, $s=|S_A|$ in $M$, and $m=\int_\Omega|U_A|^2\,dV$. In the positive-radius exterior meridian of $A$ there is exactly one component $D_*$ of $\{|v_A|>1\}$ adjacent to $O$, with $O$ on its boundary. Then $C_0\subset D_*\subset M$. This one component meets every $\Gamma_t$ and realizes all angles of $I_0$ there. Its closure meets $\partial M$ in a set whose continuous limiting relative phase image contains the closed negative semicircle. The component need not be assigned in advance to any particular boundary arc. Its relative closure in the open positive-radius fluid cannot contain a second isolated zero of $U_A$, and its interior contains neither a zero nor a critical point of $S_A$.

Use $D_*$ also for its open rotation, $\Lambda=\lambda_1(D_*)$ the full three-dimensional variational Dirichlet bottom, $V=|D_*|$, and $H=(|v_A|-1){\bf1}_{D_*}$. For any $\kappa,c$ as in Lemma 3,
\[
 \|H\|^2>mB_\kappa(\eta)^2,\qquad
 \Lambda\le\frac{2ck^2}{B_\kappa(\eta)},\qquad
 \int_{\{s\in I\}\cap D_*} H^2\,dV\ge 8\pi\int_I\frac{dt}{L(t)}. \tag{8}
\]
Here $\eta=P/(k^2m)\in(0,1)$ and $I,L$ are as in Lemma 2. Also
\[
 (\Lambda-k^2)\|H\|^2+
 \int_{D_*}H |v_A|\,|\nabla\arg v_A|^2\,dV
 \le k^2\int_{D_*}H\,dV. \tag{9}
\]
For $\Lambda>k^2$ this entails $\|H\|\le k^2\sqrt V/(\Lambda-k^2)$.

All tests admit single-$A$ use. For any independent upper bound $m^+\ge m$, set $\eta_+=P/(k^2m^+)$. Necessarily $0<\eta_+<1$, and
\[
 \|H\|^2>m^+ B_\kappa(\eta_+)^2,\qquad
 \Lambda\le 2ck^2/B_\kappa(\eta_+). \tag{10}
\]
One may use the following independent lower bounds on $\Lambda$:
\[
 \pi^2(4\pi/(3V))^{2/3},\qquad \pi^2/W^2,\qquad
 2\pi^2 j_{0,1}^2 r_0/V-1/(4r_0^2).
 \tag{11}
\]
The second requires containment in a slab of width $W$ and the third requires $\rho\ge r_0>0$ on $D_*$, with $j_{0,1}$ the first positive zero of $J_0$. Thus any lower bound exceeding the upper limit in (10), or any independent upper bound for $\|H\|^2$ at or below its strict lower threshold, excludes that candidate. These are necessary conditions for the original shell at the given frequency, with no restriction on either real rank of the wall far-field maps. They do not decide whether all such matches are impossible.

## proof

We use the following precise prior results at commit 04f0aa8b711095db986eb09ecb07950a04cb359b of ddd99-debug/single-far-field-root. In research/cb3d-n2-20261217/review-g4/manuscript.md, Lemmas 1–3 and the final theorem under the same physical assumptions give the Jordan disk, the unique simple meridian zero, the one-sign stream normalized on the full meridian boundary and the fact that its only interior critical point is the zero. In particular, at a nonzero value a critical stream point would produce a critical zero of a real projection after rotating the value to be positive real, excluded by the projection lemma. The full real axial eigenspace at $k^2$ is spanned by $\Re u,\Im u$ with $\lambda_1<\lambda_2=\lambda_3=k^2<\lambda_4$ in that sector. The final theorem of research/cb3d-n2sv-20261217/review-boundary/manuscript.md with exactly these hypotheses gives a continuous nonzero extension of $u/\phi$ to $\partial M$ for the positive Dirichlet ground state $\phi$, and $\varepsilon W_A>0$ on the open generating arc, with $W_A$ specified below. We use these mathematical statements as frozen inputs.

For clarity the coaxial conclusion precedes the spectral assumption. Exterior uniqueness gives axial invariance of $U_A$, and Rellich uniqueness gives $U_A=U_B$ outside $\overline B$ since that exterior is connected. The full wall of $B$ is inside the fluid of $A$, where $U_A$ is smooth and zero on this wall by continuity from outside. On a dense subset of the wall its normal derivative is nonzero: vanishing on an open patch would give zero Cauchy data, whence local and then global vanishing by uniqueness, contrary to the incident wave and outgoing decay. The rotation generator annihilates $U_A$, so is tangent at those points and by continuity everywhere on the wall. Its flow preserves the compact wall and hence $B$ by continuity of orbits off that wall. The material $B$ meets the axis by inclusion. Thus the axial spectral assumption is well defined. The frozen inputs apply with $u$ as above, and Lemmas 1–3 apply as soon as the stream normalization is checked.

Write $j_A=\Im(\overline{U_A}\nabla U_A)$ extended by zero. Its three-dimensional divergence is zero distributionally because the normal flux vanishes at the wall. In meridian coordinates
\[
 S_A(\rho,z)=\int_0^\rho r(j_A)_z(r,z)\,dr ,
\]
where $(j_A)_z$ denotes the axial component. This gives $(S_A)_z=-\rho(j_A)_\rho$ by the weighted divergence identity and regularity at the axis. The current is continuous across the wall, so the stream has continuous first derivatives, with value zero on the axis. It is constant on the connected material $A$, hence zero there by axis contact. It is constant also on the connected wall of $B$ where $U_A=0$, and zero since this wall meets the axis. Thus its restriction has precisely the required boundary normalization.

To see how to locate $M$ from $A$, take any open meridian wall point $x$ of $A$, material-outward unit normal $\nu=(\nu_\rho,\nu_z)$, tangent $\tau=(-\nu_z,\nu_\rho)$, $q_A=\partial_\nu U_A$ and $W_A=\Im(\overline{q_A}\partial_\tau q_A)$. Along $x+t\nu$,
\[
 j_A\cdot\tau=t^2W_A(x)+O(t^3),\qquad
 S_A(x+t\nu)=\rho(x)W_A(x)t^3/3+O(t^4).
\]
Indeed $U_A=tq_A+O(t^2)$, and its derivative along the parallel curve in unit tangent direction is $t\partial_\tau q_A+O(t^2)$ since the parallel arc length factor is $1+O(t)$. The stream normal derivative is $\rho j_A\cdot\tau$. The strict wall inequality gives a nonzero leading coefficient. The short segment enters $M$ by strict nesting. The connected set $M$ is both open and relatively closed in $\{S_A\ne0\}$ in the positive-radius fluid, because its entire boundary is a zero set for the stream. Hence that segment selects $M$ exactly. Any two matching outer materials in this class yield the same component, whence the same closure of the union of $A$ and the rotated meridian, namely $\overline B$. A smooth one-sided material is the interior of its closure. This proves uniqueness of the candidate, without identifying $O$ as a global minimum or maximum over the whole exterior. The sign test on exterior vortices of R1697 does not locate its witness inside this shell.

Now at $O$, $Z=0$ and the real derivative of $Z$ is invertible. The coefficient-one wave gives $|v_A|=|Z-1|$ in $M$, so $|v_A(O)|=1$ and $\nabla|v_A|(O)=-\nabla w_0(O)\ne0$. The implicit function theorem gives a unique adjacent side with modulus greater than one. On $C_0$,
\[
 |v_A|=\sqrt{(1-w_0)^2+y_0^2}\ \ge\ 1+h .
\]
Thus $C_0$ belongs to that same component $D_*$ by connectedness and incidence at $O$. At every point of the full wall of $B$, $|v_A|=|p|=1$. Any path from the shell to outside $\overline B$ must cross this wall. Hence $D_*\subset M$. In three dimensions an open connected region stays path connected after deleting a line: a polygonal path covered by finitely many interior balls can be perturbed there to avoid the line, taking intermediate vertices in overlaps and avoiding the measure-zero choices for which a segment hits the line. Equivalently each punctured ball is path connected. Off the axis the positive-radius meridian times the rotation circle describes the rotational sets, and projection and rotation preserve this correspondence of components. There is no bypass at an axis point. The logarithmic cutoff of Lemma 3, applied first to smooth compact tests and then by density, gives the same variational Dirichlet space upon removing the axis, up to zero-volume identification.

By (2) every negative-half angle is present in $C_0$ on every regular level. For the statement at the boundary use the continuous phase of $e^{-ikz}(u/\phi)$ near $\partial M$, understood as a circle-valued map. At any prescribed angle of the closed negative semicircle take angles from the open one approaching it and levels decreasing to zero. Select points of $C_0$ realizing those angles. A convergent subsequence exists by compactness and its limit lies on $\partial M$ by strict positivity inside. This proves the boundary claim without choosing a boundary arc. In the positive-radius exterior the relative closure of $D_*$ can meet only $M$ and the wall of $B$. That wall consists of nonisolated zeros of $U_A$, while in $M$ the only zero is $O$. The only stream critical point in $M$ is $O$, which lies outside the open component, and the stream is nonzero throughout $M$. This proves the stated exclusions.

Take $h$ at $\gamma=0$. The inequality $H\ge h$ is strict on an open subset of $C_0$, since the local image of $Z$ at $O$ contains points with negative real part and nonzero imaginary part. Lemmas 2–3 give the two mass bounds in (8). The variational test $h\in H^1_0(C_0)\subset H^1_0(D_*)$ (by zero extension) gives
\[
 \Lambda\le\|\nabla h\|^2/\|h\|^2\le 2ck^2/T .
\]
This proves (8). The truncation argument of Lemma 3 applies to $(|v_A|-1-\delta)_+$ restricted to $D_*$: each finite frontier off the axis has modulus one, also at physical walls, and this component is bounded. Thus $H\in H^1_0(D_*)$. Within $D_*$ the modulus is smooth and
\[
 \Delta |v_A|=|v_A|(|\nabla\arg v_A|^2-k^2),
 \qquad \nabla\arg v_A=\Im(\overline{v_A}\nabla v_A)/|v_A|^2 .
\]
No lift is needed and the coefficients are bounded up to this bounded component's frontier by smoothness up to the wall and $|v_A|\ge1$. Testing by $H$ gives (9) with $\|\nabla H\|^2$ before applying its variational lower bound. The phase term is nonnegative. Cauchy–Schwarz and division by $\|H\|>0$ give the asserted independent upper bound for $\Lambda>k^2$.

Outgoing decay supplies a ball of radius $L$ containing $\overline A$ with $|v_A|<1$ outside. Its closed ball contains the entire wall of $B$, hence $\overline B$ by boundedness (distance to the center has no interior maximum on an open set). The integral of $|U_A|^2$ inside this ball in the fluid of $A$ gives one $m^+$. The one-dimensional Dirichlet inequality applied by zero extension along a transverse direction gives $\kappa=\pi^2/(4k^2L^2)$; if this is at least one the shell is already impossible by $\|\nabla R\|^2<k^2m$. One may always take $\kappa=0$. A zero $P$ or $P\ge k^2m^+$ contradicts the strict inequalities of Lemma 3. Otherwise, for $G=B_\kappa$ or $b$,
\[
 \inf_{P/k^2\le n\le m^+} n\,G(P/(k^2n))^2
 =\frac P{k^2}\min_{\eta_+\le x\le1}\frac{G(x)^2}{x}
 =m^+G(\eta_+)^2 .
\]
This uses the strict ratio monotonicity in Lemma 3. Each $G$ is increasing as well, so (10) follows. The selection by the adjacent stream component applies to any putative vortex and requires no finiteness of a list of exterior zeros.

Finally the classical Faber–Krahn inequality (the ball minimizes the first Dirichlet eigenvalue at given volume) in dimension three gives the first bound of (11), and one-dimensional Dirichlet slicing gives the second. For the third, write $E_*$ for the meridian of $D_*$. For each fixed azimuth and each compactly supported smooth test $f$ on $D_*$ put $\psi=\sqrt\rho f$. Dropping the nonnegative azimuthal energy and integrating by parts in $\rho$ gives the meridian energy
\[
 \int_{E_*}\rho(|f_\rho|^2+|f_z|^2)\,d\rho\,dz
 =\int_{E_*}\left(|\nabla\psi|^2-\frac{|\psi|^2}{4\rho^2}\right)d\rho\,dz .
\]
Planar Faber–Krahn gives a quotient at least $\pi j_{0,1}^2/|E_*|-1/(4r_0^2)$, since $\int|\psi|^2=\int\rho|f|^2$ in the meridian. Use $|E_*|\le V/(2\pi r_0)$ and integrate in azimuth. All these comparisons concern one connected component alone.

Lemmas 1–3 use the shell structure and the chosen exponential conjugation. For a mixed incident field the expression $|e^{-ikz}U_A-1|$ need not equal the modulus of the actual outgoing field, and the outgoing field need not have modulus one on the walls. The residual after subtracting only the plane from such a total need not decay. Thus the physical superlevel and its outgoing constraints cannot be inferred for such data by this proof. No uniform violation of (8)–(11) has been shown.


Use AGENTS.md to verify the above proof for the statement.