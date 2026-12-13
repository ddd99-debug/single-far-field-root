# Proposition 351. Exact radial loss and a Newton energy factorization of the real Helmholtz kernel

## statement

Choose any real center \(c\), write \(x=c+r\omega\), and use the **unweighted** radial measure \(dr\) when taking the radial adjoint below. Put
\[
 A(r,s)=\frac{k\sqrt{s}}{2\sqrt{r-s}}J_1(k\sqrt{r(r-s)}),\qquad
 Vf(r)=f(r)-\int_0^r A(r,s)f(s)\,ds,\qquad
 \psi_n(r)=r^{-1/2}J_n(kr).
\]
Here \(J_n\) is the Bessel function of the first kind, with the power series at zero. For every \(R>0\), on \(L^2((0,R),dr)\),
\[
            I-VV^*=\sum_{n=1}^\infty n\,\psi_n\otimes\psi_n .        \tag{351.1}
\]
The series converges in trace norm. Thus the integral running **from the outside** \(V^*f=f-\int_r^R A(s,r)f(s)\,ds\) is a contraction with an explicit loss. No boundary condition is required.

For a compactly supported complex \(H^{-1}(\mathbb R^3)\) source \(\mu\), define the distribution \(T_c\mu\) by transposing \(V\) on spatial tests, keeping each ray fixed. Use the real symmetric kernels
\[
           N(x)=1/(4\pi|x|),\qquad C_k(x)=\cos(k|x|)/(4\pi|x|).
\]
With real spherical harmonics \(Y_{\ell j}\) orthonormal for area measure and \(\nu_\ell=\ell+1/2\), let
\[
         B_{n\ell j}(\mu)=\mu\big(\psi_n(r)Y_{\ell j}(\omega)\big).
\]
Then
\[
 \boxed{\displaystyle
 \langle\mu,C_k*\mu\rangle
   =\langle T_c\mu,N*T_c\mu\rangle
       +\sum_{n\ge1,\,\ell,j}\frac{n\,|B_{n\ell j}(\mu)|^2}
                                      {\nu_\ell^2-n^2}.}             \tag{351.2}
\]
The brackets conjugate the source in the first position. The sum is absolutely convergent and the equality polarizes. The first term on the right is strictly positive for a nonzero source. For a surface density the spatial transpose leaves the original source in place and adds a continuous superposition on its segments to \(c\). No division by the cosine between a ray and a normal is used. The center can even lie on a source surface.

## proof

The operator on tests is the three-dimensional interior Vekua operator of A. Moiola, R. Hiptmair and I. Perugia, *Vekua theory for the Helmholtz operator*, paper_id DOI 10.1007/s00033-011-0142-3, Definitions 2.3–2.4, formula (5). Their Theorem 2.5 treats the two inverse segment operators on a bounded star-shaped domain about the origin containing a centered ball of a positive fraction of the diameter. We need neither a star-shaped fluid nor an inverse transform result from that theorem. We use the explicit kernel on whole test balls and derive all identities here.

**The radial operators.** The series version of the kernel for either order of \(r,s>0\) is
\[
       A(r,s)=\sqrt{rs}\frac{k^2}{4}
              \sum_{h\ge0}\frac{[-k^2r(r-s)/4]^h}{h!(h+1)!}.
\]
It is used as a Volterra kernel only for \(s\le r\). For \(b\ge0\) direct integration gives
\[
          V[r^b]=r^b\sum_{j\ge0}
             \frac{(-k^2r^2/4)^j}{j!(b+3/2)_j},
\]
where the rising product of length zero is one. In fact the integral in the \(h\)-term after rescaling has factor \(\int_0^1 t^{b+1/2}(1-t)^h\,dt=h!/(b+3/2)_{h+1}\). Consequently
\[
      L_k V=V L_0,\qquad L_k f=(r^2 f')'+k^2r^2 f.                  \tag{351.3}
\]
To check on a monomial subtract the eigenvalue \(b(b+1)\) in the series. The \(j\)-th Euler eigenvalue difference is \(4j(b+j+1/2)\), cancelling the preceding \(k^2r^2\) term. This proves the identity on smooth functions on a closed interval starting at zero by polynomial approximation through two derivatives, using \(s=rt\) in the integral for differentiation. Also \(L_k\psi_n=(n^2-1/4)\psi_n\) by the Bessel series.

For \(r>s\) the kernel of \(I-VV^*\) is
\[
          A(r,s)-\int_0^s A(r,t)A(s,t)\,dt
                      = V_s[A(r,\,\cdot\,)](s).
\]
Expand \(A\) first in powers of its second argument. The coefficient of \(s^{m+1/2}\) is
\[
       \frac{(k/2)^{m+1}}{m!}\frac{J_{m+1}(kr)}{\sqrt r}.
\]
This follows by selecting \(s^m\) in \((r-s)^h\) and shifting the summation index by \(m\). The image of \(s^{m+1/2}\) under \(V_s\) is
\((m+1)!(2/k)^{m+1}\psi_{m+1}(s)\). Multiplication gives (351.1) below the diagonal, and symmetry gives the other half. All these series are locally absolutely convergent, and the sum of \(n\|\psi_n\|_2^2\) on a finite interval is finite by the factorial in the Bessel series. This proves the trace-norm assertion.

**Radial Green identity.** Act on the kernel in each of its two spatial variables by \(V\) about \(c\). The identity to prove in the \(\ell\)-th spherical channel, using measure \(ds\) and writing the angular Green coefficients as \(g\), is
\[
  g_{k,\ell}(r,s)=V_r V_s g_{0,\ell}(r,s)
      +\sum_{n\ge1}\frac{n\,\psi_n(r)\psi_n(s)}{\nu_\ell^2-n^2},
 \qquad g_{0,\ell}=\frac{r_<^\ell}{(2\ell+1)r_>^{\ell+1}} .          \tag{351.4}
\]
Here \(g_{k,\ell}\) is the coefficient of \(C_k(x-y)\) and the angular identity is used on each degree. Indeed the kernel is rotation invariant and the operator \(-\Delta-k^2\), after multiplication by \(r^2\), is \(P_{k,\ell}=\ell(\ell+1)-L_k\). Thus \(P_{k,\ell}g_{k,\ell}=\delta_s\) in \(dr\) by the ordinary fundamental solution identity, which follows by the unit flux at the pole. At zero frequency regularity at zero, decay at infinity and the unit jump of minus radial flux give the displayed \(g_{0,\ell}\).

Applying \(P_{k,\ell}\) in \(r\) to the first term of the right side gives \(VV^*\) in the radial measure. For instance first test in \(s\) against a smooth function compactly supported away from zero. Its radial adjoint image is \(O(\sqrt{s})\) near zero. Applying \(g_{0,\ell}\) to that image gives a smooth function away from zero with a regular multiple of \(r^\ell\) plus a remainder of order \(r^{5/2}\) at zero, with the differentiated bounds through order two. For \(\ell\ge3\) it suffices to use the \(O(r^{5/2})\) bound alone. These assertions follow by splitting the explicit kernel at \(s=r\), integrating the powers and differentiating there, with no logarithm at these exponents. Hence (351.3) applies. The series term after applying \(P_{k,\ell}\) gives \(I-VV^*\) by (351.1). Symmetry gives the same homogeneous difference equation in \(s\).

There is no undetermined regular homogeneous correction in (351.4). Expand the difference in the power series in \(k^2\) at zero. Each coefficient of order \(j\) is homogeneous under simultaneous positive dilation of \(r,s\) of degree \(2j-1\). This is immediate for the cosine kernel, for the integrated kernel by the displayed series of \(A\), and for the products of the Bessel series. Each coefficient is bounded as one radius tends to zero with the other fixed positive. For the integrated Newton term use \(0\le g_{0,\ell}\le 1/\max(r,s)\) and the two kernel factors bounded by \(C\sqrt{rs}\) in their own variables on compact intervals. The expansions converge locally in the distribution sense, indeed by absolute bounds on bounded radii with the integrable Newton singularity. If all preceding difference coefficients are zero, the next one solves \(P_{0,\ell}f=0\) in each variable on the positive quadrant, including across \(r=s\). Its separate boundedness leaves only a multiple of \(r^\ell s^\ell\), impossible in the odd total degree \(2j-1\). This also starts the induction at zero. Entire convergence proves (351.4). This parity argument uses the **cosine** kernel. An outgoing imaginary part would require a separate term.

**Spatial transposition and convergence.** On a fixed ball \(0<r<R\), \(V\) acts boundedly on spatial \(H^1\). For detail, \(\int_0^R\|f\|_{L^2_\omega}^2 dr\) is bounded by the spatial \(H^1\) norm squared, by the radial Hardy inequality with a cutoff near \(R\). For a compactly supported radial test the bound with factor four follows by integrating \((r|f|^2)'\) and Cauchy–Schwarz. On the triangle the kernel and its first radial derivative are bounded by \(C\sqrt{rs}\) and \(C\sqrt{s/r}\) respectively. Thus the integral part is bounded on each ray by \(Cr^{3/2}\|f\|_{L^2(dr)}\), and its derivative by \(Cr|f(r)|+C\sqrt r\|f\|_{L^2(dr)}\). Angular derivatives commute with the integral, and their squared norms in \(dr\,d\omega\) occur directly in spatial energy. This proves the assertion by density. The inverse on a finite ball is also bounded there. Indeed the Volterra powers of the integral part have kernels bounded by
\[
       C^j\sqrt{rs}\,(R^2/2)^{j-1}/(j-1)! .
\]
This follows by integrating the product of intermediate radii over the ordered simplex. The inverse series thus converges on \(L^2(dr\,d\omega)\) also with one angular derivative in that space. The equation \(f=g+\int_0^r A(r,s)f(s)\,ds\) and the preceding radial derivative bound give the spatial \(H^1\) estimate.

It follows that \(T_c\mu\) is compactly supported in the same closed centered ball and in \(H^{-1}\) for a source supported in a smaller ball. Transposition is injective by the inverse just proved, using tests in the full ball extended with a cutoff beyond the source. The Newton energy of this source is finite and strictly positive unless it is zero, by integrating the squared gradient of its Newton potential. Equivalently the Fourier weight is \(|\xi|^{-2}\), integrable near zero against the bounded transform of a compact distribution locally there and controlled at high frequencies by \(H^{-1}\). Boundedness at small frequencies uniformly on a fixed support follows by testing against cut-off exponentials. The cosine kernel form is continuous on the same compact-source space, for example by cutting off the difference \(C_k-N\) beyond twice the support radius. Its distributional Laplacian is integrable and the cutoff difference itself is integrable, giving a Fourier multiplier \(O((1+|\xi|^2)^{-1})\).

Finally the functionals on the sphere \(h\mapsto\mu(\psi_n h)\) have \(H^{-1}(S^2)\) norms at most
\[
          C_R\|\mu\|_{H^{-1}}(1+n)C_R^n/n!
\]
with \(k\) fixed. Indeed use the series and its derivative on a ball slightly larger than the support, multiplying by a spatial cutoff. Even for \(n=1\) the \(O(r^{-1/2})\) derivative is square integrable there. Also \((1+\ell(\ell+1))/|\nu_\ell^2-n^2|\le C(1+n)\), by half-integer separation and the bound for \(\ell>2n\). These estimates give absolute convergence and continuity of the series in (351.2). Integrate (351.4) first on smooth compact sources with finite angular expansion away from the center, with the factors \(r^2,s^2\) from spatial volume. Such sources are dense in the compact-source \(H^{-1}\) norm allowing a slightly larger ball, by smoothing, cutting off near the center and angular approximation. The asserted formula follows. All operators on real kernels extend to complex sources by linearity, and the form identity polarizes.

# Proposition 352. The exact forcing from infinity in the inward transform of a physical total

## statement

For an original obstacle \(D\) extend \(U=U_D\) by zero through its material. Set \(\mu=q_D\,dS_{\partial D}\) with normal into the fluid and take the center \(c\) of Proposition 351 anywhere. Define \(H\) by the following distributional pairing with a smooth compact test \(\varphi\):
\[
 H(\varphi)=\lim_{R\to\infty}\int_{S^2}\int_0^R
       U(c+r\omega)\, V[r^2\varphi(c+r\omega)]\,dr\,d\omega .
\]
Equivalently on a finite input interval take the radial \(V^*\) of the field truncated at \(R\), using \(dr\), and pair its output in spatial volume. Put
\[
   P_+ = \frac{2\pi e^{ikd\cdot c}}{ik}\delta_d+
                \frac{e^{ik\omega\cdot c}F_D(\omega;d,k)}{4\pi},
       \qquad
   P_- =-\frac{2\pi e^{ikd\cdot c}}{ik}\delta_{-d}.
\]
Then, on **all** of real space,
\[
 \Delta H=T_c\mu+
    \frac{ik}{r^{3/2}}\sqrt{\frac{k}{2\pi}}
       \left[e^{i\pi/4-ikr/2}P_- -
             e^{-i\pi/4+ikr/2}P_+\right].                           \tag{352.1}
\]
The last terms use spatial volume \(r^2dr\,d\omega\) with angular distributions. In particular two opposite half-lines carry prescribed singular forcing at every center, even when the physical material is far from those lines. The smooth angular part is also completely measured. The first term comprises the full physical conormal source and its inward segment integrals. All real multiple crossings of a ray are retained.

## proof

For a compact test \(\phi\), write \(Z=V\phi\). This function is smooth through the center, by putting \(s=rt\) in the series of Proposition 351, giving powers of \(r^2\) multiplying smooth functions at \(c+t(x-c)\) under integrable \(t\)-weights. By (351.3) and commutation with the spherical Laplacian,
\[
              r^2(\Delta+k^2)Z=V[r^2\Delta\phi].
\]
For \(r\) beyond twice the test radius, only the integral of the test contributes and
\[
 Z(c+r\omega)=\frac{e^{ikr}L_+(\phi)(\omega)+e^{-ikr}L_-(\phi)(\omega)}r
                    +O(r^{-2}),
\quad
 L_\pm(\phi)=\frac12\sqrt{\frac{k}{2\pi}}e^{\pm i\pi/4}
            \int_0^\infty\sqrt s\,e^{\mp iks/2}\phi(c+s\omega)\,ds . \tag{352.2}
\]
Indeed \(k\sqrt{r(r-s)}=kr-ks/2+O(r^{-1})\) on the test and
\(J_1(t)=\sqrt{2/(\pi t)}\cos(t-3\pi/4)+O(t^{-3/2})\). The minus sign of the integral changes the two phases to those displayed. The same error order applies after a radial derivative with the leading exponentials differentiated, and in every fixed angular test norm. To recall the elementary asymptotic, integrate \(e^{it\cos u}\cos u/(2\pi i)\) on the circle for \(J_1(t)\), as follows by expanding the exponential. Away from \(0,\pi\) two integrations by parts suffice. In even cutoffs near the stationary points use \(2\sin(u/2)\) or the corresponding coordinate at \(\pi\) to make the phase exactly quadratic. The leading constant gives the two Fresnel integrals and the residual amplitude vanishes quadratically. One integration by parts there gives \(t^{-1}\) times an integral \(O(t^{-1/2})\) by splitting at \(t^{-1/2}\) and integrating by parts on the outer pieces. The derivative inserts \(i\cos u\), with the same proof.

In angular distributions, the true field at infinity is
\[
              U(c+r\omega)=r^{-1}(e^{ikr}P_++e^{-ikr}P_-)
                                  +O(r^{-2}).
\]
For the incident term integrate against a smooth angular test first around the circles of constant \(t=d\cdot\omega\). The circular integral is smooth up to \(t=\pm1\), with endpoint values \(2\pi\) times the pole values by ordinary Taylor expansion in the transverse plane and circular averaging. Two integrations by parts in \(e^{ikrt}\) give the formula, with error controlled by finitely many test derivatives. Inserting \(ikt\) proves the derivative version. For the outgoing term use FF4, with the center translation phase and differentiated remainder obtained directly from the emitting layer on the bounded wall.

These bounds with (352.2) for \(r^2\varphi\) give an integrable \(O(r^{-2})\) tail after angular pairing in the definition of \(H\), bounded by fixed test seminorms. In the whole space \((\Delta+k^2)U=\mu\) by the zero trace. Hence evaluating \(\Delta H\) by the displayed intertwining and Green's identity on a large ball gives \(\mu(V\varphi)\) plus the limit of
\[
          \int_{S^2} R^2\big[U\,\partial_R Z-Z\,\partial_R U\big]\,d\omega,
                     \qquad Z=V\varphi.
\]
Here the smooth angular bounds in (352.2) justify multiplication with the distributional asymptotics. Equal signs of the outgoing or incoming exponential cancel, leaving
\[
                         2ik\,[P_-(L_+)-P_+(L_-)].
\]
Inserting (352.2) gives exactly (352.1). There is no excised small ball or extra source at the center.

By contrast, if \(w\in H^1\) is compactly supported and \(\mu_w=(\Delta+k^2)w\), the same test calculation directly gives
\[
                \Delta V^* w=T_c\mu_w
\]
without the last terms in (352.1). The adjoint in this identity acts with radial measure \(dr\), with upper endpoint any radius beyond the support. The distinction matters even for a smooth obstacle and a center inside its material.

# Proposition 353. A uniform angular and radial pressure bound for every comparison room

## statement

Let \(W\in H^1(\mathbb R^3)\) be supported in \(\overline{B_R(c)}\), with
\[
                 \int|\nabla W|^2\le k^2\int|W|^2 .
\]
Write \(\mu_W=(\Delta+k^2)W\), \(K=kR\), and use the moments of Proposition 351. Then, for any integer \(N\ge1\) satisfying
\[
          \sum_{n>N} n^3\int_0^K J_n(t)^2\,\frac{dt}{t}\le\frac18,    \tag{353.1}
\]
one has
\[
 \boxed{\displaystyle
    \sum_{n=1}^N\sum_{\ell<n,j}
        \frac{n\,[\,n^2-\ell(\ell+1)\,]}{(n^2-\nu_\ell^2)^2}
              |B_{n\ell j}(\mu_W)|^2
      \ \ge\ \frac18\int\frac{|W(x)|^2}{|x-c|^2}\,dx .}             \tag{353.2}
\]
One can take \(N\) the ceiling of
\[
               K+C(1+K)^{1/3}\log^{2/3}(2+K)
\]
for an absolute constant \(C\), or simply test (353.1) with the bounds in the proof. The same finite list and constants apply simultaneously to every center with the stated containment.

For a distinct original equal pair, let \(E\) be the unbounded common fluid, \(f\) its common total extended by zero, and \(\tilde U_j\) the two physical totals extended by zero through their respective materials. Use (353.2) for
\[
               W_j=\tilde U_j-f,\qquad
               \mu_{W_j}=q_j\,dS_j-(\Delta+k^2)f.                  \tag{353.3}
\]
For each nonempty bounded open component of \(G_j\setminus\bar E\) one can use the field in just that component extended by zero. Its two real quadratures give two independent **real** moment columns, with (353.2) on their whole span. One may combine arbitrary such components for the same \(j\). Hidden liquid is included in (353.3). In a strictly nested case the complete pressure difference itself for the inner body against the outer one has this estimate. The extra moments here are conditions on actual sources, not further data included in FF4.

## proof

Put \(w_{n\ell j}=\int_0^R\int_{S^2}W(c+r\omega)\psi_n(r)Y_{\ell j}(\omega)\,d\omega\,dr\). By radial Hardy as in Proposition 351, the integral of \(|W|^2\) with this radial measure is finite. The radial adjoint \(H=V^*W\) is a compactly supported \(H^1\) function. For example the transposed kernel has size at most \(C\sqrt{rs}\), and its derivative in the smaller radius \(r\) costs at most \(C\sqrt{s/r}\) on the finite triangle. This costs at most \(C r^{-1/2}\|W\|_{L^2(dr)}\) on each ray apart from the bounded diagonal multiple of \(W\). The squared derivative is integrable with \(r^2dr\), and for angular derivatives use (351.1) in \(dr\). One can first take smooth compact inputs and then approximate in a slightly larger ball. A term \(O(\sqrt r)\) at zero has no weak derivative mass at the center. We have
\[
 \begin{split}
       \int |W|^2\,dr\,d\omega
          &=\int |H|^2\,dr\,d\omega+\sum_{n,\ell,j} n|w_{n\ell j}|^2,\\
        B_{n\ell j}(\mu_W)&=(n^2-\nu_\ell^2)w_{n\ell j}.
 \end{split}                                                       \tag{353.4}
\]
The second identity follows from the radial equation of Proposition 351 in the weak pairing. At zero the least power \(r^{1/2}\) has locally integrable Laplacian with no point term, as seen by integrating first off a small sphere for smooth \(W\). The extension to \(H^1\) follows from the first identity and the test estimate in Proposition 351.

Now \(C_k*\mu_W=-W\) by the fundamental solution identity and compact support, and \(N*T_c\mu_W=-H\) by Proposition 352 and the same argument. Thus (351.2) gives
\[
 \int (|\nabla W|^2-k^2|W|^2)
   =\int|\nabla H|^2+
          \sum_{n,\ell,j} n(\nu_\ell^2-n^2)|w_{n\ell j}|^2 .        \tag{353.5}
\]
Hardy gives \(\int|\nabla H|^2\ge\tfrac14\int |H|^2 dr\,d\omega\). Insert (353.4) into (353.5) and move the terms of favorable sign to get
\[
    \frac14\int|W|^2 dr\,d\omega
      \le \sum_{n,\ell<n,j} n[n^2-\ell(\ell+1)]|w_{n\ell j}|^2 .
\]
Cauchy–Schwarz in \(r\) and angular Parseval bound the tail by the left side of (353.1) times \(\int|W|^2 dr\,d\omega\). This proves (353.2).

Here is a bound for the tail with no large-order asymptotics needed. For \(0<t<n\), extracting the coefficient of \(z^n\) in \(\exp((t/2)(z-z^{-1}))\) on \(|z|=e^a,\ \cosh a=n/t\) gives
\[
       |J_n(t)|\le e^{-f_n(t)},\qquad
         f_n(t)=n\operatorname{arcosh}(n/t)-\sqrt{n^2-t^2}.
\]
Since \(-tf_n'(t)=\sqrt{n^2-t^2}\), for \(n>K\) the integral in (353.1) is at most
\[
            \frac{e^{-2f_n(K)}}{2\sqrt{n^2-K^2}},
       \qquad f_n(K)\ge\frac{2(n-K)^{3/2}}{3\sqrt n}.
\]
For the last bound integrate from \(K\) to \(n\) using \(\sqrt{n^2-t^2}/t\ge\sqrt{(n-t)/n}\). Above \(2K\) the bound decays exponentially in \(n\) and the weighted tail is arbitrarily small above an absolute cutoff. For \(N<n\le2K\) and \(N\ge K+1\) the sum is at most \(C_1(1+K)^4\exp[-c_1(N-K)^{3/2}/\sqrt K]\) with absolute positive constants. This proves the stated choice.

Finally both zero-extended totals are locally Lipschitz by smoothness to their own complete walls and zero trace. They agree on \(\bar E\), and on \(\partial E\) at least one vanishes at every point, so both vanish there. The common \(f\) extended by zero is locally Lipschitz too, by comparing to the nearest exit along a segment. The fields \(W_j\) are compactly supported and on each open component in the statement they equal the true total and have zero continuous boundary values. Restricting to one component and extending by zero is again Lipschitz. Each real component belongs to \(H^1_0\) there, by truncating at small positive and negative levels to obtain compact interior supports, then smoothing. Convergence in \(H^1\) uses that a Lipschitz function has zero gradient almost everywhere on its zero set, by differentiation at density points. Testing Helmholtz gives exact energy equality. Disjoint component interiors give the same equality for linear combinations, and for the full field by countable additivity, including all hidden parts. At least one component exists for a distinct pair by an exposed patch as in Proposition 350. On each component no nontrivial real combination of the two quadratures can vanish, by continuation in the connected **own** exterior and the traveling unit plane at infinity. This proves independence using (353.2). In general one cannot subtract the two formulas (353.5) and discard cross terms where the fields overlap in hidden fluid.
