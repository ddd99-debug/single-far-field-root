# Small real source balls and algebraic meridians with a radial zero on the complex curve

## Statement

Fix a point \(c\) and real unit axis \(e\). Assume an open physical wall patch of an original sound-soft CB obstacle \(A\) is a patch of revolution about \(c+\mathbb R e\). On a meridian use \(r=|x-c|\), \(\mu=e\cdot(x-c)/r\). Suppose the actual meridian arc lies on an irreducible complex algebraic curve with nonconstant \(r\). On its compact normalization suppose there is at least one place at \(r=0\) where \(\mu\) either has a pole or takes a finite value outside the entire real interval \([-1,1]\). There exists \(\epsilon>0\) depending only on geometry such that no free-space outgoing compact distribution supported in \(B(c,\epsilon)\) has the full complex far field of \(A\), for **every** preassigned \(k>0,\ d\in S^2\). The incident field is precisely the coefficient-one plane. Its direction may make any angle with the axis. The whole material and complete smooth wall and its own fluid obey the original connectivity assumptions. The rest of the true wall need not have any symmetry.

In particular for every patch \(r^m=a+b\cdot\omega,\ \omega=(x-c)/r,\ a>|b|>0,\ m=2,3,\ldots\), the diameter of the measured convex scattering support has a positive lower bound, independent of \(k,d\). This includes the degree-six ovoid for \(m=2\). More generally suppose an irreducible real Cartesian algebraic surface of revolution carrying the patch has defining polynomial \(P\). If the necessary leading and subleading centered forms admit a center, it is unique, is on the axis, and can be tested by the meridian criterion there. If \(P(c)\ne0\) at that center, the test rules it out for every nonspherical meridian. If no center survives, the same uniform positive lower diameter follows for this \(A\). A sphere centered at the trial point has constant meridian radius and was handled separately in point-core-algebraic-wall-degree-five.md.

The local meridian reduction for an exactly punctured exterior and an axial incident plane is due to the native Rethlas author branch 38-essential, exact in-session record round05-branch38-meridian-raw.txt. The proof below works on an annulus for a fixed source ball and uses the actual azimuthal mean of any fixed original plane, including perpendicular incidence.

## Proof

Translate \(c=0\), normalize away the constant phase, and put \(s=d\cdot e\), \(\tau=(1-s^2)^{1/2}\). The meridian may be restricted to an open regular arc with \(0<r\), \(|\mu|<1\). A fluid-side connector in \(G_A\setminus\{0\}\) joins a small chart to the far exterior. For a compact source in a sufficiently small trial ball, Rellich and continuation along this path give zero total trace on that patch. For each meridian point in a smaller arc, the candidate source potential is real analytic on the whole azimuthal circle because its radius from \(0\) exceeds the source-ball radius; the zero trace extends around the circle. Averaging both terms gives the identity on the meridian arc
\[
 H(r,\mu)+\sum_{l=0}^{\infty} b_l h^{(1)}_l(kr)P_l(\mu)=0,\quad
 H=e^{ikrs\mu}J_0\!\left(k\tau r\sqrt{1-\mu^2}\right).                 \tag{1}
\]
This is the \(m_{\rm azimuth}=0\) projection, not a replacement of the prescribed field by a different physical experiment. The even entire series of \(J_0\) makes \(H\) single valued in \((r,\mu)\). Separation of the outgoing exterior field on concentric real spheres gives the displayed radial factors without any hypothesis on the other azimuthal modes of the source.

Let \(a_l=4^{-l}\binom{2l}{l}\), \(z_l(w)=i w^{l+1}h^{(1)}_l(w)/(2l-1)!!\), with \((-1)!!=1\), and \(c_l=-i b_l(2l-1)!!\,a_l k^{-l-1}\). The terminating Hankel formula gives
\[
 z_l(w)=e^{iw}\sum_{j=0}^l
 \frac{2^j l(l-1)\cdots(l-j+1)}
 {(2l)(2l-1)\cdots(2l-j+1)}
 \frac{(-iw)^j}{j!}.
\]
The empty product is one. Each factor ratio is at most one, tending to one for fixed \(j\) as \(l\to\infty\). Hence \(z_l(0)=1,\ |z_l(w)|\le e^{2|w|}\) and \(z_l\to1\) uniformly on compact disks (NIST DLMF §10.49, https://dlmf.nist.gov/10.49). If the candidate source is in the ball of radius \(\epsilon\), then
\[
                     \limsup_{l\to\infty}|c_l|^{1/l}\le\epsilon.       \tag{2}
\]
Indeed for each fixed \(R>\epsilon\) the smooth actual mean on the sphere gives \(|b_lh_l^{(1)}(kR)|=O_R(2l+1)\) by integration against \(P_l\), with \(|P_l|\le1\) on the real interval. Apply the formula for \(z_l(kR)\), then send \(R\downarrow\epsilon\). No bound on the prefactor or source order enters (2).

**A fixed annulus near the selected place.** Let \(m_0\ge1\) be the order of the zero of \(r\) there, \(n\ge1\) the pole order of \(\mu\) or \(n=0\) in the finite case. Choose the local meromorphic branch \(\xi=\mu+\sqrt{\mu^2-1}\) with \(|\xi|>1\). Then \(\xi\sim2\mu\) when \(n>0\). With \(h=m_0+n\), \(z=(r/\xi)^{1/h}\) is a local uniformizer (root of a holomorphic unit). The generating function of \(P_l\) factors into \((1-\xi u)^{-1/2}(1-\xi^{-1}u)^{-1/2}\), giving
\[
 P_l(\mu)=a_l\xi^l B_l(\xi^{-2}),\qquad
 B_l(v)=\sum_{j=0}^l \frac{a_{l-j}}{a_l}a_jv^j .
\]
On every \(|v|\le q_0<1\), \(B_l(v)\to (1-v)^{-1/2}\) uniformly. For fixed \(j\), \(a_{l-j}/a_l\to1\); the ratios are uniformly bounded for \(j\le l/2\) by \(a_l\asymp(1+l)^{-1/2}\), and at most \(C\sqrt{l+1}\) in the geometrically small other tail. Choose a fixed closed \(z\)-disk, and a slightly larger disk, on which \(|\xi^{-2}|\le q_0<1\). For all \(l\ge L(k)\) the functions
\[
                     E_l(z)=z_l(kr(z))B_l(\xi(z)^{-2})
\]
are bounded there by a constant depending only on the geometry; \(|E_l(0)|\) is bounded below by a positive such constant. In fact the \(B_l\) have the stated nonzero limit, and for each \(k\) the convergence \(z_l(kr)\to1\) on this fixed disk holds uniformly. Only the cutoff degree \(L(k)\) changes with \(k\).

On a fixed annulus strictly inside this disk the transported identity is
\[
               \sum_{l\ge0}c_l z^{-hl}E_l(z)=f(z),\qquad f=-rH.         \tag{3}
\]
To justify this for sources in a **ball**: choose one compact path on the smooth normalization from the real meridian germ to the annulus, avoiding the finitely many zeros and poles of \(r\) and poles of \(\mu\). On a compact neighborhood of that path \(|r|\) is bounded below and \(|\mu|\) bounded above. The generating relation or the Legendre recurrence gives \(|P_l(\mu)|\le[C(1+|\mu|)]^l\) (with a fixed harmless constant for \(l=0\)). In (1) the outgoing terms are thus normally convergent there and throughout this fixed annulus when \(\epsilon\) in (2) is chosen small enough, independently of \(k,d\). The identity theorem proves (3). No convergence of this original series at radii arbitrarily close to the selected place was presumed.

For \(q=\max(0,n-m_0)\), \(f\) is holomorphic at zero if \(q=0\) (then \(r\mu\) and \(r^2(1-\mu^2)\) are holomorphic), with \(f(0)=0\). If \(q>0\), \(|f(z)|\le C_k\exp(C_k|z|^{-q})\), using the angular integral bound for \(J_0\). Its Laurent coefficients \(\beta_j=|f_{-hj}|\) therefore satisfy
\[
 \beta_j=0\ (j\ge1,\ q=0),\qquad
 \beta_j\le C_k(C_k'/j)^{hj/q}\ (q>0)
\]
by Cauchy's inequality on circles of radius proportional to \(j^{-1/q}\). Comparing the coefficient of \(z^{-hj}\) around a circle of the annulus in (3), for \(j\ge L(k)\), gives geometric constants \(C,A>0\), independent of \(k,d\), such that
\[
                 |c_j|\le C\beta_j+C\sum_{l>j} A^{l-j}|c_l| .          \tag{4}
\]
Only terms \(l\ge j\) enter because every \(E_l\) is holomorphic. Cauchy's bounds on the fixed inner disk for the large \(l\) yield (4) after division by \(|E_j(0)|\).

Choose a fixed \(\rho>0\) with \(C\sum_{p\ge1}(A\rho)^p<1\) and shrink the trial \(\epsilon<\rho\). By (2) the sequence \(c_j\), \(j\ge L(k)\), has finite norm \(\sup |c_j|/\rho^j\). The upper triangular tail in (4) is a strict contraction in this norm. Its nonnegative Neumann powers show \( |c_j|\le C'\sum_{l\ge j}D^{l-j}\beta_l\) for fixed geometric \(C',D\): the coefficient for a gap \(p\) sums over its ordered decompositions into positive integers, at most \(2^p\), each with a geometric bound. The remainder after \(N\) iterations tends to zero by contraction. Thus if \(q=0\) only finitely many \(c_l\) survive. For \(q>0\) we get \(|c_j|\le C_k(C_k''/j)^{hj/q}\); for large \(j\) summing the superfactorial majorant against \(D^{l-j}\) preserves this bound.

**The contradiction.** For \(q=0\), a finite Laurent sum in (3) cannot equal \(f\) unless all \(c_l=0\). Its highest nonconstant nonzero coefficient \(c_l\) has a genuine pole of order \(hl\) because \(E_l(0)\ne0\) also for the finitely many small \(l\): at a pole of \(\mu\), \(B_l(0)=1\); at a finite value outside \([-1,1]\), \(P_l\) is nonzero there since its zeros are all real in \((-1,1)\). For \(l=0\) use \(f(0)=0\), \(E_0(0)=1\). The original real-arc equation now says \(H=0\). If \(\tau=0\) this is impossible. Otherwise the real transverse radius \(r\sqrt{1-\mu^2}\) must be constant, since \(J_0\) has isolated zeros and its other factor never vanishes. Such a real arc is part of a circular cylinder of fixed positive radius. The actual unaveraged field vanishes on an open straight axial line segment there. With the source ball chosen smaller than that radius, the candidate field on the entire real line is analytic, so it would vanish there to infinity, contradicting unit incident modulus and outgoing decay. In making this one geometric radius choice a cylindrical patch is recognized from its geometry, independently of \(k,d\).

For \(q>0\), the superfactorial bound continues the sum in (1) throughout \(\mathbb C^*\times\mathbb C\) normally on compact subsets. For any \(q/h<\delta<1\) its absolute value is bounded by
\[
 \frac{C_k}{|r|}\exp\!\left(2k|r|+
       C_k\left(1+\frac{1+|\mu|}{|r|}\right)^\delta\right).             \tag{5}
\]
Indeed \(a_l^{-1}=O(\sqrt{l+1})\), and \(\sum_l (K/l)^{hl/q}x^l\) has growth at most \(C\exp(C(1+x)^\delta)\), as is seen by splitting at a sufficiently large multiple of \((1+x)^{q/h}\). The identity on the normalization now continues to each pole of \(r\). Such a pole exists.

If \(\mu\) stays finite at that pole, the corresponding meridian has a nonisotropic projective end in Cartesian space. More explicitly \(z=r(\sqrt{1-\mu^2},0,\mu)\) in an orthogonal frame, after a possible finite root reparametrization, has \(z/r\) bounded and of bilinear square one. The Cartesian surface generated by the meridian is irreducible algebraic on the component carrying the patch: over the irreducible meridian curve use \(u=z_1+i z_2\ne0\), \(z_1-i z_2=r^2(1-\mu^2)/u\), \(z_3=r\mu\), and take the Zariski closure of this irreducible parametrized image. Its dimension is two because the meridian is nonconstant in its real geometric coordinates and azimuth varies on the real patch. The product parametrization contains the displayed generic diagonal-azimuth curve in its closure. Hence the previously verified nonisotropic-end theorem (nonisotropic-algebraic-ends-source-obstruction.md, native 20261129T064535Z_e24c1c13c36e) excludes a small source ball independently of \(k,d\). Select this geometric clearance as well when applicable.

Otherwise at the chosen pole both \(|r|,|\mu|\to\infty\), and the exponent in (5) is \(o(|r\mu|)\). Put \(w=r\mu\). If \(\tau=0\), a local ray of the pole of \(w\) gives exponential growth of the incident \(e^{iksw}\). If \(\tau>0\), choose a path with \(w\to+\infty\) **real**, using a local pole coordinate for \(w\). Along it \(r\sqrt{1-\mu^2}=\pm i w(1+o(1))\). Now \(|e^{iksw}|=1\), whereas \(|J_0(k\tau r\sqrt{1-\mu^2})|\ge \exp(k\tau w/2)\) eventually by \(J_0(i z)=I_0(z)\) and \(I_0(z)\sim e^z/\sqrt{2\pi z}\) in a fixed sector about the positive real axis (https://dlmf.nist.gov/10.40.E1). This contradicts (5). Each \(\epsilon\) used in selecting the source ball was geometric. The growth thresholds and start degrees may depend on the fixed \(k,d\).

**Centers and Cartesian consequences.** For a nonconstant polynomial of degree \(2L\) with normalized highest form \(Q^L,\ Q=z\cdot z\), the Fischer weight test requires the whole homogeneous part of degree \(2L-1\) at a potential center to vanish: at that degree the smallest possible \(j+h\) in \(Q^j H_h\) is \(L\). Shifting by any \(e'\ne0\) adds \(2L(e'\cdot z)Q^{L-1}\), so at most one center survives. A normalized defining polynomial of a surface of revolution with radial top form is invariant under rotations about the axis by irreducibility and normalization, so that unique center must lie on the axis. Other centers or a nonradial top form already have geometric forbidden balls by the checked weight and nonisotropic theorems. With origin at that center, every such invariant Cartesian polynomial is a polynomial in \(z_3\) and \(z_1^2+z_2^2\) (opposite weights of \(z_1\pm i z_2\)). Substitute \(r\mu,r^2(1-\mu^2)\). If \(P(0)\ne0\), no place at \(r=0\) on any corresponding nonconstant-\(r\) irreducible meridian can have finite \(\mu\). The preceding theorem applies. For (2) of the companion dilation proof, \(\mu=(r^m-a)/|b|\) has finite value \(-a/|b|<-1\) at zero, so this proof includes \(m=2\). Its irreducible Cartesian polynomial has leading form \(Q^{m+1}\) and zero subleading homogeneous part (for \(m=2\), see the explicit sextic in the checked degree-five proof; for \(m\ge3\) the same elimination and irreducibility proof are in complex-dilation-passivity-on-a-closed-wall.md). All centers are therefore excluded in these cases. Compactness of \(\operatorname{conv}\bar A\) and the Kusiak–Sylvester neighborhood realization of \(C_F\) give the uniform diameter bound using quarter-radius forbidden balls, as in the previous proofs.
