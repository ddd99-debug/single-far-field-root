# Directional uniqueness and the error of replacing a true two-mode incoming law in a bounded shell

## Statement

Fix \(k>0,d\in S^2\) and the unit plane \(p=e^{ikd\cdot x}\). Write \(U_A[\alpha]\) for the actual total for the entire field \(H\alpha=\langle\alpha(\omega),e^{ik\omega\cdot x}\rangle\), where \(\alpha\) is a complex angular distribution on the sphere. The original illumination is \(\alpha=\delta_d\). All wall and far-field statements below concern original smooth strictly nested solids \(A\Subset B\).

1. Let \(m\) denote the real dimension of the Dirichlet eigenspace at \(k^2\) of \(W=B\setminus\bar A\), and let \(K\subset S^2\) be compact with \(K\cap(-K)=\varnothing\). The complex dimension of the space of exactly matching angular distributions supported in \(K\) is at most \(\lfloor m/2\rfloor\). If \(m=2\) and a nonzero such distribution \(\alpha\) has nonzero common scattering, then **every exactly matching angular distribution supported in any closed hemisphere of the sphere is a multiple of this \(\alpha\)**. All multiples qualify if the support of \(\alpha\) itself lies in a closed hemisphere. Otherwise only zero qualifies. In particular a pure matching plane then has one exclusive oriented direction. This statement permits one-sided diffuse incoming laws as well as point masses and finite angular jets.
2. Let inner solids approach a fixed original \(A\) smoothly. Fix a ball \(P\) with \(\bar P\Subset G_A\), which may be chosen in a material gap persisting along a sequence. Use the real Hilbert space \(L^2(P;\mathbb R)\). There are uniform \(c,\eta>0\) such that for all sufficiently close inner solids \(A'\), all \(0<|d'-d|<\eta\) and every real subspace of dimension at most three, at least one of the four real or imaginary parts of \(U_{A'}[\delta_d]\), \(U_{A'}[\delta_{d'}]\) has distance at least \(c|d'-d|\) from that subspace on \(P\). Thus adding a second nearly parallel physical direction cannot reproduce both phases to \(o(|d'-d|)\) by three real modes, whatever their chosen directions or shapes.
3. There is an estimate for a **single coherent positive mixture** of many directions. Let \(\alpha_j\) be probability measures supported in caps of radius \(\rho_j\to0\) about \(d\). In the forward chart write \(\omega=v+\sqrt{1-|v|^2}\,d\), \(v\perp d\), and set
\[
  a_j=\int v\,d\alpha_j,\qquad M_j=\int vv^\top\,d\alpha_j,\qquad
  h_j=|a_j|+\operatorname{tr}M_j>0 .
\]
Let \(A_j\to A\) smoothly and put \(L_j=\operatorname{span}_{\mathbb R}\{\Re U_{A_j}[\alpha_j],\Im U_{A_j}[\alpha_j]\}|_P\). Then, uniformly in every real phase \(\psi\),
\[
  c h_j\le
    {\rm dist}_{L^2(P;\mathbb R)}
     \left(\Re(e^{i\psi}U_{A_j}[\delta_d]),L_j\right)
       \le C h_j .                                                         \tag{1}
\]
If an outer wall matches \(\alpha_j\) and has shell multiplicity two, and \(P\) is in its shell, \(L_j\) is exactly the restriction of its entire real shell eigenspace. If moreover \(A_j,B_j\) converge smoothly to \(A\Subset B\) with \(k^2\) of real multiplicity two in the *limiting* shell, the true pure-plane far-field discrepancy satisfies
\[
      c h_j\le\|F_{A_j}[\delta_d]-F_{B_j}[\delta_d]\|_{L^2(S^2)}
                 \le C h_j .                                              \tag{2}
\]
Here (2) assumes exact matching at each \(j\) for \(\alpha_j\), but does not require an exactly double eigenspace at finite \(j\). Any postulated sequence in (2) already gives a pure matching pair in the limit. The estimate specifies the rate of the actual full-column error before that limit.
4. A complementary bound concerns the spatial Fourier energies of combinations of arbitrary Dirichlet quasimodes in a bounded shell, a different object from the incoming angular law. Suppose the directional width of the shell is \(\ell\), \(v\) is in the operator domain of its Dirichlet Laplacian \(H\), \(\|v\|_2=1\) and \(\|(H-k^2)v\|_2\le\epsilon\). After zero extension,
\[
 \left|\int\Im(\bar v\partial_d v)\right|\le\ell\epsilon/2,\qquad
 \int |\xi|^2|\widehat v(\xi)|^2\,d\xi\le k^2+\epsilon
\]
for the unitary Fourier transform. At \(\epsilon=0\), for \(0<b<\infty\) the Fourier mass in \(\{\xi\cdot d\ge b k\}\) is at most \(1/(1+b^2)\). For \(\epsilon\to0\) and uniformly bounded widths the same number bounds the limiting upper mass. This bound is independent of the number, angular momenta and directions of the trial modes.

## Proof

**Time reversal and exact direction count.** Let \(F_A[\alpha]\) be the FF4 in the \(e^{ikr}/(4\pi r)\) convention. The incoming angular distribution of \(\overline{U_A[\alpha]}\) is
\[
      T_A\alpha=\overline{\alpha(-\,\cdot\,)}
                      -\frac{ik}{8\pi^2}\overline{F_A[\alpha](-\,\cdot\,)}\,dS .
                                                                            \tag{3}
\]
Here complex conjugation and the antipodal map on the first term are understood distributionally. The second term has real-analytic density. For verification, the conjugate scattered wave has incoming spherical amplitude \(\overline{F_A[\alpha](\theta)}/(4\pi)\). A smooth angular density \(g\) has Herglotz asymptotic \(2\pi( e^{ikr}g(\theta)-e^{-ikr}g(-\theta))/(ikr)\); the sign and factor in (3) give precisely the conjugate incoming amplitude. Subtract its Herglotz wave from the conjugate scattered field to obtain an outgoing solution, by the differentiated exterior asymptotics. The full conjugate total has zero inner trace, hence is the physical total for the law (3). The formula continues to distributional \(\alpha\) because the conjugate of its entire incident is the entire incident for \(\overline{\alpha(-\,\cdot\,)}\), and the scattered field of every fixed smooth inner obstacle has an analytic far field.

The global matched angular space injects complex linearly into the complexified shell eigenspace: restrict the actual inner total to \(W\). Rellich and the outer Dirichlet condition give both zero walls. A zero restriction would force the entire incident to be outgoing by continuation in the connected inner fluid, hence identically zero; uniqueness of the distributional Fourier transform on the characteristic sphere then gives zero angular law. The matched space is stable under (3), since the total fields agree outside \(B\) and can be conjugated.

Take any complex independent matched \(\alpha_1,\ldots,\alpha_n\) supported in \(K\). Their transforms \(T_A\alpha_i\) together with the originals are \(2n\) independent laws. Indeed, in a linear relation, on the nonempty open complement of \(K\cup(-K)\) just a linear combination of analytic far-field densities remains. This complement is nonempty because the two disjoint compact antipodal sets cannot cover the connected sphere. The analytic combination vanishes everywhere. The remaining two terms are distributions on disjoint compacts \(K,-K\); independence on each compact forces all coefficients to vanish. This proves the dimension inequality. If \(m=2\), one \(\alpha\ne0\) and \(T_A\alpha\) span the entire matched space. A combination with nonzero coefficient of \(T_A\alpha\) agrees off \(K\cup(-K)\) with a nonzero analytic density when \(F_A[\alpha]\ne0\), hence its support contains that whole open complement. The complement is invariant under the antipodal map and contains an open set. It cannot lie in any closed hemisphere since then it would lie in the corresponding great circle. This proves the claimed directional exclusivity.

**Ranks on an interior gap ball.** The same argument gives a local rank assertion without a second wall. If \(\alpha,\beta\) are complex linearly independent and both supported in \(K\), then the four real quadratures of their inner totals are real linearly independent on every ball compactly contained in the inner fluid. A real relation there, continued through the connected fluid and expressed using (3), would give a complex relation among \(\alpha,\beta,T_A\alpha,T_A\beta\). The map from an angular law to its physical field on an open ball is injective by the same entire outgoing argument; the support proof above did not use matching to show independence of the four laws.

For \(d'\to d\) put \(t=|d'-d|\). Along a subsequence \((d'-d)/t\to e\) with \(|e|=1,\ e\perp d\). The quotient of the plane incident difference by \(t\) converges smoothly on compacts to \(ik(e\cdot x)p(x)\), given by a derivative of the point law at \(d\). This angular distribution and \(\delta_d\) are independent and supported at \(\{d\}\). Shape continuity of the exterior Dirichlet problem gives the same local convergence of the physical difference quotients for \(A'\to A\). This follows by pulling back to a fixed compactly truncated exterior using the outgoing spherical Dirichlet-to-Neumann condition; the invertible variational operators converge in norm, and interior elliptic estimates upgrade convergence on \(P\).

If part 2 failed, take a sequence with all four distance errors \(o(t)\) in spaces \(V_j\) of dimension at most three and \(A'_j\to A\). The two base quadratures and the two corresponding normalized differences have distances \(o(1)\) to \(V_j\). These four vectors converge to the independent vectors just identified. Approximating vectors in \(V_j\) have Gram determinant zero, whereas the limiting Gram determinant is positive. This contradiction, and compactness of the unit tangent-direction circle, give the constants throughout a sufficiently small neighborhood. A fixed inner geometry is included.

**Positive angular moment law.** On a fixed spatial compact, Taylor expansion on the forward chart, with all fixed spatial derivatives, gives
\[
 H\alpha_j-p
 =p\left[ik a_j\cdot x_\perp-\tfrac{ik}{2}(\operatorname{tr}M_j) (x\cdot d)
                     -\tfrac{k^2}{2}x_\perp^\top M_j x_\perp\right]
                         +O(\rho_j\operatorname{tr}M_j),                 \tag{4}
\]
where \(x_\perp=x-(x\cdot d)d\). Expand the exponential to second order in \(v\); the uniform cubic remainder integrates to at most \(C\rho_j\int|v|^2d\alpha_j\). This step uses positivity. The pairs \((a_j/h_j,M_j/h_j)\) have compact range and each limit \((a,M)\) satisfies \(M\ge0,\ |a|+\operatorname{tr}M=1\). Thus every subsequential limit \(J\) of \((H\alpha_j-p)/h_j\) supplied by (4) is \(p\) times a nonconstant polynomial. Its angular distribution is a linear combination of the first and second directional derivatives at \(d\), equivalently the first and second Taylor coefficients of the incident plane in the chart. It is independent of \(\delta_d\). If \(M\ne0\) the transverse quadratic is nonzero; otherwise \(a\ne0\). The local rank argument applies to the four quadratures of the true fields for \(p,J\).

Let \(L_0\) be the real span of the two quadratures of \(U_A[\delta_d]\) restricted to \(P\). By (4) and shape continuity the two generators of \(L_j\) converge to the independent generators of \(L_0\). Hence their orthogonal projections converge in operator norm, by the two-vector Gram matrix formula. Subtracting any phase of the mixed field inside its span gives exactly
\[
 \frac{1}{h_j}\operatorname{dist}
      \bigl(\Re(e^{i\psi} U_{A_j}[\delta_d]),L_j\bigr)
 =\operatorname{dist}\left(
       \Re\!\left(e^{i\psi}\frac{U_{A_j}[\alpha_j]-U_{A_j}[\delta_d]}{h_j}\right),
       L_j\right).
\]
On a subsequence take \((a_j/h_j,M_j/h_j,e^{i\psi_j})\) convergent. The right side tends to the distance of the corresponding nonzero real phase of \(U_A[J]\) from \(L_0\). This is positive by four-vector independence. Compactness of the possible limits and boundedness in (4) give both uniform bounds (1). In a true doublet the two mixed quadratures already exhaust the real shell eigenspace, by the same local independence.

For (2) write \(D_j=F_{A_j}-F_{B_j}\) as the difference of the physical complex-linear maps on incident waves. Exact matching gives \(D_j[p]=-D_j[H\alpha_j-p]\), using fields instead of their angular laws in this equality. Smooth convergence of both obstacles and (4) give, after extraction,
\[
              D_j[p]\longrightarrow D[p]=0,\qquad
              D_j[p]/h_j\longrightarrow -D[J]\quad\hbox{in } C^\infty(S^2).
\]
Here \(D=F_A-F_B\). The limiting Dirichlet shell has real multiplicity two and its matched pure \(\delta_d\) has nonzero scattering, since no nonzero plane vanishes on an entire inner wall. Therefore the independent jet law of \(J\), supported at \(d\), cannot also match, by part 1. The compact limiting family of these jets gives the positive lower bound and finite upper bound in (2).

**Bounded quasimodes.** In the shell let \(X=x\cdot d\) minus the midpoint of its range. Then \(|X|\le\ell/2\), and \([H,X]=-2\partial_d\) on the Dirichlet operator domain. Multiplication by \(X\) preserves that domain; for a smooth shell this also follows directly from \(H^2\cap H^1_0\). Taking the expectation and subtracting the real \(k^2\) term gives
\[
        \int\Im(\bar v\partial_d v)
              =\Im\!\int X\bar v(H-k^2)v .
\]
This proves the first bound in part 4. Polarization at an exact eigenspace also gives zero for the full compressed directional momentum operator. The energy identity after zero extension gives the second bound. With the unitary Fourier transform using \(e^{-ix\cdot\xi}\), the mean of \(\xi\cdot d\) for the probability density \(|\widehat v|^2\) is the displayed current. Its second moment is at most the total second moment. For mean zero and second moment at most \(k^2\), the one-sided Chebyshev inequality gives \(\mathbb P(\xi\cdot d\ge bk)\le1/(1+b^2)\); it follows by applying the ordinary second-moment bound to the square of \(\xi\cdot d+t\), then optimizing \(t>0\). For quasimodes subtract the mean of size at most \(\ell\epsilon/2\) and use the second moment \(k^2+\epsilon\), then take the limiting upper bound.

The Fourier bound measures standing shell fields after zero extension. Formula (3) and the rank estimates constrain the physical incoming distributions of the exterior experiment. The original pure plane is allowed to be the sole matching direction of a genuine doublet; none of these identities proves that such a pair exists.
