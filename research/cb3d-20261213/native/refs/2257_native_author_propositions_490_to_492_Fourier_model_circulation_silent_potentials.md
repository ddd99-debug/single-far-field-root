# Proposition 490. A full two-wall test of the Fourier plane and signed translation conditions with no exceptional plane

## statement

The nested pair for a different incidence in Proposition 421 satisfies (486.1), (487.1)–(487.2) and (488.1). In fact (489.1) holds uniformly on **all** axes for filters of arbitrary length. The same pair exhibits exact cancellation of the complex ordered chord work defined below, with positive real contributions from a full family of short chords.

## proof

Use \(k=1\), \(f+i g\) of Proposition 421 and the corresponding smooth two-degree regular incidence. The only omitted row consists of \(f,g\) on \(a<r<b\), zero elsewhere. In a sufficiently shallow cap at any fixed minimum separation, two tangential translates have disjoint cross sections because the outer sphere is strictly convex. The two scalar functions are independent on every such open cap, since the angular polynomial varies on open sets. The local squared norm has a positive minimum over unit coefficient vectors and directions by continuity and compactness. This gives the coplanar statement. For slabs the layer argument of Proposition 486 applies with a layer width sufficiently small that two translates of that layer cannot both meet the cap test of a central site. Indeed in such a test every contributing argument has depth at most twice the small layer width, and two such arguments have mutual distance tending uniformly to zero with that width. The signed work conclusions of Proposition 487 now follow from the identical energy proof.

Denote the row by \(Z\). Its source \((\Delta+1)Z\) has densities \((1,w'(a)L)/a\) and \(-(1,w'(b)L)/b\) on the two spheres. For \(\rho=|\xi|\) tending to infinity and \(\omega=\xi/\rho\),
\[
 (1-\rho^2)\widehat Z(\xi)
  ={4\pi\over\rho}\left[\sin(a\rho)(1,w'(a)L(e\cdot\omega))
                 -\sin(b\rho)(1,w'(b)L(e\cdot\omega))\right]+O(\rho^{-2}).
\]
In fact on either sphere integrate first around latitudes about \(\omega\). The averaged angular polynomial is a polynomial of bounded coefficients in the height on the unit sphere, with equal endpoint values \(L(e\cdot\omega)\) by evenness. Two integrations by parts give the expansion uniformly.

On \(\xi\cdot n=\lambda\) and \(\rho\to\infty\) choose azimuth so the limiting \(L\) is nonzero. This is possible even when \(e\parallel n\) since \(L(0)\ne0\). An identically vanishing polarization there would force a combination of two sines of different frequencies to tend to zero. Mean squares force both coefficients zero. Since \(w'(a)>0>w'(b)\), the two rows are independent. Thus no plane is exceptional.

For uniformity as \(|\lambda|\to\infty\) it suffices by reversal to take positive \(\lambda\). The upper bound follows by integrating \(O(\rho^{-6})\) against planar area \(\rho\,d\rho\,d\phi\). For the lower bound integrate just on \(\rho/\lambda=u\in[1,2]\). After multiplication by \(\lambda^4\) the leading squared integral for unit \(v\) differs by \(o(1)\) from
\[
 8\pi^2\int_1^2\!\!\int_0^{2\pi}
 u^{-5}\left(|(1,w'(a)L(e\cdot\omega))v|^2+
             |(1,w'(b)L(e\cdot\omega))v|^2\right)\,d\phi\,du ,
\]
where \(\omega\) has axial cosine \(1/u\) about \(n\) and azimuth \(\phi\). Indeed the two sine squares average to \(1/2\) and the cross term to zero by ordinary oscillatory integration. The convergence is uniform by compactness of the orthogonal frames and unit vectors and continuity of the amplitudes on the compact parameter set. The integral has strictly positive minimum since \(L\) is nonzero on an open portion of every such band. This proves (488.1) and the full no-exception version of (489.1).

For the chord identity more generally put \(\sigma=S_j v\) as in Proposition 487, with \(u=Z_j v\). Then
\[
   \iint {e^{ik|x-y|}\over4\pi |x-y|}\overline{\sigma(dy)}\,\sigma(dx)=0 .
\]
Indeed the layer is \(-u\) by exterior uniqueness for a compact volume solution and \(u\) vanishes on its source. The integral is absolutely convergent by the quadratic small-ball area bound and bounded density. On oriented lines \(x=b+tn\) use the actual combined density \(q_\sigma\) of \(\sigma\) on the wall union. Write
\[
 C(t)=\sum_{t_i<t} e^{ikt_i} q_\sigma(b+t_i n)/|\nu_i\cdot n|,
 \qquad P=C(+\infty).
\]
On transverse lines take all hits, including the hidden ones. The off-diagonal pairs with both endpoints transverse contribute precisely
\[
 {1\over4\pi}\int_{S^2}\int_{n^\perp}
          \int_\mathbb R\overline{C(t)}(P-C(t))\,dt\,db\,dn .
\]
In fact the length of each intervening interval gives the distance weight, since the two-point Jacobian in \(x,y\) is \((t_i-t_j)^2\) times line measure and the two length differentials, followed by the two transverse wall factors. This change of variables off the diagonal can also be made in individual graph neighborhoods of transverse hits and summed by a partition. The remaining pairs give the original double integral restricted to each positive-area planar part paired with itself and summed over such planes. As in 71-YF2a, for an endpoint \(y\) a tangent pair needs the second endpoint in the affine tangent plane at \(y\), and only countably many planes carry positive area. On each such subset the tangent agrees with its plane almost everywhere by density. This accounts for all omitted pairs with either tangency. One need not separate the two terms of the prefix product into individually integrated squares.

In the spherical example there is no planar part. With \(v=(1,0)^t\) every line cutting only the outer sphere in a sufficiently short nondegenerate chord has strictly positive real work by the two equal-sign weights and \(\cos(k|x-y|)>0\). Their contribution is canceled by other regular lines. This tests the exact signed identity, without claiming the smooth incident measure is the prescribed atom.

# Proposition 491. A positive circulation on every regular nonzero value of a bounded physical component

## statement

Let \(W\) be a bounded connected component of \(\{U\ne0\}\) in a true own fluid and use the physical field \(U\) there without plane demodulation. Such a component is required in every protrusion of a distinct match by Proposition 306. Extend by zero, and set
\[
 J=\Im(\bar U\nabla U),\quad
 A=\operatorname{curl}\left({1\over 4\pi |\,\cdot\,|}*J\right),\quad
 H={1\over 2\pi}\int_W {|J|^2\over|U|^2}>0 .
\]
The field \(A\) here is an auxiliary vector potential in ordinary three-dimensional space. At any regular nonzero complex value \(z\), orient its compact fiber by \(\nabla\Re U\times\nabla\Im U\) and sum integrals over all its circles. Write
\[
       I(z)=\oint_{\{U=z\}} A\cdot dx,\quad
       u_\alpha+i v_\alpha=e^{-i\alpha}U,\quad
       \mu_\alpha=(\Delta+k^2)|v_\alpha| .
\]
The integral is zero on empty fibers. Then for **every** such \(z=r e^{i\alpha}\),
\[
 I(z)=\tfrac12\int_{\{u_\alpha>r\}}u_\alpha\,d\mu_\alpha,\qquad
 \tfrac12\int_{\{u_\alpha>0\}}u_\alpha\,d\mu_\alpha=H .                \tag{491.1}
\]
Consequently the circulation is strictly positive on every nonempty regular fiber and nonincreasing radially with
\[
       0\le H-I(r e^{i\alpha})
           \le {r\over2}\,\mu_\alpha(W)
           \le {r k^2\over2}\int_W |v_\alpha| .                     \tag{491.2}
\]
The image \(U(\bar W)\) is star-shaped about zero. In every direction it contains the closed segment from zero to length \(2H/\mu_\alpha(W)\), with \(\mu_\alpha(W)>0\). Values other than zero occur in \(W\). For any bounded spanning surface of a regular fiber the flux of \(J\) through it is \(I(z)\). In particular the total length of the link has a positive uniform lower bound at all sufficiently small nonzero regular values.

## proof

The zero extensions are compact and Lipschitz by the segment argument in Proposition 364. The current \(J\) is divergence free globally by the weak equation tested with a smooth multiplier times the Dirichlet field. It is Lipschitz, vanishes on the frontier and satisfies
\[
   \operatorname{curl} J=2\nabla\Re U\times\nabla\Im U
\]
distributionally by smooth approximation. The Newton kernel and the divergence identity give \(\operatorname{curl} A=J,\ \operatorname{div}A=0\). In particular \(A\) is bounded and \(C^1\) by local potential regularity for Lipschitz data (or subtract the central value from the datum at the second kernel derivative and integrate the resulting locally integrable difference). Stokes gives the flux assertion for piecewise smooth oriented spanning surfaces. Positivity of \(H\) follows since a constant phase on \(W\) would force a real quadrature to vanish on the whole own exterior, contradicting the pure plane at infinity.

The distribution \(\mu_\alpha\) is a positive compact measure by subharmonicity of the lift \(e^{kt}|v_\alpha|\), which is subharmonic wherever nonzero and automatically satisfies the local submean inequality at zeros. Testing with one near the compact support gives total mass \(k^2\int_W |v_\alpha|\). In \(W\) it is supported on \(v_\alpha=0\) and on regular disks it is \(2|\nabla v_\alpha|\) times area. Only its restriction to \(u_\alpha>0\) is used. Its total masses are bounded uniformly and it varies weakly continuously with \(\alpha\) by the distribution formula.

Write \(\psi=\arg U\) locally in \(W\). The pushforward of \(|J|^2/|U|^2\) by \(\psi\bmod 2\pi\) is \(H\,d\alpha\). Indeed \(J=|U|^2\nabla\psi\). Test its divergence by a smooth periodic function of \(\psi\) times a cutoff vanishing at \(|U|\le\epsilon\) and equal to one at \(2\epsilon\) and above. The cutoff derivative costs \(O(\int_{0<|U|<2\epsilon}|\nabla U|^2)=o(1)\). This recovers the physical phase distribution used also in 56-CP1. At almost every \(\alpha\) the phase level is regular by Sard's theorem, and coarea gives
\[
    H=\int_{v_\alpha=0,\ u_\alpha>0}u_\alpha |\nabla v_\alpha|\,dS .
\]
This is the second formula in (491.1) at those angles. Continuity of \(\tfrac12\int (u_\alpha)_+ d\mu_\alpha\) gives it at every angle.

First take a regular phase angle and regular target \(r e^{i\alpha}\). The part of \(v_\alpha=0\) with \(u_\alpha\ge r\) is a compact smooth surface in \(W\), with boundary precisely that fiber. Its normal pointing along \(\nabla v_\alpha\) induces the stipulated orientation, and \(J\cdot\nu=u_\alpha|\nabla v_\alpha|\). Stokes proves the first formula in (491.1). Near any regular nonzero target the fiber integral is continuous by compactness away from the frontier and the submersion charts, including at empty fibers. The right side is continuous there too. For precision the cutoff at \(r>0\) can only meet the support of the measure on the fiber itself, a smooth curve in the regular surface of \(v_\alpha=0\) and hence \(\mu_\alpha\)-null. Weak continuity of the measures, uniform continuity of the value functions and approximation of the cutoff give the claim. This proves the identity at every regular nonzero target. At a nonempty regular fiber \(u_\alpha\) increases on one side within the smooth \(v_\alpha\) level, so the integral is strictly positive. Subtract to get (491.2), which gives the length bound using \(\|A\|_\infty\).

For clarity, the right side defining the radial tail is meaningful even at a critical target. If it is positive, the target must be attained. Otherwise the empty fiber is regular and (491.1) applies. For any \(u_\alpha(x)=R>0,\ v_\alpha(x)=0\) in \(W\), every \(0<r<R\) gives a positive tail. Indeed every neighborhood of \(x\) has positive \(\mu_\alpha\)-mass. Otherwise \(|v_\alpha|\) would itself solve Helmholtz there and, being nonnegative and zero at \(x\), would vanish by the harmonic lift, impossible for a genuine quadrature. Finally the positive full tail at zero gives \(\mu_\alpha(W)>0\), and subtracting the mass up to radius \(r\) retains a positive tail for \(r<2H/\mu_\alpha(W)\). Compactness supplies the endpoint. None of these conclusions needs regularity of the nodal frontier.

For contrast with the flux in Proposition 364 and references 1966 and 1969, the value here is the raw \(U\) and the auxiliary potential comes from a compact current. This choice removes the extra plane drift even for phases with singular real level sets.

# Proposition 492. Where a completely silent vector potential must do work inside the true physical zero set

## statement

Use Proposition 491. Let \(O=\operatorname{int}\bar W\), and set \(b=\Im(\nabla U/U)\) on \(W\), extended by zero to its complement. There is a constant \(C\) for the fixed physical field and housing such that
\[
             \int_{B_r(x)}|b|\le Cr^2\qquad(x\in\mathbb R^3,\ r>0).
                                                                    \tag{492.1}
\]
For every \(C^1\) vector field \(P\) on a neighborhood of \(\bar W\) with \(\operatorname{curl} P=J\) there,
\[
                    \langle\operatorname{curl} b,P\rangle=2\pi H .
                                                                    \tag{492.2}
\]
Use a cutoff equal to one on the support for this pairing. If \(P\) vanishes on \(\partial O\), some open ball in \(O\) with \(P\ne0\) contains a regular analytic arc of zeros of \(U\) on which \(\operatorname{curl} b\) is a nonzero constant multiple of the oriented line element. In the ball there is no other support of this curl. This assertion concerns the regularity of the **arc**, with no simple-zero assumption on \(U\).

Thus if the Biot–Savart potential \(A\) vanishes throughout the open complement of \(\bar W\), there must be this internal contribution. In particular when \(W=\operatorname{int}\bar W\) the potential cannot vanish on that whole open complement. If in addition the open complement is connected, the potential is detectable arbitrarily far away. The same interior conclusion holds if one can subtract from \(A\) a \(C^1\) gradient on a neighborhood of \(\bar W\) so that the remainder vanishes on \(\partial O\).

## proof

Each real quadrature of the original total is nontrivial by the plane end and has finite order at every point of the own fluid by analyticity. At its own wall use local reference 17, Lemma 1, also carried by the exposed contact proof. Its statement is that a real nontrivial Helmholtz solution smooth up to one side of a smooth graph, zero on the graph, has some nonzero finite-order derivative at every graph point. Its boundary frequency proof lifts by the real exponential and uses inward centers at distance \(A r^2\) so that the boundary term has the required sign. Here all real quadratures are nontrivial on every open own-fluid chart by continuation, and have precisely that one-sided regularity and trace.

For each point of the compact closed own fluid in a housing and each projective quadrature angle, a finite pure directional derivative of that real quadrature, possibly the value, is nonzero there. By continuity and smooth one-sided extension this remains true on a product of a spatial ball, an open set of directions and an angle interval. The directions may depend on the angle.

At a fixed spatial point choose for each angle separately a product neighborhood as above and a measurable spherical direction patch of positive area compactly inside its direction neighborhood. Finitely many angle intervals cover the angle circle. Use a common smaller spatial ball and assign each angle to its first covering interval. For a single patch \(D\) and corresponding interval piece \(I\), integrate only along line directions \(n\in D\). The real quadrature \(v_\alpha=\Im(e^{-i\alpha}U)\) has at most \(m\) zeros on a line segment in that ball for \(\alpha\in I\), where \(m\) is the chosen derivative order, by Rolle applied to the smooth extension, including across the wall. On open intervals of \(W\) on a line,
\[
             \partial_n\arg U=n\cdot b .
\]
The one-dimensional change of variables for the argument modulo \(\pi\) gives an integral of \(|n\cdot b|\) restricted to \(\arg U\bmod\pi\in I\) at most \(m|I|\), even over all components of the segment in \(W\), since the number of preimages is bounded by the same zero count. This change of variables follows also by partitioning where the derivative is nonzero into monotone intervals. On a ball of radius \(r\) contained in the spatial neighborhood, integrate over line bases of area at most \(\pi r^2\), then over \(n\in D\). Since \(\int_D|n\cdot b|\,dn\ge c_D|b|\) by compactness of the unit sphere, this proves (492.1) after summing the angle pieces. A finite spatial cover gives the claim at small scales, and global integrability handles larger scales.

The compact distribution \(T=\operatorname{curl}b\) acts continuously on \(C^1\) tests. Integration by parts gives (492.2) directly since \(b\cdot J=|J|^2/|U|^2\) in \(W\). The support of \(T\) is contained in \(\partial W\). It meets \(\{P\ne0\}\), since if \(P=0\) throughout the support we may multiply the test by a cutoff equal to one within distance \(\epsilon\) of this support and zero beyond \(3\epsilon\), with gradient \(O(1/\epsilon)\). Then \(|P|\le C\epsilon\) there and the pairing tends to zero by (492.1) and absolute continuity of the integral. Indeed the support has volume zero since it lies in the own wall and the interior zero set of a nontrivial analytic solution. Under the vanishing hypothesis, there is thus a point of the support in \(O\) with \(P\ne0\).

The open set \(O\) lies inside the true own fluid by one-sidedness of the material. The original analytic \(U\) on \(O\) is nonzero exactly on \(W\) there, because \(W\) is dense in \(O\). The support of \(T\) inside \(O\) is contained in countably many smooth analytic curve charts. In detail take a nontrivial real quadrature \(u\). At each of its critical zeros of order \(m\ge2\), the leading homogeneous harmonic polynomial has two linearly independent gradients of derivatives of order \(m-1\). Otherwise it depends on just one linear coordinate and cannot be harmonic. Two such derivatives of the function cut out a smooth analytic curve locally containing all zeros of that order in the chart. Use countably many charts at each order. On each regular zero chart of \(u\), the other quadrature either vanishes identically on the connected sheet or its zero set there is contained in countably many analytic curves, by the corresponding first nonvanishing tangential derivative argument in two dimensions. In the identically vanishing case \(U=u(c+i h)\) up to constant rotation with \(c=1\), \(h\) real analytic, by analytic division in the coordinate \(u\). Then \(b\) is a smooth local gradient almost everywhere and \(T=0\) there. This proves the covering.

Restrict the support to the open set in \(O\) where \(P\ne0\). This is a nonempty locally compact space, covered by countably many closed portions of the curve charts (use compact subarcs). By the Baire theorem some nonempty relatively open part lies on a single smooth arc. Localize in a small ball where the whole support lies on this arc. For tests vanishing thereon the same shrinking-cutoff estimate as before gives zero. Thus the action depends only on the trace of the test on the arc. Since \(\operatorname{div} T=0\), testing on gradients of functions with arbitrary normal derivative along the arc and zero trace kills the two normal components. Testing on gradients with arbitrary compactly supported scalar trace shows the remaining tangential distribution has zero derivative in arclength. It is a constant multiple of oriented arclength, nonzero since the support was met. On shortening the ball the whole interior arc must belong to the zero set. Finally \(A\) is harmonic off \(\bar W\), so the claim when that exterior is connected follows by continuation.
