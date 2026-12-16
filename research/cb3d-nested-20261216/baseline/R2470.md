# An interior zero barrier cannot collapse onto a regular axial interval

## Statement

Fix \(k>0\), a real unit vector \(d=e_z\) after rotation, and one ball \(B_R\) centered at the origin. Use the three-dimensional sound-soft problem with incident coefficient one, \(p=e^{ikz}\), outgoing scattered field \(s\) and \(s(r\omega)=e^{ikr}F(\omega)/(4\pi r)+O(r^{-2})\). Use original solids with bounded nonempty connected open material, connected compact smooth embedded one-sided complete wall and connected own exterior, with no genus restriction.

Consider sequences of distinct pairs \(A,B\) in this ball having the same full complex column within each pair. Require that at least one member of each pair be invariant under all rotations about the axis. Write \(E\) for the unbounded common exterior. Use the geometric hypothesis that **all** wall intersections on \(\partial E\) are transverse, allowing no intersections there, in particular allowing arbitrary strict nesting. There is no hypothesis on hidden common fluid or its wall intersections.

Use meridian coordinates \((\rho,z)\), and write \(K\) for the closed meridian section of \(\mathbb R^3\setminus E\). Both bodies are in fact rotationally invariant. Let \(I=[a,b]\), \(a<b\), be fixed. Let \(r_n\downarrow0\). Suppose that

* \(\rho=r_n,\ z\in I\) is in \(E\), and
* \(K\) contains a continuous path with \(0<\rho<r_n,\ z\in I\) joining the two ends \(z=a,b\).

The following input on the free side is impossible. In the statement \(h(\rho)\) is a fixed positive radial solution of
\[
       h''+h'/\rho+k^2 h=0
\]
near zero, normalized by \(h=\log(1/\rho)+O(1)\), \(\rho h'\to-1\). For each pair take any real field \(u\) of the form \(\Re(cU)\) in \(E\), using its common total \(U\), where the complex scalar \(c\) may vary with the index. Put
\[
          f=u/h,\qquad A_0(\rho)=\rho h^2,\qquad
          \lambda=A_0\partial_\rho f .
\]
There cannot be fixed \(0<c_0<C_0\) such that along the entire free segment in every sufficiently late pair
\[
                  |f|\le C_0,\qquad c_0\le\lambda\le C_0 .            \tag{1}
\]

Consequently no such matching sequence can have a regular nonzero limiting exterior field across a collapsing axial connection, in the following precise sense. Suppose a fixed cylinder \(0\le\rho<r_0,\ a<z<b\) meets \(\mathbb R^3\setminus E\) only at \(\rho\le\epsilon_n\to0\), with a meridian path in \(K\) joining its ends throughout \(0<\rho\le\epsilon_n\). If the common totals converge smoothly locally on the punctured cylinder to a nonzero Helmholtz solution extending as a regular Helmholtz solution across the axis there, matching is impossible. In this consequence the free-side convergence alone suffices. No upper bound on **either** field in the comparison regions is required. In particular the real quadratures there may have arbitrarily large gain, and no scale of smoothness of the shrinking walls is prescribed.

This is an exclusion for a limiting geometry, not a general uniqueness assertion.

## Proof

### The two physical continuations

By Rellich uniqueness and continuation the totals agree in \(E\). The rotational generator about the axis kills the invariant body's total by uniqueness. Applied to the other total it then vanishes on \(E\) and hence on that entire connected own fluid, since the generator commutes with the free equation. Taking boundary limits shows the generator is tangent to the second wall wherever the normal derivative is nonzero. This is dense by Cauchy uniqueness (zero extension through a zero Cauchy patch), so the generator is everywhere tangent. Its flow preserves the wall and the material. This proves the symmetry used in the statement. In particular \(E\) is rotationally invariant. The exposed intersections at \(\rho>0\) are isolated in the meridian and form an at most countable set, by transversality.

Let \(u_j\) be the chosen real quadrature of the full total in the own exterior of label \(j=1,2\). It agrees with \(u\) on \(E\). At any point of \(\partial E\) in its own fluid it vanishes by continuity from \(E\) and the other wall condition. It also vanishes on the whole own wall.

The function \(h\) exists, for example by reduction of order from the regular radial solution \(J\) with \(J(0)=1,\ J'=O(\rho)\), using \(J(\rho)\int_\rho^\delta ds/(sJ(s)^2)\) near zero. Adding any fixed real multiple of \(J\) is permitted. Extend \(h\) smoothly on \(0<\rho<\infty\), unchanged near zero, so that
\[
 h\ge c_h>0,\qquad 0\le Lh\le C_h,\qquad L=\Delta_3+k^2 .
\]
Indeed on a sufficiently small annulus the original function is positive and strictly decreasing. Replace it by a smooth convex nondecreasing regularization of its maximum with a positive constant in the range on that annulus, agreeing exactly with the two branches away from a small transition. The scalar function \(\chi\) used here satisfies \(\chi(t)-t\chi'(t)\ge0\) in the transition by convexity and equality to the identity at the upper end. Thus \(L\chi(h)=\chi''(h)|h'|^2+k^2(\chi(h)-h\chi'(h))\ge0\). Continue by the constant.

In either entire own fluid off the axis put \(f_j=u_j/h\). Meridional derivatives and planar area will be used unless otherwise specified. We have
\[
       \operatorname{div}(A_0\nabla f_j)=-\rho u_j Lh,\qquad
       \int_0^r A_0^{-1}\,d\rho=O(1/\log(1/r)).                       \tag{2}
\]
In the narrow rectangle \(Q=(0,r_n)\times(a,b)\) the right side is zero. The integrable reciprocal in (2) will control both gradient trajectories and level curves. Each individual \(f_j\) tends to zero on the axis and on the own wall in this bounded window, since the individual total is bounded on the closed fluid locally, without any uniformity in the sequence.

### Enough free-side signal crosses to a deep negative level

Assume (1) and take \(T>1+C_0\) fixed. For each label, starting at \(y=(r_n,z)\), follow
\[
             \frac{dX}{ds}=-\frac{\nabla f_j}{|\nabla f_j|^2},
          \quad X(0)=y,\quad f_j(X(s))=f(y)-s .                      \tag{3}
\]
Stop at \(-3T\), a critical point, the axis, an own wall, or exit from \(Q\). The initial direction is strictly inward, and return to the right side in its relative interior is impossible by (1). These paths are considered separately in each fluid. Within one label distinct trajectories do not intersect by uniqueness and the right-side orientation.

For the map \((z,s)\mapsto X\) up to stopping, its absolute Jacobian is
\[
         |\det DX|=\frac{\lambda(y)}{A_0(X)|\nabla f_j(X)|^2}.
\]
Indeed the flow preserves area with weight \(A_0|\nabla f_j|^2\) by (2), and the initial transversal factor is \(\partial_\rho f_j/|\nabla f_j|^2\). If \(\ell_j(z)\) denotes total traveled length up to stopping, Cauchy–Schwarz and change of variables give
\[
 \int_a^b\lambda(r_n,z)\ell_j(z)^2\,dz
    \le 4T \iint_Q \frac{d\rho\,dz}{A_0(\rho)}
       \longrightarrow 0.                                          \tag{4}
\]
One can first integrate over the open domain of the smooth flow and exhaust it before stopping. Thus almost every trajectory has finite length, with a well-defined terminal point, and smooth continuation is possible unless a stopping event occurs.

Interior critical endpoints cost zero entering measure. In any simply connected small disk in the free rectangle a local stream function exists with gradient a right-angle rotation of \(A_0\nabla f_j\). It is constant along the paths. Its critical values form a null set by Sard's theorem. In a smooth flow chart arriving inside such a disk, at a fixed time the derivative in the entering parameter of this stream value is \(\pm\lambda(y)\), by the same Jacobian formula. Use countably many disks and rational times on the final parts of the trajectories to conclude. The same argument with a single stream value excludes approach to any fixed interior point. For a prescribed point on a smooth own wall at positive radius use a small one-sided chart and the stream function continuous up to that point, obtained by integration in the flattened half-disk. Thus trajectories terminating at any of the countably many exposed transverse intersections may also be discarded. Null sets here can depend on \(n\).

Take a compact subinterval of the interior of \(I\) of positive length. Outside sets of entering parameters of measure tending to zero, **both** lengths tend uniformly to zero there by (4), so neither path reaches a horizontal end. For each remaining parameter at least one label reaches \(-3T\). Indeed the trajectories agree while in \(E\). If they stay there until the target, both work. A path to the axis must first leave \(E\), by intersection of left-to-right and bottom-to-top crossings of a rectangle, applied to the given path in \(K\) and (3) with its endpoint. This elementary separation also holds for continuous crossings by disjoint compact approximation by polygonal paths if they were disjoint. Any first departure from \(E\) is at a zero. Outside the discarded intersections it is on just one wall, in the other open fluid. The latter trajectory continues, outside the discarded critical events. After that zero it is strictly negative and can no longer reach its own wall or the axis. This proves the assertion, including when the first value on the free segment was already nonpositive. No equality of two fields in a hidden region is used.

### Selecting a common level and returning through negative regions

For either label the coarea formula gives
\[
 \int_T^{2T}\int_{Q\cap\{f_j=-t\}}
              \frac{dl}{A_0|\nabla f_j|}\,dt
     \le\iint_Q A_0^{-1}\,d\rho\,dz .                                \tag{5}
\]
Only own-fluid points are integrated. This follows by exhaustion off the critical set and Sard's theorem. Choose a common \(t\in[T,2T]\), depending on \(n\), regular for both functions throughout their open meridian fluids with \(\rho>0\), for which the two inner integrals are \(o(1)\), using their sum.

Use one uniform fact about the experiment. Beyond an arbitrarily large fixed sphere the actual unscaled scattered fields with two derivatives are \(O(1/|x|)\) uniformly over these bodies. For a self-contained proof we include below the part of the uniform exterior bounds manuscript that proves this fact.

We cut the meridian at \(\rho=P\) and at two planes \(z=z_-,z_+\), at large negative and positive heights. These cuts may vary but are contained in one fixed ball. Write \(c=|c|e^{i\gamma}\), nonzero by (1). Take the heights so \(\cos(kz_\pm+\gamma)=1\), with \(|z_\pm|\) in a fixed large interval of length \(2\pi/k\), enclosing \(I\) and the housing. There \(u_j>0\) uniformly in sign by the free plane and the uniform estimate. Choose \(P\) fixed sufficiently large. On the vertical side
\[
      (u_j+t h)/|c|
         =\cos(kz+\gamma)+t h(P)/|c|+\text{a uniformly small } C^2
           \text{ error in }z .
\]
Here and below the smallness is chosen relative to \(k\). The number of strict negative intervals is bounded independently of the constant shift. Partition into a bounded number of subintervals where either the first or second derivative of the cosine is separated from zero and use Rolle's theorem.

In this truncated meridian half-plane, for each label the number of components of \(\{f_j<-t\}\) in its own open fluid with \(\rho>0\) containing a terminal point at \(-3T\) of our paths is uniformly bounded. Those incident to a strictly negative interval of \(u_j+t h\) on a cut are counted by the intervals. For a remaining component take \(w=-u_j-t h\) on its solid of rotation. This is positive with zero boundary values, away from the axis for each fixed member since \(h\to\infty\) there. On that solid
\[
           -\Delta_3 w=k^2w+t Lh,\qquad M=\sup w\ge T c_h .
\]
The lower bound follows at the terminal point. Comparison with the Newton potential of the indicator times \(k^2M+2TC_h\) gives \(M\le C(k^2M+2TC_h)\mathrm{vol}^{2/3}\). Thus each such solid has volume bounded below. The fixed box gives the desired count for both labels together.

### A short level curve would have to span a fixed distance

Fix a large integer \(m\), independent of \(n\). Inside the chosen compact subinterval choose sufficiently many small disjoint closed intervals of positive length and positive mutual distance, using the component bound just proved. In each we may sample a starting height as in (4), outside all exceptional sets, with a trajectory reaching \(-3T\) for one label. By the pigeonhole principle we get \(m\) starts with the same label and the same open negative component. Drop that label from the notation. Their \(z\)-coordinates have a fixed minimum separation \(\delta>0\), and the points where they reach \(-t\) have displacements \(o(1)\). All displacements in this argument refer to the meridian.

In \(\{f<-t\}\) connect these last level points by a finite embedded tree, using the short final attachments just inside this open component. The tree except for those leaves is in the component. To see this directly, retain the trajectory from each level point to \(-3T\), join the latter endpoints by polygonal paths within the component, then trim cycles and unused branches. Paths can be perturbed in the open set to have finite transverse intersections with the finitely many smooth compact trajectory segments, away from their endpoints. Keep initial leaf segments. The tree cannot touch the earlier trajectories down to \(-t\), except at their ends.

The earlier trajectories attach this tree to the vertical segment at the \(m\) ordered starts, all from the left. The tree could itself go to the right of that line away from the segment, but does not meet the segment because there \(f>-t\). For consecutive starts, their two trajectories to \(-t\), the unique tree path, and the intervening vertical interval form a Jordan curve. Select the side adjacent to the vertical interval from the left. These \(m-1\) open sides on the sphere with infinity added are pairwise disjoint. Indeed all remaining starts are on the opposite side of each curve, by a small detour to the right of the segment, with the same conclusion for the two end continuations when present. No branch of the attached tree can lie on the selected side: it would have to end there at a further start or make a cycle. Thus each selected side is a face of the embedded graph, and the distinct vertical intervals, on their left sides, give distinct faces. More explicitly for the last point, a left neighborhood of any other vertical interval is on the opposite side of the first curve.

Discard at most one unbounded face. Each remaining face lies in \(\rho>0\) in the fixed box. The meridian projection of the closed own material is connected and disjoint from the graph, since this label is rotationally invariant and the graph is in its open fluid. It can meet at most one of these faces. Discard it if necessary. The remaining faces have disjoint rotational volumes in a fixed housing. Choose \(m\) sufficiently large at the outset to secure a face \(D_*\) whose rotational volume \(V\) is below a fixed small threshold as follows.

Throughout the boundary of this face \(f\le C_0\). In the rotated domain the positive part of \(u-C_0 h\) is bounded by a fixed constant. In fact on its positivity set the function \(w=u-C_0 h\) satisfies \(-\Delta_3 w=k^2w+C_0 Lh\) and has zero boundary values there. Newton comparison gives
\[
             \sup w_+\le C V^{2/3}(k^2\sup w_++C_0 C_h).
\]
Take \(C k^2 V^{2/3}<1/2\). Thus \(u_+\le C_0 h+C'\) there, with fixed constants. No control on large negative values was used.

Integrate (2) over \(D_*\cap\{f>-t\}\). Its boundary includes the two trajectories, the vertical interval, and the level in the face. The trajectories have zero normal flux, the vertical flux is \(\lambda\), and the internal level flux out of the integration region is \(-A_0|\nabla f|\). Consequently
\[
 \int_{D_*\cap\{f=-t\}} A_0|\nabla f|\,dl
       \le C_0 |I|+\iint_{D_*}\rho(C_0h+C') Lh\,d\rho\,dz\le C .       \tag{6}
\]
The final bound is uniform by (2) and the extension of \(h\). There is a level arc joining the two trajectory endpoints at \(-t\). Indeed the level is regular in a neighborhood of the compact closed face in the open fluid, has precisely two transverse contacts along the trajectories at their tree ends (the retained leaf segments continue them), and misses all remaining boundary. The compact one-manifold therefore pairs the two endpoints. This also justifies the flux integration, allowing additional closed level curves.

The joining arc starts inside \(Q\), cannot meet its right side by (1), and stays off the axis. If it leaves through a horizontal end it has traveled a fixed positive length within \(Q\). Otherwise its portion in \(Q\) has length at least \(\delta/2\) by the endpoint separation. But by Cauchy–Schwarz, (5) at the chosen level and (6), its length inside \(Q\) is \(o(1)\). This contradiction proves the obstruction.

### Regular axial limit

The limiting field is rotationally invariant and analytic. If it vanished on the whole interior axial interval, its expansion in even powers of \(\rho\) would vanish since its coefficients satisfy
\[
           4(j+1)^2 a_{j+1}=-(\partial_z^2+k^2)a_j .
\]
It would be identically zero. Choose a shorter closed interval and a fixed real quadrature strictly positive there on the axis. In the limit on circles \(\rho=r\downarrow0\) this quadrature satisfies
\[
         u/h\longrightarrow0,\qquad
         r(h\,\partial_\rho u-u h')\longrightarrow u(0,z)>0
\]
uniformly on that interval. Choose successively smaller fixed radii and then a subsequence with \(\epsilon_n\) smaller than the chosen radius and sufficiently close convergence there for (1). The original crossing path has a subpath crossing the shorter interval within it, by taking first and last hits. This is the forbidden geometry.

### Appendix. Uniform exterior bound used at the artificial cuts

For reference, here is the fixed-order proof from R2467, with equation numbers prefixed by A. It uses the same hypotheses on a single housed rotationally invariant original body as above and allows an arbitrary real unit incident direction. We only need order zero, which is the entire experiment for axial incidence. Letters in this appendix are local.

### Large nodal regions and planar order

Use meridian coordinates \((\rho,z)\), \(\rho\ge0\). A real amplitude \(f\) of fixed integer order \(m\) means that \(f(\rho,z)e^{im\phi}\) solves Helmholtz, is smooth across the free axis, and has zero trace on all material walls. Put \(f=0\) on the material. Off the axis in the fluid,
\[
            (\Delta_3+k^2)f=m^2\rho^{-2} f
\]
where \(f\) alone is interpreted as a rotationally invariant function. It vanishes at free axis points if \(m\ne0\). The same equation holds for its negative.

In a fixed bounded meridian region cut out by circles and the axis, take a connected component of \(\{\sigma f>0\}\), \(\sigma=\pm1\), in the region with \(\rho>0\). Suppose on all the artificial cuts bounding it \(\sigma f\le b\), \(b\ge0\), and its supremum \(M\) is positive and at least \(2b\). Its solid of rotation has volume at least \(c k^{-3}>0\), with \(c\) absolute. Indeed on that solid where \(\sigma f>b\), the function \(\sigma f-b\) has zero boundary values and \(-\Delta_3(\sigma f-b)\le k^2 M\). The free axis points with strict inequality \(\sigma f>b\) in the interior of the cuts are filled in when \(m=0\), since a positive neighborhood on the open meridian is connected there. Comparing with the Newton potential of \(k^2 M\) times the indicator of the solid gives \(M-b\le C k^2 M\,\mathrm{vol}^{2/3}\), by splitting the integral at radius \(\mathrm{vol}^{1/3}\). This maximum principle comparison only uses continuity up to the boundary. Distinct such components consume disjoint volumes, so their number in a fixed ball is bounded.

We use the following elementary planar observation. Suppose ordered points on a circle are attached by arcs of alternating strict signs to components on one side of the circle, with the attaching arcs in that same side except for their endpoints. No component of one sign can recur interlaced with a recurring component of the other sign. Joining two of the attachments inside one open connected component produces a crosscut, which separates the two other attachments by the Jordan curve theorem. For the exterior side use the sphere with infinity added. This works for a semicircle as well, with paths restricted to the meridian half-plane. If there are at most \(H\) components involved, there can be at most \(H^2\) consecutive disjoint pairs of signs \(+,-\), since no ordered pair of components can occur twice.

### A local limit at a fast radial change

We give the scaling argument for the two uses below. In a free meridian annulus let \(M(r)=\sup|f|\) on the circle of radius \(r\) about a specified meridian center. Use the part of the circle in \(\rho\ge0\), even if its center is off the axis. Consider a sequence with \(m\) fixed, and points \(p\) of maximal modulus at radii \(r_*\) satisfying, in the scaled neighborhood described below,
\[
  |f(y)|/M(r_*)\ \le\
       (1+\epsilon(r(y)-r_*)/(a h))^{-a},\qquad
       a\longrightarrow\infty,\quad h\to0,\quad h/r_*\to0.          \tag{A1}
\]
Here \(\epsilon=1\) or \(-1\), \(M(r_*)>0\), and the annulus permits all fixed multiples of \(h\) about the maximizing point, after rotation into three dimensions. We always use (A1) where the base is positive. Flip sign to have \(f(p)>0\).

First let the distance of \(p\) to the axis divided by \(h\) tend to infinity. Rescale lengths by \(h\) about \(p\), and divide \(f\) by \(M(r_*)\). Use coordinates \(t\) in the direction of \(\epsilon\nabla r(p)\) and \(y\) in the meridian tangent direction. The meridian equation tends to the planar Laplace equation. The first order coefficient is \(O(h/\rho)\) and the order zero term \(k^2h^2-m^2h^2/\rho^2\) tends to zero locally smoothly. By (A1) and interior estimates a limit \(v\) is entire harmonic, with \(v(0,0)=1\) and \(|v(t,y)|\le e^{-t}\). Thus
\[
                          v=e^{-t}\cos y .                            \tag{A2}
\]
Indeed the bounded function \(e^t v\) satisfies \((\Delta-2\partial_t+1)e^t v=0\), where the operator acts on the whole product. Its distributional Fourier transform is supported on \(\xi_t=0,\ |\xi_y|=1\). A bounded function with that support is independent of \(t\) (test in the other variables and use the point-support theorem in one dimension). The resulting oscillator and the maximum at zero give (A2).

In the remaining case the distances to the axis in scaled units stay bounded after subselection. Place the scaled origin on the axis at the height of \(p\), and pass to limits \(\rho(p)/h\to s_0\) and \(-\epsilon\nabla r(p)\to(\alpha,\beta)\) in the meridian. We have \(\alpha\le0\): for \(\epsilon=1\) our center will be on the axis, and for \(\epsilon=-1\) the radial derivative with respect to \(\rho\) is at most \(\rho(p)/r_*\). Apply compactness in three dimensions to \(f e^{im\phi}/M(r_*)\), taking \(p\) at azimuth zero. With transverse radius \(s\) and scaled axial variable \(Z\), the nonzero entire harmonic limit satisfies
\[
                       |v|\le \exp(\alpha(s-s_0)+\beta Z).
\]
This follows by Taylor expansion of the meridian radius, whose scaled error on compact sets is \(O(h/r_*)\). If \(\alpha<0\), the bounded function \(e^{-\beta Z}v\) has Fourier transform supported on \(\xi_Z=0,\ |\xi_\perp|=|\beta|\) by its constant-coefficient equation (also when \(\beta=0\)). It is independent of \(Z\). Its exponential transverse decay then gives a continuous two-dimensional Fourier transform supported on a set of area zero, a contradiction. Thus \(\alpha=0,\ |\beta|=1\). With \(t=-\beta Z\) the same Fourier argument now gives
\[
      v=e^{-t}g(s)e^{im\phi},
            \qquad s=\text{scaled transverse radius}.
\]
Here \(g\) is real, solves \(g''+g'/s+(1-m^2/s^2)g=0\) for \(s>0\), and is nonzero somewhere. There are arbitrarily many alternating nonzero values at positive radii. In fact \(\sqrt{s}\,g\) satisfies the oscillator equation with coefficient \(1+(1/4-m^2)/s^2\ge1/2\) for large \(s\), so Sturm comparison and simplicity give the assertion.

In both cases pick as many alternating sample points as desired on the maximizing circle, using the indicated fixed scaled tangential displacements in (A2), or fixed positive transverse radii in the axial limit. The circle converges to the line \(t=0\) locally in this scaling, and the order can be taken along a single arc. Their absolute values are at least \(\eta M(r_*)\) for some fixed \(\eta>0\) after the number of samples is fixed. Choose a fixed \(T\) with \(e^{-T}<\eta/4\). Moving each sample radially from \(r_*\) to \(r_*+\epsilon T h\) stays of its strict sign by local convergence on these finitely many segments (in the axial limit the transverse radii change by \(o(A1)\)). Yet everywhere on that last circle (A1) gives
\[
                            |f|<\tfrac12\eta M(r_*).                  \tag{A3}
\]
If the components containing these samples, cut at the last circle on the side containing the samples, are confined to a fixed housing and any other artificial boundaries also satisfy (A3), we have a contradiction. The volume estimate gives a fixed \(H\) **independent of \(\eta\)**, and the alternating radial attachments violate the planar observation. In uses with a second artificial boundary, its supremum divided by \(M(r_*)\) will tend to zero.

### The true fields outside the housing

Write \(V_m=u_m(\rho,z)e^{im\phi}\) for the azimuthal projection of the total, \(P_m\) for the corresponding projection of the unit plane. Rotation invariance ensures that each \(V_m\) has zero full wall trace, \(V_m-P_m\) is outgoing, and each real quadrature of \(u_m\) is an amplitude as above. For smoothness across the axis this last assertion follows also by reflecting in a meridian plane and conjugating. We first show that for fixed \(m\), uniformly in all bodies and directions,
\[
                    \max_{|x|=S}|V_m(x)|\le C(m,S,k,R),\qquad S>R .   \tag{A4}
\]

Here are details on the fixed free sphere used below. On degree \(l\) the exterior outgoing Dirichlet-to-Neumann map \(\Lambda_S\) has multiplier \(H_l'(S)/H_l(S)\), with \(H_l(r)=h_l^{(1)}(kr)\). It has real part at most \(-1/S\) and modulus at most \((l+1)/S+k\). Indeed \(w=r^2|H_l(r)|^2\) is a polynomial in \(r^{-2}\) by the finite spherical Hankel formula ([DLMF 10.49.6](https://dlmf.nist.gov/10.49.E6)), with constant \(k^{-2}\). From the equation for \(rH_l\),
\[
  w'''+4(k^2-L/r^2)w'+4Lw/r^3=0,\qquad L=l(l+1).
\]
Thus coefficients of \(r^{-2j}\) satisfy
\[
            a_{j+1}/a_j=(2j+1)(L-j(j+1))/(2k^2(j+1))\quad(j<l).
\]
This proves the real-part bounds by logarithmic differentiation, and \(\Im(H_l'/H_l)=1/(kw)\) follows by the conserved radial flux and the end asymptotic. The free exterior Dirichlet solution operator sends bounded \(L^2\) traces on the sphere to a precompact family on compact subsets strictly outside it, with every derivative, also for their far fields. Indeed the map to Neumann data is bounded from \(L^2\) to \(H^{-1}\) by the multipliers. The two Cauchy layers have smooth kernels away from the sphere and in the far pattern. Their scattered fields, with all fixed Cartesian derivatives, are bounded by \(C/r\) on \(|x|\ge S+\delta\) for each fixed \(\delta>0\).

If (A4) fails, normalize by a sequence of these maxima \(L_n\to\infty\). The incident projections divided by \(L_n\) tend locally smoothly to zero, and by the sphere estimates a subsequential limit outside is outgoing. On every larger sphere the flux \(\Im\int\bar V_m\partial_r V_m\) vanishes by Green's formula and the hard wall. The limit therefore vanishes by its outgoing flux and Rellich uniqueness. In particular, for fixed \(S<S'<S''\) the supremum on \(S'\le|x|\le S''\) is \(o(L_n)\) before division.

At a maximizing point on \(|x|=S\) choose a real quadrature \(f_n\) of \(u_m\) attaining \(L_n\) there. Use its maximum modulus \(M_n(r)\) on each meridian half-circle about the origin. Maximize
\[
                           M_n(r)(r-R)^{a_n},\qquad R\le r\le S'' .
\]
Here \(a_n\to\infty\) sufficiently slowly that the maximum cannot occur in \([S',S'']\), by comparison with \(r=S\). It is attained at \(r_*>R\). This is (A1) with \(\epsilon=1,\ h=(r_*-R)/a_n\), with room for every fixed scaled neighborhood. The cut (A3) encloses the samples in the fixed ball of radius \(S''\), with no other artificial boundary. The contradiction proves (A4).

For the axial incident plane only order zero occurs. Applying (A4) on a fixed free sphere and the free-sphere layer estimates beyond a slightly larger radius therefore gives exactly the uniform \(O(1/|x|)\) exterior estimates for the unscaled scattered field with two derivatives used above.
