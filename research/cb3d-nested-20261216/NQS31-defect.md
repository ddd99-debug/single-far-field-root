# NQS31. A scalar radial defect testing the whole correction and a cancellation in weighted comparison

## 1. A pole-free averaged observable

Take the conventions of NQS31-purity. For $0<\vartheta<\pi$ set
\[
 B_R(\vartheta)=\frac{R^2}{2\rho}
      \left(R\,\partial_R E+E+\frac{\partial_R H}{\sin\vartheta}\right),
        \qquad \rho=R\sin\vartheta.
\]
The expression has no division by a spinor amplitude, and uses only the derivative of $H$ so all periods are immaterial. At the two poles use continuous angular limits. Then the following identity holds with uniform angular error before squaring:
\[
 \begin{split}
  B_R(\vartheta)&=4k^2\Re\{e^{2ikR}(\bar QP'-P\bar Q')\}
                                         +O(R^{-1}),\\
 \lim_{D\to\infty}\frac1D\int_D^{2D}\int_0^\pi |B_R|^2\,d\vartheta\,dR
      &=8 k^4\int_0^\pi|\bar QP'-P\bar Q'|^2\,d\vartheta .
 \end{split}                                                        \tag{1}
\]
Indeed by NQS31-end (2), $B_R=R^2 E(\mathcal A(\partial_\vartheta)+1/2)/\rho$. Before normalization the right hand side is exactly
\[
   \tfrac12\,\Im(\mathcal Z^\dagger\partial_\vartheta\mathcal Z)
                         +\tfrac14|\mathcal Z|^2,\qquad
                  \mathcal Z=R Z/\sqrt\rho .
\]
It is smooth even through separate or common zeros, also at the axis by the ordinary derivative parities. The equality extends there from the open regular set. Now use the two differentiated terms of NQS31-purity without dividing by their squared norm. In particular $|\mathcal Z|^2=8k^2(|P|^2+|Q|^2)+O(R^{-1})$. This proves the first assertion, including angular zeros. The average of the squared oscillatory term is one half its squared complex amplitude by direct integration since $k>0$.

By NQS31-purity the vanishing of this nonnegative large-radius average together with $\int\dot T>0$ is equivalent to zero additional smooth zonal input. Moreover the R998 experiment itself has **strictly positive** right hand side in (1) without needing to know the sign of its first period. Indeed its outgoing scattered amplitude $f$ is nonzero real analytic and the correction is supported in a fixed proper forward belt. The alternative $P\equiv0$ of NQS31-purity is impossible even on an open interval off that belt, and $Q\equiv0$ would remove the nonzero correction. If the integral vanished, the projective argument in that proof would require one of these alternatives. Thus the physical distinction is present at this end. The average is not a shell comparison.

## 2. Why the weighted bulk square alone does not give strictness

Use $n,b,d,Q$ of NQS31-weighted and the spinor $Z$ of NQS31-index; here $Q$ is the projective derivative square, not the incoming half-angle amplitude in §1. Identify $n$ with $n_\rho+i n_z$. The pointwise identities underlying that note can equally be written
\[
 \begin{split}
   Q+\left|\bar D\log E+\frac d2(2+n)\right|^2
                 &=\frac{|(\bar D+d)Z|^2}{2E},\\
   k^2+kdb+d^2(5/4-n_\rho)
                 &=\frac{|(D+d)Z|^2}{2E}.
 \end{split}                                                        \tag{2}
\]
For the first assertion decompose $\bar D Z$ orthogonally into the direction of $Z$ and its orthogonal complement. The projected coefficient by NQS31-index (4) is $Z^\dagger\bar D Z/(2E)=\bar D\log E+d n/2$. The squared norm of the orthogonal part divided by $2E$ equals the derivative square in the projective chart, by differentiating the quotient $F/\bar G$ and using the two-dimensional determinant for orthogonal projection. For the second assertion $DZ=(-(k+d/2)\bar F,(k-d/2)G)^t$, so $|DZ|^2/(2E)=k^2+kdb+d^2/4$ and $Z^\dagger DZ/(2E)=-d\bar n/2$. This proves (2).

Multiplication by $\rho^2E$ shows that the unexpanded weighted integral is just the difference of the two complex derivative energies of $\rho Z$ divided by two. Such a difference is a boundary term, since for any complex scalar $f$,
\[
             |Df|^2-|\bar D f|^2
                      =4\det D(\Re f,\Im f).
\]
The same issue occurs if a scalar multiplier is included and both of its differentiated terms are retained. Erasing those terms would change the problem. The zero-wall simplification of the boundary integral and the shell energy calculation do not furnish a strict bulk comparison. At the unweighted projective level the omitted common zeros contribute to the index and (2) is not a license to drop their charges.