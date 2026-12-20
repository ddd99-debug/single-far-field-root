# Equatorial radiation from the mixed edge and an obstruction for real rims

Author proof for the graph experiment of HM. The frequency $k>0$ is real. In the notation of [oblique.md](oblique.md) take a round opening $D=\{|u|<R\}$, smooth $f$ on $\bar D$ with $f=0$ at the rim, $h=f$ inside $D$ and zero outside, $L=\{x<h(u)\}$. Write $b=\nabla f$, $J=(1+|b|^2)^{1/2}$ and $N=J\partial_\nu=\partial_x-b\cdot\nabla_u$ on the graph, with $\nu$ out of $L$. All the assertions below permit either sign of $f$ inside. The application has a positive hidden cap, a negative annulus and an exactly right-angle outer crossing.

## 1. A one-dimensional map of the genuine exterior problem

Let $\mathscr S$ consist of Helmholtz solutions $Z$ in $L$ square integrable on every bounded part **including up to the rim**, smooth up to each open face, with
\[
             Z=0\text{ on the graph},\qquad Z_x=0
                     \text{ on the exterior plane}.
\]
At infinity use the genuine three-dimensional outgoing condition on the even reflection outside an enclosing sphere. Impose no finite energy at the rim. Define
\[
                     \mathscr G Z(\theta')=F_Z(0,\theta'),
                                \quad \theta'\in S^1 .             \tag{G1}
\]
Here $F_Z$ is the actual FF4 pattern of that outgoing end. This is a complex function on a circle.

The obstruction tested is the kernel of the outgoing problem
\[
 \begin{split}
   (\Delta+k^2)V&=0\ \text{ in }L,\qquad
    V=0\ \text{on the exterior plane},\\
          NV&=\operatorname{div}_u(b\zeta),\qquad \zeta=V|_{x=f}.
                                                                    \tag{G2}
 \end{split}
\]
Use finite $H^1$ norm on bounded truncations and the outgoing odd extension at infinity. The precise connection with the physical experiment needs only a necessity argument. At a true mirror match $U$ in $L$ is zero on the graph and $U_x=0$ on the visible exterior plane by continuation. Since the original unit plane is independent of $x$, $V=U_x$ is outgoing. The graph chain rule for $(\Delta_u+k^2)U(f(u),u)$ gives $\operatorname{div}(b\zeta)-NV=0$. The true field is smooth at the rim and makes $V$ an energy solution there. If $V$ were zero then $U$ would equal the prescribed plane on each downward vertical line by the radiation tail, impossible at the wall. Thus the absence of (G2) excludes a true match, regardless of the rest of the wall. The converse is not asserted.

**Equivalence for the spectral test.** The complex dimensions satisfy
\[
                   \dim\ker\mathscr G=\dim\ker(\mathrm{G2})<\infty.  \tag{G3}
\]
This claims equality only at the level of the homogeneous kernel. It neither supplies the plane in (O4) nor ensures a complete second zero surface.

### The transpose

Cut at a fixed large centered sphere and use the odd outgoing hemisphere DtN of [oblique.md](oblique.md). In the energy space with zero trace on the exterior plane the bilinear form of (G2) is
\[
 \int(\nabla V\cdot\nabla Y-k^2 VY)+\int_D b\zeta\cdot\nabla y
                  -\int_{\rm hemisphere}(\Lambda^- V)Y,\qquad
                      y=Y|_{x=f}.                                 \tag{G4}
\]
The middle term is by duality of the zero-extended $H^{1/2}$ traces on the Lipschitz graph. The DtN is symmetric in the bilinear convention. Its real part in the sesquilinear convention is nonpositive for real $k$, as checked below. The real part of the middle term on $Y=\bar V$ equals $-\frac12\int_D\Delta f|\zeta|^2$. This follows by smooth approximation on the entire plane with a smooth bounded extension of $b$. Volume and trace compactness therefore give a Fredholm problem of index zero. Indeed adding a large real mass makes the form coercive by the trace interpolation estimate. Thus the kernel dimension equals the dimension of its bilinear transpose, which still uses the outgoing DtN, not its complex conjugate.

On the open graph the transpose condition is
\[
                 NY=-b\cdot\nabla y,\qquad\text{equivalently}\quad
                           (1+|b|^2)Y_x=0.                        \tag{G5}
\]
It has Dirichlet data on the exterior plane. Energy solutions are smooth up to each open face. For the graph this follows also directly by flattening vertically on a relatively compact patch and applying tangential difference quotients to the weak equation. The real part controls the localized $H^1$ norm up to the $L^2$ term by the same middle-term identity. The differentiated coefficient terms are bounded in the dual of this space by the known $H^1$ norm on a slightly larger patch, since the trace term uses one tangential derivative between two $H^{1/2}$ traces with smooth factors. Commuting a cut-off across that first order term gives order zero on the trace. Induction yields all tangential derivatives in $H^1$, and the elliptic equation recovers the normal derivatives. Conversely an energy solution satisfying (G5) away from the rim, zero exterior plane trace and the correct outgoing condition satisfies the weak equation. One may cut bounded energy tests off the rim by logarithmic cut-offs of vanishing $H^1$ cost in three dimensions, then approximate general tests by bounded truncations. The cut-offs in tubular distance $\rho$ have derivative $O(1/(\rho|\log\epsilon|))$ on $\epsilon^2<\rho<\epsilon$. The boundary pairing is continuous on the energy space, so this introduces no line term.

Differentiation sends a transpose solution to $Z=Y_x\in\mathscr S$. On the exterior plane $Y_{xx}=0$ by the PDE and its Dirichlet condition. The outgoing far field of the derivative is $ik\theta_x F_Y$ by differentiating the far expansion from a large Green sphere. Thus $\mathscr G Z=0$. The map is injective by decay on each downward line.

### An outgoing primitive of a dark mode

Conversely let $Z\in\mathscr S$ have zero (G1). Multiply its even outgoing end by a radial cut-off zero near the truncating sphere, one near infinity. Denote the resulting global smooth field by $Z_0$ and put $s=(\Delta+k^2)Z_0$. This source is compact and even in $x$. The planar compact function $g(u)=\int_{\mathbb R}s(x,u)\,dx$ has Fourier transform zero on $|\xi|=k$ by (G1) and the outgoing representation of $Z_0$. Thus $g=(\Delta_u+k^2)\psi$ with $\psi$ smooth compactly supported. Indeed solve with the two-dimensional outgoing fundamental solution, whose cylindrical far field is a nonzero constant times $\widehat g(k\theta')$. Vanishing makes this solution zero outside a large circle by the outgoing Fourier–Hankel expansion there. Interior smoothness follows from the smooth source. This use of a planar auxiliary inverse leaves the physical radiation law in dimension three unchanged.

Subtract $\rho(x)\psi(u)$ from $Z_0$, where $\rho$ is real, even, smooth, compactly supported and has integral one. Its new source $\widetilde s$ has zero vertical integral. Therefore $s_1(x,u)=\int_{-\infty}^x\widetilde s(t,u)\,dt$ is odd, compact and smooth. The outgoing $Y_0=-G_k^+*s_1$ has $\partial_x Y_0=Z_0-\rho\psi$ by entire outgoing uniqueness. It is odd and is the required primitive near infinity.

Continue from a sufficiently negative fixed plane $x=-A$ by setting
\[
                 Y(x,u)=Y_0(-A,u)+\int_{-A}^x Z(t,u)\,dt
\]
for $-A<x<h(u)$, retaining $Y_0$ below. The Helmholtz residual is independent of $x$ and zero initially. By continuation $Y=Y_0$ at the negative exterior end and $Y$ has the required zero trace on the entire exterior plane: on this connected open plane piece, $Y$ extends analytically locally through it because $Z$ does by Neumann reflection and the primitive has analytic initial data on each local lower slice. Its boundary value there is zero near infinity.

The crucial regularity is $Y\in H^1$ through the edge. On any bounded subgraph strip and its slight enlargement, interior Caccioppoli on balls of radius comparable to the boundary distance gives
\[
            \int (h(u)-x)^2|\nabla Z|^2\le C\|Z\|_{L^2}^2
\]
with the right side on the enlargement. Use a bounded-overlap Whitney cover and the comparability of vertical and Euclidean distance on a Lipschitz graph. For a fixed vertical segment the Hardy inequality
\[
 \int_{-A}^{h}\left|\int_{-A}^x g(t)\,dt\right|^2dx
                   \le 4\int_{-A}^{h}(h-x)^2|g(x)|^2dx
\]
follows by integration by parts up to $h-\epsilon$, dropping the nonpositive end term and applying Cauchy–Schwarz. Apply this with each horizontal derivative of $Z$ at fixed $x$. The primitive and $Y_x$ already have the required local $L^2$ bounds. Thus (G5) holds in the energy formulation. This proves surjectivity of the differentiation map and completes (G3).

In particular the right-angle edge does **not** justify applying usual mixed uniqueness directly to $Z$. Its mixed singular order $-2/3$ is square integrable. The argument instead tests the independently prescribed complete equator.

## 2. A uniform obstruction even with large curvature at the opening

Here is an actual class in which no nonzero mixed edge solution has a dark equator. Take $f_j\to f_0$ uniformly on the closed disk, with zero rim values, common Lipschitz bound $B$, each smooth through the rim. Assume
\[
     (\Delta f_j)^+\le C_0+\frac{\varkappa}{R-|u|},
                 \qquad \pi(B^2+2)\varkappa<1/2 .                 \tag{G6}
\]
No convergence of derivatives is required. Suppose $k_j\to k>0$ and (G2) has zero kernel at $(f_0,k)$. Then for all sufficiently large $j$ the entire map (G1) on $\mathscr S_j$ is injective, with no angular cutoff. This is a statement at the spectral step, stronger in its conclusion there than testing only the physical direction in (O4).

To prove it use the graph-flattened trace $\widetilde V(t,s,\phi)=V(h_j(u)-s,u)$ with $r=R-t$, $s>0$, $\phi$ the polar angle of $u$. In the half disk $s>0$, $s^2+t^2<(R/2)^2$, its value is zero at $s=0,t<0$. The fundamental theorem and Cauchy–Schwarz along the semicircle at each radius give
\[
     \int_{R-r<R/2,\ r<R}\frac{|\zeta|^2}{R-r}\,du
              \le2\pi(B^2+2)\int_{L_j\cap B_{R_*}}|\nabla V|^2.    \tag{G7}
\]
Here $R_*$ is any fixed radius containing this bounded coordinate neighborhood well inside the truncating sphere. In detail, integrate $|\widetilde V(\rho,0)|^2\le\pi\int_0^\pi|\partial_\theta\widetilde V|^2d\theta$ against $d\rho/\rho$ in the $(t,s)$ section, use $R/2\le r\le3R/2$ and $r\le R$ on the contributing boundary, then the squared norm bound $B^2+2$ for the two-coordinate derivative under flattening. Slicing or approximation proves the estimate for every energy test.

For real $k$ the spherical DtN has negative real part on each supported degree. To verify the sign put $H(z)=z h_l^{(1)}(z)$ and $Q=|H|^2$, $z>0$. The terminating Hankel formula in [oblique.md](oblique.md) gives a polynomial in $z^{-2}$ with constant term one for $Q$. From $H''+(1-l(l+1)/z^2)H=0$ one gets
\[
 Q'''+4(1-l(l+1)/z^2)Q'+4l(l+1)z^{-3}Q=0 .
\]
The coefficients $a_j$ of $z^{-2j}$ obey
$a_{j+1}=(2j+1)(l(l+1)-j(j+1))a_j/(2j+2)$.
They are nonnegative. Hence $\Re(k h_l'/h_l)\le-1/R_*$ at $z=kR_*$. The odd extension merely restricts the degrees and halves the full sphere form.

If the conclusion failed, by (G3) pick nonzero solutions of (G2) and normalize the truncated volume $L^2$ norms to one. The real part of (G4) and (G6)–(G7) absorb the weighted term into less than half the gradient energy. The remaining graph $L^2$ term is absorbed up to a fixed volume term by
\[
          \int_D|\zeta|^2\le \delta\int|\partial_xV|^2
                                +C_\delta\int|V|^2,
\]
using a short vertical line below each graph point and increasing $R_*$ once so these lines all fit. Consequently the truncated $H^1$ norms are uniformly bounded. For radial $f_j$ this also bounds the possible angular order of any zero-output mode. A single Fourier order $m$ of $V$ contributes at least $m^2/R_*^2$ times its volume norm squared to the gradient. This cutoff is only a preliminary estimate. It does not rule out the lower orders.

Extend the bounded sequence to the fixed local box by reflection in the Lipschitz graphs, with the same extension away from their variations. Uniform boundedness follows from the bound on the differential of $(x,u)\mapsto(2h_j(u)-x,u)$ and its absolute determinant one. Use a cut-off near the graph portion containing the disk and the ordinary fixed-domain extension elsewhere. Extract a weak $H^1$ and strong $L^2$ limit, whose restriction to the limiting truncated domain has norm one in $L^2$ by convergence of the domains in measure. The graph traces converge strongly in $L^2$ by compactness at the fixed graph and
\[
 \|\zeta_j-\widetilde V_j(h_0,\cdot)\|_2^2
     \le \|h_j-h_0\|_\infty\,\|\partial_x\widetilde V_j\|_2^2,
\]
where here tildes denote the common extensions. The exterior trace stays zero.

In passing to the weak equation it is important **not** to assume that $b_j\otimes b_j$ converges to $b_0\otimes b_0$. First test away from the rim. To test an arbitrary smooth compact trace on the open graph take a test constant along vertical segments through the whole thin displacement, so its graph gradient is fixed. Then $b_j$ converges weak-star in $L^\infty$ by uniform convergence of the heights, and the strong trace convergence suffices. The volume terms converge by weak convergence and the vanishing measure of the changes. The hemisphere map converges in norm by the spherical expansion of [oblique.md](oblique.md). Interior tests and the local graph trace tests suffice for the weak equation off the rim, and the logarithmic cut-off argument following (G5) applies to the limit. The resulting nonzero solution at $(f_0,k)$ is impossible. This proves the full injectivity claim.

## 3. Nonvacuity in each azimuth and a physical collar family

When $f$ is radial, $f'(R)=1$ and the criterion of §2 applies, the radiation in each integer azimuth $m$ is genuinely nonzero for the singular channel. The equatorial image in that mode has dimension at most one by rotational covariance, hence the domain of that mode in $\mathscr S$ has dimension at most one by injectivity. To see it is nonempty, take polar coordinates in the $(r-R,-x)$ plane from the positive first ray. On the lower fluid side the angular interval is $0<\theta<\alpha(\rho)$ with $\alpha(0)=3\pi/4$. Put $\sigma=2/3$ and cut off
\[
 Z_s=e^{im\phi}\rho^{-\sigma}
          \cos\left(\frac{\pi\theta}{2\alpha(\rho)}\right)
\]
radially near the rim. It has the exact mixed traces on the open faces. The forcing $(\Delta+k^2)Z_s$ away from the rim is $O(\rho^{-\sigma-1})$, since the frozen transverse term cancels and the radial-coordinate factor $1/r$ is smooth here. This forcing defines a continuous functional on energy tests vanishing on the graph, by the angular inequality $\|v/\rho\|_2\le C\|\nabla v\|_2$ in the local sector, using the Dirichlet endpoint and $\sigma<1$. Solve the mixed outgoing energy problem with its negative, imposing Dirichlet on the graph, Neumann on the plane and even DtN. Existence follows by Fredholm theory and uniqueness by imaginary flux and Rellich. The sum is a solution in $\mathscr S$, since the rim is not in the open domain and no equation was required there. It cannot be zero because $Z_s$ is not $H^1$ up to the rim. This gives an actual one-dimensional channel and a nonzero complex response in *every* azimuth. No normalization-uniform lower bound in $m$ is asserted.

Here is a family in which (G6) holds with the prescribed rim slope, a fixed-size opening and a macroscopic hidden cap. Start from any smooth radial $f_0$ positive on $r<R/2$ and flat zero on $R/2\le r\le R$. Choose the overall scale so that $k=1$ is not a pole of (G2) there. Such scales occur in every interval, including arbitrarily large intervals, by the isolated-frequency proof in [oblique.md](oblique.md), since scaling the whole graph is equivalent to scaling frequency. The limit is only a reference graph for the operator. No limiting CB compactness or limiting distinct obstacle is asserted.

Take a smooth nonincreasing $\Theta$ equal to one on $(-\infty,-1]$ and zero on $[0,\infty)$, and let $\epsilon_j\downarrow0$. In $t=R-r<\epsilon_j$ put
\[
 f_j=-A_j(t),\quad
 A_j(t)=\int_0^t(1-s/R)\Theta(\log(s/\epsilon_j)/L_*)\,ds,
                  \qquad a_j=A_j(\epsilon_j).
\]
On the rest of the disk put $f_j=f_0+a_j\varphi(r)$ where $\varphi$ is smooth radial, positive for $r<R/2$, zero simply at $R/2$, negative beyond and equal to $-1$ for $r>3R/4$. The definitions match smoothly. The slope at $R$ is one and near there the graph is precisely $(r^2-R^2)/(2R)$, the compatible parabolic profile of [mirror-bands.md](mirror-bands.md). On the new transition
\[
             (R-r)(\Delta f_j)^+\le C\epsilon_j/R+
                                                \|\Theta'\|_\infty/L_* .
\]
This follows from $f_{j,r}=A_j'$, $f_{j,rr}=-A_j''$. Fix an upper bound $B$ for the gradients, independent of $L_*$ and large $j$. Choose $L_*$ large enough and then $j$ large enough for (G6), using the bounded second derivatives on the rest of the graph. The curvature can diverge near the rim, the gradients do not converge uniformly and the incident problem remains at a fixed finite scale. The proof has excluded nonzero grazing-dark solutions even before imposing an angular atom.

These examples also permit genuinely nonrotational graph perturbations. For example add $\lambda_j p(r) z$ with
\[
         p(r)=(r^2-R^2/4)^2\exp[-R^4/(R^2-r^2)^2]
\]
and value zero at $r=R$. Use $0<|\lambda_j|$ sufficiently small for each $j$ and tending to zero. This preserves the inner root, all outer jets, signs and (G6). There is no infinitesimal rotation tangent on any open subpatch. More generally on $x=a(r)+P(r)z$ with $P P'\ne0$, the tangency identity for $l+\Omega\times X$ has at fixed radius a third angular harmonic from $P P' z^2(\Omega_z y-\Omega_y z)/r$, forcing $\Omega_y=\Omega_z=0$. The second harmonic then forces $l_y=l_z=0$ and the first and constant force $\Omega_x=l_x=0$. Identities on open arcs suffice because the expressions are trigonometric polynomials. Here $p p'$ is nonzero on a dense open set.

For a legal completion continue the parabola just outside $R$ with the same flat perturbation and use an upper elliptic paraboloid sufficiently high above all graphs. Before a larger projection radius $b_*>R$, join both graphs to $x=H+\delta z\pm\sqrt{b_*^2-r^2}$ near the outer fold, with $H$ large and $\delta\ne0$ small, by the common convex cut-off construction in [mirror-collar.md](mirror-collar.md), §5. The signs, ordering, single-sidedness and exterior paths follow just as for that construction. The analytic interpolation transitions cannot have a rotational subpatch by continuation to the nonrotating endpoint jets. These are real finite bodies with the same lower-graph obstruction. The auxiliary angular decomposition above refers to the radial reference members only. The perturbed exclusions use the full map and not a truncation to azimuths.

The conclusion remains confined to the stated family. In particular (G3) allows a search for a real pole by looking for **all** equatorial zeros of a single nontrivial mixed edge solution. Even if such a mode were found elsewhere, the kernel would still have to generate the prescribed plane in (O4), produce a regular true wall through the edge, and attain the second exposed zero face. None of these requirements can be replaced by a one-mode equatorial cancellation.

