# Phase and area of a reflected ray between two true illuminated patches

Author manuscript, original three-dimensional incident plane. This obstruction is local in the geometry except for visibility and a field bound. It handles *all* multiplicities and also a varying separation tuned to an integer phase. It applies when both scaled walls limit to the **same** patch, including families with no $C^1$ limit globally. R2213 concerns global smooth compactness, R2249 and R2269 include global marked $C^1$ convergence hypotheses on the walls. No conclusions from those manuscripts are used in this argument.

## Statement

Normalize $k=1$, $d=e_z$. Let $a\to\infty$, $h=a^{-1}$. In this note use scaled coordinates $X=x/a=(y,z)$, so the incident wave is $p_h=e^{iz/h}$ and put $L_h=h^2\Delta+1$. All scaled materials lie in a common bounded ball. Use two arbitrary original legal obstacles. Suppose the $L^2$ norms of their actual total fields in their own exterior portions of that ball with a fixed positive enlargement are $O(h^{-M})$ for some fixed $M$. This last condition is automatic, with no global regularity constants, if each material satisfies either of the following signs (the axes and origins for these signs can be chosen separately within a fixed ball):

* $(X-o)\cdot\nu\ge0$ on the entire wall;
* $((X-o)\cdot e)(e\cdot\nu)\ge0$ on the entire wall for some unit $e$.

On a fixed connected open disk $D$ of transverse coordinates write the first illuminated heights as
\[
    X_A(y)=(y,u_h(y)),\qquad X_B(y)=(y,v_h(y)),\qquad
    v_h=u_h-h g_h,\quad g_h>0.
\]
This means that below the respective graphs is clear to $z=-\infty$, and a fixed positive vertical interval immediately above each graph lies inside its material, locally uniformly on $D$. Assume $u_h\to u,\ g_h\to g$ smoothly on compact subsets. The physical vertical separation $g_h$ is allowed to tend to zero. 

**Claim.** If the full complex far fields are identical along this sequence, then on all of $D$
\[
        g=\pi m(1+|\nabla u|^2),\qquad \Delta_y u=0,
                \qquad m\in\{1,2,\ldots\}\text{ constant}.           \tag{17}
\]
In particular any nonharmonic illuminated height excludes these sequences, even at the exact leading phase resonance. No free continuation through the rest of either solid, no symmetry or regularity of the unobserved common fluid, and no hypothesis on a room eigenbasis enter. The proof gives necessary conditions only. In limits with a flat face one cannot remove the integer phase test by a divergence argument alone.

## 1. Sufficient global signs

Here are details of a polynomial bound, to remove dependence on uniform trace or extension estimates for variable walls. The vertical choice of multiplier is motivated by Chandler-Wilde, Spence, Gibbs and Smyshlyaev, [§3](https://arxiv.org/pdf/1708.08415) and its use in R247. We give a direct version for the present application.

Translate and rotate to the sign frame, write $r=|X|$, $K=h^{-1}$, and take $w$ equal to the scattered field plus a smooth radial cutoff times the original plane. It is outgoing, vanishes on the wall, and solves $(\Delta+K^2)w=f$ with $\|f\|_2=O(K)$ in a fixed annulus outside the observation ball. The cutoff is one inside that annulus, zero beyond. Take $Z=X$ for the first sign. For the second sign take $Z=(\chi X_1,\chi X_2,X_3)$, $\chi(r)=0$ on a ball containing the materials and observation ball, positive and increasing in an outer transition with $r\chi'\le1$, and identically one before reaching the source annulus. Smooth cutoffs of this kind follow by making the transition long enough in $\log r$. For the first sign write $\chi=1$ throughout.

The quadratic form of $\nabla Z$ dominates $\chi|\xi_\perp|^2+\tfrac34|\xi_3|^2$: the extra term in the second case is $r\chi' A(A+B)$, where $A=X_\perp\cdot\xi_\perp/r$ and $B=X_3\xi_3/r$, bounded below by $-|B|^2/4$ for real vectors, and use both parts for complex vectors. Choose $2\alpha=\operatorname{div} Z-\chi$, and $\beta=\max(r,T)$ for $T$ beyond the sources and transition. Write $D w=Z\cdot\nabla w+(\alpha-iK\beta)w$. Direct differentiation yields
\[
\begin{split}
 \operatorname{div}\{2\Re(\overline{Dw}\nabla w)
      +Z(K^2|w|^2-|\nabla w|^2)-\nabla\alpha |w|^2\}
   ={}&2\Re(\overline{Dw}f)+2\Re(\partial_i Z_j\,\partial_i w\,\overline{\partial_j w})
       -\chi|\nabla w|^2\\
      &+\chi K^2|w|^2-\Delta\alpha |w|^2
           +2\Re(iK\bar w\,\nabla\beta\cdot\nabla w).
\end{split}
\]
The vector is continuous across $r=T$. Beyond $T$ the volume term is $|\nabla w-iK\hat X w|^2$, and the integrated outer flux tends to zero by the outgoing expansion (on the sphere its density is $r(|\partial_r w-iKw|^2-|\nabla_{\rm tan}w|^2)+2\Re(\bar w\partial_r w)$). The inner flux is $-(Z\cdot\nu)|\partial_\nu w|^2\le0$. In $r<T$ the positive terms dominate a fixed multiple of
\[
          E=\int_{r<T} |\partial_3 w|^2+
              \chi(|\nabla w|^2+K^2|w|^2)\,dX ,
\]
where $w$ is extended by zero in its material. We have $\|w\|_{L^2(B_T)}^2\le C E$: for the vertical case bound the norm inside a smaller ball enclosing the zero set of $\chi$ by the vertical derivative and the norm in an outer annulus, by the one-dimensional fundamental theorem on vertical lines. For example take the inner radius $<T/4$ by increasing $T$, and average the endpoint over $T/2<X_3<2T/3$. The rest is already controlled by $\chi$. As $\Delta\alpha$ vanishes on $\{\chi=0\}$, its contribution where $\chi$ is sufficiently small can be absorbed by this inequality, and elsewhere by $K^2\chi$ for large $K$. Hence $E\le C\|f\|_2 E^{1/2}$ by $\chi=1$ on the source annulus. This proves the asserted polynomial bound independently of wall charts. The calculation is for each smooth wall before any limiting operation.

## 2. Incoming pressure as a distribution, through the first correction

On either illuminated graph $X_j(y)$ define the complex measure
\[
        P_j=e^{-iz_j(y)/h}\,h\partial_{\nu_j}U_j\,dS_j
\]
in the $y$ chart, $\nu_j$ pointing out of material. For a compactly supported smooth test $b$ on a smaller disk the following holds uniformly on bounded sets of tests in $C_c^\infty$ there:
\[
              \langle P_j,b\rangle=
                -2i\int b\,dy+h\,\Lambda_{j,h}(b)+O(h^2).           \tag{18}
\]
The complex-linear functionals $\Lambda_{j,h}$ are real on real tests and bounded uniformly by a fixed finite smooth norm. No bound on pointwise size on the patch is being presumed.

Indeed the analogue of (9) at scaled frequency gives full-wall variation $\|h\partial_\nu U\,dS\|\le C h^{-M-1}$ by using one fixed cutoff on the enclosing ball in that proof, with the positive zeroth-order term $h^{-2}$. The analogue of (10) uses kernel $\Phi_K=e^{iK|X|}/(4\pi|X|)$ and measure $\partial_\nu U\,dS$. Integrate it against $e^{-iY_3/h}B(Y)$, with $B(y,z)=b(y)\chi_0(z-z_j(y))$ where $\chi_0$ is real of integral one supported in a small positive interval in the material. The left side, written as the plane integral, gives $\int b$. The associated wall test paired with $h\partial_\nu U\,dS$ is
\[
       h^{-1}\int \Phi_K(X-Y)e^{-iY_3/h} B(Y)\,dY .
\]
Distance to every wall point is uniformly positive by the compact subpatch, the collar and graph bounds. The only stationary source points satisfy $Y=X+t e_z$, $t>0$, so $X$ must be the corresponding illuminated point. Uniform nonstationarity off a slightly larger chart follows from transverse separation or the fixed interior collar. Within the chart the expansion of the test is
\[
       e^{-iz_j/h}\frac i2\left[b+\sum_{l=1}^{N-1}(ih)^l B_{j,l} b\right]+O(h^N).
\]
Here the $B_{j,l}$ are real differential operators with uniformly bounded coefficients through any fixed order on compact subsets. To check this, fix $t=Y_3-X_3>0$ near the critical set. In horizontal polar coordinates about $X$ use $s=\sqrt{t^2+|Y_\perp-X_\perp|^2}-t$. Then $dY_\perp/|Y-X|=ds\,d\varphi$, the phase after removing $-X_3$ is $s$, and the smooth polar average at $s=0$ has derivatives given by transverse derivatives of $B$ with real coefficients polynomial in $t$. Repeated integration by parts in $s$ gives the series (one additional integration bounds the remainder), followed by integration in $t$. A smooth cutoff one near stationary points keeps $t$ bounded away from zero. All remaining pieces admit repeated nonstationary integration by parts. The assertions about bounded derivatives follow by Taylor's formula for the angular average, since only even radial powers survive. 

Choose $N>M+4$ and replace $b$ in the **source** by the formal right inverse through degree $N-1$ of $I+\sum(ih)^l B_{j,l}$ applied to the desired $b$. This is a finite sum of differential operators, composed in order and preserving support, with real coefficients in powers of $ih$. The uniform $O(h^N)$ error paired with the full variation is $o(h^2)$. Multiplication of the plane integral by $2/i$ proves (18), in particular the reality of the first correction. 

## 3. A reflected solution across the gap

Fix a smaller disk and work with tests supported strictly inside it, shrinking charts as needed. Put
\[
  p_0=\nabla u_h,\quad \lambda=\frac{2}{1+|p_0|^2},\qquad
  \ell=(\lambda p_0,1-\lambda).
\]
This unit vector is the reflection of $e_z$ at $A$, headed out of $A$. The local coordinates $X=X_A(y)+r\ell(y)$ are uniformly smooth and invertible near $r=0$ after shrinking the disk, since $\ell_z-p_0\cdot\ell_\perp=-1$. Write $J(y,r)$ for their absolute volume Jacobian. The real phase $\psi=u_h(y)+r$ has $\nabla_X\psi=\ell$, by differentiating in $y,r$. Hence
\[
       J(y,0)=1,\quad \partial_r J(y,0)=
           \operatorname{div}_X\ell|_{r=0}=\lambda\Delta_y u_h.
                                                               \tag{19}
\]
Indeed on the graph the last divergence equals
$\operatorname{div}_y(\lambda p_0)+\ell_\perp^t(\nabla^2 u_h)\ell_\perp$:
the inverse coordinate derivative is given by $dr=p_0\cdot dX_\perp-dX_3$ there and $dy=dX_\perp-\ell_\perp dr$. The Hessian terms cancel.

The other wall is reached at $r=h\tau(y)$ where $\tau=g_h+O(h)$ smoothly on compact sets by the implicit function theorem, using the divided graph equation
\[
   \tau\ell_z-\tau\int_0^1\nabla u_h(y+s h\tau\ell_\perp)\cdot\ell_\perp\,ds
                     +g_h(y+h\tau\ell_\perp)=0.
\]
This $\tau$ is positive. At the second wall its horizontal coordinate is $Y(y)=y+h\tau\ell_\perp$ and $X_3-\psi=-h\lambda\tau$. This mapping is a small smooth perturbation of the identity.

For each real test $b$ construct
\[
       V=e^{-i\psi/h}\sum_{l=0}^N h^l b_l,\qquad
       b_0(y,r)=b(y)J(y,r)^{-1/2},\qquad b_l(y,0)=0\ (l>0).
\]
Use $(2\partial_r+\Delta\psi)b_l=-i\Delta b_{l-1}$ for $l\ge1$. These ordinary transport equations have smooth bounded coefficients, preserve the support in $y$, and cancel successive powers in $L_h V$ leaving $O(h^{N+2})$. At $r=h\tau$ the amplitude is
\[
                  b(y)(1-h\tau\lambda\Delta u_h/2)+O(h^2)          \tag{20}
\]
in each fixed smooth norm, since higher $b_l$ vanish at $r=0$.

Let $w=U_A$ between the graphs. It vanishes on both and has normal derivatives those of $A$ on $A$ and $B$ on $B$ in their respective material-outward conventions. Indeed the exterior below the graphs is in the unbounded common component, and the open $B$ patch is in $G_A$. Green's formula for $V,w$ on the strip gives
\[
        \langle P_A,b\rangle
              =\langle P_B,\, (e^{-i\delta_h}\textstyle\sum h^l b_l(y,h\tau))
                                \circ Y^{-1}\rangle+O(h^2),
                  \qquad\delta_h=\lambda\tau.                     \tag{21}
\]
The signs follow because the strip outward normals are respectively $-\nu_A$ and $\nu_B$. The lateral sides are outside the support, and the scaled error is bounded by $h^{-1}\int|w L_h V|=O(h^{N+1-M})$. The ray charts cover the support with the two graphs as opposite ends. No global representation of $w$ is required.

## 4. Separating phase from area

Apply (18) to both sides, including to the remainder of (20), which is $O(h^2)$ in all fixed smooth norms. At order one the limit of (21) forces $e^{-i\delta}=1$ pointwise for $\delta=\lim\delta_h=2g/(1+|\nabla u|^2)$. Thus $\delta$ is a constant $2\pi m$ with $m\ge0$. The value zero is impossible. In fact if $g=0$ then on a compact subdisk the whole vertical gap has width $o(h)$. For a fixed horizontal cutoff $\eta$, the zero side traces and the equation give
\[
      \int h^2|\nabla(\eta w)|^2-|\eta w|^2
                    =h^2\int|\nabla\eta|^2|w|^2 .
\]
Vertical Dirichlet Poincaré gives a surplus at least one times squared mass for all small $h$. Nesting any fixed finite number of such cutoffs and using the polynomial norm yields $\|w\|_2=O(h^N)$ on a smaller strip for every $N$. To bound the conormal on $A$ without dividing by the gap, one more point is needed. Inside that smaller **vertical** strip the two faces can be arbitrarily close, so a fixed ambient cutoff alone would bound only a combined conormal. Instead apply the positive-part argument of (9) to $w$ extended by zero through both faces, locally in a surrounding cylinder. Both real parts and their negatives have nonnegative $(\Delta+h^{-2})$ on that cylinder after taking positive parts. Their masses on the whole smaller cylinder are bounded by $C h^{-2}\int |w|$ on the larger one. The signed real and imaginary conormals thus have superpolynomially small variation even on each separate open face, since the faces are disjoint for each $h$. This contradicts (18).

For $m>0$, the real part of (21) for real $b$ shows
\[
       \left|\int b\sin\delta_h\,dy\right|\le C h
\]
uniformly on bounded smooth sets. Taking $b=\eta^2\sin\delta_h$ gives $\int\eta^2\sin^2\delta_h=o(h)$: indeed the test tends to zero smoothly, the estimate for the $O(h)$ coefficient is linear and bounded by a fixed smooth seminorm, and the $O(h^2)$ term is uniform. Thus $\cos\delta_h$ can be replaced by one to $o(h)$ in the integrated leading imaginary part. The $h\Lambda$ terms have imaginary part $o(h)$ because their limiting tests are real. The horizontal change of variables at $B$ contributes
\[
        \det DY=1+h\,\operatorname{div}_y(\delta_h\nabla u_h)+O(h^2).
\]
Consequently the imaginary part of (21) through order $h$, using (19)–(20), yields
\[
          0=\int b\{\operatorname{div}(\delta\nabla u)
                             -\tfrac12\delta\Delta u\}\,dy
             =\pi m \int b\Delta u\,dy .
\]
This proves (17). Discarding the Jacobian of the incident projection, the outgoing transport factor, or the real nature of the first pressure correction would not justify this conclusion.

## 5. Scope and a tuned application

For example take a large smooth solid torus with $L=ca$, $c>1$, inner and outer minor radii $s=a\mp b(\phi)$ on compact interior angular subintervals of the upper half-period, and a smooth simple sign change of the half-width under the half-turn. Suppose the walls are independent of the meridian angle. Then $z\nu_z\ge0$ for both solids, also through the seams, since the azimuthal tilt is horizontal. On the bottom side, writing $r=|y|$ in scaled coordinates and $u(y)=-\sqrt{1-(r-c)^2}$, the limiting separation for fixed $b>0$ there is $2b/\sqrt{1-(r-c)^2}$. At $r=c$, the reflected phase condition can hold with $b=\pi m/2$. It cannot hold throughout that patch with this same constant $b$.

Even tuning the gap throughout an entire illuminated patch does not cure this defect. Take $b=\pi m/(2|\sin\theta|)$ there, with a positive smooth bounded continuation constant near $\sin\theta=0$ and symmetric under $\theta\mapsto-\theta$. Multiply by a smooth antiperiodic function of $\phi$ equal to one on the chosen angular interval, positive on the upper open half and with simple zeros only at its ends. The graph radius is $a\mp b$ with the signed product understood. The vertical sign persists: away from $\sin\theta=0$ on the support of the polar derivative its $O(a^{-1})$ normal correction cannot reverse the sign, and near the equators it vanishes. Both graphs obey the topology and connectedness requirements of core.md. Implicit differentiation of the lower height at fixed $r$ gives $g=2b/|\sin\theta|=\pi m(1+|\nabla u|^2)$ on the patch. But $\Delta u=1$ at $r=c$. Therefore no exact match is possible for all sufficiently large $a$. This calculation uses just the selected patch. In this example other parts might already violate other necessary tests. To prescribe orthogonal seams independently, near $\phi=0,\pi$ one can instead use the half-width $(ca+a\cos\theta)\sin\phi$ on strips of size $a^{-1}$ and blend with a cutoff depending on $a$ times angular distance. In those strips the polar derivative of the new summand is $O(|\sin\theta|)$, so the vertical sign remains valid. No limiting seam regularity in scaled variables was used. The same exclusion applies to all alterations preserving the two global signs or polynomial bounds and the indicated local hypotheses.

This result leaves, among others, fixed-size objects, families with uncontrolled growth of the total fields or no such pair of illuminated charts, and the harmonic resonant alternative of (17). It is independent of the complete-kernel bounds for the two actual tuned doublets.
