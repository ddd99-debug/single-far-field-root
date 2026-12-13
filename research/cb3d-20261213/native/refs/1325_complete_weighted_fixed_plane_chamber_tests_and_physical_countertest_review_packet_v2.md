# Exponential moments of inaccessible single-plane chambers and their failure to bound the true field from above

## Statement

Fix the original coefficient-one plane \(p=e^{ikd\cdot x}\), \(k>0\), and its full complex FF4. Each candidate is a bounded connected smooth sound-soft material with a compact connected embedded one-sided complete wall and connected own exterior. For a reference \(A\), let \(U=p+s\) in its own fluid \(G\). Write \(T\) for the union of the bounded connected components \(\Omega\) of \(\{U\ne0\}\) in \(G\).

For every unit \(n\), real \(\tau\), and \(\beta=k\,n\cdot d\) with \(\beta^2+\tau^2>0\), set \(z=n\cdot x\) and
\[
 B_{n,\tau}={\beta^2+\tau^2\over k^2+\beta^2+2\tau^2}.
\]
For every such \(\Omega\) and all complex \(c\),
\[
 \int_\Omega e^{2\tau z}|1-c\,\bar pU|^2\,dx
                    > B_{n,\tau}\int_\Omega e^{2\tau z}\,dx.             \tag{1}
\]
For \(n=d\) the factor is exactly \(1/2\) for **every real tilt** \(\tau\). For any \(c\) and \(t\) with \(|1-c|^2<t<B_{n,\tau}\),
\[
 \int_T e^{2\tau z}\,dx
 \ \le\ {1\over B_{n,\tau}-t}
       \int_G e^{2\tau z} (|1-c\,\bar p U|^2-t)_+\,dx .                 \tag{2}
\]
Every integral on the right has bounded spatial support. The left dominates the same exponential volume moment on the union of the portions outside \(\bar A\) of all original matching materials. The only experiment in these assertions is the prescribed plane; \(n,\tau,c,t\) index scalar tests on its physical field.

More precisely slice a component by lines parallel to \(n\), with \(I_x\) the component interval on the line through \(x\). In the following average on each interval the density is proportional to \(e^{2\tau z}\):
\[
 m(x)=\langle\bar p U\rangle_{I_x,\tau},\qquad
 \int_\Omega e^{2\tau z}|m|^2
 \le\eta_{n,\tau}(U)\int_\Omega e^{2\tau z}|\bar p U-m|^2,\qquad
 \eta_{n,\tau}(v)=
 {\|\partial_n(e^{\tau z}v)\|_2^2
       \over (\beta^2+\tau^2)\|e^{\tau z}v\|_2^2}.                     \tag{3}
\]
The right side is the integral of the longitudinal variance of \(\bar p s\) with this same constant. If \(P\subset n^\perp\) is a bounded open set containing \(\pi_n\bar\Omega\), one may replace \(B_{n,\tau}\) in the non-strict version of (1) for this component by the coefficient below. For the same replacement in (2) when \(T\ne\varnothing\), require that this one \(P\) contain \(\pi_n\bar\Omega\) for every bounded component and take \(|1-c|^2<t\) strictly below that coefficient. Such a bounded open \(P\) exists since \(T\) is bounded. The coefficient is
\[
    { \beta^2+\tau^2\over k^2+\beta^2+2\tau^2-\lambda_1^D(P)} .         \tag{4}
\]
In the abstract estimate on bounded Dirichlet eigenspaces leading to (1), the longitudinal factor \(1/2\) cannot be increased uniformly in \(\tau\), already for the first Dirichlet mode of a smooth round ball. This sharpness concerns the eigenspace step.

There is also a countertest in the original physical class. At **every** preassigned \(k,d\) there exist a fixed ball \(D\), a smaller fixed open ball \(V\Subset D\), and a sequence of original smooth obstacles \(A_j\), with \(V\Subset G_{A_j}\), of genus seven, such that all the following hold.
* Every \(A_j\) is universally identifiable among all original competitors at each positive frequency and each single unit incident direction. For any such experiment its nonzero total-field set in its own fluid is connected.
* At the prescribed experiment \(F_{A_j}\to F_D\) uniformly on each compact subset of the entire complex characteristic quadric, with all local derivatives. In contrast \(\|U_{A_j}\|_{L^2(V)}\to\infty\).
* For \(n=d\) and \(\tau=0\) the infimum of the right side of (2) over all admissible \(c,t\) tends to infinity; also \(\|s_{A_j}\|_{L^{3,\infty}(G_{A_j})}\to\infty\). The actual \(T\) is empty for every one of these bodies. The infimum diverges also for each fixed \(n,\tau\) with \(B_{n,\tau}>0\), under its corresponding tests.

Thus arbitrarily large values in the scalar upper estimate can occur where there is no comparison chamber and where the complete patterns converge to those of one fixed ball. The construction makes no original equal-data pair.

## Proof

**Weighted projections.** The chamber entrance is recalled below from the fixed-plane energy proof. The two actual real components restrict to \(H^1_0(\Omega)\) Dirichlet eigenfunctions at \(k^2\) even when \(\Omega\) has singular boundary. Every protruding rival lies in \(T\) outside \(\bar A\), up to the single fixed spatial null set \(\{U=0\}\) in \(G\), by equality only in the unbounded common fluid. All chambers together are bounded because the total has modulus approaching one at infinity. Now take any bounded open \(\Omega\) and a nonzero complex \(v\) in its Dirichlet eigenspace \(E\) at \(k^2\). All integrals below are on \(\Omega\). Put \(f=e^{\tau z}v,\ D_n=-i\partial_n\). For every bounded real smooth \(a(z)\) on the relevant bounded interval,
\[
                         \Im\int a'(z)\bar v\partial_n v=0 .
\]
Indeed take the imaginary part of the weak eigenfunction equation tested against \(a(z)v\in H^1_0(\Omega)\). Choosing a real primitive of \(e^{2\tau z}\) shows that the expectation \(\langle f,D_nf\rangle=0\); the derivative of the real exponential contributes no real momentum, and \(\langle f,D_n f\rangle\) is real by zero extension and integration by parts. Here the scalar product is conjugate-linear first. The real equation tested against \(e^{2\tau z}v\) gives in addition the exact identity
\[
                    \|\nabla f\|^2=(k^2+\tau^2)\|f\|^2 .                \tag{5}
\]
Every transverse derivative cannot vanish simultaneously for the nonzero \(H^1_0\) function \(f\) extended by zero. Its transverse energy is at least \(\lambda_1^D(P)\|f\|^2\) under the stated projection condition, by transverse Dirichlet slices or smooth approximation.

In ordinary \(L^2(\Omega)\) project onto the closed subspace consisting on each component interval of a line parallel to \(n\) of the functions \(e^{\tau z}p\,a_I\), \(a_I\) an arbitrary measurable line-component constant. Denote the projection by \(Q\). The formula is intervalwise weighted averaging after division by \(e^{\tau z}p\). The endpoints are measurable using the positive distance of interior closed line segments from the complement, and Fubini gives self-adjointness and idempotence. Integration by parts with the known profile on each interval gives
\[
             QD_n f=(\beta+i\tau)Qf .                                   \tag{6}
\]
Indeed \(D_n(e^{\tau z}p)=(\beta-i\tau)e^{\tau z}p\). First verify (6) for compactly supported smooth \(f\) and then approximate in \(H^1_0\). No regularity of slice endpoints is required. The vector \(g=D_nf/(\beta+i\tau)\) is orthogonal to \(f\) and \(Q(f-g)=0\). Orthogonally projecting away the line through \(f-g\) yields
\[
 \|Qf\|^2\le{\eta_{n,\tau}(v)\over 1+\eta_{n,\tau}(v)}\|f\|^2,\qquad
 \|Qf\|^2\le\eta_{n,\tau}(v)\|(I-Q)f\|^2 .                             \tag{7}
\]
The second relation with \(v=U\) is exactly (3). On the finite-dimensional subspace \(e^{\tau z}E\) the maximum of \(\eta\) is strictly smaller than \((k^2+\tau^2)/(\beta^2+\tau^2)\) by (5) and positive transverse energy. Alternatively subtract the transverse eigenvalue in its numerator. By duality of the projection from \(e^{\tau z}E\) to \(\operatorname{ran}Q\), the \(L^2\) squared distance to \(e^{\tau z}E\) of \(e^{\tau z}p\in\operatorname{ran}Q\) is at least its squared norm divided by one plus this maximal \(\eta\). Testing against \(c e^{\tau z}U\) proves (1) and (4). For (2), use the uniform coefficient in (1), or use (4) with a single projection set for all the components. Subtract \(t e^{2\tau z}\) on each component, discard the negative part, and sum the resulting bounds over the disjoint chambers. Each coefficient used in this sum has the same stated lower bound.

**Sharpness of the weighted chamber inequality.** Take \(\Omega=B_R(0)\), \(R=\pi/k\), \(n=d\) as vertical axis, and the real ground mode \(\phi(r)=\sin(kr)/r\) continued regularly at zero. Write \(f_\tau=e^{\tau z}\phi,\ g_\tau=e^{\tau z}p\). We compute
\[
        \lim_{\tau\to+\infty}{|\langle g_\tau,f_\tau\rangle|^2
                 \over\|g_\tau\|^2\|f_\tau\|^2}=\tfrac12 .              \tag{8}
\]
For horizontal \(b\in B_R^2\), set \(h(b)=\sqrt{R^2-|b|^2}\) and use \(y=\sqrt{\tau}\,b,\ u=\tau(h(b)-z)\) along the whole vertical chord. The Jacobian is \(\tau^{-2}\). With the scaled weight \(e^{2\tau(z-R)}\), on fixed \(y,u>0\) the limiting weight is \(e^{-|y|^2/R-2u}\), the plane tends to \(e^{ikR}\), and \(\tau\phi\to-\phi'(R)u\). The domains exhaust \(\mathbb R^2\times(0,\infty)\) pointwise. The same Gaussian times \(e^{-2u}\) majorizes the scaled weight because \(h(b)\le R-|b|^2/(2R)\); also \(R-r\le h(b)-z\) by the vertical segment to the upper endpoint, so \(|\tau\phi|\le C u\). Dominated convergence in all three integrals now gives (8), since the exponential distribution of rate 2 on \(u\) has squared mean divided by second moment \(1/2\). Optimal scalar projection of \(g_\tau\) onto \(\mathbb C f_\tau\) has relative squared error tending to \(1/2\). This asserts sharpness over tilts for the chamber inequality and requires no second physical wall.

**A physical countertest.** We enclose the full earlier construction prescribing any two complex chamber coefficients with one fixed ball-column limit, as well as the earlier smooth residual theorem for all single planes. The former supplies a ball \(D\), an open interior ball \(V\), and a nonzero real mode \(\phi_1\) in its connected annular chamber, with \(V\) retained in the fluid of the constructed genus-seven solids. Unique continuation ensures \(\|\phi_1\|_{L^2(V)}>0\). At step \(j\) prescribe coefficients \((j,0)\). The old theorem supplies an actual original \(B_j\Subset D\) of genus seven whose zero-extended true total is within \(1/j\) in \(H^1(B_L)\) of the piecewise field equal to \(j\phi_1\) in the fixed chamber and to the sphere total outside \(D\), for a single fixed \(B_L\) containing \(\bar D\) with a free annulus. Thus its norm on \(V\) diverges and its \(H^1\) difference from the ball total on that exterior annulus tends to zero.

At each fixed \(j\), choose a sufficiently small open smooth shape neighborhood of \(B_j\) keeping its closure in \(D\), the closure of \(V\) in its own exterior, and its ambient topology. Interior evaluation on \(V\) and the annulus is continuous in these shape coordinates for this one experiment, by smooth changes of variables in the invertible outgoing problem. Shrink so their local norms change by at most \(1/j\). The enclosed residual theorem supplies in this neighborhood an \(A_j\) universally identifiable among original solids and with no two-dimensional open smooth zero sheet in its own exterior at any experiment. To see the nonzero set is connected, take any two of its points and a compact path between them in the connected own fluid. In a relatively compact neighborhood of this path, the zero set is real analytic and has real dimension at most one; otherwise its regular surface stratum would give an open smooth sheet. A finite subdivision and small perturbation of the path in open balls avoids this set. For example in each ball a segment from a fixed nonzero endpoint through a point of a smooth zero stratum belongs to the cone on that stratum, of dimension at most two and of zero three-dimensional measure. Choose intermediate nonzero endpoints in the successive overlaps, and in each ball use a two-segment path via a point outside the two such null cones, treating countably many smooth strata or a finite compact stratification. Hence the two points remain connected off the zero set. In particular \(T\) is empty.

To check the topology of convergence of the actual far amplitudes, let \(v_j=U_{A_j}-U_D\) outside \(D\); it is outgoing. Cut it to zero on the inside of the comparison annulus and to itself on the outside. Its free Helmholtz volume source, up to the sign convention, is the commutator with this fixed smooth cutoff, bounded by \(C\|v_j\|_{H^1(\mathrm{annulus})}\) in \(L^2\) with fixed compact support. The Fourier--Laplace integral of the source against \(e^{-ik\zeta\cdot x}\) gives its FF4 on the complex quadric \(\zeta\cdot\zeta=1\), by the free outgoing kernel and analytic continuation. Every fixed compact complex angular derivative has bound \(C_K\|v_j\|_{H^1(\mathrm{annulus})}\). This gives the asserted single-column convergence.

Finally \(B_{n,\tau}\le1/2\). Every admissible \(c\) therefore satisfies \(|c|\ge1-1/\sqrt2=:a>0\). On the fixed interior ball \(V\), \(\|\bar p U_{A_j}\|_{L^2(V)}=\|U_{A_j}\|_{L^2(V)}\to\infty\). For all large \(j\), the triangle inequality gives, uniformly in allowable \(c,t\),
\[
 \int_V (|1-c\,\bar pU_{A_j}|^2-t)_+
 \ \ge\ (a\|U_{A_j}\|_{L^2(V)}-|V|^{1/2})^2-\tfrac12|V|\to\infty .
\]
The exponential has positive minimum on \(\bar V\) for each fixed \(\tau,n\), while \(B_{n,\tau}-t\le1/2\). For the weak \(L^3\) assertion the elementary distribution-function inequality \(\|s_{A_j}\|_{L^2(V)}^2\le3|V|^{1/3}\|s_{A_j}\|_{L^{3,\infty}}^2\) and \(s_{A_j}=U_{A_j}-p\) suffice. The genus, prescribed frequency and plane, exterior connectivity and complete real walls are retained for every \(j\). The unrestricted CB decision remains open.



# Supporting original proof scattered-energy-and-longitudinal-oscillation-in-every-original-comparison-chamber.md

# Scattered energy and longitudinal oscillation in the bounded chambers of a single physical plane

## Statement

Fix \(k>0,d\in S^2,\ p=e^{ikd\cdot x}\) with coefficient one. For an original smooth bounded three-dimensional sound-soft solid \(A\) write \(G=\mathbb R^3\setminus\bar A,\ U=p+s\), where \(s=e^{ikr}F/(4\pi r)+O(r^{-2})\) is the actual outgoing field. The material, its entire compact embedded one-sided smooth wall and its own exterior are connected. No assumption is made on genus or on joint-fluid pockets of any comparison. Let \(T\) be the union of the bounded connected components of \(\{U\ne0\}\) in \(G\). Write \(m_k=8\pi^4/(3k^3)\).

For each such component \(\Omega\), and each complex scalar \(c\),
\[
 \int_\Omega |1-c\,\bar p U|^2\,dx\ \ge\ {|\Omega|\over 1+\eta_\Omega}
              >\tfrac12|\Omega|,\qquad
 \eta_\Omega=\max_{0\ne v\in E_\Omega}
       {\|\partial_d v\|_2^2\over k^2\|v\|_2^2}<1,                     \tag{1}
\]
where \(E_\Omega=\ker(-\Delta_\Omega^D-k^2)\) is complexified. In particular, the measured-plane scattered field itself satisfies \(\int_\Omega |s|^2>|\Omega|/2\). If an open bounded planar set \(P\subset d^\perp\) contains \(\pi_d\bar\Omega\), one may use \(\eta_\Omega\le1-\lambda_1^D(P)/k^2\). For a nonempty chamber the latter quantity is positive.

There is a spatially resolved version of (1). Slice \(\Omega\) by lines parallel to \(d\). Each open interval \(I\) of a slice is treated separately, even when other intervals on the same line belong to the same chamber. Let \(\langle w\rangle_I\) be the ordinary interval average and \(w=\bar p U=1+\bar p s\). For \(I_x\) the interval containing \(x\) and \(\eta_U=\|\partial_d U\|_{L^2(\Omega)}^2/(k^2\|U\|_{L^2(\Omega)}^2)\), one has
\[
 \int_\Omega |\langle w\rangle_{I_x}|^2\,dx
 \ \le\ \eta_U\int_\Omega |w(x)-\langle w\rangle_{I_x}|^2\,dx .         \tag{2}
\]
In particular
\[
 \int_\Omega {1\over |I_x|}\int_{I_x}
 \big|(\bar p s)(x)-(\bar p s)(y)\big|^2\,d\ell(y)\,dx
 \ \ge\ {2\over 1+\eta_U}\int_\Omega |U|^2\,dx .                       \tag{3}
\]
The one-dimensional oscillations on the left use values of the scattered field alone. They ignore any constant on an individual incident chord.

At the fixed experiment, set
\[
 M(A;k,d)=\inf_{\substack{c\in\mathbb C\\ |1-c|^2<t<1/2}}
  {1\over 1/2-t}\int_G\big(|1-c\,\bar p U|^2-t\big)_+\,dx .           \tag{4}
\]
Every integral has bounded spatial support. The observable is determined by the reference and its single complete column, equivalently by solving its single forward problem. Then
\[
   m_k\,\#\{\text{bounded nonzero components}\}\ \le |T|\le M(A;k,d).
                                                                         \tag{5}
\]
In particular, up to sets of three-dimensional measure zero, the union of the parts outside \(\bar A\) of **all** original realizers of this column is contained in \(T\). If \(M(A;k,d)<m_k\), no distinct rival has material outside \(\bar A\), and every distinct rival satisfies \(\bar B\subset A\) with positive clearance. The reference is consequently identified against **all** original competitors whenever in addition one of the following holds: its wall has a nonanalytic germ, \(|A|<m_k\), or the third Dirichlet eigenvalue of its material satisfies \(\lambda_3^D(A)>k^2\). The nested alternatives can also be checked independently. One entirely scalar sufficient test for the absence of a protrusion is
\[
 \sup_{\tau>0}\ \tau\,|\{x\in G: |s(x)|>\tau\}|^{1/3}
                         <m_k^{1/3}/\sqrt6 .                            \tag{6}
\]
It uses the scale-invariant quantity obtained upon multiplying the left side by \(k\). No derivatives of the near or far field enter (1), (3) on its left, (4), or (6), apart from the optional sharper constants.

## Proof

**Physical entrance.** The total is analytic and nontrivial in the connected fluid and is smooth up to its own wall. It has no real zeros outside some ball since \(|p|=1\) and \(s=O(1/|x|)\) uniformly. There is exactly one unbounded nonzero component. Every other such component lies in that ball. Real and imaginary parts of \(U|_\Omega\) are Dirichlet eigenfunctions on \(\Omega\). To see the zero trace without regularity of the zero set, each part is continuous to its boundary and vanishes there, including on any physical wall. Truncate that real part to \(\operatorname{sgn}(v)(|v|-\epsilon)_+\) inside \(\Omega\). The truncated function has compact support inside \(\Omega\), belongs to \(H^1_0(\Omega)\), and approaches \(v\) in \(H^1(\Omega)\), since its gradient agrees off the small-level set and \(\nabla v=0\) almost everywhere on \(\{v=0\}\). Interior smoothing justifies the compact-support assertion. The same argument applies to the imaginary part. Their restrictions are linearly independent over the reals: a vanishing real quadrature on \(\Omega\) would vanish in all of \(G\) by unique continuation, contradicting the two real phases of the prescribed unit plane at infinity. Any bounded open set has compact Dirichlet resolvent by zero extension to an enclosing cube.

A real linear combination of the two nonzero modes is orthogonal to the positive first eigenfunction of the connected domain. It changes sign. Its two sign parts have Rayleigh quotient \(k^2\) on their nonzero sets by testing the weak equation with the sign part. The Faber--Krahn inequality in three dimensions with first ball eigenvalue \(\pi^2/R^2\) gives volume at least \(|B_{\pi/k}|\) for each part, and hence \(|\Omega|\ge m_k\). One can apply the inequality by rearrangement of each zero-extended sign part without any smooth-domain approximation of the sign sets. The source papers in the packet include the prior equivalent two-nodal-domain bound.

**Plane profiles on individual chords.** In fact let \(\Omega\) be any bounded open set with nonzero eigenspace \(E=\ker(-\Delta_\Omega^D-k^2)\). Work in \(L^2(\Omega)\) with inner product conjugate-linear in its first slot. For \(v\in E\), put \(Lv=-i\partial_d v/k\). For \(g,v\in E\) one has \(\langle g,Lv\rangle=0\). Multiplication by \(d\cdot x\) preserves \(H^1_0(\Omega)\), with distributional Laplacian satisfying
\[
 (-\Delta-k^2)((d\cdot x)v)=-2\partial_d v\in L^2(\Omega).
\]
It therefore belongs to the domain of the Dirichlet Laplacian and testing by \(g\) gives the identity. This zero-momentum calculation is explicitly present in the earlier proof H1, Section 7.3, enclosing git blob 80fe6fdb44fa003adb3bc7029a19ff6a1a563245. There it gives a gap involving both the scattered field and its directional derivative. The next projection is the additional step.

Let \(\mathcal L\) consist of all square integrable functions of the form \(p(x)a_I\) on almost every component interval \(I\) of the slices by \(d\); \(a_I\) may depend measurably on the transverse point and the component. Its orthogonal projection \(Q\) is \(Qf(x)=p(x)\langle\bar p f\rangle_{I_x}\). For measurability the two endpoints of \(I_x\) are Borel functions of \(x\in\Omega\): the condition that a positive-length closed line segment from \(x\) is contained in the open set can be tested by positive distance from the closed complement. The interval integrals are thus measurable by Fubini. On every slice this is the orthogonal projection onto the direct sum of the one-dimensional constant profiles after demodulation. Integrating these identities gives \(Q^*=Q=Q^2\) on \(L^2(\Omega)\), so its range is closed.

Integration by parts on the intervals gives
\[
                          Q Lv=Qv,\qquad v\in E .                        \tag{7}
\]
For precision this holds for every \(v\in H^1_0(\Omega)\). For \(C_c^\infty(\Omega)\) the endpoint terms in \(\int_I \bar p\,\partial_d v=ik\int_I\bar p v\) vanish on each interval, regardless of how an irregular boundary meets the line. Then approximate in \(H^1_0(\Omega)\) using the bounded projection \(Q\); thus no slicing assertion about traces at capacity-zero endpoints is needed.

For nonzero \(v\in E\) write \(\eta_v=\|Lv\|^2/\|v\|^2\). It lies strictly between zero and one. The energy identity gives \(\|\nabla v\|^2=k^2\|v\|^2\); equality at the upper endpoint would make both transverse distributional derivatives zero after zero extension to \(\mathbb R^3\). Such an \(L^2\) function must vanish (e.g. by its Fourier transform). The same argument with the longitudinal derivative rules out zero. Compactness of the finite-dimensional unit sphere gives \(\eta_\Omega<1\). Applying the two-dimensional Dirichlet Poincaré inequality to the zero extension on the slices normal to \(d\) gives the bound using \(P\), first for compactly supported smooth approximants.

Since \(Q(v-Lv)=0\), the line spanned by \(v-Lv\) is orthogonal to \(\mathcal L\). By the exact momentum identity \(v\perp Lv\); hence
\[
 \|Qv\|^2\le\|v\|^2-
       {|\langle v-Lv,v\rangle|^2\over\|v-Lv\|^2}
        ={\eta_v\over 1+\eta_v}\|v\|^2 .                               \tag{8}
\]
Writing \(\|v\|^2=\|Qv\|^2+\|(I-Q)v\|^2\) proves (2) for \(v=U|_\Omega\). On each interval the mean squared pairwise difference is twice the variance. Adding the constant 1 to \(\bar p s\) leaves the variance unchanged, proving (3).

There is also a reciprocal bound on approximating any \(g\in\mathcal L\) by chamber modes. Duality of orthogonal projections, or
\[
 \|P_E g\|=\sup_{v\in E,\,\|v\|=1}|\langle Qv,g\rangle|
       \le \sqrt{\eta_\Omega/(1+\eta_\Omega)}\,\|g\|,
\]
gives \(\operatorname{dist}(g,E)^2\ge\|g\|^2/(1+\eta_\Omega)\). Each chord can carry its own unrelated complex amplitude. Taking \(g=p,\ v=cU\) gives (1), including \(c=1\). The strict comparison with \(1/2\) uses boundedness in the transverse directions, not convexity of any wall.

**All rival chambers at the fixed experiment.** For any distinct original \(B\), let \(E_\infty\) be the unbounded common fluid. The true fields agree there by Rellich and continuation. The portion of its boundary inside \(G\) belongs to the complete smooth wall of \(B\), where \(U=0\) by the trace from \(E_\infty\). A path in the unbounded nonzero component of \(G\) joins any of its points to the far exterior without ever meeting this boundary, hence this whole component lies in \(E_\infty\). Consequently \(B\cap (G\cap\{U\ne0\})\subset T\), simultaneously for every competitor. The possible omitted set is a subset of the single fixed analytic zero set \(\{U=0\}\) in \(G\), of three-dimensional measure zero; uncountable unions introduce no new exceptional points. If \(B\) has any material outside \(\bar A\), this gives a nonempty bounded component with the volume lower bound above. This argument never identifies the fields inside a hidden joint pocket.

For each admissible \(c,t\), the integrand in (4) vanishes far out since \(\bar p U\to1\). Applying (1) on the disjoint bounded components and discarding only negative contributions bounds its integral from below by \((1/2-t)|T|\). There are finitely many bounded components by their minimum volume in the common enclosing ball. This proves (5). For (6) let \(K=\sup_{\tau>0}\tau|\{|s|>\tau\}|^{1/3}\). The distribution function on a set of volume \(v\) is at most \(\min(v,K^3/\tau^3)\); integrating \(2\tau\) times this bound below and above \(\tau=K/v^{1/3}\) gives \(\int_\Omega |s|^2\le3 K^2 v^{1/3}\). If \(\Omega\) exists, (1) forces \(K>v^{1/3}/\sqrt6\). Finiteness of \(K\) follows also directly from smooth bounded near field and outgoing \(1/r\) decay.

If all material of \(B\) lies in \(\bar A\), regular openness gives \(B\subset A\). At a nested tangency the two smooth outward normals agree; the original exposed-contact theorem in the packet forces the complete oriented connected boundaries, hence the materials, to coincide. In a strict inclusion \(\bar B\subset A\) the \(B\)-total is analytic through the outer wall. Every smooth wall germ contained in the zero set of a nontrivial real analytic Helmholtz quadrature is real analytic there, as established by the attached original exposed-wall theorem (one can also use smooth subanalytic hypersurface regularity on the local zero branches). Thus even one nonanalytic germ excludes this alternative. The shell inside \(A\) has an independent pair of real Dirichlet modes on a bounded nonzero component of its physical \(B\)-field: it has a nonzero point, its enclosing true wall is zero, and such a component cannot cross that wall. Its volume is already at least \(m_k\). Its positive first mode has eigenvalue strictly less than \(k^2\) by simplicity on the connected component. Together with the two physical modes this gives a three-dimensional subspace of \(H^1_0(A)\) with Rayleigh quotients at most \(k^2\) by zero extension. This proves the remaining alternatives.

## Comparison with the archive

The archived H1 inequality contains \(\|s\|_{L^2(W)}+k^{-1}\|(\partial_d-ik)s\|_{L^2(W)}\); it cannot directly supply a lower bound on its first term. The phase-current volume test uses the true current, normalized phase and a nonlocal vorticity integral and allows large invariant tori even for identifiable references. Here (7) holds on every individual interval of every incident slice, and its orthogonality with the stationary eigenspace gives a derivative-free scalar energy gap and the raywise variance of the actual scattered wave. These are necessary conditions on fixed, unperturbed obstacles. The possibility of a pair satisfying them remains open.



# Supporting original proof all-doublet-amplitudes-one-fixed-ball-complete-review-packet.md

# Prescribing every complex coefficient in a double resonant cavity with one fixed incident plane

## Statement

Fix \(k>0,\ d\in S^2\), use the unit plane \(p=e^{ikd\cdot x}\), and write the scattered far field in the convention \(e^{ikr}F/(4\pi r)\). There exist one ball \(D\), a smooth axisymmetric closed inner solid \(\bar C\subset D\), a closed positive-radius ball \(V\Subset\Omega=D\setminus\bar C\), and a fixed real orthonormal basis \(\phi_1,\phi_2\) of an isolated double Dirichlet level \(k^2=\lambda_2(\Omega)=\lambda_3(\Omega)\), with the following property. Write \(U^a\) for the field equal to the true ball total \(U_D\) outside \(D\), to \(a_1\phi_1+a_2\phi_2\) in \(\Omega\), and to zero on \(C\). Its zero traces make it locally \(H^1\). The two coefficients \(a=(a_1,a_2)\) can be prescribed arbitrarily in \(\mathbb C^2\).

For every \(a\), every enclosing ball \(B_L\) centered at the center of \(D\), integer \(n\ge0\), and tolerance \(\eta>0\), there is a smooth original sound-soft solid \(B\Subset D\), of genus seven, with connected material, complete smooth one-sided connected boundary and connected own exterior. For \(W=D\setminus\bar B\) one has
\[
 V\Subset W,\qquad \lambda_1(W)<\lambda_2(W)=\lambda_3(W)=k^2<\lambda_4(W).
\]
The two gaps have positive lower bounds depending only on the fixed reference geometry. Let \(\phi^B_1,\phi^B_2\) be the orthonormal frame obtained by projecting the fixed pair \(\phi_1,\phi_2\) onto this two-dimensional spectral space and multiplying the resulting column of vectors by its inverse square-root Gram matrix. These operations use real \(L^2(D)\) with zero extensions from the respective shells. The true total \(U_B\), extended by zero through its material, satisfies
\[
 \int_W U_B\phi^B_l=a_l\quad(l=1,2),\qquad
 \|U_B-U^a\|_{H^1(B_L)}<\eta,\qquad
 0<\|F_B-F_D\|_{C^n(S^2)}<\eta .                                  \tag{1}
\]
In particular the same fixed exterior data limit allows prescribed unbounded sequences of interior complex coefficients, as well as either real rank and rank zero, without changing the incident wave, outer radius, private ball, or topology.

For every \(a\) the outer normal derivatives of the two pieces of \(U^a\) have the exact discrepancy
\[
 \|g-\partial_\nu(a_1\phi_1+a_2\phi_2)\|^2_{L^2(\partial D)}
 =\|g\|^2_{L^2(\partial D)}
   +\|\partial_\nu(a_1\phi_1+a_2\phi_2)\|^2_{L^2(\partial D)},\qquad
 g=\partial_\nu U_D .                                                 \tag{2}
\]
Both derivatives use the normal out of \(D\). Thus even exact prescription of both complex modal coordinates and convergence of the whole outgoing pattern can leave a nonvanishing sheet source. The individual bodies in (1) have distinct complete columns.

## Proof

### A fixed geometry with two independent polar pressures

Take \(d\) as the north axis. The appendix constructs a ball and a small concentric spherical core whose first excited shell cluster is a degree-one triple, with outer conormals proportional to the three coordinate functions on the unit sphere. Deform only the inner wall outward with normal velocity \((d\cdot\omega)^2\). The axial slope is three times the transverse slope by the Hadamard formula and the two transverse modes remain exactly degenerate by axial symmetry. For a sufficiently small positive deformation this transverse doublet is separated from the axial mode above and the unique ground state below. Choose a real frame transforming as the two horizontal coordinates and respectively even and odd under reflection in the first meridian. Its outer conormals have the form
\[
 (q_1,q_2)=h(\vartheta)(\cos\varphi,\sin\varphi)
\]
in polar angle and azimuth. At both poles \(h\) has a nonzero linear term in the angular distance from that pole. This holds for the initial spherical weight-one modes; on perturbing, the weight-one spectral projection in that isotypic space is isolated even at the initial triple. Project the initial transverse modes equivariantly and orthonormalize. Smooth elliptic regularity on a fixed collar of the outer sphere gives convergence of the conormals in \(C^1\). This proves the simple polar vanishing after the small split.

One can choose the dimensionless outer radius \(t=kR\) so that the true ball pressures at the north and south poles are independent over \(\mathbb R\). To see this, in the auxiliary unit outer radius problem push the smooth core a little further out with any strictly positive axisymmetric velocity preserving reflection symmetry. The double eigenvalue stays in the same isolated representation. Its derivative is strictly positive by Hadamard, since a nonzero eigenmode cannot have identically zero inner conormal. Thus the square root of this level sweeps an open interval of \(t\)'s. For the physical ball with dimensionless radius \(t\), its scaled outer pressure is
\[
 Rg(\mu)=\sum_{\ell\ge0}(2\ell+1)i^\ell
            \frac{-i}{t h_\ell^{(1)}(t)}P_\ell(\mu),\qquad \mu=d\cdot\omega .
\]
The spherical Wronskian gives the coefficient, and the fixed-argument large-degree Hankel estimates give locally uniform analytic convergence near every real \(t>0\), since the finitely many remaining denominators have no positive real zeros. Near zero the monopole is \(e^{-it}\), the dipole is \(3it\mu+O(t^2)\), and the rest is \(O(t^2)\) uniformly in real \(\mu\), by the same spherical series (or its small-argument double-factorial expansion). Therefore \(\Im(\overline{Rg(-1)}\,Rg(1))=6t+O(t^2)\). Its real-analytic zero set on that positive interval is discrete. Choose an allowed value outside it, and scale this fixed shell to bring the doublet to \(k^2\). The simple polar vanishing and both gaps persist. This fixes \(C,D,\phi_l\) once for all target coefficients. Choose a smooth joining arc from the core to an equatorial point of the outer wall and the private ball \(V\) separated from the arc, both walls and both polar caps.

### Eight openings and four real controls

Fix one target \(a\) and vary a nearby target \(v\) in a compact real four-ball centered there. At small colatitude \(\rho\) from each pole \(p=+,-\), put four centers at azimuths along the signed first and second horizontal axes. Write \(h_p=h(\rho)\) or \(h(\pi-\rho)\), respectively, and \(g_p\) for the ball pressure on that latitude. For \(\rho>0\) small the two complex numbers \(g_+,g_-\) form a uniformly nonsingular real basis of \(\mathbb C\), and \(c\rho\le|h_p|\le C\rho\). Let
\[
 s_\rho=h_+^2+h_-^2,\qquad
 h_+ b_{+,l}g_+ +h_- b_{-,l}g_- = s_\rho v_l,\quad l=1,2.         \tag{3}
\]
Both equations have a unique pair of real biases, of magnitude \(O(\rho|v_l|)\) uniformly on the four-ball. Fix \(\rho\) so all biases have magnitude below \(1/2\). Assign the two points at the ends of axis \(l\) and latitude \(p\) positive weights \(w_{pl,\pm}=(1\pm b_{p,l})/2\). Use geodesic opening radii \(\epsilon w_{pl,\pm}^{1/3}\). The conormal evaluation rows there are \(\pm h_p e_l^\mathsf T\), and the two pressure values are both \(g_p\). The weighted Gram of the rows is \(s_\rho I_2\), and their weighted pressure product is \(s_\rho v\). The least-squares interior coefficient in the small-opening theorem is consequently exactly \(v\). The fitting residual at the eight points never vanishes: an opposite pair could interpolate the same nonzero \(g_p\) only if that value were zero.

For the hard reference core together with the perforated outer sphere, the appendix proves that the true physical totals tend in local \(H^1\), after zero extension, to \(U^v\), and that the far discrepancy is \(O(\epsilon^3)\) in every fixed \(C^n\). These limits hold uniformly on the chosen compact parameter ball. In the disk rescaling proof (4) in the small-opening appendix, the centers here are fixed and distinct and the radius factors remain in a compact subset of \((0,\infty)^8\). On any convergent subsequence of these factors use their actual disk radii as the blow-up scales. The same unit-disk weak limit and uniform energy estimates hold, and the scaled weights converge to those of the limiting configuration. The weighted Gram has the uniform positive eigenvalue \(s_\rho\). This gives the stated uniformity by subsequence compactness including for the interior coefficients. The uniformly small interface trace controls the exterior and complementary interior extensions in \(H^1\). In addition the scaled full far discrepancy has a continuous nonzero limit at every \(v\) by the independence of the eight exterior Poisson point responses and the nonzero residual, both proved in the appendix. Compactness gives a strictly positive lower bound for its \(C^0\) norm on this parameter ball. No lower bound uniform as the chosen polar latitude tends to zero is needed.

### Exact tuning on actual smooth bodies

We include the simultaneous tuning argument since a limit assertion would not prescribe the two complex physical coordinates on any finite solid. Use three inner-wall controls as in the fixed-ball appendix. Inner conormal products of the transverse pair span three shape derivatives: a quadratic dependence would force the ratio of two conormals to be constant on a subpatch, contradicting Cauchy uniqueness. In a smooth pulled-back orthonormal spectral frame use the symmetric doublet matrix relative to \(k^2I\) as local coordinates \(y\in\mathbb R^3\). In the ambient projected and Gram-normalized frame its matrix equals \(O(y)^\mathsf{T} y O(y)\), where \(O(y)\to I\) as \(y\to0\); choose matching initial frames. This differs from \(y\) by \(o(|y|)\) and requires only continuity of the ambient frame.

For fixed small \(\epsilon\), thicken the perforated sphere smoothly and strictly inward by width parameter \(\delta\). Join it to the core by one thin rounded tube along the fixed arc, deforming the core with the three controls supported away from \(V\) and the openings. All eight openings remain open for small enough \(\delta\). Use the same smooth normal-coordinate rounding at each rim, transporting it by chart diffeomorphisms when a disk radius varies. The thickening of a sphere with eight disks deleted has one boundary equal topologically to the double of a genus-zero surface with eight boundary circles, hence its genus is seven. The tube connects this material to the distinct ball-like core at one disk on each boundary. The resulting material and full smooth one-sided wall are connected, the genus stays seven, and its own exterior is connected by separation. Every closure stays strictly in \(D\) and misses a neighborhood of \(V\).

At each fixed \(\epsilon\), as \(\delta\to0\) the comparison Dirichlet resolvent in \(D\), zero-extended on material and taken at \(-1\), converges in \(L^2(D)\) operator norm to that of \(D\setminus\bar C(y)\). The peripheral screen already lies on the comparison Dirichlet wall. The true physical fields instead converge strongly on \(B_L\) to the connected-fluid scattering fields of \(\bar C(y)\) and the perforated sphere. These are the two distinct Mosco limits proved in the fixed-ball appendix. The proof works along every jointly convergent sequence of small core parameters and the present compact set of aperture weights. At fixed \(\epsilon\) the finitely many disjoint rims move smoothly in disjoint charts; diffeomorphisms to the limiting rims tend smoothly to identity, fix the outer sphere setwise and leave the connector, outer housing and \(V\) fixed. The interior screen trace bound and capacity cutoff of the fixed joining arc are then unchanged up to factors tending to one. This supplies the strong recovery and weak conditions in the appendix also with moving rims. Compactness therefore makes both convergence assertions uniform on compact parameter sets. Spectral projections, their projected frames and the symmetric matrices converge by the isolated gap and compact-resolvent functional calculus. True far fields converge in \(C^n\) by the common free outer collar. At fixed positive thickness all these quantities vary continuously by smooth deformation of both boundary problems and isolation of the two-level cluster; the cluster need not be degenerate in advance.

Take \(v=a+x\), \(|x|\le\tau\) in real four-dimensional coordinates. First choose \(\tau>0\) small enough that \(\|U^{a+x}-U^a\|_{H^1(B_L)}<\eta/4\). Choose \(\epsilon>0\) so that uniformly at \(y=0\) the reference fields are within \(\eta/4\) of \(U^{a+x}\), their two true projected coordinates are within \(\tau/8\) of \(a+x\), and their far norms relative to \(F_D\) are less than \(\eta/4\) and bounded below by a positive number. At \(y=0\) the comparison frame is just the original pair. At this fixed \(\epsilon\), by continuous dependence of the connected-fluid problem shrink the three-control ball \(|y|\le\sigma\) so the field, far pattern and projected-coordinate errors retain the above strict margins with bounds \(\eta/2,\eta/2,\tau/4\), respectively, and the far discrepancies still have a positive uniform lower bound. The hierarchy permits arbitrarily small \(\sigma\) after choosing \(\epsilon\). Finally take one positive thickness so small that the same bounds with \(\tfrac34\eta,\tfrac34\eta,\tau/2\) hold and the far discrepancy remains positive. Also arrange the ambient cluster matrix \(M_\delta\) to satisfy \(|M_\delta-y|<\sigma/2\) on the whole product. Indeed its limiting matrix is independent of \(x,\epsilon\), differs from \(y\) by \(o(\sigma)\) uniformly, and the thickness convergence is uniform. Both exterior gaps can be kept at least half their original sizes.

Let \(c_\delta\) be the two complex projection coordinates of the true total onto the moving cluster. The continuous map \((y,x)\mapsto(M_\delta,c_\delta-a)\) is homotopic to \((y,x)\) by the straight homotopy with no boundary zero: on \(|y|=\sigma\) use the first error and on \(|x|=\tau\) the coordinate error \(|c_\delta-a-x|<\tau/2\). Its real degree on the product is one. An interior zero gives the exact two equal eigenvalues and both exact complex modal coordinates in (1). The field and far estimates hold at this same zero. Since \(\eta,L,n,a\) were arbitrary, diagonals also give the asserted arbitrary target sequences.

Finally \(g\) is axisymmetric by uniqueness of the sphere problem with its axial plane; it is nonzero by Cauchy uniqueness. The two outer conormals \(h(\vartheta)\cos\varphi,h(\vartheta)\sin\varphi\) have azimuthal mean zero, giving (2) by orthogonality. This proves the asserted full-wall discrepancy independently of the aperture positions and of the choice of coefficients.



# Appendix A. Reference shell, strict inward smoothing and the two limits

# Complete far-field convergence to a fixed ball with both phases uniformly present in an exact doublet

## Statement

For every prescribed \(k>0,\ d\in S^2\), use the one plane \(e^{ikd\cdot x}\) and the FF4 convention \(e^{ikr}/(4\pi r)\). There exist a fixed outer ball \(D\), a fixed closed ball \(V\Subset D\) of positive radius, and original bounded smooth solids \(\bar B_j\subset D\), all with connected material, complete smooth connected one-sided wall and connected own exterior, such that, for \(W_j=D\setminus\bar B_j\),
\[
 V\Subset W_j,\qquad
 \lambda_1(W_j)<\lambda_2(W_j)=\lambda_3(W_j)=k^2<\lambda_4(W_j).
\]
The two strict spectral gaps stay bounded below along the sequence. Let \(P_j\) be the real \(L^2(W_j)\)-orthogonal projection onto this doublet. For some \(c>0\),
\[
 \inf_{\alpha\in\mathbb R}
 \big\|P_j\,{\rm Re}(e^{-i\alpha}U_{B_j})\big\|_{L^2(W_j)}
                         \ge c                                                 \tag{1}
\]
for every \(j\). The actual complete far fields converge to the nonzero ball column in every \(C^a(S^2)\) at this one frequency. The difference is nonzero for every member. More precisely, there are \(\epsilon_j\downarrow0\) measuring two opening radii with \(\|F_{B_j}-F_D\|_{C^a}=o(\epsilon_j^3)\) for each fixed \(a\).

There is a fixed smooth inner core \(C\Subset D\). After zero extension the physical totals converge in \(H^1\) on each fixed enclosing ball to the field equal to the true sphere total outside \(D\), to one nonzero complex eigenfunction \(\phi\) in \(\Omega=D\setminus\bar C\), and to zero on \(C\). The real and imaginary parts of \(\phi\) form a real basis of the limiting doublet. Thus an approximation to the complete angular data with a nonvanishing private volume and a uniformly excited doublet can occur for genuine original bodies at the exact prescribed frequency. The limiting exterior and interior fields have zero trace at the outer sphere and in general have different normal derivatives there.

## Proof

Rotate coordinates so the axis of rotation is \(d\). Start with a fixed sphere and a small concentric spherical hole. Under shrinking of the hole to its center, the shell Dirichlet resolvents at \(-1\) converge in zero-extended \(L^2\) operator norm to the solid ball Dirichlet resolvent. Indeed weak energy limits lie in \(H^1_0\) of the ball, compact tests avoiding the capacity-zero center are dense, and weakly converging right sides give strongly converging solutions by Rellich compactness and recovery testing. In the solid ball the first excited Dirichlet level is the isolated orbital degree-one triple (spherical Bessel separation, with the first \(j_1\) zero between \(\pi\) and \(2\pi\) and increasing first eigenvalues in orbital degree). For a sufficiently small *positive* hole the same cluster is a triple of degree one by rotational equivariance and convergence of the isolated projection; there is precisely one lower eigenvalue. Equivalently each mode has the form \(u(r)\omega_i\); its normal traces on either sphere are a fixed nonzero multiple of \(\omega_i\), by radial ODE uniqueness.

Deform the inner spherical wall outward with normal velocity \((\omega\cdot d)^2\), keeping the outer sphere fixed. This is an analytic axisymmetric perturbation. On the triple its first Hadamard matrix is a positive common multiple of \(\int_{S^2}(\omega\cdot d)^2\omega_i\omega_l\,dS\) (increasing the hole shrinks the shell). The axial diagonal is three times either transverse diagonal and the off-diagonals vanish. For a small positive deformation there is a lower transverse doublet and a higher axial simple level in the cluster. Rotational equivariance keeps the transverse double equal: the projected transverse representation is the real irreducible weight-one plane and a commuting self-adjoint real matrix there is scalar. The first-order splitting gives strict gaps; no external level enters by the initial spectral gaps. Now scale both bodies so the transverse level is exactly the prescribed \(k^2\). Denote them by \(C,D\); the latter is a fixed ball centered at zero and \(C\) contains an open ball around zero. Let \(\phi_1,\phi_2\) be a real orthonormal transverse basis in \(\Omega\) and \(q_l=\partial_\nu\phi_l\) on \(\Gamma=\partial D\). The normal is solid-outward on \(\Gamma\). Write \(g=\partial_\nu U_D(k,d)\) there.

Choose two distinct centers \(y_1,y_2\in\Gamma\) such that both real matrices
\[
     Q=(q_l(y_i))_{i,l=1}^2,\qquad
     G=(\,{\rm Re}\,g(y_i),\,{\rm Im}\,g(y_i)\,)_{i=1,2}
\]
are invertible. Each pair of real functions is independent on every nonempty wall patch: for \(q_l\) a relation would give vanishing Cauchy data of a nonzero eigenfunction, while for \(g\) it would make one physical phase vanish in the whole exterior, contrary to its nondecaying plane part and outgoing remainder. The latter contradiction follows for example along sequences with \(kd\cdot x\) taking two distinct phases. First choose \(y_1\) where neither vector vanishes; the complements of their common-zero sets are dense open. The loci of proportionality to those two fixed nonzero vectors have empty interior by the same linear-independence argument. A point outside their union (each is closed) gives \(y_2\).

Delete two relatively open geodesic disks of radius \(\epsilon\) at these centers from \(\Gamma\), leaving the compact screen \(S_\epsilon\), and set \(K_\epsilon=\bar C\cup S_\epsilon\). The connected-fluid hard problem for this compact carrier is unique. The exact-frequency small-window theorem proved in the appendix, with two openings and two eigenmodes, gives
\[
 F_{K_\epsilon}-F_D=o(\epsilon^3)\ \text{in every fixed }C^a,\qquad
 U_{K_\epsilon}|_{\Omega}\longrightarrow
             \phi=\sum_l [Q^{-1}(g(y_i))_i]_l\,\phi_l
                            \quad\text{in }H^1(\Omega).                        \tag{2}
\]
In that theorem the interface trace tends to zero in \(H^{1/2}(\Gamma)\); the zero-mode-orthogonal interior solution is bounded in \(H^1\) by this trace, and the exterior correction is its outgoing Poisson extension tending to zero locally in exterior \(H^1\). Thus (2) is strong energy convergence on both sides and also after gluing, since the traces agree and the wall has zero volume. The two real coefficient columns are \(Q^{-1}G\), so the real and imaginary parts of \(\phi\) are independent with a strictly positive smaller Gram eigenvalue.

We now enforce the exact spectral condition on the *actual smooth approximating bodies*. It is important here that the comparison wall \(\partial D\) is fixed and that before thickening, \(S_\epsilon\) lies exactly on it. Independently of the apertures, \(H^1_0(D\setminus\bar C)\) already imposes zero trace on the whole sphere. Vary only the core \(C=C(0)\) by three smooth parameters \(s\) near zero, using diffeomorphisms supported near its wall, away from \(V\) and the outer sphere; here choose any sufficiently small closed ball \(V\Subset\Omega\) away from the later connector. The doublet matrix of \(D\setminus\bar C(s)\), relative to \(k^2I\), is locally a real coordinate system to first order. Indeed the inner-wall products of conormal traces of the two real modes are linearly independent as a set of three test functions. On a patch with a nonzero first conormal a nontrivial quadratic relation would force their ratio to take finitely many real values and hence be constant on a subpatch, contradicting Cauchy uniqueness. Three test velocities therefore span the real symmetric Hadamard matrices (with positive sign on the inner wall). Use a smooth pulled-back Riesz frame near zero and change the parameters to those three matrix coordinates. In the ambient \(L^2(D)\) frame obtained by projecting the two fixed basis vectors and Gram orthonormalizing, the matrix is \(s+o(|s|)\) in symmetric coordinates: the two frames differ by an orthogonal matrix tending to identity at zero. The spectral cluster stays uniformly isolated from all other eigenvalues near zero.

For each *fixed* sufficiently small \(\epsilon\) thicken \(S_\epsilon\) into a smooth compact body lying strictly inside \(D\), and connect it to the core by one thin smooth material tube along an arc in \(\bar\Omega\) missing \(V\), ending away from the openings. More explicitly take the surface with smooth rim slightly inside by a radial displacement \(3t\); thicken by a two-sided thickness \(<2t\), and round the edges within \(O(t)\) of the rim. Retain at least a parallel inward copy over every compact subset of the relative interior of \(S_\epsilon\) for all small \(t\). A rounded thickening of this connected orientable surface with two boundary circles is a solid with connected smooth boundary. The small tube attaches to the core and the thickening at one disk each, retaining both and smoothing only near its endpoints. It joins two different components, preserving connectedness of the whole resulting wall. By separation for a compact connected smooth embedded closed wall the own exterior of the bounded material is connected. The material is connected and one-sided. The full thickened object \(B_{\epsilon,t}(s)\Subset D\) can be defined by applying the core diffeomorphisms to the construction at \(s=0\). They fix the screen, the outer wall, \(V\), and all far measurements. Require the connector and its small neighborhoods to miss \(V\) for all small parameters.

Two limits for \(t\downarrow0\) at fixed \(\epsilon\) have different Dirichlet spaces. We detail them to keep the open cavity and the genuine comparison eigenproblem distinct. Allow \(s\to s_*\) in a compact small neighborhood; pulling back the smooth convergent diffeomorphisms reduces recovery tests and supports to fixed charts.

* For the Dirichlet shell \(D\setminus\bar B_{\epsilon,t}(s)\), any bounded-energy weak limit after zero extension belongs to \(H^1_0(D\setminus\bar C(s_*))\), by zero trace on the fixed outer sphere and zero extension on the smooth limiting core. Recovery follows by smooth tests compactly supported in that shell: they miss the peripheral sheet for small \(t\) and can be cut off near the one-dimensional connecting arc at arbitrarily small \(H^1\) cost. A smooth finite arc in dimension three has zero capacity, as a transverse logarithmic cutoff costs \(O(1/|\log t|)\) energy and end balls have vanishing capacity. The coercive resolvents at \(-1\) thus converge in zero-extended \(L^2(D)\) operator norm, by testing, compact embedding and weakly converging right sides as above. The projected and orthonormalized doublet frames and their symmetric cluster matrices converge; use functional calculus of the compact resolvent on the isolated cluster. Sequential convergence makes the matrix convergence uniform on the compact parameter neighborhood.

* For the true scattering problem in a large housing with free outer trace, the limiting hard space imposes zero on \(\bar C(s_*)\cup S_\epsilon\). To check the extra trace, over each compact subpatch of the screen interior a weakly bounded \(H^1\) sequence is zero on an inward parallel sheet at distance \(O(t)\). Integrating its radial derivative in the intervening layer bounds the squared \(L^2\) trace on the fixed screen by \(O(t)\) times the gradient energy. The rim curves have zero \(H^1\) capacity, and zero trace on an open smooth hypersurface means its quasi-continuous representative vanishes quasi-everywhere there (the usual trace characterization on a local flattened patch). Conversely smooth tests vanishing in a neighborhood of the compact hard set are dense in its zero quasi-everywhere space, allowing arbitrary trace on the distant housing sphere. The arc cutoffs give recovery for the connected solids. The outgoing variational problem on the fixed housing has a uniform Gårding inequality with compact volume and outer \(L^2\) trace errors, by comparison of the outgoing DtN with the negative static DtN. The exterior of the limiting hard core and screen is connected through the two openings; its outgoing homogeneous problem is unique by Rellich and unique continuation, also in the energy space. Normalizing any purportedly unbounded sequence and testing with recovery functions would give the zero weak limit, contradicting the Gårding inequality by compactness of the error terms. The bounded physical responses converge weakly to the true limiting response and strongly in \(L^2\). They converge strongly in \(H^1\) on each fixed housing as well: subtract a recovery sequence for the limiting solution, test the variational equation against the difference, and use weak convergence, strong recovery and the compact errors in the Gårding inequality. A free outer annulus gives convergence of the far amplitudes in every fixed angular \(C^a\) norm by the exterior representation there. All these convergence assertions hold along \(s\to s_*\).

For fixed \(\epsilon\) the first limit permits exact retuning with \(s\to0\). On a small sphere \(|s|=\eta\) the limiting matrix, in its fixed projected frame, differs from \(s\) by \(o(\eta)\), uniformly as \(\eta\to0\). At fixed \(\eta\) and sufficiently small \(t\) the actual matrix differs by less than \(\eta/4\) from that limiting one. Its degree is one in the parameter ball and an interior \(s\) gives the zero matrix. Applying this for successively smaller \(\eta\) yields widths and exact roots \(s\to0\). The actual matching eigenvalue is exactly double there; all other eigenvalues converge to their respective separated limiting levels. At those roots the second limit is the physical response for \(K_\epsilon\) with the *original unperturbed core*, because \(s\to0\).

Choose \(\epsilon_j\downarrow0\) and then one of these positive widths at each \(j\) so that both spectral projections (in \(L^2(D)\)) and neighboring eigenvalues differ from their limits by \(o(1)\), the \(H^1\) error from \(U_{K_{\epsilon_j}}\) on the \(j\)-th enclosing ball is \(<1/j\), and the \(C^a\) far-field errors are \(<\epsilon_j^4\) for \(a\le j\). This sequential choice requires no uniform resolvent bound in the aperture radius. Equations (1)–(2) now follow from the strong convergence of the actual totals and projections and the strictly positive smaller Gram eigenvalue of the two limiting phases. The same choice gives convergence to the stated piecewise \(H^1\) limit.

Finally suppose infinitely many of these finite bodies had exactly the single ball column. The true ball solution continues analytically throughout \(\mathbb R^3\setminus\{0\}\) and is axisymmetric about \(d\). For example its scattered spherical series has coefficients \(-(2\ell+1)i^\ell j_\ell(kR)/h_\ell^{(1)}(kR)\) multiplying \(h_\ell^{(1)}(k|x|)P_\ell(\hat x\cdot d)\); the fixed-argument large-order asymptotics give local uniform convergence with all derivatives at every positive radius (factorial decay remains on every compact radial interval away from zero). As zero lies in each retained core, the identity of exterior fields extends over the connected whole fluid of each such body. Every compact ball in \(\Omega\) away from the limiting connector and the walls is eventually in that fluid (choose the connector fixed, as above). There the limiting \(\phi\) would equal the continued axial ball total. Real analyticity on the connected \(\Omega\) would give equality throughout. But the nonzero \(\phi\) belongs to the transverse weight-one doublet and cannot be axially invariant. Thus all sufficiently large \(j\) have a nonzero full discrepancy at the prescribed experiment. Discard finitely many terms. The ball column itself is nonzero by Rellich, since its incident plane has modulus one on the wall.


# Appendix. Complete aperture proof

# Small openings at the actual shell frequency and the single-plane test for two nested solids

## Statement

Fix the original \(k>0\), \(d\in S^2\) and the unit incident plane \(p_d=e^{ikd\cdot x}\). Let \(C\Subset D\) be any two original bounded smooth sound-soft materials with connected material, complete smooth one-sided wall and own exterior, of arbitrary topology. Use FF4, with scattered field \(e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). Write \(\Gamma=\partial D,\ \Omega=D\setminus\bar C\), and use the normal \(\nu\) from \(D\) into its exterior on \(\Gamma\). Fix a real \(L^2(\Omega)\)-orthonormal basis \(\phi_1,\ldots,\phi_m\) of the Dirichlet eigenspace at \(k^2\), allowing \(m=0\). Put \(q_l=\partial_\nu\phi_l\) on \(\Gamma\), and let \(g_e=\partial_\nu U_D(k,e)\) be the true Dirichlet conormal of \(D\) for the plane in direction \(e\).

Fix distinct \(x_i\in\Gamma\) and positive radii \(r_i\), \(1\le i\le J\), \(J\ge1\). Let \(Q_{il}=q_l(x_i)\), \(W=\operatorname{diag}(r_i^3)\), \(G_e=(g_e(x_i))_{i=1}^J\), and assume \(\operatorname{rank}Q=m\). Denote by \(P_Q\) orthogonal projection in the Hermitian inner product with weight \(W\) onto the complex range of \(Q\); for \(m=0\) set \(P_Q=0\). Excise the relatively open geodesic disks of radii \(\epsilon r_i\) centered at these points from the closed surface \(\Gamma\) and call their union \(O_\epsilon\). Take the hard compact set \(K_\epsilon=\bar C\cup(\Gamma\setminus O_\epsilon)\). For small \(\epsilon>0\) its fluid is connected. There is a universal constant \(c_*>0\), defined below independently of \(k\) and the shapes, such that
\[
 \epsilon^{-3}\big(F_{K_\epsilon}(k,d;\theta)-F_D(k,d;\theta)\big)
 \ \longrightarrow\ 
 c_* \sum_{i=1}^J r_i^3 g_{-\theta}(x_i)
       \big((I-P_Q)G_d\big)_i .                                      \tag{1}
\]
The convergence is uniform in \(d\) in each fixed \(C^a\) observation norm. The inner physical total on compact subsets of \(\Omega\) converges to the shell eigenfunction whose coefficients solve the weighted least-squares fit of \(G_d\) by \(Q\), including zero when \(m=0\). No frequency detuning is made, also at multiple resonances.

The right side of (1) is zero on any positive-area observation aperture exactly when \(G_d\in\operatorname{ran}Q\). The original comparison has the following equivalent condition at its one prescribed plane:
\[
 F_C(k,d)=F_D(k,d)
 \quad\Longleftrightarrow\quad
 \|F_{K_\epsilon}(k,d)-F_D(k,d)\|_{L^2(P)}=o(\epsilon^3)
 \text{ for every full-rank array of at most }m+1\text{ openings}       \tag{2}
\]
for any fixed measurable \(P\subset S^2\) of positive area. If the two original columns agree the auxiliary columns coincide exactly for every nonempty opening array, without a rank requirement. When they differ, \(m\) points can first be chosen independently of the incidence to identify all the shell modes, and one additional point witnesses a nonzero coefficient in (1). At \(m=0\) only the additional point is needed. When \(m>0\) and \(J=m\) with full rank, the leading discrepancy vanishes for **every** \(d\), even without any original match.

For each fixed array there also exist genuine connected, positive-volume, smooth original solids \(B_\epsilon\), with connected complete wall and own exterior, whose normalized column differences have exactly the limit (1). They may be chosen independently of \(d\) with \(\sup_d\|F_{B_\epsilon}(k,d)-F_{K_\epsilon}(k,d)\|_{L^2(S^2)}\le\epsilon^4\). Consequently (2) has the identical asymptotic test with these smooth families for its respective arrays. A supercubic small error for an insufficient set of openings is compatible with distinct original columns.

## Proof

The shell is connected. Each component can be reached from the connected inner collar of \(\Gamma\) by following paths in the own exterior of \(C\) to their first approach to the outer boundary. A nonempty opening then joins the shell and the exterior of \(D\). Hard scattering for the compact material and the remaining two-sided smooth screen is understood in the variational zero-trace space. The free-sphere outgoing formulation is Fredholm by a Gårding inequality and compact embedding. A homogeneous solution is zero in the connected fluid by Rellich and continuation, hence zero as an energy field. Equivalently the interface construction below gives the unique physical solution.

We recall the interface operators. Use \(N^+\) for the exterior outgoing Dirichlet-to-Neumann map on \(\Gamma\), in the stated material normal. In the shell use zero data on \(\partial C\). At \(k^2\), an outer trace \(w\) extends as a homogeneous interior solution precisely when \(\int_\Gamma q_l w=0\) for all \(l\). With these conditions choose its unique solution orthogonal in \(L^2\) to the eigenspace and denote its outer derivative by \(N^0 w\). Extend \(N^0\) to arbitrary traces by taking the constant term of the interior Dirichlet-to-Neumann map in the spectral parameter \(\lambda\) at \(k^2\). To see the compatibility and normalization, Green subtraction for the Dirichlet solution with trace \(w\) at \(\lambda\) gives \((\lambda-k^2)(u(\lambda),\phi_l)=\int_\Gamma wq_l\). Removing the finite-rank pole leaves the orthogonal solution on compatible data. Interior elliptic boundary factorization gives the principal symbol \(+|\xi|_\Gamma\) and the exterior map has symbol \(-|\xi|_\Gamma\). For the constant term this follows also by constructing the local elliptic Poisson parametrix holomorphically in \(\lambda\); its order-one symbol is independent of \(\lambda\). The global pole consists of smooth conormal products, and the correction to the parametrix is meromorphically smoothing. Only the outer component is under consideration, so the disjoint inner wall changes no local symbol. These are the usual smooth Helmholtz Dirichlet-to-Neumann properties; see Girouard, Karpukhin, Levitin and Polterovich, section 4, https://arxiv.org/abs/2102.06594. Set \(L=N^0-N^+\), a classical operator with scalar real positive principal symbol \(2|\xi|_\Gamma\) and smooth kernel off the diagonal.

Let \(X_\epsilon\subset H^{1/2}(\Gamma)\) be the traces zero off the openings in the zero-extension trace space, equivalently the closure of smooth tests compact in the union of the open disks. In smooth disk coordinates this is the usual zero-extension \(H^{1/2}\) space; the smooth boundary curves are polar for the ambient three-dimensional energy. The Fredholm shell compatibility uses these same interface traces. In the following the surface pairing is linear on the field and conjugate-linear on the test. The real Gårding lower bound for \(L\) is \(c\|w\|_{H^{1/2}}^2-C\|w\|_2^2\). Since \(\Gamma\) has dimension two, its \(H^{1/2}\) norm controls \(L^4\), whence \(\|w\|_2\le C\epsilon^{1/2}\|w\|_{H^{1/2}}\) on \(X_\epsilon\). The restricted form is coercive for small \(\epsilon\). Define \(S_\epsilon f\in X_\epsilon\) by
\[
 \langle L S_\epsilon f,v\rangle=\int_\Gamma f\bar v,\qquad v\in X_\epsilon.
\]
For a bounded \(f\), Hölder on a set of area \(O(\epsilon^2)\) gives
\[
 \|S_\epsilon f\|_{H^{1/2}}\le C\epsilon^{3/2}\|f\|_\infty,\qquad
 \|S_\epsilon f\|_{L^1}\le C\epsilon^3\|f\|_\infty.                  \tag{3}
\]

We give the local limit of this inverse. On the Euclidean unit disk \(B_1\subset\mathbb R^2\), let \(\psi\) be the real zero-extended \(H^{1/2}\) solution of \(2|D_y|\psi=1\) tested on \(B_1\). The homogeneous norm with Fourier multiplier \(|\xi|^{1/2}\) controls the full supported norm on this disk, so Lax–Milgram applies. Then \(c_*=\int_{B_1}\psi=\langle2|D_y|\psi,\psi\rangle>0\). For smooth functions \(f,t_1\) we have
\[
 \epsilon^{-3}\int_\Gamma t_1 S_\epsilon f
       \longrightarrow c_*\sum_i r_i^3 t_1(x_i)f(x_i).               \tag{4}
\]
To prove this, use geodesic normal coordinates based on an orthonormal frame at \(x_i\) and write \(\delta=\epsilon r_i\). Pull back \(w=S_\epsilon f\) from this disk by \(x=\exp_{x_i}(\delta y)\) and divide by \(\delta\); extend by zero on the rest of the tangent plane. Its \(H^{1/2}(\mathbb R^2)\) norm is uniformly bounded. Indeed a fixed cutoff first separates this component from the others, and its homogeneous squared norm rescales by \(\delta^{-3}\) from that of the unscaled component. Its scaled \(L^2\) norm is also controlled by this supported homogeneous norm. Test with \(\chi(\exp_{x_i}^{-1}(x)/\delta)\) for \(\chi\in C^\infty_c(B_1)\). On the same disk the surface adjoint acting on the test equals
\(\delta^{-1}(2|D_y|\chi)(y)+O_\chi(1)\) uniformly. In the local Fourier formula the order-one symbol differs from its value at the chart center by \(O(\delta)|\xi|\), and its order-zero remainder contributes \(O(1)\) because the Fourier transform of \(\chi\) is rapidly decreasing. The smooth kernel on each other disk gives \(O_\chi(\delta^2)\) there. Chart Jacobians converge uniformly to one. Using (3), dividing the weak equation by \(\delta^2\), and passing to a weak subsequence thus gives \(2|D_y|\tilde w=f(x_i)\) on \(B_1\). The weak limit stays in the closed zero-extension disk space, so it equals \(f(x_i)\psi\). This gives (4) by testing the resulting mass, with the bilinear product as displayed. The bounds (3) and the weak limit proof also give uniform convergence in (4) for \(f,t_1\) in fixed compact subsets of \(C(\Gamma)\), by approximation or finite nets. Smooth angular derivatives of \(g_{-\theta}\) range over compact sets of smooth functions.

Let \(w_\epsilon\) be the full interface trace. Its exterior solution is \(U_D+P^+w_\epsilon\), where \(P^+\) is the outgoing exterior Poisson operator. Its shell solution is the orthogonal Dirichlet extension of \(w_\epsilon\) plus \(\sum_l a_l^\epsilon\phi_l\). Matching the two conormals on the openings and imposing all compatibility conditions give exactly
\[
 w_\epsilon=S_\epsilon\big(g_d-\textstyle\sum_l a_l^\epsilon q_l\big),
 \qquad \int_\Gamma q_l w_\epsilon=0 .
\]
Conversely these equations give a global weak physical solution by Green's formula and the common trace. The matrix of the coefficient system has entries \(\int q_jS_\epsilon q_l\); after division by \(\epsilon^3\) it tends by (4) to \(c_*Q^TWQ\). The right side tends after the same division to \(c_*Q^T W G_d\). Full column rank gives uniform boundedness and convergence of \(a^\epsilon\) to the least-squares coefficients, uniformly in \(d\). Formula (3) gives \(w_\epsilon\to0\) in \(H^{1/2}\); the canonical interior solution operator on the compatible subspace is bounded into \(H^1(\Omega)\). This proves the assertion about the shell limit, with smooth convergence on inner compact sets by interior elliptic estimates.

For every exterior Dirichlet trace \(w\), the FF4 of \(P^+w\) is \(\int_\Gamma g_{-\theta}w\). This is the bilinear Green identity against the physical total for the opposite observation direction; the two outgoing waves have zero mutual flux, the incident test gives the FF4 with the displayed sign. Equation (4) now proves (1), including fixed observation derivatives. The functions \(\theta\mapsto g_{-\theta}(x_i)\) are complex-linearly independent on each positive-area aperture. Indeed an alleged relation continues by real analyticity to the whole sphere. It is the far field of the exterior Dirichlet Poisson solution with boundary distribution \(\sum_i c_i\delta_{x_i}\). The identity for this distribution follows by transposition or smooth approximation, since all angular kernels are smooth on the wall. On a smooth exterior the outgoing Dirichlet Poisson operator extends to distributional boundary data with that distributional Dirichlet trace (also by the elliptic combined layer system on Sobolev spaces of arbitrary order). If its far field is zero, Rellich on a free enclosing sphere and continuation throughout the exterior give the zero solution, whose distributional trace is zero. The point masses at distinct points are independent.

The \(q_l\) are linearly independent even on an arbitrary open patch. A linear combination with zero conormal there and zero Dirichlet trace has zero Cauchy data, and continuation in the connected shell forces the mode to vanish. Hence \(m\) evaluation rows can be chosen invertibly. On those anchors there is a unique interpolant \(q_h\) to \(g_d\) from the conormal eigenspace. Exact equality for \(C,D\) is equivalent to \(q_h=g_d\) on \(\Gamma\): the restriction of a matching \(C\)-total to the shell supplies the eigenfunction, and in the converse direction gluing \(h\) to \(U_D\) across their zero trace and matching conormal gives the true \(C\)-total. In the matching case this same \(C\)-total is the hard solution for every partially screened wall since its trace vanishes on all of \(\Gamma\); uniqueness uses connected fluid. In the mismatching case select another point where the complex residual is nonzero. Its row added to the anchors violates interpolation, hence has nonzero coefficient by (1) and the independence just proved. For \(m=0\), \(g_d\) cannot vanish on the whole wall since its total has a nonzero plane, so one row suffices. For \(J=m>0\) all data vectors lie in the column space. This proves (2).

For completeness the endpoints in this test can be approached with original smooth three-dimensional bodies. Fix \(\epsilon\) first. The compact smooth surface with nonempty boundary \(S=\Gamma\setminus O_\epsilon\) is connected. Join it to \(\bar C\) by a smooth embedded arc with interior in the shell and transverse endpoints, disjoint from the rims. It has zero Newtonian capacity. Take smooth arbitrarily thin regular neighborhoods of \(S\), a small enlargement of \(\bar C\), and a thin solid tube about the arc joining them. The sheet neighborhood is a rounded thickening of a two-sided connected surface with boundary; its single boundary consists of two copies joined around the nonempty rims. One connecting 1-handle joins its boundary to the single boundary of the enlarged \(C\). By rounding with arbitrarily small outward clearance these are smooth original solids containing \(K_\epsilon\) and lying in shrinking neighborhoods of \(K_\epsilon\) union the arc. The complete boundary and material are connected, hence the unbounded fluid is the whole exterior by separation of the compact embedded boundary. This construction keeps every opening nonempty for sufficiently small neighborhood widths at the fixed \(\epsilon\).

The hard spaces converge in Mosco sense on an enclosing ball to that of \(K_\epsilon\). Weak limits vanish on \(K_\epsilon\) by containment and closedness of its hard trace space. Strong recovery uses approximation by functions missing \(K_\epsilon\) and the polar arc, followed by a diagonal choice as the widths shrink. The free-sphere variational equation then gives convergence of the far fields uniformly for all incident directions at the fixed \(k\). Indeed a normalized unbounded subsequence would have a weak homogeneous limit in the hard space, zero by connected-fluid uniqueness; compact \(L^2\) and compact outer \(L^2\) trace convergence and the spherical radiation Gårding estimate contradict unit energy. For a bounded sequence, recovered tests identify the unique limit, and smooth convergence on a free outer collar gives the far fields. Compactness of \(S^2\) treats varying directions. For each fixed \(\epsilon\) choose the width small enough to meet the displayed \(\epsilon^4\) tolerance. This gives the claimed absolute asymptotic on genuine bodies, retaining the degree of accuracy asserted in (2).



# Supporting original proof simultaneous-all-planes-generic.md

# A residual set of smooth obstacles identifiable for every frequency and every single plane direction at once

## Statement

In each smooth ambient-isotopy class of original three-dimensional CB materials there is a single residual subset \(\mathcal R\) with the following property. For every \(A\in\mathcal R\), **every** \(k>0\), **every** \(d\in S^2\), and **every** original CB competitor \(B\), equality of the full complex far field for just \(p=e^{ikd\cdot x}\) at that prescribed pair \((k,d)\) implies \(B=A\). The material, complete compact one-sided embedded wall and own exterior are connected; the allowed topology and the competitor's geometry are unrestricted. In fact \(\mathcal R\) is residual when only one arbitrarily prescribed open wall patch is allowed to move, in every sufficiently small \(C^\infty\) chart of such deformations. The residual set does not depend on \((k,d)\). In particular the set of smooth original bodies admitting a competitor at **at least one** frequency and direction is meagre in these localized charts. This does not decide its possible nonemptiness.

The full known earlier fixed-\((k,d)\) proof is smooth-generic-singletons.md. The proof below handles the uncountable parameter family by observations on four different parallel lines and an adjoint covector of a simultaneous four-point evaluation. Fixed-parameter residual sets by themselves cannot be intersected over this family.

## Proof

Use a Cartesian wall graph over a disk and let its graph displacements range in the Fréchet space of smooth real functions supported on a smaller closed disk inside that chart. Work in a small open neighborhood preserving the original embedding. At every base graph, smooth normal motions supported strictly inside the movable disk are available through an ordinary reparametrization. We use finite-dimensional straight normal graph families over each base before returning to this localized chart.

**Derivatives at four points.** For the moment fix \(k,d\) and four distinct points \(x_i\) in the true exterior of the base material. Write \(F=(U(x_i))_{i=1}^4\) for the eight-real-dimensional evaluation, using \(F\) in this proof for the point values. Write \(q=\partial_\nu U\) with material-outward normal, and \(P_i(y)=\partial_{\nu_y}G_D(x_i,y)\) for the outgoing Dirichlet Green function of the base exterior, with \((\Delta_y+k^2)G_D(x_i,y)=-\delta_{x_i}\). In straight normal graph coordinates, for any real normal control \(v\) supported in the movable open wall disk, the first and second derivatives are
\[
  DF_i[v]=-\int_\Gamma v q P_i,\qquad
  D^2 F_i[v,v]=\int_\Gamma P_i\,\{2v\Lambda(vq)+H v^2 q\}.
\]
Here \(\Lambda\) is the outgoing exterior Dirichlet-to-Neumann map, and \(H=\operatorname{div}\nu\). These identities follow by differentiating the actual zero trace on the moved wall, using \(\partial_\nu^2U=-Hq\) there, then applying the outgoing Poisson formula to the derivative fields. Dependence on the finite graph parameters, \((k,d)\) and fluid points away from the wall is smooth to every required order: pull the exterior weak problem back by a localized collar map and use smooth inversion of the uniquely solvable problem with the fixed outer sphere radiation operator (smooth in \(k>0\)), followed by interior and smooth wall regularity. Equivalently use combined-field layer equations on the smooth graphs.

Let \(l\) be a real unit covector on \(\mathbb C^4\), so that \(l(z)=\Re\sum c_i z_i\), and put \(P=\sum c_i P_i\). If \(lDF\) vanishes on all available controls, then \(\Re(qP)=0\) on the movable disk. Neither \(q\) nor \(P\) vanishes throughout an open subdisk: continuation of zero Cauchy data would contradict the genuine plane at infinity, respectively the nonzero pole at a point \(x_i\) with \(c_i\ne0\). The exterior with these finitely many points removed is connected. In a smaller disk where \(q\ne0\), write \(q=u+i v_0=r e^{i\theta}\), \(P=i b\bar q\), with smooth real \(b,\theta\) and \(r>0\). The function \(b\) cannot be constant on any open subdisk, for that would give zero Cauchy data to \(\sum c_i G_D(x_i,\cdot)-i b\,\bar U\) there, conflicting with its nonremovable pole after continuation. The argument \(\theta\) cannot be constant on an open subdisk either: a real quadrature of \(U\) would have zero Cauchy data there, vanish throughout the exterior, and conflict with the two independent real phases of the unit incident plane at infinity. Thus \(db\ne0\) and \(d\theta\ne0\) occur together somewhere, since each defines an open dense subset of the disk.

The real symmetric Hessian \(lD^2F\) has infinite algebraic rank on the real control space. Here are the symbol details to cover possible rank loss at any of the joint observations. Its curvature term vanishes on the disk just used. Polarize \(2\Re\int v\,i b\bar q\,\Lambda(vq)\). The real part \(L\) of the kernel of \(\Lambda\) is real symmetric of order one with principal symbol \(-|\xi|\); the imaginary kernel is smoothing. Indeed the outgoing and incoming maps have the same local elliptic symbol, differ by the smooth radiation term, and bilinear Green reciprocity gives symmetry. With multiplication \(M\), the symmetric operator modulo smoothing is
\[
 M_{v_0}[[M_b,L],M_u]-M_u[[M_b,L],M_{v_0}].
\]
This follows directly by expanding the two real components and taking the symmetric part. At a point in a geodesic wall frame, its order-minus-one symbol up to a fixed sign is
\[
    r^2|\xi|^{-1}\,db(\tau)\,d\theta(\tau),
\]
where \(\tau\) is a unit tangent orthogonal to \(\xi^\sharp\). This uses the second \(\xi\) derivative of the norm and \(u\,dv_0-v_0\,du=r^2d\theta\). Choose \(\tau\) for which both factors are nonzero and localize on both sides by cutoffs. A real symmetric finite-rank operator sending smooth controls to smooth functions would have smooth finite-sum kernel, by choosing a real orthonormal basis of its finite-dimensional smooth range and moving the operator to each basis vector. It cannot have this nonzero symbol. Thus the form has infinite rank. In particular, for each given integer \(M\) there are \(M\) smooth real controls, all available, on whose span its matrix is nonsingular. One can choose a nonzero-square vector and then continue in its orthogonal complement for this bilinear form, since removing finitely many dimensions leaves infinite rank. This proof works for each annihilating \(l\), even if the first differential has many missing real directions. The fixed-observation Hessian computation used here was independently checked in generic-review-01; no conclusion about an eight-dimensional evaluation is needed from that earlier result.

**A uniform avoidance property.** Fix a Cartesian axis \(e\) and four distinct rational transverse bases \(b_i\in e^\perp\) in its standard coordinates. Take \(x_i=b_i+t_i e\). The variables \(z=(k,d,t_1,\ldots,t_4)\) have dimension seven. Work initially over any compact family of such configurations at the base with \(k>0\) and all \(x_i\) staying in its exterior a positive distance from the body. Ambient parameter neighborhoods may be taken open in \((0,\infty)\times S^2\times\mathbb R^4\).

Include \(l\in S^7\) among the temporary variables. At any \((z,l)\) where \(lDF\) is nonzero, choose one control giving a nonzero evaluation. At any remaining \((z,l)\), choose \(M=15\) controls \(h_1,\ldots,h_{15}\) by the infinite-rank assertion. In a straight normal graph family with parameters \(a\) in the span of these and all subsequently chosen controls, use
\[
 J_i(a,z,l)=l\,D_aF(a,z)[h_i].
\]
At the base the fifteen-by-fifteen derivative matrix of these functions in the fifteen indicated control directions equals \(lD^2F[h_j,h_i]\) and is invertible. All the nonzero tests and minors persist on neighborhoods. Compactness in the fourteen variables \((z,l)\) permits finitely many choices. Use the span of all selected controls at once, of some finite dimension \(N\); enlarge it by available independent smooth controls if useful. Shrinking the parameter ball and the chosen neighborhoods ensures that the retained tests cover the compact configurations and their unit covectors throughout this ball. The base Hessians use the same straight normal graph in this combined parameterization. Ranks do not change on adding columns.

Where a nonsingular fifteen-row test was needed, the common zero locus of its \(J_i\) is smooth of codimension fifteen in the product of dimension \(N+14\). Its projection into the \(N\)-dimensional graph parameter space therefore has Lebesgue measure zero, using a countable smooth chart cover. Where a single nonzero test suffices, the corresponding \(l\) cannot annihilate the chosen family. Excluding the finitely many measure-zero projections precludes every annihilating covector at all configurations in the compact family. On the open subset of the product \((a,z)\) where \(D_aF\) has rank eight, \(F^{-1}(0)\) is smooth of dimension \(N+7-8=N-1\) if nonempty. Its projection into the parameters also has measure zero. Consequently arbitrarily small graph changes achieve \(F\ne0\) on the entire compact configuration family, meaning that these four fluid points are never all zeros for a single choice of \((k,d,t_1,\ldots,t_4)\) in it.

For the specified four bases and for integer \(j\ge1\) require this property when \(k\in[1/j,j]\), \(d\in S^2\), \(|t_i|\le j\), and \({\rm dist}(x_i,\bar D)\ge1/j\) at the currently tested body. This requirement is open by compactness and continuity under smooth shape convergence. It is dense by applying the preceding argument at each base to the enlarged compact with distances at least \(1/(2j)\) and choosing the deformation sufficiently small that the enlarged base compact includes all the configurations that must be tested at the new body. Empty compacts cause no difficulty. Intersect these open dense sets for the three axes, all ordered quadruples of distinct rational bases in the corresponding planes, and all integers \(j\). This is one residual set in the localized smooth shape chart.

For such a body there is **no open smooth common zero sheet in its fluid for any \(k,d\)**. Indeed at a point of a hypothetical sheet choose a Cartesian axis transverse to it, project a small graph patch to the corresponding open transverse disk, and choose four distinct rational bases in this disk. Their four sheet points are at positive distance from the wall. A sufficiently large \(j\) contains all the physical parameters, heights and distances in the relevant compact test, a contradiction.

**Comparison with all original bodies.** A further residual condition makes a fixed smaller open disk of the allowed graph have no analytic open subpatch. At each one of a countable dense set of centers exclude for each \(m\in\mathbb N\) the closed set where \(|\partial_1^n q_{\rm graph}|\le m^{n+1}n!\) at that center for all \(n\). This set has empty interior: given a neighborhood controlling through order \(s\), change one derivative of order \(n>s\) by a sufficiently large fixed multiple of \((y_1-y_{1,0})^n/n!\) times a cutoff supported in a sufficiently small disk, keeping all \(C^s\) changes arbitrarily small. An analytic subpatch would give one of the excluded bounds at a center inside it. Intersect with the preceding residual set.

Fix any \(k,d\) and any matching legal \(B\). If \(B\) has a material point outside \(\bar D\), take a path through \(G_D\) from there to infinity. Its last contact with \(\bar B\) has a whole open patch of the smooth \(B\)-wall inside \(G_D\) with its fluid side in the unbounded common exterior. Rellich equality and the true Dirichlet trace force precisely the excluded zero sheet. Thus \(B\subset D\), using regular openness. If two such nested bodies touch, the material-outward normals agree at an exposed contact (the whole \(G_D\) is the unbounded common fluid). By the historical exposed-contact theorem, full proof git blob ea6128eca8aca5a3e794922fabfc5f129869ebbc, assertions 1–2, they coincide on a whole oriented connected boundary component, hence agree by the original connected-boundary and one-sided material conditions. Otherwise \(\bar B\Subset D\). In that case the \(B\)-field is analytic through the fixed nowhere-analytic-patch disk of the \(D\)-wall and vanishes there. Its normal derivative cannot vanish on that entire disk by zero Cauchy extension and unique continuation. At a point where it is nonzero, some real quadrature has nonzero normal derivative, and its analytic implicit zero graph agrees with the \(D\)-wall on an open subdisk. This contradicts the residual disk condition. Thus \(B=D\), simultaneously for all \(k,d\).

The compact-test density uses controls in a prescribed subpatch at each base, so also applies in ordinary full smooth shape charts. Such shape spaces are second countable locally modeled by smooth graphs on compact surfaces (equivalently use separability and countable charts of smooth embeddings modulo graph reparametrization). The local residual conclusion therefore gives the claimed residual property in each full ambient-isotopy class.

# Supporting original proof smooth-generic-singletons.md

# Regular fluid zeros for a generic deformation of a prescribed wall patch

## Statement

Fix \(k>0,d\in S^2\) and the coefficient-one incident field \(p=e^{ikd\cdot x}\). For a bounded nonempty connected open sound-soft material \(D\) in \(\mathbb R^3\), assume its complete boundary is a compact connected one-sided embedded \(C^\infty\) surface and its exterior \(G_D=\mathbb R^3\setminus\bar D\) is connected. Write \(U_D=p+s_D\) for its actual Dirichlet total field, with \(s_D\) outgoing. Compare obstacles by the complete complex far field \(s_D(r\omega)=e^{ikr}F_D(\omega)/(4\pi r)+O(r^{-2})\). A competitor always satisfies all these conditions, of arbitrary topology.

At any such material choose any nonempty prescribed open patch on its wall. Inside it take a Cartesian graph chart \(z=q(y)\) over a disk in \(\mathbb R^2\), and a smaller closed disk \(K\) with nonempty interior compactly inside the graph chart. Vary \(q\) by functions in the Fréchet space \(C^\infty_K\) of smooth real functions supported in \(K\), taking any sufficiently small open chart neighborhood to keep the bodies embedded and isotopic. Outside the chart the bodies agree. The same assertions about residual sets hold in the full smooth shape space in each ambient-isotopy class.

1. For a residual subset of these materials, \(U_D:G_D\longrightarrow\mathbb C\simeq\mathbb R^2\) is transverse to zero throughout the open fluid. Thus its complex zero set is empty or a relatively closed smooth curve submanifold, and its nonzero fluid is path connected and unbounded.
2. For a residual subset of the same localized chart the resulting obstacle \(D\) is uniquely determined among **all** legal CB competitors by \(F_D\). In particular one can make the prescribed localized modification arbitrarily small in the smooth shape topology and keep the full ambient-isotopy type. The known original material itself is arbitrary. This statement concerns the generic changed material and does not decide its exceptional cases.

The geometric input to part 2 is the following established implication of the original-pair exposed-contact theorem (Pharos e069ec44db95bf21, §§2–8). If \(B,D\) are two distinct equal-data legal CB materials with \(B\subset D\), then \(\bar B\Subset D\). This implication is an explicit premise for part 2. In part 1 we use the usual outgoing exterior Dirichlet Green function, smooth shape differentiation, and the principal symbol of the exterior Dirichlet-to-Neumann operator. The actual point-source Hessian, its rank on the first-derivative kernel, and the finite-dimensional singular-parameter argument are proved below.

## Proof

### 1. A single fluid point as an observation

Fix a base body in the chart, an exterior point \(x\), and a nonempty relatively open wall disk \(\Xi\) compactly inside the movable patch. All controls \(h\) in this section are real and smooth with compact support in \(\Xi\). Use normal graphs over this base, extended to an ambient isotopy in a collar disjoint from \(x\). Smooth normal graphs supported compactly inside the interior of \(K\) are also localized graph changes in the prescribed Cartesian chart after reparametrizing. Let \(g=\partial_\nu U_D\), with \(\nu\) pointing into the fluid. Write \(P_x(y)=\partial_{\nu_y}G_D(x,y)\) for the outgoing Dirichlet Green function with \(L_yG_D(x,y)=-\delta_x\), \(L=\Delta+k^2\). The Poisson formula for outgoing fields with boundary value \(f\) is \(v(x)=\int_{\Gamma}P_x(y)f(y)\,dS_y\). It follows by bilinear Green's identity with the two outgoing far-sphere terms canceling. Near this wall \(G_D(x,\cdot)\) is smooth, zero on the wall and homogeneous. Neither \(g\) nor \(P_x\) can vanish on an open part of the wall. Zero Cauchy data imply zero in a fluid neighborhood by extending by zero across the smooth wall and using interior unique continuation, then throughout the connected fluid away from \(x\). This would contradict the unit incident term, respectively the point-source singularity. Removing one point from the connected three-dimensional fluid preserves connectivity.

In any finite-dimensional smooth family of such graphs, evaluation and its spatial derivatives are jointly smooth in parameters and in fluid points on compact sets staying away from the wall. One justification is to pull the outgoing variational problem on a large ball back by a smooth compactly supported collar diffeomorphism. The outer radiation operator is fixed, the weak form and plane load are smooth in parameters as bounded operators, and invertibility persists by the inverse-operator identity and uniqueness of the outgoing Dirichlet problem. Smooth elliptic estimates in a smaller fixed wall collar and on fluid compact sets give the differentiated boundary and point values to each finite order. For fluid points beyond the outer ball use the fixed spherical representation.

Let \(\Lambda\) be the full exterior outgoing Dirichlet-to-Neumann map. Differentiating \(U_t(y+t h(y)\nu(y))=0\) in a straight normal graph, the first Eulerian derivative \(w\) has trace \(-hg\). The second has trace \(2h\Lambda(hg)+Hh^2g\), where \(H=\operatorname{div}\nu\); here \(\partial_\nu^2U_D=-Hg\) follows by the equation and zero trace. Both derivatives are outgoing. Consequently, with \(T(h)=\partial_t U_t(x)|_0\),
\[
 T(h)=-\int_\Gamma h gP_x,\qquad
 D^2 U(x)[h,h]=\int_\Gamma P_x\{2h\Lambda(hg)+Hh^2g\}.
 \tag{1}
\]
The product \(gP_x\) is not identically zero on \(\Xi\), by the preceding open-set statements and continuity. The point-evaluation differential on the available controls has real rank at least one.

### 2. Infinite second-order rank at rank-one evaluation

Suppose \(T\) has rank one, and let \(l(z)=\operatorname{Re}(cz)\), \(c\ne0\), annihilate its range. Then \(\operatorname{Re}(cgP_x)=0\) throughout \(\Xi\). Take any disk in \(\Xi\) where \(g\ne0\), and write
\[
  g=u+iv=R e^{i\theta},\qquad cP_x=i b\bar g ,
\]
with \(b,\theta\) smooth and real in a sufficiently small disk. Neither \(b\) nor \(\theta\) is constant on any open subdisk. Constancy of \(b=b_0\) would give zero Cauchy data there to \(cG_D(x,\cdot)-i b_0\overline{U_D}\), in conflict with its nonremovable singularity at \(x\). Constancy of \(\theta=\theta_0\) would give zero Cauchy data to the real solution \(\operatorname{Im}(e^{-i\theta_0}U_D)\), whereas the fixed unit plane has both nonvanishing real phases at suitable points going to infinity and the scattered field decays. The sets \(db\ne0\) and \(d\theta\ne0\) are therefore both open dense in this disk and meet.

For controls in this disk the curvature term in (1) pairs to zero under \(l\). The remaining real symmetric quadratic form is
\[
  l(D^2 U(x)[h,h])=2\operatorname{Re}\int h\,i b\bar g\,\Lambda(hg).
 \tag{2}
\]
We verify that its polarized operator has infinite rank on real test functions. Write \(\Lambda=R_0+iI_0\) for its real and imaginary kernel parts. Bilinear Green symmetry makes these operators real symmetric. The exterior Helmholtz DtN on a smooth wall is classical of order one, with principal symbol \(-|\xi|\) for the indicated normal. The imaginary part is smoothing: the incoming conjugate DtN and outgoing DtN have the same full local symbol since the local elliptic construction uses the same real equation; equivalently the imaginary boundary flux factors through the smooth boundary-to-far-field operator and its adjoint by the outgoing Green identity. The leading symbol follows by flattening, where the decaying elliptic mode has normal factor \(e^{-|\xi|t}\). The global radiation correction stays in (2).

Denote multiplication by \(M\). Modulo the terms containing the smoothing \(I_0\), direct expansion and symmetrization of (2) gives
\[
 M_v[M_b,R_0]M_u-M_u[M_b,R_0]M_v
 =M_v[[M_b,R_0],M_u]-M_u[[M_b,R_0],M_v].
 \tag{3}
\]
This retains the diagonal of the operator. The principal commutator symbol of \([A,M_f]\) is \(i^{-1}\partial_\xi a\cdot df\) when \(a\) is the leading symbol of \(A\). In a geodesic frame the order-minus-one symbol of (3) is
\[
 \frac{R^2}{|\xi|}\,db(\tau)\,d\theta(\tau),
 \tag{4}
\]
where \(\tau\) is a unit tangent vector perpendicular to \(\xi^\sharp\). This uses \(u\,dv-v\,du=R^2d\theta\) and \(\partial^2_\xi|\xi|=(I-\widehat\xi\otimes\widehat\xi)/|\xi|\). The two-dimensional tangent plane lets us choose \(\tau\) nonorthogonal to both nonzero gradients, giving a nonzero symbol after inserting a smooth cutoff around that point on both sides. These are the same local commutator identities as C067(E), now with the true point-source adjoint; no boundary \(L^2\) observation is identified with a delta distribution.

A properly localized symmetric pseudodifferential operator with the nonzero symbol (4) cannot have finite rank on smooth real test functions: finite rank would make its image spanned by smooth functions, and symmetry then gives a smooth finite-sum kernel (choose a real \(L^2\)-orthonormal basis of its image and move the operator to each basis vector). Such an operator has zero principal symbol. The same conclusion holds for the bilinear form restricted to \(\ker T\), since deleting a finite-codimension subspace can lower the algebraic rank by at most twice that codimension (choose a finite-dimensional complement and split into four blocks). In particular choose \(h_0\) with \(T(h_0)\ne0\) and four real controls \(h_1,\ldots,h_4\in\ker T\) for which the symmetric matrix \(l(D^2U(x)[h_i,h_j])_{i,j=1}^4\) is nonsingular. A symmetric form of infinite rank admits such a restriction by taking a vector of nonzero square and iterating on its orthogonal complement. All five controls can be localized within \(\Xi\), with \(h_1,\ldots,h_4\) in the smaller disk just used.

### 3. Removing deficient evaluation at every fluid point on a compact set

Consider any compact \(C\Subset G_D\). For \(x\in C\) with \(U_D(x)\ne0\), nearby evaluations stay nonzero. At a zero where \(T\) has rank two, choose two available controls with independent outputs; they retain this rank near the base point. At any other zero use the five controls of §2. Take real linear coordinates \((F_1,F_2)\) on the complex value with \(F_2=l(U)\), so that \(\partial_0 F_1\ne0\) and \(\partial_0F_2=0\) at the base. Here \(\partial_i\) denotes differentiation in the fixed graph direction \(h_i\). Define four real functions of graph parameters and the fluid point by
\[
  J_i=\partial_0F_1\,\partial_iF_2-\partial_0F_2\,\partial_iF_1,
  \qquad 1\le i\le4 .
 \tag{5}
\]
At the base all the \(\partial_iF_a\) with \(i\ge1\) vanish. Thus \((\partial_j J_i)_{i,j=1}^4=(\partial_0F_1)(l(D^2U[h_j,h_i]))_{i,j=1}^4\) is invertible. In particular the four \(J_i\) have independent parameter differentials in a neighborhood. Additional control parameters do not change these nonzero base minors.

Choose finitely many such spatial neighborhoods covering \(C\), retaining the indicated nonvanishing tests at parameter zero after shrinking to smaller neighborhoods with compact closures. Use a single finite-dimensional normal graph family with control space the span of all their directions (directional derivatives in fixed vectors suffice even if different neighborhoods selected dependent vectors). By continuity there is a parameter ball about zero where the corresponding nonvanishing and minor conditions persist on each smaller neighborhood. Denote its dimension by \(N\). If no controls were needed \(U_D\) is already nonzero throughout a neighborhood of \(C\).

In any neighborhood of the rank-one type the locus \(J_1=\cdots=J_4=0\) is smooth of codimension four in the product of the parameter ball and the three-dimensional fluid neighborhood. Its projection has Lebesgue measure zero in \(\mathbb R^N\) because its dimension is \(N-1\). A countable atlas of the locus suffices, with smooth projection on each chart. Whenever the parameter differential of \(U\) fails to have full real rank there, all four determinants must vanish. In the rank-two neighborhoods this rank failure is absent. On the open product subset where the evaluation parameter differential has rank two, \(U^{-1}(0)\) is a smooth manifold of dimension \(N+1\). Sard's theorem for its projection to parameters says that for almost every parameter the spatial evaluation is transverse to zero wherever the pair lies in this subset. Indeed regularity of the projection is equivalent to surjectivity of the spatial differential on this zero locus, as follows from the tangent equation \(D_tU\,\dot t+D_xU\,\dot x=0\). We can exclude the finitely many null sets from (5) and this Sard null set simultaneously. Arbitrarily small real graph parameters therefore achieve fluid transversality on \(C\). Evaluations refer to the actual fields for those complete bodies at the same incident plane.

### 4. Exhaustion, the wall germ, and the full comparison

For integer \(j\ge1\) require transversality on the compact set of points \(|x|\le j\) whose distance from the closed material is at least \(1/j\). This is an open requirement on smooth shapes: for a sequence converging to a good shape, any bad points have a subsequence converging to one in its indicated compact set, and fields and first spatial derivatives converge there. Density follows by §3 on the enlarged compact \(\{|x|\le j+1,\ \operatorname{dist}(x,\bar D)\ge1/(2j)\}\) at each base shape, and sufficiently small graphs so the enlarged set contains the required new compact. Each base has room for an arbitrary subdisk of controls in the prescribed movable patch. Thus the intersection of these open dense sets is residual. The Fréchet space \(C^\infty_K\) and its open subsets are Baire. The same open-density proof works in the full shape topology; its local normal-graph charts are Baire. Every exterior point belongs to one of the compact sets. The resulting zero set is relatively closed, smooth of codimension two or empty. Two points in its complement in the connected exterior can be joined by a compact smooth path perturbed relative to neighborhoods of its endpoints to be transverse to the zero set. The path then misses it by dimension. The plane normalization ensures nonzero fluid all the way to infinity.

Independently, on a fixed smaller disk compactly in \(\operatorname{int}K\), a residual set of graph functions has no analytic subpatch there. In Cartesian graph coordinates take a countable dense set of centers. For each center exclude all sets, indexed by positive integers \(m\), on which
\[
    |\partial_1^n q_{\rm actual}(\text{center})|\le m^{\,n+1}n!
       \quad\text{for all }n\ge0 .
\]
Each set is closed with empty interior. Given a neighborhood controlling finitely many derivatives through \(s\), choose \(n>s\), and add a bump \(A(y_1-y_{1,0})^n/n!\) times a cutoff equal to one near the center, supported on a sufficiently small disk. First choose \(A\) large enough to violate the \(n\)-th bound; by shrinking its support, the \(C^s\) change is then arbitrarily small. An analytic germ satisfies one of the bounds, so no open analytic subpatch survives on the chosen disk. In the full shape space the same local chart property gives a residual set with at least one such disk: the shape space is second countable (parametrize compact surfaces by smooth embeddings, with countably many surface types and local graph charts), hence it suffices to take a countable chart cover. The property of an analytic subpatch is independent of the graph coordinates since the graph projection is a local analytic linear projection in the ambient space.

Intersect this residual set with part 1. For any equal-data mate \(B\) let \(E\) be the unbounded common-fluid component. Rellich and unique continuation give \(U_B=U_D\) on \(E\). Every point of \(\partial E\) in \(G_D\) lies on \(\partial B\): it is approached from the common fluid and cannot belong to the open common fluid itself, where a small connected ball meeting \(E\) would lie in \(E\). Hence \(U_D=0\) on \(\partial E\cap G_D\). The connected set \(\{U_D\ne0\}\cap G_D\) meets \(E\) near infinity and cannot cross that boundary. If \(B\) contained any point of \(G_D\), its open intersection with \(G_D\) would contain a point where \(U_D\ne0\), which is impossible. Thus \(B\subset\bar D\) and indeed \(B\subset D\) by one-sided regular openness. The exposed-contact input now gives either equality or \(\bar B\Subset D\). In the latter case \(U_B\) is analytic on both sides of the chosen disk of \(\partial D\), and vanishes on the disk by equality in \(G_D\). Its normal derivative cannot vanish throughout the disk, by the same zero-Cauchy argument as in §1. At a nonzero normal derivative, a real or imaginary component has nonzero gradient and its analytic zero hypersurface agrees locally with the smooth disk, by the implicit function theorem. This contradicts the selected absence of an analytic subpatch. The competitor is therefore \(D\).

The argument permits changes in the datum along the local perturbation. It neither supplies a mate for an exceptional shape nor proves that an exceptional shape cannot have one.


# Supporting original proof 27_Pharos_original_NX_full.md

---
fact_id: e069ec44db95bf21
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2b
predecessors: [2c98210dc59fde04, 4cd51a75ed22d09d]
glossary_introduces: {}
external_refs: [{"key": "C033_COMPLETE", "authors": [], "title": "Complete carrying exposed-contact dependency: Exposed component rigidity for the original physical pair", "arxiv": null, "year": 2026, "cited_for": "Accumulating-open-set tangent-sheet argument; same/opposite exposed tangency, common-wall propagation, compact exposed transverse circles and rational constant angle. Finite boundary order is taken instead from accepted 2c98210dc59fde04.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried file.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C033_COMPLETE", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md", "repository": "ddd99-debug/single-far-field-root", "sha256": "afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c", "source_status": "Historical proof source only; required argument reconstructed, not an accepted predecessor.", "theorem_id": "Selected assertions 1--3; proof Lemmas A--E"}, {"key": "C044_ORIGINAL_COMPONENTS", "authors": [], "title": "Actual component recombination and nested-pair reduction; New topology, whole-field construction and source proof", "arxiv": null, "year": 2026, "cited_for": "Complete exposed-boundary exhaustion and actual-field disjoint contradiction. Current proof specializes directly to connected original boundaries/materials and proves original-pair strict nesting without constructing replacements.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried files.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C044", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/", "proof_file": "N.md", "proof_sha256": "bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6", "repository": "ddd99-debug/single-far-field-root", "source_status": "Historical proof source only; direct original-CB proof supplied, no hybrid theorem imported.", "statement_file": "S.md", "statement_sha256": "f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7", "theorem_id": "S.md(A),(B),(D); N.md Sections 2--4 and 6"}]
---

## statement
# Complete exposed-contact and N/X entrance for the original CB pair

Fix a real number k>0 and a unit vector d in R^3 before choosing any obstacles, and set p(x)=exp(ik d dot x), with coefficient exactly one. For j=1,2 let D_j be a nonempty bounded open subset of R^3 with path-connected material, complete connected compact embedded one-sided C-infinity boundary Gamma_j=boundary(D_j), and connected own exterior G_j=R^3 minus closure(D_j). Here one-sided means that near every boundary point the material and its exterior occupy the two sides of one smooth embedded graph. No restriction on handles or genus is imposed.

Let U_j=p+s_j be the actual sound-soft total field on its complete own exterior: U_j is locally H^1 up to Gamma_j, (Delta+k^2)U_j=0 in G_j, U_j=0 on all of Gamma_j, and s_j is outgoing. Use the full complex far-field normalization
    s_j(r omega)=exp(ikr)F_j(omega)/(4 pi r)+O(r^-2)
for omega in the unit sphere, and assume F_1(omega)=F_2(omega) for every omega. Let nu_j be the unit normal from D_j into G_j and let q_j=partial_nu_j U_j be the actual fluid-side normal source.

Let E be the unbounded connected component of G_1 intersect G_2. Define
    B=Gamma_1 intersect Gamma_2 intersect boundary(E),
    T={x in B: nu_1(x) cross nu_2(x) is nonzero}.
Define C to be the set of x in B for which a neighborhood has coincident original walls, coincident material sides, and a common local exterior half-neighborhood contained in E.

The following conclusions hold.

1. U_1=U_2 on E. The exposed intersection is the disjoint union B=C union T. An exposed contact with nu_1=nu_2 belongs to C; an exposed contact with nu_1=-nu_2 is impossible. The set C is relatively open and closed in each complete Gamma_j, so its common patches propagate to complete connected boundary components of both obstacles. In this CB class C nonempty implies D_1=D_2. Consequently a distinct original pair has C empty and B=T.

2. T is a compact smooth embedded one-dimensional manifold without boundary, possibly empty. It is therefore a finite disjoint union of smooth embedded circles. For each connected circle K in T, the angle
    theta_K=arccos(nu_1 dot nu_2)
is constant on K and belongs to pi Q intersect (0,pi). The opening of the tangent common-fluid wedge is
    alpha_K=pi-theta_K,
so alpha_K/pi is also rational and lies in (0,1). The two exclusive-fluid tangent sectors each have opening theta_K, while the common-material tangent sector has opening alpha_K.

More precisely, at every x in T there is a smooth local coordinate box V with coordinates (a,b,t), where Gamma_1={a=0}, Gamma_2={b=0}, G_1={a>0}, and G_2={b>0} inside V. The whole local common-fluid quadrant {a>0,b>0} is contained in E. Hence the two actual fields glue to a smooth Helmholtz solution on V intersect (G_1 union G_2), and for every Cartesian multiindex beta their complete actual one-sided boundary derivatives satisfy
    partial^beta U_1(x)=partial^beta U_2(x).
In particular grad U_1(x)=grad U_2(x)=0 and q_1(x)=q_2(x)=0. These assertions hold all along every circle. A sufficiently small neighborhood of each whole circle can be chosen so that all its common-fluid points lie in E.

3. The original materials intersect: D_1 intersect D_2 is nonempty. If D_1 and D_2 are distinct, exactly one of the following alternatives holds.

(N) T is empty and, after exchanging the original labels if necessary,
    closure(D_-) is compactly contained in D_+.
Here D_- and D_+ are exactly D_1 and D_2 in some order; no union, intersection, filled obstacle, hybrid, or replacement pair occurs. In this case E=G_+ and the original whole boundaries are disjoint.

(X) T is nonempty and is the finite collection of exposed constant-rational-angle circles described in part 2, with exactly its actual-domain and jet conclusions.

For avoidance of an unintended domain extension, all identifications of the two actual fields are confined to E and the stated local overlaps already proved to lie in E. No equality of U_1 and U_2 on a hidden bounded component of G_1 intersect G_2 is asserted. There is no assertion that hidden intersections are transverse or have finitely many components. No PDE field is assigned to common material; smooth extensions used for finite Taylor arguments are not Helmholtz continuations through material. Neither alternative (N) nor (X) is excluded here. No orthogonal circle, analytic wall, Taylor convergence, absence of resonance, extra illumination, or CB/SC uniqueness is concluded.

## proof
# Proof of the complete original-pair entrance

## 0. Exact dependencies and proof sources

The mathematical predecessors are the accepted native facts
    2c98210dc59fde04
and
    4cd51a75ed22d09d.
Only their following exact portions are used.

Fact 2c98210dc59fde04, part 1 and its opening hypotheses, supplies smoothness of each actual field up to its own complete smooth wall and finite full boundary order at every wall point for every real field Im(exp(-i vartheta)U_j), for each real constant vartheta. Taking vartheta=-pi/2 gives finite order for Re U_j. It imposes no material or boundary connectedness, so the present CB obstacles satisfy its assumptions. We do not redo its boundary-frequency proof or assume that an arbitrarily selected low-order coefficient is nonflat.

Fact 4cd51a75ed22d09d, part 1, supplies U_1=U_2 on the unbounded common-fluid component E for the present same fixed coefficient-one plane and complete FF4 data. Its hypotheses allow the current smooth CB pair. No equality on a hidden component, zero-extension H^2 assertion, or source deletion is taken from it.

The proof technique for exposed contact is from the historical source
C033_COMPLETE, "Complete carrying exposed-contact dependency / Exposed component rigidity for the original physical pair", at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md,
fixed repository commit 5afeef3da02a27edf671e3b35f90083fd504ec03,
SHA256 afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c.
Its selected assertions 1--3 state: for the same complete sound-soft data, exposed equal-normal contact is local same-side common wall, exposed opposite-normal contact is impossible, common exposed patches propagate to complete boundary components, and the remaining exposed intersection is a finite union of constant-rational-angle transverse circles. Its proof Lemmas A--E are reconstructed in Sections 2--5 below. The source itself and its historical verdict are not premises.

The topology and disjoint-field mechanism were read in historical source C044, "Actual component recombination and nested-pair reduction" (S.md), and "New topology, whole-field construction and source proof" (N.md), at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/.
Both are at the same fixed commit. Their SHA256 values are respectively
f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7
and
bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6.
The precise source assertion used as a guide is C044(A): if T is empty, the union of a general original pair is exhausted by finitely many separated complete outer original material components, and each other original component lies strictly inside one of them or is that same component. C044(B),(D) then exclude disjoint original materials by actual-field gluing. For the present CB hypotheses Sections 6--8 give a direct proof on the original pair. No general component-recombination theorem, newly constructed obstacle, or unverified source assertion is invoked as a black box.

All other steps are proved in this proof. No external published theorem is used to import a missing contact, nesting, or uniqueness assertion.

## 1. Elementary domain facts and the finite Taylor input

Put Omega=G_1 intersect G_2. Since the obstacles are bounded, Omega contains the exterior of some ball, a connected set. Every unbounded component of Omega meets that set, so E is its unique unbounded component. Components of an open subset of R^3 are open: a small ball about any of their points stays in the open set and in the same component. In particular E is open, nonempty, and proper. It is proper because it misses the nonempty open D_1. Thus boundary(E) is nonempty; otherwise E would be both open and closed in connected R^3.

One has
    boundary(E) subset Gamma_1 union Gamma_2.                 (1)
Indeed, a point off both walls either lies inside at least one open material, and then cannot be approached by E, or lies in Omega. In the latter case a connected small ball stays in Omega; if it meets E it lies in the same component E, making its center interior to E rather than a boundary point. This proves (1). Also no point of boundary(E) lies in the interior of either material.

A finite smooth extension across an own wall will be used only to compute Taylor polynomials. Here is an explicit construction adequate for every occurrence. Flatten the graph z=f(s), s in R^2, by t=z-f(s). For a function v(s,t) smooth for t>=0, and a fixed nonnegative integer M, choose real coefficients c_1,...,c_(M+1) satisfying
    sum_(ell=1)^(M+1) c_ell (-ell)^r=1,  0<=r<=M.
The coefficient matrix is a Vandermonde matrix on the distinct numbers -1,...,-(M+1), so it is invertible. For t<0 sufficiently small set
    v_ext(s,t)=sum_(ell=1)^(M+1)c_ell v(s,-ell t);
for t>=0 retain v. The displayed equalities match all normal derivatives through order M and, after tangential differentiation, all mixed derivatives of total order at most M. Thus this is a C^M extension on a smaller chart. It need not satisfy any PDE at t<0.

For u=Re U_j and a wall point translated to 0, fact 2c98210dc59fde04 supplies a least degree m>=1 with nonzero full Taylor term P_m. Choose the preceding finite extension with M>=m+1 when needed. The lower Taylor terms are zero, and differentiating the actual equation on the true side and taking boundary limits yields
    Delta P_m=0.                                            (2)
For m>=2 this follows by equating degree m-2 in Delta u+k^2u=0; for m=1 it holds for every linear polynomial. If the wall has tangent plane z=0 at 0, substitution of a smooth wall parametrization into the zero trace gives
    P_m(s,0)=0.                                             (3)
Only the finite jet is involved in (2),(3).

## 2. The accumulating-open-set tangent-sheet argument

We prove the local assertion needed for both tangencies. Let u be Re U_j in a graph chart with true fluid side z>f(s), zero trace on z=f(s), and let the contact point be (s,z)=(0,0). Let g be another smooth graph with
    f(0)=g(0)=0, Df(0)=Dg(0)=0.
There is no open set A in the s-disk, with 0 in its closure, such that
    g(s)>f(s),  u(s,g(s))=0  for every s in A.                (4)

To prove this, take the finite least degree m from Section 1 and a C^(m+1) extension u_ext. Define on a small full s-disk
    H(s)=integral_0^1 partial_z u_ext(s,f(s)+t(g(s)-f(s))) dt.
For s in A, the whole vertical segment from f(s) to g(s) is on the true solution side or its wall. The fundamental theorem of calculus gives
    (g(s)-f(s)) H(s)=u(s,g(s))-u(s,f(s))=0.
Its positive prefactor gives H=0 on the open set A. Consequently every derivative of H of order at most m-1 is zero on A and, by continuity and accumulation at 0, is zero at 0.

Since f(s),g(s)=O(|s|^2), the homogeneous term of degree m-1 of H is exactly
    partial_z P_m(s,0).                                     (5)
For detail, the derivative of the degree-m field term has degree m-1; its terms containing z acquire strictly higher s degree after substituting z=f+t(g-f)=O(|s|^2). Every higher field term contributes degree at least m, and every lower field term is zero. This proves (5), including m=1. Hence partial_z P_m(s,0)=0.

A harmonic polynomial with both its value and its normal derivative zero on z=0 must be zero. To verify this directly, write P_m=sum_r z^r h_r(s), with h_r=0 beyond its degree. Equations (2),(3),(5) give h_0=h_1=0 and
    (r+2)(r+1)h_(r+2)=-Delta_s h_r
for all nonnegative r. Induction makes every h_r zero, contradicting P_m nonzero. This proves the local assertion.

In particular no cone or thickness estimate on A, no lower bound on g-f, no division by a source amplitude, and no convergence of an infinite Taylor series was used.

## 3. Parallel exposed contact and common-wall propagation

Take x in B.

If nu_1(x)=nu_2(x), translate and rotate to x=0 and these normals equal to e_3. In a sufficiently small cylinder each D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Choose the cylinder so both graphs stay below a fixed interior top height and above its bottom. Its common exterior is
    z>max(f_1(s),f_2(s)).
It is connected: raise two points to that fixed height, join them horizontally there, and descend. It meets E because x is in boundary(E), so it is wholly contained in E.

At every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1. Approach it from this common exterior. Equality on E and the complete zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, Section 2 applied to Re U_1 is a contradiction. Exchanging the two indices in this argument also excludes accumulation of {f_1>f_2}. If f_1 and f_2 differed arbitrarily close to 0, an infinite subsequence of such differences would have one of these two signs. They therefore coincide on a smaller disk. The material sides agree, and the common exterior half-chart lies in E. Thus x belongs to C.

If nu_1(x)=-nu_2(x), take nu_1(x)=e_3, and write locally
    D_1={z<f(s)}, D_2={z>g(s)},
with f,g tangent to z=0 at the origin. The local common exterior consists of fibers f(s)<z<g(s) where g>f. Let A be the projection onto the s-disk of the portion of E in a small cylinder containing these graphs between its horizontal faces. The projection of an open set is open. Since x is in boundary(E), there are points of A tending to 0. For s in A the fiber (f(s),g(s)) contains a point of E and is a connected subset of Omega, so the entire fiber lies in E. Letting z increase to g(s) and using U_2's zero trace gives U_1(s,g(s))=0. Section 2, now applied to exactly this accumulating open A and Re U_1, is a contradiction. This uses only the fibers incident to E and makes no claim about inaccessible fibers.

Every exposed intersection is now either in C or has nonparallel normals. The definitions make C and T disjoint, proving B=C union T.

By definition C is relatively open in each Gamma_j. For relative closedness in Gamma_1 take x_l in C with x_l tending to x in Gamma_1. The sets Gamma_2 and boundary(E) are closed, so x lies in B. Smoothness of the normals and nu_1(x_l)=nu_2(x_l) imply nu_1(x)=nu_2(x). The proved same-normal argument puts x in C. This establishes closedness in Gamma_1. The identical sequence argument with Gamma_2 as the containing surface establishes closedness in Gamma_2. A relatively clopen set is a union of complete connected components. In the current class both complete boundaries are connected, so C nonempty forces
    Gamma_1=Gamma_2=C.

This equality of boundaries implies equality of the obstacles under the given connected-exterior hypotheses. The connected G_1 avoids Gamma_2 and lies in the disjoint union D_2 union G_2; it meets G_2 near infinity, so G_1 is contained in G_2. Applying this argument to connected G_2 and Gamma_1 gives the reverse inclusion. One-sidedness implies closure(G_j)=G_j union Gamma_j and D_j=R^3 minus closure(G_j), so D_1=D_2. Thus a distinct pair has no exposed common patch or exposed parallel tangency.

## 4. Local exposed transverse geometry, closedness, and compactness

At x in T choose smooth local wall defining functions a,b positive on G_1,G_2 respectively. Their gradients are independent at x. Add a coordinate t whose differential is nonzero along the intersection of their tangent planes. The inverse function theorem supplies a sufficiently small rectangular coordinate box V in (a,b,t). There the two walls are a=0 and b=0, and their only intersection is the t-axis a=b=0.

The common-fluid quadrant a>0,b>0 in this box is connected. Because x is exposed, it meets E, and therefore it is wholly contained in E. Every point of the local t-axis is in its closure and outside E, so is in boundary(E). Shrinking the box retains nonparallel normals throughout its axis. Consequently T in this box is the entire smooth open axis interval. This proves the local embedded-manifold assertion, with no local boundary.

For global closedness, take any convergent sequence x_l in T. Its limit x is in the closed set Gamma_1 intersect Gamma_2 intersect boundary(E), which is bounded. If its normals remain nonparallel then x is in T. Opposite limiting normals are forbidden by Section 3. If the limiting normals agree, Section 3 gives coincident walls on a neighborhood of x, in which there are no transverse intersection points; this contradicts x_l tending to x. Thus every limit lies in T. It is closed and bounded in R^3, hence compact. This is the step that excludes accumulation through either sort of tangency and accumulation onto a common boundary component; local transversality alone would not have proved it.

For completeness, finitely many connected interval charts cover this compact manifold, and every such chart lies in a single connected component. There are therefore only finitely many components. Each is a circle: the smooth unit vector field
    V_T=(nu_1 cross nu_2)/|nu_1 cross nu_2|
is tangent and never zero. On a compact component its integral curves exist for all real times. Each orbit is open by a one-dimensional flow chart, so connectedness forces one orbit to be the whole component. A nonperiodic orbit would give a bijective local diffeomorphism from R onto the component, hence a homeomorphism, contradicting compactness. Thus the orbit has a positive period; the closed subgroup of its periods is discrete because the flow is locally injective, and is LZ for some L>0. The induced map R/(LZ) onto the component is a bijective local diffeomorphism and gives a smooth circle. The original local submanifold charts give its embedded, rather than merely immersed, inclusion.

The neighborhoods V just constructed cover every circle. The common-fluid portion of each lies in E; their union is a neighborhood of the whole circle with the same property. If a metric tubular neighborhood is desired, compactness of the circle places a sufficiently small one inside this union. No conclusion about the geometry outside these exposed neighborhoods is used.

## 5. Complete jets and the constant rational angle

On the common-fluid quadrant from Section 4, U_1=U_2. Equality of all Cartesian derivatives holds there because both are smooth solutions on open own-fluid domains. At x on the local axis take a sequence from that quadrant to x. Smoothness up to each own wall gives
    partial^beta U_1(x)=partial^beta U_2(x)
for every multiindex beta. On V intersect (G_1 union G_2) the two fields therefore glue on their open overlap to a smooth solution of the same Helmholtz equation. They are not defined by this gluing in the common material.

Their zero wall traces imply grad U_j(x)=q_j(x)nu_j(x). The two gradients coincide, and independent real normals are also linearly independent over C, forcing q_1(x)=q_2(x)=0 and the common gradient to vanish.

To analyze the angle, use Re U_1 and its common finite jet with Re U_2. By fact 2c98210dc59fde04 its leading polynomial P_m at x is nonzero and harmonic. The zero trace of each actual field makes it vanish on that wall's tangent plane. Take orthonormal coordinates (y_1,y_2,z) with the z-axis their intersection line and write
    P_m=sum_(a=0)^m z^a p_a(y_1,y_2).
Choose the largest a for which p_a is nonzero. Harmonicity gives Delta_y p_a=0, since the potentially contributing coefficient p_(a+2) is zero. Vanishing of P_m on either tangent plane makes every p_a zero on the corresponding line in the y-plane. The selected p_a has degree n=m-a>0, since a nonzero constant cannot vanish on a line.

Let theta=arccos(nu_1 dot nu_2), so 0<theta<pi. In the oriented normal plane, the intersection of the two half-planes nu_j dot y>0 is the common-fluid tangent sector. Each allowed half-circle of directions has width pi, and their center directions differ by theta, so their overlap has width
    alpha=pi-theta,  0<alpha<pi.                             (6)
Choose polar angle phi so its two boundary rays are phi=0 and phi=alpha. The common-material sector is its negative and has the same width; the remaining two sectors have width theta.

A homogeneous harmonic polynomial of positive degree n in two variables is
    p_a(r,phi)=r^n(A cos(n phi)+B sin(n phi)).
This follows by inserting r^n h(phi) into the planar Laplacian, giving h''+n^2h=0. Vanishing on phi=0 gives A=0, and nonzero p_a gives B nonzero. Vanishing on phi=alpha then gives sin(n alpha)=0. Hence alpha/pi is rational and, by (6), theta/pi is rational.

The angle theta is continuous on each connected component of T. A continuous image of a connected set in R is an interval, whereas an interval with distinct endpoints contains irrational multiples of pi. Because this image lies in pi Q intersect (0,pi), it is a single point. This proves both constant angles. No constancy of the order m, uniform choice of leading amplitude, or analytic wall has been assumed.

## 6. The complete exposed boundary when T is empty

From now on suppose D_1 is distinct from D_2 and T is empty. Section 3 gives C empty, so
    Gamma_1 intersect Gamma_2 intersect boundary(E) is empty. (7)

For j=1,2 put S_j=Gamma_j intersect boundary(E). It is relatively closed in Gamma_j. To prove relative openness, take x in S_j. By (7) it is not on the other wall. It cannot be in the other material, by (1) and exposure, so it is in the other own exterior. Choose a sufficiently small own-wall chart whose closure avoids the other material and wall. Its exterior half-chart is connected and meets E, so belongs to E. All points of its wall patch are therefore in boundary(E), proving the required openness.

Connectedness of the entire original Gamma_j now gives
    S_j is either empty or all of Gamma_j.                  (8)
At least one is all, since boundary(E) is nonempty and satisfies (1). This proves complete exposure exhaustion for the original CB pair without first recombining any materials.

## 7. Both original boundaries cannot be exposed

Suppose both S_1=Gamma_1 and S_2=Gamma_2. Equation (7) makes the two boundaries disjoint. Neither can meet the other's material because it lies in boundary(E); hence
    Gamma_1 subset G_2,  Gamma_2 subset G_1.                 (9)

We first show closure(D_1) and closure(D_2) are disjoint. The connected material D_1 avoids Gamma_2, by (9). Since R^3 minus Gamma_2 is the disjoint union of the open sets D_2 and G_2, connectedness puts D_1 entirely in one of them. It cannot be contained in D_2: that would imply closure(D_1) subset closure(D_2), contradicting the nonempty Gamma_1 subset G_2 in (9). Thus D_1 subset G_2. Its closure misses the open D_2, and (9) says its interior and boundary also miss Gamma_2. Therefore closure(D_1) misses closure(D_2). This uses actual material connectedness, not merely a property of a newly formed union.

We next prove Omega=E without assuming that two own exteriors automatically have connected intersection. Let H=Omega minus E. It is open, as a union of the other open components of Omega, and bounded, since E contains the entire far exterior. If H were nonempty, its boundary would be nonempty. Every point of boundary(H) is outside Omega: at an Omega point a small connected ball belongs either to E or to one of the other components, and so cannot be a boundary point of H. Since closure(H) lies in closure(Omega), it follows that
    boundary(H) subset boundary(Omega) subset Gamma_1 union Gamma_2.
At any such point only one wall is present because the two closed obstacles are disjoint. Its sufficiently small common-fluid region is the connected exterior half-chart. That half-chart lies in E, since every original wall point is exposed. But points of H approaching this boundary point would have to lie in the same half-chart, which is impossible. Thus H is empty.

Because the closed obstacles are disjoint, the two open sets G_1 and G_2 cover R^3. On their overlap Omega=E the actual fields agree. They glue to an entire smooth Helmholtz solution U. The difference s=U-p is an entire Helmholtz solution and agrees with either original outgoing scattered field near infinity.

Here is the elementary outgoing uniqueness argument for this entire field. For an orthonormal spherical-harmonic basis Y_lm, with -Delta_(S^2)Y_lm=l(l+1)Y_lm, project s(r omega) onto Y_lm. Each radial coefficient c_lm(r) solves
    c_lm''+(2/r)c_lm'+[k^2-l(l+1)/r^2]c_lm=0
on r>0. Its two independent solutions are the spherical Hankel functions h_l^(1)(kr) and h_l^(2)(kr). The Sommerfeld condition removes the second coefficient: its leading term is a nonzero multiple of exp(-ikr)/r and (partial_r-ik) of that term has nonzero order r^-1, whereas the first Hankel term has this residual of order r^-2. Radial ODE uniqueness keeps the same outgoing coefficient for all r>0. But h_l^(1)(kr) has a nonzero singular leading term of order r^(-l-1) at 0, whereas c_lm(r) is bounded there because s is smooth. Its coefficient must also be zero. Completeness of the Y_lm then gives s=0 on every sphere and throughout R^3.

Consequently U=p. On any original wall its value is also the limit of the zero trace of its original total field, so p would vanish there. This contradicts |p(x)|=1 for every real x and the nonempty boundary of the nonempty bounded obstacle. Thus both complete original boundaries cannot be exposed.

## 8. Exactly one exposed boundary gives the original strict nesting

By Sections 6--7, exactly one complete boundary is exposed. Exchange the original labels and call its obstacle D_+, the other D_-. Then
    boundary(E)=Gamma_+,  Gamma_- intersect boundary(E)=empty.
We have E subset G_+. It is relatively open in G_+, and its relative boundary is contained in boundary(E) intersect G_+, which is empty. Thus it is relatively closed as well. The given connectedness of G_+ and nonemptiness of E imply
    E=G_+.                                                   (10)

D_- is disjoint from E, so (10) gives D_- subset closure(D_+). In fact D_- subset D_+: an interior point of the open D_- cannot lie on Gamma_+, since every neighborhood of a one-sided smooth wall point contains G_+ points, contradicting that inclusion. Therefore closure(D_-) subset closure(D_+).

If closure(D_-) met Gamma_+, the intersection point could not be interior to D_- by the preceding argument, so would lie in Gamma_- intersect Gamma_+ intersect boundary(E). This contradicts (7). Hence closure(D_-) is a subset of D_+. It is compact because D_- is bounded, and disjoint from the closed boundary Gamma_+, so it is compactly contained in D_+. Equation (10) also proves the asserted equality of the unbounded common exterior with the original outer own exterior. The entire argument has retained the two original obstacles.

## 9. Material intersection and exhaustiveness

If D_1=D_2, nonempty material intersection is part of the hypotheses. For a distinct pair with T empty, Section 8 gives strict nesting of the nonempty original material, so again the materials intersect.

For a distinct pair with T nonempty, take a transverse exposed point. In the local coordinates of Section 4 the nonempty quadrant a<0,b<0 belongs to D_1 intersect D_2. Thus the original materials intersect in this case as well.

The conditions T empty and T nonempty are exclusive and exhaustive. Sections 6--8 prove (N) exactly in the former case, and Sections 4--5 prove all of (X) in the latter. In particular, strict nesting cannot occur in (X), because strict nesting makes the two original boundaries disjoint. This completes the claimed N/X entrance.

All component and compactness statements refer to the exposed set T. The proof never assigns equality to an inaccessible common-fluid component. The only artificial extensions were the finite C^M extensions in Section 1, used for Taylor coefficients; no Helmholtz equation was imposed there. The fields used in the gluing argument in Section 7 were the original actual fields on their true open exteriors, whose union was proved to be all of R^3 in that contradiction case. This argument supplies no exclusion of either surviving alternative and no general uniqueness theorem.

## intuition
The actual finite boundary order excludes every accessible tangent secondary zero wall. This closes the transverse set before applying compactness. When the exposed transverse set is empty, CB boundary connectedness makes each original whole boundary either exposed or unexposed; two exposed boundaries would glue the actual fields to an impossible entire outgoing solution, so exactly one exposes the original outer obstacle and forces strict nesting. Hidden fluid is never silently identified.
