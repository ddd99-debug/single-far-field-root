# Real feedback on a sufficiently distant enclosing sphere cannot preserve the two-mode reference

## Statement

Fix \(k>0\), \(d\in S^2\) and the coefficient-one plane \(p(x)=e^{ikd\cdot x}\). Let \(A_0=A_c\cup C,\ B_0=B_c\cup C\) be the actual disconnected sound-soft configurations of [the two-mode construction](./resume-arbitrary-angular-functionals-23.md), with exactly equal full far field \(F_0\). Write \(U=U_{A_0}[p]\), also equal to \(U_{B_0}[p]\) in their common exterior, and use the convention \(e^{ikr}F/(4\pi r)\). On the comparison shell \(B_c\setminus\overline A_c\), the entire Dirichlet eigenspace at \(k^2\) is spanned over \(\mathbb C\) by \(U,\bar U\). Center spheres at the origin on the axis of the reference. For all sufficiently large radii \(R\), the following assertions hold.

1. A common bounded real transmission coefficient \(\lambda\in L^\infty(S_R;\mathbb R)\) preserves the equal full far fields under the given \(p\) if and only if \(\lambda=0\) almost everywhere. The transmitted field is continuous and has \(\partial_r^+u-\partial_r^-u=\lambda u\) at \(S_R\). Both signs, unrestricted angular dependence and arbitrary finite strengths are allowed. The threshold on \(R\) is independent of \(\lambda\).
2. Let \(\mu\) be any finite **real signed** Borel measure on \(S_R\). The complete first variation for a common auxiliary hard charge,
\[
  (\mathcal T\mu)(\theta)=-\int U(y)
   [U_{A_0}(y;-\theta)-U_{B_0}(y;-\theta)]\,d\mu(y),
\]
vanishes only for \(\mu=0\). Here \(U_X(\cdot;\omega)\) denotes the genuine Dirichlet total for incidence \(e^{ik\omega\cdot x}\).
3. For each such \(R\) a complex spherical polynomial \(g_R\) and positive \(\eta_R,c_R,m_R\) distinguish **every** smooth common hard addition \(E\) confined to the complete annulus \(\big||y|-R\big|<\eta_R\), if \(m=\operatorname{cap}_N(E)\in(0,m_R)\) and both augmented exteriors are connected:
\[
   \Re\int_{S^2}\overline {g_R}
         (F_{A_0\cup E}-F_{B_0\cup E})\,d\sigma \ \ge c_R m .           \tag{1}
\]
No restriction is needed on the number, shapes, gaps or angular distribution of the positive inclusions. Connected, strictly nested positive-width reconnections with combined \(o(m)\) far error obey (1) with half the constant.
4. Given any fixed angular \(\lambda\in L^\infty(S_R)\), \(\lambda\ge0\) and \(\int_{S_R}\lambda>0\), there are strictly nested, smooth, connected sound-soft obstacles in the original homogeneous fluid, with arbitrarily fine common hard balls distributed on \(S_R\) and positive-width connecting tubes. Their full far-field differences converge in \(C^\infty(S^2)\) to the **nonzero** difference of the corresponding \(\lambda\)-transmission pair. A fixed positive gap ball remains in the material difference. In particular these real hard arrays have a strictly positive limiting \(L^2\) mismatch even when they cover the whole angular aperture.

The underlying reference configurations have disconnected material. These assertions test an enclosing modification and its realization by original hard obstacles. General CB remains open.

## Proof

**The two conormals on the enclosing sphere.** Define \(T_R\) as the outgoing exterior Dirichlet-to-Neumann map on \(S_R\) for the radial outward normal, and \(J_R[I]=\partial_r I-T_R(I|_{S_R})\). This is the exterior conormal of the true hard sphere for the incident \(I\). The time-reversed incidence
\[
 I^\#(x)=e^{-ikd\cdot x}-\frac{ik}{8\pi^2}\int_{S^2}
                 \overline{F_0(-\omega)}e^{ik\omega\cdot x}\,d\sigma(\omega)
\]
has total \(\bar U\) in the reference, by physical time reversal. Write \(t=\omega\cdot d\) on \(S_R\), \(K=kR\), and \(f(t)=F_0(\omega)/(4\pi)\). The reference is axisymmetric and \(f\) is real analytic on \((-1,1)\). It cannot vanish identically since the plane is nonzero on its hard walls and exterior Rellich uniqueness applies. Its true asymptotics on the entire sphere give
\[
     U(R\omega)=e^{iKt}+R^{-1}e^{ikR}f(t)+O(R^{-2}).
\]
In particular \(|U|\ge1/2\) for all sufficiently large \(R\). Use the functions
\[
 P=J_R[p]/U,\qquad Q=J_R[I^\#]/U,\qquad h=U/\bar U .
\]

On any fixed compact interval interior to \((-1,0)\), the illuminated side for \(p\), one has
\[
 \begin{split}
 P(t)&=2ikt+R^{-1}\{a_R(t)-2ikt f(t)e^{iK(1-t)}\}+O(R^{-2}),\\
 h(t)&=e^{2iKt}+O(R^{-1}),\qquad Q(t)=O(1),
 \end{split}                                                         \tag{2}
\]
where \(a_R\) is uniformly bounded in \(C^1\). On a fixed compact interval of positive length in \((0,1)\), the shadow for \(p\),
\[
 P(t)=O_N(R^{-N}),\qquad Q(t)=-2ikt\,e^{-2iKt}+O(R^{-1}),\qquad
 h(t)=e^{2iKt}+O(R^{-1}).                                             \tag{3}
\]
All displayed remainders are uniform in their respective intervals. To derive them, scale the hard sphere to radius one and frequency \(K\). On each compact directly illuminated patch its total normal derivative with the plane phase removed equals \(2iKt+O_{C^1}(1)\). In a compact strictly shadowed patch this envelope is \(O_N(K^{-N})\). These are the sign-region consequences of the Melrose–Taylor expansion used in [the frozen convex-obstacle estimate](./convex-upstream-escape.md). The respective leading sign and full symbol are also given in [Melrose and Taylor, corrected Kirchhoff approximation](https://doi.org/10.1016/0001-8708(85)90093-3) and [Anand, Boubendir, Ecevit and Reitich, Theorem 2.1](https://doi.org/10.1007/s00211-009-0263-1). Divide the unit-sphere conormal by \(R\). The backward plane exchanges the two sign regions.

The smooth Herglotz part of \(I^\#\) contributes \(O(R^{-1})\) uniformly on \(S_R\). Indeed its degree-\(\ell\) conormal coefficient has modulus at most a fixed multiple of its angular density coefficient divided by \(kR^2|h_\ell^{(1)}(K)|\), by the Wronskian of \(j_\ell,h_\ell^{(1)}\). For real \(z>0\), \(z|h_\ell^{(1)}(z)|\ge1\). For verification, \(M=|zh_\ell^{(1)}(z)|^2\) is an even polynomial in \(z^{-1}\) with constant term one by the finite Hankel formula. The radial equation gives \(M'''+4(1-\ell(\ell+1)/z^2)M'+4\ell(\ell+1)M/z^3=0\). The consecutive coefficients of \(z^{-2j}\) have ratio \((2j+1)(\ell(\ell+1)-j(j+1))/(2(j+1))\) up to the terminating degree. They are all nonnegative. Summing against the smooth density proves the claimed estimate. Dividing by the physical \(U\) and expanding its reciprocal gives (2)–(3). No derivative estimate on the \(O(R^{-2})\) remainder in (2) is used below.

**The oscillatory restriction on real traces.** There is no sequence \(R\to\infty\) with constants \(a,b\in\mathbb C\), \(|a|+|b|=1\), satisfying on a fixed illuminated interval about an interior point \(t_0\) with \(f(t_0)\ne0\)
\[
                 \sup_t|\Im(P(t)[a+bh(t)])|=O(R^{-2}).               \tag{4}
\]
Indeed the leading terms of (2) first give
\(\Re(a+b e^{2iKt})=O(R^{-1})\) throughout a smaller interval. Taking the four phases \(1,-1,i,-i\) gives \(\Re a=O(R^{-1})\), \(b=O(R^{-1})\). In particular \(|a|=1+O(R^{-1})\).

Choose \(t_R=t_0+O(1/R)\) in this interval so that
\[
   |\Im[-2ik t_Ra f(t_R)e^{iK(1-t_R)}]|\ge c_0>0 .
\]
This is possible by selecting one phase within a full period about \(t_0\), since \(t_0 f(t_0)\ne0\). Set \(t'_R=t_R+\pi/K\). In evaluating the difference of the two left sides of (4) before taking absolute values, the leading \(2ikt\,a\) changes in imaginary part by \(O(R^{-2})\) because \(\Re a=O(R^{-1})\). The change in \(R^{-1}a a_R(t)\) is \(O(R^{-2})\) by its uniform derivative bound. The term \(2ikt\,b e^{2iKt}\) changes by \(O(R^{-2})\), since its exponential is the same at \(t_R,t'_R\) and \(b=O(R^{-1})\). All errors from replacing \(bPh\) by that term are \(O(R^{-2})\). Finally \(e^{iK(1-t)}\) reverses sign, while \(t f(t)\) changes by \(O(R^{-1})\). The remaining difference therefore has magnitude at least \(2c_0/R-O(R^{-2})\), contradicting (4).

**Finite real transmission coefficients.** The enclosing-surface equivalence in [the two-mode surface criterion, Eq. (6)](./resume-common-positive-feedback-source-25.md) says that complete equality is equivalent to constants \(\alpha,\beta\) with
\[
      \lambda(\alpha U+\beta\bar U)
              =(1-\alpha)J_R[p]-\beta J_R[I^\#]\quad\text{on }S_R.    \tag{5}
\]
Indeed the interior fields must lie in the two-dimensional shell eigenspace; uniqueness of the outgoing exterior continuation then gives its stated conormal jump. The case \(\alpha=\beta=0\) is impossible because \(J_R[p]\) cannot vanish identically. A real \(\lambda\) implies the continuous function
\[
      \Im\{[(1-\alpha)P-\beta Q](\bar\alpha+\bar\beta h)\}=0
                                                                    \tag{6}
\]
identically. The implication uses multiplication by the conjugate, hence does not divide by the interior field.

In the fixed shadow interval use (3) in (6). The contribution of the \(\beta Q\) term, up to \(O(R^{-1}|\beta|(|\alpha|+|\beta|))\) and sign, is
\[
             2kt\,\Re\{\beta\bar\alpha e^{-2iKt}+|\beta|^2\}.
\]
Select \(t\) in this interval such that the real part of its first term is \(|\alpha\beta|\), using its full phase range. Any \(t\) works if either of the two factors vanishes. The \(P\) term is \(O_N(R^{-N}|1-\alpha|(|\alpha|+|\beta|))\). Absorbing the \(R^{-1}\) error and dividing by the nonzero sum gives
\[
                    |\beta|\le C_N R^{-N}|1-\alpha| .                 \tag{7}
\]
If \(\alpha=1\), this forces \(\beta=0\) for large \(R\), and (5) gives \(\lambda=0\). Otherwise set
\[
 (a,b)=\frac{1-\alpha}{|1-\alpha|}\,
              \frac{(\bar\alpha,\bar\beta)}{|\alpha|+|\beta|}.
\]
On the illuminated interval, (6) and (7) imply (4), with even \(O_N(R^{-N})\) on its right by the boundedness of \(Q\) there. The impossibility just proved rules out a sequence of arbitrarily large radii with \(\alpha\ne1\). This gives one threshold independent of all bounded real strengths and proves assertion 1.

**Finite real measures and hard additions.** For any finite measure on \(S_R\), the response fields \(W_X(x)=\int_{S_R}G_X(x,y)U(y)\,d\mu(y)\) are locally \(L^2\); here \(G_X\) is the outgoing Dirichlet Green kernel. The local bound follows by integrating the uniformly locally \(L^2\) point kernel. Their difference is homogeneous in the entire common fluid, since their sources agree. If \(\mathcal T\mu=0\), Rellich and continuation give equality there. The shell eigenspace again forces \(W_{A_0}=\alpha U+\beta\bar U\) throughout its fluid inside \(S_R\). In particular the interior expression is smooth all the way to \(S_R\).

Glue this smooth expression to the exterior outgoing solution with its prescribed trace. The glued field has a smooth source density \(\alpha J_R[p]+\beta J_R[I^\#]\) on the sphere, by the interior-minus-exterior derivative jump. Its difference from \(W_{A_0}\) is zero inside and outgoing outside, with an order-zero measure as source on \(S_R\). For each spherical harmonic in a free neighborhood of the sphere, the exterior difference is \(c_{\ell m} h_\ell^{(1)}(kr)\) and the interior difference is zero. The distributional radial equation of this \(L^2_{\rm loc}\) function would have a \(\delta'_R\) coefficient proportional to \(c_{\ell m}h_\ell^{(1)}(kR)\); projection of a finite measure has no such term. The Hankel function has no positive real zero, so all \(c_{\ell m}=0\). Consequently
\[
            U\,d\mu=(\alpha J_R[p]+\beta J_R[I^\#])\,dS .
\]
In particular \(\mu\) has the smooth density \(\alpha P+\beta Q\). If \(\mu\) is real, the latter is real. On the shadow interval, selecting a phase to maximize \(|\Im(\beta[-2ikt]e^{-2iKt})|\) and using (3) gives \(|\beta|\le C_N R^{-N}|\alpha|\). For \(\alpha\ne0\) the illuminated interval would satisfy (4) with \(a=\alpha/|\alpha|\), \(b=0\). This is again impossible for all sufficiently large \(R\). If \(\alpha=0\) then \(\beta=0\); thus \(\mu=0\).

For fixed \(R\) past both thresholds, the image under \(\mathcal T\) of all probabilities on \(S_R\) is compact convex in \(L^2(S^2)\) and excludes zero. Compactness follows by continuity of the kernel on the product of the two spheres. Its closest point to zero separates it strictly in the real Hilbert inner product; approximation in \(L^2\) gives a spherical-polynomial separator \(g_R\). Applying it to every unit point mass gives a fixed strict positive bound at every \(y\in S_R\). Continuity preserves half the bound on the whole closed annulus of some positive width. Use the [uniform hard-capacity expansion](./uniform-nonlinear-capacity-angular-escape.md) in each fixed reference exterior, as justified for these finite configurations in [the common-inclusion proof, Eq. (8)](./resume-common-positive-feedback-source-25.md). The actual difference is \(m\mathcal T\mu_E+O(m^2)\) uniformly on the observation sphere, with \(\mu_E\) the equilibrium probability of the auxiliary solids and the Newton kernel \(1/(4\pi|x|)\). This proves (1), uniformly in their geometry at fixed clearance. The bound is stable to the stated connected reconnections.

**Critical hard balls on the surface.** Fix \(R\) and \(\lambda\ge0\) as in assertion 4. Partition \(S_R\) into regular surface cells \(P_i\) of diameter comparable to \(\epsilon\) and area comparable to \(\epsilon^2\), with interior centers \(y_i\) separated by \(c\epsilon\). For example use the radial image of a uniform square subdivision of the six faces of an inscribed cube. In each cell put a hard ball centered at \(y_i\) of radius \(s_i=(4\pi)^{-1}\int_{P_i}\lambda\,dS\); omit zero radii. Then \(s_i=O_\lambda(\epsilon^2)\). Write \(w_\epsilon=0\) in each ball, equal to one beyond its concentric sphere of radius \(b_\epsilon=c'\epsilon\), and harmonic in between. Choose \(c'>0\) small so the larger balls are disjoint. The energy per cell is
\[
 C_i=\frac{4\pi s_i}{1-s_i/b_\epsilon}
     =(1+O_\lambda(\epsilon))\int_{P_i}\lambda\,dS .
\]
Use \(C_i=0\) for absent balls. The total energy stays bounded, \(0\le w_\epsilon\le1\), and the set where \(w_\epsilon\ne1\) lies in a band of vanishing volume. Thus \(w_\epsilon\to1\) strongly in \(L^2\) and weakly in \(H^1\) on enclosing truncations.

For any \(H^1\)-bounded \(v_\epsilon\) zero on the small balls and converging weakly in \(H^1\), strongly in \(L^2\), to \(v\), and smooth fixed \(\phi\), the weak equation has the limit
\[
  \int\nabla v_\epsilon\cdot\nabla(w_\epsilon\phi)
     \ \longrightarrow\ \int\nabla v\cdot\nabla\phi+
                           \int_{S_R}\lambda\,(\operatorname{Tr}v)\phi\,dS . \tag{8}
\]
As in [the volume-array construction](./resume-enclosing-radial-hard-arrays-26.md), the additional term comes from integrating \(\nabla w_\epsilon\cdot\nabla(v_\epsilon\phi)\) in each cell, yielding \(C_i\) times the average of \(v_\epsilon\phi\) on \(\partial B(y_i,b_\epsilon)\). The remaining cross term tends to zero by strong \(L^2\) convergence and weak convergence of the corrector gradients. To replace those spherical averages by the surface-cell averages, enclose each cell and its larger sphere in a ball of radius \(C\epsilon\). Scaling the trace and mean Poincaré inequalities in that ball bounds their average difference by \(C\epsilon^{-1/2}\|\nabla(v_\epsilon\phi)\|_{L^2(B(y_i,C\epsilon))}\); the fixed smooth sphere pieces have uniform trace constants in rescaled charts, and the surface-cell areas have a uniform rescaled lower bound. The larger enclosing balls have bounded overlap. Thus the accumulated error is \(O(\epsilon^{1/2})\|\nabla(v_\epsilon\phi)\|_2\) by Cauchy–Schwarz. The piecewise constants \(\lambda_\epsilon=|P_i|^{-1}\int_{P_i}\lambda\) tend in \(L^2(S_R)\) to \(\lambda\), by continuous approximation and uniform cell diameter. Replacing \(C_i\) by \(\int_{P_i}\lambda\) gives \(O_\lambda(\epsilon)\) error after the surface-cell averaging, using the bounded \(L^2\) traces. The traces of \(v_\epsilon\) converge strongly in \(L^2(S_R)\) by compactness. This proves (8).

Apply (8) to either fixed background's physical solution extended by zero in the added balls. Bounded subsequences solve the limiting real transmission problem by testing with \(w_\epsilon\phi\), where smooth tests vanishing near the fixed hard material are dense. The outgoing DtN on the enclosing truncation is unaffected by the corrector. Real flux, exterior Rellich and continuation of the zero Cauchy data across the finite real delta interface prove uniqueness, and the fixed smooth-interface lower-order form is Fredholm. To exclude unbounded norms, normalize on a fixed enclosing ball and repeat (8) with incident coefficient tending to zero. The limiting solution vanishes. Strong volume and outer-trace \(L^2\) convergence, the upper \(L^2\) bound for the real outgoing DtN form and the exact normalized energy identity then force the gradient norms to zero as well, contradicting normalization. Free interior estimates outside the whole housing yield smooth exterior Cauchy convergence, hence \(C^\infty\) far-field convergence. This is the bounded-radius variational argument of the cited volume-array proof with exactly (8) substituted.

For each fixed finite array first join the inner reference material and all balls by a smooth tree with positive tube widths, then enclose the result in an outer collar joined to \(B_c\) by the single transverse crossing. The [strict-nesting construction with a fixed gap ball](./resume-strict-nesting-near-walls-19.md) gives smooth connected complete walls and connected own exteriors. At this fixed stage each finite arc has vanishing Newtonian capacity in the zero-width limit, so shrinking the positive widths and collars recovers both disconnected-array far fields in any prescribed \(C^j\) norm. Along \(\epsilon=1/n\) choose the combined reconnection error below \(1/n\) in \(C^n\). The physical difference therefore converges to the transmission difference, which is nonzero by assertion 1. This proves assertion 4.
