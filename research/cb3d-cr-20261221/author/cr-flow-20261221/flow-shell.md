# Physical low readings from a shrinking buried collar, and the cost of a single coded level

Author calculation for CR Section VI. The physical transfer estimate below uses the true exterior and works for arbitrary signs and arbitrarily mixed scales of the displacements. The final application uses the specific directions in (C8) and the comparison in the accompanying encoded-step obstruction. No new measurement or auxiliary physical illumination is required. This is a restriction on a proposed algorithm, not a proof that a mirror match is impossible.

## S1. Endpoint statement

Use the same one-room hypotheses, true unit plane wave and auxiliary impedance as in the two-sided physical trace proof (G1)–(G5), at \(k=1\). Let \(\Sigma,E,\Gamma\) and the envelope be fixed. Use one safe reference graph chart on the buried face as in the last section of the Robin proof. Write \(w_i,w_f\) for two smooth heights in a compact smooth family with positive margin in this chart. Constants are uniform on such families. Use the same bounded auxiliary \(C=R+iH\), \(H\ge c\,\mathrm{Id}\), acting on \(\Sigma\), throughout. In this proof \(R\) as a real part of an operator is distinct from the collar radius used below.

Write \(U_i,U_f\) for the two true \(A\)-totals, \(F_i,F_f\) for their FF4 amplitudes, \(\chi_i,\chi_f\) for their traces on \(\Sigma\), \(t_i,t_f\) for the two-component Robin traces, and
\[
                 \tau=\max(\sqrt{\Phi_i},\sqrt{\Phi_f})>0 .
\]
Suppose the difference of the two reference heights can be decomposed as a finite sum
\[
  w_f-w_i=\sum_\mu h_\mu,\quad
  \operatorname{supp} h_\mu\subset\{0\le y_{\rm ref}\le r_\mu\},
  \qquad 0<r_\mu\le R\longrightarrow0,\qquad
  \sum_\mu r_\mu^p\|h_\mu\|_{C^1}\le C_0\tau                           \tag{S1}
\]
for a fixed finite \(p\ge0\), where \(y_{\rm ref}\) is distance to \(\Gamma\) on the reference buried wall. The summands are smooth and vanish at the edge. Only the endpoint geometries enter the estimate. There is no bound on the number of summands or ratios of their radii. The assertion concerns any sequence with \(R\to0\), including when \(\tau\to0\) arbitrarily fast.

Then for \(R\) small
\[
 \|F_f-F_i\|_\infty\le \frac{K\tau}{\sqrt{\log(1/R)}},\qquad
 \left|\int_\Sigma \psi(\chi_f-\chi_i)\right|
       \le \frac{K_\psi\tau}{\sqrt{\log(1/R)}}\quad
                        (\psi\in C_c^\infty(\Sigma)).
                                                                         \tag{S2}
\]
Furthermore
\[
 \frac{\chi_f-\chi_i}{\tau}\rightharpoonup0\ \text{in }L^2(\Sigma),
 \qquad
 \frac{t_f-t_i}{\tau}\rightharpoonup0\ \text{in }L^2(\Sigma)^2.           \tag{S3}
\]
The constants use the family, \(p,C_0\), the fixed physical data and the indicated smooth test. No inverse bound on a derivative of the measurement map is asserted.

The key is a physical test in the entire smooth fluid \(G_{A_i}\), with volume right hand side supported on the \(E\) side. We first give a local construction of such tests, including the cost of matching the edge data as functions of the edge variable.

## S2. Exact finite jets from exterior volume sources

In this section write \(G=G_{A_i}\), \(L=-\Delta-1\). Use coordinates \((s,y,\theta)\) at its smooth physical wall. Here \(\theta\) is periodic arclength on \(\Gamma\), \(y\) is signed geodesic distance in the wall from the edge, positive on the buried side, and \(s>0\) is normal distance into \(G\). Put \(d=(s^2+y^2)^{1/2}\). This coordinate system differs from a chamber quadrant chart. Its metric at \(s=y=0\) is the identity, with smooth coefficients and bounded derivatives in a fixed tube. Because \(\Sigma\) meets the wall orthogonally, a fixed compact angular sector strictly inside \(s>0,\ y<0\) is in \(E\) there for all sufficiently small \(d>0\). The geometric bounds are uniform by compactness.

Fix an integer \(J>p\). Consider the jet
\[
 \mathcal J Y=
    \left(\frac{\partial_y^j\partial_sY(0,0,\theta)}{j!}\right)_{0\le j\le J}
\]
of a field with zero Dirichlet trace on the wall. We prove the following construction. There are integers \(M,m,B\), depending on \(J\), and positive constants \(H_0,c_1,c_2\) such that for periodic \(g\in H^m(\Gamma)^{J+1}\) and \(0<H<H_0\), one can solve
\[
 LY_H=f_H\text{ in }G,\qquad Y_H|_{\partial A_i}=0,\qquad
 Y_H\text{ outgoing},\qquad \mathcal JY_H=g
\]
with
\[
 \begin{split}
 \|Y_H\|_{C^{J+2}(\text{tube})}&\le K H^{-M}\|g\|_{H^m},\\
 f_H&=\sum_{n\in\mathbb Z} f_{H,n},\qquad
       \|f_{H,n}\|_2\le K(1+|n|)^{-2}\|g\|_{H^m},\\
 \operatorname{supp}(f_{H,n})&\subset E\cap
      \{c_1 H(1+|n|)^{-B}\le d\le c_2 H(1+|n|)^{-B}\}.
 \end{split}                                                           \tag{S4}
\]
The sum is in \(L^2\). The total source vanishes almost everywhere off \(E\) but its support closure may touch the edge. It vanishes in a whole transverse sector next to the buried face, so that the derivatives of \(LY_H\) through order \(J\) vanish at the edge by continuity from that sector.

### S2a. Flat profiles

Use the two-dimensional half-plane \(S>0\), tangential variable \(Y\) in this paragraph. Choose \(J+1\) smooth compactly supported volume sources \(\psi_j\) in a fixed open patch of \(1<(S^2+Y^2)^{1/2}<2\) inside the above sector. Their zero-Dirichlet decaying half-plane potentials \(P_j\) for \(-\Delta_{S,Y}\) can be chosen with
\[
           \frac{\partial_Y^\ell\partial_S P_j(0,0)}{\ell!}
                        =\mathbf 1_{\ell=j}\qquad(0\le\ell\le J).
\]
Indeed the half-plane Green kernel is the fundamental logarithm \(-(2\pi)^{-1}\log|x-z|\) minus its value for the reflected source. Its inward boundary derivative for a point source at \((S',Y')\) is
\[
                     \frac{S'}{\pi((S')^2+(Y-Y')^2)} .
\]
The \(J+1\) Taylor coefficients at \(Y=0\) are linearly independent on the patch. They are homogeneous functions of the source with distinct degrees \(-1-j\) and nonzero real analytic angular parts. Nonvanishing also follows by differentiating the nonconstant rational kernel successively in \(Y'\). Separating powers on radial subintervals and using angular analyticity proves independence. Smooth compactly supported sources separate these functions, giving the stated choices by linear algebra. These potentials are smooth up to the boundary and satisfy \(|\partial^\ell P_j|\le K_\ell(1+(S^2+Y^2)^{1/2})^{-1-\ell}\) for each derivative order, by subtraction of the two logarithms at infinity.

### S2b. Approximate jets at one scale

For a vector of smooth periodic amplitudes \(a=(a_j)\), take the actual outgoing zero-Dirichlet solution \(W_h a\) in \(G\) for source
\[
             f^a_h=h^{-1}\sum_j a_j(\theta)\psi_j(s/h,y/h)
\]
in the tube, zero elsewhere. Its \(L^2\) norm as a source is at most \(K\|a\|_{C^0}\), because the transverse area is \(O(h^2)\). Let \(S_h\) multiply component \(j\) by \(h^j\). We claim that for every integer \(k\ge0\)
\[
 S_h\mathcal J W_h a=a+\mathcal E_h a,\qquad
      \|\mathcal E_h a\|_{C^k}\le K_k h^{1/2}\|a\|_{C^{k+q}},
              \qquad q=J+8 .                                          \tag{S5}
\]
In particular \(q\) does not increase with \(k\). Also, writing \(M=J+4\),
\[
                   \|W_h a\|_{C^{J+2}(\text{tube})}
                              \le K h^{-M}\|a\|_{C^M}.                  \tag{S6}
\]
For (S6), the global local-in-space \(H^1\) estimate of the exterior problem and ordinary smooth-wall estimates through \(H^{M+2}\) suffice, since the \(H^M\) norm of the source costs at most \(K h^{-M}\|a\|_{C^M}\). Sobolev embedding applies in the fixed tube.

To prove (S5), use the approximation
\[
               W_h^{\rm app} a=h\,\chi(d)\sum_j a_j(\theta)P_j(s/h,y/h)
\]
with a fixed smooth cutoff equal to one near zero and vanishing before the outer edge of the coordinate tube. Its scaled jet is exactly \(a\). Write \(R_h=LW_h^{\rm app}a-f^a_h\). In the physical coordinates \(L\) has transverse principal part \(-\partial_s^2-\partial_y^2\) up to coefficients \(O(d)\), with the remaining second derivatives involving at least one \(\theta\)-derivative and smooth bounded coefficients. The same order of the transverse coefficient errors holds for all pure \(\theta\)-derivatives. The profile estimates give, with \(z=d/h\),
\[
 |\partial_\theta^k R_h|
       \le K_k\|a\|_{C^{k+2}}\left((1+z)^{-2}+h(1+z)^{-1}\right).
\]
Indeed a transverse second derivative multiplied by \(d\) costs \(O(z(1+z)^{-3})\), a transverse first derivative costs \(O((1+z)^{-2})\), and terms with no transverse derivatives cost \(O(h(1+z)^{-1})\). Cutoff derivatives satisfy the same bounds. Hence
\[
       \|\partial_\theta^k R_h\|_{L^2}\le K_k h\|a\|_{C^{k+2}} .
\]
On physical coordinate boxes of diameter \(O(h)\) at the edge, scaled spatial derivatives of order \(\ell\) of \(\partial_\theta^kR_h\) are bounded by \(K_{k,\ell}\|a\|_{C^{k+\ell+2}}\), by the same formula and smoothness of the coefficients and profiles. Scaled derivatives here mean derivatives in all three variables after dividing coordinates by \(h\).

Let \(Z_h=W_h a-W_h^{\rm app}a\). This outgoing solution has zero Dirichlet trace and source \(-R_h\). Choose a smooth compactly supported vector field \(T\) agreeing with \(\partial_\theta\) on the cutoff support and near the edge, and tangent to the wall. By the exterior \(H^1\) bound and smooth-wall estimates,
\[
 \|T^k Z_h\|_{H^2(\text{fixed working ball}\,\cap\, G)}
             \le K_k h\|a\|_{C^{k+2}} .
\]
For the induction, the commutator \([L,T^k]\) is a sum of differential operators of order at most two with smooth bounded compactly supported coefficients applied to \(T^l Z_h\), \(l<k\). This follows by commuting \(T\) past the lower order-index terms, since a commutator of a smooth vector field with a second order operator has order at most two. All resulting functions for \(k\ge1\) have zero wall trace by tangency and vanish outside a fixed ball. The source estimates just proved apply to \(T^k R_h\). These arguments can be applied directly to the smooth solutions at fixed positive \(h\).

The \(H^2\) bound, three-dimensional \(C^{0,1/2}\) embedding and the zero wall trace give \(|T^k Z_h|\le K_k h^{3/2}\|a\|_{C^{k+2}}\) on boxes of scale \(h\) touching the edge. After rescaling, on smaller boxes the \(H^{J+4}\) norms of \(T^k Z_h\) in the scaled coordinates are bounded by \(K_k h^{3/2}\|a\|_{C^{k+q}}\). In detail, use the local Dirichlet estimate bounding \(H^{J+4}\) by the larger-box \(L^2\) norm and the \(H^{J+2}\) norm of the scaled right hand side. The latter includes \(h^2 T^k R_h\) and terms from the commutator. The first is bounded by \(K_k h^2\|a\|_{C^{k+J+4}}\) on scaled boxes. The commutator terms, after multiplication by \(h^2\), use at most two scaled derivatives of lower \(T^lZ_h\) with uniformly smooth scaled coefficients. Induction on \(k\) on nested boxes gives the assertion with the same \(q\) for all \(k\). The number of boxes and constants may depend on \(k\). Scaled Sobolev embedding controls all derivatives through \(J+1\) at the edge. Removing one power of \(h\) for the unscaled normal derivative while retaining the \(h^j\) for the \(j\) tangential derivatives proves (S5).

### S2c. Removing the jet error

Fix \(b=2J+1\) here as an iteration count. For smooth data \(g\) define
\[
       P_hg=W_h\sum_{\ell=0}^b(-\mathcal E_h)^\ell S_hg .
\]
Telescoping (S5) gives \(\mathcal J P_hg=g+D_hg\) and
\[
 \|D_hg\|_{C^k}\le K_k h\|g\|_{C^{k+Q}},\quad
 \|P_hg\|_{C^{J+2}(\text{tube})}\le K h^{-M}\|g\|_{C^Q},\quad
 \|L P_hg\|_2\le K\|g\|_{C^Q},\qquad Q=(b+1)q+M .
\]
For the first estimate the remainder contains \(S_h^{-1}(\mathcal E_h)^{b+1}S_h\) up to sign, with cost \(h^{-J}h^{(b+1)/2}=h\). The second and third estimates follow from (S6) and the source bound. All sources in \(L P_hg\) retain the same radial support at scale \(h\). The letter \(Q\) in the derivative count here is unrelated to the room.

Expand on the arclength circle in frequencies \(2\pi n/|\Gamma|\), with unit-modulus exponentials \(e_n\), and write \(\langle n\rangle=1+|n|\). Choose integers
\[
                B>Q+2,\qquad m>BM+Q+3 .
\]
For \(g=\sum_n g_n e_n\), define
\[
       \mathcal P_Hg=\sum_n P_{h_n}(g_n e_n),\qquad
                 h_n=H\langle n\rangle^{-B}.
\]
The \(C^{J+2}\) norms on the tube sum absolutely, bounded in sum by \(K H^{-M}\sum_n\langle n\rangle^{BM+Q}|g_n|\le K H^{-M}\|g\|_{H^m}\). Sources sum absolutely in \(L^2\) and the exterior solution converges locally in \(H^1\) by the bounded inverse. The defect \(\mathcal D_H=\mathcal J\mathcal P_H-\mathrm{Id}\) satisfies
\[
 \|\mathcal D_Hg\|_{H^m}
     \le K_m H\sum_n\langle n\rangle^{m+Q-B}|g_n|
     \le K'_m H\|g\|_{H^m}
\]
by (S5) with the finite correction and Cauchy–Schwarz. This estimates the full defect even though the output need not preserve the input frequency. Choose \(H_0\) so the last operator norm is below \(1/2\). Set \(Y_H=\mathcal P_H(\mathrm{Id}+\mathcal D_H)^{-1}g\). The inverse has \(H^m\) operator norm at most two. For each corrected input coefficient the source norm is at most \(K\langle n\rangle^{Q-m}\|g\|_{H^m}\). This proves all assertions of (S4).

## S3. From the jets to true readings

Let \(Y\) be a test solving \(LY=0\) near \(\Gamma\) on the smooth fluid side, with zero trace on \(\partial A_i\) there, smooth in that collar and having uniform bounds through the orders used in S2. Apply (S4) to \(g=\mathcal J Y\). Then \(Y-Y_H\) has all derivatives of total order at most \(J+1\) zero on \(\Gamma\). Indeed derivatives with no \(s\)-derivative vanish by the wall condition. Those with one are the prescribed jets and their \(\theta\)-derivatives. For two or more, differentiate the equation determining \(\partial_s^2\) from all other terms, whose principal derivatives involve at most one \(s\)-derivative. Induct on the number of \(s\)-derivatives, using the vanishing derivatives of \(L(Y-Y_H)\) through order \(J-1\) at the edge and the available \(C^{J+2}\) regularity. Consequently
\[
        |Y-Y_H|+|\nabla(Y-Y_H)|\le K_Y H^{-M}d^{J+1}                    \tag{S7}
\]
near the edge by Taylor's formula. This estimate holds without requiring the sources to vanish in a full neighborhood of the edge.

Put \(\gamma=(J+1-p)/(4M)>0\). Choose a geometric sequence of scales \(H\) between \(R^{2\gamma}\) and \(R^\gamma\), with fixed ratio strictly exceeding \(c_2/c_1\). There are \(N\ge c\log(1/R)\) of them for small \(R\). Average the solutions \(Y_H\) at those scales, obtaining \(\overline Y\). In this section the overline on \(Y\) denotes this average. For each fixed \(n\) the corresponding \(N\) source supports are disjoint by (S4), hence the \(L^2\) norm of the average at that \(n\) is at most \(K_Y N^{-1/2}\langle n\rangle^{-2}\). Summing in \(n\) gives
\[
  \|L\overline Y\|_2\le K_Y(\log(1/R))^{-1/2},\qquad
  |Y-\overline Y|+|\nabla(Y-\overline Y)|
                    \le K_Y R^{-2\gamma M}d^{J+1}.                     \tag{S8}
\]
All averaged sources lie on the \(E\) side up to measure zero.

To apply this construction, pull the two totals to the same initial smooth exterior \(G_{A_i}\). Use the map from the initial physical configuration to the final one obtained by composing the final reference deformation with the inverse initial deformation. It is the identity on \(E\) and \(\Sigma\) by the tapered support construction. Write \(\widetilde U_f\) for the pulled-back total and \(W=\widetilde U_f-U_i\). This difference has zero trace on the entire physical wall, is outgoing, and satisfies
\[
         \|W\|_{L^2(E\cap B_D)}\le K\tau                               \tag{S9}
\]
on a fixed working ball, by (G2) for the two physical totals and their common envelope total \(Z\). It has trace \(\chi_f-\chi_i\) on \(\Sigma\).

Truncate on a sphere strictly beyond the support of every deformation and source. Use the complex bilinear truncated Helmholtz form \(a_i\) for the true smooth exterior of \(A_i\), with the outgoing Dirichlet to Neumann operator subtracted on the sphere. With \(a_f^\#\) the pulled-back form from the final exterior, the exact weak identity is
\[
        a_i(W,V)=(a_i-a_f^\#)(\widetilde U_f,V)=:\ell(V)                \tag{S10}
\]
for every \(H^1\) test of zero physical wall trace. Indeed both inhomogeneous sphere functionals for the incident wave are identical. No linearization is used. The difference contains only volume gradient and mass terms. Its coefficient differences are bounded in modulus by
\[
                  K\sum_\mu \mathbf1_{\{d\le K r_\mu\}}
                                      \|h_\mu\|_{C^1}.                \tag{S11}
\]
To see this, in the reference chart the extension is linear in height and its first derivative is bounded by a fixed constant times the \(C^1\) height norm, using vanishing at the edge and taper width proportional to edge distance. The support for each summand is in the indicated tube, also in the initial coordinates by uniform bi-Lipschitz bounds. The derivative of the transition map minus the identity is the difference of the two reference deformation derivatives times the initial inverse derivative. The determinant and inverse matrix expressions defining the pulled-back coefficients are Lipschitz on the safe chart. This proves (S11), with no need for an estimate of individual intermediate shapes. The pulled-back final total has bounded \(H^1\) norm on the working ball by the compact-family bounds.

Take the test \(Y\) as above, defined also globally on the truncated fluid with zero physical wall trace. From (S1), (S8), (S10), (S11) and Cauchy–Schwarz,
\[
 \begin{split}
 |\ell(Y-\overline Y)|
    &\le K_Y R^{-2\gamma M}\sum_\mu r_\mu^{J+1}\|h_\mu\|_{C^1}\\
    &\le K_Y\tau R^{J+1-p-2\gamma M}
      =K_Y\tau R^{(J+1-p)/2}.
 \end{split}
\]
Since \(\overline Y\) is outgoing, the symmetry of the sphere operator gives
\[
     \ell(\overline Y)=\int_E W\,L\overline Y,\qquad
     |\ell(\overline Y)|\le K_Y\tau(\log(1/R))^{-1/2}
\]
by (S9). This proves the corresponding bound for \(a_i(W,Y)\).

For far-field readings take the mathematical test \(Y=U_{A_i}(\cdot;-\omega,1)\). It has uniform smooth bounds near the edge for all \(\omega\) by the smooth wall and bounded incident lifts. Integration by parts in \(a_i(W,Y)\) gives on the sphere \(\int(W\partial_rY-Y\partial_rW)\), since \(LY=0\) and \(W\) is outgoing. The outgoing part of \(Y\) cancels. The incident factor \(e^{-i\omega\cdot x}\) gives exactly \(F_f(\omega)-F_i(\omega)\) with the FF4 fundamental solution \(e^{i|x-y|}/(4\pi|x-y|)\). For a trace reading take the outgoing test \(LY=\psi\,\delta_\Sigma\), \(Y=0\) on the true wall. It exists by the truncated inverse with a bounded trace functional. It is uniformly smooth in a collar of the edge since \(\psi\) has compact support in the open face, and the weak identity gives \(a_i(W,Y)=\int_\Sigma\psi(\chi_f-\chi_i)\). This proves (S2). The first weak assertion in (S3) follows by density of such \(\psi\) and the uniform \(L^2\) bound from (G1).

## S4. Weak continuity for both Robin components

We detail the passage to the second assertion of (S3). Take any subsequence of endpoint pairs. Compactness permits a further subsequence along which both geometries converge smoothly, necessarily to the same limit because the changes are supported where \(y_{\rm ref}\le R\). The operators \(C\) and the face \(\Sigma\) are fixed. Let \(z\) solve the current room problem with Robin datum \(h\in L^2(\Sigma)\), zero on \(I\), for each of these configurations. For fixed \(h\), the pulled-back solutions converge in \(H^1\) to the limit solution by operator-norm continuity of the variational inverses. Their traces converge in \(L^2(\Sigma)\).

In fact these traces converge in \(H^1(\Sigma)\), with zero extension to the other face of \(\partial E\). To verify this, their Neumann data \(h-C\gamma z\) converge in \(L^2(\Sigma)\). Approximate the limiting data in \(L^2\) by a smooth function supported inside \(\Sigma\). In each room solve \((-\Delta+1)\widetilde z=2z\), using this approximating Neumann datum and zero on \(I\). The difference \(z-\widetilde z\) is small in \(H^1\) by coercivity for the shifted mixed equation, and its trace is small in \(H^1(\Sigma)\) by the mixed Rellich estimate in G2, uniformly for sufficiently late terms. For each fixed approximating datum the functions \(\widetilde z\) are bounded in \(H^2\) uniformly by the reflected mixed estimate in G2 near the edge and smooth Neumann lifts away from it. Hence their traces are precompact in \(H^1(\Sigma)\) by compact trace of first derivatives after smooth pullback to a common room. This proves precompactness of the original traces and therefore their convergence to the same limit. Their \(H^1\) zero extensions converge in the same way by vanishing on the rim.

For each component, write \(\chi^{(1)},\chi^{(2)}\) for the real and imaginary parts of the physical trace on the current geometry. The reverse pairing in G5 is
\[
 \int_\Sigma h(\chi^{(j)}-t_j)=
       \int_\Sigma (\gamma z)\big(d_j+C\chi^{(j)}\big),
 \qquad
 d_1+i d_2=(T_+\widetilde\chi)|_\Sigma .
\]
Here \(\widetilde\chi\) is zero-extended to \(\partial E\), and \(T_+\) uses the normal into \(E\). Separate real and imaginary parts by the outgoing and incoming maps \(T_+\widetilde\chi,T_-\overline{\widetilde\chi}\), and move each map bilinearly onto the zero extension of \(\gamma z\). By (G4) the resulting test functions converge strongly in \(L^2\) at both endpoints to the same limits. The term with \(C\) has the same property by boundedness and bilinear symmetry. Subtract the endpoint identities and divide by \(\tau\). Each normalized \(\chi\) is bounded in \(L^2\), and the normalized difference is weakly null by S3. This proves the desired weak limit of the normalized difference of the two \(t_j\), first on the further subsequence and hence on the whole sequence. It proves (S3) without claiming that either individual normalized endpoint trace is weakly zero.

## S5. A single dyadic level for the coded directions

Now use (C3), so \(J_c=C_*-i\,\mathrm{Id}\) is compact on \(L^2(\Sigma)\). We use \(J_c\) for the impedance correction to avoid confusion with the jet order in S2. On the same state write \(B=\gamma\mathcal R\) for the local Robin-to-trace operator and
\[
     \Phi_*=\|t\|^2+\Im\langle t,J_c t\rangle,\qquad
     \Phi_0=\|t+BJ_c t\|^2
\]
as in the encoded-step comparison. These formulas are for the simultaneous objective and monitor at one geometry. The forms for the local problem on a common reference room give operator-norm continuity of \(B:L^2(\Sigma)\to L^2(\Sigma)\) under the smooth convergence just used in S4. The difference of the two quantities is
\[
   \Phi_0-\Phi_*=2\Re\langle t,BJ_c t\rangle+\|BJ_c t\|^2
                                    -\Im\langle t,J_c t\rangle .
\]
It follows from (S3) that for any endpoints satisfying (S1) with \(\tau=\max(\sqrt{\Phi_{*,i}},\sqrt{\Phi_{*,f}})\),
\[
             (\Phi_0-\Phi_*)_f-(\Phi_0-\Phi_*)_i=o(\tau^2).              \tag{S12}
\]
Indeed normalize both \(t\)'s by \(\tau\), use boundedness from (R1), and pass to a subsequence on which both are weakly convergent to the same limit and both \(B\)'s converge in operator norm to the same operator. Compactness of \(J_c\) gives strong convergence of the corresponding normalized correction terms to the same limit. Each displayed scalar pairing therefore has equal limits at both ends.

Consider an attempted series of stretches of (C8) steps at initial \(\tau=\sqrt{\Phi_{*,i}}\to0\), with the hypotheses of P1 of the encoded-step comparison, including \(r\to0\), \(\beta(D_0-E_*)>(2P+3)\kappa\) and the favorable half-remainder bound. Use the stated normalization in the coding manuscript by \(1/\max(1,\|h_{\rm raw,ref}\|_{C^1})\) after transfer to the reference wall. Suppose all step starts are in a common compact smooth family with positive chart margin, as are the endpoints. Stop each stretch at the first fixed factor decrease
\(\Phi_{*,f}\le\xi\Phi_{*,i}\), \(0<\xi<1\).
We show this cannot occur for arbitrarily small initial \(\tau\).

At each step start \(\tau_{\rm cur}>\sqrt{\xi}\,\tau\). The raw speed norm in the reference chart is at most \(K r^{-1}n^6\) by (C8) and uniform transfer. Its normalized gain satisfies
\[
            u\ge c\,\tau r^{2+E_*}n^{-P-7}\ge c'\tau r^5 .
\]
Indeed \(n\le K r^{-2(D_0-E_*)/(2P+3)}\), and \(2+E_*+2(P+7)(D_0-E_*)/(2P+3)<5\) for the \(P>20\) in (C3). Constants may depend on \(\xi\). The arbitrary scales within a stretch need not be comparable. With step parameter \(0<q\le C u\), P4 of the encoded-step proof gives an actual decrease at least \(qu/2\) for sufficiently small starting levels. The reference increment has \(C^1\) norm at most \(q\) and is supported in \(y_{\rm ref}\le K r\). Thus summing the actual decreases gives
\[
               \sum_{\rm steps}(K r)^5
                         \|\Delta w\|_{C^1}\le K'\tau .
\]
The largest of the radii \(K r\) tends to zero by the shrinking-scale hypothesis. Consequently these endpoints satisfy (S1) with \(p=5\).

On the other hand, (P1) for some fixed \(a<1\) gives
\[
   (\Phi_0-\Phi_*)_f-(\Phi_0-\Phi_*)_i
       \ \ge\ (1-a)(\Phi_{*,i}-\Phi_{*,f})
       \ \ge\ (1-a)(1-\xi)\tau^2 ,
\]
contradicting (S12). This proves that even a **single fixed relative decrease** cannot be sustained arbitrarily near zero by the specified shrinking moment updates under their uniform prior assumptions. The result permits isolated successful steps, and says nothing against positive-error descent by other velocities. A path using other directions would have to account for the decrease of the local quantity as well as the coded one. The transfer calculation does not construct a path or a physical counterexample.
