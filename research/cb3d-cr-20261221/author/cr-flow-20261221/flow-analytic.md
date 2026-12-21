# A real-analytic buried germ forces the entire exposed continuation at a circular crossing

This calculation uses the analytic-sector proof A of the current stage for the positive arm, with a different domain, turn length and integral estimate. It concerns the physical one-room mirror geometry. The input analyticity is imposed only on the **buried** arm, in a neighborhood of the seam. No analytic regularity of the proposed exposed completion is assumed. An explicit family of nonrotational buried germs with the proposed five-jet then excludes every bounded completion, independently of size, chamber spectrum or distant shape.

## DA1. The statement

Use \(k=1,\ p=e^{iz_{\rm phys}},\ M(x,y,z_{\rm phys})=(-x,y,z_{\rm phys})\), with the one-room geometry and true smooth materials \(A,B=MA\) as in G1. In a full tube of the circle \(x=0,\rho=b>0,\ z_{\rm phys}+iy=\rho e^{i\theta}\) put
\[
           t=\rho-b,\quad u=(t+x)/\sqrt2,\qquad a=(t-x)/\sqrt2 .
\]
Assume the fluid side of the actual wall of \(A\) is \(a>H(u,\theta)\), with \(H(0,\theta)=H_u(0,\theta)=0\). Its arm \(u<0\) is buried and \(u>0\) exposed. Suppose only that \(H\) for \(u<0\) agrees near zero with a jointly real analytic germ \(h(u,\theta)\) on an open neighborhood of the entire zero circle.

Under an equality of the complete complex far fields the following hold.

1. The true total \(Y\) on the exterior of \(D=A\cap B\) extends as a real analytic Helmholtz solution across the whole seam.
2. The actual graph \(H\) equals \(h\) on both arms in a full collar. The exposed face is real analytic throughout its open part, hence fixed by this germ when the continuation exists as a connected, embedded completion with boundary only on the seam.

Thus a choice of analytic buried germ can already preclude every exposed completion. The cost and shape of moves away from this germ are irrelevant to that exclusion. For example DA6 below gives arbitrarily large smooth nonrotational physical starting geometries whose buried germ has no bounded matching continuation at all.

## DA2. The real sector and the characteristic function

Recall the one-room partition. The exterior of \(D\) is the connected union \(G_A\cup G_B\), with overlap \(E\), and has angle \(3\pi/2\) at the seam. Under equality, the two physical totals agree in \(E\) by Rellich. They glue on this union to the actual Dirichlet total \(Y\) of \(D\). Indeed they solve the equation on an open cover, have finite local energy up to the edges by their own smooth-wall regularity, zero trace on the two open buried faces and the given incident wave and radiation law at infinity. The glued field is even under \(M\). In particular its real one-sided Taylor polynomials at the seam are the same on the two covering domains, by agreement of the fields and all derivatives on the open overlap. On the entire closed reentrant sector it has the common Taylor estimates through every finite order with all fixed derivatives, by the two smooth physical up-to-boundary estimates. The zeroth and first orders vanish since the gradient is normal to each of two transverse zero walls. This reasoning requires the actual physical match.

Use the characteristic coordinates and weighted field
\[
       z_1=t+ix,\quad z_2=t-ix,\qquad W=\sqrt{\rho/b}\,Y .
\]
The real slice has conjugate coordinates. The differential equation is
\[
        \partial_{z_1}\partial_{z_2}W=-\mathcal L W,\qquad
  \mathcal L(z_1,z_2)=\frac14
        \left(1+\frac{\partial_\theta^2+1/4}{(b+(z_1+z_2)/2)^2}\right),
\]
as follows by removing the cylindrical first derivative. We use the analytic strip and characteristic construction of A, Sections 1–2. We give the changes needed for the reentrant sector and indicate the estimates explicitly. Only the local analytic graph and the physical regularity just proved enter.

In the analytic straightening
\[
             u=U+h(A',\theta),\qquad a=A'+h(U,\theta)
\]
the open fluid sector is the complement of the closed quadrant \(U,A'\le0\) locally, because the two boundary arcs of the intersection are the negative arms of these coordinate axes. The false interpretation of either analytic extension as a prescribed physical positive wall is unnecessary. In these variables the form has analytic uniformly elliptic coefficients up to the whole sector, and zero Dirichlet value at its two endpoints. The proof of (A1) applies on this larger angular interval. Indeed its first cutoff bounds for \(\partial_\theta^j W\) in the straightened energy norm on \(n\) nested tubes of radii decreasing by equal steps use only the weak equation, zero traces, angular periodicity and analytic coefficient bounds. Each bound has the form
\[
        B_j\le C n B_{j-1}+C\sum_{l=1}^j
                    \binom jl K^{l+1} l!\,B_{j-l}
\]
by the differentiated gradient and potential terms as in (A2). Here derivatives in the straightened coordinates are understood and \(j\le n\). All fixed differentiations are allowed by the smooth matched solution, or tangential difference quotients. Thus \(B_j\le B_0(C_1 n)^j\). On strips of bounded width in log radius about radius \(r_*\), the comparable gradient norm is in the three directions \(\partial_{\log r},\partial_\varphi,r_*\partial_\theta\) with uniform analytic coefficient bounds. Angular Poincaré on an interval of length \(3\pi/2\) still controls the value norm. The identical nested-strip estimate for radial log derivatives and the recovery of the remaining angular derivatives by solving for the second angular derivative, as in A Section 1, have unchanged constants up to fixed factors. These arguments need no convexity or \(H^2\) estimate for a general forced reentrant problem. Uniform Taylor neighborhoods on the scaled strips and the analytic inverse straightening, differing from the identity by \(O(r)\) in scaled coordinates, give
\[
              |W|+r|\nabla_{t,x}W|\le C
\]
on the enlarged real sector \(|\arg z_1|<3\pi/4+\epsilon\) for small radii, holomorphically for \(\theta\) on a fixed strip. A positive \(\epsilon<\pi/4\) can be fixed. Its Fourier coefficients in \(\theta\) and scaled first derivatives thus have exponential bounds \(C e^{-c|\ell|}\).

Use an argument sector \(S_0=\{0<|z|<r_0,\ |\arg z|<L\}\) with \(3\pi/4<L<3\pi/4+\epsilon<\pi\). It is not convex. For (A4)–(A5), convexity is not needed. The scalar Riemann kernel of each Fourier order is constructed on a small full bidisk by integrating along segments there. Its \(j\)-th iterated term is bounded by \((C(1+|\ell|)^2s^2)^j/(j!)^2\) for all four arguments of modulus at most \(s\). It therefore costs at most \(e^{C(1+|\ell|)s}\) and its first derivatives cost at most an additional \(C s(1+|\ell|)^2\). In (A5) for the real-slice field choose paths by spherical arcs at the endpoint radii to the positive ray and the segment there. They are inside the enlarged sector. Independence of path follows from the closed form and simple connectivity. For clarity the formula for each Fourier component, with \(P=(\bar\beta,\beta),Q=(\alpha,\bar\alpha)\), is
\[
 \frac{W_\ell(P)+W_\ell(Q)}2+
 \frac12\int_P^Q
       (R W_{\ell,z_1}-W_\ell R_{z_1})\,dz_1
              -(R W_{\ell,z_2}-W_\ell R_{z_2})\,dz_2 ,
\]
where \(R\) solves the equation of that order with values one along \(z_1=\alpha\) and \(z_2=\beta\). The endpoint cancellations in (A5) give holomorphy in \((\alpha,\beta)\). The arcs have length bounded by a fixed multiple of the corresponding radius. On the positive ray the scaled estimates have both the Fourier exponential bound and the physical \(O(r^2)\) bound, so they are bounded by \(C r e^{-c|\ell|/2}\), sufficient for the radial integral. The angular arcs at small radii tend to zero at each fixed order on closed smaller sectors by rescaling and analytic compactness from the strip bounds, since the limit vanishes on the original open sector by the real Taylor estimates. These facts give the same holomorphic two-variable solution \(\mathcal W\) and common axis values \(f(z,\theta)\) as (A3)–(A6), now on the product of \(S_0\) with itself and a fixed angular strip. It is bounded after decreasing \(r_0\) and the strip width, and \(f\) tends to zero at the vertex on smaller sets. In particular
\[
   \mathcal W(z_1,z_2)=f(z_1)+f(z_2)
      -\int_0^{z_1}\int_0^{z_2}\mathcal L(s,v)\mathcal W(s,v)\,dv\,ds .  \tag{DA1}
\]
The angular argument is suppressed. The construction from \(f\) by radial segments and Fourier summation is unique with the usual small strip loss of (A6), also for the larger sectors.

## DA3. The three-quarter turn and the two factorials

Put \(\Delta=3\pi/2\). On the buried wall of \(A\),
\[
      z_1=e^{i\pi/4}(u-ih(u,\theta)),\qquad
      z_2=e^{-i\pi/4}(u+ih(u,\theta)),\qquad u<0.
\]
The arguments have marks \(-3\pi/4,+3\pi/4\) to leading order. On the reflected buried wall take \(z_2=g(z_1,\theta)\) by interchanging this pair and analytic inversion. Then \(g(z,\theta)=i z+O(z^2)\) with marked shift **\(-\Delta\)**, and \(g^{-1}\) has shift \(+\Delta\). As in (A7), \(g_z\) stays nonzero and \(g_\theta/g_z=O(z^2)\) uniformly in the angular strip. The physical Dirichlet condition gives \(\mathcal W(z,g(z,\theta),\theta)=0\) near the ray \(\arg z=\Delta/2\) by analytic continuation along the real curve first and in the angular variable next.

For a sector \(S\) centered at a marked argument \(\kappa\) with half-width \(L\in(\Delta/2,\pi)\), apply the construction of A Section 3 with this \(g\). For the function \(P(z,w)=\mathcal W(z,g(w,\theta),\theta)\) the operator is
\[
     \mathcal P(z,w)=\frac{g_w(w,\theta)}4
       \left(1+\frac{D_\theta^2+1/4}{(b+(z+g(w,\theta))/2)^2}\right),
   \qquad D_\theta=\partial_\theta-\frac{g_\theta}{g_w}\partial_w ,
\]
where the reciprocal multiplies after the displayed differentiations. On an initial overlap band with \(w\) near \(\kappa+\Delta/2\), the two boundary values \(P(z,0)=f(z)\) and \(P(w,w)=0\) give
\[
     P(z,w)=f(z)-f(w)+\mathcal K P(z,w),\qquad
     \mathcal K P=-\int_0^w\int_w^z\mathcal P(\xi,\eta)P(\xi,\eta)
                                                    \,d\xi\,d\eta .     \tag{DA2}
\]
The lower first-variable endpoint in the inner integral is the outer \(w\). The original positive sector argument used a straight segment between arbitrary sector points here. This is where a change is required.

For two points \(z,w\) let \(d_S(z,w)\) denote the intrinsic length distance in the argument sector. For angular difference less than \(\pi\) it is the straight segment length, and for difference at least \(\pi\) it is \(|z|+|w|\) through the vertex in the metric completion. Indeed in the second case any path crosses the opposite ray to the starting point. Travel to that ray costs at least the initial radius plus the crossing radius, and the remaining travel at least the final radius minus the crossing radius. Shrinking a connecting arc about zero attains the infimum. Use
\[
                           D_S(z,w)=|w|+d_S(z,w).
\]
Integrals along a path through the vertex are limits along radial segments and shrinking arcs. The integrands in (DA2) are holomorphic on a simply connected sector, with the derivative bounds below making the shrinking arcs negligible. Holomorphy in the endpoints also follows by writing the inner integral as the difference of two radial primitives from zero. In particular these path choices do not force holomorphy through the vertex.

The iterated estimate with narrowing parameter \(\delta\) of (A10) becomes
\[
    |\mathcal K^j P(z,w,\theta)|
       \le \|P\|_\infty
       \frac{(Cj^2/\delta^2)^j}{(j!)^2}|w|^j D_S(z,w)^j .           \tag{DA3}
\]
As in A, shrink the argument half-width, angular strip and relative radius by \(\delta\), via \(j\) successive intermediate domains. The distance formula is unchanged on the smaller domains for their points. On Cauchy circles of radius \(c\delta|\eta|/j\) about the second variable \(\eta\) and \(c\delta/j\) in \(\theta\), the weight \(|\eta|^l D_S(\xi,\eta)^l\) for \(l<j\) grows by at most a fixed factor. Indeed the small straight segment to the new \(\eta\) stays in the preceding sector and the triangle inequality adds at most twice its length to \(D_S\). Coefficients of \(\partial_\eta,\partial_\eta\partial_\theta,\partial_\eta^2\) in the transformed angular operator have orders at least \(2,2,4\) in \(\eta\) by the graph bound. Thus the derivative cost is \(Cj^2/\delta^2\). On the minimizing path from \(w\) to \(z\) and the radial segment \(0\) to \(w\), we have
\[
                 D_S(\xi,\eta)
            \le |\eta|+d_S(\xi,w)+|w-\eta|
             =|w|+d_S(\xi,w).
\]
Integration in \(\eta\) of \(|\eta|^l\) gives \(|w|^{l+1}/(l+1)\). Integration in \(\xi\) of \((|w|+d_S(\xi,w))^l\) costs at most \(D_S(z,w)^{l+1}/(l+1)\), since distance along the minimizing path is its arclength. The same bound applies to the two radial parts of a minimizing path through the vertex. This proves (DA3) including both factorial gains.

As \(D_S\le3r_*\) on a sector of radius \(r_*\), the series (A11) converges with the estimate
\[
                |P(0,w)+f(w)|\le C(r_*/\delta)^2\|f\|_\infty
\]
if \(r_*/\delta\) is small. On a smaller overlap with the second variable restricted to the original angular band it is the actual solution, by the same iterative remainder estimate since the radial second-variable segment stays in that band. The new characteristic data on the sector \(S'\) centered at \(\kappa-\Delta\) are \(P(0,g^{-1}(\zeta,\theta))\) with the inverse mark increased by \(\Delta\). Their equality to the old \(f\) on the overlap is first obtained on the narrower band, hence on the full common sector by holomorphy. The input for the next turn follows by the gluing argument of A Section 3. Explicitly, the two reconstructions (DA1) agree when both variables are in the common sector. On the first variable in its interior overlap near \(\kappa-\Delta/2\), the equality of the new reconstruction with \(P(z,g^{-1}(\zeta,\theta))\) continues in \(\zeta\) throughout the new sector. Substitution \(\zeta=g(z,\theta)\) yields the new zero graph by the diagonal condition in (DA2). Both arguments lie strictly inside their required sectors by the margin \(L-\Delta/2>0\) and the small graph error. Counterclockwise continuation uses \(g^{-1}\) and the mirror symmetry.

One may retain half-width bounded strictly between \(\Delta/2\) and \(\pi\) and a fixed positive angular strip through \(N\) turns, choosing \(\delta=\delta_1/N\), starting radius \(r_1/N^2\) and using losses as in (A12)–(A14). The overlap bands now lie about the rays \(\kappa\pm\Delta/2\), with a fixed margin. The inverse substitution requires an angular and relative radius allowance \(O(r_*)\), covered by the same losses. The accumulated size factor is at most \((1+C(r_*/\delta)^2)^N\), uniformly bounded. Holomorphic continuations for different \(N\) agree by uniqueness on the argument cover. Consequently
\[
                    \mathcal A(\lambda,\theta)=f(e^{-\lambda},\theta)
\]
has a bounded continuation to \(\Re\lambda>D(1+\sqrt{|\Im\lambda|})\) on a common angular strip. Indeed \(N\) of order \(2+|\Im\lambda|/\Delta\) suffices and the radius restriction costs only \(O(1)+2\log N\) on the real part.

## DA4. One full marked turn from one sector continuation

Let \(\mathscr W\) denote the common formal Taylor series of the physical field \(W\) at the seam and \(\mathscr f(z,\theta)=\mathscr W(z,0,\theta)\). The formal equation and the formal identity \(\mathscr W(z,g(z,\theta),\theta)=0\) hold by the real smooth equation and the analytic buried parameterization. Each finite set of its coefficients is holomorphic on some angular strip. Here this follows directly from the actual Taylor bounds. On any fixed ray in the interior of the real sector the \(\ell\)-th angular Fourier component at transverse radius \(r\) is bounded by \(C e^{-c|\ell|}\) and has an order \(n\) Taylor approximation with error \(C_n r^{n+1}\), uniformly in \(\ell\). Evaluate at \(n+1\) distinct fixed positive multiples of \(r\) below one. Inverting the scaled Vandermonde matrix bounds each degree \(j\le n\) coefficient on that ray by
\[
                   C_n r^{-j}(e^{-c|\ell|}+r^{n+1}).
\]
Choose \(r=c_0 e^{-c|\ell|/(n+1)}\) with fixed small \(c_0\). This gives exponential decay for all these coefficients. Finitely many rays suffice for the homogeneous Cartesian polynomials by ordinary polynomial interpolation, proving the strip claim.

The proof of A Section 4 now gives the asymptotic expansion \(\mathscr f\) on every closed subsector of the original interior \(|\arg z|<3\pi/4\), on a possibly order-dependent angular strip. In detail solve (DA1) in a small disk with polynomial axis data \(\mathscr f_{\le n}\). The formal equation determines the mixed coefficients, so the real slice agrees with the Taylor series through order \(n\). The difference of the real-slice angular Fourier modes and scaled first derivatives has bounds both \(O_n(r^{n+1})\) and \(O_n(e^{-c_n|\ell|})\). Apply the kernel formula of DA2 to this difference with one endpoint zero along a single ray. The geometric mean of the two bounds gives \(O_n(r^{(n+1)/2})\) after the summation on a smaller strip and for small radius. Taking \(n\) large compared with a desired order and truncating proves the claimed asymptotics.

A distinction from the quarter-turn argument is that four of the new turns would rotate by \(6\pi\). Instead take **one clockwise continuation**. The sector centered at \(-3\pi/2\) contains the marked ray at \(-2\pi\) strictly inside it. Its preimage under the inverse substitution of DA3 is near the ray \(-\pi/2\) in the original sector, where the preceding asymptotics are known. On a fixed sufficiently small subband about \(-\pi/2\), the solution of (DA2) at \(z=0\) uses only the original data on that subband in its integral iteration. Indeed all integration paths may run radially to or from zero there, and throughout the iteration both variables can remain in that subband. One can equivalently restrict (DA3) to a smaller convex subsector about this ray.

For each desired order, the series tail starting at index \(j_0\) is \(O(|w|^{2j_0})\) at \(z=0\) by (DA3) with radius a fixed multiple of \(|w|\) and fixed smaller margins. For the finitely many earlier terms substitute the expansions, using smaller strips and sectors. Each \(\mathcal K\) raises the total order by at least two, since (DA2) uses two integrals and each occurrence of a second-variable derivative has at least a compensating factor of that variable. Cauchy circles with radius proportional to its modulus control the derivatives of remainders. Thus the resulting series is the unique formal solution of (DA2), which is \(\mathscr W(z,g(w,\theta),\theta)\) by the two formal identities above. At \(z=0\) this is \(\mathscr f(g(w,\theta),\theta)\). After the inverse substitution the series is again \(\mathscr f\), now on the marked ray at \(-2\pi\). In particular, for each real angle,
\[
      \mathcal A(x+2\pi i,\theta)-\mathcal A(x,\theta)
                           =O_m(e^{-mx})\qquad(x\to+\infty)
\]
for every positive integer \(m\).

Apply the half-plane argument of A Section 5 to this difference. It is bounded analytic on the parabolic domain of DA3 after a fixed increase in \(D\). The map \(\lambda=\xi+C_1\sqrt{1+\xi}+C_2\) with sufficiently large positive constants takes \(\Re\xi>0\) into the domain, since \(|\Im\sqrt{1+\xi}|\le\Re\sqrt{1+\xi}\) and \(\sqrt{|\Im\xi|}\le\sqrt2\,\Re\sqrt{1+\xi}\). Normalize the composed function by a constant so its modulus is at most one. Its negative log modulus is at least \(mR\) on \([R,2R]\) for all sufficiently large \(R\). The positive comparison function
\[
     \int_1^2\log\left|\frac{\xi+Rt}{\xi-Rt}\right|\,dt
\]
on the slit half-plane is bounded uniformly on that slit by scaling and log integrability, vanishes on the imaginary axis and at infinity, and after multiplication by \(R\) tends to \(2\log(2)\Re\xi\) at each fixed interior point. The superharmonic comparison principle and then \(R\to\infty\), \(m\to\infty\), force the composed function to vanish. Thus the full \(2\pi i\) difference vanishes, first for real angles then on the common smaller strip. The characteristic data are bounded and single-valued on a punctured disk times that strip and extend through zero by the contour formula. The disk solution of (DA1) provides the analytic extension through the seam, after undoing the weight \(\sqrt{\rho/b}\).

## DA5. Forced exposed continuation

The extended analytic field has zero trace on the analytic graph \(a=h(u,\theta)\) by the identity theorem from the buried arm. It has zero trace on the actual graph \(a=H(u,\theta)\) as well, because it agrees with the true glued field on the exterior of \(D\) near the seam and hence with the physical total from the actual fluid side. Factor it in a uniform smaller collar as
\[
                       W=(a-h)G(u,a,\theta)
\]
with analytic \(G\), by normal integration in \(a\). If \(H-h\) is nonzero somewhere in the connected collar, the interior of its zero set is a nonempty proper open set containing the negative arm. At a relative boundary point of that interior all derivatives of \(H-h\) vanish by approach through the interior. The same point is approached by points of the open set \(H\ne h\), so every derivative of \(G(u,H,\theta)\) vanishes there. Thus every derivative of \(G(u,h,\theta)\) vanishes there by the chain rule. The latter analytic function is zero in a neighborhood. This gives zero Cauchy data for the extended field on a surface patch, impossible by continuation to the genuine incident-plus-outgoing solution. Therefore \(H=h\) in the collar, with no nonvanishing pressure assumption.

The actual open exposed face is an interior zero surface of the physical mirror field, so it is analytic by the analytic graph lemma L1 of the exposed-patch proof, also at singular zero points. Connected analytic continuations with no boundary in \(x>0\) which share an open patch must coincide there. For clarity, the subset of one face in \(x>0\) where the two faces agree locally is open. At a limit point there the other wall is still present by compactness of the full wall. The tangent planes agree by convergence from overlapping patches, and the local graph identity follows by analyticity and the presence of an open common subpatch in the local charts. This proves relative closedness. The exposed side is connected because the whole wall is connected, has no further boundary or seam in the positive half-space and has just one connected collar on that side. Any additional component would need to meet the seam in its closure or be an open and closed component of the whole wall. The collar rules out the first possibility and connectedness rules out the second. The same reasoning applies to another analytic continuation on the other face. This proves the uniqueness assertion, and also applies in one direction to an unbounded connected analytic comparison graph by using compactness only of the true physical wall.

## DA6. An explicit obstruction local to the buried germ

For \(v=\omega_x\) on the unit sphere, put \(c_0=1/2\), \(F(\omega)=2+\omega_y>0\) and
\[
   P_5(v)=v+v^2+\frac{11}6v^3+\frac{95}{24}v^4+
                      \left(\frac{b^2}{15}+\frac{1189}{120}\right)v^5,
     \qquad L(v)=\frac{P_5(v)}{1+(2v)^6}+\frac{v^7}{2}.
\]
Choose a smooth cutoff \(\xi=1\) for \(v\le1/8\), \(\xi=0\) for \(v\ge1/4\), \(0\le\xi\le1\). Let
\[
       c(v)=\frac{\xi(v)}{c_0-v}+\frac{1-\xi(v)}{c_0},
    \qquad R(\omega)=b\exp\{L(v)+v^6 F(\omega)c(v)\} ,
\]
where the first summand in \(c\) is extended by zero from \(v<1/4\). Take the physical wall to be this radial graph, with material the radial interior including the origin.

For every \(b>0\) this is a smooth bounded positive graph on the whole sphere. The material, entire embedded boundary and exterior are connected. For \(v>0\), \(c(v)\ge1/c_0>c(-v)\) and \(L(v)>L(-v)\) by its positive odd terms over the even positive denominators. Hence \(R(\omega)>R(M\omega)\) strictly on this side. The seam is the single circle \(v=0,\rho=b\), transverse and orthogonal since \(\partial_v R=b\) there. The chamber on the negative side consists of positive radial intervals between the smaller and larger radius over the open negative hemisphere. It has positive volume, is connected and meets the unbounded connected common exterior along the required open face. No bounded common component is present. The transverse orientation in DA1 follows from the slope \(1\) of \(\rho\) versus \(x\) there and the upper radial fluid side. More explicitly \(x=R v,\rho=R\sqrt{1-v^2}\) have derivatives \(b,b\) at zero, so \(\partial_v u=\sqrt2 b\) and \(\partial_v a=0\). The real analytic change of variables gives an analytic buried germ in \(u,\theta\), genuinely azimuth-dependent, with the original logarithmic radial five-jet since the additional term starts at degree six.

Fix just this buried germ, allowing any smooth changes of the buried wall away from it and any admissible exposed continuation in the same model. If there were matching, DA5 would identify the exposed germ with the analytic extension
\[
       R_{\rm ext}(\omega)=
            b\exp\left\{L(v)+\frac{v^6 F(\omega)}{c_0-v}\right\},
                                      \qquad 0<v<c_0 .
\]
This is a connected embedded analytic graph wholly in \(x>0\). Its full graph would agree locally with the true positive wall everywhere, by the open and closed continuation argument on the comparison graph in DA5. But \(R_{\rm ext}\to+\infty\) as \(v\uparrow c_0\), since \(F\ge1\). A compact physical wall cannot contain it. Thus this germ excludes **all** admissible completions on both remote sides, without using an imposed pressure mismatch, low spectral level, rotational band, or a uniform bound on the size of the candidate. The obstruction persists for every positive \(b\) and uses the specified pure incident throughout.
