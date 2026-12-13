# A wavelength collar in the two material differences controls exposed pressure even in the presence of hidden common fluid

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

In a fixed compact family of smooth original solids (smooth normal graph topology), take any two different members \(A,B\) whose complete complex columns match at the same arbitrary \(k>0,d\). Write \(E\) for their unbounded common fluid, \(f\) for the common physical total there extended by zero, \(p=e^{ikd\cdot x}\), \(L=\Delta+k^2\) and \(K=1+k\). On measurable sets put
\[
 D(S)^2=\int_{S\cap(A\setminus\bar B)}|U_B|^2
                   +\int_{S\cap(B\setminus\bar A)}|U_A|^2 .
\]
Only the two material differences are used. In particular no hidden common fluid contributes, even if the actual fields differ there. Write \(T_r=\{x:\operatorname{dist}(x,\partial E)<r\}\). For every fixed \(\beta>0\), uniformly over all these experiments and pairs,
\[
 \|Lf\|_{\mathrm{TV}}+\|F\|_{L^\infty(S^2)}
            +\|f-p\|_{L^2(H)}\ \le\ C_\beta K^{3/2}D(T_{\beta/K}) ,   \tag{1}
\]
where \(H\) is any fixed ball containing the family with positive clearance. Here \(Lf\) is a measure, the true exposed conormal times surface measure. Consequently \(D(T_{\beta/K})\ge c_\beta K^{-3/2}\) with \(c_\beta>0\).

There is also an exponential conclusion. Suppose \(A_j\to A_*,B_j\to B_*\) smoothly in this family, with distinct matches as above, \(k_j\to\infty,\ d_j\to d_*\). For **each** fixed unit \(n_0\perp d_*\) write \(z_0=\max_{\bar A_*\cup\bar B_*} n_0\cdot x\). There is \(\tau>0\) such that for every fixed \(-\tau<u<v<0\), eventually
\[
 D_j(T_{\beta/K_j})+D_j\big(\{u<n_0\cdot x-z_0<v\}\big)
                                     \ \ge\ \exp(c k_j)               \tag{2}
\]
for some \(c>0\) depending on the choices and sequence. In particular the norm of the **difference** of the two zero-extended true totals on \(H\) must grow at least exponentially, with the same conclusion even if all common fluid is deleted from the integral. This latter conclusion holds without taking limits of the parameters in a fixed compact family, by extraction.

The estimates are for actual matches and give no claim of unrestricted uniqueness. Appendix V proves the smooth-family high-frequency argument used in (2) including the supporting proofs. For (1) we need only its complete exposed contact proof and elementary properties of the Helmholtz problem.

## Proof

### 1. Separation from hidden fluid in a small ball

There is a common tubular radius and uniform second derivative bound for the signed distance functions (positive in fluid), by the smooth compact family hypothesis. The family has a common positive lower volume bound on its materials. All constants below may depend on the family and the housing.

Let \(x\in\partial E\). In \(B_{2r}(x)\), for all small \(r\), the hidden common fluid is contained in
\[
           \{\operatorname{dist}(\cdot,\partial A)\le C r^2\}
               \cup\{\operatorname{dist}(\cdot,\partial B)\le C r^2\}.  \tag{3}
\]
Indeed for a common fluid point \(y\) in that ball at larger distance from both walls, join \(y\) to \(x'\in E\) arbitrarily close to \(x\). For each wall separately, if close to the ball, its signed distance along the segment at fraction \(t\) from \(x'\) is at least the linear interpolant minus \(C_0 t(1-t)|y-x'|^2\). It is strictly positive on the segment by increasing \(C\). A wall far from the ball presents no obstruction. Thus \(y\in E\). In particular each ball of radius \(l=M r^2\) in \(B_{2r}(x)\) meets hidden common fluid in volume at most \(C' r^2 l^2\) for large fixed \(M\) and small \(r\), by the uniform local graph and tubular bounds.

### 2. Exponential amplification bound from an enclosing annulus

We give the needed coarse estimate with its uniformity. Let \(H_1\) be a larger fixed concentric ball with a free annulus of fixed width inside it near its outer sphere. For a physical total \(V\) of either body let \(b\) denote its \(L^2\) norm in this annulus. With \(V\) extended by zero,
\[
                          \|V\|_{L^2(H_1)}\le C e^{C K} b .           \tag{4}
\]
No assumption on trapping or on a uniform bound of a far resolvent is needed.

Here are details of quantitative continuation used for (4). Lift \(V\) to the harmonic function \(v(x,t)=e^{kt}V(x)\) in the product of its own fluid with the real line. For a four-ball centered at an interior point, contained in the fluid or intersecting a smooth Dirichlet wall on which the radius vector has nonnegative dot product with the **fluid-outward** normal, the ordinary three-ball inequality holds for the volume \(L^2\) norm of \(v\) extended by zero. To verify it translate the center to zero and let \(J(s)=\int_{\partial B_s}|v|^2,\ I(s)=\int_{B_s}|\nabla v|^2\) using the extension. Green's identity and the zero trace give \(J'=3J/s+2I\) and \(I=\Re\int_{\partial B_s}\bar v v_s\). Integration of the divergence of \(X|\nabla v|^2-2\Re((X\cdot\nabla\bar v)\nabla v)\) gives
\[
         s I'(s)\ge2 I(s)+2s\int_{\partial B_s}|v_s|^2 .
\]
The wall flux is minus the normal radius times the squared normal derivative. These identities hold for almost all radii by slicing, with locally absolutely continuous energies. Hence \(sI/J\) is nondecreasing by Cauchy-Schwarz, and \(J(s)/s^3\) is log convex in \(\log s\). The same holds for the volume mass divided by \(s^4\) by integrating the sphere means at scaled radii and using Hölder. This proves the assertion, with positivity from the nonzero interior solution.

For uniformity it suffices to argue along any converging sequence of bodies and use the geometry of its limit. Fixed small boundary charts can be covered up to the wall by intermediate balls of triples with their smallest balls strictly in the fluid. Indeed take center \(y+\delta\nu(y)\), time zero, for a limit wall point \(y\), and radii \(\delta/3,2\delta,4\delta\). The outward radius test at all product wall points in the large ball is \(\ge\delta-O(\delta^2)>0\) by smoothness and the chosen fluid-side offset, persisting for nearby walls. Take finitely many charts and finitely many interior balls for the remaining compact portion up to the free annulus. Each small ball can be connected by finitely many overlapping interior triples to this annulus since the limit own fluid is connected. Paths inside the housing suffice: any excursion can be rejoined along the free annulus. Take a small common step size along each compact path with quadruple-radius balls inside the fluid and \(H_1\), successive small balls contained in previous doubled balls, using finitely many concentric enlargements at the endpoint if needed. These choices persist along the sequence. Large balls are within \(H_1\) spatially, and their lifted norms are at most \(C e^{C k}\|V\|_{L^2(H_1)}\). At the annulus the starting norm is at most \(C e^{C k} b\). Iterating the three-ball inequalities bounds the final intermediate norms by \(C e^{C k} b^\theta\|V\|_{L^2(H_1)}^{1-\theta}\) for some fixed \(\theta>0\) (take the minimum among the finite chains). Pass to slightly smaller spatial balls by integration over a fixed time interval about zero in each intermediate ball. The remaining outer region is the annulus itself. Summation and division give (4). This argument along every convergent sequence supplies uniform constants by compactness.

### 3. Pressure near the exposed wall

Write \(W_A=U_A^0-f,\ W_B=U_B^0-f\), with superscript denoting zero extension, and \(w=|W_A|+|W_B|\). The following argument for the omitted fields starts from the modulus comparison of native Proposition 473, which we include. They vanish on \(E\); off hidden common fluid the squared \(L^2\) integral of \(w\) on any set equals the corresponding contribution to \(D^2\), up to null sets. The fields are continuous and locally Lipschitz: the common field has zero trace on \(\partial E\) and bounded first derivatives on each bounded part of \(E\) for each fixed pair. The same follows for the other extensions. Each \(W\) solves Helmholtz wherever nonzero. Thus \(e^{kt}w\) is subharmonic on four-space, by convexity of modulus on harmonic vectors and the submean test at zeros. In particular \(Lw\) is a positive measure and
\[
                                 |Lf|\le Lw .                         \tag{5}
\]
Indeed by the exposed contact theorem reproduced in Appendix V, exposed intersections consist of finitely many transverse smooth circles for distinct original bodies. Off them an exposed face belongs to just one wall and is in the fluid of the other. There \(Lf\) has density the conormal \(q\) into \(E\), and the other body's total continues across that face with the same first jet. Where \(q\ne0\) its omitted modulus contributes \(|q|\) as a surface density of \(Lw\), by the simple zero in normal coordinates. Where \(q=0\) no domination is needed. The pressure measure \(Lf\) has no part on the circles by integration by parts excising thin tubes and bounded first derivatives for the fixed pair. This proves (5).

Set \(P=\|Lf\|_{\mathrm{TV}}\). Since \(f-p\) is outgoing and \(Lf\) compactly supported, \(f-p=-\Phi_k*Lf\) with \(\Phi_k(x)=e^{ik|x|}/(4\pi|x|)\), by the free equation and uniqueness. Thus \(\|f-p\|_{L^2(H_1)}\le C P\) by local square integrability of the kernel, and \(\|F\|_\infty\le P\). On \(A\) we have \(f=0,\ |p|=1\), so \(P\ge c_0>0\). Both true totals equal \(f\) in the outer annulus. By (4)
\[
                          \|w\|_{L^2(H_1)}\le C e^{C K} P .           \tag{6}
\]

At any \(x\in\partial E\) take small \(r=\epsilon/K\), \(l=M r^2\), with large fixed \(M\) chosen before the small constant \(\epsilon\). For \(r\le s\le2r-l\) let \(H_{\rm hid}\) be all the hidden common fluid. We have
\[
 \int_{B_s(x)\cap H_{\rm hid}} w^2
                  \le\tfrac12\int_{B_{s+l}(x)}w^2 .                 \tag{7}
\]
In fact the lifted submean inequality followed by Cauchy-Schwarz, with \(kl\le1\), gives \(w(y)^2\le C l^{-3}\int_{B_l(y)}w^2\). Integrate on the left by Fubini. For each point on the right the relevant centers in its \(l\)-ball lie in the thin set (3), hence have volume at most \(C' r^2 l^2\) by the same graph estimate, also for balls cut off by \(B_s(x)\). Choose \(M\) large to obtain (7).

Adding the two private portions and iterating in steps of \(l\) gives
\[
       \int_{B_r(x)} w^2
              \le 2 D(B_{2r}(x))^2+C e^{-a/r}\int_{B_{2r}(x)}w^2    \tag{8}
\]
for a fixed \(a>0\) independent of \(\epsilon\), since there are \(\lfloor r/l\rfloor\) steps. By (5) tested with a smooth cutoff equal to one in \(B_{r/2}(x)\), supported in \(B_r(x)\) with derivatives bounded by \(C_j r^{-j}\),
\[
            |Lf|(B_{r/2}(x))\le C r^{-1/2}\|w\|_{L^2(B_r(x))}.
\]
Cover \(\partial E\) by such half-balls with centers separated by \(r/3\). The doubled balls have bounded overlap, and the number is \(O(r^{-2})\) by the uniform smooth area bounds and local lower area bounds on the two full walls. Summing by Cauchy-Schwarz gives
\[
             P\le C r^{-3/2}\left[D(T_{2r})+e^{-a/(2r)}
                                                       \|w\|_{L^2(H_1)}\right].
\]
Choose \(2\epsilon\le\beta\) so small that (6) absorbs the last term for all \(K\ge1\). This proves (1) and its stated lower bound. No common chart for the **intersection** of the two boundaries was needed.

### 4. A transverse band without common fluid

Suppose (2) fails along a subsequence on which the sum of the two terms is subexponential. Here \(\tau\) is fixed small enough as follows. Every wall point of either body at height \(n_0\cdot x>z_0-2\tau\) has \(\nu\cdot n_0>1/2\) for large \(j\), by compactness and smooth convergence, since a limiting point attaining \(z_0\) is necessarily supporting. Throughout this top slab any joint fluid point lies in \(E_j\). Indeed a ray in direction \(n_0\) from such a point cannot first touch either body: at the first touch the material-outward normal cannot have positive dot product with the ray. Thus on the indicated band the \(L^2\) norms of both true totals in any fixed ball are subexponential, since there they are controlled by the private term and the common \(f_j\), the latter by (1) and the free potential representation. On arbitrary larger fixed balls that same representation controls \(f_j\) in \(L^2\) by \(C(1+P_j)\).

We spell out the application of the attached high-frequency proof to these weaker hypotheses. Its outer annular bound uses only subexponential free source size, here supplied by \(Lf_j\) directly (a finite measure of subexponential total variation suffices for every Taylor estimate), since outside the housing the scattered field is that of \(f_j\). In its local estimate (E3) take the origin of height at a fixed point of \(n_0\)-height \(z_0\) for both bodies, and \(r=n_0\cdot x-z_0\) in that estimate. The proof of (E3) uses only the normal sign on the part above the low cutoff, a bounded origin, the annular bounds and the volume in the indicated strip. It does not require that the height origin be on the wall. We get uniform bounds for both totals and scaled gradients on all fixed balls in \(n_0\cdot x>z_0+v\), and polynomial local Sobolev bounds up to the respective walls there. Use these **same** open half-spaces in place of (2) of Appendix V.

In its tilted support argument the higher limiting points \(x_i\) have heights tending to \(z_0\), and all their backward convex-enclosure paths stay in this common half-space for sufficiently small tilts and sufficiently small receiving neighborhoods, by the same bounded-length argument. In the case of coincident supports both walls have the same high patch. In the strictly ordered case the first backward ray tested at the limit is horizontal at \(z_0\), and the tests along nearby rays require only this same slab. Once the backward ray meets the other body, the minimizing feet approach that same height and all required paths again stay in the slab with margin. The rest of Appendix V, including the shortest-path Hessian and modulus contradiction, therefore applies without any assumption on pressure below the band. This proves (2).

## Appendix V. Exposed contact, the upper estimate and the shortest reflected path proof


