# A globally real analytic finite body for the complete real derivative test

HM author construction. The body, including its **whole** boundary, is real analytic for every chosen positive parameter. There is a hidden common chamber and a right-angle outer intersection. The analytic estimates in mirror-global-analytic-law.md and mirror-global-analytic-transfer.md give an obstruction to (10) on a strictly exposed upper patch, without any prior exclusion at either intersection. This construction uses an angularly varying analytic wall. It does not require a nonanalytic join, a circular patch or a transverse spectral hypothesis.

## 1. Fixed physical experiment and choice of parameters

Take dimensionless Cartesian coordinates $(x,y,z)$ with physical length unit $b>0$ and the $z$ axis parallel to the prescribed direction. The specified incident wave is $e^{iKz}$, $K=kb$, with coefficient exactly one. There is no translation. Equivalently take $b=1$ in physical coordinates. The scale can be fixed in advance before the small parameter, including an arbitrarily large fixed scale. Put
$$
 M(x,y,z)=(-x,y,z),\quad J(x,y,z)=(x,-y,z),\qquad
 a=\sqrt{15}/4,\quad a_i=\sqrt7/4,\quad \tau=2/\sqrt{15}.
$$
For $0<T<1/2$ set
$$
 \chi(z)=z(T^2+z^2),\qquad S=y^2+\chi(z)^2,\qquad
 L(y,z)=\frac{a}{\sqrt{\,y^2+(\chi\chi')^2+(S-a^2)^2\,}},
 \qquad E_T(z)=\exp(-(T^2+z^2)^{-1/3}).
$$
The positive roots on the real axis are used. In the footprint $S<1$, take $v=\sqrt{1-S}$ and define the actual lower and upper sheets by
$$
 X(t,y,z)= L(y,z)\tau(t+1/4)(t+3/4),\qquad
 \mathcal X(t,y,z)=X(t,y,z)+\epsilon X(t,y,z)^2 z^2 E_T(z),
$$
$$
       f=\mathcal X(-v,y,z),\qquad g=\mathcal X(v,y,z),\qquad
       A_T=\{S<1,\ f<x<g\}.                                      \tag{G1}
$$
First fix $\epsilon>0$ sufficiently small uniformly in $T$, as below. Then take all sufficiently small **positive** $T$ allowed by the operator estimates. Each selected center is a single legal finite body with its own field. The proof uses $T\downarrow0$ for estimates, not as the physical center.

The denominator defining $L$ is positive even at $T=0$. If $y=0$ and $\chi\chi'=0$ then $z=0$ for real coordinates, so $S\ne a^2$. It is bounded away from zero on every fixed compact relevant neighborhood uniformly in $0\le T\le1/2$. The real functions $E_T$ converge with every fixed number of derivatives to the smooth extension of $e^{-|z|^{-2/3}}$ by zero. In fact fixed differentiations cost powers of $(T^2+z^2)^{-1}$ and the exponential dominates them near zero. All footprints lie in $|y|\le1, |z|\le1$. Take $\epsilon$ so small that the last map $X\mapsto X+\epsilon X^2 z^2 E_T$ has derivative greater than $1/2$ and preserves sign on a compact interval containing all the preliminary materials and a neighborhood. This can also be made an ambient diffeomorphism by inserting a fixed smooth cutoff outside that neighborhood, with $\epsilon$ further reduced. Its local formula on the whole actual wall is real analytic.


## 2. Legal geometry and both branches

The body before the final quadratic map is the image of the unit ball in $(\xi,y,\chi)$ by the coordinate change $\chi=\chi(z)$ and the fiber map
$$
                      X=L(y,z)\tau(\xi+1-S+3/16).
$$
For $T>0$ both changes are real analytic diffeomorphisms. This proves the full fold condition, connected material, embedded one-sided connected boundary and connected own exterior. At $T=0$ the vertical change is still a homeomorphism, and the preliminary wall is smooth. Indeed its defining equation
$$
        \xi^2+S=1,\qquad \xi=X/(L\tau)-1+S-3/16
$$
has nonzero $X$ derivative when $\xi\ne0$, and otherwise $S=1$ with nonzero $(y,z)$ gradient. These equations and the last map give smooth convergence to a legal limit. In a fixed compact tubular neighborhood of the limiting wall the nearby zero sets are smooth normal graphs converging with every derivative by the implicit function theorem. There are no other pieces by compactness and convergence of the defining functions. Cut off the small graph shifts in the tubular chart to obtain ambient diffeomorphisms converging smoothly to identity and fixing a large exterior sphere. This provides the uniform direct-problem inverse bound used below.

The sign of $f$ is negative exactly for $a_i^2<S<a^2$. Before the quadratic map, $g>0$ and $g+f=2L\tau(v^2+3/16)>0$. The sum can only increase in the quadratic map, and the strict order of the sheets persists. Thus $g>|f|$. For the pair $A_T,MA_T$ the material intersection is $a_i^2<S<a^2,\ f<x<-f$. The only two wall intersections are the curves $x=0$ at $S=a_i^2,a^2$. The only bounded common-fluid component is
$$
                         S<a_i^2,\qquad -f<x<f.
$$
Indeed over the footprint a point outside both closed fibers lies either beyond the two outermost endpoints or in a central gap $-f<x<f$ where $f>0$. Outside the footprint the vertical fibers are clear apart from the two points at the fold. The central outer gap $S>a^2$ reaches infinity along the plane $x=0$. The inner gap is bounded by the closed fibers and is connected by its disk. The external positive and negative regions connect around the fold. Thus there is a positive hidden volume and a positive material difference, and the pressure calculation in the companion files uses no identification on the inner disk.

On the outer curve $v=1/4$ and the derivative of $\tau(v^2-v+3/16)$ with respect to $S$ is $\tau$. The multiplier there is $L=a/\sqrt{y^2+(\chi\chi')^2}$ and the quadratic addition has zero first derivative at the root. Hence $|\nabla_{y,z}f|=2\tau a=1$ identically there. The reflected sheets meet at right angles and each meets the mirror at $\pi/4$. At the inner root $v=3/4$ the derivative in $S$ of the unmultipled expression is $-\tau/3$ and $\nabla S\ne0$, giving genuine transverse crossing. Neither the location nor either angle of an inner edge is substituted for an exposed edge condition.


There is no patch tangent to a rigid rotation. Such tangency would extend around the entire connected analytic wall, and the rigid rotations would preserve the bounded material, so the axis passes through its centroid. Two nonparallel continuous rotation axes through the centroid would force a sphere by the generated rotation group. The footprint $S<1$ is not circular for $T>0$ (at $z=0$ its half-width in $y$ is one, while the positive $z$ intercept solves $z(T^2+z^2)=1$ and is less than one). Symmetry in the two coordinate reflections $y\mapsto-y$ and $z\mapsto-z$ puts the centroid on the $x$ axis. A unique rotation axis must then be parallel to a coordinate axis. The footprint rules out the $x$ axis. A rotation about a $y$ or $z$ axis would make the section by $y=0$ or by $z=0$, respectively, rotationally invariant in its plane. Both sections are disks topologically by the fiber parametrization and thus would be round disks centered on $x$. Yet the left endpoint $f$ there is positive at the center height and negative at some nonzero transverse coordinate, contrary to the left endpoint of a round disk. This also rules out any compact rotational explanation of the pressure test.

## 3. Analytic tube through the central real section

Let $\Gamma(\phi)$ be the full planar section of the wall at $z=0$ in the $(x,y)$ plane, with arclength modulo its length. It is **independent of $T$**, since $\chi(0)=0$, the denominator of $L$ there is $\sqrt{y^2+(y^2-a^2)^2}$, and the quadratic addition vanishes. It is an embedded analytic circle in the topological sense, including at $y=\pm1$ by the signed parameter. Use its outer planar normal $\nu$, $\nu'=\kappa\Gamma'$ and the tube
$$
             (x,y)=\Gamma(\phi)+n\nu(\phi),\qquad
                      h=1+n\kappa(\phi).
$$
Near this whole section the actual wall is a single normal graph $n=F_T(z,\phi)$ with own fluid above it. The vertical coordinate is a submersion on the wall along the section, as also follows from the defining equation with nonzero planar gradient there. The graph exists on a common real strip in $z$ and is analytic in $\phi$ on a common complex strip with every fixed $z$ derivative bounded uniformly there. The following explicit description gives both this fact and the precise nonreal continuation needed.

Use the analytic implicit equation
$$
 \begin{split}
 X_\mathrm{pre}+\epsilon X_\mathrm{pre}^2\,e&=x,\\
 L_\mathrm{pre}&=a\big(y^2+v_2+(y^2+v_1-a^2)^2\big)^{-1/2},\\
 \big(X_\mathrm{pre}/(L_\mathrm{pre}\tau)-1+y^2+v_1-3/16\big)^2
                                      +y^2+v_1&=1 .
 \end{split}
$$
Substitute the tube coordinates and solve for $n=\mathcal F(v_1,v_2,e,\phi)$ near $(0,0,0)$ in the three scalar parameters. The transverse derivative is nonzero on the compact central curve, giving a uniform analytic germ including a complex angular strip. The physical parameters are $v_1=\chi^2,\ v_2=(\chi\chi')^2,\ e=z^2 E_T(z)$. The first two are polynomials, the third has the already established real derivative bounds. In particular
$$
        \mathcal F(0,0,0,\phi)=0,\qquad
        \mathcal F_e(0,0,0,\phi)=\epsilon\,\Gamma_x(\phi)^2\nu_x(\phi).
                                                                    \tag{G2}
$$
The last formula is the normal component of the first material displacement in $x$ at fixed planar parameter. It also follows by differentiation of the defining equation.

## 4. The short imaginary longitudinal path

Write $z=i r$, $0\le r<T$. To avoid any ambiguity with the physical plane, $r$ here is a parameter along this complex path, not a real observation radius. Define
$$
 D(r,\phi)=\mathcal F\!\left(-r^2(T^2-r^2)^2,\
             -r^2(T^2-r^2)^2(T^2-3r^2)^2,\
              -r^2 e^{-(T^2-r^2)^{-1/3}},\,\phi\right)
$$
and let $D_0$ be the same expression with the third argument zero. The branch of the exponential is the continuation from the real belt through zero. It is analytic all along the indicated open path. The function $D_0$ is analytic through $r=T$, with $D_0(T,\phi)=D_{0,r}(T,\phi)=0$. Both $D$ and $D_0$ vanish with first derivative at zero and extend smoothly to the terminal point with identical jets. Introduce characteristic coordinates
$$
              s=n-i z,\qquad t=n+i z,\qquad q=-t.
$$
On the continued wall, $q=r-D(r,\phi)$ and $s=r+D(r,\phi)$. For real $\phi$ these two functions increase from zero to $T$ since $\sup|D_r|=o(1)$ for small $T$. Denote by $s=m(q,\phi)$ the resulting graph and by $m_0$ the graph from $D_0$.

Here are useful uniform estimates. For $0\le q\le T$ the functions $m,m_0$ are holomorphic in $\phi$ on a fixed strip, and
$$
 |m-q|+|m_0-q|+|m_\phi|+|(m_0)_\phi|
      \le C\min(q^2,(T-q)^2),\qquad
                     |m_q|+|(m_0)_q|\le C .                       \tag{G3}
$$
They are locally jointly analytic through $0<q<T$ and $m_0$ also at $T$. To verify this use the contraction $r=q+D(r,\phi)$, or the version with $D_0$. For complex $|r-q|\le c_1\min(q,T-q)$ with sufficiently small fixed $c_1$, the real part of $(T^2-r^2)^{-1/3}$ is at least a positive constant times $(T(T-q))^{-1/3}$. The parameters entering $\mathcal F$ are bounded by $C q^2 T^2(T-q)^2$ there, since the exponential beats every fixed power of $T(T-q)$. The same holds for $D$ by (G2) on a fixed angular strip. On half the disk the $r$ derivative is bounded by this estimate divided by the original radius, uniformly small as $T\downarrow0$. The contraction and angular Cauchy estimates on a smaller strip prove (G3), with endpoint values by continuity. These arguments also apply to the unperturbed model.

Put $x_*=T-q$, $p_*=1/3$, $c_*=(2T)^{-1/3}$, $\delta(x_*)=\exp(-c_*x_*^{-p_*})$. As $q\uparrow T$,
$$
      m(q,\phi)-m_0(q,\phi)
           =\delta(x_*)\big(A(\phi)+O(x_*^{2/3})\big),
      \qquad A=-2\epsilon T^2\Gamma_x^2\nu_x .                     \tag{G4}
$$
The error holds on a fixed smaller angular strip for each fixed $T$. Indeed the model inverse has $r_0=q+O(x_*^2)$ uniformly there. Then $(T^2-r_0^2)^{-1/3}=c_*x_*^{-1/3}+O(x_*^{2/3})$. At $r_0$ subtract the two right-hand sides in the fixed-point equation using (G2). The change of fixed point divides this difference by $1-O(x_*)$, by the bound on the derivative on the short joining segment. Finally $m=2r-q$. This proves (G4).


## 5. The tested patch, clearance and the angular coefficient

Choose a short open arc of the **upper** sheet through $y=z=0$ on the central section. At its middle $x>0$ and $\nu_x=1$. Thus $A(\phi)\ne0$ on this arc after shrinking, whereas $A$ has at least a double zero at each central section point with $x=0$. The full angular variable runs around the closed curve, including these zeros. They are used only in an analytic ordinary differential equation, without any Cauchy or pressure assumption at a wall intersection.

At $y=z=0$ the mirror body lies strictly on the negative side of $x=0$ in a neighborhood of the fiber. By compactness, continuity of the graphs and smooth convergence, a real neighborhood of the upper arc of fixed positive width misses the **closed** mirror body for every sufficiently small $T$. The upper face there is exposed to the unbounded common exterior, since points just above it can go to infinity along increasing $x$. In particular a nontrivial solution in the own exterior of the mirror body is defined through the whole tested patch. On a slightly smaller patch its two real components admit a holomorphic continuation in all three coordinates to a neighborhood of common width. Indeed use the interior Green representation on fixed real balls strictly inside this clearance neighborhood. At their centers the free kernel and its first derivatives in the integration variable are analytic in the complex evaluation coordinates in a ball of radius a fixed small fraction of the real radius, by the branch of the square root positive on positive reals. Compactness and agreement of the germs give the assertion. The bound on this continuation can depend on the solution. In tube coordinates the width is still uniform since the analytic central curve is fixed. For small enough $T$ it includes the full short path of §4 on the smaller arc, with neighborhoods of both endpoints.

Our conclusions below are independent of any local formal compatibility beyond the stated crossing angles, and do not assert that the chosen bodies pass all possible higher contact tests. In particular a failure at an edge cannot be used in place of the exposed-patch proof. Its essential geometric inputs are (G2)–(G4), including the double zero elsewhere on the same real section, and the fixed clearance.

The geometry is retained under the physical similarity $X_{\rm phys}=bP X$ for a rotation $P e_3=d$. The identity for the true incident field is exact, and the outgoing expansion in the question gives the physical far field $b F_{A_T}(P^\top\omega;e_3,K)$ when the dimensionless field is solved at $K=kb$. A positive scaling of all normal derivatives preserves the pressure direction test.

