# Returning channels and the obstruction from the paired seams

This is an author calculation for the original unit-plane half-turn experiment. It tests the chamber stage of a construction, before equality of the physical pressures. A curved periodic mode of a bounded Dirichlet chamber is not itself a Sommerfeld scattering solution.

We first close the travelling direction of the crossed grating (33)–(34) of channel.md into a real circular return. On actual smooth bounded materials the resulting nonseparating chamber has exactly two real states at the required frequency and a positive gap, and carries a travelling pair with nonzero circulation. **Only one real state is compatible with the paired jets at the invariant edge.** We next treat two larger classes of return attempts, including noncircular plane curves. The arguments use neither a pressure estimate at infinity nor a separating end cap for the current.

## 1. An exact compact return chamber

Normalize $k=1$, $d=e_3$, $R(X_1,X_2,X_3)=(-X_1,-X_2,X_3)$. Use coordinates
\[
        (X_1,X_2,X_3)=(x,s\cos\phi,s\sin\phi).
\]
We use the first coordinate as the axis of the return, distinct from the incident axis. As in §1 of channel.md first fix a sufficiently small $\delta>0$, put
\[
       q=\sqrt{1+\delta^2},\quad b=\sqrt{3+4\delta^2},
\]
and let $D_0$ be the one-cell planar domain of (33) in the $(X,Z)$ plane. Choose $0<\beta<1$, $\alpha=\sqrt{1-\beta^2}$ such that $\alpha^2\lambda_2(D_0)>1$. Define $\ell=2\pi/(\alpha q)$ and let $m$ run through large positive integers. Put $a=m/\beta$, $X=\alpha x$, $Z=\alpha(s-a)$.

For $j=0,1,2$ use the **exact radial equations**
\[
 F_{j,m}''(Z)+
 \left[\frac{1+(1/4-m^2)/(a+Z/\alpha)^2}{\alpha^2}
          -j^2q^2\right]F_{j,m}(Z)=0,                           \tag{R1}
\]
with Cauchy data $(0,1),(1,-\delta),(1,-b)$ at zero, respectively. The multiplier $1/4-m^2$ comes from conjugating the cylindrical radial operator by $\sqrt s$. Define
\[
  W_m(X,Z)=F_{0,m}(Z)-A_m F_{1,m}(Z)\cos(qX)
                        -\delta F_{2,m}(Z)\cos(2qX).
\]
On each fixed bounded $Z$ interval the coefficients in (R1) are analytic in $1/a$ near zero, since $m=\beta a$. The solutions converge in every fixed derivative to $\sin Z,e^{-\delta Z},e^{-bZ}$ by the ODE integral equation and differentiation. Choose $A_m,Z_m$ by
\[
                    W_m(0,Z_m)=\partial_Z W_m(0,Z_m)=0 .
\]
The limiting two-variable Jacobian is invertible by the construction of (33), first at $\delta=0$ and then for fixed sufficiently small $\delta$ by continuity. This gives an exact choice for every sufficiently large finite $m$.

For clarity, the strict root comparisons used here persist. On $-\pi/2\le Z\le3\pi/2$ the limiting profile decreases strictly as a function of $c=\cos(qX)$, since the derivative is $-A e^{-\delta Z}-4\delta c e^{-bZ}$, uniformly negative at small $\delta$. Both limiting end heights have negative maximum at $c=-1$, with first derivatives in $\delta$ equal to $\pi-e^{-\sqrt3\pi/2}-e^{\sqrt3\pi/2}$ and $-\pi-e^{-\sqrt3\pi/2}-e^{-3\sqrt3\pi/2}$ at zero. These are strict signs after fixing $\delta$. The middle value at $Z_m$ is positive except at $c=1$ by monotonicity. The derivative in $Z$ has a unique middle maximum of the function and only potential minima near the ends, by closeness to the derivative of $\sin Z$ in $C^1$ and strict concavity or convexity near its zeros. Thus for $0<x<\ell$ there are precisely two simple roots, ordered as $s_-(x)<s_+(x)$ in the $s$ variable. At both endpoints the Hessian of $W_m$ in $(X,Z)$ is diagonal, has opposite nonzero entries by (R1) at the zero, and the $Z$ entry is negative. Dividing by squared distance on trial lines and applying the analytic implicit function theorem gives crossing slopes $\pm1$ in $(x,s)$, with analytic branches interchanged by reflection around each endpoint. The roots converge smoothly up to the endpoints on the one-sided interval, by the same implicit construction jointly with $1/a$. The field
\[
          w=\sqrt{a/s}\,e^{im\phi}W_m(\alpha x,\alpha(s-a))           \tag{R2}
\]
is a true three-dimensional Helmholtz solution in a whole collar of this closed room, zero on both faces.

### 1.1. Realizing the room in the original geometry

Prescribe the radius $r_A(x)=s_-(x)$ on $0\le x\le\ell$ and $r_A(-x)=s_+(x)$ there. This gives a single analytic graph through $x=0$ by the branch interchange. Continue both radii analytically for a short interval past $\ell$, where $r_A(x)>r_A(-x)>0$. To close the material choose $T_+>T_->\ell$ past the short continuation. On an overlap strictly inside that continuation with $x>\ell$, interpolate the two squared radii simultaneously, using a common smooth cutoff, to
\[
             r_A(x)^2=T_+-x,\qquad r_A(-x)^2=T_--x .
\]
Keep each new formula out to its zero. Positivity and strict ordering hold on the blend because both pairs have these properties. The material is
\[
       A=\{-T_-<x<T_+,\quad X_2^2+X_3^2<r_A(x)^2\},
                       \qquad B=RA.
\]
The tips are smooth: the squared-radius profile has nonzero axial derivative there. Both materials are bounded path-connected open solids with a single smooth embedded one-sided entire wall. The axial segments in their interiors give connectedness, and each own exterior and the common exterior are connected by increasing the cylindrical radius past both graphs, using an arbitrary radial direction at any exterior axial point. Their common interior meets the axis. The only intersections of the two walls are three transverse circles $x=0,\pm\ell$, all exposed. In particular no alterations of the tip regions have introduced an artificial boundary component or a hidden common field.

One full component of $B\setminus\bar A$ is
\[
       Q_m=\{0<x<\ell,\quad s_-(x)<s<s_+(x),\quad \phi\bmod 2\pi\}.
\]
The extra component past the opposite seam is irrelevant to a failure of a necessary condition on $Q_m$. The chamber is Lipschitz with a planar cell $D_m$ in $(x,s-a)$ times the angular circle. Cutting through one angular cross-section does not disconnect it. Its volume is $2\pi\int_{D_m}s\,dx\,d(s-a)$, so $|A\triangle B|\ge2|Q_m|\ge c a$ at large $m$ with $c>0$ independent of $m$. At an angular point with $\cos\phi_0=\beta,\ \sin\phi_0=-\alpha$, the prescribed plane has the components $(0,\beta,-\alpha)$ in the frame of $x$, positive azimuth and outward radial direction. In the coordinates $y=a(\phi-\phi_0)$ on bounded patches, multiplying (R2) by $-2i e^{i a\sin\phi_0-im\phi_0}$ yields the local grating limit (34) with the prescribed incident phase at the patch origin, after division by the origin phase. This is only a local limit. No global radiating coefficient is deduced from it.

### 1.2. Exact spectrum and the pairing failure

On the $n$-th angular harmonic the Dirichlet operator conjugated by $\sqrt{s}$ is
\[
        H_n=-\partial_x^2-\partial_s^2+\frac{n^2-1/4}{s^2}
                      \quad\text{on }D_m .
\]
The positive amplitude $W_m$ is a lowest Dirichlet eigenfunction for $H_m$ at one, with simple eigenvalue. Indeed on a connected bounded Lipschitz chamber positivity and simplicity follow by the variational ground state argument, or by the positive-solution identity for the form followed by interior uniqueness. The second eigenvalue of $H_0$ tends to $\alpha^2\lambda_2(D_0)>1$. To justify the domain limit, the midpoint and width of the two roots in the translated variables converge smoothly on the closed interval by the implicit construction. The widths vanish simply at the two endpoints, so their ratio to the limiting width converges smoothly to one, by division by $x$ and $\ell-x$ in the two charts. Affine interpolation of the transverse intervals gives diffeomorphisms tending to the identity in $W^{1,\infty}$ from the limiting cell $\alpha^{-1}D_0$ to $D_m$. Pullback of the Dirichlet forms and mass, the uniform $O(a^{-2})$ bound on the $H_0$ potential, and minimax yield the assertion.

The second levels of all $H_n$ are therefore at least $1+c_0$ for some fixed $c_0>0$. For $n\ge0$ the first levels increase strictly with $n^2$ by the potential comparison. Thus (R2) gives both real basis vectors, with no other chamber modes at one. A lower bound for the squared-frequency gap to the rest of the chamber spectrum is
\[
              \min\{c_0,\ (2m-1)/(a+C)^2\}
\]
with $s\le a+C$ on the room. These are actual modes on a fixed bounded geometry once $m$ is chosen. Their complex combination (R2) has current $|w|^2\,m e_\phi/s$ with strictly positive flux across a meridian cut in the increasing angular direction.

The half-turn acts by $(x,s,\phi)\mapsto(-x,s,\pi-\phi)$. Near the invariant circle $x=0$, the continuation of (R2) transforms to $(-1)^m\bar w$, since its amplitude is even in $x$. On the real eigenspace the jet-invariance condition there therefore keeps just one dimension. In detail the two real angular factors are $\cos(m\phi),\sin(m\phi)$ and their signs under the reflection are $(-1)^m,(-1)^{m+1}$. The common nonzero quadratic transverse term in the amplitude ensures that the prohibited sign is actually detected in the jets. If the actual pure-plane far fields agreed, the restriction of $U_A$ would give two independent real chamber solutions, each with the required invariant jets at the exposed circle. Their independence follows by continuing a putative real linear relation to the connected own exterior and comparing the plane at infinity with the decaying scattered field. This contradicts the one-dimensional surviving space. The construction fails already at that circle regardless of the other chamber. It does not need any assumption about the actual exterior fields being angular modes, and the interior eigenfunction calculation would still fail the same paired test in an experiment requiring two independent invariant phases for other reasons.

## 2. Rigidity of an arbitrary planar return carrying three independent height profiles

This section rules out a family of simultaneous chamber constructions at the level of the real paired jets. It allows return curves in a plane to be chosen freely, with arbitrary variation of their speed. No prescribed meridian shape is assumed. The phrase “three independent height profiles” will mean the precise local rank condition below.

### 2.1. A local dichotomy in a single bounded chamber

Let $\Omega$ be a connected bounded Lipschitz domain and let $w$ be a complex Helmholtz solution, zero on the entire boundary, continuous up to it. Write $J_w=\Im(\bar w\nabla w)$. Suppose there is an interior patch and a fixed unit vector $e$ such that
\[
            w\ne0,\qquad J_w\ne0,\qquad J_w\cdot e=0                  \tag{R3}
\]
on the patch. Thus the local phase gradient lies in the plane perpendicular to $e$. Write $z=e\cdot X$ and denote by $X'$ the two planar coordinates. The plane of (R3) is not prescribed in advance. One of the following holds.

* There is a nonzero constant polynomial $P$ of degree at most two with $P(\partial_z^2)w=0$ on all of $\Omega$.
* The room is rotationally invariant around a line parallel to $e$. On the part off that line, in cylindrical coordinates about it,
\[
        w=F(\rho,z)(a_1\cos n\theta+a_2\sin n\theta),                \tag{R4}
\]
where $n\ge1$ is an integer, $a_1,a_2\in\mathbb C$ have $\Im(\overline{a_1}a_2)\ne0$, and $F$ is real.

The proof gives more than the alternative as stated. If the rotational conclusion fails, the same argument gives both the polynomial relation and real height span at most two on every sufficiently small product box in the patch (R3), after removal of the respective planar phases. Thus either three independent height profiles on such a box or the absence of the displayed constant polynomial forces (R4). In general three independent functions of height need not by themselves preclude an order-four ODE. The grating has three distinct height eigenvalues under $\partial_z^2$ in the straight chart, with height profiles $\sin(\alpha z)$, $e^{-\alpha\delta z}$ and $e^{-\alpha b z}$ occurring with three independent horizontal factors. The bent model (R2) has three linearly independent profiles in the direction of its own axis $x$, namely $1,\cos(q\alpha x),\cos(2q\alpha x)$, with independent coefficient functions since the three radial profiles converge to independent limiting profiles. Thus neither example is a two-profile degeneracy in its stated coordinates.

**Proof.** Work on a small simply connected product subpatch. Write $w=|w|e^{i\psi}$ with a real analytic local $\psi$. Then $\psi_z=0$ and $\nabla_{X'}\psi\ne0$. One can choose analytic planar coordinates $\xi,\eta$ with $\eta=\psi$ and $\xi$ constant along $\nabla_{X'}\psi$. For example give $\xi$ the arclength on a regular level of $\psi$ and transport along the flow of $\nabla\psi/|\nabla\psi|^2$. The coordinates are orthogonal. The continuity equation
\[
        \operatorname{div}_{X'}(|w|^2\nabla_{X'}\psi)=0
\]
shows that the ratio of the positive amplitudes at $z$ and a fixed $z_0$ is constant on these same trajectories, by subtracting the two logarithmic transport equations. Hence
\[
        w=e^{i\eta}a(\xi,\eta)f(\xi,z),\qquad
          a=|w(\xi,\eta,z_0)|>0,\quad f>0 .
\]
Substitution into the real equation gives
\[
 f_{zz}+\mathcal A f_{\xi\xi}+\mathcal B f_\xi+\mathcal C f=0,
\quad
 \mathcal A=|\nabla\xi|^2,\quad
 \mathcal B=\Delta\xi+2\nabla\log a\cdot\nabla\xi,\quad
 \mathcal C=1+\Delta a/a-|\nabla\eta|^2,                                \tag{R5}
\]
where all displayed coefficient derivatives are planar. If any coefficient varies with $\eta$, subtract (R5) at two choices of $\eta$ and shrink the $\xi$ interval to one where the leading nonzero difference does not vanish. This gives a homogeneous linear ODE of order at most two for $f(\cdot,z)$, with coefficients independent of $z$. An order-zero nonzero equation is impossible. Thus the real span of the height functions $f(\xi,\cdot)$ has dimension at most two, by expansion in the fundamental solutions of this ODE. The derivatives in $\xi$ through order two are in that same span, either by choosing an independent basis of the height functions or by finite-dimensional closure of their difference quotients on compact height subintervals. Equation (R5) implies that $\partial_z^2$ preserves this span. The characteristic polynomial on it annihilates $w$, hence does so throughout $\Omega$ by analytic continuation. The span bound extends throughout the original product patch as well, by analytic continuation of all three-by-three evaluation determinants. If relying on the span bound, it suffices to find the three independent profiles in the same analytic product chart or any product subchart. Otherwise the polynomial condition is convenient.

In the remaining case all coefficients depend only on $\xi$. Change the first coordinate to $t$ with $dt/d\xi=1/\sqrt{\mathcal A}$, so $|\nabla t|=1$. The coefficient of $f_t$ is still a function of $t$ alone by the chain rule. The integral curves of $\nabla t$ are straight because $\operatorname{Hess}(t)\nabla t=0$. Write the planar coordinates as $X'=\gamma(s)+t\,n(s)$ where $\gamma$ is a unit-speed level curve of $t$ (choose it at $t=0$), $n=\nabla t$, and use the curvature convention $n'=\varkappa(s)\gamma'$. The metric is $dt^2+J^2 ds^2$ with $J=1+t\varkappa(s)>0$ on a smaller patch. The original phase is now $\eta(s)$, with $\eta'\ne0$. The continuity equation at $z_0$ implies $\partial_s(a^2\eta'/J)=0$, whence
\[
          a=a_0(t)\sqrt{J/|\eta'|}.
\]
The coefficient of $f_t$ is $\Delta t+2\partial_t\log a=2J_t/J+2a_0'/a_0$, which must be independent of $s$. At $t=0$ this forces $\varkappa$ constant. Thus the level curves are parallel lines or concentric circles locally. In either case $w=G(t,z)Y(s)$ for real $G$ and $Y=e^{i\eta}/\sqrt{|\eta'|}$. In the equation the tangential term has coefficient $J^{-2}$ independent of $s$, and all other terms have factor $Y$, so $Y''+\mu Y=0$ for a real constant $\mu$. Also $\Im(\bar Y Y')=\operatorname{sign}\eta'$ is nonzero.

Let $K$ be the constant-speed planar translation or the infinitesimal rotation scaled to generate the coordinate $s$ on the reference curve. It is a Euclidean Killing field. Then $(K^2+\mu)w=0$ throughout $\Omega$, by analyticity. The function $\Im(\bar w K w)$ is nonzero on an open set, and constant along each connected piece of a $K$ orbit, by this equation. Every orbit through a point where the function is nonzero must stay in $\Omega$ for all times. Otherwise the explicit scalar ODE along that orbit gives a finite derivative at the first exit, whereas $w$ tends to zero there, contradicting the nonzero constant. Translation is impossible by boundedness. In the rotational case these points are dense by analyticity and the whole chamber is invariant: for each fixed rotation its image is open and contained in $\bar\Omega$, hence in $\Omega$ since a Lipschitz domain is the interior of its closure. Apply also the inverse rotation. Periodicity on the complete orbits forces a positive integral angular frequency $n$ in the ordinary angle $\theta$. On the initial patch we have precisely (R4). The coefficients of $\cos n\theta,\sin n\theta$ elsewhere are analytic on the connected open meridian projection off the axis, as follows by angular integration on compact interior circles. The projection is connected since removing a line from an open connected subset of three-space preserves path connectedness, by small perturbations of polygonal paths. Proportionality of the two coefficients to $a_1,a_2$, and reality of the remaining common factor, now extend from the patch by analyticity. This proves the dichotomy.

### 2.2. Obstruction on the whole chamber network

Assume two legal solids $A,B=RA$ with nonempty transverse intersection of their walls along a disjoint union of smooth closed seams, and assume the common exterior is connected. Use every component $Q_i$ of $B\setminus\bar A$ and its partner $RQ_i$ of $A\setminus\bar B$. Suppose candidate complex chamber solutions $w_i$ are Dirichlet, with smooth one-sided jets up to the edges, nonflat there, and that their two real components are independent. On $RQ_i$ use $w_i\circ R$. Require the jets from the two adjacent chambers to agree on every seam. These conditions are necessary for actual matching. The jets of both actual fields agree by approach from the common exterior. Nonflatness follows from zero trace on the smooth own wall and boundary strong uniqueness, as proved by the lifted energy calculation in §7 of spectrum-angular.md, or §1 of edge.md. No nonflatness of general corner modes is being taken for granted.

It is impossible to satisfy these requirements in either of the following cases.

1. **Each chamber** has a patch (R3) with at least three independent height profiles in the sense of §2.1, or with no polynomial as in its first alternative. The direction $e$ can be different in the different chambers.
2. **One chamber** has such a patch, and the chamber germs on both sides of every seam extend real analytically through each seam point. Here the extra analyticity is a hypothesis on the attempted chamber construction.

In case 1 the dichotomy puts each chamber in (R4). In case 2 start in the given chamber. Its rotational equation and separated angular form extend to the next chamber by equality of the analytic Taylor jets on the common seam. To spell this out, every seam bordering a rotational room is a circular orbit about its axis: the nonsmooth locus of its boundary is invariant, rotations preserve each connected component of that locus, and a connected compact smooth curve containing a nontrivial circular orbit is that orbit. The curve cannot lie entirely on a line. At an off-axis seam point the angular differential equation therefore holds on the analytic germ, and by equality on the next chamber's germ and continuation, throughout that chamber. The angular Wronskian cannot vanish identically there, since the two germs coincide and it does not vanish identically in the first room. The orbit argument again makes the whole next chamber rotational, about the same axis. The form (R4) is also inherited: in a neighborhood of the seam the angular factor $Y=a_1\cos n\theta+a_2\sin n\theta$ is never zero, and $w/Y$ is real with zero angular derivative by analytic continuation. These two properties continue into the next room. This propagates across successive seams.

The network used here is connected. Indeed on $\partial A$ every open component cut out by the seams is adjacent to a unique chamber on the difference side, of one of the two signs. This follows locally from the one-sided smooth wall, and along the patch by connectedness. At a seam the local transverse quadrant picture makes the two adjacent signed chambers meet along that seam. Every chamber touches an open patch of $\partial A$: if its boundary avoided $\partial A$, for a component of $B\setminus\bar A$ a path in $B$ to $A\cap B$ would be impossible. For a component of $A\setminus\bar B$ one can instead use a path in the connected $G_B$ to infinity, which must leave $A$. A boundary meeting only a seam also gives an open patch by the quadrant picture. Transversality ensures the intersections used in these arguments are ordinary open patches or seam points. A path in the connected smooth $\partial A$ crossing seams transversely gives a finite successive chain. There are finitely many compact seam components by the regular intersection and compactness. Each room is Lipschitz by the smooth open faces and transverse wedge charts. Thus case 2 propagates over the whole network. In case 1 the two axes at a shared seam must coincide by the uniqueness of the line through the center perpendicular to a circle. This too gives one common axis $L$.

Under rotations about $L$ the smooth face components of any chamber are individually preserved, since a continuous orbit within the smooth part cannot pass to another component. Consequently both entire walls are rotationally invariant around $L$, and so are the solids. The half-turn maps the seam set to itself, so $R L=L$. If the axis direction is preserved, $L$ must be the incident axis, and then $A=B$ contrary to a crossing. Otherwise $R$ reverses $L$, and $L$ meets the incident axis. Use axial coordinate $x$ about this meeting point along $L$ and place the zero of the angle so that $R$ acts as $(x,\rho,\theta)\mapsto(-x,\rho,-\theta)$. There is a seam in $x=0$: the nonempty open intersection $A\cap B$ is invariant under $R$, so a path inside $A$ between a point there with $x\ne0$ and its image meets the plane. In that plane the two solids have the same section by rotational symmetry. Boundedness and openness give an outer positive-radius boundary circle of this section belonging to both walls. It is an invariant seam by transversality.

On the $Q_i$ side at this circle the complex field has form (R4). Dividing by its nowhere-zero angular factor gives the smooth one-sided transverse jets of $F$. Some coefficient $F_{ab}$ of order $a$ in radial displacement and $b$ in axial displacement must be nonzero by nonflatness. Pairing with the reflected side requires
\[
        F_{ab}Y(\theta)=(-1)^b F_{ab}Y(-\theta).
\]
This contradicts the two independent real angular factors in (R4). This proves both claims. In particular, passing to more rooms with different local angular frequencies cannot repair this class of planar circulating constructions.

A scalar real standing state does not satisfy (R3). The proof does not infer a three-profile condition from the mere existence of two real modes. In the next test we can drop the height-rank assumption under different hypotheses.

## 3. A single chamber with a returning pair of seams, with no height-rank hypothesis

Here the local flow need not be circular and may vary across the room. This test assumes a regular nonvanishing phase gradient up to the factored faces. It does not require analytic extension through a seam.

Let $\Omega$ be one bounded connected chamber with compact smooth faces and transverse seams as above. Suppose two of its seams are $C,RC$, allowing equality. Take a complex Dirichlet mode $w$ with smooth one-sided jets and the paired condition on these seams. We assume that after dividing out the simple real defining factors of all incident faces, the residual amplitude is smooth and nowhere zero, also in the open room. Precisely, near a point on one open face write $w=h f$, near an edge write $w=h_1h_2 f$, where the $h$'s are smooth real local defining functions with nonzero independent differentials at a crossing. Require $f\ne0$ in the closed local chart. In the interior use $f=w$. The vector field
\[
                   p=\Im(\nabla f/f)
\]
is independent of the choice of real factors, is smooth on the closed room and is a local gradient. Assume
\[
                 |p|>0\quad\text{on }\bar\Omega,\qquad
                 p\cdot e=0\quad\text{for one fixed unit vector }e. \tag{R6}
\]
For the second equation it suffices to have $\Im(\bar w\partial_e w)=0$ on any nonempty interior open patch by analyticity. These regularity assumptions hold for the travelling mode (R2). We show that **the paired seam jets cannot hold** under (R6). They can already be tested using a nonzero quadratic edge coefficient and its tangential derivative. This argument does not assume that all modes through which a hypothetical matching could occur satisfy (R6).

### 3.1. Every trajectory is a simple closed planar curve

The current $j=|w|^2p$ is divergence free. On any open face use $w=h f$, divide its divergence equation by $h$ and take the limit to get $p\cdot\nabla h=0$. At a seam both tangencies persist by continuity. Thus the smooth flow of $p$ is complete on the closed chamber and preserves the interior, the faces and their transverse seam curves. For instance local defining functions have derivative along the flow bounded by a constant times their absolute value near the corresponding face, by smoothness and tangency. Each seam is itself a periodic orbit by nonvanishing. The quantity $z=e\cdot X$ is constant along the flow; all trajectories lie in parallel planes.

On the interior the flow preserves the finite measure $|w|^2\,dX$ by its divergence equation. Recurrent points are dense there. For a direct argument use the time-one map, which is invertible and preserves this measure. In any member of a countable open basis the points that never return to that member have pairwise disjoint forward iterates, hence form a null set. Removing all inverse iterates of these sets leaves points recurrent in every neighborhood, and they are dense since every nonempty interior open set has positive measure.

Each such recurrent trajectory is periodic. Extend $j$ by zero to all of space. This extension is $C^1$ since $w$ vanishes at the boundary and $p$ is smooth there, so $j$ and its first derivatives vanish. On each plane $z=\mathrm{constant}$ the planar current is divergence free and has a single real stream function on the whole plane, by integration of its closed rotated one-form. A small transverse segment through the recurrent interior point in its plane has strictly monotone stream value along it. A local flow box and recurrence bring the trajectory back to that segment at a positive time. The stream value is unchanged, so the point is the same. Uniqueness of the flow gives a simple closed curve traversed in one least period.

The lengths of these simple closed curves are uniformly bounded. A smooth field on the compact closed room with the stated local charts is Lipschitz in the ambient distance, by local smooth extensions and a finite covering. Extend its components to all of space with the same respective Lipschitz constants, for example by the infimum of value plus constant times distance. Along a periodic orbit $\Gamma$ in its positive time orientation,
\[
 \min_{\bar\Omega}|p|\ \operatorname{length}(\Gamma)
        \ \le\ \oint_\Gamma p\cdot dX
        \ \le\ C\,\operatorname{area}(\operatorname{inside}\Gamma).
\]
The upper bound follows from planar Green's theorem on the extended field, using smooth mollifications with uniformly bounded derivatives and passage to the limit. The enclosed area is bounded by that of a fixed disk containing each projection. Periods thus have a uniform upper bound. They are bounded away from zero too: for sufficiently short times the flow has displacement $t p(X)+O(t^2)$ uniformly on the compact set, with $|p|$ bounded below. By approximating any point of the closure by recurrent interior points and passing to a converging subsequence of periods, every orbit in the closure is periodic. Its traversal over a least positive period is simple by uniqueness.

### 3.2. The enclosed area determines the projected orbit

Orient the plane $e^\perp$ once. Project each orbit along $e$ and write $A(X)>0$ for the area of the bounded region enclosed by its simple projected loop. For every real polynomial $h$ on that plane use the moment
\[
              M_h(X)=\int_{\operatorname{inside}\Gamma_X}h\,dA .
\]
The time orientation of the projected loops is constant on the connected chamber and throughout its closure. In detail, suppose $X_i\to X$ in the closure. The least periods have subsequential limits in the compact interval of possible periods, and any limit is a positive multiple of the least period at $X$. If the multiple were greater than one, the uniformly converging projected loops parametrized on $[0,1]$ would have limiting winding of magnitude greater than one around a point inside the limiting loop. This is impossible for simple closed curves: choose the point strictly off the limiting curve, and use invariance of the winding under close perturbations. Hence least periods converge. Orientations are locally constant by the same argument. The areas and moments are continuous up to the boundary, also by the contour integral formula for each moment from Green's theorem.

In the interior the vector field $p$ and its flow are real analytic. The period is locally analytic as well: choose a transversal meeting the orbit through the point and solve for the return time near one period by the implicit function theorem. More explicitly one may take the moving section defined by $(X'-X)\cdot p(X)=0$ for an orbit started at $X$; at the first full return the time derivative is $|p(X)|^2$. The continuous least period is the unique root near this time. The fixed-time flow is analytic in its initial point and time on a neighborhood of the compact orbit by local analytic ODE dependence and finite composition. Contour integration now gives analytic interior area and moments.

Also $\partial_e p=0$ in the interior, since locally $p$ is a gradient with $p\cdot e=0$. Translating a compact interior orbit by a sufficiently short distance along $e$ stays inside the chamber and preserves the projected orbit. Areas and moments therefore have zero $e$ derivative. They are also invariant along $p$. In the transverse planar direction the area derivative is nonzero. To see this, vary the initial point along a short planar segment normal to the orbit. Under fixed-time transport its variation vector stays transverse to $p$, because the flow is an orientation-preserving diffeomorphism on that plane and pushes $p$ to $p$. In the normalized period parametrization the variation of the period adds only a tangent vector. The signed normal displacement of the curve has a constant strict sign around the orbit, so its integral around the curve is nonzero. This integral is the first derivative of area, by differentiating the planar area formula.

Consequently $dA\ne0$, and locally each $M_h$ is a real analytic function of $A$ alone. There is one such single-valued function on the full interior area range. Indeed along a path through the chamber choose a finite chain of overlapping such charts. Each chart gives an interval of area values. Consecutive formulas agree on an open subinterval coming from the open chart overlap. Inductively the union of intervals already joined is an interval, and the new analytic formula agrees on its entire intersection with that interval by the identity theorem. This proves equality of moments for any two interior points of equal area. The same conclusion holds for boundary points of equal area. For an interior value approximate by interior points and use continuity of the single function. At an endpoint of the area range use interior points approaching each boundary point with the **same** sequence of areas: arbitrarily small connected chart neighborhoods on the interior side yield intervals accumulating at that endpoint, and two such intervals overlap in values arbitrarily close to it. Continuity of moments then gives equality. Equal polynomial moments force equality of the two enclosed planar regions. Indeed the compactly supported characteristic measures agree by polynomial approximation on a fixed compact disk. The smooth simple Jordan domains are the interiors of their closures, so equality up to null sets suffices. This proves equality of their projected boundary curves.

### 3.3. The half-turn contradicts the oriented projections

A seam orbit is a planar closed curve that cannot lie on a line. Since both $C$ and $RC$ lie in planes normal to $e$, their relation under $R$ forces $Re=\pm e$ by uniqueness of the containing plane. The paired jets imply $p(RX)=R p(X)$ on $C$ in the present chamber notation. Indeed take real defining functions for the two walls at a point of the seam. Their pullbacks at the image differ from the two originals by interchange and multiplication by real nonvanishing functions. Equality of the jets of $w$ fixes the corresponding residual factors up to just that real multiplier, by cancellation in the ring of Taylor series. Their logarithmic imaginary gradients therefore agree under $R$. For the tangential part used here one can alternatively take the argument derivative of the leading nonzero quadratic transverse coefficient along the curve; a real change of frame contributes no phase derivative.

If $Re=-e$, $R$ reverses orientation on the projected plane, and carries the forward orbit on $C$ to the forward orbit on $RC$ by this jet relation. This contradicts the constant time orientation of all projected orbits. If $Re=e$, the two seams have identical heights and the same projected area. Section 3.2 forces them to coincide as curves. A half-turn preserving the plane orientation would then preserve the geometric orientation of this simple closed planar curve, since it maps its bounded region to itself. But the ordered wall normals give a nonvanishing tangent $\nu_A\times\nu_B$ on the seam, and $R$ interchanges those normals, reversing the induced orientation. This is impossible. The same reasoning with the normals shows more generally that an invariant transverse seam alone cannot carry an everywhere nonzero compatible tangent phase current if the half-turn reverses the seam orientation.

This finishes the single-chamber test. Its proof used the true compact room, both phases and the paired jets; a net flux through a separating cut was never required.

## 4. Scope of the failed return construction

The explicit return in §1 has the desired travelling real pair in the same exact eigenspace. Its symmetry loses one dimension already in the quadratic seam term. Section 2 prevents replacing such a construction by arbitrary planar flow lines while retaining the indicated independent profiles across the network. Section 3 also handles the two-seam return with only a regular planar phase, including shapes without a prescribed angular separation. None of these arguments excludes general nonplanar return trajectories, and the hypotheses on nonvanishing and chamber geometry in §3 must not be transferred to a vortex, a current stagnation set or hidden common fluid without proof. Even a construction satisfying every chamber jet would still have to realize the actual pure incident pressure on the physical walls. No such pressure match or classification of all legal CB materials has been obtained here.

## 5. Circular currents without a common plane or a common axis

We now let the proposed return be genuinely three-dimensional. Its circles can change their planes, normals, centers and radii. There is no global angular-coordinate hypothesis. The conclusion is stronger than the planar test of §2 for circular trajectories.

**Circular-arc rigidity.** Let $\Omega$ be any connected bounded Lipschitz room, and let $w\in H^1_0(\Omega;\mathbb C)\cap C(\bar\Omega)$ solve $(\Delta+k^2)w=0$ there, $k>0$. Suppose on a nonempty open interior patch $w\ne0$, $J_w\ne0$, and the trajectories of $J_w$ in that patch are open arcs of Euclidean circles of positive finite radii. Then the room is a body of revolution and the field has form (R4) about one fixed line. In particular the proposed arcs cannot change plane normals or transverse centers. No hypothesis of three independent height profiles, a full circle already in the fluid, absence of critical points elsewhere, or an extension through a wall is needed.

For a network with the regular transverse exposed geometry and nonflat compatible chamber jets of §2.2, the same contradiction therefore holds if every chamber has a patch of circular trajectories. Under the analytic continuation hypothesis of case 2 of that section, a single such chamber is enough. Neither assertion limits the multiplicities. This tests the mechanism of winding (34) around moving circular or Hopf-type paths; it does not classify arbitrary space curves.

### 5.1. Normal coordinates for the trajectories

Consider a simply connected flow box in the indicated patch. The phase gradient $\nabla\psi=\Im(\nabla w/w)$ is analytic and nonzero there. Choose labels $q=(q^1,q^2)$ for the trajectories and a common real parameter $t$ on them for which $\psi=\eta(t)$ with $\eta'\ne0$. The coordinate surfaces $t=\mathrm{constant}$ are orthogonal to the trajectories. The circles may be written
\[
   X=C(q)+r(q)u,\qquad
   u=A(q)\cos\theta+B(q)\sin\theta,\qquad
   T=-A(q)\sin\theta+B(q)\cos\theta,\quad N=A\times B ,
                                                                    \tag{R7}
\]
where $A,B,N$ are orthonormal and $\theta=\theta(q,t)$. The center, radius and normal are analytic in the labels: take a short transverse analytic section, use the unit tangent and its nonzero curvature vector there to recover the osculating circle, and use the fact that the trajectory is its arc. Choose a local analytic frame. Take $t$ to be the ordinary angle on one reference trajectory, and choose orientation so that $\theta_t>0$ nearby. The scale of the $t$ coordinate is $h=r\theta_t$.

In the next computations $d$ is the differential in the two labels at fixed $t$. Put
\[
\begin{split}
 P&=A\cdot dC/r,\quad Q=B\cdot dC/r,\quad G=N\cdot dC/r,\quad K=dr/r,\\
 U&=A\cdot dN,\qquad V=B\cdot dN,\qquad \omega=B\cdot dA .
\end{split}
\]
These are real one-forms. From $dX\cdot T=0$ we obtain
\[
 \begin{split}
 d\theta&=-\omega+P\sin\theta-Q\cos\theta,\\
 dX/r&=(K+P\cos\theta+Q\sin\theta)u+
                    (G-U\cos\theta-V\sin\theta)N .                    \tag{R8}
 \end{split}
\]
We will use the identities
\[
       U\wedge V+P\wedge Q=0,\qquad
       U\wedge G+K\wedge P=0,\qquad V\wedge G+K\wedge Q=0 .              \tag{R9}
\]
Indeed $dA=B\omega-NU,\ dB=-A\omega-NV,\ dN=AU+BV$ imply $d\omega=-U\wedge V$. Applying $d$ again to the angle in (R8) gives $d\omega=P\wedge Q$, $dP+Q\wedge\omega=0$, $dQ-P\wedge\omega=0$ by the independence of $1,\cos\theta,\sin\theta$. Differentiating the definitions of $P,Q$ now gives the last two identities.

Write $g_{ij}=\partial_i X\cdot\partial_j X$ for the transverse metric, $J=\sqrt{\det g}$ and $g^{ij}$ for its inverse. The positive area scale $J$ is, up to a fixed sign, the determinant of the two component rows in the second formula (R8), multiplied by $r^2$. Locally $J,h>0$. From conservation of $|w|^2\nabla\psi$ we have
\[
   \partial_t(J|w|^2\eta'/h)=0,\qquad
   w=F(q)\sqrt{h/J}\,Y(t),\qquad
   Y(t)=e^{i\eta(t)}/\sqrt{|\eta'(t)|},\quad F>0 .                     \tag{R10}
\]
A nonzero constant or a sign can be absorbed in the factors. In particular $\Im(\bar Y Y')=\operatorname{sign}\eta'$. The scalar potential $Y''/Y$ is real on the reference arc.

### 5.2. A common rational potential

Let $z=e^{it}$, $\chi=e^{i\theta}$. For fixed labels $\chi$ is fractional linear in $z$, since
\[
 d\chi=-i\omega\chi+\tfrac12 P(\chi^2-1)-\tfrac i2 Q(\chi^2+1).
\]
Indeed along a label path this Riccati equation is the equation of a ratio of two components of a linear system, with initial ratio $z$ and invertible fundamental matrix. This proves the assertion locally in labels and as an identity on the initial arc. The derivatives with respect to labels are rational too, as is $\theta_t=z\chi_z/\chi$. No complex continuation of the physical region is required.

Put $B_0=F\sqrt{h/J}$ for the real factor in (R10). Substitution in the Helmholtz equation gives
\[
 \frac{Y''}Y
   =-h^2\left\{ k^2+
       \frac{\partial_t((J/h)\partial_t B_0)
                    +\partial_i(hJg^{ij}\partial_j B_0)}
            {hJ B_0}\right\},                                      \tag{R11}
\]
summing over the two labels. The coefficient of $Y'$ vanishes by $2(B_0)_t/B_0=\partial_t\log(h/J)$. For each fixed $q$ the right side is rational in $z$. Indeed $J$ can be used with the local fixed determinant sign just described; all divided derivatives of $B_0$ are rational by logarithmic differentiation. The real arc is common to nearby labels, so these rational functions are identical. In particular there is one **fixed finite set of poles** in the complex $z$ sphere for this whole local family. We will compare that fixed set with candidates for poles that move with $q$. This step never assumes an analytic extension of the unknown phase to those poles.

## 6. A circle center moving in its own plane

Suppose first that $P,Q$ are not both zero on a small open set (shrink to where that holds pointwise). The zero $z_*(q)$ of the fractional linear map $\chi$ moves: at a zero the differential at fixed $z$ is $-(P+iQ)/2$. Passing to a smaller open set we may assume $z_*$ finite and nonzero and outside any given fixed finite set of exceptional points. In particular we avoid the poles in (R11). Since $\chi$ is fractional linear and locally nonconstant in $z$, its zero is simple. There $u$ and $h$ have simple poles.

### 6.1. The first obstruction at a moving pole

If
\[
                         (P+iQ)\wedge(U+iV)\ne0,                     \tag{R12}
\]
then the area determinant $J$ has a double pole at $z_*$, by (R8), since the leading parts of $\cos\theta,\sin\theta$ are $1/(2\chi),i/(2\chi)$. This is impossible. To see the obstruction without an apparent cancellation of singular derivatives, invert in a unit sphere centered at a generic real point $C_*$ away from the flow box. Write
\[
         \ell_*=\frac1{(X-C_*)\cdot(X-C_*)},\qquad
         \widehat X=\ell_*(X-C_*).
\]
The scalar product is its bilinear algebraic expression when using the rational parameter. Its denominator is
\[
         |C-C_*|^2+r^2+2r(C-C_*)\cdot u .
\]
Choose $C_*$ with nonzero projection of $C-C_*$ into the circle plane at the label of interest. The denominator has a simple pole there, so $\ell_*$ has a simple zero. The inverted position is regular at that point, jointly in a neighborhood in the labels and the complex parameter, by multiplying numerator and denominator by $\chi$. The new metric has $\widehat h=\ell_* h$, $\widehat J=\ell_*^2J$ on the real arc. At $z_*$ both are regular and nonzero under (R12), and the inverse transverse metric and all needed derivatives are regular there. Indeed the metric entries come from the regular inverted position and their determinant is $\widehat J^2$.

On the real chart the Kelvin field $\widehat w=\ell_*^{-1/2}w$ satisfies
\[
              (\Delta_{\widehat X}+k^2\ell_*^{-2})\widehat w=0 .
\]
For verification, writing $y=\widehat X$, this is the identity $\Delta_y(|y|^{-1}w(C_*+y/|y|^2))=|y|^{-5}(\Delta_X w)(C_*+y/|y|^2)$ from differentiation. Also $\widehat w=F\sqrt{\widehat h/\widehat J}\,Y$. Consequently (R11) in the new real chart represents the same rational $Y''/Y$, now with potential $k^2\ell_*^{-2}$. Its derivative terms are regular at $z_*$, but its potential has a genuine double pole since $k>0$. This contradicts the choice of $z_*$. Condition (R12) is open, so avoiding its contradiction requires that the wedge in (R12) vanish identically on the moving patch.

### 6.2. Reduction of the degenerate congruence to straight generators

If that complex wedge vanishes then $U+iV=\Lambda(P+iQ)$ for a scalar complex function $\Lambda$. Thus $U\wedge V=|\Lambda|^2P\wedge Q$, and (R9) implies $P\wedge Q=0$. Rotate the real moving frame to arrange $Q=0,\ P\ne0$. Write $U=\lambda P,\ V=\mu P$. The forms $G$ and $P$ must be independent, since if $G$ were a multiple of $P$ then (R9) would also make $K$ a multiple of $P$, giving $J=0$ in the real chart. Now (R9) gives $\mu=0$. It also follows from $dP+Q\wedge\omega=0$ that $P=ds$ locally, and $dQ-P\wedge\omega=0$ gives $\omega=\nu\,ds$. The frame is constant along $s=\mathrm{constant}$, with $N'=\lambda A$, so $\lambda,\nu$ depend only on $s$.

Use a second label $v$ measuring distance along the direction $N(s)$ on each $s=\mathrm{constant}$ line of centers, since $dC=r A ds+rN G$. The independence just proved makes this a regular coordinate. By shifting $v$ by a function of $s$ we arrange
\[
     C=C_0(s)+v N(s),\quad C_0'=r_0(s)A(s),\quad
     r=r_0(s)+\lambda(s)v,\qquad
     \theta_v=0,\quad \theta_s=\sin\theta-\nu(s).                        \tag{R13}
\]
In fact the shift removes the $N$ component of $C_0'$, the $A$ component at fixed $v$ is $r=C_0'\cdot A+v\lambda$, and the angle equations are (R8). Thus $X_v=N+\lambda u$ is a straight generator. Denote $D=1+\lambda^2$. The metric entries and scales are
\[
 \begin{split}
    X_s&=(r_s+r\cos\theta)u-r\lambda\cos\theta\,N,\\
    g_{vv}&=D,\qquad g_{sv}=\lambda r_s,\qquad
    J=|r_s+D r\cos\theta|,\qquad h=r\theta_t,\\
    g^{ss}&=D/J^2,\qquad g^{sv}=-\lambda r_s/J^2,\qquad
    g^{vv}=1/D+\lambda^2r_s^2/(D J^2).
 \end{split}                                                        \tag{R14}
\]
In all pole calculations $J$ means its signed analytic expression made positive on the actual chart.

### 6.3. The exact radial equation on the generators

At a moving zero $z_*(s)$ of $\chi$, now independent of $v$, both $J,h$ have simple poles with nonzero coefficients by (R14). Their ratio is regular and nonzero jointly, including under $s$ differentiation at fixed $z$ because the same moving pole cancels in the ratio. Hence $B_0$ has regular nonzero local square-root factor and all its divided derivatives are regular. In the braces of (R11), the term with $\partial_t$ tends to zero since $J/h$ is regular and $1/(hJ)$ has a double zero. All the $J^{-2}$ pieces of the inverse metric in (R14) give zero there as well: inside the derivatives the product $hJ/J^2=h/J$ is regular. The surviving $1/D$ term gives
\[
    \frac{1}{D}\left(\frac{F_{vv}}{F}+
                  \frac{2\lambda}{r}\frac{F_v}{F}\right)
\]
because $h/J$ at the pole is independent of $v$ and $\partial_v\log(hJ)$ tends to $2\lambda/r$. The common $Y''/Y$ is regular there, so the braces must vanish. We have proved
\[
                 F_{vv}+\frac{2\lambda}{r}F_v+Dk^2 F=0 .             \tag{R15}
\]
The argument holds for all labels avoiding the finite set of exceptional pole positions and hence locally on the moving patch. In particular $P_0=rF$ solves $(P_0)_{vv}+Dk^2P_0=0$ and has a real analytic continuation in the variable $v$ to any finite value. This is a scalar ODE identity for the factor, without any assumption about the continuation of the chamber field.

If $\lambda=0$ identically on a patch then $N$ is constant and $J,h$ do not depend on $v$. Equations (R13)–(R15) give $(\partial_N^2+k^2)w=0$ there, hence throughout the chamber by analyticity. The transverse planar Laplacian of $w$ vanishes. Every planar slice component is bounded with zero boundary values, forcing zero by the maximum principle. We can therefore restrict to an open patch with $\lambda\ne0$.

### 6.4. Collapse onto a point or a curve

Put $v_0(s)=-r_0(s)/\lambda(s)$ and $C_1=C_0+v_0 N$. Then $C_1'=v_0'N$, and at fixed $s,t$
\[
        X=C_1(s)+r\big(N(s)/\lambda(s)+u(s,t)\big).
\]
If $v_0$ is constant on a patch, $C_1$ is a single point, $r=\lambda(v-v_0)$, and $J=|r_s+D r\cos\theta|$ is proportional to $|v-v_0|$. Thus $h/J$ depends only on $s,t$. The radius about $C_1$ is $\rho=\sqrt D\,|v-v_0|$, so (R15) gives $(\partial_\rho^2+k^2)(\rho w)=0$ on the patch. The spherical Laplacian about $C_1$ annihilates $w$ by the full equation, and does so throughout the chamber by analyticity (it is the sum of squares of rotational derivatives). On every sphere, each proper open slice component has zero boundary values and thus zero harmonic field. On a full sphere the field must be constant. This follows by the maximum principle for each real component on the compact sphere, using continuity on the closure. Both possibilities contradict the nonzero local current tangent to circles of fixed radius about $C_1$.

Otherwise take a patch with $v_0'\ne0$. Then
\[
                 r_s(s,v_0(s))=-\lambda v_0'\ne0 .
\]
In the coordinates $(s,r,\theta)$ use the actual angular variable $\theta$ as one of the coordinates instead of $t$, and write
\[
    \mathcal Y(s,\theta)=
            \sqrt{\theta_t(s,t)}\,Y(t)\big|_{t=t(s,\theta)} .
\]
Its angular Wronskian satisfies $\Im(\overline{\mathcal Y}\,\partial_\theta\mathcal Y)=\Im(\bar Y Y')\ne0$. The separated expression in (R10) now reads
\[
        w=\frac{P_0(s,v_0+r/\lambda)}{\sqrt r\,\sqrt J}
                              \mathcal Y(s,\theta).                    \tag{R16}
\]
We examine the equation of this expression as $r\to0$ for the local angle interval. This need not be a limit inside the physical chamber. To justify it, multiply the equation by $\sqrt r\sqrt J$. The resulting coefficients from differentiating those roots are rational in $r$ for fixed $s,\theta$, as are the metric and inverse metric and the logarithmic derivatives of their volume density. Here $J$ means the locally signed version of $r_s+D r\cos\theta$, affine in $r$ after substituting $v=v_0+r/\lambda$. The function $P_0$ and its fixed-order $s$ derivatives are entire in $r$ by the elementary sine and cosine solution of its generator ODE. Thus the multiplied identity extends as a meromorphic identity in $r$, justifying the coefficient comparison at zero even if the volume density vanishes somewhere in between.

Specifically, from $X=C_1+r(N/\lambda+u)$ one has
\[
   X_s=v_0' N+O(r),\quad X_r=N/\lambda+u,\quad X_\theta=rT.
\]
The volume density is $r(|v_0'|+O(r))$ for small positive $r$. The inverse metric has
\[
   g^{rr}=1+O(r),\qquad g^{\theta\theta}=r^{-2}+O(1),\qquad
   g^{r\theta},g^{s\theta},g^{sr},g^{ss}=O(1).
\]
For these estimates note $X_s\cdot X_\theta=O(r^2)$ and $X_r\cdot X_\theta=0$. The limiting $(s,r)$ block has determinant $(v_0')^2$ and upper left entry $(v_0')^2$. Consequently the indicial terms on $r^\nu f(s,\theta)$ at order $r^{\nu-2}$ are exactly $(\nu^2+\partial_\theta^2)f$, as follows by differentiating the volume-density formula for the Laplacian. In (R16), $J$ has a nonzero limit independent of $\theta$. On a smaller patch the exponent is either $\nu=-1/2$, if $P_0(s,v_0)$ is nonzero there, or $\nu=1/2$ if it vanishes identically there, since in the latter case its first generator derivative is nonzero by ODE uniqueness. In both cases the leading angular coefficient is a nonzero factor depending on $s$ times $\mathcal Y$. The indicial identity therefore forces
\[
                    \mathcal Y_{\theta\theta}+\tfrac14\mathcal Y=0 . \tag{R17}
\]

On any actual circle through the initial patch, the angle dependence of (R16) is the quotient of a nonzero complex half-frequency sine/cosine combination by $\sqrt{|r_s+D r\cos\theta|}$ times a constant. The numerator never vanishes at a real angle because its Wronskian is nonzero. This expression continues by real analyticity along the connected part of that circle in the chamber while the denominator is nonzero. A zero of the denominator before or at exit would give unbounded magnitude, impossible by continuity on the compact closure. An exit with denominator nonzero is impossible by the zero boundary trace. Thus the circle is traversed through a full turn with no zero of the denominator. The denominator returns to its positive value, but the numerator changes sign by (R17), impossible for the single-valued field. This rules out the full moving-center case in §6.

## 7. No in-plane motion of the centers

We are left with $P=Q=0$ locally. Equation (R8) says that changes in the angle with the labels are frame rotations alone. By $d\omega=0$ we may rotate the frame locally to make $\omega=0$, taking $t=\theta$ after choosing the common phase parametrization again. Then $h=r$ and $Y''/Y$ is rational in $e^{i\theta}$ as before. The following two cases exhaust the local alternatives, after shrinking the patch if needed.

### 7.1. One fixed center for all circles

If $C$ is constant, (R9) gives $U\wedge V=0$ and regularity of the real chart requires $dr$ independent of a nonzero component of $dN$. Thus we can use $r,s$ as labels, with $N$ a regular unit-speed curve parametrized by $s$ on the unit sphere. Indeed the rank of $dN$ is one and its kernel is transverse to the levels of $r$. In the parallel frame $N'=\cos\sigma(s)\,A+\sin\sigma(s)\,B$, and the metric is
\[
             dr^2+r^2\cos^2(\theta-\sigma(s))\,ds^2+r^2d\theta^2 .
\]
The current identity (R10) gives
\[
         \Im(\bar w\,\partial_\theta w)
                       =\pm\frac{F(r,s)^2}{|\cos(\theta-\sigma(s))|}.
\]
One must exclude an apparent escape by approaching a focal angle where the chart degenerates. For fixed labels the ODE for $Y$ furnished by (R11) has real analytic coefficients on the whole interval between the two nearest zeros of the cosine, by the displayed metric and (R10). Its solution extends on that interval with nonzero constant Wronskian. Thus along the corresponding circle $w$ continues by the formula up to either focal angle, since any earlier exit would have nonzero value on the boundary. For a small compact rectangle of $r,s$ labels inside the patch the current bound gives
\[
           |\partial_\theta w|\ \ge\ c/|\cos(\theta-\sigma(s))|
\]
throughout those intervals, using the global bound on $|w|$ and $F$ bounded below on the label rectangle.

There is a way to finish without any assumption of global injectivity of the focal coordinate chart. First, $\sigma$ must be constant. In fact set $E=r\cos(\theta-\sigma(s))$ and work with its fixed sign on the original patch. In the metric $dr^2+E^2 ds^2+r^2d\theta^2$ the highest negative power of $E$ in $\Delta B_0/B_0$ at an angular simple zero of $E$ is
\[
                         \frac{5 E_s^2}{4E^4}.                       \tag{R18}
\]
Here $B_0$ is a smooth nonzero factor in $s,r$ times $|E|^{-1/2}$ in its angular dependence. Indeed the $s$ term of the operator is $E^{-2}(\partial_s^2-(E_s/E)\partial_s)$, giving the coefficients $3/4+1/2$. The $r,\theta$ terms have poles of order at most two. If $\sigma'$ were nonzero on an interval, these zeros would move with $s$ and $E_s$ would be nonzero there, contradicting the fixed pole set of (R11). Thus $\sigma$ is constant. Equivalently the normal curve is a great-circle arc: $N''=-N$ by the parallel-frame equations. The vector $-\sin\sigma A+\cos\sigma B$ is fixed, and $\cos\sigma A+\sin\sigma B=N'$ moves along a unit circle. Varying $\theta$ between consecutive focal angles and $s$ in a short interval is now an injective spherical chart, since
\[
         u=\cos(\theta-\sigma)N'+
                   \sin(\theta-\sigma)(-\sin\sigma A+\cos\sigma B)
\]
with fixed sign of the cosine. Its volume element is $r^2|\cos(\theta-\sigma)|\,dr\,ds\,d\theta$. The displayed lower bound for the angular derivative makes $\int r^{-2}|\partial_\theta w|^2\,dX$ infinite over this subregion. This contradicts finite energy.

### 7.2. Tubes about a space curve

If $dC\ne0$, then $dC=rNG$ and (R9) gives $U\wedge G=V\wedge G=0$. Thus locally $C$ is a centerline parametrized by arclength $s$, with $C'=N$. Use the radius $r$ and $s$ as labels, independent by the nonzero real area determinant. In the parallel frame write $N'=\kappa_1 A+\kappa_2 B$, so $A'=-\kappa_1N$, $B'=-\kappa_2 N$. The full metric is
\[
       dr^2+J_0^2 ds^2+r^2d\theta^2,\qquad
       J_0=1-r(\kappa_1\cos\theta+\kappa_2\sin\theta).
\]
No planarity or torsion restriction has been placed on the centerline. The phase and amplitude have the form
\[
                   w=|J_0|^{-1/2}F_0(r,s)Y(\theta)
\]
by (R10), with a real nonzero $F_0$. On any open interval of nonzero curvature the two zeros of $J_0$ in the complex angular parameter are distinct for all but $r^2(\kappa_1^2+\kappa_2^2)=1$. For fixed $s$ each zero varies with $r$. The same computation as (R18) forces $(J_0)_s=0$ at both zeros: choose $r$ avoiding the finite pole set of the common rational potential and the double root. The two vectors $(\cos\theta,\sin\theta)$ at those roots are linearly independent over $\mathbb C$, since their projections onto the curvature vector both equal $1/r$ and their perpendicular components are nonzero opposites. Hence $\kappa_1'=\kappa_2'=0$. It suffices to consider one open interval of nonzero curvature if there is any, or else a straight interval.

In the nonzero case write $\kappa=(\kappa_1^2+\kappa_2^2)^{1/2}$. The centerline is a circle by the frame equations, since $C+N'/\kappa^2$ is constant and $N''=-\kappa^2 N$. The field equation after conjugation by $\sqrt{|J_0|}$ is
\[
  (F_{0,rr}+r^{-1}F_{0,r}+k^2F_0)Y
      +r^{-2}F_0Y''+J_0^{-2}(F_{0,ss}+\kappa^2F_0/4)Y=0 .             \tag{R19}
\]
Indeed $J_0$ is affine in the two transverse Cartesian coordinates $(r\cos\theta,r\sin\theta)$, with gradient of length $\kappa$, and is independent of $s$. Its transverse conjugation contributes $\kappa^2/(4J_0^2)$. Comparing the moving poles in (R19) once again gives $F_{0,ss}+\kappa^2 F_0/4=0$ for a dense set of the radii, hence on the patch. The derivative $\partial_s$ at fixed $r,\theta$ is $\kappa$ times an ordinary infinitesimal rotation $L$ about the centerline circle's axis, with a choice of orientation, since the entire parallel frame rotates with the centerline. Thus
\[
                            (L^2+1/4)w=0                            \tag{R20}
\]
in the whole room by interior analyticity.

At any off-axis point with $w\ne0$ the connected part of its circular $L$ orbit inside the room is either the full circle or an interval of angular length at most $2\pi$. If it has endpoints the field vanishes there by continuity. A nonzero solution of (R20) with two zero endpoint values requires angular distance at least $2\pi$ between them. Therefore the entire orbit is in the closure, even when a single point was missing. Such points with $w\ne0$ off the axis are dense, and the open-image argument in §2.1 makes the chamber rotation invariant. On a full circle every solution of (R20) is antiperiodic under one turn, forcing zero. This contradicts the open initial patch.

In the straight case $J_0=1$, so (R19) with $\kappa=0$ shows $Y''/Y$ constant, real and independent of the labels. The angular Wronskian is nonzero. The same orbital continuation proof as in §2.1 gives a rotational room and the form (R4). This completes the circular-arc rigidity proof.

### 7.3. What is excluded

The moving-pole argument and the bounded-room contradiction apply before a physical comparison at infinity. They allow the trajectory circles to be linked, to have no common reference plane, and to be given only as arcs on an interior patch. The conservation law and Helmholtz equation are both necessary in the argument. Merely writing a nonplanar foliation by circles would not establish (R10) or (R11). For the half-turn application one must still meet the network or paired-seam hypotheses in §2.2 to pass from a chamber restriction to an exclusion of the candidate. General closed trajectories of varying curvature along each orbit are not addressed by this circular test.

## 8. Noncircular closed profiles transported along an arbitrary space curve

This last test changes the shape of **each** orbit, as well as the geometry of the centerline. The circular-arc assumption of §5 is not made. Instead we use a common conformal parametrization of the planar profiles, transported by a parallel normal frame. This includes noncircular ellipses, and the conformal map need not have a finite angular series. There is no torsion or curvature bound on the smooth centerline.

**Claim.** Use the bounded Dirichlet chamber and complex field of §5. Suppose there is an interior open tube given by
\[
  X(s,t,\theta)=C(s)+p_1(t,\theta)A(s)+p_2(t,\theta)B(s),
  \qquad p_1+i p_2=f(t+i\theta),                                      \tag{R21}
\]
where $s,t$ range in open intervals, $\theta\bmod 2\pi$ ranges over the full circle, $C$ has unit speed and $A,B$ form a parallel orthonormal normal frame. Explicitly $N=C'$, $N'=\kappa_1 A+\kappa_2 B$ and $A'=-\kappa_1 N,\ B'=-\kappa_2 N$. The map $f$ is holomorphic on the parameter cylinder, injective there and with $f'\ne0$. The tube coordinates are regular and embedded on the indicated set. Suppose the current is nonzero there and runs along the $\theta$ curves. Then the centerline is straight on this chart, the profiles are circles, and the room has form (R4) in the sense of §2. In particular a nonplanar bend of this kind does not give two compatible states. The proof uses the exact Helmholtz equation at $k>0$.

For a concrete noncircular attempted bend, take any smooth nonstraight centerline arc and parallel frame, and
\[
          f(t+i\theta)=a e^{t+i\theta}+b e^{-t-i\theta},
                  \qquad a>b>0,\quad 0<t<1 .
\]
These are nested ellipses with semiaxes $a e^t\pm b e^{-t}$, injective with nonzero derivative because $a e^t>b e^{-t}$. Small fixed $a$ and a compact subarc with an embedded tubular neighborhood make the chart regular. Rotations of the normal planes along the centerline are built in. The result rules out the proposed two-phase flow on this entire tube no matter how the rest of the chamber is constructed. General longitudinal drift of the phase across these profile curves is a different mechanism.

### 8.1. The longitudinal terms live in a two-dimensional function space

Put $\boldsymbol\kappa=(\kappa_1,\kappa_2)$, $p=(p_1,p_2)$, $D=|f'|^2$ and $J=1-\boldsymbol\kappa(s)\cdot p$. The metric is $J^2ds^2+D(dt^2+d\theta^2)$, with $J$ of fixed nonzero sign in the tube. By the phase-direction assumption, the pointwise unit complex phase depends only on $\theta$ on this chart. A local real argument $\eta(\theta)$ has nonzero derivative. No single-valued argument is required over a full turn. Conservation of current gives $\partial_\theta(|J|\,|w|^2 \eta')=0$, hence
\[
       w=|J|^{-1/2}F(s,t)Y(\theta),\quad F>0,\qquad
       Y=e^{i\eta}/\sqrt{|\eta'|}.
\]
Thus $Y$ is periodic and $\Im(\bar Y Y')=\pm1$. By direct substitution,
\[
     \frac{Y''}Y+\frac{F_{tt}}F+k^2D+D\mathcal R(s,t;p)=0,              \tag{R22}
\]
where, holding the variable $p$ fixed in the $s$ derivatives,
\[
 \mathcal R(s,t;p)=
   \frac{F_{ss}/F+|\boldsymbol\kappa|^2/4}{J^2}
      -\frac{2(F_s/F)J_s+J_{ss}/2}{J^3}
      +\frac{5J_s^2}{4J^4}.                                           \tag{R23}
\]
Indeed in the transverse directions the conjugation gives the additional potential $|\boldsymbol\kappa|^2/(4J^2)$, since $J$ is affine in the Euclidean planar coordinates $p$. In the axial direction the unweighted operator $J^{-2}\partial_s^2-J_sJ^{-3}\partial_s$ acting on $|J|^{-1/2}F$ gives the other three contributions. In particular the numerator of order four in the pole cannot be dropped by taking a slowly varying centerline.

For fixed $t$ the functions of $\theta$
\[
                    \mathcal R,\ \partial_s\mathcal R,\
                         \partial_s^2\mathcal R
\]
all lie in the span of $k^2+(Y''/Y)/D$ and $1/D$ by (R22); the latter two functions are independent of $s$. This supplies an exact linear dependence for each fixed $s,t$, including any degeneracy of that span.

### 8.2. Varying curvature is impossible

Suppose on a subinterval $\boldsymbol\kappa\ne0$ and $\boldsymbol\kappa'\ne0$ as vectors. Such a subinterval exists for any nonconstant curvature vector. Consider the complex affine line
\[
                \mathcal L_s=\{p\in\mathbb C^2:
                              \boldsymbol\kappa(s)\cdot p=1\}.
\]
The coefficients in (R23) at fixed $s,t$ define rational functions in the two independent planar variables $p$. In a nontrivial linear dependence from §8.1 let $j\in\{0,1,2\}$ be the greatest order of $s$ derivative with nonzero coefficient. Multiplying by $J^{4+j}$ gives a polynomial vanishing on the actual curve $p(t,\theta)$. Its restriction to $\mathcal L_s$ is a nonzero constant times
\[
                         (\boldsymbol\kappa'\cdot p)^{2+j}.            \tag{R24}
\]
Indeed only the last term of (R23) contributes there, with each differentiation of its denominator increasing the pole order by one and giving a nonzero factor. This restriction is not identically zero on the line because the line does not pass through the origin and $\boldsymbol\kappa'\ne0$.

For each fixed $t$, one nonzero polynomial relation just found makes the whole real analytic profile lie on an irreducible complex algebraic curve $P_t(p)=0$. To see this, factor the polynomial; a finite product of analytic functions of $\theta$ identically zero on an interval has an identically zero factor. The factor cannot be linear because a simple closed planar curve cannot lie in a line. Every other polynomial vanishing on the profile is divisible by that factor. Here we use only the elementary fact that two coprime polynomials in two variables have finitely many common points: eliminate one variable via the polynomial Euclidean algorithm over the rational function field in the other variable, and clear denominators to get a nonzero single-variable polynomial in the ideal. At each candidate value the two specialized polynomials cannot both vanish identically, since that would give a common linear factor. Thus (R24) gives, for **every** $s$ on this subinterval,
\[
        P_t(p)=0,\quad p\in\mathcal L_s
                    \quad\Longrightarrow\quad \boldsymbol\kappa'\cdot p=0.
                                                                        \tag{R25}
\]

We give all three geometric cases of this restriction.

* If the direction of $\boldsymbol\kappa$ is fixed on an interval, the lines are parallel and sweep an interval of intercepts. The polynomial $P_t$ depends on the coordinate along those lines, since otherwise its irreducibility over $\mathbb C$ would give a linear polynomial. Except at finitely many intercepts its restriction has positive degree, hence a complex root. At that root $\boldsymbol\kappa'\cdot p\ne0$ since $\boldsymbol\kappa'$ is a nonzero multiple of $\boldsymbol\kappa$. This contradicts (R25).
* Otherwise restrict to an interval where $\boldsymbol\kappa,\boldsymbol\kappa'$ are linearly independent and the direction is injective. The point $p_*(s)$ solving $\boldsymbol\kappa\cdot p=1,\ \boldsymbol\kappa'\cdot p=0$ is unique. On all but finitely many of these lines the restriction of $P_t$ has degree precisely $d_t=\deg P_t\ge2$, because its highest homogeneous part has only finitely many zero directions. If $p_*(s)$ is constant on that interval, all roots along each of the generic lines must be at that single point. Expanding about the point, all homogeneous parts of degrees below $d_t$ vanish in infinitely many directions and hence vanish identically. The resulting homogeneous binary polynomial factors into linear factors over $\mathbb C$, contrary to irreducibility.
* If $p_*(s)$ is nonconstant, (R25) implies $P_t(p_*(s))=0$ for all generic lines and hence by continuity for every $s$ on the interval. This holds for each $t$. The moving points give infinitely many common zeros of all $P_t$, so by the coprimality argument these irreducible polynomials agree up to scalar. One nonzero polynomial would vanish on the open planar image of the annular chart, impossible.

This proves that $\boldsymbol\kappa$ is constant. In particular a genuinely twisting centerline in the parallel frame cannot carry the proposed current, even for a nonalgebraic profile. The two possibilities left for the centerline are a straight line and a round circle.

### 8.3. Separation for constant curvature

Set $\kappa=|\boldsymbol\kappa|$. Now (R22) reduces to
\[
      \frac{Y''}Y+\frac{F_{tt}}F + k^2D
             +\frac{D}{J^2}\left(\frac{F_{ss}}F+\frac{\kappa^2}4\right)=0 .
                                                                        \tag{R26}
\]
Call a function of $t,\theta$ additive if it is the sum of a function of $t$ and a function of $\theta$. Suppose first that $D/J^2$ varies with $\theta$ at some $t$. Restrict to a $t$ interval on which this variation persists. Differentiating in $s$ in (R26) gives
\[
                     F_{ss}=a(t)F,\qquad F_{tt}=b(t)F.
\]
Commuting the two derivatives gives $a''F+2a'F_t=0$. If $a'$ were nonzero on a subinterval this would make $F_t/F$ a function of $t$ alone and $F$ a product of separate factors there. Then $F_{ss}/F$ would be constant, a contradiction. Thus $a$ is a real constant. Consequently
\[
                       D\left(k^2+\frac{a+\kappa^2/4}{J^2}\right)
                        \quad\text{is additive}.                      \tag{R27}
\]
If $\kappa>0$ and $a+\kappa^2/4=0$, the centerline is circular, $\partial_s=\kappa L$ for an angular generator $L$, and (R20) holds locally. Section 7.2 has already shown this impossible in the entire bounded chamber. If $\kappa=0$ and $a+k^2=0$, the transverse plane Laplacian annihilates $w$ on a patch and hence everywhere. As in §6.3 the planar maximum principle forces zero, again impossible.

In the other case, $D/J^2$ is independent of $\theta$ throughout the chart. Then $k^2D$ is additive by (R26). If $\kappa>0$, we may add any constant multiple of $D/J^2$ to this additive function, in particular a nonzero one. If $\kappa=0$ then $D$ is independent of $\theta$.

### 8.4. Additive potentials force the center of a closed profile onto the forbidden line

For $\kappa>0$ rotate the normal frame by a fixed angle and replace the planar coordinate by the holomorphic coordinate $z=1/\kappa-f(t+i\theta)$ after that rotation, so $x=\Re z$ and $J=\kappa x$. The sign of $x$ is constant and nonzero in the real chart. For $\kappa=0$ use $z=f(t+i\theta)$. With $\xi=t+i\theta$ write $z=g(\xi)$, so $D=|g'|^2$. The conditions just obtained have the form
\[
                 D V(x)\ \text{additive},\qquad
                 V(x)=c+C/x^2,\qquad c\ne0,                           \tag{R28}
\]
with $C\ne0$ if $\kappa>0$. For $\kappa=0$ take $C=0$ and read $V=c$ as a constant, with no restriction on $x$. In the straight case where $D$ is independent of $\theta$, simply take $c=1$.

Define the holomorphic function $P(z)=(g'(\xi))^2$ on the annular image. This is single valued by injectivity on the parameter cylinder. Additivity means $\partial_t\partial_\theta(DV)=0$. Equivalently the second $\xi$ derivative of $DV$ has real values. Using $P'=2g''$ and $P''=2g'''/g'$ gives
\[
  0=\Im\left[P''V+\tfrac32P'V_x+\tfrac12 P V_{xx}\right].
\]
Indeed the expression in brackets is $2\partial_\xi^2(DV)/D$. If $C=0$, $P''$ is a real constant. Otherwise the relation becomes
\[
       \Im\left[c x^4 P''+C(x^2P''-3xP'+3P)\right]=0.                 \tag{R29}
\]
The expression equals its conjugate. Apply $\partial_{\bar z}^4\partial_z^5$ to this equality. The conjugate is killed by the five $z$ derivatives, since $x=(z+\bar z)/2$. On the holomorphic side only a nonzero constant times $cP^{(7)}$ remains. Thus $P$ has degree at most six. A highest degree $d>2$ would require $x^4$ times a nonzero multiple of $z^{d-2}$ to be real by itself at the top homogeneous order, impossible. So in all cases
\[
                        P=A z^2+Bz+C_0,\qquad A\in\mathbb R .
\]
When $C\ne0$, substituting into (R29) leaves the imaginary part of $3iB\,\Im z+3C_0$, giving $\Re B=0$ and $\Im C_0=0$.

Since $2g''=2Ag+B$, the angular equation is $g_{\theta\theta}+A g=-B/2$. Nonconstant $2\pi$-periodic profiles require $A=n^2$ for an integer $n\ge1$, by Fourier series. Simplicity of each closed profile forces $n=1$, since otherwise the same locus is traversed more than once. For $C\ne0$ the mean of $g$ over the angle is $-B/(2A)$, of real part zero. This contradicts the fixed strict sign of $x$. Thus the circular centerline is impossible for **every** conformal profile in (R21).

### 8.5. Straight centerline and the exceptional Fourier pairs

For $\kappa=0$ the remaining holomorphic profiles have the form
\[
                     g=g_0+a_+ e^\xi+a_-e^{-\xi}
\]
with complex constants, whence
\[
          D=|a_+|^2e^{2t}+|a_-|^2e^{-2t}
                      -2\Re(a_+\bar a_- e^{2i\theta}) .
\]
If both coefficients are nonzero, the angle variation invoked in §8.3 holds, and $c=k^2+a\ne0$. Consequently (R26) forces $Y$ to solve, after a fixed shift of the angle,
\[
             Y''+(\Lambda+d_0\cos 2\theta)Y=0,\qquad
                         \Lambda\in\mathbb R,\quad d_0\ne0.          \tag{R30}
\]
There cannot be two independent real periodic solutions. To see this without assuming a spectral gap theorem, if two existed then the entire solution space would be periodic. Translation by $\pi$ would act as an involution of determinant one by conservation of the ordinary second-order Wronskian. Hence it would act as either $I$ or $-I$, so both solutions would have Fourier series on the same residue class modulo two. Their coefficient sequences on that class satisfy
\[
      (\Lambda-j^2)y_j+\tfrac{d_0}{2}(y_{j-2}+y_{j+2})=0 .
\]
For any two such sequences the determinant of their values at successive indices $j,j+2$ is constant along the class. It tends to zero at infinity by decay, so the sequences are proportional by the recurrence and $d_0\ne0$. Real functions proportional over $\mathbb C$ are proportional over $\mathbb R$. This contradicts $\Im(\bar Y Y')\ne0$.

Therefore one of $a_\pm$ must vanish; the profiles are actual circles. Their common center translates along the straight axis even if $g_0$ is not zero. Section 5 then gives the claimed global form (R4). This completes the noncircular-profile test, which also feeds directly into the seam-network obstruction of §2.2.

The decisive assumptions of §8 are the common conformal coordinates, transport by a parallel normal frame, and the phase trajectories following their closed coordinate curves. The calculation does not exclude a family whose profiles change with $s$, nonconformal orthogonal coordinates with a separate scale in the phase direction, or closed trajectories with genuine motion in the $s$ direction. Such a change would have to produce the paired traces, as well as a physical incoming coefficient and outgoing remainder.
