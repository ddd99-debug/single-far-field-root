# Local analyticity of a smooth mixed Helmholtz solution at an analytic edge

HM author proof. This local result uses the finite-turn construction of aperture-goursat.md §§3 and 5–7. We remove the need for a planar layer in the local analytic argument, and the need for a circular rim or an annulus analytic along its entire circumference. We prove all replacement estimates below.

## 1. The local theorem

In the plane $x=0$ let $\gamma(\ell)$ be an embedded real analytic arc parametrized by arclength, $n(\ell)$ one of its unit normals, and
$$
             u=\gamma(\ell)+s n(\ell)
$$
local normal coordinates on a short tubular neighborhood. Take a real analytic function $F(s,\ell)$ for $s\ge0$ up to this edge, with
$$
              F(0,\ell)=0,\qquad F_s(0,\ell)<0 .
$$
Real analytic up to the edge means the indicated one-sided function has a convergent analytic germ there. It prescribes no graph in the actual geometry for $s<0$. Work on the open mixed wedge with $0<s<\delta$, $\ell$ in the arc and $F(s,\ell)<x<0$, decreasing $\delta$ as necessary. Suppose a complex field $W$ solves
$$
     (\Delta+k^2)W=0,\qquad W|_{x=F}=0,\qquad W_x|_{x=0}=0,           \tag{B1}
$$
with $k>0$. Assume $W$ is smooth up to the two faces and edge, meaning that every fixed-order derivative extends continuously there on compact subarcs. The conclusion is a real analytic extension across the edge near each interior point of the arc, even in $x$ and still solving Helmholtz. No angle arithmetic hypothesis is needed.

The statement is local in all variables. In particular it does not claim regularity at an endpoint where the given analytic arc ends. Smoothness of $W$ through the corner on the wedge side is important. Finite energy with mixed data in general does not imply this property.

### Reduction and opening angle

If $W$ is identically zero locally the conclusion holds directly. Otherwise the finite-order argument of aperture-goursat.md §3 works in these coordinates. The reflected Dirichlet lens has a fixed inward direction at any point of the edge, the two outward normals have negative scalar products with that direction, and their supports relative to the point have absolute value $O(|X|^2)$ since each face is smooth. The Kelvin change and frequency identities there are unchanged. If every transverse derivative vanished along an interval of the arc then all derivatives would vanish at an interior point, giving a contradiction. In the smallest nonzero transverse degree along a connected subarc the principal equation is again the transverse Laplace equation. Indeed the metric in $(s,x,\ell)$ is diagonal with its two transverse coefficients equal to one, and the remaining terms use only tangential derivatives or lower transverse order. The mixed traces give $\cos(N\alpha)=0$ where that coefficient is nonzero, with $\alpha=\arctan(-F_s(0,\ell))$. Real analyticity then gives a single constant $0<\alpha<\pi/2$ on the connected arc. Taylor polynomials at the edge used here follow by integrating the continuous derivatives along interior rays and taking face limits, or by smooth coordinates on the two-face wedge.

Write $n'=\kappa\gamma'$ and $J(s,\ell)=1+\kappa(\ell)s$, taking a small enough neighborhood that $J>0$. Put
$$
          z=s+i x,\qquad w=s-i x,\qquad Y=\sqrt J\,W.
$$
The Laplacian before this multiplication is
$$
      \partial_x^2+\partial_s^2+(J_s/J)\partial_s+
                   J^{-1}\partial_\ell(J^{-1}\partial_\ell).
$$
Consequently
$$
 Y_{zw}=\mathcal L(z,w,\ell,\partial_\ell)Y,\qquad
 \mathcal L=-\tfrac14\left[
 k^2+\frac{\partial_\ell^2+\kappa^2/4}{J^2}
      -\frac{2J_\ell}{J^3}\partial_\ell
      +\frac{5J_\ell^2}{4J^4}-\frac{J_{\ell\ell}}{2J^3}
                       \right],\qquad s=(z+w)/2 .                  \tag{B2}
$$
In particular there is no first derivative in the characteristic variables on the right. This is the required form of (A5). Its coefficients are bounded and holomorphic on a sufficiently small bidisk in $z,w$ and a complex neighborhood of any smaller compact subarc in $\ell$, symmetric under $z,w$ interchange. All angular Cauchy estimates in the Goursat argument use derivatives of order at most two and allow such coefficients. The plane datum to continue is
$$
                        D(s,\ell)=\sqrt{J(s,\ell)}\,W(0,u).
$$
We will obtain exactly the sectorial estimates preceding (A5), with a **strictly larger** half-angle $\beta>\alpha$. A ball of radius only $s\sin\alpha$ would not give the required overlap.

## 2. Uniform continuation through each analytic face

Reflect $W$ evenly across the plane and lift by $e^{kt}$ in a fourth real variable. The result $H$ is harmonic on the open lens $F(s,\ell)<x<-F(s,\ell)$ for $s>0$, times a short interval in $t$. Reflection holds in the weak sense by the Neumann condition, and ordinary interior regularity gives the equation classically. The two faces have zero Dirichlet trace. Work on fixed smaller subarcs and stay inside the given $t$ interval. For some $c>0$, the lifted solution extends harmonically through the lower face to vertical depth $c s$ outside it and through the upper face to the same depth, with a common uniform bound. Here $s$ denotes the distance coordinate of the point being extended. The constants may depend on this solution and the local geometry.

We give details for the uniformity as $s$ decreases. Around a face point with projection $u_0$ at distance $s_0$ from the arc, flatten the face by
$$
      u=u_0+s_0 v,\qquad t=t_0+s_0 v_3,\qquad
      q=(x-F(u))/s_0
$$
on the lower side, replacing $x$ by $-x$ on the upper one. In this paragraph $F(u)$ denotes composition with the analytic planar coordinates. Take fixed small boxes in $v,v_3$ and $0<q<a$. They are inside the lens because $-F$ is comparable to $s$ and the box sizes can be fixed sufficiently small compared with this ratio and the first derivative bounds. The scaled derivatives of the flattened graph are bounded with uniform analytic coefficients, by applying the analytic extension of the given face to
$$
                 \frac{F(u_0+s_0 v)-F(u_0)}{s_0}.
$$
Its complex radii and bounds are uniform on fixed slightly enlarged boxes after reducing $a$ and the tangential sizes. Real analyticity on compact subarcs supplies these uniform estimates by finite covering. This is a statement about the prescribed annular germ and does not require an actual opposite-side graph. In the scaled box the divergence matrix for the harmonic equation is uniformly elliptic with bounded analytic derivatives, after dropping a common positive scale factor. The solution has uniformly bounded $H^1$ norm there by the assumed smoothness up to the corner and the scaling.

Use translations of the three flattened tangential variables, multiplied by a smooth cutoff equal to one on a smaller box up to $q=0$ and zero near every other face. For small real translation vectors they give diffeomorphisms of the box preserving the bottom zero and the fixed other boundary values. For small complex vectors the pulled-back energy matrices are holomorphic in $L^\infty$, by the analytic coefficients and the usual determinant and inverse formulas. Their differences from the unshifted matrices tend uniformly to zero, since the cutoff and its derivatives are fixed in the scaled box. The zero-boundary Dirichlet energy form is uniformly coercive by ellipticity and Poincaré. Holding the original solution as a bounded lifting, the operator Neumann series thus gives an analytic $H^1$ family bounded on a common parameter polydisk. For real parameters the family is the translated solution by uniqueness. Cauchy estimates on the smaller box give
$$
           \|\partial_{\rm tan}^{\mu}H\|_{H^1}
                         \le C N^{|\mu|}|\mu|!                      \tag{B3}
$$
in these scaled coordinates, including up to the flat bottom.

Solving the equation for $\partial_q^2 H$, the right side is a finite sum of $c_{i,\gamma}\partial_q^i\partial_{\rm tan}^{\gamma}H$ with $i\le1,\ i+|\gamma|\le2$. The derivatives of each coefficient of total order $j$ are bounded by $C_0 C_1^j j!$ on a further smaller box, uniformly. After increasing $N$ so $N>2C_1$ and choosing $M$ sufficiently large compared with $N$, induction on $p$ gives
$$
            \|\partial_q^p\partial_{\rm tan}^\mu H\|_2
                     \le C M^p N^{|\mu|}(p+|\mu|)! .
$$
The base $p=0,1$ is (B3). On applying $p-2,\mu$ derivatives to the equation, put $n=p+|\mu|$. For the term where $j$ derivatives hit the coefficient, sum the Leibniz factors over all such choices. The relative bound compared to the indicated right side is at most
$$
    C_0 M^{i-2}N^{|\gamma|}(C_1/N)^j
                  \binom{n-2}j\frac{j!(n-j)!}{n!}.
$$
The combinatorial factor is at most one and the geometric sum is bounded. This closes the induction since $i\le1$ and the list of operators is finite. These arguments can be read for weak derivatives throughout, because the right sides supply the next derivatives in $L^2$. In four dimensions three additional derivatives give uniform supremum bounds by Sobolev embedding. Increasing the exponential constants absorbs their polynomial costs. Taylor's formula at the bottom now gives actual analytic continuation to balls of a fixed smaller scaled radius with uniform bounds. The extended equation holds by analyticity.

In physical coordinates these balls cover the stated vertical continuations by scaling at each projection point. For precision, the smaller boxes in the tangential variables have common positive radius, and Taylor extension in $q$ there gives a product with a fixed negative $q$ interval. Neighboring such products agree along normal-coordinate fibers by analytic continuation from overlapping intervals inside the lens. The extension is therefore single-valued. In particular one has a harmonic solution on
$$
          F(s,\ell)-c s < x < -F(s,\ell)+c s,\qquad s>0
                                                                    \tag{B4}
$$
for all sufficiently small $s$ on smaller subarcs and a smaller interval of the lifted variable. This enlargement remains on the given annular side.

## 3. A strictly overlapping complex sector of the plane trace

Take a real center $X_0=(0,\gamma(\ell)+s n(\ell),0)$ in the lifted variables. There is a fixed $A$ with
$$
                   \sin\alpha<A<1
$$
such that the full real four-dimensional ball of radius $A s$ centered at $X_0$ lies in (B4) for small $s$. Indeed let $a=\tan\alpha$ and write the displacement as $(\xi_x,\xi_u,\xi_t)$. The new distance coordinate satisfies
$$
     s'=s+n(\ell)\cdot\xi_u+O(s^2),\qquad
     F(s',\ell')=-a s'+O(s^2).
$$
These are uniform smooth expansions on the arc. In particular $s'\ge (1-A)s/2$ for small $s$. For either face,
$$
        |\xi_x|+F(s',\ell')
            \le \big(A\sqrt{1+a^2}-a\big)s+O(s^2).
$$
The coefficient is zero for $A=\sin\alpha$. Choose $A$ slightly larger, with $A\sqrt{1+a^2}-a<c(1-A)/4$, and then decrease $s$. This proves the ball inclusion. The condition $A<1$ ensures that no neighborhood past the circle on the unknown side has been used.

For $A_1$ with $\sin\alpha<A_1<A$, the restriction of $H$ to the line along $n(\ell)$ at the center extends holomorphically in its displacement $v$ for $|v|<A_1 s$, with uniform bound. To see the radius, use the Poisson formula on a concentric ball of some radius $B s$ with $A_1<B<A$. In unit variables the kernel for displacement $\lambda=v/(B s)$ is the usual real harmonic kernel
$$
         \frac{1-\lambda^2}{(1-2\lambda\,e\cdot\omega+\lambda^2)^2}
$$
with normalized spherical measure, $e$ the real unit line direction. The two roots of the quadratic denominator have modulus one. The kernel is uniformly bounded on $|\lambda|\le A_1/B$, giving the claimed analytic continuation directly from the uniform real bound. Multiplication by $\sqrt J$ preserves these properties for the plane trace. The complex disks with real centers $s$ and radii $A_1s$ agree on overlaps, since any overlapping pair shares a real interval. Their union contains
$$
      0<|s|<s_*,\qquad |\arg s|<\beta_2
               \quad\text{for some }\alpha<\beta_2<\arcsin A_1 .
$$
For example at argument $\theta$ use a real center $|s|/\cos\theta$.

The analytic trace $D$ for each real $\ell$ has full smooth jets on the positive real axis to $s=0$ by assumption. The complex radial extension just obtained is uniformly bounded for $\ell$ in a compact subarc. It follows that on a slightly smaller sector, still of half-angle strictly larger than $\alpha$, **all radial derivatives** are uniformly bounded and have the common limits from the real axis. Here is a proof that does not assume a convergent Taylor series at zero. Subtract from $D$ its real Taylor polynomial before degree $N$, with real angular parameter fixed. The remainder is $O_N(s^N)$ on the positive ray and bounded on the complex sector. In the rectangles $s=s_0 e^\lambda$ of aperture-goursat.md §4, with upper edge strictly inside $\beta_2$ and lower edge on the real ray, the same explicit harmonic barrier bounds the remainder by $C_N s_0^{c_*N}$ on any smaller fixed angular interval, with $c_*>0$ independent of $N,\ell,s_0$. The reflected rectangles work on the other side. Choosing $N$ arbitrarily large and then applying Cauchy estimates on circles of a small constant times $|s|$ gives the asserted radial bounds and limits. The discarded higher terms of the Taylor polynomial have the required elementary bounds. Each of the sector shrinkages can be made with half-angle remaining greater than $\alpha$.

## 4. Angular analyticity on an open arc

The angular parameter is local, so there is no assumed periodicity. Use a short interval of $\ell$ inside the arc and cut the original mixed wedge at a small $s=a_0>0$. Impose the actual Dirichlet values on that lateral face and the two angular ends. With $\chi(s,\ell)$ a smooth cutoff equal to one for small $s$ in a smaller angular interval and zero near the artificial faces, the change
$$
 (s,\ell,x)\mapsto
       \left(s,\ell+\eta\chi(s,\ell),
              x\,\frac{F(s,\ell+\eta\chi(s,\ell))}{F(s,\ell)}\right)
$$
preserves both true faces and fixes the artificial ones. All analytic coefficient bounds in the parameter $\eta$ are uniform as in aperture-goursat.md §4, since $F/s$ is analytic and nonzero on the closed collar, and the planar metric in the arclength variables is analytic. The actual volume weight $J$ is bounded above and below. The vertical Poincaré bound gives coercivity on the zero-data space by taking $a_0$ small. The same energy inversion after change of variables, followed by plane trace and multiplication by the analytic multiplier $\sqrt J$, yields
$$
           \|\partial_\ell^j D\|_{L^2(ds\,d\ell)}
                         \le C N^j j!
$$
on a smaller rectangle reaching $s=0$. Here one can take the multiplier evaluated at the translated angle before differentiating the translated trace.

One-dimensional Sobolev embedding in $\ell$ with values in $L^2(ds)$ gives the same bounds with a larger $N$ for the supremum of $\|\partial_\ell^j D(\cdot,\ell)\|_{L^2(ds)}$. Taylor's formula gives a holomorphic extension with values in $L^2(ds)$ to a uniform angular neighborhood of a shorter closed interval. Take a fixed point $\ell_0$ in its interior and $\rho>0$ small enough. The function
$$
                       D(s,\ell_0+\rho\cos\theta)
$$
as a function of the auxiliary $\theta$ is periodic and has a bounded holomorphic extension to a strip in $\theta$ with values in $L^2(ds)$. Its Fourier coefficients have exponentially small $L^2(ds)$ norm by contour shifting. We also have uniform radial derivative bounds of all orders on a complex radial sector for real $\theta$ by §3. Thus the radial interpolation, logarithmic-rectangle bound and finite difference argument of aperture-goursat.md §4 give exponential decay of these Fourier coefficients for **every** fixed number of radial derivatives in a sector of half-angle $\beta>\alpha$, with a common positive decay exponent. In this application one chooses the logarithmic rectangles and all smaller sectors inside those obtained in §3. Each coefficient is holomorphic in the radial variable by integration at real $\theta$. Summing the Fourier series gives joint holomorphy in that sector and a smaller angular strip, with the required full Taylor asymptotics. Invert $\ell=\ell_0+\rho\cos\theta$ near $\theta=\pi/2$. This proves the desired conclusion in the original local arclength coordinate.

## 5. Completion of the local proof

Equations (A6)–(A16) of aperture-goursat.md now apply verbatim with the coefficients in (B2), the just-established sector, and a complex neighborhood of the local arclength interval in place of the periodic strip. For clarity, one may take nested disks about the complex coordinate $\ell_0$ when reserving widths for angular Cauchy differentiation. The total allowed decrease of those disks is strictly less than the initial radius. The graph inversion $z=T(w,\ell)$ has derivative $e^{-2i\alpha}$ at the vertex, constant in $\ell$. The estimates on the total variation of the successive endpoints $T(w_j,\ell_j)$ and on the integration volumes depend only on their uniform bounds there. The proof uses no derivatives with respect to $z,w$ in the right side of (B2). Symmetry and bounded analytic coefficients supply exactly the other hypotheses for the two diagonal and Goursat formulas.

In particular after one common radial turn, the difference of the two branches is flat and gives a mixed Helmholtz solution on the original real wedge, with both face conditions. The local finite-order argument at the start of §1 makes this difference zero. The characteristic function is then single-valued and removable, and its reconstruction analytic on a bidisk. Dividing by $\sqrt J$ near the edge gives the required even analytic extension of $W$. This proves the local theorem.

## 6. What this permits in the physical application

Suppose the planar representation (A1) holds with the disk replaced, if desired, by a bounded connected planar region with smooth compact boundary, and the interior density is real analytic from an actual smooth own solution. If near **one open rim arc** the interior trace and density are smooth up to that arc, the rim arc is real analytic, the negative wall is analytic up to it from the annular side, and the actual lower field vanishes on that wall as in (A2), an exact match is impossible. Indeed (A3) and the logarithmic line-potential argument are local on a smooth arc. One can localize the density there by a smooth cutoff. The rest of the compact layer is smooth near the point since its support is at positive distance. The boundary jet induction makes the local density flat. The lower field is therefore smooth up to the plane near the arc, has zero exterior-plane normal derivative, and satisfies (B1). The continuation just proved makes it even on an open inner collar, by agreement with the same lower field in the open lower half-space. The jump gives zero density on that collar, hence on the connected planar interior by real analyticity. The incident plane cannot vanish on the wall. This application assumes the layer has no additional edge distribution, as in (A1).

The local theorem by itself does not supply a planar layer. If using this statement together with mirror-lens.md, the hypotheses of its continuation from the negative-room data must still be checked. The local weakening here concerns the edge regularity required **after** such a representation or an equivalent lower continuation has been established. No claim is made that an arbitrary smooth annular graph admits that continuation.
