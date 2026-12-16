# NQS31. An angular test of exact purity using the spin connection and one period

Retain the original incident plane. For the countertest allow a smooth zonal Herglotz correction, and write the resulting smooth spherical tails in the notation of N223 as
\[
       a_+(c)=f(c)+b(c),\qquad a_-(c)=-b(-c),\qquad c=\cos\vartheta .
\]
Here $f$ is the far amplitude of the actual **outgoing scattered part**, including its dependence on the entire input. It is analytic on a neighborhood of the closed $c$ interval by the compact-source representation and axial symmetry. The function $b$ is a fixed nonzero scalar multiple of the incident density (unless the correction vanishes), and is only assumed smooth. The tail decomposition follows by the two stationary poles of the Herglotz integral, or by a one-dimensional integration by parts in the component of the propagation direction parallel to the observation point after azimuthal averaging. The resulting expansions may be differentiated once in the observation angle.

Let $\mathcal A$ be the normalized spin connection of NQS31-index, and let $\dot T$ be the limiting increasing-$\vartheta$ angular derivative of the actual first outgoing current in N223. Then the following two conditions together are equivalent to $b\equiv0$:
\[
 \begin{gathered}
    \int_0^\pi\dot T\,d\vartheta>0,\\
    \mathcal A(\partial_\vartheta)(R,\vartheta)
       \text{ has a limit as }R\to\infty\quad
       \text{at each interior angle with } |a_+|+|a_-|>0.
 \end{gathered}                                                       \tag{1}
\]
Thus it is not necessary for this test to specify the numerical limiting function in advance. The smooth input can have support away from both poles. No assumption of analyticity of the input density is made.

To prove the assertion write
\[
 P(\vartheta)=\sin(\vartheta/2)a_+(c),\qquad
 Q(\vartheta)=\cos(\vartheta/2)a_-(c),\qquad
 X=e^{ikR}P,\qquad Y_0=e^{-ikR}Q .
\]
For the angular connection one can drop positive radial scalar factors from the spinor. The two entries $Y+iv,Y-iv$ of N223, multiplied by $R$, have leading terms
\[
         2ik e^{-i\vartheta/2}(X-iY_0),\qquad
         2ik e^{ i\vartheta/2}(X+iY_0)
\]
respectively, with errors $O(1/R)$ and the same order for one angular derivative. Conjugating the second for the first entry of $Z$ and normalizing gives
\[
  \mathcal A(\partial_\vartheta)
    =-\tfrac12+
      \frac{\Re\{e^{2ikR}(\bar Q P'-P\bar Q')\}}{|P|^2+|Q|^2}
                                                      +O(1/R) .       \tag{2}
\]
All formulas here are pointwise at the indicated angles; prime is angular differentiation. Therefore the limit condition implies $\bar QP'-P\bar Q'=0$ there. The complex vector $V=(P,\bar Q)$ lies in a constant complex line on each interval where it is nonzero, by differentiating either regular projective chart.

The positive period in (1) rules out $f\equiv0$. Indeed then $|a_+(c)|=|a_-(-c)|$ and the weight $k^3\sin^3\vartheta$ in N223 is symmetric. Define
\[
   V^\sharp(\vartheta)=(\overline{V_2(\pi-\vartheta)},
                                  \overline{V_1(\pi-\vartheta)}),\qquad
   F_0=V+V^\sharp
        =(\sin(\vartheta/2)f(c),\cos(\vartheta/2)\bar f(-c)).
\]
This vector is real analytic in the angle. It cannot be contained in any single complex line: near $\vartheta=0$ the two entries have respectively odd and even parity, and neither is identically zero by $f\not\equiv0$.

We detail the treatment of possibly flat zeros since the density is smooth. If $V$ vanished to infinite order at an interior angle, $V^\sharp$ would have a first nonzero finite jet there by analyticity of the nonzero $F_0$. On a small one-sided interval $V^\sharp$ is then nonzero and lies on a constant line, so its whole jet lies on that line. The jet of $F_0$ would lie on the same line, contrary to real analyticity and the preceding noncontainment. Hence all interior zeros of $V$ have finite order. Their two adjacent constant lines agree by the leading derivative. They are isolated in the open interval, so $V$ has one global complex line $L$. Likewise $V^\sharp$ has the line $L^\sharp$. These must be distinct by the same noncontainment of $F_0$. Thus $V$ itself is the constant linear projection of $F_0$ onto $L$ parallel to $L^\sharp$. In particular $V$ extends analytically in the angle through zero. The original smooth formulas for its entries give odd and even Taylor jets there respectively. If both components of the line were nonzero their jets would be proportional, hence both zero to infinite order. This contradicts the analytic projection and positive period. Thus either $P\equiv0$ or $Q\equiv0$.

The pure incoming spherical branch $P\equiv0$ is excluded by the strictly positive period in (1) using N223. The other alternative forces $b\equiv0$. Conversely, for the true incident plane the far field is nonzero by Rellich and the boundary condition, and $\dot T$ has strictly positive integral. Formula (2) has zero oscillatory coefficient at every indicated angle. This proves (1).

This is a one-body endpoint test. Passing from each exterior to the shell loses the absolute limit in (1), and the shell index in NQS31-index alone does not enforce a second oscillatory tail.