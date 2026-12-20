# A line transform of signed vortex areas for the true driven field and for each missing room

## Statement

Take the three-dimensional sound-soft problem at any prescribed \(k>0,\ d\in S^2\). The sole incident field is \(p=e^{ikd\cdot x}\) of unit coefficient. Write \(U=p+s\) on \(G=\mathbb R^3\setminus\bar A\) with \(s=e^{ikr}F(\hat x)/(4\pi r)+O(r^{-2})\) outgoing and \(U=0\) on the wall. Assume a bounded connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior. No genus restriction is used.

For a complex field \(Z\) and a unit vector \(e\), orient each regular compact value curve \(Z=z\) by \(\nabla\Re Z\times\nabla\Im Z\). Put
\[
 {\cal A}_e(z)=\frac12\sum_{L\subset\{Z=z\}}\oint_L(e\times x)\cdot dx
\]
with one term per circle. This uses signed area with multiplicity in the orthogonal projection onto \(e^\perp\). Set the sum to zero on an empty fiber. For an angle \(\alpha\), write
\[
 u+iv=e^{-i\alpha} Z,\qquad
 M_\alpha(t)=\int_{u=t}|\nabla u|\,dS.
\]

1. In the full own exterior take \(e=d,\ Z=U/p\). For each \(\alpha\) and every regular \(t\notin\{0,\cos\alpha\}\),
\[
 2k\int_{\mathbb R}{\cal A}_d(e^{i\alpha}(t+i y))\,dy
 =-M_\alpha(t)
 -\big(1_{\cos\alpha>t}-1_{0>t}\big)\Re(e^{-i\alpha}F(d)).   \tag{1}
\]
In particular on every such line separating 0 from 1 for which the last subtracted term is strictly positive, there is a regular level with strictly negative signed projected area. This applies also on every line with both endpoints strictly on the same side and nonempty regular real level. For each nonempty physical body some open interval of angles gives the strict sign on **all regular separating lines** of those angles.

2. Let \(C\) be any bounded component of \(\{x\in G: U(x)\ne0\}\). Take **any** \(e\in S^2\) and \(Z=e^{-ik e\cdot x}U\) just on \(C\). This modulation is a mathematical operation on the same field. For each angle and regular \(t\ne0\),
\[
 -2k\int_{\mathbb R}{\cal A}_e(e^{i\alpha}(t+i y))\,dy=M_\alpha(t).
                                                               \tag{2}
\]
For these curves in \(C\) put \(m=\int_C|U|^2\), \(\beta_e=\|\partial_e U\|_{L^2(C)}^2/(k^2m)\). Then \(0<\beta_e<1\) and
\[
 \int_{\mathbb C}-{\cal A}_e(z)\,d^2z=km/2,\qquad
 \int_{\mathbb C}\sum_{L\subset\{Z=z\}}\ell_e(L)\,d^2z
 \le k^2m\sqrt{1-\beta_e^2},                                  \tag{3}
\]
where \(\ell_e\) is the length of the projected curve with multiplicity. On a positive planar measure set of regular nonzero values there is an individual circle \(L\) satisfying
\[
 \frac{-{\cal A}_e(L)}{\ell_e(L)}>\frac{1}{2k},\qquad
 \ell_e(L)>\frac{2\pi}{k},\qquad
 -{\cal A}_e(L)>\frac{\pi}{k^2}.                               \tag{4}
\]
Here \({\cal A}_e(L)\) denotes the single term of the sum. Its projection does not fit in any disk of radius \(1/k\). The first lower bound may be replaced by any constant strictly less than \(1/(2k\sqrt{1-\beta_e^2})\) and at least \(1/(2k)\).

3. If an original rival \(B\) has the same complete complex far field and \(B\setminus\bar A\ne\varnothing\), every nonzero component there that meets \(B\setminus\bar A\), taken maximally in \(G\), is bounded. The circles in (4) in each such component are whole components of regular value sets in the true fluid at almost every selected value. They lie outside the closure of the unbounded joint fluid. Thus in particular, for \(e=d\), they are closed zero curves of \(s+(1-z)p\) hidden from that fluid, with a quantitative size and orientation requirement. The conclusion does not assume that the joint fluid is connected.

## Proof

In either setting \(\Delta u=2k\partial_e v\), by conjugating the Helmholtz equation. In the full exterior \(u\) tends uniformly to \(b=\cos\alpha\); both \(u,v\) vanish on the physical wall. On the bounded component both tend uniformly to zero at its boundary by continuity of the zero extension of \(U\) across the smooth physical wall. Consequently for the stated \(t\), \(S=\{u=t\}\) is a compact smooth boundaryless surface in the open region, possibly empty. Orient it by \(n=\nabla u/|\nabla u|\). We have \(\int_S n\cdot e=0\) by Stokes applied to the vector potential \((e\times x)/2\). For almost every \(y\), a regular value of \(v|_S\) by Sard, the boundary of the sublevel \(v\le y\) in \(S\) is oriented by \(n\times\nabla_S v\). This is exactly the orientation in the statement, since the target rotation preserves determinants. Stokes and integration over any interval containing the range of \(v|_S\) give
\[
 {\cal A}_e(e^{i\alpha}(t+i y))=\int_{S\cap\{v<y\}}n\cdot e\,dS,\qquad
 \int_{\mathbb R}{\cal A}_e(e^{i\alpha}(t+i y))\,dy=-\int_S v n\cdot e\,dS.
                                                               \tag{5}
\]
The area vanishes beyond that interval and is bounded in magnitude by the area of \(S\). The regular fibers are compact one-manifolds and have only finitely many components.

For the full exterior let \(Q=\int_{\partial A}\partial_{\nu_A}u\,dS\), with material-outward normal. Extension of the total by zero has distributional Helmholtz source \((\partial_{\nu_A}U)dS\). Subtracting the entire plane gives the outgoing solution with that source. The outgoing fundamental solution of \(-\Delta-k^2\) is \(e^{ik|x|}/(4\pi |x|)\), so \(Q=-\Re(e^{-i\alpha}F(d))\). If \(b<t\), integrate \(\Delta u=2k\partial_e v\) on \(u>t\). Its boundary has outward normal \(-n\) on \(S\) and includes the physical wall with the fluid normal if \(0>t\). Thus
\[
 -M_\alpha(t)-1_{0>t}Q=-2k\int_S v n\cdot e\,dS .
\]
If \(b>t\), integrate instead over the bounded set \(u<t\) and reverse the signs of both integrals. The left hand side is now \(-M_\alpha(t)+1_{0<t}Q\) with the same right hand side. This proves (1). For the bounded component use \(u>t\) for \(t>0\), and \(u<t\) with reversal for \(t<0\). These domains have compact closure in \(C\), so only \(S\) contributes. This gives (2) without any assumptions on the boundary of \(C\).

Nonemptiness of a regular level gives \(M_\alpha(t)>0\). The strict signs in the first claim follow from (5) and (1). The usual Dirichlet optical theorem in the stated convention gives \(\Im F(d)=k\|F\|_2^2/(16\pi^2)>0\). The strict inequality follows since zero radiation would give \(s=0\) by Rellich, impossible on the nonempty wall. Equivalently the optical identity follows by writing \(s\) as the negative single layer with density \(q=\partial_{\nu_A}U\), using its boundary value \(-p\), and taking the imaginary part of \(\int_{\partial A}\bar q\,p\). The imaginary part of the kernel is \(k/(16\pi^2)\) times the integral of \(e^{ik\omega\cdot(x-y)}\) over the unit sphere. Angles sufficiently close to \(\pi/2\) from below have both \(\cos\alpha>0\) and \(\Re(e^{-i\alpha}F(d))>0\).

For the integrals on \(C\), \(U\in H^1_0(C)\). Indeed it has bounded first derivatives there. Multiplying by a Lipschitz cutoff rising from zero to one as \(|U|\) goes from \(\epsilon\) to \(2\epsilon\) gives compactly supported approximants converging in \(H^1\) by dominated convergence. Testing the equation gives \(\int_C|\nabla U|^2=k^2m\). The current \(J=\Im(\bar U\nabla U)\) has zero integral by testing against \(x_j U\) and taking imaginary parts. Consequently
\[
 \int_C|\partial_e Z|^2=k^2m(1+\beta_e),\qquad
 \int_C|\nabla_\perp Z|^2=k^2m(1-\beta_e).
\]
No directional derivative of \(U\) can vanish identically, since its zero extension is in \(H^1(\mathbb R^3)\) and constant along almost every line of such a direction would imply it vanishes. This proves the strict range of \(\beta_e\).

Put \(H=\nabla u\times\nabla v\). Coarea on \(C\) for \(Z\) gives the integral of projected lengths as \(\int_C |e\times H|\), since the unit tangent on regular fibers is \(H/|H|\). Critical values and zero can be discarded. By the vector triple product and Cauchy-Schwarz this integral is at most
\[
 \int_C|\partial_e Z|\,|\nabla_\perp Z|
 \le k^2m\sqrt{1-\beta_e^2}.
\]
The area sum is absolutely integrable since the individual magnitudes are at most half a fixed enclosing radius times their projected lengths. Integrate (2) over \(t\). The scalar coarea formula gives \(\int_C|\nabla u|^2\) on the right. It is independent of \(\alpha\) by the left hand side. Adding the equality at the angle shifted by \(\pi/2\) yields \(2k^2m\) for the sum of the two gradient integrals. This proves (3).

For any of the allowed ratio thresholds the integral of the sum of the negative signed areas strictly exceeds the threshold times the integral of the total projected lengths. Hence on a positive measure set the strict inequality holds for the sums and therefore for at least one individual circle. A projection of zero length has zero signed area. The planar signed area of a closed rectifiable curve with multiplicity obeys \(4\pi|{\cal A}|\le\ell^2\), by arclength parametrization, subtraction of the mean, Cauchy-Schwarz and the periodic Wirtinger inequality. This gives the two other bounds in (4). Translating the origin in the signed area integral also shows \(|{\cal A}|\le R\ell/2\) for a projection in a radius \(R\) disk.

Finally let \(E\) be the unbounded joint fluid. On \(E\) the two fields agree by Rellich and continuation. Every point of \(\partial E\cap G\) lies on \(\partial B\) and has \(U=0\) by continuity. A nonzero component meeting the stated protrusion is therefore disjoint from \(\bar E\) and bounded since \(E\) contains the complement of a ball. Such components exist by unique continuation. For almost every selected value Sard on all of \(G\) gives global regularity, and a connected component of the corresponding nonzero level cannot leave its nonzero component. This proves the last assertion.

The compact identities alone are also valid for bounded Dirichlet eigenfields with the regularity used here. The proof does not infer the absence of these curves from radiation, or construct a second wall.
