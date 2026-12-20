# A sign obstruction for every meridional channel, with no gradient bound on edge changes

Author proof. Use the true oblique graph problem (G2) and the mixed edge map (G1) in [mirror-grazing.md](mirror-grazing.md). This result drops both the derivative bound and (G6) for localized radial changes. The purpose of the angular modes is to test a necessary homogeneous pole. They are not alternative illuminations claimed to solve CB.

## 1. Statement

Let $f_0(r)$ be a fixed real smooth radial graph on $0\le r\le R$ with $f_0(R)=0$ and $f_0(r)=p_0(r-R)$ near $R$, $p_0>0$. At a fixed real $k>0$ suppose the outgoing homogeneous oblique problem (G2) has no kernel on this reference. Write $L_f=\{x<h(u)\}$, $h=f$ on $r<R$ and $h=0$ on $r\ge R$, $r=|u|$. Suppose each radial $f_j$ is smooth, $f_j(R)=0$, $f'_j(R)>0$ and
\[
 \begin{split}
 &f_j=f_0\quad\text{for }0\le r\le R-\epsilon_j,\qquad
                  f_j<0\quad\text{for }R-\epsilon_j<r<R,\\
 &\epsilon_j+\|f_j-f_0\|_\infty\longrightarrow0.                  \tag{S1}
 \end{split}
\]
There is no uniform bound on slopes, curvatures or higher derivatives. For every sufficiently large $j$ the entire homogeneous kernel (G2) is zero. Equivalently no nonzero outgoing singular mixed field in $\mathscr S_j$ has an identically zero equatorial far field. Thus the spectral pole cannot be produced by arbitrarily concentrated radial changes at a sharp edge even if the boundary turns rapidly there. This is a claim about the full homogeneous problem, before asking for the constant-amplitude horizontal plane.

The reference condition is available for any smooth radial shape of the indicated kind after an arbitrarily small change of overall scale, by the isolated-pole proof in [oblique.md](oblique.md). For example on the unit disk start with $(r^2-1/4)(r^2-1)$ times a positive smooth factor making the graph exactly $r-1$ near its outer edge. It is smooth at the axis if the factor is constant near zero. The positive hidden cap has radius $1/2$, and both slopes at the circles are transverse. Radii and hidden height can be scaled simultaneously to any chosen sufficiently small interval of large scales, avoiding a discrete exceptional set. The unperturbed negative annulus can therefore have normal macroscopic thickness. In (S1) one can keep the rim slope exactly one, replace its straight germ by the compatible parabolic germ $(r^2-R^2)/(2R)$ using a convex cut-off, and superimpose arbitrarily rapidly oscillating negative variations supported strictly inside the changing strip. No uniform angular-frequency truncation is imposed.

## 2. The modal test

Use $m\ge0$ and its complex azimuth $e^{im\varphi}$. The sign of $m$ is immaterial. Let $U_m$ be the genuine mixed total field in $L_f$ with incident $J_m(kr)e^{im\varphi}$, with graph Dirichlet zero, plane Neumann zero and outgoing correction at the negative end via even reflection. Here $J_m$ is the ordinary Bessel function, regular at zero. This is the $m$th azimuthal component of the actual unit plane $e^{ikz}$ up to its nonzero coefficient $i^m$ for $\varphi=\arg(z+iy)$. The mixed total exists by the usual truncated variational problem with even DtN, coercive up to compact terms and with zero kernel by the imaginary flux and Rellich. Write $U_m=e^{im\varphi}u_m(r,x)$.

For radial $f$ a nonzero (G2) solution in this mode exists precisely if $\partial_x U_m$ has finite energy through the rim. One implication follows from the chain rule in [mirror-grazing.md](mirror-grazing.md). The derivative is nonzero, since otherwise the total would equal the horizontal incident field on each vertical line, impossible on the entire graph. If it is in the energy space the weak equation has no edge source by the same logarithmic cut-off proof. For the converse, the primitive argument of [oblique.md](oblique.md) takes a nonzero $V$ in (G2) to an outgoing $W$ with $W_x=V$ and $-W|_{x=f}$ a nonzero planar Helmholtz solution on the disk. The construction commutes with rotations. For clarity the primitive uses a cutoff of the odd end, then a compact vertical primitive of its odd Helmholtz source and the outgoing potential, followed by vertical integration into $L_f$. On the graph the chain rule gives $(\Delta_u+k^2)W(f,u)=\operatorname{div}(b\zeta)-NV=0$. If that trace vanished, $W$ would solve the homogeneous mixed problem, since its $x$ derivative is zero on the exterior plane. Therefore the trace is a nonzero multiple of $J_m(kr)e^{im\varphi}$ by regularity at the center. Mixed uniqueness gives the claimed correspondence. If there is any nonzero kernel, some angular component is nonzero by Fourier completeness.

## 3. A positive projection on a fixed outer arc for each bounded order

Near the reference edge put $r-R=\rho\cos\theta$, $-x=\rho\sin\theta$. The fluid section is $0<\theta<\alpha_0=\pi-\arctan p_0$. The graph is at $\alpha_0$ and the visible plane at zero. Put $\sigma_0=\pi/(2\alpha_0)\in(1/2,1)$. For each fixed $m$ the real and imaginary parts of $v=\sqrt r\,u_m$ satisfy
\[
    (\partial_r^2+\partial_x^2 + P(r))v=0,\qquad
    P(r)=k^2+(1/4-m^2)/r^2 .
\]
The mixed boundary conditions remain Dirichlet and Neumann. At the reference solution
\[
           v=A_m \rho^{\sigma_0}\cos(\sigma_0\theta)
                          +O_{C^1_\theta}(\rho^\gamma),
      \quad 1<\gamma<\min(2,3\sigma_0),\qquad A_m\ne0.             \tag{S2}
\]

Indeed set $t=-\log\rho$. On the resulting half-strip
\[
             v_{tt}+v_{\theta\theta}=-e^{-2t}P v .
\]
By physical finite energy and the angular Poincaré inequality $v$ belongs to $H^1$ there. Choose a fixed large $T$. Expand in the orthogonal cosines of frequencies $\lambda_n=(2n+1)\sigma_0$, $n\ge0$, with the indicated mixed endpoints. For frequency $\lambda$ the scalar coefficient is the homogeneous term with its value at $T$ times $e^{-\lambda(t-T)}$ plus the Dirichlet half-line Green integral of the right side. Its kernel is
$-(e^{-\lambda|t-s|}-e^{-\lambda(t+s-2T)})/(2\lambda)$.
The $L^2_\theta$ forcing is $O(e^{-2t})$ uniformly by the $H^1$ bound in the strip. Thus the terms with $n\ge1$ together are $O(e^{-\gamma t})$ in $L^2_\theta$ by the convolution bound with $\lambda_1$. The term $n=0$ is a multiple of $e^{-\sigma_0t}$ up to $O(e^{-2t})$ by integrating separately on either side of $t$. On unit strips the remainder has the same $O(e^{-\gamma t})$ bound in $H^3$ by the local Laplace estimates, since the forcing has $H^1$ norm $O(e^{-2t})$. At each side reflect evenly or oddly, extending $P$ evenly there so it stays Lipschitz. This proves the stated angular control by embedding. It also gives finite $H^2$ for the remainder in physical coordinates: the squared second derivative on a unit logarithmic strip has integral bounded by $C e^{(2-2\gamma)t}$. Therefore $A_m=0$ would give an energy $\partial_xU_m$ and contradict the reference condition of §1.

Use the real projection making $A_m$ positive. On a sufficiently small fixed arc $\rho=\rho_0$ this projection of $v$ is positive up to the Dirichlet endpoint and has strictly negative angular derivative there. This follows from (S2) including the angular derivative and the exact zero at the endpoint.

For each fixed $m$ the true solutions for $f_j$ converge in $C^1$ on that arc up to both endpoints. Here is why this does not need derivative control in (S1). In a fixed neighborhood of the rim all changed graphs lie below the plane, so extend mixed totals by zero across the graph to a common larger local domain with plane top there. The graph has zero trace. The rest of the truncated domain is fixed. Such a common Lipschitz domain may use a smooth upper envelope of the fixed graph interpolating to zero just inside the fixed negative band. The extensions preserve their $H^1$ norms. If their norms were unbounded, normalize to unit $H^1$ norm. Compactness gives weak $H^1$ and strong $L^2$ convergence, with zero limit above the reference graph. Testing away from the shrinking rim gives the homogeneous mixed problem for the restriction to the limiting domain, including its fixed outgoing DtN. The rim is removable from these energy tests by the logarithmic cut-offs already described. The zero-trace condition follows either locally off the rim or from the extensions. Mixed uniqueness forces the weak limit to be zero. The real energy inequality using the nonpositive real DtN and the normalized right side tending to zero then forces the gradients to zero, a contradiction. Thus the norms are bounded and the same argument identifies the limit with the reference mixed total. The chosen arc has a fixed neighborhood where all domains coincide for sufficiently large $j$. Interior and homogeneous boundary estimates there give the claimed $C^1$ convergence.

It follows that the chosen scalar projection stays positive on the entire fixed arc except for the common Dirichlet endpoint. Shrink $\rho_0$ at the outset so the mixed maximum principle holds within this arc for $v$ independently of $j$. Indeed the negative part with zero Dirichlet data on the graph and on the arc may be extended by zero to the negative $x$ half-disk and then evenly across its diameter. Dirichlet Poincaré on the whole disk costs $C\rho_0^2$, which dominates the bounded positive part of $P$. Testing the weak equation by that negative part gives positivity in the fluid, strict in its interior by the strong maximum principle for nonnegative solutions. The portion of fluid adjoining the rim is connected to the outer arc. In the meridian section it contains the region just below the visible plane ray, and near the rim it is the side below the single graph. This proves positivity near the rim, including the Neumann side by reflection.

## 4. Positivity excludes finite derivative energy

This argument uses the true changed edge and applies also to high angular orders below. Suppose a real projection of $v$ is positive on the fluid side near the rim. For that one graph choose
\[
     \pi/2<\alpha'<\pi-\arctan f'_j(R),\qquad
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

It remains essential to exclude $m=m_j\to\infty$, since (S1) does not preserve a bound such as (G6). In fact the following sign argument at high $m$ is uniform for every radial graph with the same disk and a common height bound $H>0$, regardless of slope. We need only $f'_j(R)>0$ in §4.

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

For each resulting fixed $f_j$ a sufficiently small smooth nonrotational perturbation also leaves (G2) invertible by norm continuity under a smooth graph pullback on the fixed disk. The perturbation size need not be uniform in $j$. The role of radial symmetry here was to test the actual meridional channel, not to impose it on every completion. Neither sign argument shows the intensity of every mode lies in a prescribed Hankel phase sector for arbitrary graphs. Large changes of the graph on a fixed radial interval remain outside this obstruction.

