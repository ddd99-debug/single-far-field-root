# Upstream escape for the true scattered field of a strictly convex body

## Statement

Let \(K\) be a bounded \(C^\infty\) strictly convex material in \(\mathbb R^3\) with positive principal curvatures. Fix \(d\in S^2\), \(p=e^{ikd\cdot x}\), \(U=p+s\) its true exterior Dirichlet total field. Write \(n=-d\), \(y_0=\nu^{-1}(n)\). For all sufficiently large \(k\) (depending on \(K,d\)),
\[
                  |s(y_0+tn)|<1\qquad(0<t<\infty).                 \tag{1}
\]
In particular no distinct enclosing original CB material has the same single full complex far field. More strongly, take any fixed \(y_1\in\partial K\) with \(d\cdot\nu(y_1)<0\). For all sufficiently large \(k\) depending also on \(y_1\), a distinct matching CB material \(B\), of *any* shape and topology, leaves a neighborhood of \(y_1\) in its own fluid. Its analytic field across \(y_1\) has the wall of \(K\) as a regular real-analytic zero graph for a real quadrature. Thus if \(\partial K\) is not real analytic as an embedded surface germ at this **one** strictly illuminated point, this \(K\) has a singleton original CB fiber at every sufficiently large prescribed frequency. Only the one unit plane is used at the frequency in question. This is a shape and frequency restricted theorem for the open general conjecture.

## Proof

Translate and take the constant incident phase out, so \(y_0=0,\ n=e_3,\ d=-n\). Translation followed by multiplying the field by the unit scalar restores coefficient one in these coordinates and preserves absolute values. All of \(K\) lies in \(\{n\cdot y\le0\}\). Put \(q=\partial_\nu U=e^{ikd\cdot y}b(y,k)\). We use the following standard consequences of the positive-curvature single-obstacle Dirichlet corrected Kirchhoff theorem. In every fixed wall coordinate chart, \(|\partial_y^\alpha b|\le C_\alpha k^{1+|\alpha|/3}\). On a compact strictly illuminated set,
\(b=2ik\,d\cdot\nu+O_{C^j}(1)\) for every fixed \(j\). On a compact strictly shadowed subset \(b=O_{C^j}(k^{-N})\) for all \(j,N\). These are for \(k\ge1\). The illuminated sign follows from the reflected Dirichlet plane or the principal symbol of the outgoing Dirichlet-to-Neumann map applied to \(-p\); in shadow the derivative of the total field is the current. For the global symbol see [Melrose and Taylor, §§2–5](https://www.sciencedirect.com/science/article/pii/0001870885900933) and [Taylor, §5, Theorem 5.3](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/diffscat.pdf). For the expansion of the *total* normal derivative, the derivative remainders and the two sign regions see [Anand, Boubendir, Ecevit and Reitich, (2.8)–(2.13)](https://web.njit.edu/~boubendi/highfreq1.pdf). On compact sign regions the positive-argument expansion in descending powers by threes and negative-argument rapid decay of the profile give these fixed-derivative consequences.

The representation of the outgoing field is
\[
 s(tn)=-\frac{e^{ikt}}{4\pi}\int_{\partial K}
           e^{ik\psi(y,t)}\,\frac{b(y,k)}{|tn-y|}\,dS_y,\quad
 \psi=d\cdot y+|tn-y|-t.                                           \tag{2}
\]
This follows by extending \(U\) by zero through \(K\), so \((\Delta+k^2)U=\partial_\nu U\,\delta_{\partial K}\), and using the outgoing fundamental solution with right side \(-\delta\). The formula has its continuous trace at \(t=0\).

Away from \(0\) there are no stationary points on the illuminated closed hemisphere (including glancing) for \(0\le t<\infty\). Indeed \(e=(tn-y)/|tn-y|\) has positive \(n\)-component off 0 since the supporting point is unique. At a stationary point \(e=d\) or \(d-e=2(d\cdot\nu)\nu\), by equal unit lengths. The first is impossible. In the second case a strictly illuminated stationary point is a global minimum of the convex function \(d\cdot y+|tn-y|\) on the closed convex body: its gradient is a negative multiple of \(\nu\), with nonnegative dot product against every inward displacement. Its global minimum is unique since \(d\cdot y+|tn-y|\ge t-2n\cdot y>t\) off 0, and the value is \(t\) at 0. At glancing the equation forces \(e=d\). These statements hold also at \(t=0\) for the part of the wall off 0. At \(t=\infty\) the compactified phase is \((d-n)\cdot y\), whose illuminated stationary point is exactly 0.

Here and below uniform nonstationary remainders follow on compact parameter sets. On a compact piece avoiding 0 and avoiding deep shadow stationary points the tangential phase gradient is bounded below. A smooth partition into a compact strictly shadowed piece and nonstationary pieces exists by compactness (a cutoff in \(d\cdot\nu\) near zero suffices once a small cap of 0 is removed). Iterated integration by parts gains \(k^{-1}\) at each step with at most a \(k^{1/3}\) loss for each derivative of \(b\); the starting order is one. Thus arbitrary inverse powers hold after sufficiently many steps. On fixed \(0\le t\le t_0\), a \(t\)-derivative at distance away from 0 costs at most one additional power, also absorbed. On the deep shadow piece the symbol itself is rapidly decaying.

We now calculate (2) up to the wall. Near 0 parameterize the surface by \(y=(s e_\varphi,-h(s e_\varphi))\) with \(e_\varphi=(\cos\varphi,\sin\varphi)\), \(h(0)=Dh(0)=0\). The Hessian of \(h\) has eigenvalues \(\kappa_1,\kappa_2>0\). Write \(h=s^2 H(s,\varphi)\), with \(H\) smooth on the signed polar cylinder. At \(s=0\), \(h_s/s=\kappa_\varphi=e_\varphi^T D^2h(0)e_\varphi\). Set \(r=\sqrt{s^2+(t+h)^2}\) and \(\delta=h+r-t\). The exact identities for \(s>0\) are
\[
 s^2=(\delta-2h)(\delta+2t),\qquad
 \frac{s\,ds}{r}=\frac{d\delta}{1+(\delta+2t)h_s/s}.
\]
For \(T=\delta+2t,\ X^2=\delta(\delta+2t)\) the signed equation \(s\sqrt{1+2T H(s,\varphi)}=X\) has a smooth solution \(s=s(X,T,\varphi)\) at small \(X,T\), uniformly in \(\varphi\). Choose \(t_0>0\) and a common small cap so this holds on the support of a smooth cutoff in \(\delta\), identically one near zero. This cutoff is local: the uniqueness and strict inequality for the minimum stated above bound \(\delta\) below off any chosen cap uniformly for \(0\le t\le t_0\). Its complement falls under the previous estimates, including the transition annulus.

After changing the radial variable, the integral on the cap, before the factor \(-e^{ikt}/(4\pi)\), is \(\int_0^\infty e^{ik\delta} L(\delta,t,k)\,d\delta\). The integrand \(L\) includes the cutoff and is the angular integral of
\[
 b(y,k)\sqrt{1+|\nabla h|^2}\,[1+T h_s/s]^{-1}.
\]
The angular integral before substituting \(X=\sqrt{\delta T}\) is smooth and even in signed \(X\). Indeed \(H(-s,\varphi)=H(s,\varphi+\pi)\), and \(y(-s,\varphi)=y(s,\varphi+\pi)\). It is therefore smooth, with all the required one-sided derivatives, in \(X^2\) down to zero. For each finite number of derivatives the bounds follow from finitely many derivatives in \(X,T\) by Taylor's integral formula for smooth even functions. On this illuminated cap those bounds are \(O(k)\). Substitution of \(X^2=\delta(\delta+2t)\) gives uniform \(O(k)\) bounds for the fixed derivatives in \((\delta,t)\) including \(\delta=t=0\). At \(\delta=0\),
\[
 L(0,t,k)=b(0,k)\int_0^{2\pi}\frac{d\varphi}{1+2t\kappa_\varphi}
      =\frac{2\pi b(0,k)}{\sqrt{(1+2t\kappa_1)(1+2t\kappa_2)}}.
\]
The last equality follows by diagonalizing the Hessian and setting \(u=\tan\varphi\) on a quadrant. Put \(a(t)=[(1+2t\kappa_1)(1+2t\kappa_2)]^{-1/2}\). Twice integrating by parts in \(\delta\), also for \(\partial_t L\), gives
\[
 e^{-ikt}s(tn)= L(0,t,k)/(4\pi i k)+O_{C^1_t}(k^{-1})
              =-a(t)+E(t,k),\quad \|E\|_{C^1([0,t_0])}\le C/k.
\]
Here \(b(0,k)=-2ik+O(1)\). The exact Dirichlet condition gives \(E(0,k)=0\). Hence \(|s(tn)|\le a(t)+Ct/k<1\) for \(0<t\le t_0\) and \(k\) large, since \(1-a(t)\ge c t\) there. Merely using the pointwise remainder without its derivative would miss this conclusion arbitrarily close to the wall.

For \(t\ge t_0\), compactify using \(\tau=1/(1+t)\). Both \(\psi\) and \((1+t)/r\) are smooth on the wall times this compact interval through \(\tau=0\); rationalizing \(r-t\) gives the extension. On a cap of 0 the stationary point is nondegenerate and at \(t<\infty\) its Hessian in tangent-plane coordinates is \(t^{-1}I+2D^2h(0)\). It has signature 2, uniformly positive to \(\tau=0\). The derivatives of the normalized amplitude \(b/k\) are uniformly bounded in this cap. Uniform two-dimensional stationary phase, with the factor \(1/(1+t)\) restored and the already proved bounds on the rest of the wall, gives
\[
 e^{-ikt}s(tn)=-\frac{1}{4\pi}\frac{2\pi i}{k}\,
 \frac{b(0,k)}{t\sqrt{\det(t^{-1}I+2D^2h(0))}}
 +O\big(1/(k(1+t))\big)=-a(t)+O\big(1/(k(1+t))\big).
\]
The constant term remainder in \(b(0,k)\) has the same bound since \(a(t)=O((1+t)^{-1})\). Since \(a(t)\le a(t_0)<1\), this proves (1) on the full open ray.

For the geometric consequences, let \(N\) denote the unbounded component of \(\{x\in G_K:U(x)\ne0\}\), where \(G_K=\mathbb R^3\setminus\bar K\). It contains a neighborhood of infinity because \(s=O(1/|x|)\) there for each fixed \(k\). For any same-data CB body \(B\), \(N\subset G_B\): if a point of \(N\) were in \(\bar B\), a path in the open connected set \(N\) to the outside of a housing ball would have a last point of \(\bar B\). The rest of the path belongs to the unbounded common exterior. At the last point, Rellich equality and continuity up to the true \(B\) wall force \(U=0\), a contradiction. In particular the whole upstream ray with \(t>0\) is in \(G_B\). This excludes strict enclosure of \(\bar K\); proper enclosure with a common exposed tangent is addressed below.

Join \(0\) to \(y_1\) by a smooth wall path in the strictly illuminated hemisphere, using the inverse Gauss map. A compact connected closed surface strip in that hemisphere contains the path in its relative interior. The lit conormal estimate gives \(|q|\ge c k\) on the strip for all sufficiently large \(k\). For each such fixed \(k\), the exterior Taylor formula \(U(y+\epsilon\nu(y))=\epsilon(q(y)+O_k(\epsilon))\) is uniform on this strip by smooth Dirichlet regularity. An open connected outer collar of some width over the path and a neighborhood of \(y_1\) lies in \(N\): it joins the nonzero upstream ray and has no zeros. Thus \(B\) avoids the whole open outer collar. If it touches \(y_1\), its smooth one-sided wall there lies on the \(K\)-material side of this collar and is tangent with the same outward orientation; an interior point of \(B\) there is impossible. The collar supplies exposure to the unbounded common exterior. By the historical exposed-contact theorem (exact full proof git blob ea6128eca8aca5a3e794922fabfc5f129869ebbc, assertions 1 and 2), such contact gives a shared complete oriented boundary component, hence equality for connected complete boundaries and the stipulated material sides. The identical argument at \(0\) excludes proper enclosure with contact there. In particular if \(B\ne K\), \(y_1\in G_B\). In a small ball there the analytic solution \(U_B\) agrees with \(U\) on the accessible outer collar, vanishes on the \(K\)-wall and has nonzero normal derivative at \(y_1\). Take a constant real quadrature with nonzero normal derivative. The analytic implicit function theorem and the smooth embedded surface charts identify its unique zero graph with \(\partial K\) near \(y_1\). This proves all assertions. No conditions on the geometry of \(B\) beyond original CB have been used.