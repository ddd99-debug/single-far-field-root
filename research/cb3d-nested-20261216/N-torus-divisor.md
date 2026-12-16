# N149. A single analytic set for all angular marks, and continuation of the physical outer curve through the complex axis

Consider the actual experiment with \(A\) toroidal. Use the physical toroidal frame of R1747 Appendix T and NTG-axis, NTG-frames. In particular
\[
   a=x+iz,\qquad c=-x+iz,\qquad
   E=\mathbb C\setminus(K_+\cup K_-),\qquad
   P=(E\times E)\setminus\{a=c\},
\]
where \(x\) is signed meridian radius and the two compact signed disks are those of \(A\). Use the two entries of the physical total, the actual field and its real-space conjugate analytically continued separately. Write
\[
                          H+C
\]
for the physical pair on a positive real chart. Here \(H\) is the entire pair with the exact two planes and the sine layers, \(C\) is the actual pair of cosine layers and \(D\) the pair of opposite angular periods in the conventions of NTG-1. In particular \(iD\) has the real kernel there. On \(P\) use their continued frames. We use the actual period monodromy, with real unimodular integral frame changes and entries constant on each change of chart, as in R1747 Appendix T. No single-valued choice of \(C\) is imposed there.

There is a **proper closed analytic subset** \(\mathcal Z\) of \(E\times E\), of complex dimension at most one, containing every nonconstant analytic zero-curve germ of
\[
                         H+n C+m D                                    \tag{1}
\]
in \(P\) for **any constant coefficients** \(n,m\). This includes all the physical transports and all the returns in NTG-6. The assertion concerns the curve part, not isolated zeros for arbitrary coefficients. Consequently these projected curve germs are locally finite over compact parts of the unmarked product. Moreover, on the normalization of an irreducible component containing a regular positive real open arc of the physical outer wall in a putative match, the physical angular vector continues consistently along the whole component. At every point of that normalization above \(a=c\) the transported cosine part is precisely \(+C_{\rm reg}\) or \(-C_{\rm reg}\) in the local regular axis frame. No logarithmic multiple is allowed there. In particular a divergent history of angular markings cannot kill a projected path at a finite interior configuration on this normalized component. The signed disk case for the outer wall is included.

## 1. The three determinant entries

In a frame put
\[
          W=\det(C,D),\qquad N=-\det(H,D),\qquad M=-\det(C,H).
\]
Under an angular change \(W\) is unchanged and the column \((N,M)^t\) transforms by the inverse matrix. The following local axis facts will be used. At an ordinary diagonal point write \(\delta=a-c=2x\), \(s=(a+c)/2=iz\). In a frame reached from the positive real side,
\[
        C=C_{\rm reg},\qquad D=\alpha \log\delta\, C+E_0,\qquad
                          2\pi i\alpha=\pm2 .                          \tag{2}
\]
The functions \(H,C,E_0\) are holomorphic and even in \(\delta\) near zero. Changing the initial logarithm changes at most the constant multiple of \(C\) in \(E_0\).

For (2), the ordinary angular average is the regular even solution, since the squared range at the axis is nonzero for all source points. In the companion integral of NTG-1 the two squared distances \(L,M_{\rm dist}\) have difference \(4xu\) for source radius \(u>0\). The logarithm along a simple circuit adds \(\pm2 C\), with one convention throughout the source compactum. This can be seen by the opposite doubled arc twist of the angular integral. Directly in the scaled integral, the coefficient of \(\log x\) at \(x=0\) is \(-(\pi i)^{-1}\cos(k\sqrt L)/\sqrt L\) at the coincident value: in the endpoint variable \(v=\cos\phi\) the singular integral has leading denominator \(\sqrt{4xu+Lv^2}\), and the prefactor is \(2/(\pi i)\). The regular solution of the axial equation is fixed by its axis value. To check the full expansion, one may use the ordinary regular singular expansion in the integral: the analytic numerator at the collision is expanded in even powers of \(v\) and integrated against \((v^2+\epsilon)^{-1/2}\), \(\epsilon=4xu/L\), up to a small fixed cutoff. The zero moment is an analytic term minus \(\tfrac12\log\epsilon\). For the higher moments \(I_j\) of \(v^{2j}\), integration of \(d(v^{2j-1}\sqrt{v^2+\epsilon})\) gives \(2j I_j=[v^{2j-1}\sqrt{v^2+\epsilon}]-(2j-1)\epsilon I_{j-1}\). This gives normally convergent analytic and log series by taking the cutoff below the analytic radius and \(|\epsilon|\) smaller than its square. All source constants can be uniform on the compact real support separated from the axis. The log coefficient therefore solves the axial equation and has the stated regular initial value, proving that it is \(\alpha C\). After subtraction the regular remainder is even, since its radial equation has only an even analytic forcing from the regular even coefficient differentiated against \(\log x\); the \(x^{-1}\) term first forces the linear coefficient to vanish and the Taylor recurrence then kills every odd coefficient. These germ statements continue along the diagonal in \(E\), using the same separated endpoint formula on compact paths. The diagonal is not deleted in the regular frame for these local results.

At a large positive real \(z\) with \(x=0\), the first entries have
\[
 C_1=\frac{e^{ikz}F_A(d)+e^{-ikz}F_A(-d)}{8\pi z}+O(z^{-2}),
                 \qquad H_1=e^{ikz}+O(z^{-1}).                         \tag{3}
\]
Indeed \(C\) uses the same compact density with the two signs of the free phase, divided by two. The second entries are their complex conjugates there. In particular \(M(s,0)\) is **not identically zero**. Otherwise the imaginary part of \(F_A(d)+e^{-2ikz}F_A(-d)\) would tend to zero, contradicting the strictly positive imaginary part of \(F_A(d)\) by averaging in \(z\). In this normalization the imaginary part is \(k\|F_A\|^2/(16\pi^2)\) by the physical optical identity. For instance the strong identity follows by the outgoing flux at infinity for the scattered wave applied to the exterior zero-extension layer, testing its trace \(-p\) with the pressure and using the real interior energy of \(p\); it also follows from the plane and outgoing cross terms in the total flux. The pattern is nonzero by Rellich and the nonvanishing incident trace. This step uses the actual coefficient-one plane and no smooth angular supplement.

For clarity about that normalization, with \(s_A=U_A-p\), \(q_A=\partial_\nu U_A\), the far field is \(F_A(d)=-\int_{\partial A}\bar p q_A\). The imaginary part of \(\int_{\partial A}\overline{s_A}\partial_\nu s_A\) equals \(\Im F_A(d)\), since \(\int_{\partial A}\bar p\partial_\nu p\) is real. The outgoing flux of \(s_A\) has the stated value.

Carry \(s\) once around just one of the two signed disks in \(E\), keeping \(\delta\) sufficiently small and fixed. Then
\[
                C\longmapsto -C,\qquad
           D\longmapsto -D+b C,\qquad b\in2\mathbb Z .                \tag{4}
\]
Indeed at the diagonal, each source has two simple square-root factors in the axis coordinate, one inside each disk. The single-rim turn reverses the sign of the cosine period. Uniqueness of the regular even axis solution transports this sign throughout the small chart, or one can carry the small angular average directly. The companion rule follows from the integral determinant-one monodromy, trivial modulo two, in the primitive regular and doubled companion frame. The calculation holds in the angular local system itself, without needing independence of the two vectors at every individual point. In particular \(M(s,0)\) changes sign, whereas \(W\) is single-valued.

## 2. Rank of the coefficient map

If \(W\equiv0\), use the zero set of **both** \(N,M\) on \(P\). It is frame independent and proper by (3). In (2), write \(N_0=-\det(H,E_0)\), so \(N=N_0-\alpha\log\delta\,M\). The zero set in question extends across the diagonal by the equations \(M=N_0=0\). These are invariant under regular frame changes there, or take the union of the closures of the nonvertical local branches of the zero sets away from the diagonal. All roots of (1) off the diagonal satisfy both equations in any transported frame.

Assume now \(W\not\equiv0\). Where it is nonzero put \(n_*=N/W,\ m_*=M/W\). We claim that the holomorphic two-form
\[
      \mathcal J=W\,dN\wedge dM-N\,dW\wedge dM+M\,dW\wedge dN
                             =W^3\,dn_*\wedge dm_*                    \tag{5}
\]
is **not identically zero**. It is single-valued on \(P\). It is meromorphic with at most a simple pole along the diagonal: in (2), \(W=\det(C,E_0)\), and inserting \(N=N_0-\alpha\log\delta\, M\) in (5) cancels all undifferentiated logarithms. This is a determinant with two rows of derivatives and one row of values, so proportional column additions make no other term.

Let \(p_0\ge0\) be the generic order of \(W\) along the diagonal. It is finite and even, and its leading coefficient \(w(s)\) is single-valued and not identically zero. Choose a regular diagonal chart with \(w M(s,0)\ne0\). Use
\[
   m_*=\delta^{-p_0}(f(s)+O(\delta^2)),\qquad f=M(s,0)/w(s),\qquad
   n_*/m_*=-\alpha\log\delta+L(s)+O(\delta^2),\quad L=N_0(s,0)/M(s,0).
\]
If \(p_0=0\), an identically zero Jacobian would imply \(f'=0\) by the coefficient of \(\delta^{-1}\) in \(d(n_*/m_*)\wedge dm_*\). This is impossible since \(f\not\equiv0\) changes sign in (4).

If \(p_0>0\), that same vanishing assumption at order \(\delta^{-p_0-1}\) would give
\[
                         p_0\,dL=\alpha\,df/f .                       \tag{6}
\]
Take a single-rim circuit avoiding the discrete zeros and poles of the diagonal coefficients. Such a circuit is possible by continuation along \(E\), with a small deformation of a compact representative; multiplying by a sign does not change the excluded set for \(f\). Now \(f\) changes sign, so the integral of \(df/f\) is an odd multiple of \(\pi i\). The change in \(L\) is an even integer by (4): \(E_0\) goes to \(-E_0+b C\) and \(M\) goes to \(-M\). Thus the left integral of (6) is an even integer, and the right one is an odd integer because \(2\pi i\alpha=\pm2\). This is impossible. It proves the rank assertion, without a separate lower bound on the axis determinant of the two angular periods.

## 3. Removing the unbounded set of angular labels on a physical component

Use the zero set of \(\mathcal J\) when \(W\not\equiv0\), extending by the local equation \(\delta\mathcal J=0\) in axis charts. One may delete any component contained entirely in the diagonal. If an arc of (1) meets \(W\ne0\), both \(n_*,m_*\) are constant on the arc, giving (5) zero on it. If an entire joint arc is in \(W=0\), then \(N=M=0\) there and again (5) vanishes. This proves the asserted analytic containment, including when the frame changes along the arc. Local analytic factorization in the surface now gives local finiteness of the projected curve branches. In particular one does not take an infinite union of unrelated level equations and presume that union analytic.

Consider a component containing a regular open part of a physical outer wall in a match. Use its normalization and delete temporarily the discrete preimage of the diagonal. The germ \(H+C=0\) on the starting arc continues on the normalization along every such path by the identity theorem with the continued frame. Around a loop the coefficient of the returning cosine combination must be the original one by NTG-3: subtraction gives a constant real linear relation on the actual physical arc, which was excluded there using the prescribed entire pair and the real axis Gram identity. Thus this marking is single-valued as a section on the punctured normalization. In fact at every point reached there, any **real** constant linear relation of \(C,D\) on the normalized germ is impossible by transporting it back to the starting physical arc. The matrices in both directions are real and invertible. One uses equality as germs, not independence at a point.

At an isolated diagonal preimage use a local uniformizing parameter \(\xi\), with \(\delta=\xi^j e_0(\xi)\), \(j\ge1\), \(e_0(0)\ne0\). A turn of \(\xi\) adds \(2\pi i\alpha j C\) to the local companion. Invariance of the coefficient vector forces its companion coefficient to vanish. Its remaining coefficient is \(\pm1\) since it was the physical primitive integral vector carried by unimodular matrices. The regular solution therefore extends through the point on this branch. This also proves uniqueness of the continuation at such a point in the normalization. On compact pieces of this normalized component the physical coefficients require only finitely many local frames with bounded integer entries, including near the diagonal. One can take such compact pieces over any compact subset of \(E\times E\) since local analytic normalization of a reduced curve is finite and proper.

A real terminal point on the wall of \(A\) need not belong to this open product. The computation does not bound the coefficients uniformly in shrinking neighborhoods of nonanalytic singular ends. It says nothing by itself about unrelated homology histories of a field with the same angular coefficients, or the number of joint arcs ending together. In the punctured full-continuation case an extra argument is required to extend the two-period frame to the enlarged product. The conclusion is a constraint on actual continuations and does not prove the original uniqueness assertion.
