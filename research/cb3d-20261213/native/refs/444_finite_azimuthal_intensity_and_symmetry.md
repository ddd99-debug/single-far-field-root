# Finite azimuthal content of the measured scattering intensity determines axial symmetry

## Statement

Fix the original positive wavenumber, the coefficient-one plane \(e^{ikd\cdot x}\), and any original smooth connected sound-soft CB body, with complete connected wall and connected own exterior. Write \(F\) for its measured complete complex far field and \(I(\omega)=|F(\omega)|^2\). Let \(e\) be any unit vector, initially unrelated to \(d\).

Suppose that on each of uncountably many distinct latitudes \(\omega\cdot e=w\in(-1,1)\) the scattering intensity as a function of azimuth is a trigonometric polynomial. Its degree may vary without any prescribed bound. Then \(d\parallel e\), the material is a body of revolution about a line parallel to \(e\), and \(I\) is independent of azimuth everywhere on the observation sphere. The same conclusion holds for a common finite degree bound on any set of latitudes with an accumulation point in \((-1,1)\). Conversely every body of revolution illuminated along its axis has this property even if the axis misses the coordinate origin. In particular the one-plane intensity of a nonempty original obstacle is never a finite spherical harmonic polynomial on \(S^2\), including a constant. For a fixed axis not parallel to the prescribed incidence, at most countably many latitudes can have trigonometric-polynomial intensity.

From the complex data the transverse location of the symmetry axis in the positive case is unique and is recovered by the logarithmic derivative described below. The intensity hypothesis itself is invariant under translating the obstacle. The assertion identifies a necessary geometry for an entire original data class and does not assert that each axial meridian is uniquely determined.

## Proof

In coordinates \(e=e_3\), the complex direction quadric has coordinates
\[
 u=\omega_1+i\omega_2,\quad v=\omega_1-i\omega_2,\quad w=\omega_3,\qquad
                            uv=1-w^2=:b(w).
\]
On \(u\ne0\) use the holomorphic chart \((u,w)\in\mathbb C^*\times\mathbb C\), \(v=b(w)/u\). The trace of the smooth physical conormal on the compact wall gives the usual far-field Fourier integral against \(e^{-ik\omega\cdot x}\). It extends \(F\) holomorphically to the quadric and gives constants \(C_0,C_1\) with
\[
 |F(u,w)|,\ |F^\#(u,w)|\le C_0\exp(C_1(|u|+|b(w)/u|+|w|)),
 \qquad F^\#(\omega)=\overline{F(\bar\omega)}.
\]
Here conjugation is in the original Cartesian coordinates and interchanges \(u\) and \(v\) upon conjugating their values. \(F\not\equiv0\) by Rellich and the unit modulus of the incident plane on the wall.

Set \(H=FF^\#\). In the chart let \(P_n(w)\) be its Laurent coefficients in \(u\), holomorphic on the whole \(w\)-plane by contour integration. On a real latitude \(-1<w<1\) one has \(u=\sqrt{1-w^2}\,e^{i\phi}\), and the azimuthal Fourier coefficients of \(I\) are \((\sqrt{1-w^2})^nP_n(w)\). For uncountably many polynomial latitudes, some common integer bound holds on an uncountable subset, since there are only countably many integer bounds. This subset has an accumulation point inside \((-1,1)\). In both hypotheses all coefficients outside one fixed interval are identically zero by the identity theorem. Hence
\[
                     H(u,w)=\sum_{n=L}^{M}P_n(w)u^n
\]
where \(P_L,P_M\) are not identically zero. On the connected base
\(W=\mathbb C\setminus\{w:b(w)P_L(w)P_M(w)=0\}\)
each fiber is a nonzero Laurent polynomial with fixed extreme orders. The removed set is discrete.

Fix \(w\in W\). The roots in \(\mathbb C^*\) of \(F(u,w)\), counted with multiplicity, form a submultiset of the finitely many roots of \(H\). Divide \(F\) by the monic polynomial \(Q_w\) with precisely this multiset. The resulting nowhere-zero holomorphic function on \(\mathbb C^*\) is \(u^m e^{g_w(u)}\) times a constant for an integer \(m\) and a single-valued holomorphic \(g_w\), by removing its winding around the origin and integrating its logarithmic derivative. The bounds above and \(F=H/F^\#\) give on all sufficiently large and sufficiently small circles
\[
 |\Re g_w(u)|\le C_1(|u|+|b(w)|/|u|)+O_w(1+|\log|u||).
\]
For each fixed \(w\) the lower bound follows by the nonzero leading and trailing terms of the Laurent polynomial \(H\) and the upper bound on \(F^\#\). Polynomial and integer-power factors affect only the logarithmic term. Taking angular Fourier coefficients of \(\Re g_w\) on \(|u|=r\) shows that \(g_w\)'s nonconstant Laurent terms have orders \(1,-1\) only: the \(n\)th coefficient is \((g_n r^n+\bar g_{-n}r^{-n})/2\), and one takes \(r\to\infty\) and \(r\downarrow0\) for \(n\ge2\). Thus
\[
 F(u,w)=c_w u^{m_w}Q_w(u)
                  \exp\{A(w)u +D(w)b(w)/u\}.
\]
The uniform *slopes* of the original exponential bounds, or the maximum over the angle on large and small circles in this formula, give \(|A(w)|,|D(w)|\le C_1\) independently of \(w\). Constants in the polynomial or powers do not affect these slopes.

Both coefficients are single-valued holomorphic on \(W\), without choosing roots holomorphically. Near any given good \(w\), all roots of \(H\) stay in a fixed compact annulus, as its extreme Laurent coefficients stay nonzero. On a sufficiently large circle the coefficient of \(u^1\) in \(uF_u/F\) expanded at infinity is \(A(w)\). It is a fixed-contour integral of a holomorphic integrand in \(w\). On a sufficiently small circle the coefficient of \(u^{-1}\) in \(uF_u/F\) at zero is \(-D(w)b(w)\), again given by such an integral. These definitions agree on overlaps by the fiber formula. The bounds remove every isolated base singularity, and Liouville gives two constants \(A,D\) globally.

After removing \(e^{Au+Dv}\), each remaining good fiber is a nonzero Laurent polynomial. Its least and greatest powers are locally constant on \(W\): they are the winding numbers on a common sufficiently small and sufficiently large circle respectively, since the remaining factor has neither zeros nor poles in the respective punctured end annuli. \(W\) is connected, so both powers are globally constant on it. The Laurent coefficients at all other indices vanish identically on the full base by holomorphic continuation. There is thus one fixed finite azimuthal range for \(\widetilde F=e^{-Au-Dv}F\).

Choose a real good latitude. As a function of \(u\), \(H\) is the product of a nonzero Laurent polynomial (the corrected amplitude and its conjugate-reflected partner on this complex latitude) and
\[
          \exp\{(A+\bar D)u+(D+\bar A)b(w)/u\}.
\]
Because \(H\) itself is a nonzero Laurent polynomial, the exponential cannot have an essential singularity at either end. It follows \(D=-\bar A\). The removed factor on the real sphere is the pure translation phase \(\exp(2i[\Im A\,\omega_1+\Re A\,\omega_2])\). With
\(o_\perp=-(2/k)(\Im A,\Re A,0)\),
the centered complex amplitude \(e^{ik\omega\cdot o_\perp}F\) therefore has uniformly finite angular content. The coefficient from the large-circle logarithmic derivative determines this transverse center from the complex \(F\). A different transverse translation produces a nonconstant exponential of \(a u+\tilde a/u\) on a real nonzero latitude and cannot take one nonzero Laurent polynomial to another. Thus the transverse center is unique.

The finite-azimuthal-content theorem for the centered **complex** physical far field, proved below, now forces the incidence parallel to the axis and the whole material invariant under the rotations about \(o_\perp+\mathbb R e\); the centered complex field then has just index zero. This gives the asserted intensity independence. Conversely rotation covariance of the Dirichlet problem at axial incidence gives only index zero about the true axis, and translating the body multiplies the scattered far field by a phase of unit modulus. If the intensity were any finite spherical harmonic polynomial it would have bounded azimuthal degree about every axis; applying the result at an axis orthogonal to \(d\) gives a contradiction.

### Centered physical finite-mode theorem

The following is the full proof of the centered physical input, taken from the project's independently reviewed finite-mode manuscript. Here \(J\) is the finite index set of the centered complex **scattered** field, and the convention on the actual incident plane is the one in the statement above. [Original centered finite-mode manuscript](arbitrary-axis-azimuthal.md)

Translate the origin to \(o\) and orient the third coordinate along \(e\). Write \(x=(\rho\cos\phi,\rho\sin\phi,z)\) and \(L=-x_2\partial_1+x_1\partial_2\). The incident wave acquires the constant factor \(c=e^{ikd\cdot o}\), of modulus one. Write \(s\) for the outgoing scattered field, \(G\) for the connected physical exterior, and choose a finite nonempty set \(J\subset\mathbb Z\) covering the centered far-field modes. One can always add index zero. The compact-surface Green representation of \(s\) outside a sphere centered at the new origin differentiates in observation angles to every finite order. Equivalently rotations preserve radiation and take the far field to the rotated far field. Thus \(P(L)s\), \(P(w)=\prod_{m\in J}(w-im)\), is outgoing with zero far field. Since \([\Delta,L]=0\), Rellich and analytic unique continuation give \(P(L)s=0\) throughout \(G\).

For each \(m\in J\) apply the Lagrange interpolation polynomial \(P_m(L)=\prod_{n\in J,\ n\ne m}(L-in)/(im-in)\) to \(s\). Then \(\sum P_m(L)s=s\) and \((L-im)P_m(L)s=0\). On \(G\) off the axis the real-analytic scalar \(a_m=e^{-im\phi}P_m(L)s\) is locally a function of \((\rho,z)\). This does not require the entire orbit at the same \(\rho,z\) to be fluid. Its germs and the germs \(a_m^*=\overline{a_m}\) on the real slice have convergent holomorphic extensions in the two base coordinates. They continue as matched germs along every path in \(G\) off the axis. This open set is path connected: a polygonal path in the open connected exterior can have its interior vertices perturbed within clearance to avoid a real line in three-space. Put
\[
 S(y,\eta)=\sum a_m(y)\eta^m,\quad S^*(y,\eta)=\sum a_m^*(y)\eta^{-m},\quad
 H(y,\eta)=S(y,\eta)S^*(y,\eta)-1,\qquad y=(\rho,z).
\]
Here \(\eta=e^{i\phi}\) physically. With \(\gamma=d_1-id_2\) set
\[
 W(y,\eta)=c\exp\!\left(ik[d_3z+\rho(\gamma\eta+\bar\gamma/\eta)/2]\right)+S(y,\eta).
\]
This is holomorphic in \(y\) locally and on all \(\mathbb C^*\) in \(\eta\).

Suppose that the rotation vector is transverse to the wall at one point. This point is off the axis and the wall is a smooth angular graph over an open real rectangle of base coordinates. Shrink the rectangle so that one fixed nearby angle gives a fluid section and the short angular interval from that section up to the wall is fluid. The coefficient germs on the section supply the trigonometric polynomial for every such interval, right up to its endpoint by continuity of the physical \(s\). For every real base point of this rectangle there is consequently a unit-circle root of both \(H\) and \(W\). The identity \(H=0\) there uses \(|p|=1\).

The possibility that \(H\) is independent of \(\eta\) as a polynomial on the initial base rectangle gives a contradiction. All its nonconstant coefficients then continue identically zero; its constant coefficient vanishes on this rectangle as well. At large real \(\rho\) and bounded \(z\), all the \(a_m\) are \(O(\rho^{-1})\) by Fourier projection of the far exterior field, so this constant coefficient tends to \(-1\). In the other case the two extreme powers of \(H\) are \(\pm D\) for an integer \(D\ge1\), because conjugation on the real slice reverses the indices. Their coefficients need only be nonzero as germs; they may vanish at particular base points. These identities of germs persist along any physical fluid path. On the complexified base with these two zero divisors removed, \(\eta^D H\) has precisely \(2D\) nonzero finite roots with multiplicities. The product of \(W(y,\eta_j)\) over all of them is single valued and holomorphic. For instance, locally all roots stay in a compact annulus; approximate \(W\) there by its Laurent sums, locally uniformly in both variables. Each corresponding product is a symmetric Laurent polynomial of the roots with holomorphic coefficients in \(y\); the leading and trailing coefficients of \(\eta^D H\) are nonzero. Their locally uniform limits prove the assertion, including at multiple roots.

The product vanishes on a nonempty real-open subset of the initial rectangle and hence on the complex bidisk away from its two extreme zero divisors. An open connected bidisk minus a proper complex analytic hypersurface is path connected (generic polygonal complex lines allow detours around isolated zeros). Along a real path in \(G\) off the axis, use finitely many overlapping cylindrical boxes and smaller complex bidisks. Consecutive coefficient germs agree on an open real base overlap corresponding to the actual spatial overlap and hence on a complex-open overlap. The nonzero extreme coefficients cannot become identically zero on a later bidisk by continuation; the complement of their zeros meets every open overlap. The holomorphic zero product therefore continues all the way to the far exterior. This argument never posits a global single-valued base function across the material.

For all sufficiently large positive \(\rho\), all azimuths are fluid for \(|z|<1\). There,
\[
  a_m(\rho,z)=t e^{ik/t}A_m(t,z),\qquad
  a_m^*(\rho,z)=t e^{-ik/t}B_m(t,z),\qquad t=1/\rho ,
\]
with \(A_m,B_m\) holomorphic near \(\{0\}\times(-1,1)\). Indeed choose fixed distinct equally spaced angles sufficiently numerous to extract every coefficient by finite Fourier projection without aliasing. On each ray the compact-surface Helmholtz Green representation has
\[
 |(\rho v,z)-y'|=\rho\sqrt{1-2t v\cdot y'_\perp+t^2(|y'_\perp|^2+(z-y'_3)^2)}.
\]
The square root equals \(1+O(t)\) on a fixed complex neighborhood uniformly in compact \(y'\); after extraction of \(t e^{ik/t}\), the kernel and its source normal derivative are holomorphic there. Conjugate Taylor coefficients give \(B_m\). In particular \(H=t^2 A(t,z,\eta)B(t,z,\eta)-1\), with \(A=\sum A_m\eta^m,\ B=\sum B_m\eta^{-m}\).

Choose a fixed real \(z=z_*\in(-1,1)\) so the two extreme coefficients of \(H\) are not identically zero in \(t\); real conjugation relates the extremes. Such a choice exists since otherwise a nonzero analytic coefficient on this exterior open set would vanish identically. For small enough \(0<|t|<\delta\) neither extreme vanishes. The exterior product identity holds there by the one-variable identity theorem from the small positive real ray. After a finite cover \(t=u^N\), every distinct root \(\eta_j\) is meromorphic at \(u=0\). To see this directly, pass to the squarefree part over the field of meromorphic germs in \(t\); its nonzero discriminant has no punctured zeros after shrinking the disk. Monodromy permutes finitely many simple roots; a finite cover kills this permutation. Bounds on the roots of a monic polynomial with meromorphic coefficients give at most power growth, so multiplying by a power of \(u\) removes any singularity. Every such branch must tend to zero or infinity: a finite nonzero limit makes \(t^2 AB\to0\), in conflict with \(H=0\). On at least one branch \(W\) vanishes identically, since the product is identically zero and finite. Thus
\[
 -u^N A(u^N,z_*,\eta_j(u))
 =c\exp\!\left(ikd_3z_*+ik u^{-N}
 \left[(\gamma\eta_j(u)+\bar\gamma/\eta_j(u))/2-1\right]\right).
\]
The left side is meromorphic. For \(\gamma\ne0\) the exponent has a pole of order \(N+|\operatorname{ord}_0\eta_j|>N\), since exactly one of \(\eta_j,1/\eta_j\) has a pole. For \(\gamma=0\) the pole has order \(N\). In both cases its exponential has an essential singularity. This contradiction excludes every transverse wall point.

The smooth rotation vector is now tangent to the entire compact wall, so its flow preserves the wall. Its ambient rotations preserve the unbounded exterior, hence also the one-sided material. A full positive-radius circle lies on the wall, and near it complete fluid circles converge to it by rotation of any sequence of nearby fluid points. Values of \(s\) along each of these circles are Laurent polynomials supported in \(J\); their uniform limit on the wall is supported in the same finite set. By the complete Dirichlet trace that limit equals minus the incident plane on the circle. For \(\gamma\ne0\), its complex-angular extension has an essential singularity at infinity, inconsistent with any Laurent polynomial by the one-variable identity theorem. Thus \(\gamma=0\), as required. The axial incident plane and the rotated material then give the identical forward Dirichlet problem, so exterior uniqueness makes \(s\) invariant. The converse follows from the same forward uniqueness.

For the last assertion the compact line sources are taken with the ordinary outgoing free-space kernel and no other sources. Convolution commutes with centered rotations. A trigonometric density on a coaxial circle produces no azimuthal index outside its finite support. If their sum has the far field of an obstacle, the proved theorem gives axial incidence and zero far field for each nonzero index. The outgoing projected potential then vanishes outside a large sphere by Rellich. The complement of finitely many circles is connected, so it vanishes off them by unique continuation. The potential is locally integrable, and the circles have volume zero; as a distribution the potential is identically zero. Applying \(\Delta+k^2\) recovers the projected line measures, so disjoint support forces every nonzero Fourier coefficient on each circle to vanish. This does not decide whether any collection of uniform rings can supply both closed walls at axial incidence.
