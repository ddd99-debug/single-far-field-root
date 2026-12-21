# Finite-order stability and a genuine monotone correction in the whole exposed-arm chart

This calculation for CR VI isolates the behavior of the moving physical objective **at a hypothetical exact match**. It uses the entire exposed arm with its real scalar normal control and keeps the hidden arm fixed. It has no lower bound assumption on the pressure, including along the seam. The correct weight is the actual modulus of the matched conormal. Finite vanishing order then yields a neighborhood estimate with finitely many smooth norms and a monotone path with all derivative costs. This does not locate such a matched reference.

## OA1. Result

In the one-room setting of G1 use the actual incident \(e^{iz}\), fixed frequency one, and the fixed prescription \(C=i\,\mathrm{Id}\) on every current loaded face. Suppose the reference \(A,MA\) has equal complete complex far fields. Write \(q=\partial_\nu Z|_\Sigma\) for its true envelope pressure with \(\nu\) pointing from \(Q\) to \(E\). For a real smooth scalar \(h\) on the closed exposed test face \(\overline\Sigma\), flat at its entire edge, displace \(\Sigma\) by \(h\nu\) and reflect the motion onto the exposed wall of \(A\). Keep both buried faces fixed. Use \(\Phi(h)\) for the objective at the changed geometry, with the **new** envelope, total, two pressure rows, two room solutions and actual surface measure.

There is an integer \(k_*\ge0\) and a positive \(\delta\) such that for every such \(h\) with \(\|h\|_{C^{k_*+3}}<\delta\), the path of graphs \(t h\), \(0\le t\le1\), is physically legal. There are fixed comparison constants giving
\[
 \begin{split}
      c\,t^2\|q h\|_2^2 &\le\Phi(t h)\le C_0 t^2\|q h\|_2^2,\\
      c\,t\|q h\|_2^2 &\le\frac{d}{dt}\Phi(t h)
                                             \le C_0 t\|q h\|_2^2.     \tag{OA1}
 \end{split}
\]
All norms on the right use the reference area and charts. For \(L\ge k_*+3\) and \(0\le m<L\), on the same neighborhood with \(\|h\|_{C^L}\le B\) one has
\[
        \|h\|_{C^m}\le C_{L,m,B}
                    \Phi(h)^{(L-m)/(2(L+k_*+1))} .                    \tag{OA2}
\]
At positive error the slope in real \(C^m\) graph directions flat at the rim is bounded below by
\[
   \sup_{\|w\|_{C^m}\le1} -D\Phi(h)[w]
          \ \ge\ c_{L,m,B}\,
                    \Phi(h)^{1-(L-m)/(2(L+k_*+1))}.                  \tag{OA3}
\]
These bounds are local to one exact positive arm and its fixed intersection material. The direction in (OA3) is exhibited relative to this reference. The estimates neither provide a slope over unrestricted buried controls nor give a root from an arbitrary positive-error state.

## OA2. The conormal has finite type on the full closed face

The reference \(U_A\) vanishes on the interior test face and its own smooth wall. It agrees with \(Z\) on \(E\), so \(q=\partial_\nu U_A|_\Sigma\) is smooth up to the seam. At no point of the closed face can all tangential derivatives of \(q\) vanish. If they did, flatten the smooth test wall locally. At a seam point use its full smooth extension and the derivatives along the closed test half. The Dirichlet value has all tangential derivatives zero. Together with the assumed conormal jets this gives the tangential jets of the first normal derivative zero. Differentiating the noncharacteristic Helmholtz equation and solving recursively for the highest normal derivative shows that all field jets vanish there. In the interior this contradicts analytic continuation. At a seam point the argument uses the one-sided physical derivatives, with the equation also holding in its jets by approach from the fluid. It contradicts the smooth-wall finite-order argument of U2 in the outgoing rank proof. That argument lifts \(\Re U_A\) harmonically to one more dimension and reflects oddly in physical normal coordinates, then uses the frequency inequalities (U3) for Lipschitz coefficients. The real quadrature is nontrivial by its prescribed plane at infinity.

By compactness in a finite set of smooth face charts including half charts, choose a common \(k_*\) and \(\kappa>0\) so that at every point one tangential coordinate derivative of \(q\) of order at most \(k_*\) has modulus at least \(\kappa\) in one such chart with a uniform chart margin. Indeed continuity gives an open neighborhood for each nonzero derivative and one can take a finite subcover.

## OA3. Weighted interpolation on the actual face

For every integer \(L\ge1\), \(0\le m<L\), we have
\[
  \|h\|_{C^m}
    \le K_{L,m}\,\|q h\|_2^{(L-m)/(L+k_*+1)}
                   \|h\|_{C^L}^{(m+k_*+1)/(L+k_*+1)} .                \tag{OA4}
\]
At a point of a chosen chart use Taylor polynomials of \(q,h\) of degrees \(k_*,L-1\) on a fixed box in coordinates scaled by \(a\), with \(0<a<a_0\) small. Take inward boxes in half charts. Let \(M_q,M_h\) be the maximum moduli of the scaled polynomial coefficients in each. Then \(M_q\ge c a^{k_*}\). The \(L^2\) norm on the unit box of the product of the polynomials is bounded below by \(c' M_q M_h\). To see this, normalize each coefficient maximum to one. The compact product of these two finite-dimensional unit sets has no pair with identically zero polynomial product. Thus the positive infimum follows, also for complex \(q\). The sup norm of each polynomial is bounded by a constant times its coefficient maximum.

On this box the Taylor remainders are bounded by \(K a^{k_*+1}\) and \(K_L a^L\|h\|_{C^L}\), respectively. The first is \(O(a M_q)\), absorbed by taking \(a_0\) small. Accounting for area scaling on the two-dimensional face gives
\[
                  M_h\le K_L\left(a^{-1-k_*}\|q h\|_2
                                         +a^L\|h\|_{C^L}\right).
\]
Hence the \(C^m\) norm costs at most this right side times \(K a^{-m}\). Balancing the terms gives (OA4). If the balancing scale is larger than \(a_0/2\) the same estimate follows by the trivial \(C^L\) bound with a fixed enlarged constant. The zero case follows directly by letting \(a\) decrease, or by density of the nonzero set of \(q\). In particular
\[
                       \|h\|_{C^1}^2\le
                            K\|q h\|_2\|h\|_{C^{k_*+3}} .             \tag{OA5}
\]

## OA4. The physical chart and the exact first-order trace norm

Extend \(h\nu\) along normal fibers from \(\Sigma\) with width a small fixed multiple of the intrinsic face distance to the rim near it, capped smoothly away from the rim. Reflect the extension to the other arm. The resulting real vector \(V_h\) is linear in \(h\) and smooth with zero jets at the edge by flatness. Its \(C^1\) norm is at most \(K\|h\|_{C^1}\). Indeed the derivative of the taper costs one inverse face distance and the value of \(h\) is bounded by that distance times its first derivative bound. By transversality and the mirror orientation, both tubes avoid the other walls and the mirror plane for sufficiently small width, with separation proportional to face distance near the edge. Choose the field supported inside a fixed large ball. For small \(\|h\|_{C^1}\), \(T_t=\mathrm{Id}+t V_h\) is a diffeomorphism commuting with reflection. It preserves the joining conditions, connectedness, the single seam and the nonempty room with positive volume margin. The buried arms are unchanged, so \(D=A\cap MA\) and its actual \(Y\) are unchanged. In particular \(\Sigma_t=T_t\Sigma\) lies in \(G_D\) off the seam.

Let \(\mathcal T(t h)\) denote the pair of complex Robin traces pulled to \(\Sigma\) by \(T_t\) and multiplied by the square root of the true surface Jacobian
\[
                            j_t=|\operatorname{cof}(DT_t)\nu|.
\]
Then \(\Phi(t h)=\|\mathcal T(t h)\|_2^2\). We need a Taylor estimate with **no loss beyond first spatial derivatives of the displacement**. On the fixed truncated exterior for the envelope, transform the Dirichlet problem by \(T_t\). The incident functional and exact outgoing sphere form stay fixed. The bulk gradient and mass coefficients are
\[
             \det(DT_t)\,(DT_t)^{-1}(DT_t)^{-T},
                          \qquad \det(DT_t) .
\]
Their derivatives in \(t\) of orders \(l=1,2\) are bounded in \(L^\infty\) by \(K\|h\|_{C^1}^l\), uniformly in \(0\le t\le1\). The truncated inverse stays bounded by operator norm perturbation of the fixed inverse. Consequently the true \(Z_t\circ T_t\) has derivatives through order two in energy with these respective bounds.

To use the true transformed conormal, test it weakly. A fixed room function \(\phi\) with zero buried value has a bounded linear \(H^1\) lift to a compact exterior collar with its trace on \(\Sigma\) and zero on \(M\Sigma\). As in YP2, trace in the room gives the zero extension in \(H^{1/2}\) on the full exterior boundary after bi-Lipschitz edge chart identification, and the right inverse of trace gives the lift followed by a cutoff. Denote this lift by \(L\phi\). The bilinear functional of the transported true complex conormal, integrated in the actual area, equals the negative transformed bulk Helmholtz form of \(Z_t\circ T_t\) against \(L\phi\). The sign is negative since the prescribed normal points into the exterior. For real test functions take the two real components of the result, then extend them complex-linearly. This computes both true load rows, including the moved normal and Jacobian, in the room dual without taking a shape derivative of a pointwise pressure trace. The same two derivative bounds follow for these loads.

The room gradient and mass coefficients are the same transformed ones there, and its Robin term uses \(i j_t\) on the reference face. Both \(j_t\) and \(j_t^{1/2}\) satisfy the same derivative bounds. The pulled room inverse is bounded uniformly by perturbation and the initial Robin uniqueness, independently of any room Dirichlet resonance. Differentiating twice gives, for the linearization \(\mathcal L h=\left.\partial_t\mathcal T(t h)\right|_{t=0}\),
\[
 \begin{split}
       \|\mathcal T(t h)-t\mathcal L h\|_2&\le K t^2\|h\|_{C^1}^2,\\
       \|\partial_t\mathcal T(t h)-\mathcal L h\|_2
                                      &\le K t\|h\|_{C^1}^2 .
 \end{split}                                                            \tag{OA6}
\]
Here \(\mathcal T(0)=0\) by the actual match. This derivation recomputes \(Z_t\), the two physical pressure rows and both Robin fields along the whole segment.

We claim a uniform comparison for the linearization,
\[
                           c\|q h\|_2\le\|\mathcal L h\|_2
                                                  \le C_0\|q h\|_2 .   \tag{OA7}
\]
For a fixed smooth flat \(h\), use (K2) with the unchanging \(D,Y\). On \(\Sigma_t\) the pulled \(Y\) satisfies
\[
         j_t^{1/2}Y(T_t X)/t\ \longrightarrow\ h(X)q(X)
                             \quad\text{in }L^2(\Sigma)\quad(t\downarrow0).
\]
Indeed \(Y=U_A\) on the original \(G_A\), and \(Y=Z\) on \(E\) at the matched reference. The moved test points are still in that original \(G_A\) by the tube choice, so the ordinary Taylor bound up to the physical wall applies, \(Y=0\) on \(\Sigma\) and its derivative in the indicated direction is \(q\). Also \(\mathcal T(t h)/t\to\mathcal L h\). This gives the comparison at each direction.

Uniformity over directions follows even if their high derivatives are arbitrary. Otherwise take a sequence \(h_j\) with nonzero weighted norms and a ratio tending to zero or infinity. Choose \(t_j>0\) so small that both limits just given have errors at most \(\|q h_j\|_2/j\), and \(t_j V_{h_j}\) has norms through order \(j\) at most \(1/j\). These geometries together with the reference form a compact smooth family retaining all margins. The uniform constants of (K2) then bound the ratios away from zero and infinity, a contradiction. This proves (OA7) using the smooth-family result only in taking linearizations. The finite regularity bounds in (OA1) do not presuppose smooth compactness of the finite perturbation ball.

## OA5. Descent and its cost

Combining (OA5) and (OA6), the two remainder norms are at most \(K\delta t^2\|qh\|_2\) and \(K\delta t\|qh\|_2\), respectively. By (OA7) we can take \(\delta>0\) sufficiently small that \(\|\mathcal T(t h)\|_2\) is between positive constant multiples of \(t\|q h\|_2\). Similarly in
\[
                \frac{d}{dt}\Phi(t h)
                   =2\Re\langle \mathcal T(t h),\partial_t\mathcal T(t h)\rangle
\]
the leading \(2t\|\mathcal L h\|_2^2\) dominates the error \(K\delta\,t\|qh\|_2^2\). This proves (OA1) throughout the real segment. Formula (OA2) follows from (OA4) and (OA1). At positive error choose \(w=-h/\|h\|_{C^m}\) in the fixed graph. Its derivative is negative with magnitude at least \(c\Phi(h)/\|h\|_{C^m}\), proving (OA3).

For each starting perturbation in the stated neighborhood the path back to the reference has exactly \(\|h\|_{C^m}\) total cost in each fixed reference norm, with the same incident throughout. More explicitly let \(t_j\) be the unique number in \((0,1]\) with \(\Phi(t_j h)=2^{-j}\Phi(h)\) for nonzero \(h\). Strict decrease on the reverse path and continuity prove existence and uniqueness. Formula (OA1) gives \(t_j\asymp2^{-j/2}\). The cost between consecutive parameters is \((t_j-t_{j+1})\|h\|_{C^m}\), summing to \(\|h\|_{C^m}\). Even a continuous level estimate is available. On the segment from \(t_j\) back to \(t_{j+1}\) the decrease per unit \(C^m\) graph length is bounded below by \(c\,2^{-j/2}\|qh\|_2^2/\|h\|_{C^m}\). The series of level sizes divided by these bounds converges. The maps stay inside the same safe chart and the joining conditions hold at the endpoint.

This verifies that no general cost obstruction follows merely from the conormal zeros or the high tangential frequencies of **exposed-arm** perturbations near a true match with fixed intersection. The exhibited direction uses the location of that match. No verified positive starting state in this basin or counterexample follows from the estimate.
