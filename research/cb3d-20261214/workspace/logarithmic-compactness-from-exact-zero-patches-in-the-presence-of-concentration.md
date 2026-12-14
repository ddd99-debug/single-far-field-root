# Compactness at a logarithmic cost from exact zero patches, including concentration

## Statement

Consider the original three-dimensional sound-soft experiment with fixed \(k>0\), unit direction \(d\), the coefficient-one incident \(p=e^{ikd\cdot x}\) and outgoing correction with far term \(e^{ikr}F(\theta)/(4\pi r)\). Each solid is nonempty, bounded, open and connected with connected compact smooth one-sided embedded complete boundary and connected own exterior, of arbitrary topology.

Use any analytic solid \(D\), its total \(U\), and a point \(b\) with \(q(b)=\partial_nU(b)\ne0\), \(n\) the material outward normal. Take a sufficiently small fixed \(t>0\). Write \(\Sigma\) for the inner parallel plate bounding \(H\), \(x_*=b-tn(b)\), \(f=U|_\Sigma\) by analytic continuation. Consider fields \(V_j=p+\) outgoing solving Helmholtz outside \(\bar H\) with traces \(g_j\). For simplicity take them smooth up to the plate, with no uniform smoothness required. Suppose
\[
                    g_j\rightharpoonup f\quad\text{in }L^2(\Sigma).
                                                                    \tag{1}
\]
In particular this allows concentration of the square norms. Let \(\rho\) be a fixed smooth complex multiplier near \(x_*\). The one extra trace estimate is
\[
            \|\log^\tau(2+|D_u|)\,[\chi(\bar g_j-\rho g_j)]\|_2\le C,
                                \qquad \tau>1 .                       \tag{2}
\]
This uses a fixed smooth coordinate disk \(u\) at \(x_*\), a smooth compact cutoff \(\chi=1\) near the point and the Fourier multiplier \(\log^\tau(2+|\xi|)\). In particular any positive local Sobolev order on this one row suffices.

Use the pair \((U^+,U^-)=(U,\bar U)\) holomorphically continued from real points. For every unit tangent \(v\) at \(b\), take the intersection with the complexified wall at \(\lambda_* = t+O(t^2)\) on \(Z=x_*+\lambda(n(b)+iv)\). Assume
\[
 \partial_\lambda(U^--\rho(x_*)U^+)(Z)\ne0\quad
                             \text{at that intersection}.             \tag{3}
\]
This is the test of R2494. If \(\rho=\bar f/f\) it suffices that the following hold on the true wall at \(b\), writing \(q=R e^{i\phi}\) and \(l\) a unit tangent perpendicular to the phase gradient:
\[
 \nabla_\Gamma\phi\ne0,\qquad
   3\nabla_\Gamma^2\phi(l,l)\ne\Delta_\Gamma\phi+
                            2\nabla_\Gamma\log R\cdot\nabla_\Gamma\phi.
                                                                    \tag{4}
\]

Suppose each \(V_j\) has a smooth two-dimensional real zero patch through \(b_j\to b\), possibly shrinking with no uniform geometric bounds. Then
\[
           g_j\longrightarrow f\ \text{in every }L^p,\quad 1\le p<2,
                   \quad\text{on a fixed neighborhood of } x_* .       \tag{5}
\]
There is also strong \(L^2\) convergence there if the local squared moduli are uniformly integrable. Even without that addition the area on this neighborhood where \(g_j=0\) tends to zero. Thus for true inner scatterers contained in \(H\), positive area of contact bounded below in **every** fixed neighborhood of \(x_*\) is incompatible with an exact second exposed wall through \(b_j\), under (1)–(3). Equality of the full far columns gives these zeros by Rellich on the unbounded common fluid, followed by taking the trace. This use of the theorem needs no matching condition on hidden fluid. It applies in particular to enclosing competitors converging in wall Hausdorff distance to \(\partial D\), with the inner obstacles strictly inside the competitors.

There is no assumption of real modulation, periodicity, box bounds on the absolute traces, or pointwise control of either propagated field on approach to the plate. The conclusion concerns positive-area loss and need not exclude a single point. The logarithmic row estimate and the other assumptions are not deduced here for arbitrary original pairs. General CB is open.

## Proof

### The lines and the two fields

Use analytic boundary regularity and continuation of the zero Dirichlet field in a collar of \(\Gamma=\partial D\). Near \(b\) both components divide by a common analytic defining function, with locally nonzero quotients. The derivative ratio, second over first on that wall, is the holomorphic continuation of \(e^{-2i\phi}\). For (4) use tangent graph coordinates centered at \(b\). The intersection has tangent coordinates \(i(t+c(v)t^2)v+O(t^3)\) with \(c(v)\) real by the quadratic graph term. The continued phase there is
\(\phi+i(t+c(v)t^2)\phi_v-t^2\nabla_\Gamma^2\phi(v,v)/2+O(t^3)\).
The phase of \(f(x_*)\) modulo \(\pi\) is
\(\phi-t^2(\Delta_\Gamma\phi+2\nabla_\Gamma\log R\cdot\nabla_\Gamma\phi)/6+O(t^3)\).
Indeed \(U_{nn}\) and \(U_{nnn}+\Delta_\Gamma q\) are real multiples of \(q\) by the Helmholtz equation in signed distance and its first normal derivative. Equality of phases modulo \(\pi\) along a sequence \(t\downarrow0\) forces a limiting \(v=\pm l\) by the imaginary part, then contradicts the second inequality by the real part.

Use a plate chart \(x=X(u)\), \(G=X'^tX'\), and write
\[
 e\in S^1,\qquad a=(e^tG^{-1}e)^{1/2},\qquad
 v=X'G^{-1}e/a,\qquad Z=x+s n_x+\lambda(n_x+iv),
\]
where \(n_x\) is the outer normal. We take \(0<s\le t\). The reference intersections are at \(\lambda_*(s,u,e)=t-s+O((t-s)^2)\) and are simple for each entry. Write \(\lambda_0(u,e)=\lambda_*(0,u,e)\). On \(0\le s\le s_0\) for small fixed \(s_0\), use \(\lambda\) in a fixed disk about \(t\) containing these roots with room, inside \(|\lambda-t|<t/3\). By (3) the reference row
\[
                          W=U^--\rho(x)U^+
\]
has a uniformly isolated simple root there in the sense of small disks about \(\lambda_*(s,u,e)\). We can use different small disks for different parameters with uniform radii and boundary margins. Work in a sufficiently small fixed footprint around \(x_*\).

Put \(d_j=g_j-f\), \(d_j^+=d_j,\ d_j^-=\bar d_j\). The signed differences \(A_j^\pm=V_j^\pm-U^\pm\) are the continued combined potentials
\[
 A_j^\pm=B^\pm(2I+L^\pm)d_j^\pm,\qquad
 B^\pm(Z,y)=(\partial_{n_y}\mp i\eta)
               \frac{e^{\pm ik\sqrt Q}}{4\pi\sqrt Q},\quad
          Q=(Z-y)^2,\quad \eta>0.                                    \tag{6}
\]
Here squares are bilinear. We use the smooth exterior jump \(I/2+K^\pm\), with inverse \(2I+L^\pm\), and \(K^\pm,L^\pm\) of order \(-1\). For the combined layer see [Chandler-Wilde et al., Section 2](https://centaur.reading.ac.uk/28187/1/Numerical-asymptotic%20boundary.pdf#page=38). The plate kernel of \(K\) starts at inverse distance by the quadratic vanishing of the normal displacement and has the smooth polar expansion giving this order by rescaling annuli. The compact perturbation is injective by exterior uniqueness and the interior impedance problem from the jumps. The inverse assertion follows by the elliptic parametrix or iteration of the inverse identity, using bounded inversion on every Sobolev space. Thus \(L^\pm d_j^\pm\) tend to zero in any \(H^c\), \(c<1\).

For \(s\le s_0\) we have
\[
 Q/(2\lambda)=s+(|x-y|^2+s^2)/(2\lambda)
                  +(1+s/\lambda)n_x\cdot(x-y)+i v\cdot(x-y),
\quad
 |Q|\ge c_t(s+|x-y|^2+|v\cdot(x-y)|).                                \tag{7}
\]
Indeed the normal dot product is \(O(|x-y|^2)\) on the compact plate. First use the real part for small \(t\), then the imaginary part. Use the two near-positive roots of \(2\lambda\) and \(Q/(2\lambda)\). These determinations come from the real exterior by straight \(\lambda\)-segments from zero at \(s>0\). The argument also applies near \(\lambda_*(s,u,e)\) on the rest of the path, by the displayed approximation for that root and the strictly free real endpoint at \(s=t\). The reference continuations agree by following the same paths inside the collar. Thus each difference tends smoothly to zero on the required compact path portions at positive clearance, by (1).

There is a common root near the reference root at \(s=s_0\), and for all \(s\) between \(s_0\) and \(t\). Indeed near \(b\) the plus field has a simple zero graph over a fixed complex tangent disk for large \(j\). The intersection with the moving real patch projects to an open real subset by transversality to the fixed normal, however small the patch. Hence the other entry vanishes on this graph. Follow the simple plus roots to \(s=s_0\) by overlapping boxes and analytic identity. In particular for any individual \((u,e)\) where \(W_j=W+A_j^--\rho A_j^+\) stays sufficiently close to \(W\) on the disks all the way from \(s_0\) down to \(s>0\), the simple row root at that \(s\) is a common zero. This follows by analytic identity in the displacement variable along that interval with \((u,e)\) fixed. No regularity of a limiting root graph is needed.

### A square integral and its local suprema

Let \(D_s=s\partial_s\) at **fixed** \(u,e,\lambda\). Take \(s_0\) dyadic, \(I_n=[2^{-n-1},2^{-n}]\), \(h_n=2^{-n/2}\), and use the squared norm
\[
              \int |T(s,u,e)|^2\,du\,de\,\frac{ds}{s^{3/2}},
                             \qquad 0<s\le s_0 .                      \tag{8}
\]
The measure \(de\) is angle length. For each \(n\) partition the angles into intervals of length comparable to \(h_n\). For each interval, with center \(e_0\), tile the spatial chart using rectangles of sides \(h_n^2,h_n\) along \(e_0,e_0^\perp\). Use whole rectangles meeting a smaller disk inside the chart. Take \(s_0\) sufficiently small for fixed enlargements of these rectangles and angular intervals to lie in the available coordinate region. A cell \(C\) consists of a rectangle \(R_C\), the angular interval and \(I_n\). Write \(M_C(T)\) for the supremum of the modulus over the cell and over a closed \(\lambda\) disk containing the row disks in its interior. Reserve a slightly larger available \(\lambda\) disk. We will use
\[
 \sum_{n,C\text{ at }n}|R_C| M_C(D_s A_j^\pm)^2\le C_1,\qquad
 \sum_{n,C\text{ at }n}|R_C|(1+n)^{2q_0}
       M_C(D_s(A_j^--\rho A_j^+))^2\longrightarrow0                   \tag{9}
\]
for any fixed \(1<q_0<\tau\). Here each summation runs over all \(n\) in (8) and all cells at that \(n\). In (9) use the sums with one count per spatial rectangle and angular interval at each displacement scale. The weight \(|R_C|\) results from \(h_n\) of angle and \(h_n^{-1}\) from integration in \(s\). These estimates also control first \(\lambda\) derivatives on smaller disks by Cauchy's formula.

We give the kernel and square estimates. Use smooth spatial cutoffs, localizing both arguments of (6) with margins. Pieces supported away from the diagonal give \(O(s)\) after \(D_s\), with all fixed spatial and angle derivatives, and tend to zero for fixed \(s\). Write \(y=X(u-z)\), \(z_1=e\cdot z,\ z_2=e^\perp\cdot z\). Give \(s,z_1\) weight two and \(z_2\) weight one. The weight-two part of \(a Q/(2\lambda)\) is
\[
                          a s+i z_1+c z_2^2,\qquad \Re c>0 .
\]
This follows by Taylor expansion and (7), with the real-part estimate there. All coefficients in what follows are smooth in \(u,e\) and holomorphic in \(\lambda\) on the disk. The leading kernel of \(B^\pm\), including the area factor, is
\[
                      A(u,e,\lambda)(a s+i z_1+c z_2^2)^{-3/2},
                               \qquad A\ne0                           \tag{10}
\]
before spatial cutoffs. Indeed the first term is \((Z-y)\cdot n_y/(4\pi Q^{3/2})\), its numerator starting at \(\lambda\), and the remaining kernel is \(O(1+|Q|^{-1/2})\). The sign has disappeared from (10).

After \(D_s\), errors from (10) have operator norms \(O(\sqrt s)\) from spatial \(L^2\) to spatial \(L^2\), uniformly in angle and disk. The same bounds hold for the commutator of \(D_s B^\pm\) with \(\rho\), and for the difference of signs. They persist under the scaled output derivatives needed for suprema:
\[
       s\partial_{u,e},\quad \sqrt s\,\partial_{u,e^\perp},
               \quad \sqrt s\,\partial_{\arg e}, \quad D_s              \tag{11}
\]
and their fixed finite products. Indeed use annuli \(|z_1|^{1/2}+|z_2|\asymp H\) at dyadic radii \(H\ge\sqrt s\), including an inner box at \(\sqrt s\). On each the unscaled kernel after subtracting (10) costs \(C H^{-2}\), also with the derivatives in (11), by the weighted Taylor expansion with (7). The first \(D_s\) improves this to \(Cs H^{-4}\): scale \(s=H^2 S,\ z_i=H^{3-i}Z_i\), where differentiation in \(S\) costs a bounded constant on an outer annulus, and \(S\) is separated from zero in the inner box. At fixed input coordinates the scaled spatial derivatives respect these bounds. Changing the angle costs at most \(C/H\) per derivative since it rotates the two different scales. In a commutator the smooth multiplier difference supplies the same extra \(H\), also after scaled differentiation. The spatial integral bounds on either side sum \(C\sum_{H\ge\sqrt s}s/H=O(\sqrt s)\). For the input-side bound with variable output coefficients one uses the same boxes in the coordinate difference at the fixed angle. This proves the norm estimates by the two integral bounds. Truncating (10) away from the local chart after \(D_s\) costs \(O(s)\) in the needed bounds: the untruncated tail is \(O(s)(|z_1|+z_2^2)^{-5/2}\), integrable there. For angle derivatives of this tail of arbitrary order one can keep the input and output in fixed compact disks. On the full space a single angle derivative is also integrable, since the worst extra factor grows like \((|z_1|+z_2^2)^{1/2}\). Only one such derivative is needed.

For (10) on the whole plane the spatial symbol after \(D_s\), with Fourier convention \(e^{-iz\cdot\xi}\), is
\[
 m=-C(u,e,\lambda) a s|\xi_1|{\bf1}_{\xi_1<0}
           \exp[-a s|\xi_1|-b_0\xi_2^2/|\xi_1|],\qquad
 b_0=1/(4c),\quad C\ne0 ,                                               \tag{12}
\]
where \(\xi_1=e\cdot\xi,\ \xi_2=e^\perp\cdot\xi\). This follows by the Laplace integral for the inverse power followed by a Gaussian integral. The Laplace weight of order \(1/2\) cancels the inverse half-power from the Gaussian. With \(L=|\xi|\ge1\), (12) is bounded by
\[
                   C' s L\exp[-c'(sL+L\sin^2\vartheta)]
\]
on the negative half, \(\vartheta\) the angle to \(-\xi\). This remains true with smaller \(c'>0\) for any fixed unscaled derivatives on the spatial coefficients, the scaled spatial derivatives on the output including the Fourier exponential, a fixed number of \(D_s\)'s and one scaled angular derivative. Near the central direction the scaled spatial factors are bounded by \(sL,\sqrt s L|\sin\vartheta|\), and the angular differentiation costs at most polynomial factors in \(\sqrt{s L},\sqrt L|\sin\vartheta|\). Away from it the Gaussian absorbs the factors, including inverse powers of \(|\cos\vartheta|\) near its zeros. For \(L<1\) the needed bounds are \(C s\), using at most one angular derivative. Differentiating the Gaussian once near \(\xi_1=0\) is controlled by the factor \(|\xi_1|\) and the exponential.

Consequently the angular square integral of each such symbol is bounded for \(L\ge1\) by \(C(sL)^2 e^{-c'sL} L^{-1/2}\). Integrating in (8) with additional weight \((1+|\log s|)^{2q}\) costs at most \(C_q\log^{2q}(2+L)\) for any \(q\ge0\). This is immediate by \(sL\) substitution. Thus the operator to this weighted norm is bounded from the corresponding logarithmic spatial \(L^2\) norm. For variable coefficients first Fourier transform the output coefficient of the symbol in \(u\) after a fixed smooth cutoff. Its shift \(\kappa\) then gives the same bounds with arbitrary decay in \(\kappa\) by spatial derivatives. Apply Plancherel for each shift and integrate the estimates in \(\kappa\). Smooth input localization is bounded on logarithmic spaces by the same shift argument. The \(O(\sqrt s)\) errors satisfy the weighted bounds even from ordinary \(L^2\).

Finally use the one-dimensional \(H^1\) supremum inequality successively on the normalized cell coordinates, requiring at most one derivative in each. The fixed spatial directions of each rectangle, after scaling, are bounded combinations of the two spatial derivatives of (11) since \(|e-e_0|=O(\sqrt s)\). If differentiated by the scaled angular derivative the coefficients are still bounded. Use \(\log s\) for displacement and the holomorphic disk square mean on the larger \(\lambda\) disk. Summing, using bounded overlap and the cell measure described above, gives the corresponding sum of squared suprema. This proves the first part of (9). For the second, write the principal row input as \(\bar d_j-\rho d_j\) using the common kernel and commutation. Localized, it tends to zero in the space with logarithmic exponent \(q_0\) by (1), (2): the high-frequency tails are uniformly small and bounded frequencies converge by compact support and weak convergence. Terms with \(L^\pm\) tend to zero there as well. The sign and commutation errors have uniformly small tails at \(s=0\) by the \(\sqrt{s}\) bound and converge on compact intervals by smoothing. This proves (9).

### The discarded cells and what the common zero gives elsewhere

Fix \(0<\alpha<q_0-1\). By (9) select numbers \(\epsilon_j\to0\) so that the following cells, called bad at their own scale, have total rectangle area tending to zero, counted with all repetitions:
\[
 \begin{split}
 M_C(D_s(A_j^--\rho A_j^+))&>\epsilon_j (1+n)^{-q_0}
       \quad\text{or}\\
 M_C(D_s A_j^+) &>(1+n)^\alpha .
 \end{split}                                                         \tag{13}
\]
For the first take for instance the fourth root of the weighted sum plus \(1/j\). For the second use the first sum of (9) at large \(n\), and convergence on fixed compact intervals.

Discard **also** every point \((s,u,e)\) under such a cell, meaning that \(u,e\) are in its rectangle and angular interval and \(0<s\le2^{-n}\). This covers all the points for which passage to the root might have failed at some earlier, larger \(s\). On the complement, called good, along the portion from \(s_0\) down to the given \(s\), the row perturbation tends uniformly to zero by summing its logarithmic displacement derivative and using \(q_0>1\). This includes the smaller-disk \(\lambda\) derivatives. Hence there is a simple common root \(\lambda_j(s,u,e)\) with \(|\lambda_j-\lambda_*|=o(1)\) uniformly there, by the continuation argument. At a good point in \(I_n\),
\[
 \begin{split}
        |\partial_\lambda V_j^+|&\le C(1+n)^{1+\alpha},\\
        |D_s\lambda_j|&\le C(s+ M_C(D_s(A_j^--\rho A_j^+))).
 \end{split}                                                         \tag{14}
\]
The first bound follows by integrating the derivative in (13) from \(s_0\) and applying Cauchy's formula. The second is implicit differentiation of the row with derivative bounded away from zero. The derivative is computed by local continuation at the point, independent of the other cells.

On the good set one therefore has
\[
                     (D_s A_j^+)(s,u,e,\lambda_0(u,e))
                           \longrightarrow0\quad\text{in (8)} .        \tag{15}
\]
To verify this, first evaluate at \(\lambda_j\). Differentiate the common plus zero. The reference displacement derivative is \(O(s)\), and the other term is bounded by the product of the two bounds (14). The contribution involving the row derivative tends to zero by \(1+\alpha<q_0\) and (9). The \(C s(1+n)^{1+\alpha}\) bound has arbitrarily small squared integral on \(s\) sufficiently small, while the left side at \(\lambda_j\) tends to zero on each fixed compact displacement interval. To change evaluation to \(\lambda_0\) costs at most \((o(1)+Cs)\) times a constant times \(M_C(D_s A_j^+)\) by smoothness of the reference root and Cauchy's formula. Use (9) and compact-interval convergence once more.

### Testing in the presence of concentration

Write \(T\) for a **frozen** transform (12) with parameters taken at one point \(u_0\) of the patch and \(\lambda=\lambda_0(u_0,e)\). It is a Fourier multiplier at each \(s,e\). It is bounded from \(L^2\) into (8), over the whole spatial plane. For arbitrary functions \(|h_j|\le1\) of fixed bounded support,
\[
                      \|{\bf1}_{\rm discarded} T h_j\|_{(8)}\to0       \tag{16}
\]
uniformly, including in the frozen point. Indeed consider one bad cell of spatial sides \(H^2,H\), \(H=h_n\). Split the input along a fixed large dilation of that rectangle about its center. The near part has squared input norm at most \(C|R_C|\). Apply the full square bound, at all angles and scales. On the far part, for \(u\in R_C\), angles within \(O(H)\) of the central one and \(s\le H^2\), the kernel of \(T\) is bounded by
\[
                  C s(s+|z_1|+z_2^2)^{-5/2}.
\]
The far inputs have \(|z_1|^{1/2}+|z_2|\ge c H\) in these coordinates by the angular width. Integrating on dyadic boxes costs at most \(Cs/H^2\). Its square integrated against \(ds/s^{3/2}\) up to \(H^2\) costs \(C/H\), canceled by the angular width. Thus both terms cost \(C|R_C|\) in squared integral even with **all** smaller scales included. Sum (13). This step uses bounded test functions, without any equiintegrability of \(|d_j|^2\).

The frozen symbol can be normalized by a bounded strictly positive smooth angular weight \(w(e)\), uniform in the frozen point, so
\[
       \int_0^{s_0}\int_{S^1} w(e)|m(s,e,\xi)|^2\,de\,\frac{ds}{s^{3/2}}
                       \longrightarrow 1\quad (|\xi|\to\infty)         \tag{17}
\]
uniformly in direction. Indeed put \(L=|\xi|,\ s=\eta/L\) and \(\vartheta=y/\sqrt L\) about \(-\xi/L\). The measures cancel the powers of \(L\), and the limiting squared multiplier is
\[
               |C|^2 a^2\eta^2
                  \exp[-2a\eta-2\Re b_0\, y^2]
\]
at the central angle. Its integral with measure \(d\eta\,dy/\eta^{3/2}\) is smooth in that angle, bounded and bounded below away from zero. Take its reciprocal for \(w\). Dominated convergence with uniform tails follows from the bounds after (12), since on the relevant half circle \(|\sin\vartheta|\ge 2|\vartheta|/\pi\).

Fix an arbitrarily small coordinate disk of radius \(\delta\) centered at \(u_0\) and compactly inside the footprint. Let \(\psi\) be a smooth cutoff there, \(0\le\psi\le1\). Put \(b_j^{\rm loc}=\psi d_j\), using ordinary coordinate measure. We have
\[
       \limsup_j\|{\bf1}_{\rm good} T b_j^{\rm loc}\|_{(8)}
                     \le C\delta\limsup_j\|b_j^{\rm loc}\|_2.            \tag{18}
\]
Indeed (15) is unchanged upon multiplication by \(\psi\). Commute through (6), using the estimates above for the commutator and smoothing terms, which tend to zero in (8) for each fixed cutoff. Divide out the factor two and replace \(D_s B^+\) on this input by (12) at \(\lambda_0(u,e)\): again the errors tend to zero. In a disk of twice the radius the difference with the frozen symbol factors as the coordinate displacements times symbols obtained by integrating spatial coefficient derivatives on the segment from \(u_0\). Those operators are uniformly bounded into (8), by the same proof for (12) with a fixed surrounding cutoff, and multiplication at the output costs \(C\delta\). Outside twice the disk the frozen output tends to zero in (8) on the whole plane. For fixed \(s>0\) this follows from weak convergence and square integrability of its kernel there against the bounded input support. At small \(s\) the separation gives an integrable squared bound with factor \(s^2\) from the kernel in (16), with constants allowed to depend on \(\delta\). Thus one may include the whole exterior of the footprint among good points as well. This proves (18) with leading constant independent of disk size and cutoff derivatives.

Now take \(h_j=b_j^{\rm loc}/|b_j^{\rm loc}|\) where nonzero and zero elsewhere. Plancherel and (17) give
\[
       \|b_j^{\rm loc}\|_1
       =\int w(e)\,\overline{T h_j}\,T b_j^{\rm loc}
                                    \,du\,de\,\frac{ds}{s^{3/2}}+o(1).
\]
Indeed the multiplier error applied to \(b_j^{\rm loc}\) tends to zero in \(L^2\) by the high-frequency limit and weak convergence on a fixed support for bounded frequencies. The discarded part of the integral tends to zero by (16), the full square bound and (1). The good part costs at most \(C\delta\|h_j\|_2\|b_j^{\rm loc}\|_2+o(1)\), by the estimates proving (18), with \(\|h_j\|_2\le C\delta\).

Cover a fixed smaller footprint by such disks and a smooth nonnegative partition with bounded overlap and \(O(\delta^{-2})\) disks. For each fixed \(\delta\) sum the last bounds **before** passing to the limit, using the pointwise-in-\(j\) bound \(C\delta\|b_j^{\rm loc}\|_2+o(1)\) in the proof of (18). By Cauchy-Schwarz the sum has upper limit at most \(C\delta\), since the sum of the squared localized input norms is bounded. Let \(\delta\) decrease to zero. This proves local \(L^1\) convergence. Interpolation proves (5), and uniform integrability gives the last \(L^2\) assertion. Since \(f\ne0\) near \(x_*\) by Taylor expansion, the contact area assertion follows.

For the enclosing-wall application the connected own exterior of the outer obstacle gives exposure in strict nesting. There are points of that wall tending to \(b\) by Hausdorff convergence, and the inner field vanishes on their patches by the full complex equality. The argument has not turned the logarithmic estimate into an unconditional physical bound.
