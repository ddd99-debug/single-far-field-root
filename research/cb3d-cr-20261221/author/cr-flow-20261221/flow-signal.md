# How small pressure error controls the intersection coefficient

This author calculation uses the one-room geometry and notation of G1, K1 and F1. For each fixed smooth seam test \(\psi\) the actual first reentrant coefficient satisfies the estimate
\[
          |a_\psi(Y)|\le K_{\psi,\delta}\tau^{1-\delta},
       \qquad \tau=\sqrt\Phi\le1,\quad 0<\delta<1 .                    \tag{AI1}
\]
All constants are uniform on compact smooth families as in G7, K6 with transported tests. This improves the error power obtained just by optimizing (F4). The proof uses the actual physical field on the two sides of a cut. No control on the continuation of any approximate room solution is assumed.

## AI1. Physical jumps on a single cut

Write \(U=U_A\), \(\widehat U=U\circ M\), \(\chi_c=U|_\Sigma\). In \(G_D\), \(D=A\cap B\), use \(U\) on \(G_A=E\cup Q\cup\Sigma\), and \(\widehat U\) on \(MQ\). This is a piecewise solution with a possible jump only across \(S=M\Sigma\), from \(MQ\) to \(E\). Denote it by \(U_*\), and let \(n\) point from \(MQ\) to \(E\) there. Its jumps on this cut, in the indicated order, are
\[
          J_0=\widehat U-U=\chi_c\circ M,\qquad
          J_1=\partial_n(\widehat U-U).
\]
The values and normal derivatives on both sides are smooth up to the edge, since each field is the true solution exterior to its own smooth wall. In particular \(J_0\) vanishes at the edge. The difference \(\widehat U-U\) is outgoing in \(E\) with values \(J_0\) on \(S\) and \(-\chi_c\) on \(\Sigma\). These form an \(H^1(\partial E)\) function by their common zero edge values. By the right-angle Dirichlet-to-Neumann bound (G4),
\[
                   \|J_1\|_{L^2(S)}\le K\|\chi_c\|_{H^1(\Sigma)}.
\]
This uses the two **actual** fields and the common exterior problem with no incident difference.

By (G1) and smooth physical regularity \(\|\chi_c\|_2\le K\tau\) and all its fixed \(C^m\) norms are uniformly bounded, as are those of \(J_1\) on its own closed face. On smooth two-dimensional charts, including half charts, interpolation gives for every fixed \(m\) and every \(\delta>0\)
\[
                 \|J_0\|_{C^m(S)}+\|J_1\|_{C^m(S)}
                            \le K_{m,\delta}\tau^{1-\delta} .           \tag{AI2}
\]
For example, for a function with bounded \(C^q\) norm and \(L^2\) norm \(\eta\le1\), estimate its derivative of order \(m<q\) using the Taylor polynomial on an inward chart box of scale \(a\). Finite-dimensional norm equivalence for the scaled polynomial gives \(K_q(a^{q-m}+a^{-m-1}\eta)\), including at a one-sided boundary. Taking \(a=\eta^{1/(q+1)}\) and large \(q\) proves the bound with an arbitrarily small exponent loss. Apply it first to \(\chi_c\) and then to \(J_1\), distributing the loss twice. The same conclusion at zero error follows by continuity.

## AI2. Pairing the jumps with the outgoing singular test

Use \(W_\psi=W_0+W_1\) of F4, with \(W_0=\zeta(t)r^{-\nu}\sin(\nu\varphi)\psi(\theta)\), \(\nu=2/3\), and \(W_1\) of local finite energy and zero wall trace in \(G_D\). The pieces of \(V=Y-U_*\) have zero boundary values on the two buried faces and are outgoing outside a ball. Across the cut their jumps are \(-J_0,-J_1\). Bilinear Green pairing gives
\[
                \pi a_\psi(Y)=
             \int_S\big(J_0\partial_n W_\psi-W_\psi J_1\big)\,dS .      \tag{AI3}
\]
Here the integrals at the edge can be taken as cutoff limits. To check the identity use the cutoff \(\eta(t-u)\) and divergence calculation of F4 on both pieces. The outward boundary sum from the cut is \(\int_S\eta(-J_0\partial_n W_\psi+W_\psi J_1)\), with opposite face normals and no term at infinity. The volume term against \(\nabla\eta\) for \(Y\) alone tends to \(-\pi a_\psi(Y)\) as in (F5), whose moving-strip calculation uses only the near-edge equation. Each piece of \(U_*\) is \(O(r)\) and has bounded gradients near the edge, by zero physical trace there. Its contribution against \(W_0\) on that strip is \(O(e^{-(1-\nu)u})\) in the cylinder form, and the one against \(W_1\) tends to zero by local energy and angular Poincaré for \(W_1\). This proves (AI3) with the indicated cutoff.

For \(W_0\) both integrals are absolutely bounded by \(K_\psi(\|J_0\|_{C^1}+\|J_1\|_\infty)\) since \(W_0=O(r^{-\nu})\), \(\partial_n W_0=O(r^{-1-\nu})\) and \(J_0=O(r\|J_0\|_{C^1})\). The trace of \(W_1\) on \(S\) is bounded in \(L^2\) by restriction to \(MQ\) and the local energy norm. For its derivative term one may use the harmonicity of \(W_\psi\) at positive distance from the edge and an explicit interior bound. Cover the dyadic part \(a<r<2a\) of \(S\) near the edge by coordinate balls of radius \(c a\), with doubled balls in \(G_D\), uniformly bounded overlap and \(r\asymp a\) on the larger balls. The area of the strip is \(O(a)\). In the interior of this tube,
\[
                  |L W_0|\le K_\psi r^{-1-\nu}.
\]
Indeed the flat transverse leading term is harmonic and the coefficient and curvature corrections cost at most one derivative order less than the flat second derivatives. Ordinary scaled interior \(H^2\) estimates for \(L W_1=-L W_0\) and the scaled trace inequality give
\[
 \|\partial_n W_1\|_{L^2(S\cap\{a<r<2a\})}
   \le K\left(a^{-1/2}\|\nabla W_1\|_{L^2(T_a)}
        +a^{-3/2}\|W_1\|_{L^2(T_a)}
        +a^{1/2}\|L W_0\|_{L^2(T_a)}\right),
\]
where \(T_a\) is an enlarged comparable annulus inside the exterior. One may enlarge to the full angular sector in the first two terms and apply angular Poincaré to bound the second by a constant times the enlarged first term. The last term is \(O_\psi(a^{1/2-\nu})\), using the \(O(a^2)\) volume of the tube annulus. Hence the left side is \(O_\psi(a^{-1/2})\) for \(a\le1\), with constants also using the local energy bound of \(W_1\). Pairing against \(J_0\) gives \(O_\psi(a\|J_0\|_{C^1})\) on each annulus by its area and seam vanishing. The dyadic sum is finite. Away from the edge the test face lies a positive distance inside the exterior, with ordinary smooth estimates.

The local \(H^1\) norms of the corrections \(W_1\) are uniform on the indicated families, since the singular residuals in F4 have the uniform test-space bounds proved there and the Lipschitz exterior energy inverses stay bounded by pulled-back continuity. All chart, cutoff and overlap estimates have the same uniformity. Thus (AI3) and (AI2) prove (AI1). In particular every nonzero selected coefficient yields a power lower bound on the actual pressure error under these priors. This is a one-way estimate and does not control the physical trace by finitely many projections.
