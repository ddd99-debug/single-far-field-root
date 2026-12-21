# A real local descent step when the physical error concentrates at the seam

Author calculation for CR VI. This is an alternative to radial moments that kill the leading local response. It gives a fixed relative gain and all-order motion costs under a testable hypothesis on the actual physical traces. It also identifies which part of the error cannot be removed by a bounded finite collection of these increments. Existence of a family meeting the concentration hypothesis is not asserted.

## D1. Setup and statement

Use a compact smooth one-room family as in G7, the same fixed envelope \(O\), \(E,\Sigma,\Gamma\), one safe reference chart for buried heights and the same unit plane wave. Let \(C=i\,\mathrm{Id}+J\) with \(J\) compact and with the positivity and symmetry required for (G1)–(G3). In particular the single coded impedance of (C3) is allowed. Let \(t=(t_1,t_2)\) be the complex auxiliary traces, \(\Phi=\langle t,Ht\rangle\) the fixed objective, and \(\tau=\sqrt\Phi\). Here \(\langle a,b\rangle=\sum_j\int\overline{a_j}b_j\). The physical trace vector is
\[
            \chi=(\Re U_A|_\Sigma,\Im U_A|_\Sigma)\in L^2(\Sigma;\mathbb R^2).
\]
Use the actual exterior pressure \(g=sG(\theta)+O(s^{2-1/16})\) of (R4), with \(s\) the face distance to \(\Gamma\) in \(\Sigma\), \(\theta\) arclength on \(\Gamma\), and \(G\in\mathbb R^2\) smooth. No global nonvanishing or spanning assumption on \(G\) is required. Write \(dS_\Sigma=j(s,\theta)\,ds\,d\theta\), with \(j(0,\theta)=1\), in a small fixed collar \(0<s<s_0\).

Take any sequence of such configurations with \(\tau>0,\ \tau\to0\), and a scale \(r\to0\) with \(r=\tau^{o(1)}\), meaning \(\log r/\log\tau\to0\). Use the rescaling
\[
      \mathcal D_r f(x,\theta)=\sqrt{r\,j(rx,\theta)}\,f(rx,\theta)
          \quad(0<x<s_0/r)
\]
and zero outside the indicated interval. It preserves the \(L^2\) norm on the collar. By (G1), \(X_r=\mathcal D_r\chi/\tau\) is bounded, so pass to a subsequence where
\[
            X_r\rightharpoonup X
        \quad\text{in }\mathcal H=L^2((0,\infty)\times\Gamma;\mathbb R^2).
\]
All assertions refer to this subsequence. Let \(\Pi_G\) be pointwise projection onto the real span of \(G(\theta)\), zero where \(G=0\). Put \(a=\|\Pi_GX\|_{\mathcal H}\).

For every fixed smooth real profile \(P\) with compact support inside \((0,\infty)\times\Gamma\), use the actual buried normal speed
\[
 h(y,\theta)=\tau r^{-3/2}P(y/r,\theta),\qquad
 K_P(x,\theta)=\frac{G(\theta)}{\pi}\int_0^\infty
                     \frac{xy}{x^2+y^2}P(y,\theta)\,dy .                  \tag{D1}
\]
Here \(y\) on the buried wall is the smooth coordinate defined in D2, positive into the buried side. The speed is measured out of the room. Convert this speed to a reference height increment by the exact first-variation change of coordinates, and take the whole increment once, as a finite step in that chart. Denote the new objective by \(\Phi'\). Then
\[
 \begin{split}
 \|\Delta w\|_{C^m}&\le C_{P,m}\tau r^{-3/2-m}=\tau^{1-o(1)}
                    \ \text{as an upper bound for each fixed }m,\\
 \frac{\Phi'}{\Phi}
      &\longrightarrow 1-8(X,K_P)_{\mathcal H}+4\|K_P\|_{\mathcal H}^2\\
      &=1-4a^2+4\|\Pi_GX-K_P\|_{\mathcal H}^2 .                         \tag{D2}
 \end{split}
\]
The closure of the response profiles \(K_P\) is the range of \(\Pi_G\). Consequently \(a\le1/2\), the infimum of the limiting ratios is \(1-4a^2\), and a strict limiting gain is possible whenever \(a>0\). For \(a>1/(2\sqrt2)\) a single fixed profile suffices for an actual halving on every sufficiently late member of the sequence. This is a costed sufficient condition on an actual sequence, without a claim that the construction in the prompt supplies it.

## D2. A compact remainder for the actual traces

In fact the comparison to the physical trace is stronger than norm equivalence for concentrating errors. With the real vector \(\chi\) included in the complex trace space,
\[
                    \|t-2\chi\|_{H^{1/2}(\Sigma)^2}\le K\tau.           \tag{D3}
\]
We prove this using (G2) and the jumps (G5). Write \(w=v_1+i v_2,\ F=t_1+i t_2\) and use physical complex quantities temporarily. The fields
\[
          W_Q=w-U_A,\qquad W_E=Z-U_A
\]
have combined local \(L^2\) norm \(O(\tau)\), zero physical wall values, and value and directional derivative jumps \(F,-CF\) on \(\Sigma\), with normal pointing from \(Q\) to \(E\). Write \(\chi_c=U_A|_\Sigma\).

Here are coordinates for reflection, also used below for the real increment. Extend the smooth face \(\Sigma\) across \(\Gamma\). Use its geodesic coordinates \((x,\theta)\) near the edge and signed normal distance \(y\) pointing into \(Q\). The physical wall is \(x=B(y,\theta)\), with \(B(0,\theta)=B_y(0,\theta)=0\) by orthogonality. Put \(s=x-B(y,\theta)\). Thus the true fluid is \(s>0\), the interface is \(y=0\), and \(y>0\) is the room side. On \(y=0\) the variable \(s\) agrees with the fixed face distance. The coordinates on \(s=0,\ y>0\) specify the \(y,\theta\) in (D1). The metric is the identity at \(s=y=0\), and the \(y\)-direction is orthogonal to the other two on the entire open face \(y=0\), with unit length there. Interior face patches away from the edge use ordinary normal coordinates to \(\Sigma\).

Reflect \(W_E\) into \(y>0\) by replacing \(y\) by \(-y\), denoting the result by \(Y\). Let \(A_+,A_-\) be the divergence-form principal matrices for \(W_Q,Y\), respectively, including the volume density, and \(m_+,m_-\) their mass coefficients. On reflection the normal-tangential entries change sign, and these entries vanish at \(y=0\). It follows that
\[
                    |A_+-A_-|\le K y .
\]
All coefficients are smooth up to \(y=0\) on their individual sides. The reflected field satisfies
\[
             \|y\nabla Y\|_{L^2(\text{smaller patch})}\le K\tau .
\]
Indeed test its homogeneous equation locally with \(y^2\eta^2\bar Y\), where \(\eta\) is a cutoff for the patch. This test vanishes on \(y=0\) and on the physical face \(s=0\) when present. Ellipticity, Cauchy–Schwarz with absorption and the \(L^2\) bound yield the assertion.

For \(S=W_Q+Y\) use \(A_+,m_+\) in the weak equation. Its right hand side consists of the interface term \(-CF\) with surface density, the bulk gradient term with \((A_+-A_-)\nabla Y\) and a mass term with \((m_+-m_-)Y\). The interface sign follows because reflection reverses the normal derivative from the \(E\) side. This weak identity follows by adding the two weak identities against reflected tests, zero on the physical wall. Thus the right hand side has local dual norm bounded by \(K\tau\) on \(H^1\) tests vanishing on the physical wall, by the weighted estimate, (R1) and the trace inequality. Test with a further cutoff squared times \(\bar S\). The cutoff-gradient and mass terms are bounded using \(\|S\|_2\le K\tau\) and absorption of the localized gradient. This gives an \(H^1\) bound \(K\tau\) on the smaller patch, including at the interface. Its trace is \(F-2\chi_c\). A finite cover proves the \(H^{1/2}(\Sigma)\) estimate for this complex trace difference. Finally each \(\Im v_j\) has \(H^1\) norm \(O(\tau)\) by (G2). Taking real and imaginary parts of \(F\) and adding those small traces proves (D3) for the two separate components.

## D3. Physical normal data along the approaching sequence

Write \(b_A\) for the two real components of \(\partial_{\nu_Q} U_A|_I\). Uniformly for \(Y\) in a fixed compact subinterval of \((0,\infty)\),
\[
                        r^{-1} b_A(rY,\theta)\longrightarrow YG(\theta)
                                                                         \tag{D4}
\]
with any fixed finite number of \(Y,\theta\) derivatives. Indeed (G1) gives \(\|\chi\|_2\le K\tau\), and compact smooth geometry and smooth exterior regularity bound all fixed derivatives of this physical trace. Interpolation gives \(\|\chi\|_{C^k}\le K_k\tau^{1/2}\) for any fixed \(k\), using sufficiently many bounded derivatives. For example use scaled polynomial-reproducing averages as in (A7) of the angular proof on a two-dimensional box, with a one-sided box at the edge. The error at derivative \(k\) is \(O(l^{m-k})+O(\tau l^{-1-k})\), so \(l=\tau^{1/(m+1)}\), \(m\ge 2k+1\) suffice. At the edge \(b_A(0,\theta)=-\partial_s\chi(0,\theta)\), so division by \(r\) still leaves a quantity tending to zero in each fixed order.

To identify \(\partial_y b_A(0,\theta)\), take any smooth limit of a subsequence of the current geometries. Their true totals converge in smooth coordinates up to the physical wall on bounded sets by continuous exterior inversion after pullback and smooth-wall estimates. The limit coincides with \(Z\) in \(E\) by (G2). It therefore has zero gradient at the edge, since it vanishes on the two transverse physical and interface faces. The normal derivative on the open interface in these coordinates is \(-\partial_y U\), and its \(s\)-derivative at zero is \(G\) in the real two-component notation. The limiting derivative \(\partial_y b_A\) at the edge is \(-\partial_y\partial_s U\) there, since derivatives of the normal multiply the zero gradient. Hence it equals \(G\) for every subsequential limit, with all fixed angular derivatives by smooth convergence. Taylor expansion in \(y\) proves (D4). This argument uses the compact prior and a small-error sequence. It does not presume an independently specified continuation of \(Z\).

## D4. Actual change of the physical trace

On the reference graph use the increment \(\Delta w\) whose normal velocity at the current wall is (D1). It is obtained by composing with the graph parametrization and dividing by the dot product of the two normals as in the Robin proof. All conversion constants are uniformly bounded in each fixed order. Hence the estimate in (D2) for \(\Delta w\) holds. The finite update tends to zero in every such norm, retains the chart margin for sufficiently late members, and is supported at positive distance from the seam in each individual step. Its addition does not change any jet at the seam. The new geometries together with the starting sequence remain precompact in smooth coordinates with the same nondegenerate hypotheses. This conclusion concerns this particular sequence of single steps.

The true physical trace map has a quadratic remainder bounded by \(K\|\Delta w\|_{C^1}^2\) in \(L^2(\Sigma)\). Indeed pull back the true exterior Dirichlet problem using the reference taper and a fixed large sphere. The volume coefficients depend smoothly on the first derivative of the ambient map, with bounded first and second derivatives in the safe chart. The outgoing sphere functional is fixed. Invertibility on a neighborhood of the compact family gives uniform bounds on the first two derivatives by operator inversion. The trace to \(\Sigma\) is fixed. The remainder is \(O(\tau^2 r^{-5})=o(\tau)\). The derivative itself is the trace of the outgoing physical Eulerian derivative in \(G_A\) with wall datum \(-h b_A\) on \(I\), zero elsewhere, using complex notation for the two components of this datum. This follows by subtracting the transport derivative from the pulled derivative, differentiating on compact fluid subsets, and using the zero wall trace and normal speed at the boundary. The velocity extension is supported away from \(\Sigma\) for each increment. The outgoing condition applies to the complex derivative as a whole. Its real and imaginary parts individually need not be outgoing.

We compute that trace. Put
\[
              L_r(Y,\theta)=-P(Y,\theta)r^{-1} b_A(rY,\theta)
\]
as a complex datum via the two real components. It converges smoothly on its fixed compact support by (D4) to \(-Y P(Y,\theta) G(\theta)\) in the same notation. Let
\[
  B_r(S,Y,\theta)=\frac1\pi\int_{\mathbb R}
                  \frac{S}{S^2+(Y-z)^2}L_r(z,\theta)\,dz,\qquad S>0.
\]
This is the ordinary transverse harmonic extension. Its derivatives of transverse order \(\ell\) and any fixed angular order are bounded by \(K_\ell(1+(S^2+Y^2)^{1/2})^{-1-\ell}\), with constants also depending on the angular order. Away from the fixed support this follows directly by differentiation. On bounded sets smooth up-to-boundary bounds follow for instance by the one-variable Fourier representation with multiplier \(e^{-S|\xi|}\) and rapid decay of the transforms of the compact smooth data.

Use the approximation in \(G_A\)
\[
          V^{\rm app}=\tau r^{-1/2}\zeta(d)\,B_r(s/r,y/r,\theta),
           \qquad d=(s^2+y^2)^{1/2},
\]
with a fixed smooth cutoff equal to one near the edge and supported in the tube. It has exactly the prescribed derivative-problem boundary value for small \(r\). Since the true metric is Euclidean at the edge, the transverse principal error is \(O(d)\) times second derivatives, and the remaining terms have at most one transverse derivative with bounded coefficients. The transverse Laplacian of the uncut profile vanishes. With \(L=-\Delta-1\), this gives
\[
 |LV^{\rm app}|\le K\tau r^{-1/2}
       \left(r^{-1}(1+d/r)^{-2}+(1+d/r)^{-1}\right).
\]
Cutoff derivatives satisfy the same estimate. Therefore
\[
          \|s LV^{\rm app}\|_2\le K \tau r^{1/2}
                              (1+|\log r|)^{1/2}=o(\tau)
\]
by radial integration in the transverse plane. For an \(H^1\) test vanishing on the physical wall the norm of the test divided by \(s\) in this collar is controlled by its \(H^1\) norm, by the one-dimensional Hardy inequality along the \(s\)-fibers. One may localize first in the chart, using a cutoff on the outer part of a slightly larger collar. Thus \(LV^{\rm app}\) has dual norm \(o(\tau)\) on the physical Dirichlet test space. The outgoing inverse bounds the correction with zero wall trace in local \(H^1\) by \(o(\tau)\), hence also its trace on \(\Sigma\) in \(L^2\).

The trace of the approximation on \(y=0\), rescaled by \(\mathcal D_r\) and divided by \(\tau\), tends strongly to \(-K_P\) by (D4) and dominated convergence, using the integrable squared majorant \(K(1+x)^{-2}\). Off the collar its trace is zero for the cutoff chosen inside \(s_0\). Adding the exact nonlinear remainder proves
\[
       \mathcal D_r(\chi'-\chi)/\tau\longrightarrow -K_P
         \quad\text{strongly in }\mathcal H,\qquad
       \|(\chi'-\chi)|_{\Sigma\setminus\{s<s_0\}}\|_2=o(\tau).           \tag{D5}
\]
In unscaled \(L^2(\Sigma)\), this change divided by \(\tau\) is bounded and weakly null, by concentration in an arbitrarily small collar and the strong rescaled limit.

## D5. Simultaneous change of the fixed Robin objective

By (D5) and (G1) the new error is \(O(\tau^2)\) in the squared objective. The normalized change \((t'-t)/\tau\) is weakly null. This follows from S4 in the physical transfer proof applied to the endpoint geometries, because we have just proved the weak physical trace assertion required there. Equivalently the endpoint heights satisfy (S1) with a single term and \(p=3\), since its \(C^1\) norm is at most \(K\tau r^{-5/2}\), and \(\max(\sqrt{\Phi'},\tau)\asymp\tau\). Thus (D3) and compactness of \(H^{1/2}(\Sigma)\hookrightarrow L^2(\Sigma)\) yield the stronger estimate
\[
                     (t'-t)-2(\chi'-\chi)=o_{L^2}(\tau).              \tag{D6}
\]
Moreover \((t-2\chi)/\tau\) is precompact in \(L^2\) by (D3). Consequently its pairing with the normalized change of \(\chi\) tends to zero. With \(C=i\,\mathrm{Id}+J\), compactness of \(J\) gives
\[
               \Im\langle t',Jt'\rangle-\Im\langle t,Jt\rangle=o(\tau^2)
\]
by the weakly null difference and bounded normalized traces. Expanding the remaining squared norms with (D6) now gives
\[
                  \Phi'-\Phi=4(\|\chi'\|_2^2-\|\chi\|_2^2)+o(\tau^2).
\]
By (D5), the strong convergence of the rescaled changes and weak convergence of \(X_r\) give (D2), with the sign convention of (D1). All these equalities use the original fixed impedance for the actual update.

## D6. The attainable projection and the next step

We verify the real profile span. The map \(P\mapsto K_P\) is linear into \(\operatorname{ran}\Pi_G\). If \(Z\in\mathcal H\) is orthogonal to each \(K_P\), then for almost every \(\theta\)
\[
           \int_0^\infty
             \frac{x\, Z(x,\theta)\cdot G(\theta)}{x^2+y^2}\,dx=0
                         \quad\text{for every }y>0.
\]
Indeed first test against smooth functions of both variables supported away from \(y=0\). Fubini is justified by square integrability of the kernel in \(x\) uniformly on compact \(y\)-intervals. Continuity in positive \(y\) then gives the assertion for almost every \(\theta\). Write \(f(x)=Z(x,\theta)\cdot G(\theta)\) and take the finite signed measure \(d\mu=x f(x)(1+x^2)^{-1}dx\). At \(y=1\) its total mass vanishes. Using \((1+x^2)/(x^2+t)=1+(1-t)/(x^2+t)\) gives \(\int(x^2+t)^{-1}d\mu=0\) for all \(t>0\), by continuity also at \(t=1\). Differentiate at \(t=1\) to get vanishing of all positive powers of \((1+x^2)^{-1}\). The pushforward to \([0,1]\) annihilates polynomials and is zero by uniform polynomial approximation. Thus \(f=0\) almost everywhere. This proves the density claim. Nonnegativity of all actual limiting ratios then gives \(a\le1/2\).

If \(\ell^2=1-4a^2+4\|\Pi_GX-K_P\|^2>0\), the next rescaled weak profile at this same scale, with the new normalization, is exactly
\[
                 X_{\rm next}=(X-K_P)/\ell .
\]
This follows from (D5) and \(\sqrt{\Phi'}/\tau\to\ell\). In particular suppressing the parallel projection leaves a nonzero fraction \(1-4a^2\) when \(a<1/2\). More generally for any fixed finite sequence of profiles at this same scale, each step made with the current \(\tau\), if the intermediate ratios have positive limits, the total limiting ratio relative to the initial objective is
\[
     1-4a^2+4\left\|\Pi_GX-\sum_j\ell_j K_{P_j}\right\|^2 ,
\]
where \(\ell_j\) is the limit of the square root of the objective just before step \(j\), divided by the initial \(\tau\). This follows by summing (D5) in the initial normalization and the squared-norm changes of D5. The compact-family hypotheses hold for each such fixed finite number of motions by the smooth smallness in (D2). Thus a finite number of bounded profile choices at one scale cannot remove the orthogonal or unresolved part.

For example if \(a=1/2\), choosing profiles with \(K_P\) arbitrarily close to \(\Pi_G X\) gives arbitrarily small limiting ratios. One can also choose any fixed finite number of consecutive reductions by factors strictly smaller than \(1/2\) in the objective, with positive intermediate limits. Indeed when the current normalized parallel norm is \(1/2\), a profile with \(K_P\) sufficiently close to \(\tfrac12\Pi_G X_{\rm cur}\) gives a positive ratio near \(1/4\). The updated normalized parallel norm is again \(1/2\) by the displayed update formula. Repeat finitely. The selection is conditional on a sequence of actual starting geometries with this limiting property. It does not prove an infinite sequence of reductions from any one fixed starting geometry.

If an infinite trajectory were separately verified to have uniform halving steps with bounded profiles at scales \(r=\tau^{o(1)}\) and the stated chart margins, their height increments in every fixed \(C^m\) norm would be summable by (D2). The open issue is the existence and preservation of a sufficiently strong projected concentration of the actual errors along such a trajectory. No such concentration is inferred from small error alone.
