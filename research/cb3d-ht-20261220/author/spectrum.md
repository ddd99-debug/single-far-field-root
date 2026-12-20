# Two-phase toroidal rooms with removable seams and the remaining reflected-jet condition

This file is an author argument for the half-turn crossing problem at unit frequency. It studies the following particular construction, without asserting equality of the prescribed far fields. The sector and tilt comparisons are motivated by the archived R1421, R147, R151, R788, R1989 and C097. The orthogonal seam here is **not** a straight cone. Its two paraboloids give a separable local equation. We will check the relevant spectral and seam properties directly.

## 1. Geometric families before rescaling

Use Cartesian coordinates $(x,y,z)$, direction $e_z$, and let $S(x,y,z)=(-x,y,z)$, $Y(x,y,z)=(x,-y,z)$, $Z(x,y,z)=(x,y,-z)$ and $R=SY$. Fix $a\to\infty$ and $L=2a$. Put $\rho=L+s\cos\theta$ and use
\[
 (x,y,z)=(\rho\cos\phi,\rho\sin\phi,s\sin\theta).
\]
The minor radial coordinate $s$ is used below $L$. Write $A=\{s<f(\theta,\phi)\}$ including the central circle. Specify the two functions $f_-=f$ and $f_+=f(\theta,\phi+\pi)$ on $0\le\phi\le\pi$. For $0<\phi<\pi$ we impose $0<f_-<f_+<L$. On the complementary half-period use the two functions in the interchanged order. This describes $B=RA$. We write $H$ for the lower and $\Sigma$ for the upper open face of $Q=\{0<\phi<\pi,\ f_-<s<f_+\}$. All the initial choices have $S$ and $Z$ symmetry.

**The seams.** Near $\phi=0$ take the two equations
\[
 r^2=a^2\pm 2ay,\qquad r^2=(x-L)^2+z^2,
\]
with the plus sign for $f_+$. Near $\phi=\pi$ use the $S$ images. In the $(s,\theta,\phi)$ coordinates the equation at zero is
\[
 s^2+2L\rho(1-\cos\phi)-\rho^2\sin^2\phi-a^2=\pm2a\rho\sin\phi .
\]
Division by $a^2$ and use of $s/a$ give uniform smooth graph charts, by the derivative 2 at $s/a=1,\phi=0$. Thus the two local graphs are $s=a\pm(L+a\cos\theta)\phi+O(a\phi^2)$, uniformly in $\theta$. They are interchanged under $\phi\mapsto-\phi$. Hence the interchanged extension gives smooth physical walls. The edges are the two full circles $y=0$, $(x\mp L)^2+z^2=a^2$. The slopes in the physical $(r,y)$ normal planes are $\pm1$, giving a right angle. A transverse orthonormal ray frame is made of fixed combinations of the radial vector about the individual circle and $e_y$. Its twist is zero because the radial derivative along the circle is tangent. Reflection in $y=0$ maps one graph to the other. In a frame of corresponding transverse rays the signed angular coefficients of order two of the two rays have opposite signs, satisfying the first curvature resonance. The separated equation below proves compatibility at higher orders for analytic local solutions.

Keep the exact graphs for angular distance to the endpoint at most $a^{-2}$. For distance from $a^{-2}$ to $2a^{-2}$ blend by a smooth cutoff with $a\pm a^{-1}$. The cutoffs here and below are one on the indicated closed inner sets and zero outside the stated larger sets, with values in $[0,1]$. The ordering persists, and the thickness on both of these strips is at most $C/a$. This also gives an option of perturbing supported pieces of the two faces away from the seams and from the main cell, described below.

**The main cell.** In a chart about $\theta=0,\ \phi=\pi/2$ use
\[
  u=3a(\pi/2-\phi),\qquad v=s-a,\qquad w=a\theta.
\]
Take $\theta$ in its central interval about zero. Let $t\in[-1/100,1/100]$ and $b=\pi(1+t)$. In these coordinates form the box
\[
 D(t)=(-\pi/4,\pi/4)_u\times(-\pi/2,\pi/2)_v\times(-b/2,b/2)_w .
\]
On the projection to $(u,w)$ of its closure take $f_\pm=a\pm\pi/2$. Outside this rectangular projection enlarged on every side by $a^{-1}$ take $f_\pm=a\pm a^{-1}$ away from the seams. Interpolate using the product of two even smooth cutoff functions in $u,w$, depending smoothly on $t$ for each fixed $a$. These profiles are constant in a neighborhood of $\theta=\pi$, and the prescribed radial slopes never affect graph embedding. On each fixed bounded set in $(u,v,w)$ the map $(u,v,w)\mapsto(x,y-3a,z)$ tends to the identity in every fixed smooth norm. Thus the translated room contains any compact subset of $D(t_*)$ for all sufficiently large $a$, if $t\to t_*$, and the part within the enlarged projection stays in a shrinking neighborhood of $\overline{D(t_*)}$. In fact the central faces may be given arbitrarily small additional even smooth perturbations of size $o(1)$ without changing these spectral arguments.

The radial description gives smooth embedded one-sided boundaries of two solid tori. Their material and own exterior are connected. For the latter, one may move outward along each minor ray until reaching a fixed larger round tube of radius $s_0<L$, whose outside is path connected. The same argument works for the joint exterior, using the larger radial graph $\max(f_+,f_-)$. The envelope $O=A\cup B$ has this Lipschitz graph and is connected. The room $Q=B\setminus\overline A$ is connected by its product coordinates in $\theta,\phi$ and the radial segment, and Lipschitz by the transverse seam charts. Its reflected copy is the other difference room. The exposed faces of $O$ are $\Sigma$ and $R\Sigma$. Before rescaling $|A\triangle B|=2|Q|\ge2|D(t)|+o(1)$ by the main cell and the Jacobian convergence, uniformly for the given $t$ interval. No geometric limit will serve as either physical material.

## 2. Exactly two eigenfunctions at a separated level

Denote by $\lambda_j(Q)$ the Dirichlet eigenvalues in nondecreasing order with multiplicity. The first finitely many converge to the corresponding eigenvalues of $D(t)$, uniformly in $t$. The same convergence holds in each parity sector for $S,Z$, corresponding after translation to reflection in $u,w$ respectively. For clarity, the upper bounds come from compactly supported smooth tests in the box and the variational principle. For the lower bounds, normalize any bounded-energy sequence in $H^1_0(Q)$ to unit mass, extend by zero and translate by $-3a e_y$. Outside the enlarged rectangular projection every radial interval has length $\le C/a$. The Jacobian $s\rho$ is comparable to $a^2$ uniformly. The one-dimensional zero-endpoint inequality on each such interval gives there mass $\le C a^{-2}$ times total energy. It applies first to smooth compact tests and then by density. Within the projection all mass is confined to a bounded set shrinking onto the limiting closed box after passing to $t\to t_*$. Rellich compactness on a larger fixed ball thus yields strong $L^2$ convergence, weak $H^1$ convergence on space and a limit supported in the closed box. Zero extension for the Lipschitz box identifies it with an $H^1_0$ function. Orthogonality is retained for any finite eigenfamily. Lower semicontinuity and minimax yield the lower bounds. For a sector use parity projection on the test functions. The sequential argument gives the claimed uniformity, since the box spectrum in each sector is continuous in $t$.

For $c=(1+t)^{-2}$ the box values are
\[
  4i^2+j^2+c l^2,\qquad i,j,l=1,2,\ldots .
\]
The first value is $5+c$, the next pair are $8+c$ and $5+4c$, and the fourth is $8+4c$. The middle pair are both $S$-even. The first of that pair is $Z$-even and the second $Z$-odd. Their difference $3(1-c)$ has opposite signs at the two endpoints, of magnitude $>0.05$ there. For all sufficiently large **finite** $a$, require the first four full eigenvalue errors and the relevant first three sector errors to be below $0.01$. The parity signs and simplicity within the two indicated sectors are preserved. Since the domain varies smoothly in $t$ by a diffeomorphism supported off the edges (interpolate between the two graphs affinely on radial intervals), the two simple levels are continuous. They coincide at an interior $t=t_a$ with exact multiplicity two. Their common value $\lambda_*$ is in $(8.8,9.2)$, the neighboring values lie below $6.1$ and above $11.8$ respectively.

Multiply all lengths by $\sqrt{\lambda_*}$. The double eigenvalue is now exactly 1, with both spectral distances greater than $1/4$. This last number follows already from $6.1/8.8<3/4$ and $11.8/9.2>5/4$. In particular the cylinder obstruction at $k\rho_{\max}\le j_{1,1}$ does not eliminate these rooms. The symmetry $Z$ still present at this intermediate stage is obstructive for pure matching, so the double level will be retained while $Z$ is broken.

## 3. Three real compensation rows and loss of the obstructive mirror

A fixed double room in the preceding construction carries a real $L^2$-orthonormal basis $\psi_1,\psi_2$ at 1. Let $\mathcal D$ be any open face disk whose closure avoids the seams and its $S$ image. Use real smooth speeds supported there and reflected evenly to $S\mathcal D$. If this disk is in $H$, vary only $A$ at $\mathcal D\cup S\mathcal D$, and vary $B$ by half-turn on the two reflected spots in $RQ$'s boundary. If the disk is in $\Sigma$, vary only $B$ there and $A$ at the two half-turn images. These small motions can be made by real radial increments of the indicated graphs. Their radial vector has nonzero normal component at the relevant face, so every smooth speed supported in the disk in the chamber-outward normal $n_Q$ is available. The restrictions on speeds do not relate $H$ and $\Sigma$ on the same upper half.

For a finite collection of such motions with parameters $b$ extend the radial displacements smoothly to ambient maps supported in the corresponding disjoint collars, away from the edges. Pull the Dirichlet form and mass back to the fixed $H^1_0(Q)$. For the resulting map $T_b$ with Jacobian $J_b$ the energy coefficient is $J_b(DT_b)^{-1}(DT_b)^{-t}$, the mass coefficient $J_b$. They are smooth in parameter in bounded form norm. On the complex circle $|\zeta-1|=1/8$ the inverse of the energy form minus $\zeta$ times mass is uniformly bounded from energy dual to energy space at $b=0$, by $\sup_j(1+\lambda_j)/|\lambda_j-\zeta|<\infty$. The resolvent identity gives a uniform inverse on this circle for all sufficiently small $b$, smooth with its first two derivatives bounded. Contour integration of the mass resolvent gives the spectral projection onto a rank-two space, close to the original projection. Apply it to $\psi_i$ and take the inverse square root of the resulting mass Gram matrix for a smooth real orthonormal frame. The projection consists only of $S$-even vectors, by commutation and closeness. The neighboring spectral gaps can be kept $>1/5$ by minimax continuity. All bounds in this part are for the one finite room and the chosen finite collection of motions.

Let $M$ be the resulting real symmetric two-by-two matrix of the pulled-back energy minus mass. The required equations are $M=0$. At zero the derivatives of the frame drop out by the eigenvalue equation. For an ambient derivative $X$ the three rows are
\[
  M'_{ij}(X)=-\int_{\partial Q}(X\cdot n_Q)
                         \partial_{n_Q}\psi_i\,\partial_{n_Q}\psi_j\,dS .
\]
Indeed the volume derivative is the integral of
$(\mathrm{div}\,X)(\nabla\psi_i\cdot\nabla\psi_j-\psi_i\psi_j)-\nabla\psi_i\cdot(DX+DX^t)\nabla\psi_j$.
It is a divergence by the Helmholtz equations, with vector field
$X(\nabla\psi_i\cdot\nabla\psi_j-\psi_i\psi_j)-(X\cdot\nabla\psi_i)\nabla\psi_j-(X\cdot\nabla\psi_j)\nabla\psi_i$.
Only the smooth face patches contribute, where each gradient is normal. The controlled second derivatives of the frame and form give an $O(|b|^2)$ matrix remainder.

The three rows are independent even on the paired disks just specified. Otherwise a nonzero real homogeneous quadratic polynomial vanishes on the pair of conormals throughout $\mathcal D$. The reflected contribution doubles that of the original disk. The first conormal cannot vanish on an open piece, by zero extension through that smooth patch and interior Helmholtz continuation. Where it is nonzero, the continuous ratio of the second conormal to the first is confined to finitely many values. Constancy on a smaller open disk again violates Cauchy uniqueness for the independent pair. Thus three supported real speeds suffice for an invertible derivative matrix. In particular any sufficiently small motion in additional disjoint disks, within a prescribed finite-dimensional smooth family, can be compensated by these three controls so that $M=0$, by the ordinary inverse function theorem. The chosen controls are $O(|b_{\rm extra}|)$.

For instance select all three correction speeds in $\Sigma$ and make a nonzero additional smooth $S$-paired deformation in $H$ on a patch disjoint from its $Z$ images and away from the seams. The lower face has lost its $Z$ symmetry. No isometry reversing the incident direction can preserve the unordered pair. In fact such an isometry has to preserve the two seam circles, hence their centers as a set, their common plane and their midpoint. It must be one of $S^i Y^j Z$. Both $S,Y$ already preserve the unordered pair. But $Z$ cannot interchange $A,B$ since it keeps $y>0$, and fails to preserve the lower face. For the initial $Z$-symmetric room, simultaneous matching at $d$ and $-d$ would give four independent real restrictions in $Q$, impossible. To see independence, a real dependence would make the real part of a complex combination of the two totals vanish first on $Q$ and then throughout $G_A$. By decay the same real combination of the plane terms is identically zero, by testing at infinity with $z$ fixed. The scattered combination is then purely imaginary and outgoing, also incoming and therefore zero by Rellich uniqueness. A nonzero combination of $e^{iz},e^{-iz}$ cannot vanish on $\partial A$, whose height range is a nontrivial interval. This proves independence.

All indicated properties, including a fixed positive lower bound on $|A\triangle B|$, survive the small compensations. In the unscaled coordinates this lower bound may for example be taken as $\pi^3/2$ for sufficiently large $a$ and sufficiently small compensations, using $|D(t)|=\pi^3(1+t)/2$. After the spectral rescaling it is multiplied by $\lambda_*^{3/2}$.

## 4. All eigenfunctions extend analytically at both seams

Use the final coordinates after scaling, renaming the scaled constants $L,a$. The following argument works at any fixed bounded frequency $k$. Near the right seam write $\vartheta$ for the azimuth around the line $(L,y,0)$, so $r^2=(x-L)^2+z^2$. Use local coordinates
\[
 P=\sqrt{\sqrt{r^2+y^2}+y},\qquad D=\sqrt{\sqrt{r^2+y^2}-y},\qquad
 u=P-\sqrt a,\quad v=\sqrt a-D.
\]
Thus $r=PD,\ y=(P^2-D^2)/2$. The local room is $u>0,v>0$, since the upper graph gives $D=\sqrt a$ and the lower $P=\sqrt a$. Reflection $Y$ sends $(u,v,\vartheta)$ to $(-v,-u,\vartheta)$. The transverse metric is $(P^2+D^2)(dP^2+dD^2)$, and the azimuthal metric is $P^2D^2 d\vartheta^2$. Write $F=\sqrt r\,\psi$ for a room eigenfunction $\psi$, and $F_l$ for its Fourier coefficient in $\vartheta$ at $l\in\mathbb Z$. The equation and traces near the seam are exactly
\[
  \partial_u^2 F_l+\partial_v^2 F_l+(V_l(u)+V_l(-v))F_l=0,\qquad
  F_l|_{u=0}=F_l|_{v=0}=0,\qquad
  V_l(t)=k^2(\sqrt a+t)^2+\frac{1/4-l^2}{(\sqrt a+t)^2}.                \tag{S}
\]
The same argument works about the left center. No use of any rotated wall outside these local charts is required.

For explicit convergence choose $b\in(0,\sqrt a/4)$ sufficiently small for the closed square $[0,b]^2$ to lie within the chart of exact paraboloid faces. We have $V_l(\pm t)\le C-c l^2$ on the real interval and $|V_l(t)|\le C(1+l^2)$ for $|t|\le 2b$, with constants independent of $l,b$. Use $L^2(0,b)$-unit real Dirichlet eigenfunctions $p_n^+(t)$ of $-\partial_t^2-V_l(t)$, and $p_n^-(t)$ of $-\partial_t^2-V_l(-t)$, eigenvalues $\mu_n^\pm$ (dependence on $l$ is implicit). By minimax
\[
 (n\pi/b)^2+c l^2-C\le\mu_n^\pm\le (n\pi/b)^2+C(1+l^2).
\]
Take $b$ so small that $\mu_n^\pm-V_l(\pm t)\ge c_1(n^2+l^2)$ for either potential. Put $N=n+|l|$. For the boundary data $F_l(u,b)$ use the expansion with coefficients $a_n^+=\int_0^b F_l(u,b)p_n^+(u)\,du$, multiplied by the functions
\[
 p_n^+(u) q_n^-(v),\qquad (q_n^-)''=(\mu_n^+-V_l(-v)) q_n^-,
 \qquad q_n^-(0)=0,\quad q_n^-(b)=1 .
\]
For $F_l(b,v)$ interchange the two signs and variables, giving $a_n^-q_n^+(u)p_n^-(v)$. The sum of the two series represents $F_l$ in $L^2$ on the square. Indeed $0\le q_n^\pm\le1$ by the one-dimensional maximum principle, so each series converges there by orthogonality in one variable. The coefficients in the product basis $p_i^+(u)p_j^-(v)$ are
\[
    \frac{-a_i^+(p_j^-)'(b)-a_j^-(p_i^+)'(b)}{\mu_i^++\mu_j^-}.
\]
This follows from the one-dimensional equations. These are also the coefficients of $F_l$ itself by testing (S) with the product and integrating by parts onto the smooth test, legitimate for the $H^1$ solution even without corner regularity. Thus no unproved regularity or zero compatibility of the two artificial edge data at $(b,b)$ is needed.

For some $\gamma>0$ we have $0\le q_n^\pm(t)\le\sinh(\gamma N t)/\sinh(\gamma N b)$ by comparison. In particular $|(q_n^\pm)'(0)|\le C_b N\exp(-\gamma N b)$. The ordinary energy estimate and equation give $\|(p_n^\pm)'\|_2\le C_b N$ and $\|(p_n^\pm)''\|_2\le C_b N^2$, so $|(p_n^\pm)'(0)|\le C_b N^2$. Each ODE has holomorphic coefficients on the stated disk, of size at most $C_b N^2$. The first order system for $(f,f'/N)$ along a complex radial segment gives growth at most $\exp(C_b N |t|)$. Every $|a_n^\pm|$ is bounded by the full boundary $L^2$ norms on the two artificial faces, finite by trace. Therefore for sufficiently small positive $\epsilon$, summing over both $n$ and $l$ converges normally on $|u|,|v|,|\Im\vartheta|<\epsilon$, because the modal bounds are $C_b N^3\exp(-\gamma N b + C_b N (|u|+|v|)+|l||\Im\vartheta|)$. This gives a real analytic solution through the whole edge. In particular all traces, conormals and transverse Taylor coefficients of every eigenfunction here are free of logarithms and nonintegral powers. This conclusion does not assert that the two reflected germs coincide.

## 5. A single analytic line test for the entire paired-edge condition

Use transported angle coordinates at both circles via $S$. For an $S$-even eigenfunction, pairing all physical Cartesian derivatives under $R$ at the two circles is equivalent to invariance of its analytic continuation in the right chart under $Y$. Indeed $R=SY$ and the two germs are already identified by $S$. Since $\sqrt r$ is invariant under $Y$, put
\[
       G(u,v,\vartheta)=F(u,v,\vartheta)-F(-v,-u,\vartheta).
\]
It satisfies the same equation and vanishes on $u=0$ and $v=0$. Reflection through $u=-v$ makes it odd. The condition $G=0$ is equivalent to the following single analytic trace identity on the continued line, with $0<t<\epsilon$:
\[
                   (\partial_u+\partial_v)F(t,-t,\vartheta)=0 .       \tag{L}
\]
Here the line is understood in the analytically continued chart, on the $r>a$ side where $y=0$. In fact $G(t,-t)=0$ automatically, and the identity gives zero normal derivative since the metrically normal direction is a positive multiple of $\partial_u+\partial_v$. Zero Cauchy data imply zero continuation. Conversely invariance gives the derivative identity. This uses the analytic extension proved above, including the full angular sum.

Expand in transverse homogeneous terms in $(u,v)$. Every term vanishes on both axes. Terms of degrees zero and one vanish, the quadratic is a multiple of $uv$ and the cubic vanishes by the equation and harmonicity. Hence every mode in the exact double room satisfies the paired jet conditions through degree three, including all mixed edge derivatives. The first possible unpaired term has degree four, proportional in the difference to $uv(u^2-v^2)$. More generally if $G$ is not identically zero, its first nonidentically zero transverse homogeneous term has degree divisible by four: it is harmonic in $(u,v)$, vanishes on both axes, and changes sign under $(-v,-u)$. In the complementary invariant subspace the first nonzero degree is $2$ modulo $4$. There is no assertion of a simple zero of an edge coefficient. In particular the same tests apply at points of vanishing coefficients.

For the real double room physical matching requires (L) for **both** real basis vectors. Indeed the real and imaginary restrictions of the actual total to $Q$ are independent by continuation and the prescribed plane at infinity, so span the eigenspace. The common exterior field agrees with its rotated image in the exterior sector, hence the smooth derivatives of each phase agree at both circles by approach in that sector. Those derivatives are also the eigenfunction derivatives by approach through the room. This establishes the entire paired-edge necessity. Neither the rank-three spectral adjustment nor the analytic extension proves (L). An actual pressure equality on one inner disk would still be required after that condition.

## 6. Breaking the analytic arc while retaining the infinite-order geometry

There is a direct obstruction in the unmodified model. In the unscaled variables the real analytic curve
\[
               x=L,\qquad y>0,\qquad z=\sqrt{a^2+2ay}
\]
is entirely in $G_A$, since $s\ge z>a$ and $f_-\le a$ on the upper half. The latter inequality persists for small perturbations supported strictly in the main cell. An open initial arc lies in the exact parabolic $\Sigma$, so physical matching would force $U_A$ to vanish on this whole curve by analyticity, contrary to $|p|=1$ and outgoing decay at infinity. Hence changes only at positive distance from the seam can leave a genuine obstruction.

A second family has open $\Sigma$ real analytic, yet its continuation along this particular unbounded arc is interrupted already at the seam. Start at the exact double room before breaking $Z$. Apply the torus heat semigroup in the two angle variables to the full smooth graph $f$, evaluating at the variable time
\[
 f_\epsilon(\theta,\phi)=
  [\exp(\tau(\phi)(\partial_\theta^2+\partial_\phi^2))f](\theta,\phi),
 \qquad \tau(\phi)=\epsilon\exp(-1/\sin^2\phi)
\]
and set $\tau=0$ at the two seams. For fixed small $\epsilon>0$ this is real analytic on **each** open half of the angle torus. Indeed the Fourier multipliers have Gaussian decay locally also for complex parameters with $\Re\tau>0$. At $\epsilon=0$ the heat flow of a smooth function is smooth from the right in time in every fixed smooth norm, by absolute convergence with polynomial frequency weights. Thus $f_\epsilon-f$ tends to zero in every smooth norm and is flat on both circles for each $\epsilon$, with all derivatives. The time is invariant under the angle actions of $S,Y,R,Z$, so the two profiles are still related by interchange, preserving $S$ and the initial $Z$. Ordering persists by $C^1$ closeness and simple zeros.

This change is genuine. For $L=2a$ the quadratic coefficient of $f_+$ at $\phi=0$ in the unscaled variables is $(L+a\cos\theta)(\cos\theta-1)$ by the equation in §1. Meanwhile $\partial_\theta^2 f_+(\theta,0)=0$. Thus as $\theta\to\pi/2$ and $\phi\downarrow0$,
\[
 (f_{\epsilon,+}-f_+)/\tau(\phi)\ \longrightarrow\ -2L .
\]
Here the plus graph is the shifted graph in $\phi$ and the same heat computation applies. In particular the positive-$z$ branch on $x=L$ is no longer an initial open arc of the wall. We do not infer a physical match from interruption of that particular continuation.

The level can be held exactly double at one by the three controls of §3 **now all on $H$**. For breaking $Z$, also deform a pair of disks in $H$ disjoint from the three controls, their $Z$ images and all seam neighborhoods. Compensate both changes with the three controls. The parameter $\epsilon$ is one-sided, which does not affect the argument. Pull the graphs back to the fixed room by affine radial interpolation on each interval. Near a seam the deviations from the original endpoints are smooth and flat, while $f_+-f_-$ vanishes simply. Their quotients extend smoothly and flatly. Elsewhere the interval lengths have a fixed positive lower bound. These maps tend to the identity in every fixed smooth norm. The finite matrix equation for the three controls depends continuously on $\epsilon$ and smoothly on the controls, with continuous derivative. In a small closed control ball the map $x\mapsto x-M_x(0,0)^{-1}M(x,\epsilon)$, identifying symmetric matrices with three coordinates and suppressing the extra small disk parameters, has derivative norm less than $1/2$ and takes the ball into itself by smallness of the offset. This gives exact compensation and preserves the spectral gaps and strict asymmetry. The graph $\Sigma$ remains real analytic on the entire connected open face, the seams retain their original jets, and no isometry reversing $d$ preserves the unordered pair.

### Regularity at a flatly modified seam

All eigenfunctions in this second family are smooth to arbitrary order at the edges. Generic corner regularity alone would not imply this. Pull a local solution to the original $(u,v,\vartheta)$ quadrant of §4 using the preceding map and apply the same weight $\sqrt r$. The perturbation from the identity is flat at $u=v=0$. In the closed quadrant the equation takes the form
\[
    \mathcal D F=f,\qquad
    \mathcal D=\partial_u^2+\partial_v^2+
     k^2[(\sqrt a+u)^2+(\sqrt a-v)^2]+
     [(\sqrt a+u)^{-2}+(\sqrt a-v)^{-2}](\partial_\vartheta^2+1/4),
\]
with zero traces on both faces. The right side consists of derivatives of $F$ through order two multiplied by flat smooth coefficients. For each fixed order the derivatives of $F$ away from the corner are bounded by a fixed power of $(u^2+v^2)^{-1/2}$. Indeed use balls of radius a small fixed fraction of $(u^2+v^2)^{1/2}$ in the three coordinates so as to meet at most one flat face. Rescale to unit size and apply the ordinary interior or smooth Dirichlet estimates for the actual homogeneous pulled-back elliptic equation. The scaled coefficients have bounded smooth norms at every prescribed order and a uniform ellipticity constant, while the scaled $L^2$ norm is at worst a constant times radius to power $-3/2$ by the full local $L^2$ norm. This supplies the asserted polynomial bounds by scaling back. Consequently $f$ is smooth up to the closed quadrant and flat at its corner circle, by the product rule.

Subtract a smooth function $g$ vanishing on both faces and flat at the corner so that $f-\mathcal Dg$ is flat **on both entire faces**. For $u=0$ prescribe zero value and first $u$ derivative of $g_1$ there, then determine each next $u$ derivative recursively by prescribing the preceding derivatives of $\mathcal D g_1=f$ there. This is possible since $\mathcal D-\partial_u^2$ contains no $u$ derivative. Each jet so specified is a smooth function of $(v,\vartheta)$ flat at $v=0$. Extend by a Borel sum, multiplying its $j$-th Taylor term in $u$ by a smooth cutoff equal to one near zero and supported in $u<\delta_j$. Shrink $\delta_j$ so the term has norm at most $2^{-j}$ in orders up to $j-1$ on a fixed closed box. Each term is flat on $v=0$, so the smooth sum is flat there. Reverse the two axes to produce $g_2$ and put $g=g_1+g_2$.

Multiply $f-\mathcal Dg$ by a cutoff equal to one near the corner, supported away from the two artificial sides of a small square. Call the product $h$. It is smooth and flat at the four sides. The Dirichlet solution of $\mathcal DW=h$ on the square times the angle circle is smooth through every order on its closure. In the product basis of §4 and the Fourier basis, the inverse multiplies by $-1/(\mu_i^++\mu_j^-)$ and the denominators grow at least as a positive multiple of $i^2+j^2+l^2$ for small enough $b$ (chosen separately for any fixed level). The coefficients of $h$ decrease faster than any inverse power, by integrating against successive powers of $\mathcal D$ with all boundary terms zero. The fixed-order derivative bounds for each product vector are polynomial in $i+j+|l|$ by the one-dimensional ODE and Sobolev bounds used in §4. Thus the series converges in every fixed smooth norm. Finally $F-g-W$ satisfies the homogeneous separable equation with both zero faces in a smaller square. The analyticity result of §4 applies there. This proves smoothness with no log terms. Since the map and source perturbation were flat, the same transverse jet argument proves automatic pairing through degree three and possible first failure only at a degree divisible by four. Without analyticity, vanishing to all orders is a jet condition alone, and we no longer assert equivalence with the analytic line identity (L).

The heat-time construction and the corner regularity proof in §6 remain valid with $\tau(\phi)=\epsilon\exp(-1/|\sin\phi|^p)$ for any fixed $p>0$, interpreted as zero at the seams. Indeed the only properties used there are positivity and real analyticity off the seams, invariance under the stated angle actions, and smooth flatness at both seams. All hold by direct differentiation. This changes the rate of approach to the analytic model. The proof supplies spectral control and smooth corner jets alone, without a claim that any particular rate avoids a physical obstruction.
