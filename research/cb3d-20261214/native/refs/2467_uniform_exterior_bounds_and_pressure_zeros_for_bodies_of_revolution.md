# Uniform exterior bounds and pressure zeros for bodies of revolution

## Statement

Fix \(R>0,\ k>0\). Let \(D\) range over original three-dimensional sound-soft solids contained with their closures in \(B_R(0)\), invariant under rotations about the \(z\)-axis. Assume a nonempty bounded connected open material, a connected compact smooth embedded one-sided complete wall, and connected own exterior. There are no uniform assumptions on curvature, length, clearance or resonances. Write
\[
 U=e^{ikd\cdot x}+s,\qquad
 s(r\omega)=e^{ikr}F(\omega;d)/(4\pi r)+O(r^{-2})
\]
for the physical Helmholtz total with zero Dirichlet wall data and outgoing scattered part.

1. Uniformly over all these bodies and all real unit \(d\), for every \(S>R\) and integer \(j\ge0\)
\[
 \sup_{|x|\ge S}|x|\sum_{|\alpha|\le j}|\partial^\alpha s(x)|
       +\|F(\cdot;d)\|_{C^j(S^2)}\le C(k,R,S,j).
\]
In particular **every** original rival giving the identical full complex column lies in a ball fixed solely by \(k,R\), with no rotational requirement on the rival.

2. If the closed materials converge in Hausdorff distance to \(K\), the totals are locally bounded in every \(C^j\) on the unbounded component of \(\mathbb R^3\setminus K\) (on each compact set for all sufficiently late indices). After subselection the limit is Helmholtz there, with one unit plane of a limiting direction plus an outgoing field on the end. No boundary condition on \(K\) is asserted.

3. For an axial incident direction \(d=\pm e_z\) let \(q=\partial_{\nu_D}U\) on the complete wall, normal into the fluid. For **every** real phase \(\gamma\), the number of distinct zeros of
\[
                 \Re(e^{-i\gamma}q)
\]
on the entire generating meridian, counting a circular orbit once and including poles, is bounded by \(N(k,R)\). In particular on the open arcs where \(q\ne0\) the total variation of its locally lifted argument, summed over these arcs, is at most \(\pi N(k,R)\). These conclusions apply to both complete walls of any axially symmetric equal-column pair with the same rotation axis, axial prescribed incidence, and only one member housed at the outset.

The assertions concern true experiments, even one at a time. They do not bound the field inside almost closed cavities or imply a decision on the general connected-body conjecture.

## Proof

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
       a\longrightarrow\infty,\quad h\to0,\quad h/r_*\to0.          \tag{1}
\]
Here \(\epsilon=1\) or \(-1\), \(M(r_*)>0\), and the annulus permits all fixed multiples of \(h\) about the maximizing point, after rotation into three dimensions. We always use (1) where the base is positive. Flip sign to have \(f(p)>0\).

First let the distance of \(p\) to the axis divided by \(h\) tend to infinity. Rescale lengths by \(h\) about \(p\), and divide \(f\) by \(M(r_*)\). Use coordinates \(t\) in the direction of \(\epsilon\nabla r(p)\) and \(y\) in the meridian tangent direction. The meridian equation tends to the planar Laplace equation. The first order coefficient is \(O(h/\rho)\) and the order zero term \(k^2h^2-m^2h^2/\rho^2\) tends to zero locally smoothly. By (1) and interior estimates a limit \(v\) is entire harmonic, with \(v(0,0)=1\) and \(|v(t,y)|\le e^{-t}\). Thus
\[
                          v=e^{-t}\cos y .                            \tag{2}
\]
Indeed the bounded function \(e^t v\) satisfies \((\Delta-2\partial_t+1)e^t v=0\), where the operator acts on the whole product. Its distributional Fourier transform is supported on \(\xi_t=0,\ |\xi_y|=1\). A bounded function with that support is independent of \(t\) (test in the other variables and use the point-support theorem in one dimension). The resulting oscillator and the maximum at zero give (2).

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

In both cases pick as many alternating sample points as desired on the maximizing circle, using the indicated fixed scaled tangential displacements in (2), or fixed positive transverse radii in the axial limit. The circle converges to the line \(t=0\) locally in this scaling, and the order can be taken along a single arc. Their absolute values are at least \(\eta M(r_*)\) for some fixed \(\eta>0\) after the number of samples is fixed. Choose a fixed \(T\) with \(e^{-T}<\eta/4\). Moving each sample radially from \(r_*\) to \(r_*+\epsilon T h\) stays of its strict sign by local convergence on these finitely many segments (in the axial limit the transverse radii change by \(o(1)\)). Yet everywhere on that last circle (1) gives
\[
                            |f|<\tfrac12\eta M(r_*).                  \tag{3}
\]
If the components containing these samples, cut at the last circle on the side containing the samples, are confined to a fixed housing and any other artificial boundaries also satisfy (3), we have a contradiction. The volume estimate gives a fixed \(H\) **independent of \(\eta\)**, and the alternating radial attachments violate the planar observation. In uses with a second artificial boundary, its supremum divided by \(M(r_*)\) will tend to zero.

### The true fields outside the housing

Write \(V_m=u_m(\rho,z)e^{im\phi}\) for the azimuthal projection of the total, \(P_m\) for the corresponding projection of the unit plane. Rotation invariance ensures that each \(V_m\) has zero full wall trace, \(V_m-P_m\) is outgoing, and each real quadrature of \(u_m\) is an amplitude as above. For smoothness across the axis this last assertion follows also by reflecting in a meridian plane and conjugating. We first show that for fixed \(m\), uniformly in all bodies and directions,
\[
                    \max_{|x|=S}|V_m(x)|\le C(m,S,k,R),\qquad S>R .   \tag{4}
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

If (4) fails, normalize by a sequence of these maxima \(L_n\to\infty\). The incident projections divided by \(L_n\) tend locally smoothly to zero, and by the sphere estimates a subsequential limit outside is outgoing. On every larger sphere the flux \(\Im\int\bar V_m\partial_r V_m\) vanishes by Green's formula and the hard wall. The limit therefore vanishes by its outgoing flux and Rellich uniqueness. In particular, for fixed \(S<S'<S''\) the supremum on \(S'\le|x|\le S''\) is \(o(L_n)\) before division.

At a maximizing point on \(|x|=S\) choose a real quadrature \(f_n\) of \(u_m\) attaining \(L_n\) there. Use its maximum modulus \(M_n(r)\) on each meridian half-circle about the origin. Maximize
\[
                           M_n(r)(r-R)^{a_n},\qquad R\le r\le S'' .
\]
Here \(a_n\to\infty\) sufficiently slowly that the maximum cannot occur in \([S',S'']\), by comparison with \(r=S\). It is attained at \(r_*>R\). This is (1) with \(\epsilon=1,\ h=(r_*-R)/a_n\), with room for every fixed scaled neighborhood. The cut (3) encloses the samples in the fixed ball of radius \(S''\), with no other artificial boundary. The contradiction proves (4).

To sum the orders, it suffices to control the large ones on the same fixed sphere. Put \(b_m=(\partial_r-\Lambda_S)P_m\) there. For \(|m|>2kS\), the azimuthal energy alone gives
\[
 \begin{split}
 \tfrac34\int_{B_S\setminus\bar D}|\nabla V_m|^2
 &\le\int_{B_S\setminus\bar D}(|\nabla V_m|^2-k^2|V_m|^2)\\
 &=\Re\int_{\partial B_S}\bar V_m(\Lambda_S V_m+b_m)\\
 &\le -S^{-1}\|V_m\|_2^2+\|V_m\|_2\|b_m\|_2
 \end{split}
\]
with surface norms on the right. The squared norms of \(b_m\) sum uniformly by the free sphere bounds and smoothness of the incident plane. Together with (4) this bounds the full \(L^2\) trace, and the sphere estimates, used at a slightly smaller radius than the requested one, prove part 1 for the field and column. Choose a fixed outer radius so large that \(|s|<1/2\) beyond it. A rival with a point of maximal radius beyond this would have zero trace of this total at that point by approaching radially from infinity, using Rellich and continuation in the unbounded common fluid. This proves the housing conclusion.

### Propagation through free sets

We record the reverse estimate used here. Fix \(S_0>R\) and one order \(m\). In a free meridian disk of radius \(b\) contained with clearance in \(\{|x|<S_0\}\), intersected as always with \(\rho\ge0\), every real amplitude satisfies
\[
 \sup_{D_{b/2}}|f|
       \ \le\ C(k,S_0,m)\big(\sup_{D_{b/4}}|f|
                                      +\sup_{|x|=S_0}|f|\big).        \tag{5}
\]
Use \(D_r\) here only for the concentric meridian disk. If the ratio diverges along a sequence, maximize \(M_n(r)(b-r)^{a_n}\) for \(0\le r\le b\), choosing \(a_n\to\infty\) sufficiently slowly. Comparing with a point of maximal modulus for \(r\le b/2\) shows that \(r_*>b/4\) and \(M_n(r_*)\) dominates the last sphere supremum by factors tending to infinity. This gives (1) with \(\epsilon=-1,\ h=(b-r_*)/a_n\). The components outside the smaller cut (3) and inside \(S_0\) meet precisely the bounds in the planar contradiction. This proves (5), including variable disk sizes. A zero right side forces zero by continuation from the free disk.

For a Hausdorff limit as in the statement take \(S_0\) as large as needed. At each point of the unbounded limiting fluid, there is a compact path in this fluid to a point outside the original housing. Project to the meridian and use rotational invariance. A chain of sufficiently small fixed disks with steps less than a quarter-radius is eventually free, so (4) and (5) applied to real and imaginary parts propagate boundedness near the point.

For the remaining orders \(|m|>2kS_0\) the preceding energy bound at \(S_0\) gives a uniform \(L^2\) bound inside the sphere on their sum, by orthogonality and the azimuthal derivative. On each free ball this sum solves Helmholtz since it is the difference of the total and the finite projection. Interior estimates, finite covers and part 1 now give the asserted local bounds. Subsequence convergence and the form of the limit follow by compactness, including compactness of the incident directions, and the outgoing representation on a fixed sphere.

### Real phase on the complete wall

For axial incidence the total is rotationally invariant. Consider any sequence of bodies and real phases, and write \(u=\Re(e^{-i\gamma}U)\). By part 1 we may extract a smooth local limit outside \(R\), with limiting direction and phase and outgoing scattered term before taking the real part. This real limit cannot vanish on any open set, by analyticity and its plane oscillations at infinity. There is a radius \(S_1\in(R+1,R+2)\) at which the limiting meridian restriction is not identically zero. It is analytic through both poles in the circle parameter. Hence along this subsequence the number of zeros on the half-circle stays bounded. Indeed there are only finitely many limiting zeros, and near each one a derivative of finite order stays nonzero, so apply Rolle's theorem.

The number of meridian sign components in the open half-disk of radius \(S_1\) is bounded along the subsequence. Each component incident to a nonzero arc of the outer cut accounts for one of a bounded number of arcs, and an arc is incident to only one component by local continuity. For all remaining components apply the volume estimate with \(b=0\).

The generating meridian is either a simple closed curve off the axis or a simple arc with ends on it. Indeed away from the axis rotation gives smooth transverse meridian sections, and at an axial point the tangent plane is horizontal by invariance. The local wall graph over this plane gives a single half-arc. The compact connected quotient is therefore a one-dimensional manifold, possibly with boundary. For the arc case reflect it across the axis to give a Jordan curve. In both cases the fluid in the open meridian half-plane is on the exterior side of the Jordan curve, by boundedness of the material and the wall hypotheses.

Put \(h=\partial_{\nu_D}u\) along the meridian. It cannot vanish identically on a subarc because the corresponding open wall patch would have zero Cauchy data. Zero extension through that patch and unique continuation would contradict the plane oscillations. At any off-axis zero of \(h\), there are both signs of \(u\) arbitrarily near on the fluid side. Otherwise the strong minimum principle and the interior tangent ball Hopf lemma applied to the nonnegative sign, which is superharmonic there, would give a nonzero normal derivative.

Suppose the number of distinct zeros were unbounded. Apply the preceding subselection to such a sequence (arbitrarily many marked distinct zeros are enough). In linear order along the meridian, cutting the closed curve at an unmarked point, choose a point of nonzero \(h\) in every interval between successive marked off-axis zeros. Retain a common sign occurring arbitrarily many times, say positive after reversal. Each retained point is attached by a short inward-to-fluid segment to a positive component. At the next marked zero choose a negative component accumulating there, possible by the finite component bound. Among sufficiently many such ordered pairs two repeat both component labels. Join the two positive segments by a simple crosscut in that positive component with endpoints at their wall points. This is possible by open connectedness, shortening the segments as necessary. The two selected zero points are on opposite boundary arcs, disjoint from this compact crosscut. Thus points of the same negative component arbitrarily near them would have to join across the crosscut in the exterior of the Jordan curve, impossible. This proves the bound, adding at most two poles.

Finally on \(q\ne0\) the absolute derivative of a local argument integrates to its variation. The one-dimensional area formula for the argument modulo \(\pi\) bounds that integral by \(\pi N\), since each target angle counts zeros of one real pressure quadrature. One can exhaust the nonzero arcs by compact subarcs for this calculation. The rival assertion uses the housing already proved, then the same argument for its wall.
