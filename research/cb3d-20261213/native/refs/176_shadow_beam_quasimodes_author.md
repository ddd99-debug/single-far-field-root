# Straight channels, forward diffraction, and exponentially large pressure in equal-data obstacles

## Statement

Let \(A\subset\mathbb R^3\) be a fixed bounded smooth strictly convex sound-soft obstacle with positive principal curvatures, and fix the real unit incident direction \(d\). At each \(k>0\) there is only the original coefficient-one plane and its complete complex FF4. Let \(P\Subset\operatorname{int}\pi_d\bar A\) be compact, where \(\pi_e\) projects orthogonally to \(e^\perp\). Give all comparison solids \(B\) a fixed bounded housing, with a larger ball \(H\) for observation of their true total pressure. They may have arbitrary CB topology, and may vary with \(k\) without uniform boundary regularity.

* For \(b\in P\), set \(\delta=\min(1,\operatorname{dist}(b,\pi_d\bar B))\). If the full data agree and \(\delta>0\), then, at every sufficiently large \(k\),
\[
 \|U_B^0\|_{L^2(H)}\ \ge\
       \frac{c\,e^{c' k\delta^2}}{(1+k)(1+\delta^{-2})}.             \tag{1}
\]
Here the true total is extended by zero in the material. Constants and the frequency threshold are independent of \(b,B\). The analogous assertion holds for the complete specular line through any fixed strictly illuminated point \(y\in\partial A\), in direction \(e=d-2(d\cdot\nu(y))\nu(y)\), now using the distance from \(\pi_e y\) to \(\pi_e\bar B\). It is uniform on compact sets of such points with \(e\ne d\).
* For **every** comparison \(B\) star-shaped about some point, an equal-data measurement forces \(\sup_{b\in P}\operatorname{dist}(b,\pi_d\bar B)\le C\sqrt{\log k/k}\) at sufficiently large \(k\), and the same bound holds for the indicated specular lines. If any of these distances exceeds a sufficiently large fixed multiple of \(\sqrt{\log k/k}\), then \(\|F_A-F_B\|_{L^\infty(S^2)}\ge c_0>0\), uniformly. In particular a fixed smooth star-shaped body strictly inside \(A\) is distinguished for every sufficiently large prescribed \(k\), with no convexity assumed of that body.
* If arbitrary original competitors in the housing leave a fixed positive-radius straight cylinder about one of the interior parallel rays free, an exact high-frequency match requires **two real approximate Dirichlet eigenfunctions** in their actual own exterior. They have compact support in a fixed larger ball, and each real unit combination after normalization has residual at most \(C e^{-c k}\) for \(-\Delta-k^2\). Equivalently the residual bound holds in operator norm on this two-dimensional real subspace relative to its \(L^2\) norm. For any further fixed ball containing that support the Dirichlet spectrum outside the comparison material has at least two eigenvalues, counted with multiplicity, in \([k^2-C'e^{-ck}, k^2+C'e^{-ck}]\). No incoming probe is added. Constants in this last statement may depend on the fixed open channel.

## Proof

**An angular integral of the measured column.** Use \(q_D=\partial_\nu U_D\), with the material-outward normal, so \(F_D(\omega)=-\int_{\partial D}e^{-ik\omega\cdot x}q_D(x)\,dS\). For a unit \(e\) and \(b\in e^\perp\), define
\[
 \begin{split}
 g(x)&=\frac{k}{2\pi}\int_{S^2}
       e^{-kL(1-\theta\cdot e)}e^{-ik\theta\cdot(x-b)}\,d\theta,\\
 M_D(e,b)&=\frac{k}{2\pi}\int_{S^2}
       e^{-kL(1-\theta\cdot e)}e^{ik\theta\cdot b}F_D(\theta)\,d\theta
          =-\int_{\partial D}q_D g\,dS .
 \end{split}                                                        \tag{2}
\]
The integral operator on the column has norm at most \(1/L\) on \(L^\infty\). The positive real length \(L\) is chosen large compared with all distances in the fixed housing, impact parameters and the larger ball used for cutoff. This choice is uniform over the compact sets considered.

Write \(z=e\cdot x\), \(u=\pi_e x-b\), \(w=z+iL\), and \(R=\sqrt{w^2+|u|^2}\), taking the root equal to \(w\) on \(u=0\). The elementary sphere integral gives exactly
\[
       g=2 e^{-kL}\sin(kR)/R
        =i e^{-kL}(e^{-ikR}-e^{ikR})/R .
\]
On the compact housing and cutoff region, a single smooth root works since \(L\) can be made sufficiently large. There \(\Im R\ge L/2\) and \(\Im R\le L-c|u|^2\). Indeed \(R=w+|u|^2/(2w)+O(|u|^4/L^3)\), \(\Im(1/w)=-L/(z^2+L^2)\), and \(L\) dominates the real coordinate ranges. Thus
\[
          |g|+(1+k)^{-1}|\nabla g|\le C e^{-c k|u|^2}.                \tag{3}
\]
The second exponential in \(g\) is uniformly exponentially small there, with all fixed derivatives up to polynomial factors in \(k\).

**Value for the actual convex reference.** Write \(q_A=e^{ikd\cdot x} b_A(x,k)\). We use the corrected Kirchhoff estimates of Melrose–Taylor for a single smooth obstacle of positive curvature. Globally \(|\partial^\alpha b_A|\le C_\alpha k^{1+|\alpha|/3}\) in fixed wall charts. On compact strictly illuminated sets \(b_A=2ik\,d\cdot\nu+O(1)\), and on compact strictly shadowed sets it is rapidly small. The estimates with the present total-field convention are detailed in convex-upstream-escape.md and in the primary sources Melrose–Taylor (https://www.sciencedirect.com/science/article/pii/0001870885900933) and Anand–Boubendir–Ecevit–Reitich, formulas (2.8)–(2.13) (https://web.njit.edu/~boubendi/highfreq1.pdf).

For \(e=d,\ b\in P\), the central line crosses two smooth caps transversely, the first illuminated and the second shadowed. Away from these caps the Gaussian factor in (3) suppresses the integral. Compactness gives all margins uniformly on \(P\). At the illuminated point use \(u=\pi_d x-b\) as coordinates, \(z=z(u)\), \(w_0=z(0)+iL\); \((d\cdot\nu)\,dS=-du\). Substitution \(u=v/\sqrt{k}\) gives
\[
 \int_{\partial A}q_A g\,dS
   \ \longrightarrow\ \frac{2}{w_0}\int_{\mathbb R^2}
                e^{-i|v|^2/(2w_0)}\,dv
    =-4\pi i .
\]
Here the incident factor cancels the \(e^{-ikz}\) part, the \(i\) in \(g\) multiplies \(2ik\), and the projected sign comes from the incident cap. Gaussian domination by (3), and the \(O(1)\) conormal remainder, justify the limit. The graph coefficients and domination are uniform on the compact set of impact points. Thus \(M_A(d,b)\to4\pi i\) there.

For \(e\ne d\) take \(b=\pi_e y\) at the specified specular point. Then \((d-e)\) is normal to the wall at \(y\), \(e\cdot\nu(y)=-d\cdot\nu(y)>0\). In coordinates \(u=\pi_e x-b\) at \(y\), the phase \( (d-e)\cdot x(u)\) has zero first derivative, real Hessian \(H_y\). The same rescaling gives \(M_A(e,b)=C_y e^{ik(d-e)\cdot y}+o(1)\). The coefficient is nonzero: its nonzero prefactors are \(2\,d\cdot\nu(y)/(|e\cdot\nu(y)|w_0)\) up to sign, and the Gaussian integral has quadratic exponent \(i v^T H_yv/2-i|v|^2/(2w_0)\). Its real part is strictly negative definite, and the integral is nonzero by real orthogonal diagonalization of \(H_y\) and the one-dimensional Gaussian integral. The remainder of the surface gives \(o(1)\). Away from the line use (3); along the line a further point at which the surface phase is stationary must have normal parallel to \(d-e\), hence is the unique opposite support point if not \(y\), and is strictly shadowed. At all other contacts there is a real tangential coordinate in which \(\partial_t(d\cdot x-R)\ne0\), since at \(u=0\), \(dR=e\cdot dx\). On sufficiently small patches integrate the complex phase by parts repeatedly in that coordinate. The factor \(e^{-kL}\) bounds the exponential in absolute value by one, denominators are bounded away from zero, and the symbol derivative cost is at most \(k^{1/3}\) per differentiation versus \(k^{-1}\) gained. Strict convexity and transversality of the central crossing prevent extra line intervals on the surface. Finite charts give uniform nonvanishing lower bounds of \(|M_A|\) on compact specular families away from grazing.

**Any comparison shape.** Use \(H\) with room for a fixed smooth cutoff equal to one on a neighborhood of the entire compact housing. For \(\delta>0\) multiply it by a transverse cutoff zero for \(|u|\le\delta/3\), one for \(|u|\ge2\delta/3\), and call the product \(\chi\). It equals one near the closed comparison solid. The zero-extended \(U_B^0\) satisfies \((\Delta+k^2)U_B^0=q_B\,dS\) in distributions. Pair with \(\chi g\); since \(g\) solves Helmholtz and cutoff derivatives are supported off the smaller cylinder, (2)–(3) give
\[
 |M_B(e,b)|\le C(1+k)(1+\delta^{-2})e^{-c' k\delta^2}
                         \|U_B^0\|_{L^2(H)}.                          \tag{4}
\]
The outer derivatives of the product carry the transverse cutoff too. This proof uses no uniform norm of a wall trace and no estimate on the number, slope or width of folds of \(B\). The lower bound for \(|M_A|\) just proved gives (1) for exact equality.

For comparison solids star-shaped about some point, the homogeneous-boundary Dirichlet exterior resolvent estimate of Graham–Pembery–Spence, Theorem 2.5 and (1.9)–(1.10) with \(A_{\rm coeff}=I,n=1\), gives \(k\|w\|_{L^2(H)}\le C_H\|f\|_2\) for compact forcing in a fixed ball and \(k\ge1\). Its constant only needs a common enclosing radius about the star center, available uniformly as all centers may be taken in the compact housing (https://arxiv.org/pdf/1801.08095). Apply this to \(w=U_B-\chi_{\rm out}p\), with \(\chi_{\rm out}=0\) near the housing and \(1\) near infinity. The forcing is supported in a fixed annulus with norm \(O(1+k)\); \(w\) is outgoing and vanishes on the entire wall. Thus \(\|U_B^0\|_{L^2(H)}\le C_H\). If \(\delta\ge C_1\sqrt{\log k/k}\) with \(C_1\) large enough, the right side of (4) tends uniformly to zero: \(\delta^{-2}\lesssim k/\log k\) and the exponential dominates. Subtracting (2) for \(A,B\) gives the asserted strictly positive lower bound for the full column difference. For a fixed strictly contained \(B\), \(\pi_d\bar B\) is compactly inside \(\pi_d A\), so a fixed open hole in the impact parameters exists.

**Both real pressures.** Inside a fixed positive-radius hole with centers in the projected interior, choose a ray \(b_*\) avoiding the projections of the two points of \(\partial A\) with normals \(\pm d\), leaving a fixed smaller free cylinder. This is possible even if the original central ray passed through one of these points. For \(g\) on that parallel ray, \(\int_{\partial A}\overline{q_A}g\,dS=o(1)\): on the line the phase is now \((-d-e)\cdot x=-2d\cdot x\), with nonzero tangential derivative on each cap by the choice of \(b_*\). Use the same complex-phase integration by parts and (3). Therefore
\[
 \inf_{\gamma\in\mathbb R}\left|
     \int_{\partial A}\Re(e^{-i\gamma}q_A)\,g\,dS\right|
           \ \ge c>0
\]
for large \(k\), since the other term has limit in modulus \(4\pi\). Both integrals with \(q_A,\bar q_A\) are known from the same column, the conjugate one using \(\overline{F_A(-\theta)}\). Exact equality transfers the bound to \(B\). Applying (4) to each real quadrature gives \(\inf_\gamma\|\Re(e^{-i\gamma}U_B)^0\|_{L^2(H)}\ge e^{c_1k}\) for a possibly smaller fixed \(c_1>0\).

Choose a real smooth compact cutoff \(\psi=1\) on \(H\) whose derivatives are in a fixed annulus outside the housing of both solids. There the true fields agree, and \(U_A,\nabla U_A\) have at most polynomial \(k\)-growth from the separated physical single layer and the quoted global \(q_A\) bound. The functions \(\psi\Re U_B,\psi\Im U_B\) on the actual fluid are smooth up to its wall, vanish there, and vanish near the larger artificial boundary. Each normalized real scalar combination has residual bounded by \(C e^{-ck}\): before normalizing a combination with coefficient vector of norm one, the commutator with \(\psi\) costs only a fixed polynomial while its true norm is exponentially large. In particular the real span has dimension two. They lie in the operator domain of the ordinary Dirichlet Laplacian on the larger ball minus \(\bar B\). Its spectral projection onto the indicated window with constant larger than the residual bound is injective on their span by the spectral theorem, proving the multiplicity assertion. This necessity still allows trapped exteriors; it supplies no general fixed-frequency nonexistence theorem.
