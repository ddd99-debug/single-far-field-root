# A sign obstruction for every meridional channel under uniform height perturbations

Author proof. Use the true oblique graph problem (G2) and the mixed edge map (G1) in [mirror-grazing.md](mirror-grazing.md). This argument drops both the common derivative bound and (G6) in radial geometry. Its angular modes test a necessary homogeneous pole. They are not alternative illuminations claimed to solve CB.

## 1. Statement

Let $f_0(r)$ be any fixed real smooth radial graph on the closed disk $0\le r\le R$, with $f_0(R)=0$. At a fixed real $k>0$ suppose the outgoing homogeneous oblique problem (G2) has no kernel on this reference. Write $L_f=\{x<h(u)\}$, $h=f$ on $r<R$ and $h=0$ on $r\ge R$, $r=|u|$. Suppose each radial $f_j$ is smooth, $f_j(R)=0$, and
\[
        \|f_j-f_0\|_\infty\longrightarrow0,\qquad
                      k_j\to k,\qquad k_j>0.                       \tag{S1}
\]
There is no uniform bound on slopes, curvatures or higher derivatives. For every sufficiently large $j$ the entire homogeneous kernel (G2) is zero at $(f_j,k_j)$. Equivalently no nonzero outgoing singular mixed field in $\mathscr S_j$ has an identically zero equatorial far field. Thus a real pole cannot be produced by arbitrarily small radial height changes even if the boundary turns rapidly through the opening. This is a claim about the full homogeneous problem, before asking for the constant-amplitude horizontal plane.

The reference condition is available for any smooth radial shape of the indicated kind after an arbitrarily small change of overall scale, by the isolated-pole proof in [oblique.md](oblique.md). For example on the unit disk start with $(r^2-1/4)(r^2-1)$ times a positive smooth factor making the graph exactly $(r^2-1)/2$ near its outer edge. It is smooth at the axis if the factor is constant near zero. The positive hidden cap has radius $1/2$, and both slopes at the circles are transverse. Radii and hidden height can be scaled simultaneously to a scale in any specified interval, avoiding a discrete exceptional set. The unperturbed negative annulus can therefore have normal macroscopic thickness. In (S1) one can retain the compatible parabolic germ at the rim while superimposing arbitrarily rapidly oscillating variations both in the annulus and in the hidden cap. The theorem itself also allows changes of sign near the rim. No uniform angular-frequency truncation is imposed.

## 2. The modal test

At any one frequency, written as $k$, use $m\ge0$ and its complex azimuth $e^{im\varphi}$. The sign of $m$ is immaterial. Let $U_m$ be the genuine mixed total field in $L_f$ with incident $J_m(kr)e^{im\varphi}$, with graph Dirichlet zero, plane Neumann zero and outgoing correction at the negative end via even reflection. Here $J_m$ is the ordinary Bessel function, regular at zero. This is the $m$th azimuthal component of the actual unit plane $e^{ikz}$ up to its nonzero coefficient $i^m$ for $\varphi=\arg(z+iy)$. The mixed total exists by the usual truncated variational problem with even DtN, coercive up to compact terms and with zero kernel by the imaginary flux and Rellich. Write $U_m=e^{im\varphi}u_m(r,x)$.

For radial $f$ a nonzero (G2) solution in this mode exists precisely if $\partial_x U_m$ has finite energy through the rim. One implication follows from the chain rule in [mirror-grazing.md](mirror-grazing.md). The derivative is nonzero, since otherwise the total would equal the horizontal incident field on each vertical line, impossible on the entire graph. If it is in the energy space the weak equation has no edge source by the same logarithmic cut-off proof. For the converse, the primitive argument of [oblique.md](oblique.md) takes a nonzero $V$ in (G2) to an outgoing $W$ with $W_x=V$ and $-W|_{x=f}$ a nonzero planar Helmholtz solution on the disk. The construction commutes with rotations. For clarity the primitive uses a cutoff of the odd end, then a compact vertical primitive of its odd Helmholtz source and the outgoing potential, followed by vertical integration into $L_f$. On the graph the chain rule gives $(\Delta_u+k^2)W(f,u)=\operatorname{div}(b\zeta)-NV=0$. If that trace vanished, $W$ would solve the homogeneous mixed problem, since its $x$ derivative is zero on the exterior plane. Therefore the trace is a nonzero multiple of $J_m(kr)e^{im\varphi}$ by regularity at the center. Mixed uniqueness gives the claimed correspondence. If there is any nonzero kernel, some angular component is nonzero by Fourier completeness.

## 3. A positive crosscut at each fixed angular order

### The reference corner

Near the reference edge put $r-R=\rho\cos\theta$, $-x=\rho\sin\theta$. The fluid section is $0<\theta<\alpha(\rho)$ with smooth
\[
     \alpha(0)=\alpha_0=\pi-\arctan f_0'(R),\qquad
        \pi/2<\alpha_0<3\pi/2,\qquad
               \sigma_0=\pi/(2\alpha_0)\in(1/3,1).
\]
The graph is at $\alpha(\rho)$ and the visible plane at zero. For each fixed $m$ the real and imaginary parts of $v=\sqrt r\,u_m$ satisfy
\[
    (\partial_r^2+\partial_x^2 + P(r))v=0,\qquad
    P(r)=k^2+(1/4-m^2)/r^2 .
\]
The mixed boundary conditions remain Dirichlet and Neumann. For the reference solution write $\vartheta=\theta\alpha_0/\alpha(\rho)$. Then
\[
           v=A_m \rho^{\sigma_0}\cos(\sigma_0\vartheta)
                          +O_{C^1_\vartheta}(\rho^\gamma),
      \quad 1<\gamma<\min(1+\sigma_0,3\sigma_0),\qquad A_m\ne0.   \tag{S2}
\]

Here is a strip proof with the derivative estimates needed below. Set $t=-\log\rho$, $a(t)=\alpha(e^{-t})/\alpha_0$. On the fixed half-strip in $(t,\vartheta)$ the equation reads
\[
      (\partial_t-(a'/a)\vartheta\partial_\vartheta)^2v+
          a^{-2}\partial_{\vartheta}^2 v=-e^{-2t}P v ,
\]
with $v_\vartheta=0$ at zero and $v=0$ at $\alpha_0$. Physical finite energy, angular Poincaré and the bounded coordinate change on the strip give $v\in H^1$ there. The coefficients of the difference from $\partial_t^2+\partial_{\vartheta}^2$ and all their fixed-order derivatives are $O(e^{-t})$. On unit strips far to the right,
\[
 \|v\|_{H^s([t,t+1]\times[0,\alpha_0])}
       \le C_s\|v\|_{L^2([t-1,t+2]\times[0,\alpha_0])}
\]
for fixed integral $s$. These local estimates apply with uniform constants since each boundary chart meets just one flat side, the coefficients are uniformly smooth and uniformly elliptic, and at the Neumann side the principal cross coefficient vanishes. One may obtain the estimates by the energy inequality with a cut-off in $t$, tangential difference quotients and the equation to recover two normal derivatives, iterating on slightly larger strips. The trace at the Dirichlet side stays zero under tangential quotients, and at the Neumann side the conormal is proportional to $v_\vartheta$.


Write the equation as $v_{tt}+v_{\vartheta\vartheta}=F$. Initially $\|F\|_{H^1}=O(e^{-t})$ on each such unit strip. Choose a large fixed $T$ and expand in the orthogonal cosines of frequencies $\lambda_n=(2n+1)\sigma_0$, $n\ge0$, with the indicated mixed endpoints. The coefficient for frequency $\lambda$ is the homogeneous term with its value at $T$ times $e^{-\lambda(t-T)}$ plus the Dirichlet half-line Green integral of the forcing. Its kernel is
$-(e^{-\lambda|t-s|}-e^{-\lambda(t+s-2T)})/(2\lambda)$.
For forcing with $H^1$ bound $O(e^{-\eta t})$ on these strips, $\eta>\sigma_0$, its $L^2_\vartheta$ norm is $O(e^{-\eta t})$ uniformly in $t$. The terms with $n\ge1$ together are $O(e^{-\gamma' t})$ in $L^2_\vartheta$ for $\gamma'<\min(\eta,3\sigma_0)$ by convolution with $e^{-3\sigma_0|t-s|}$. The term $n=0$ is a multiple of $e^{-\sigma_0t}$ up to $O(e^{-\eta t})$ by integrating separately on either side of $t$.

First apply this with $\eta=1$ and $\sigma_0<\gamma'<1$. The local estimates for $v$ now improve its $H^3$ norm to $O(e^{-\sigma_0 t})$. Hence use the same Green estimate with $\eta=1+\sigma_0$ and $\gamma'=\gamma$. The remainder is $O(e^{-\gamma t})$ also in $H^3$ on unit strips by the local Laplace estimates with $H^1$ forcing and homogeneous traces. In particular the angular error in (S2) follows by embedding. The remainder is in $H^2$ in physical coordinates, since its squared second derivative on a unit logarithmic strip has physical integral bounded by $C e^{(2-2\gamma)t}$. Therefore $A_m=0$ would give an energy $\partial_xU_m$ and contradict the reference assumption.

Use the real projection $w=\Re(\bar A_m v)$ in all domains at this $m$. In a sufficiently small fixed punctured neighborhood of the reference rim, $w_0>0$ in the fluid including the plane face, with strictly negative outward derivative on the graph face. This follows from (S2), its angular derivative and the exact Dirichlet condition. No information about the phases of the other modes was used.


### Compactness without graph derivative bounds

For this $m$ take the mixed totals in the varying domains. Fix a common truncating sphere much larger than the disk and heights. A fixed larger domain is given by the lower half-ball joined through $r<R$ to the cylinder $r<R$, $0\le x<H$ where $H$ is larger than all the graph heights. It is Lipschitz, with a reentrant corner at the rim. Extend the totals by zero above the graph in this larger domain. These extensions preserve the $H^1$ norms exactly, because the only new internal interface is Dirichlet. The exterior Neumann face remains on the boundary of the larger domain.

If these $H^1$ norms were unbounded, normalize to norm one. Compactness gives weak $H^1$ and strong $L^2$ convergence along a subsequence. The limit is zero above the reference graph by (S1), so it has zero trace on that graph. On compact interior patches, the open exterior plane and the fixed hemispherical end, testing gives the mixed equation at the limiting frequency with zero incident load. Indeed the even outgoing DtN is continuous in operator norm as in [oblique.md](oblique.md) and the incident load is bounded. Tests vanishing near the Dirichlet graph suffice by density on each open face and the logarithmic rim cut-offs of [mirror-grazing.md](mirror-grazing.md). Thus the limit vanishes by outgoing uniqueness. The real energy inequality with nonpositive real DtN and normalized incident load tending to zero now forces the gradients to zero, a contradiction.

The same argument without normalization identifies the limit with the reference mixed total. Consequently the zero extensions converge strongly in $L^2$, with smooth convergence on compact subsets in the fluid and up to the open exterior plane by reflection. In the meridian slab near $r=R>0$ these conclusions hold also for the projected $w_j$, with the two-dimensional area measure. There is no assertion of derivative convergence up to any changed graph.

### The wall flux forces a positive crossing

Fix $C>2|f'_0(R)|+3$ and small $\delta>0$. In the box
\[
       R-2\delta<r<R+\delta,\qquad
                      -C\delta<x<h_j(r)
\]
the bottom and right sides are strictly positive for $w_j$ for all large $j$ by interior convergence, with reflection on the right. The box at the reference is inside the positivity neighborhood. On the left slab $R-2\delta<r<R-\delta$ consider the connected component of $\{w_j>0\}$ in the slab below the graph and above that bottom which contains a uniform thin bottom collar. Every fixed point in the open limiting fluid slab belongs to this component eventually. Indeed a compact path to the bottom in the reference fluid stays positive and below the changed graph.


This main component must, for all sufficiently large $j$, adjoin some regular point of the upper graph in the slab where $\partial_\nu w_j<0$. To see this, put $w_j^o=w_j$ on all **other** positive components in the slab and zero elsewhere, extending also by zero above the graph. Work on tests compactly supported between the vertical sides and above the bottom. By the preceding pointwise inclusion and strong $L^2$ convergence of the zero extensions, $w_j^o\to0$ in $L^2$ on such supports. For instance its absolute value is bounded by that of the full extension and its support indicator tends to zero almost everywhere away from the limiting graph.

There is a nonnegative distribution
\[
               (\Delta+P_j)w_j^o\ge0,\qquad
              P_j=k_j^2+(1/4-m^2)/r^2 .
\]
For fixed $j$ these components may be selected without a regularity assertion on the nodal set. On compact subpatches the selected function is Lipschitz since the full signed zero extension is Lipschitz there and crossing between components requires meeting its zero set. Its weak gradient equals that of $w_j$ on the selected open set and is zero almost everywhere elsewhere. Test the equation for the full $w_j$ by
$\min(1,w_j^o/\epsilon)\psi$ with $\psi\ge0$ smooth and compactly supported as above. The test has zero graph trace. Sending $\epsilon\downarrow0$ gives the distributional pairing as the limit of
$\epsilon^{-1}\int_{0<w_j^o<\epsilon}\psi|\nabla w_j^o|^2$, proving the assertion.

On the regular graph arcs adjoining selected components with $\partial_\nu w_j<0$, this nonnegative measure has density $-\partial_\nu w_j$ against arclength by Green's formula, because $w_j^o=w_j$ just inside there. If the main component had no contact of the indicated kind, **every** graph point with negative outward derivative would be of this type. Therefore with $\widetilde w_j$ the full signed zero extension,
\[
       \langle(\Delta+P_j)\widetilde w_j,\psi\rangle
       =\int_{x=f_j(r)}(-\partial_\nu w_j)\psi\,ds
       \le \langle(\Delta+P_j)w_j^o,\psi\rangle,\qquad \psi\ge0 .
\]
The right side tends to zero. The left side converges to the corresponding distribution for the reference by strong $L^2$ convergence. On a nonnegative test positive at one limiting graph point in the slab that distribution is strictly positive. This contradiction proves the contact claim.


Join such a contact point to the bottom by a simple arc strictly positive except at its top endpoint. Use a short vertical segment there by the strict derivative, a vertical segment in the bottom collar and an interior polygonal path in the component, removing loops. This is a crosscut of the meridian box. The part to its right containing the rim has nonnegative boundary values on the cut, graph, right side and bottom, with zero Neumann data on the flat top portion.

Choose $\delta$ small enough at the outset so the maximum principle holds in this part. Indeed the negative part of $w_j$ there can be extended by zero through the cut into the whole box, with zero trace on the bottom. The one-dimensional Poincaré estimate from the bottom costs at most $(2C\delta)^2$ uniformly in $j$ sufficiently large, since every vertical segment has length at most $2C\delta$. Testing the equation by that negative part gives zero if $(2C\delta)^2\sup P_j^+<1$. The cut is piecewise linear and transverse to top and bottom so the zero extensions are legitimate energy tests. By interior strict positivity of a nonnegative nontrivial solution, also applied after Neumann reflection, $w_j>0$ on the fluid side near the rim including its open Neumann side.


## 4. Positivity excludes finite derivative energy

In §§4–5 write $k$ for the frequency of each individual graph, varying in a fixed compact subinterval of $(0,\infty)$. This argument uses the true changed edge and applies also to high angular orders below. Suppose a real projection of $v$ is positive on the fluid side near the rim. For that one graph choose
\[
     \pi/2<\alpha'<\min(\pi,\pi-\arctan f'_j(R)),\qquad
                     \lambda=\pi/(2\alpha')<1 .
\]
The sector $0<\theta<\alpha'$ lies in the fluid for small positive $\rho$. Choose a positive multiple of
\[
          B=(1+C\rho^2)\rho^\lambda\cos(\lambda\theta)
\]
as a lower barrier. It has zero Neumann data on the plane and vanishes at the inner angular ray $\alpha'$. The Laplacian of the correction is $4C(\lambda+1)\rho^\lambda\cos(\lambda\theta)$, so $(\Delta+P)B\ge0$ with $C$ large and small enough radius. On the outer arc of this smaller sector the positive multiple can be chosen below the given positive projection. The same energy maximum principle, using finite energy at the vertex, gives $v_{\rm proj}\ge cB$ there. The constants need not be uniform in $j$ or in $m$.

At $r=R-t$ choose $x=-C_1t$ on a fixed interior ray of that sector with $\theta>\pi/2$. By choosing the ray close enough to $\pi/2$ we have $-C_1t<f_j(R-t)$ for small $t$. The projected value there is at least $c t^\lambda$ whereas $u_m$ is zero at the upper graph. Thus
\[
     \int_{-C_1t}^{f_j(R-t)}|\partial_xu_m|^2\,dx
                                       \ge c' t^{2\lambda-1}.
\]
An energy derivative would contradict this. In fact $V=\partial_x U_m$ has zero trace on the visible plane. In a sufficiently small sector with the actual graph angle $\alpha_j(\rho)$ the angular Poincaré inequality from that zero ray gives $\int |V|^2/\rho^2\le C\int |\nabla V|^2$ locally, including the factor $r$ bounded away from zero. On the displayed vertical segments $\rho\le C_2t$, so the left side dominates a multiple of $\int_0^\delta t^{2\lambda-3}dt=\infty$.

## 5. All high azimuths at once

It remains essential to exclude $m=m_j\to\infty$, since (S1) does not preserve a bound such as (G6). In fact the following sign argument at high $m$ is uniform for every radial graph with the same disk and a common height bound $H>0$, regardless of slope. Each individual rim slope need only be finite for §4.

Use a fixed cylinder $r<2R$, $-A<x<h(u)$, where $A=300R+2H+1$. Use a much larger fixed truncating hemisphere enclosing that cylinder and all auxiliary neighborhoods below. On that hemisphere the even DtN has nonpositive real part. For $m$ greater than twice $k$ times the truncation radius the mixed form is uniformly coercive on the $m$th azimuth. Indeed the angular gradient term controls the truncated $L^2$ norm with factor $m^2$ divided by the squared truncation radius. This uses no extension estimate. The scattered mode $S_m=U_m-e^{im\varphi}J_m(kr)$ is outgoing and has graph data $-e^{im\varphi}J_m(kr)$. Lift these data by multiplying that negative incident by a fixed smooth cutoff equal to one throughout $r\le R$, $|x|\le H$, supported inside $r<3R/2$ and well within the truncation, regular on the axis. The lift is rotationally radial apart from the given mode. Coercivity on the zero-trace remainder gives
\[
      \|S_m\|_{H^1}\le C(1+m)^2\frac{(3kR/4)^m}{m!}.              \tag{S3}
\]
The Bessel estimate follows by the convergent series starting at $(kr/2)^m/m!$ and differentiation of the harmonic factor $(z+iy)^m$, with uniform constants on the fixed ball for large $m$. The correction relative to the leading Bessel term is $O(1/m)$ uniformly for $0\le r\le2R$. The lift is zero near the truncating sphere so no large-radius incident estimate is used.

On the cylinder side $r=2R$ up to $x=0$ the scattered solution is controlled in supremum by the same right side, by uniform interior estimates, using even reflection through the visible plane. The incident radial part there is at least $(kR)^m/(2m!)$ for large $m$. On the bottom disk use the ball of radius $128R$ centered at $(-A,0,0)$, a fixed distance from the graphs. Along any radial horizontal line through its center the scattered field extends holomorphically in complex signed radius to $|r|<16R$ with the same bound up to a constant, by Green's formula on that ball. Indeed the distance in the kernels is the branch of the square root positive on real pairs and stays uniformly nonsingular on this smaller disk. The enclosing truncation is chosen to leave an interior neighborhood of the Green sphere. At the center all transverse Taylor polynomials of degrees below $m$ vanish by the angular order. Cauchy's estimate therefore gives on the bottom $0\le r\le2R$
\[
       |S_m|\le C(1+m)^2\frac{(3kR/4)^m}{m!}
                                      (r/(8R))^m .
\]
This is smaller than half the incident radial part for every $0<r\le2R$ when $m$ is sufficiently large. The bounds are uniform in $j$.

Thus $\Re u_m>0$ on the side and bottom away from the axis. Test the radial equation by its negative part with the measure $r\,dr\,dx$. The angular potential $m^2/r^2-k^2$ is positive, the graph value is zero and the exterior plane condition is Neumann. This test is permitted also at the axis by the finite angular-energy integral, or by applying the variational form to the negative part times $e^{im\varphi}$. Hence $\Re u_m$ is positive in the fluid away from the axis. Section 4 excludes an energy derivative for all these $m$. Only finitely many orders now remain and each is handled by §3, proving the claim.

For each resulting fixed $f_j$ a sufficiently small smooth nonrotational perturbation also leaves (G2) invertible by norm continuity under a smooth graph pullback on the fixed disk. The perturbation size need not be uniform in $j$. The role of radial symmetry here was to test the actual meridional channel, not to impose it on every completion. Neither sign argument shows the intensity of every mode lies in a prescribed Hankel phase sector for arbitrary graphs. The argument does not rule out a genuine real pole at a different radial reference, or furnish a uniform gap for unrestricted nonradial graphs.

