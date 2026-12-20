# What the exterior pressure equation alone can force inside the material intersection

Author proof for HM (5). This variant uses a different collar assumption from [mirror-collar.md](mirror-collar.md). It requires neither an actual hidden return nor a fictitious continuation through $I$. A sufficiently shallow analytic negative annulus forces two-phase Dirichlet modes in $A\cap MA$, not merely in a chamber of fluid, and confines all remaining sources to the original hidden aperture.

## 1. Hypotheses and claim

Use the HM two-graph geometry with $A$ between $f$ and $g$. Write $I=\{x=0,r<r_i\}$, $L=\{r_i<r<r_o\}$ in the $u$ plane, and
\[
        K=A\cap MA=\{u\in L,\quad f(u)<x<-f(u)\}.
\]
Assume transverse smooth roots of $f$ on the two circles and $f<0$ on $L$, positive at smaller and larger radii. In particular $K$ is Lipschitz. Use the remaining sign and interface conditions of HM. Let $D(u)=\min\{D_*,(r-r_i)/8\}$ on $L$ with $D_*>0$ fixed. Assume that over $|u'-u|<2D(u)$ the lower wall is a graph and the fluid strip
\[
             0<f(u')-x<2D(u)
\]
belongs to $(G_A\cap\{x<0\})\cup E$. This holds if the disks stay inside the projection, since every positive fluid point below this graph is then in $E$. For every $u\in L$ require
\[
 \begin{split}
  &|f(u)|\le \varepsilon_0 D(u),\\
  &v\longmapsto \frac{f(u+D(u)v)-f(u)}{D(u)}
      \ \text{holomorphic on } |v_j|<3,\quad \sup|\nabla_v(\cdot)|\le\varepsilon_0 .
                                                                    \tag{F1}
 \end{split}
\]
Use one sufficiently small absolute $\varepsilon_0>0$. No smallness assumption is made on the incident frequency times $D_*$ or on total size. The actual plane is $e^{iz}$ in normalized units.

**Claim.** If $Ta=\beta$ for an input in $L^2(I)$ in (3), then $1$ is a Dirichlet eigenvalue of $K$ with at least two independent real eigenfunctions even in $x$. When $JA=A$ they can also be taken $J$-even. Moreover $Z-p$ on $E$ is an outgoing single layer supported on the **planar disk** $\bar I$ with a compact $H^{-1/2}$ planar density, whose value on $I$ is twice the aperture derivative in the positive $x$ direction, in the convention $G=e^{i|X|}/(4\pi|X|)$. Both conditions hold simultaneously. This does not identify a positive half-chamber realizing the required input.

In particular $2\|f\|_{L^\infty(L)}\le\pi$ rules out every $a$, even when the widths in the true comparison chambers are large. Indeed apply the one-dimensional Dirichlet inequality on each vertical interval of $K$, with equality in total energy impossible since the zero extension would have all horizontal derivatives zero. More generally any violation of the indicated full multiplicity suffices.

## 2. The field actually supplied by (5)

On $E$ use $Z$, on $Q_-$ use $w_-$ for the claimed input. Matching the zero traces and the same-direction derivatives on $\Sigma$ glues an $H^1_{\rm loc}$ solution $W$ in
\[
                   \mathcal D=E\cup(G_A\cap\{x<0\}).
\]
At a point of $\Sigma$ strictly in the negative half the two smooth sides meet and the weak derivatives cancel by Green's formula. No point of either lip belongs to this open domain. The representation includes a finite $H^1$ norm on bounded pieces up to the lips by the weak chamber and filled-body solutions. The open set is connected in this geometry. From the negative fluid one can go to $x\ll0$ at fixed projection coordinate, with the outer wing already in $E$. On the real lower face off the inner aperture the trace is zero. This includes a full patch through $C_o$, since the positive side of the fluid there is $E$. On the exposed plane $Z$ is even by symmetry and uniqueness of its exterior problem. None of these steps has used $C_+$. At $C_i$ one has no smooth trace across the disk. Shrinking the estimates below at precisely this lip is essential.
## 3. Continuation with a local energy bound

For a center $u_0\in L$ let $D=D(u_0)$ and use the dimensionless coordinates $s=(f(u)-x)/D$, $v=(u-u_0)/D$. The real strip $s>0$ is fluid. We have the following bounds with absolute radii and constants allowed to depend on $D_*$ but not on $u_0$:
\[
  W \text{ extends across }s=0\text{ through }
       |v|<\rho,\quad |s|<\rho,\qquad
  \|\widetilde W\|_{C^1_{s,v}}\le
                C_{D_*}\|W\|_{H^1_{s,v}(0<s<1,|v|<1)}.           \tag{F2}
\]
One may take $\rho=10^{-3}$, decreasing $\varepsilon_0$ accordingly.

Lift to $e^{D z'}W$ with a fourth variable $z'$ in $(-10,10)$ in the same unit $D$. This is harmonic in the physical coordinates and its divergence coefficients in $(s,v,z')$ are an analytic perturbation of the identity of size $O(\varepsilon_0)$ by (F1). Work on the cylinder $0<s<1,|v|<1,|z'|<10$ with the bottom zero and the other boundary values of the actual lift. For a holomorphic tangential shift $v\mapsto v+\chi b$, $|b_i|<.06$, take $\chi=1$ near the bottom center and supported away from the remaining boundary, with $|\nabla\chi|\le3$. Use a radial smooth cut-off in the four coordinates from the bottom center. For real shifts this is a diffeomorphism fixing the exterior faces and preserving the zero data. For complex shifts the transformed divergence matrices are uniformly coercive. Indeed write $J=I+b(\nabla\chi)^T$ with $b$ extended by zeros. For the identity metric the matrix is $\det J\,J^{-1}J^{-T}$. The rank-one real/imaginary factorization in §3 of [mirror-collar.md](mirror-collar.md) gives strict positivity since $\sqrt{2}\,|\nabla\chi|\,|b|<.37$. The perturbation in the true coefficients is uniformly small by (F1). The boundary lift is held fixed and the pulled back weak inverse is holomorphic and bounded by coercivity. Its solution norm is at most $C_{D_*}\|W\|_{H^1}$ on the indicated fixed strip. Local homogeneous bottom estimates bound all fixed derivatives by this same right side with a fixed-order constant. Thus evaluation of $\partial_s$ at the bottom center is holomorphic in $b$ with that bound, by uniformly approximating with interior difference averages. On real shifts this is the actual $\partial_s W(0,b)$. This proves the pressure polydisc estimate uniformly down to shrinking scales.

The pulled back unlifted equation solved for $\partial_s^2$ has principal terms $-\Delta_v$ plus an $O(\varepsilon_0)$ perturbation in the absolute Taylor norm on radii $.01,.04,.04$ for $s,v_1,v_2$. This follows by (F1) and the graph metric formula, using Cauchy bounds on a larger fixed polydisc. The lower coefficients including $D^2$ have bounded norms depending on $D_*$. The majorant of §4 of [mirror-collar.md](mirror-collar.md) applies with limiting principal weight $2(.01/.04)^2=1/8$. Take a sufficiently large fixed majorant exponent depending on $D_*$. The constant multiplying the majorant is bounded by $C_{D_*}\|W\|_{H^1}$ from the preceding data estimate. Summing the series and its first derivatives on the strictly smaller set in (F2) proves the assertion. Overlapping extensions agree there by uniqueness of continuation from the real smooth zero-trace patch. Equivalently one can compare each pair along fixed transverse line segments with a common fluid interval.

Reduce $\varepsilon_0$ below $\rho/10$. The extension covers every segment from $f(u)$ to $0$ for $u\in L$ and continues slightly past its endpoints. It also covers a neighborhood through $C_o$, using centers just inside that circle with a positive lower bound for $D$. In scaled variables the $H^1$ norm on the right side of (F2) is bounded by a constant times the gradient norm by the zero-trace Poincaré inequality on vertical lines. Thus after rescaling,
\[
 \int_{|u-u_0|<\rho D/2,\ |f(u)-x|<\rho D/2}
    \big(|\nabla\widetilde W|^2+D^{-2}|\widetilde W|^2\big)
 \le C_{D_*}\int_{|u-u_0|<D,\ 0<f(u)-x<D}|\nabla W|^2.           \tag{F3}
\]
Use a disjoint selection of disks on $L$ of radii $\rho D(u)/10$ whose fivefold enlargements cover $L$. Such a selection follows by the usual descending dyadic radius selection. The enlarged disks on the right of (F3) have uniformly bounded overlap. Indeed $D$ is $1/8$-Lipschitz, so that any disks of the right-hand radii meeting at one point have comparable radii, and the disjoint smaller disks then give a packing bound. In each fivefold cover disk the entire required vertical segment lies within the left-hand region by (F1) and comparability. This proves finite $H^1$ energy of the continuation on the whole negative material lens, despite the inner lip.

## 4. Intersection modes and the planar source

The continuation makes $\partial_x\widetilde W(0,u)$ real analytic for $r>r_i$ including $r=r_o$. It is zero on $r>r_o$ by the actual exterior evenness of $Z$, hence zero everywhere on this connected planar region. Evenly reflect the continued negative solution into $x>0$, denoting the resulting field by $V$. It is Helmholtz off the closed disk $\bar I$. It has locally finite $H^1$ on all of space, including the disk rim. Indeed on the open negative half-space the pieces across the lower wall glue by continuation, and their energy up to the plane is locally finite by (F3) and the original chamber bounds. The standard even $H^1$ extension from the half-space then applies. On $K$, $V$ has zero trace on both open walls. The rims have surface measure zero. Thus $V|_K\in H^1_0(K)$ and has eigenvalue $1$ there. The real and imaginary parts are independent. Any vanishing real combination would vanish by continuation throughout the negative half-space and contradict the traveling plane plus a decaying scattered field at infinity. The same reasoning gives independence on every open part of $K$. If $JA=A$ the two solutions $W$ and $W\circ J$ agree on the negative exterior through the symmetry of $Z$ and its unique physical boundary problem, so continuation makes both phases $J$-even.

The normal derivative from $x<0$ is an $H^{-1/2}$ trace on the plane locally by Green's formula. It vanishes off $\bar I$ and on $I$ equals $h_I=a+i w_-|_I\in L^2(I)$. Its difference from the zero extension of $h_I$ vanishes. In fact no nonzero $H^{-1/2}$ distribution in the plane can be supported on the rim circle. To see this, choose smooth cut-offs equal to one near the circle in three-space, tending to zero in $H^1$. In tubular radius $d$ about the circle take one for $d\le\epsilon^2$, zero for $d\ge\epsilon$, with smooth transition bounded in derivative by $C/(d|\log\epsilon|)$. The volume factor is $O(d)\,dd$ and yields squared gradient integral $O(1/|\log\epsilon|)$. Their restrictions tend to zero in planar $H^{1/2}$ by trace. Multiplying by any smooth compact test does also, proving the assertion. In particular the sheet has no edge source.

Reflecting changes the sign of this derivative. Thus
\[
  (\Delta+1)V=-2h_I\,dS_I,\qquad
  V=p+2\int_I G(X-Y)h_I(Y)\,dS_Y .
\]
The second equality follows by global outgoing uniqueness, since the sources agree and the two reflected halves at infinity have the scattered radiation condition. The far field is $2\widehat h_I(\omega_u)$ in the unnormalized Fourier convention. Its values determine $h_I$ uniquely by compact support and the open disk of transverse frequencies. This agrees with the doubling sign in 33-mirror after taking the lower rather than upper half. The additional fact here is elimination of **all** other layers by a justified continuation from just $Ta=\beta$. No assumption of a smooth source as in 65-PC1 or of unilateral realization has been made.

If both equations in (4) hold and $A$ has a smooth true continuation collar also past $C_i$, the disk conclusion can be stronger. For example if the same small analytic graph estimates hold on fixed-size patches through $C_i$ and the full solution has the genuine zero wall on those patches, then the plane derivative is analytic there too and vanishes on all of $I$ by continuation. This reduces to the empty-source contradiction in §1 of [mirror-collar.md](mirror-collar.md). With $Ta=\beta$ alone the input need not have these properties.

## 5. Realizing the geometry without an angular obstruction by fiat

Here is one way to arrange (F1) at a quantized outer angle while leaving all actual chambers unrestricted by a small-size assumption. Take $r_i=S$, $r_o=2S$, $D_*=S/10$ and start from
\[
 \frac{f}{S}=p_*\,\frac{(r^2/S^2-1)(r^2/S^2-4)}{12}
           \left(1+\alpha\,\frac{z}{S}(r^2/S^2-4)^2\right)
                             \qquad (r\le 2.4S),
\]
where $0<|\alpha|$ is fixed sufficiently small. The outer slope is $p_*=\tan(\pi/(2m))$ for an even integer $m$ sufficiently large. The inner slope is strictly negative. The perturbation preserves the roots. The holomorphic derivative bound follows from the fixed polynomial in scaled variables with $D\le S/10$, and the real size bound follows from the inner zero and the definition of $D$. Choose $p_*$ small enough once for both bounds. At the exposed circle the acute opening of the central gap is $\pi/m$, so this choice is allowed by the basic angular condition. No assertion that all later corner conditions are paid is needed for the implication.

Take $g/S=2+.01(y^2+2z^2)/S^2$ there. For $2.5S\le r<3S$ use
\[
 \frac{x}{S}=2+.01z/S\ \pm\sqrt{1-r^2/(9S^2)}.
\]
Interpolate the graph pair by a common convex cut-off on the intervening annulus, analytic inside it and flat relative to its endpoints as in [mirror-collar.md](mirror-collar.md), §5. The lower and upper signs meet smoothly by the signed sphere parameter. On the overlap both graphs have the required order and positive lower branch for $m$ large. The material is a legal one-sided smooth connected body with connected exterior by the same vertical-fiber argument. The fold has the nonconstant linear harmonic needed to exclude any global rotation by the fold-normal test of that section. The central upper elliptic paraboloid is not rotational. For the polynomial lower graph, a tangent rigid generator would have zero horizontal rotation components by the highest-degree terms in $\nabla f\cdot(\Omega_z f,-\Omega_y f)$, since the top polynomial is a nonzero multiple of $z(y^2+z^2)^4$ with no constant direction of invariance. The axial rotation component then vanishes by the angular derivative of that polynomial, and translations vanish by the lower orders. Analytic continuation through each open interpolation interval and its endpoint jets rules out rotational subpatches there too. No special role is assigned to this example beyond making the hypotheses nonvacuous.

With $S$ large the private regions have macroscopic width, and $m$ can then be selected so that $2\|f\|_{L^\infty(L)}<\pi$. Alternatively, fix $m$ and scale $S$ arbitrarily, avoiding the discrete Dirichlet spectrum of the single scaled intersection $K/S$. The latter exclusion concerns a family of scales, not every scale. This construction is distinct from the right-angle collar result in [mirror-collar.md](mirror-collar.md). It does not prove that the first equation fails for every annular cap or that a given disk source admits a real return.

