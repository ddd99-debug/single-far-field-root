# Real characteristic circles for asymmetric walls and finite complex singularities of physical plane traces

**Independent mathematical audit, 2 December 2026.** A natural boundary in a complexified analytic wall section forces a matching obstacle to intersect a specific real surface swept out by circles. The argument starts at an exposed patch and allows the two materials to cross. Every actual nonempty sound-soft obstacle, at every prescribed plane experiment, has finite complex singularities on every real plane strictly separated from the material. Along a tangential imaginary path the two diametrically opposite real points in that plane can stay an arbitrarily large distance from the obstacle throughout. A sphere has an explicit path on which both physical planar Cauchy traces fail at the same endpoint.

## 1. A circle swept out from an exposed wall patch

Write \(p(x)=e^{ikd\cdot x}\), \(k>0\), \(|d|=1\). All obstacles satisfy the original smoothness and connectedness assumptions. At \(Z=X+iY\in\mathbb C^3\) define
\[
 \mathcal C(Z)=\{\xi\in\mathbb R^3:(\xi-X)\cdot Y=0,\ |\xi-X|=|Y|\}.
 \tag{1}
\]
For \(Y=0\) set \(\mathcal C(X)=\{X\}\). For \(Y\ne0\) this is a circle in the real plane through \(X\) normal to \(Y\). Formula (1) follows by equating the real and imaginary parts of \(Q_\xi(Z)=(Z-\xi)\cdot(Z-\xi)\) to zero.

Take an analytic original wall with a real graph \(x_3=g(x_1,x_2)\) near a point in an orthonormal coordinate system. Fix \(\sigma>0\) small enough for \(g(w,v)\) to extend holomorphically to a neighborhood of \(\{(a+i t\sigma,v_0):0\le t\le1\}\), where \((a,v_0)\) is the real base point in that chart. Use the global real analytic shear
\[
  (x_1,x_2,x_3)\longmapsto
  (x_1,x_2,x_3+\epsilon H(x_1)),\qquad
  H(w)=\sum_{j=1}^{\infty}2^{-3j}e^{-\sigma 2^j}\cos(2^j w),
  \qquad \epsilon\in\mathbb R\setminus\{0\}.
  \tag{2}
\]
The inverse subtracts the same function. Denote the sheared wall by \(\Gamma_D\). Starting from a triaxial solid ellipsoid with three unequal axes gives explicit walls without continuous rigid symmetry for all sufficiently small \(|\epsilon|>0\). Indeed the three principal moments of the solid about its center of mass are distinct before the shear and remain distinct by continuity. A connected isometry group preserving the bounded solid must fix its center of mass and preserve all three one-dimensional inertia eigenspaces, so is trivial. The shear can be arbitrarily small in any prescribed finite real smooth norms.

Let \(A\) be any original obstacle giving the same single far field as \(D\). Suppose \(b=(a,v_0,g(a,v_0)+\epsilon H(a))\in\Gamma_D\) has a relative open wall neighborhood disjoint from \(\bar A\) and exposed on its exterior side to the unbounded common fluid. Define the geometric compact set
\[
 \begin{split}
  w_t&=a+i t\sigma,\qquad
  Z_t=(w_t,v_0,g(w_t,v_0)+\epsilon H(w_t)),\\
  \mathcal S_{a,v_0}&=\bigcup_{0\le t\le1}\mathcal C(Z_t).
 \end{split} \tag{3}
\]
Then
\[
                    \partial A\ \cap\ \mathcal S_{a,v_0}\ne\varnothing.
 \tag{4}
\]
The same assertion holds along any continuous path from \(a\) to either strip edge, staying in the strip until its endpoint, on whose closure the original graph \(g\) has its indicated two-variable extension. Thus disjointness from even one of these sets excludes the putative pair. An exposed patch adjacent to a transverse intersection curve suffices. At the intersection point itself the zero-radius circle already meets the other wall.

More generally, let the real analytic wall graph itself be \(x_3=B(x_1,x_2)\). It suffices that \(B(w,v)\) be jointly holomorphic near the path up to its open end and on a product of an inside edge cap in \(w\) with a disk about \(v_0\), continuous up to that edge locally uniformly in \(v\). Suppose its section \(B(\cdot,v_0)\) admits no extension across any local edge subarc. Use \(Z_t=(w_t,v_0,B(w_t,v_0))\) in (3). The proof below then uses \(G(w,v,u)=\Psi(w,v,u)\) and \(u=B(w,v)\) throughout its preparation step. This version applies to an existing wall with such a section.

**Proof.** On the closed strip the terms in (2) and their first two derivatives are uniformly summable. The function \(H\) has a natural boundary along each edge. At \(a'=2\pi m/2^N\), the upper-edge third derivatives of all the terms with \(j\ge N\), evaluated from inside at \(a'+i u\), have imaginary parts \(e^{-\sigma2^j}\sinh(2^j u)\). As \(u\uparrow\sigma\) these increase to numbers bounded away from zero for large \(j\). The finite lower modes are bounded. The third derivative therefore diverges there. Such \(a'\) are dense, and conjugation gives the lower edge.

Rellich uniqueness and continuation in the unbounded common fluid give the true zero trace of \(U_A\) on the exposed patch. In the connected own exterior of \(A\) the physical scattered wave is its outgoing single layer on the entire real wall with its actual conormal, up to the overall sign fixed by the choice of normal. Suppose (4) fails. Then \(Q_\xi(Z_t)\ne0\) for every \(t\) and \(\xi\in\partial A\), uniformly on this compact product. At \(t=0\) start with the positive physical distance. On finitely many consecutive small target balls, continue its square root by the convergent local binomial series, uniformly in the real source. Integration of the outgoing kernel \(e^{ik\sqrt{Q_\xi}}/(4\pi\sqrt{Q_\xi})\) against the actual smooth conormal gives three-complex-variable holomorphic germs along the entire path. The terminal total germ \(\Psi\) is nonzero, since continuation back along the same chain would otherwise give the identically zero physical germ at \(b\).

Near the start, composition with \((w,v,g(w,v)+\epsilon H(w))\) is holomorphic in \(w,v\) and vanishes on a real open rectangle by the exposed zero trace. The identity theorem in the two variables gives a zero germ. Continue this identity along \((w_t,v_0)\) for \(t<1\). Write \(w_*=w_1\). At the end \(\Psi\) is defined on a complex neighborhood. By continuity up to the edge, its composition is defined in the product of a one-sided disk about \(w_*\) with a disk about \(v_0\). It vanishes in an open subregion by continuation along the final part of the path and hence in the entire connected product.

Set \(G(w,v,u)=\Psi(w,v,g(w,v)+u)\). The coordinate change is biholomorphic, so \(G\) is a nonzero holomorphic germ across \((w_*,v_0,\epsilon H(w_*))\). Divide away the highest power of \(v-v_0\) common to its Taylor terms. The quotient still vanishes on \(u=\epsilon H(w)\) on the one-sided product by continuity. Its restriction to \(v=v_0\) is a nonzero two-variable germ. In that germ divide away the highest power of \(w-w_*\), so that the fiber at \(w_*\) is a nonzero germ in \(u\). The graph identity persists on the cap, and its value at the terminal graph point is zero. Weierstrass preparation in \(u\) now gives a monic polynomial in \(u\) with holomorphic \(w\)-coefficients, having \(\epsilon H(w)\) as a root on the cap. Divide this polynomial by its gcd with its \(u\)-derivative over the meromorphic \(w\)-germs. Away from the discrete poles and discriminant zeros, the reduced polynomial has the same roots, all simple. At a nearby nonexceptional point on the edge, continuity of \(H\) selects a simple root. The implicit function theorem extends that branch, hence \(H\), across an edge subarc. This contradicts (2) and proves (4). The neighboring wall sections in \(v\) supply this argument even if the restriction of the field to a selected complex plane vanishes identically.

## 2. Every real separated plane has nonentire physical traces

Let \(P\) be any real affine plane at positive distance from an arbitrary original obstacle \(A\), with unit normal \(n\). Its real material lies in one of the two open half-spaces by connectedness. Write \(s=U_A-p\). Each of the two real analytic functions
\[
              f=s|_P,\qquad g=\partial_n s|_P
 \tag{5}
\]
fails to have an entire holomorphic extension to \(P_{\mathbb C}\simeq\mathbb C^2\). The corresponding total-field traces have the same property, since the plane wave and all its derivatives are entire.

**Entire-data calculation.** In coordinates \((z',t)\) normal to \(P=\{t=0\}\), let \(L=\Delta_{z'}+k^2\). For entire \(h_0,h_1\) on \(\mathbb C^2\), the entire Helmholtz solution with these Cauchy data is
\[
 V(z',t)=\sum_{m\ge0}(-1)^m
 \left\{\frac{t^{2m}L^m h_0(z')}{(2m)!}
       +\frac{t^{2m+1}L^m h_1(z')}{(2m+1)!}\right\}. \tag{6}
\]
For a fixed compact set in \(z'\), let \(M_R\) bound the data on its polydisks of radius \(R\). Cauchy's estimates give \(|\Delta_{z'}^j h|\le M_R(2j)!(2/R^2)^j\). In the expansion of \(L^m\), use \(\binom mj(2j)!/(2m)!\le1/(2m-2j)!\), since \(\binom{2m}{2j}\ge\binom mj\). For \(|t|\le T\) the sum is bounded by
\[
              M_R(1+T)\cosh(kT)\sum_{j\ge0}(2T^2/R^2)^j .
\]
Arbitrary \(R>\sqrt2T\) is available. This proves normal convergence on all compact sets. The Taylor recurrence gives the PDE and uniqueness of its analytic Cauchy germ.

Let \(M\) denote reflection in \(P\). If \(f\) were entire, use \((h_0,h_1)=(f,0)\) in (6). Near \(P\) the resulting solution equals the even part \((s+s\circ M)/2\) of the actual scattered field. By unique continuation it equals that outgoing even part in the far exterior of the body and its reflected copy. Indeed the plane connects to the exterior of a large ball through itself, away from both copies. The real restriction of \(V\) is an entire outgoing Helmholtz solution, hence zero by Green's identity and Rellich's lemma. Thus \(f=0\) on \(P\). Reflect the true scattered wave on the obstacle-free half-space oddly in \(P\). Its zero trace makes this an entire weak Helmholtz solution, also outgoing, so it vanishes. Own-exterior unique continuation gives \(s=0\) throughout the fluid, which would leave the nonzero plane on the sound-soft wall.

If \(g\) were entire, take \((h_0,h_1)=(0,g)\). Near the plane (6) equals the odd part \((s-s\circ M)/2\). The same outgoing argument gives \(g=0\) on \(P\). Even reflection of the actual scattered wave from the obstacle-free side now matches the zero normal derivatives on the plane and supplies the same contradiction.

The value-trace proof in fact applies to every outgoing solution on the complement of a compact set strictly on one side of \(P\), provided its far field is nonzero. In particular, for a constant-coefficient differential operator \(T\) with complex coefficients and polynomial symbol \(T(\zeta)\), the trace \((Ts)|_P\) cannot be entire whenever \(T(ik\theta)\) is not identically zero on the unit sphere. The outgoing differentiated wave has far field \(T(ik\theta)F(\theta)\), as follows from differentiation of its compact-source representation in the far zone. The physical \(F\) is nonzero on an open set, and the real analytic symbol cannot vanish on that whole set. This includes every nonzero Robin combination \(\alpha f+\beta g\) and every individual normal derivative of finite order.

In particular for each trace separately there are \(x\in P\) and a nonzero \(y\in TP\) for which the physical two-variable trace germ cannot continue all the way along \(x+i t y\), \(0\le t\le1\). Otherwise continue along that prescribed segment for every \(x,y\). For a given endpoint, finitely many overlapping neighborhoods of holomorphic germs cover its path. All sufficiently close endpoints, with their slightly perturbed real starts, use the same chain by continuity and agreement of the physical start germs. The resulting endpoint values therefore agree with one local holomorphic function throughout a neighborhood of each endpoint. These preferred paths define a single entire extension, contradicting (5). The two failing paths may differ. One can instead prescribe the real start \(x\) and allow a complex tangential displacement \(v\). If all radial segments \(x+t v\) admitted continuation, the same local gluing would again give an entire extension.

For the pure imaginary path the two signed endpoints obtained by viewing \(P\) as a real meridian are \(x\pm t|y|e\) with \(e\in TP\), \(e\perp y\), \(|e|=1\). They stay in \(P\), uniformly separated from the physical wall. Their clearance can be arbitrarily large by the choice of \(P\). The circle (1) also contains points off \(P\). Thus two in-plane real endpoints in the unbounded physical fluid are insufficient for the contour transport used for a true rotational meridian.

**A bound from one measured planar Taylor germ.** For \(x\in P\), let \(R(x)\) be the smaller of the two Taylor-ball radii of (5) at \(x\), in the standard Hermitian norm on \(T P_{\mathbb C}\). A Taylor-ball radius is the supremum of the radii of centered complex balls throughout which the germ has a single holomorphic extension. Both individual radii are finite by (5). Every original realizer strictly separated from this same \(P\) obeys
\[
 \min_{\xi\in\partial A}
 \left(\big|(\xi-x)\cdot n\big|^2+\tfrac12|\pi_{TP}(\xi-x)|^2\right)^{1/2}
 \ \le\ R(x). \tag{7}
\]
To check the constants, write \(\xi-x=h+m n\), \(h\in TP\), and \(Z=x+a+i b\), \(a,b\in TP\). A zero of \(Q_\xi(Z)\) requires \(b\perp(a-h)\) and \(|b|^2=|a-h|^2+m^2\). The minimum of \(|a|^2+|b|^2\) is \(m^2+|h|^2/2\), attained at \(a=h/2\) and a corresponding perpendicular \(b\) in the two-dimensional plane. In every smaller ball all the physical roots, starting at the real center, continue single-valuedly by simple connectedness and local uniformity on the compact source. The real-layer representation and its normal derivative are holomorphic there. This proves (7). In a plane sufficiently far from all candidates, Rellich uniqueness identifies the real traces and hence the radii from the one measured column.

## 3. An explicit endpoint on a sphere column

Take \(A=B_a(0)\), \(d=e_2\), \(P=\{x_3=H\}\), \(H>a\), and fix any \(k>0\). Start at \(x=(0,0,H)\) and put
\[
               Z_t=(iHt,0,H),\qquad 0\le t\le1.
 \tag{8}
\]
Both Cauchy traces in (5) continue along (8) up to each \(t<1\) and both fail to extend through \(t=1\) on these physical branches. Their individual Taylor-ball radii about \(x\) are exactly \(H\).

The sound-soft sphere's scattered field in the real exterior has the actual outgoing expansion
\[
 s(r,\mu)=-\sum_{\ell=0}^{\infty}(2\ell+1)i^\ell
      \frac{j_\ell(ka)}{h_\ell^{(1)}(ka)}h_\ell^{(1)}(kr)P_\ell(\mu),
 \qquad \mu=x_2/r .
 \tag{9}
\]
This follows by expanding the given plane and its negative Dirichlet wall value in Legendre modes. The series converges locally normally on any complex neighborhood with a regular nonzero branch \(r=(Z\cdot Z)^{1/2}\), using \(\mu=Z_2/r\). The power series gives \(j_\ell(ka)=O((ka)^\ell/(2\ell+1)!!)\). For the other factor, reverse the exact finite Hankel sum to obtain
\[
 \frac{h_\ell^{(1)}(z)}{-i(2\ell-1)!!\,z^{-\ell-1}}
   =e^{iz}\sum_{j=0}^\ell
       \frac{(-iz)^j}{j!}\prod_{q=0}^{j-1}\frac{2(\ell-q)}{2\ell-q}.
\]
The products are bounded by one and tend to one for fixed \(j\). The right side tends to one locally uniformly in \(z\), so the ratio of the two Hankel factors in (9) is at most geometric in \(\ell\) on compact neighborhoods with \(r\ne0\). The Legendre generating function gives the same geometric bound for \(P_\ell\) on compact \(\mu\)-sets. [NIST spherical Bessel power series](https://dlmf.nist.gov/10.53.E1) [NIST exact finite Hankel sum](https://dlmf.nist.gov/10.49.E6) [NIST Legendre generating function](https://dlmf.nist.gov/14.7.E19)

Thus all real \(r>0\) admit the physical continuation. Its origin is nonremovable, since removability would give an entire outgoing scattered solution, hence zero, in conflict with (9)'s nonzero physical wall value. [Sphere continuation calculation](./resume-analytic-sphere-core-instability-15.md)

On \(P_\mathbb C\) with \(|(Z_1,Z_2)|<H\), \(r^2=H^2+Z_1^2+Z_2^2\ne0\). This ball is simply connected, so (9) with the physical initial square root and its normal derivative are holomorphic there. Write \(q=Z_1^2+Z_3^2,\ v=Z_2\). The field (9) is \(F(q,v)\) with \(r^2=q+v^2\), initially at \(q>0,v\) real. On (8) one has \(q=H^2(1-t^2)>0\) until \(t=1\). If the Dirichlet trace admitted a holomorphic germ at \(t=1\) along this path, the change \((Z_1,Z_2)\mapsto(H^2+Z_1^2,Z_2)\) on \(P_\mathbb C\), invertible at \((iH,0)\), would extend \(F\) holomorphically to \((q,v)=(0,0)\). Substitution \(q=x_1^2+x_3^2,\ v=x_2\) would extend the physical scattered wave to its real origin. To see agreement, the functions coincide on real \(q>0\) near some sufficiently small path value and real \(v\) near zero by equality of the continued germs. Their lifts are real analytic and hence agree on the connected punctured small real ball. This contradicts nonremovability.

The actual normal trace on \(P\) is \(2H F_q(q,v)\). More generally, if a Robin combination with \(\beta\ne0\) extended through this endpoint, then \(\alpha F+2H\beta F_q\) would extend to \((0,0)\). Choose \(q_1>0\) close to zero in the terminal neighborhood. The function \(F(q_1,v)\) is holomorphic for \(v\) near zero. Solving this scalar linear ODE in \(q\) with that initial value and the extended right hand side gives the forbidden holomorphic extension of \(F\). This includes the normal trace. The endpoint has tangential Hermitian norm \(H\) from the center of the ball, so both indicated Taylor-ball radii, and in fact those of all nonzero Robin combinations, equal \(H\).

The real signed endpoints throughout this explicit experiment are \((0,\pm Ht,H)\), each at distance at least \(H-a\) from \(\bar A\). The full characteristic circle lies in \(\{x_1=0\}\), has center \((0,0,H)\) and radius \(Ht\). It meets the true sphere already at \(t=(H-a)/H\). The actual field continues past that first source-circle meeting and fails at the stated endpoint. This distinguishes a sufficient kernel clearance condition from a necessary singularity of the integrated physical field.

## Scope of the continuation arguments

For a rotational meridian the azimuthal contour and its square-root sheet can be transported using symmetry of the actual density. In three dimensions (4) gives a geometrically testable restriction for an asymmetric exposed wall, while (5)–(9) rule out the replacement of its full characteristic circle by two real points. Proving uniqueness for every intersecting pair would require showing that every such pair admits an exposed path whose swept circle surface misses the competing wall, or obtaining additional continuation from the physical density when circles meet that wall. This general conclusion remains open. [Rotational meridian proof](./audit-20261202-axial-natural-boundary-meridian-continuation.md) [Earlier three-dimensional shear and real-ball argument](./analytic-essential-wall-markers-and-exterior-reach-at-all-single-experiments.md)

Status: AUDIT_FINDING_ONLY / NOT_LEAN_FORMALIZED.
