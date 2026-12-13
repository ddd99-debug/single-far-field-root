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

