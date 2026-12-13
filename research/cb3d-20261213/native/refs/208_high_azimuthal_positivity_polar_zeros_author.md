# Polar exterior zeros of nonaxially illuminated rotational obstacles

## Statement

Let \(A\) be a smooth original CB body of revolution with connected own fluid \(G_A\); its complete boundary is sound-soft. Use \(p=e^{ikd\cdot x}\), \(k>0\), \(d\) not parallel to its axis. Write \(h\) for its axial height span, \(a=\max_{\bar A}r\) for its maximum distance to the axis and \(d_z\) for the longitudinal component of \(d\). If either
\[
                 k |d_z|(h+a)<\pi
       \qquad\text{or}\qquad H^1(G_A;\mathbb Z/2)=0,                   \tag{1}
\]
then the full complex zero set of the true total field **in its own open fluid** has Newtonian capacity zero, for every size and allowed topology satisfying the stated alternative. The first alternative includes every equatorial incidence at every frequency, even for large solid tori. The second includes smooth spherical-type reference bodies of revolution at every nonaxial incidence regardless of size.

In the first case there is a more explicit high-azimuthal-order property. On a finite cylinder enclosing \(A\) the real parts of all sufficiently high positive azimuthal components, after removal of their constant incident phase and one common height phase, are strictly positive at every off-axis fluid meridian point. At every other fixed off-axis fluid meridian point some sufficiently high components are nonzero. In particular the true field cannot vanish on an entire off-axis circle in its fluid.

Consequently, using the compact hard-realizer classification (compact-hard-realizers-revolution.md), for either alternative the reference is determined up to polar sets even among arbitrary compact hard scatterers with connected complement. Regular-closed solids are forced to equal \(\bar A\) as sets. The capacity-zero conclusion concerns the exact nodal set of a single actual physical wave. No second incident wave is prescribed.

## Proof

Use cylindrical coordinates about the reference axis. Put \(\lambda=k|d_\perp|>0,\ v=kd_z\). At order \(m\ge1\) the projected true total field, after dividing off \(e^{im\phi}\) and its constant unit incident factor, has meridian coefficient
\[
                  V_m(r,z)=e^{ivz}J_m(\lambda r)+s_m(r,z)
\]
with \(s_m\) the actual outgoing projected correction. In \(G_A\) this satisfies
\[
 (\partial_r^2+r^{-1}\partial_r+\partial_z^2+k^2-m^2/r^2)V_m=0
\]
and vanishes on its full rotational wall, also tending to zero on the axis by interior or smooth-wall regularity when the axis is reached. For every fixed \(a_1>a\), the \(L^1\) norm of the actual order-\(m\) conormal density on the wall is at most \(C(\lambda a_1/2)^m/m!\). Indeed the true Dirichlet map on the fixed smooth body is bounded from a fixed sufficiently large incident boundary Sobolev norm (including the incident normal derivative in the total conormal) to \(L^1\). Apply it to the projected incident Bessel factor on a neighborhood of the wall, where the leading term is \((\lambda/2)^m(x_1+ix_2)^m/m!\) times the axial phase and a uniformly bounded Bessel series in \(r^2\). Any fixed number of derivatives costs at most a fixed polynomial in \(m\), absorbed by the slack in \(a_1\). This bound refers to the projected **true** source because rotations commute with the direct problem. Uniformly in \(0<r\le R\), for each fixed \(R\),
\[
 J_m(\lambda r)=\frac{(\lambda r/2)^m}{m!}(1+O_R(1/m)).
                                                                    \tag{2}
\]
This follows from its convergent power series; the factor in parentheses is real and positive for large \(m\).

Suppose the phase-width condition in (1) holds. Choose \(S>a_1>a\) and \(\epsilon>0\) with \(|v|(h+S+2\epsilon)<\pi\), also permitted when \(v=0\). Write \(z_-,z_+\) for the actual extreme heights of \(A\), \(z_c=(z_-+z_+)/2\). Take the cylinder \(0\le r\le R\), \(z_- - S/2-\epsilon\le z\le z_++S/2+\epsilon\) with \(R>S\). At all real meridian points with \(r\ge S\) the kernel in the conormal representation is bounded uniformly by the positive radial separation \(S-a\). On compact \(r\) intervals there this bounds \(|s_m|/J_m(\lambda r)\le C(a_1/S)^m\) for large \(m\), uniformly in real \(z\). It applies in particular on the lateral cylinder.

We need the comparable bound close to the axis on either end face. If \(0<r\le S\) and all source heights are at least \(S/2+\epsilon\) from \(z\), complexify the observation angle with \(\xi=e^{i\phi}\). On \(1\le|\xi|\le S/r\) the real part of the squared source distance at radial and angular coordinates \(b,\phi_y\) satisfies
\[
 \begin{split}
 \Re Q_y&=\Re\{r^2+b^2+(z-y_3)^2-rb(\xi e^{-i\phi_y}+\xi^{-1}e^{i\phi_y})\}\\
 &\ge (z-y_3)^2-b(S-b)+r^2(1-b/S)
 \ \ge (S/2+\epsilon)^2-S^2/4>0 .
 \end{split}
\]
Here \(0\le b\le a<S\). The physical positive square-root kernel continues through this annulus with a uniform bound; its imaginary squared-distance part is bounded since \(r(|\xi|+|\xi|^{-1})\le2S\), and the real part of \(Q_y\) has the fixed lower bound. The angular scattered projection there is exactly \(s_m(r,z)\xi^m\) times a constant unit factor, by identity from real angles. Evaluating on \(|\xi|=S/r\) and using the projected conormal bound yields
\[
         |s_m(r,z)|\le C(r/S)^m(\lambda a_1/2)^m/m! .
\]
In combination with (2) this is the required exponential relative estimate all the way to the axis, for both end faces and also beyond them.

On the real boundary faces of the cylinder at positive radius, \(\Re(e^{-ivz_c}V_m)>0\) for all sufficiently large \(m\): the incident factor \(\cos(v(z-z_c))\) has a uniform strictly positive lower bound there. On the material wall \(V_m=0\) and on the axis its projected value is zero. Choose \(m>kR\) also. The real elliptic meridian equation then has strictly negative zeroth-order coefficient. A negative minimum in this bounded cylinder portion would have to be an off-axis interior minimum, contrary to the equation. The strong maximum principle gives strict positivity in each off-axis fluid component: a point of that component has a physical fluid path to infinity avoiding the axis, and the path first reaches an artificial cylinder face in the fluid at positive radius, where the value is strictly positive. The path can avoid the axis by perturbation in the three-dimensional open connected fluid and projection to the meridian. This proves the cylinder assertion. At fixed points beyond the cylinder its side or end estimates above and (2) with a larger fixed \(r\)-bound give nonvanishing for every sufficiently large \(m\). A complete real circle of total zeros would make every azimuthal coefficient vanish at its base, impossible.

Recall the established nonaxial complex-azimuth argument of nonaxial-body-of-revolution-singleton.md (native 20261129T093242Z_511638d98218): in the actual rotational fluid, a smooth common-zero sheet transverse to the rotation vector would yield a graph of angular roots on an open meridian disk and hence common roots at a continuum of path parameters on its rational meridian to infinity. The compact-cut theorem makes each such analytic common-zero curve have constant path parameter. Thus every smooth two-dimensional stratum of the spatial real analytic zero set must be tangent to the rotation vector. At an off-axis point of that stratum the local angular orbit then lies in the sheet and the full fluid orbit has zero field by analytic identity. The high-mode result has ruled this out under the first alternative. The remaining analytic zero set has locally real dimension at most one. Countable local stratification into regular arcs and points gives zero Newtonian capacity in three dimensions (logarithmic tubular cutoffs on compact smooth arcs, followed by countable subadditivity).

For the independent cohomological alternative, locally take a real analytic gcd \(g\) of \(\Re U_A,\Im U_A\). Compatible choices define a real line bundle with section on \(G_A\). In detail the convergent local ring is factorial; one may complexify and use a generic real Weierstrass direction, pairing the monic irreducible factors by conjugation to get the common real factor with minimum multiplicities. After division, residual complex germs have common locus of codimension at least two, which persists in a smaller neighborhood. The local common factors therefore differ by nowhere-zero units on overlaps. These are the fixed-parameter divisor facts in frequency-divisor-exclusion.md. At each real zero of the common factor its first nonzero homogeneous part \(P\) takes both signs: for a nontrivial real quadrature of \(U_A\) its first term is harmonic \(H=P Q\), and \(\int_{S^2}H Q=0\) by harmonic orthogonality to a lower-degree polynomial. A nonzero one-signed \(P\) would instead give a strict sign for \(\int P Q^2\). This gives sign change arbitrarily close to every such zero.

If \(H^1(G_A;\mathbb Z/2)=0\), the real line bundle is orientable and can be continuously trivialized. Fix its sign positive at infinity, where the true wave is nonzero. A real divisor zero would give a negative open region. It contains a point with nonzero \(U_A\) since that field cannot vanish on an open set. Its nonzero component is bounded, because the continuous divisor section cannot change sign there and is positive outside a large ball. But the true nonzero set of a nonaxial rotational body is connected, as proved in stable-connected-nonzero-sets.md and independently within compact-hard-realizers-revolution.md: the regular sheets are invariant under rotation, the lower-dimensional boundary strata are polar, and a bounded component would support infinitely many independent rotated plane fields as Dirichlet eigenfunctions. Thus the real gcd has no zero. The coprime residual common complex loci have dimension at most one, so their real loci have real dimension at most one and again are polar. In particular a smooth spherical-type embedded wall has simply connected exterior (smooth Schoenflies), or use Alexander duality over \(\mathbb Z/2\) for its closed ball material; either gives the stated cohomology condition.

The final assertion follows by substitution of this polar zero set into the exact classification (1) of compact-hard-realizers-revolution.md.
