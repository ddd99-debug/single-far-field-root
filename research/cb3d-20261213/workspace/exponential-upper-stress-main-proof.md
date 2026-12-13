# Exponential energy in every intermediate band for high frequency one-plane collisions with a convex member

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Consider distinct pairs with identical complete complex far fields at individual experiments \(k_j\to\infty,\ d_j\in S^2\). Put \(h=k_j^{-1}\). Use a fixed open ball \(L\) containing the frequency-independent housing of these comparisons with positive clearance, supplied in the appendix. Write \(V\) for the total of the member indicated below, extended by zero in its material. For a supporting point \(y\) of this member in unit direction \(N\), put \(r=N\cdot(x-y)\). The index \(j\) is understood. Suppose
\[
                    N\cdot\nu\ge b>0\quad\text{on the whole wall in }r>-\tau ,
                                                               \tag{E1}
\]
where \(\nu\) is material-outward and \(\tau,b\) are fixed. For **each** fixed \(-\tau<u<v<0\) there exists \(\delta>0\), possibly depending on this band and the sequence, such that eventually
\[
                \int_{L\cap\{u<r<v\}} |V|^2\,dx\ \ge\ \exp(\delta k_j).
                                                               \tag{E2}
\]
This holds in the following two settings.

1. \(V=U_A\) for any **fixed** original smooth \(A\), and the different opponents are arbitrary smooth convex original solids. Take directions \(d_j\to d\). Choose a fixed \(N\) sufficiently close to \(-d\) exposing a unique positively curved supporting point of \(A\), as in the appended superpolynomial theorem. Such choices exist arbitrarily close and (E1) holds for some \(\tau,b>0\). In particular on **any** fixed ball enclosing \(\bar A\) with positive clearance (not required to enclose opponents), the norm of \(U_A\) is eventually at least \(\exp(c k_j)\) for some \(c>0\), also for sequences without a prescribed direction limit.
2. \(V=U_{B_j}\) for the **varying** possibly nonconvex opponents to a fixed smooth everywhere positively curved convex reference \(A\). Use \(N=-d_j\), (E1) and the single upstream graph hypotheses through \(y=y_j\) of the first appendix, including (U1). Thus in the frame with vertical axis \(N\) one graph over a common disk has uniformly bounded equicontinuous gradients, exterior vertical rays above it and on a smaller central disk an \(L^2\) gradient translation bound \(C|s|^{1/2}\) for \(0<|s|\le h\).

These are necessary conditions. They leave the unrestricted problem open.

## Proof

### Local estimate

Suppose just that (E1) holds for the obstacle of \(V\) and that \(\int|V|^2\) is uniformly bounded on fixed compact outer annuli beyond the housing. This last bound is automatic for our matches: one member is convex, the elementary bound (2) of the appended support limit proof needs no inner radius for volume energy, and the totals agree outside by Rellich. We claim on every fixed larger ball \(L'\)
\[
 \int_{L'\cap\{r\ge v\}} (|V|^2+|h\nabla V|^2)
    + \int_{\text{wall}\cap\{r\ge v\}}|h\partial_\nu V|^2\,dS
       \ \le\ C\left(1+e^{-a/h}\int_{L\cap\{u<r<v\}} |V|^2\right)=:CE
                                                               \tag{E3}
\]
for some \(C,a>0\) and all sufficiently small \(h\). We may take the annuli and enlarged \(L'\) concentric with \(L\).

Use the zero-extension identities in the first appendix,
\[
 \frac{h^2}{2}\Delta|V|^2=|h\nabla V|^2-|V|^2,\qquad
 {\rm div}\left(\Re(h\nabla V\otimes h\nabla\bar V)-
           \frac{h^2}{4}\Delta|V|^2 I\right)=\tfrac12\nu|h\partial_\nu V|^2\,dS .
\]
In particular on smaller fixed strips or annuli the gradient energy is controlled by the volume mass on slightly larger ones, by testing the scalar identity with smooth cutoffs.

Let \(l=(v-u)/6\). Take \(\chi\) a product of a cutoff zero for \(r\le u+l\), one for \(r\ge u+2l\), and a radial cutoff one on \(L'\), zero outside a fixed larger ball. Both take values in \([0,1]\). On this larger ball use
\[
 s=r+\epsilon|x-y|^2,\quad n=\nabla s,\quad A_0=|n|^2,\quad s_0=u+4l,
\]
where \(\epsilon>0\) is fixed so small that \(0\le s-r<l\) there and \(n\cdot\nu\ge b/2\) on the wall there with \(r\ge u\). Write
\[
       p(s)=\exp[-(\lambda/h)(s_0-s)_+^4],\qquad
       g(s)=\int_{-\infty}^s p(t)\,dt,\qquad F'=g ,
\]
where \(0<h\le\lambda\le 1\) and \(\lambda\) will be fixed last. On the bounded range in question
\[
       p/g\le C_1(1+\lambda/h)
\]
by integrating over the preceding interval of length \((1+\lambda/h)^{-1}\), on which \(p(t)/p(s)\) is bounded below uniformly. Here \(C_1\) is independent of \(\lambda,h\). On this range \(g,p,h p',h^2p''\) are uniformly bounded. They are \(O(e^{-a/h})\) on the strip of derivatives of the first cutoff, since \(s\le s_0-l\) there (use half the exponent to integrate the far tail). The exponent \(a>0\) may be decreased.

Test the stress against \(\chi g(s)n\), integrating the Laplacian of \(|V|^2\) twice by parts onto the divergence of this vector field. Terms where derivatives hit \(\chi\) cost \(O(E)\). Indeed the outer transition is in a bounded-energy annulus and factors differentiated from \(g\) in the scalar term have the prefactor \(h^2\). The low transition has exponential smallness and the gradient there is estimated on a slightly larger strip within \(u<r<v\), using an outer annulus overlapping into the clearance of \(L\) for contributions near and outside its edge. We obtain
\[
 \tfrac12\int_{\text{wall}}\chi g(n\cdot\nu)|h\partial_\nu V|^2\,dS+
 \int\chi\left\{p|h n\cdot\nabla V|^2+2\epsilon g |h\nabla V|^2-
                       \tfrac{h^2}4\Delta^2 F(s)|V|^2\right\}\le CE .
\]
Expansion gives
\[
 \Delta^2 F(s)= p''A_0^2+2p'{\rm div}(A_0 n)+pR,\qquad
 R=\Delta A_0+2n\cdot\nabla\Delta s+(\Delta s)^2,
\]
since \(\Delta^2s=0\). Replace the first volume term by the square \(|h n\cdot\nabla(\sqrt p\,V)|^2\). The integral of the old term minus that of the square with weight \(\chi\) is
\[
 \frac{h^2}4\int\chi\big[(2p''-(p')^2/p)A_0^2+
                   2p'{\rm div}(A_0 n)\big]|V|^2
       +\frac{h^2}2\int p' A_0(n\cdot\nabla\chi)|V|^2 .
\]
This uses integration by parts on \(\nabla |V|^2\) with no wall cost. Hence the only remaining potential in the braces is
\[
 \frac{h^2}4 p\big[(\log p)'' A_0^2-R\big]|V|^2 .
\]
Its absolute coefficient is at most \(C_2(\lambda^2+h\lambda+h^2)g\), as \((\log p)''=-12(\lambda/h)(s_0-s)_+^2\). Finally testing the scalar identity by \(\chi g\) gives
\[
          \int\chi g|V|^2\le\int\chi g |h\nabla V|^2+O(E)
\]
because \(\Delta g(s)=p'A_0+p\Delta s\ge0\), with the same cutoff estimates. Fix \(\lambda\) small in terms of the test geometry and \(\epsilon\), then take \(h\) small. Absorb the potential using at most \(\epsilon\) of the gradient coefficient. The remaining terms have favorable signs, and \(g\ge v-s_0>0\) on \(r\ge v\). This proves (E3).

### Application to the one graph problem

If (E2) fails then along a subsequence \(h\log(2+\int_{L\cap\{u<r<v\}}|V|^2)\to0\). By (E3) we have the uniform upper bounds in the first appendix on every fixed ball in a smaller top slab. Shrink the central graph disk so the whole graph under consideration lies strictly within \(r>v\), using the gradient bound. Its graph conormal has the required uniform bound there. All the line tubes of (U3)–(U7) above this small graph, the gap chart and the fixed-height receiving planes localized to those tubes therefore have precisely the bounds used after the level argument in that appendix. The graph identification and gap contradiction there apply without any iteration or any mass hypothesis below the slab.

### Application to an arbitrary fixed reference and convex opponents

The same failure of (E2) gives uniform bounds on \(U_A\) in \(r>v\) on arbitrarily large fixed balls. In the second appendix the polynomial bound on the fixed reference can be localized to this region. We give the localization explicitly since no growth bound on the deep data follows from (E3).

Use the upper cap and fixed enclosure \(D\) of the second appendix at the chosen \(N\). Choose the cap smaller when necessary. The fixed-wall elliptic estimates give polynomial bounds in all fixed Sobolev norms of \(U_A\) on compact subsets of its closed exterior with \(r>v\), including up to the wall. The convex total \(U_D\) has the same bounds on its own closed exterior, which is contained in that of \(A\). Also \(U_A-U_D\) has polynomial bounds in the whole outer annulus enclosing \(D\) and the housing, by comparison to the convex opponent and fixed free elliptic estimates. This difference has no incoming semiclassical wavefront in a further ring by the smooth free outgoing cutoff representation from this annulus.

At the central point of the cap, every backward generalized ray in the exterior of \(D\) leaves in the half-space \(r\ge0\), including a tangency, since the supporting normal is \(N\). There are no further contacts by strict convexity. Up to a fixed sufficiently large outer ring the entire backward paths of a small receiving neighborhood therefore stay in \(r>v\) with positive margin and avoid any remote boundary. To see uniformity directly, start with points tending to the tip. A first backward hit, if any before the ring, must tend to the tip: a different limiting hit would give a segment from the tip to another point of the strictly convex body lying in the closed exterior. The reversed segment after reflection has limiting velocity with nonnegative \(N\)-component. Without a hit the same holds by the supporting tangent geometry and the exterior condition. Segment lengths before the ring are bounded. This proves the assertion by compactness, also for sequences tending to glancing. Shrink the patch of normals about \(N\) accordingly.

Consequently the receiving propagation proof included below applies locally to the difference with zero Dirichlet data on the agreement patch. In the lacunary time sum proof simply use the one fixed exterior, with no extra parameter, multiplying each summand by a fixed smooth spatial cutoff supported where the polynomial bounds hold, one on a neighborhood of the compact ray tubes and in the outer ring. This gives a distribution with the stated Sobolev bounds, homogeneous along the tubes, with commutator forcing supported off them. The fixed boundary propagation and time-frequency isolation use no estimates elsewhere. Thus the difference is rapidly decreasing in all fixed smooth norms on a smaller exterior neighborhood up to the wall. For the reflected-ray comparison from this neighborhood to the end, the outgoing directions \(e=d-2(d\cdot n_D)n_D\) have strictly positive \(N\)-component near the tip, and the entire free segments remain in the slab. The transfer of line measures is therefore unchanged.

The rest of the second appendix, from the patch of lines through the determinant argument to strict separation and the analytic gap contradiction, uses the fixed reference only on this patch (including the analytic lift, for which the local polynomial bounds suffice) and at the common end. All other volume estimates in those steps concern convex bodies. The same contradiction proves (E2).

For the last assertion about a possibly smaller enclosing ball of \(A\), if its norm were subexponential along a subsequence, choose a limiting direction and one such supporting cap. On an annulus in the ball with clearance from \(\bar A\) the scaled gradient has the same subexponential bound by the scalar identity. A cutoff of the scattered wave to zero inside that annulus represents the wave beyond it by the free outgoing kernel applied to an annular commutator. The costs on separated bounded sets grow only polynomially in \(k_j\), so the norm on the larger ball \(L\) is subexponential too. This contradicts (E2).

### First appendix. One graph and the two angular transforms

