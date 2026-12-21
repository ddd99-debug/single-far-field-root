# A local obstruction on a smooth short rotational arc by angular convolution

This result concerns actual fluid-side jets on an arbitrarily short rotational wall patch. There is no assumption of an analytic continuation through the wall, or of a full circle of agreement. The key is to annihilate **all** boundary jets simultaneously by a test with arbitrarily small angular support. The resulting genuine Helmholtz field satisfies a homogeneous Dirichlet condition on a true open wall patch. This makes boundary finite order applicable.

## 1. Statement

In the coordinates and notation of **sp6-return.md**, let the real \(C^\infty\) wall of the actual material near one point \((0,b,y_0)\) be the rotation of a fixed smooth meridian arc over an open interval of \(y\). Its mirror meets it transversally at the seam. Suppose the fluid-side jets of the true total are mirror even along this interval at the seam. This follows, for example, from an actual mirror match and a short seam segment exposed to the unbounded common exterior when the incident wave is mirror invariant. It also suffices that the chosen nontrivial real phase projection has these jets. The true field always refers to the given unit plane with a nonzero transverse wave vector, plus a true outgoing scattered field. Its own exterior must be connected.

The angle must be rational in units of \(\pi\) and have an allowed leading degree (B1). Otherwise no nonflat meridian jet is possible along the open interval. Flatness of every meridian coefficient throughout the interval would imply flatness of a full spatial jet, contrary to the boundary finite-order lemma of **../mt-edge-20261221/edge-orders.md** §1. Let \(P_n(D)=B((n+q/2)^2,D)\) be the polynomials (B8) for admissible \(n\). The normalization and this first shifted equation use only finite jets and apply to smooth meridians. We give a general spectral test and an explicit algebraic case.

**Local exclusion.** Assume no \(P_n\) is the zero polynomial. Form the multiset
\[
       \Lambda=\bigsqcup_{n\ {\rm admissible}}
          \{\xi\in\mathbb C:P_n(1/4-\xi^2)=0\}                 \tag{F1}
\]
counting all multiplicities, including repetitions in different polynomials. If
\[
             \#\{\xi\in\Lambda:|\xi|\le T\}\le C(1+T)^\sigma,
                    \qquad 0<\sigma<1,                          \tag{F2}
\]
then the physical configuration is impossible.

In particular this applies if the highest homogeneous part of \(B\) is purely \(\kappa X^M\), \(\kappa\ne0\), with no identically zero admissible row. Indeed for \(M\ge2\) the remainder is bounded by \(C(1+n^2+|\xi|^2)^{M-1}\). Comparison with the leading term gives \(|\xi|\ge c n^{M/(M-1)}\) at every root for all sufficiently large \(n\). There are at most \(2M\) roots per \(n\), so (F2) holds. For \(M=1\) there is no frequency dependence in this case and no root. The same argument applies with \(M\) replaced by the actual total degree and a pure power of \(X\) at that degree.

## 2. A compact test killing the characteristic multiset

For every \(\epsilon>0\) and integer \(j\notin\Lambda\), there is \(\psi\in C_c^\infty(-\epsilon,\epsilon)\) with entire transform
\[
                       \widehat\psi(\zeta)=\int\psi(t)e^{i\zeta t}\,dt
\]
vanishing to at least the required multiplicity at every \(\xi\in\Lambda\), while \(\widehat\psi(j)=1\).

To see this, choose \(\sigma<\beta<1\) and take a smooth compactly supported \(\eta\) of integral one inside the indicated interval, with \(|\widehat\eta(u)|\le C e^{-c|u|^\beta}\) on the real axis. The elementary infinite convolution construction of **sp6-angular.md** §1 gives such a function. For finite multisubsets \(E\) of \(\Lambda\) use
\[
          \psi_E=\prod_{\xi\in E}
          \left(1-\frac{\partial_t+ij}{i(j-\xi)}\right)
                       \big[e^{-ijt}\eta(t)\big].                 \tag{F3}
\]
Its transform is \(\widehat\eta(\zeta-j)\prod_{\xi\in E}(1+(\zeta-j)/(j-\xi))\). The shifted distances \(|j-\xi|\) have a positive lower bound and counting function at most \(C_j u^\sigma\) for \(u>0\), by (F2) and the absence of \(j\). Consequently for \(R\ge0\)
\[
       \sum_{\xi\in\Lambda}\log(1+R/|j-\xi|)
         \le C_j\int_0^\infty \frac{R u^\sigma}{u(u+R)}\,du
         \le C'_j R^\sigma
\]
with the zero case understood by continuity. Thus the products converge uniformly on compact complex subsets and the transformed functions on the real line have a common integrable majorant with all polynomial weights, since \(\beta>\sigma\). Fourier inversion shows convergence of \(\psi_E\) uniformly with every derivative along an exhaustion, preserving the compact support. The limiting entire transform has the specified zeros with multiplicities and value at \(j\). No assumption of reality or separation of the complex roots is needed.

## 3. Actual seam jets and the pure incident contradiction

Write \(U\) for the chosen physical field. For a sufficiently small angular interval around \(y_0\), every meridian Taylor coefficient of \(\sqrt\rho\,U\) of degree \(l\) is annihilated on that interval by
\[
              Q_l=\prod_{n\le l,\ n\ {\rm admissible}}
                                 P_n(1/4+\partial_y^2).          \tag{F4}
\]
The product proof of **sp6-arc.md** §1 is entirely formal for this step. Apply its factors successively to the jet on the interval. They commute with the equation and with reflection. They preserve the wall traces because the actual meridian graph is independent of \(y\), and preserve its mirrored zero jets by the even-jet hypothesis. Once all lower orders vanish, (B4)–(B5) apply to the next order with \(D=1/4+\partial_y^2\), including if the first amplitude vanishes at some individual angles. A disallowed degree has zero leading harmonic. This proves (F4) without any convergence of the meridian series.

For each \(l\), (F4) is a nonzero constant-coefficient ordinary differential equation on an interval. Its solutions are sums of \(y^h e^{i\xi y}\) with \(h\) less than the multiplicity of \(\xi\) in the partial multiset (F1), by factoring its characteristic polynomial. A scalar nonzero constant equation permits only zero. Thus every test as in §2 with sufficiently small support kills every meridian Taylor coefficient under integration against the translated angle \(y+t\). This holds for \(y\) in a smaller open interval by the corresponding derivative zeros of \(\widehat\psi\).

Choose a small true fluid patch adjacent to the seam in this rotational chart, and a point in its interior. Connect that point by a compact path in the connected actual exterior to the exterior of a ball containing the material. Simultaneous rotation of the path by all \(|t|\le\epsilon\) keeps it in the exterior for sufficiently small \(\epsilon>0\), by compactness. Use a ball centered on the rotation axis, so its exterior is also preserved. The initial fluid patch and a neighborhood of the path can be taken small enough for this same property. In particular we may define
\[
                         W(X)=\int\psi(t) U(R_t X)\,dt           \tag{F5}
\]
on a connected open region containing this initial patch, the path and the whole far exterior. Here \(R_t\) denotes rotation by \(t\) about the axis. The support is chosen inside \((-\epsilon,\epsilon)\) and short enough for the initial arc as well. Every integrand solves the true Helmholtz equation. The initial patch can reach the wall, and on its wall portion each integrand is zero by the genuine rotational geometry there. The integral is smooth up to that wall.

By (F4), the full meridian jet of \(\sqrt\rho\, W\) is zero along the shorter seam interval. Taking angular derivatives there shows that the full spatial jet is zero. The boundary finite-order lemma applied to real and imaginary parts of \(W\) now forces it to vanish in a local fluid neighborhood. Its hypotheses are precisely a smooth one-sided wall, the true homogeneous equation and zero Dirichlet trace there. Hence \(W=0\) on the connected region just described by interior uniqueness.

Finally choose \(j>0\) outside \(\Lambda\) with nonzero incident angular coefficient at a fixed positive \(\rho_*\) in the limiting measurement of **sp6-angular.md** §3. Such \(j\) exist by (F2). For the complex plane every sufficiently large \(j\) works apart from the excluded set. For a fixed real projection one full parity of large \(j\)'s works, taking a sequence along the axis preserving the longitudinal phase when necessary. The function \(\psi\) in (F5) is chosen for this \(j\) after fixing the support size. On a far circle, its \(j\)-th angular coefficient is exactly the \(j\)-th angular coefficient of \(U\) multiplied by \(\widehat\psi(j)=1\). As \(x\to+\infty\) at \(\rho=\rho_*\), the scattered correction decays uniformly. Removing the common longitudinal phase for the complex plane, or using the fixed-phase sequence for the projection, gives a nonzero limit. This contradicts the vanishing of \(W\).

The size of the support could be chosen after choosing the path because of (F2). No rotation of the entire material is assumed to preserve its exterior. The tests are operations on one actual solution and do not posit extra controlled incident data. A vertical exception at even one admissible degree or a positive linear density of characteristic roots can defeat this filtering argument.

## 4. Positive linear branches and the angular extent needed for exclusion

Here is a further version addressing oblique lines, where a positive angular width is needed. Continue to use the even-jet setting of §1 and assume \(\kappa\ne0\) and no identically zero admissible row. Write \(B_M\) for the top homogeneous part in (B8). Suppose every finite root of
\[
                         H(Z)=B_M(1,-Z)
\]
is positive real. List the roots with multiplicity as \(a_1^2,\ldots,a_s^2\), \(a_i>0\), possibly an empty list. The other branches below can tend to infinity. Define
\[
                       \tau=\pi\sum_{i=1}^s\frac{1}{q a_i}.        \tag{F6}
\]
Assume a width \(w>\tau\) with the following two properties.

* The actual rotational wall patch with the even-jet condition contains the angular interval \(|y-y_0|\le w\) at the seam, with room to spare.
* From an interior point of a sufficiently small true fluid patch by the seam at \(y_0\) there is a compact path to the far exterior staying in the actual exterior under **every** rotation by \(|t|\le w\).

Given any integer \(j\notin\Lambda\) with nonzero incident coefficient at some positive radius in the limiting measurement, these hypotheses contradict a physical match. For the true complex plane such a \(j\) is automatic if \(\tau<\pi\), and for a real phase projection it is automatic if \(\tau<\pi/2\). This is a condition on the extent of a single rotational arc and the clearance of one true fluid path. In particular no complete meridian path of fluid circles is assumed when \(w<\pi\).

### Root locations

By the even congruence (B1), \(N=n+q/2=q l\) for integers \(l\ge1\). Write
\[
        N^{-2M} B(N^2,1/4-N^2 Z)=H(Z)+E_N(Z),\qquad
                |E_N(Z)|\le C N^{-2}(1+|Z|)^M .                 \tag{F7}
\]
This follows by expanding the polynomial termwise. Near a root of \(H\) of multiplicity \(p\), on a sufficiently large fixed constant times \(N^{-2/p}\) as radius, the leading polynomial dominates the error on the circle. The argument principle, or continuity of the zero count along \(H+t E_N,\ 0\le t\le1\), gives exactly \(p\) roots there. On bounded regions away from these neighborhoods no further roots occur, by the same lower bound near the zeros and a positive lower bound outside a fixed neighborhood of them. Outside a fixed large disk \(|H(Z)|\ge c|Z|^s\), so when \(s<M\) any remaining roots satisfy \(|Z|\ge c' N^{2/(M-s)}\). When \(s=M\) there are none.

Consequently, apart from a multiset satisfying (F2) and finitely many terms, the roots in (F1) can be listed in pairs \(\pm\xi_{i,l}\), where for all large integers \(l\)
\[
       \xi_{i,l}=h_i l+O(l^{1-\delta}),\qquad
             h_i=q a_i,\qquad \delta=\min(1,2/M)>0.              \tag{F8}
\]
Indeed choose the square root near \(a_i\) in (F7) and multiply by \(N\). The remaining roots obey \(|\xi|\ge c N^{1+1/(M-s)}\). These estimates count multiplicities even at a split multiple root. The number of **positive real** members of \(\Lambda\) at most \(T\) is bounded by \((\tau/\pi)T+o(T)\). The incident support statements in §4 now follow from the full positive tail or at least one parity of it as in **sp6-angular.md** §3.

### Construction of the test

We prove the existence of the test in §2 with support in \((-w,w)\) instead of an arbitrarily short interval. A single paired branch of (F8) with spacing \(h=h_i\) contributes the entire function
\[
             F(\zeta)=\prod_{l\ge l_0}(1-\zeta^2/\xi_{i,l}^2).
\]
The product converges normally on compact subsets. For every \(1-\delta<\gamma<1\) it satisfies
\[
       |F(\zeta)|\le C_\gamma
          \exp\!\left(\frac{\pi}{h}|\Im\zeta|+
                                   C_\gamma(1+|\zeta|)^\gamma\right).
                                                                    \tag{F9}
\]
Here are details to handle possible complex perturbations. Compare with
\(\prod_{l\ge l_0}(1-\zeta^2/(h l)^2)\), obtained from
\(\sin(\pi\zeta/h)/(\pi\zeta/h)\) by deleting finitely many factors. The elementary sine product follows by factoring
\(\sin((2p+1)t)/((2p+1)\sin t)\) as a degree \(p\) polynomial in \(\sin^2 t\) with value one at zero and roots \(\sin^2(\pi l/(2p+1))\), \(1\le l\le p\). Put \(t=\pi\zeta/(h(2p+1))\) and take \(p\to\infty\). The deviations of the individual factors from one are bounded by \(C/l^2\) on each compact set, which justifies the limit.

First work outside disks of radius \(h/4\) around \(\pm h l\). Write \(R=2+|\zeta|\). For \(l>C_h R\), with a sufficiently large \(C_h\), the ratio of the perturbed factor to the original factor differs from one by at most \(C R^2 l^{-2-\delta}\), using \(|\xi_{i,l}^2-h^2l^2|=O(l^{2-\delta})\). The sum of these bounds is \(O(R^{1-\delta})\). For the remaining indices the normalization factors \(|h^2l^2/\xi_{i,l}^2|\) contribute at most \(C\sum_{l\le C_h R}l^{-\delta}\) to the upper logarithmic estimate, increasing \(l_0\) if needed. The other factors contribute at most
\[
                C\sum_{l_0\le l\le C_h R}
                     \frac{l^{2-\delta}}{|h^2l^2-\zeta^2|}
                   \le C' R^{1-\delta}\log(2+R).
\]
In fact one of \(|h l\pm\zeta|\) is at least \(h l\), and the smaller is bounded below by \(c_h(1+|h l-|\Re\zeta||)\) using the excluded disks. The sum of those reciprocal lower bounds is \(O(\log(2+R))\). The comparison product is bounded by \(C e^{\pi|\Im\zeta|/h}\) for large \(|\zeta|\). This gives (F9) off the disks, and the maximum modulus principle on the disks gives it everywhere with adjusted constants.

Multiply these finitely many paired products, normalizing each to value one at \(j\). Include the remaining sparse and finite roots by the product
\(\prod_{\xi}(1+(\zeta-j)/(j-\xi))\) of §2. By that estimate and (F9) the combined entire function \(A\) has all required zeros, \(A(j)=1\), and
\[
            |A(\zeta)|\le C\exp\big(\tau|\Im\zeta|+
                               C(1+|\zeta|)^\gamma\big)
\]
with some \(0<\gamma<1\). Choose \(\gamma<\beta<1\), \(0<\epsilon<w-\tau\). Use the infinite convolution density of **sp6-angular.md** §1 centered at zero with support inside \((-\epsilon,\epsilon)\). Its transform has the complex bound
\[
             |\widehat\eta(\zeta)|\le C
                     \exp(\epsilon|\Im\zeta|-c|\zeta|^\beta).
\]
Indeed each sinc factor for a uniform interval of half-width \(a_l=c_0 l^{-1/\beta}\) is bounded by
\(e^{a_l|\Im\zeta|}\min(1,1/(a_l|\zeta|))\), by the integral representation and the complex sine formula. Take \(\sum_l a_l<\epsilon\) and count the factors with \(a_l|\zeta|\ge2\).

The inverse Fourier integral of \(A(\zeta)\widehat\eta(\zeta-j)\) on the real line gives a smooth function \(\psi\) by rapid decay. It is supported on \([-\tau-\epsilon,\tau+\epsilon]\): for \(t>\tau+\epsilon\) shift the integral with kernel \(e^{-i\zeta t}\) down to \(\Im\zeta=-R\), then let \(R\to\infty\). The integrand is bounded there by \(C e^{-R(t-\tau-\epsilon)-c'|\zeta|^\beta}\). The vertical segments for each fixed shift tend to zero by the same decay in the real direction. The opposite shift handles \(t<-\tau-\epsilon\). Fourier inversion gives the specified entire transform. Thus the translated angular test of §3 is available. The width assumptions supply the wall segment, fluid neighborhood and path needed in (F5), by compactness and the positive margin in support. The same boundary finite-order and pure-wave argument proves the exclusion.

### Example at the first oblique line

At \(q=4\), in the oblique-line case of (B14) write \(\xi=\pm a(n+2)\), \(a>0\). The roots are precisely \(\pm4 a l,\ l\ge1\). For \(4a>1\) and a true complex plane, a rotational arc and path with the stated half-width \(w>\pi/(4a)\) therefore suffice. Even without the density count the zero mode is missing in this example, and its incident value is nonzero at sufficiently small positive radius. An explicit test here is the normalized indicator of the interval \([-\pi/(4a),\pi/(4a)]\) convolved with a sufficiently narrow smooth probability density. Its transform vanishes at every nonzero multiple of \(4a\) while preserving the zero coefficient.

The width condition has content. A rational oblique line alone, with no control of angular extent or of translated fluid paths, has not been eliminated here. The estimates allow repeated positive leading roots, and the sparse part need not have real roots at all.
