# An exact test of the proposed angular rank bound for nested obstacles

## Statement

Fix the prescribed \(k>0\) and \(d\in S^2\). Use area measure \(d\sigma\) on the unit sphere and the Herglotz convention \(H\alpha(x)=\langle\alpha(\omega),e^{ik\omega\cdot x}\rangle\), extended complex linearly to distributions. Thus \(H\delta_d=p_d\). Write \(\Phi^\pm(x)=e^{\pm ik|x|}/(4\pi|x|)\).

Consider two strictly nested smooth CB obstacles \(D_-\Subset D_+\), with \(\overline{D_-}\subset D_+\). Suppose their full complex far fields coincide for the entire incidence \(H(\delta_d+h)\), where \(h\in C^\infty(S^2;\mathbb C)\) denotes a density with respect to \(d\sigma\). The equality here is for the specified mixed incidence. Put \(\Omega=D_+\setminus\overline{D_-}\), and let \(E\) be the full complex Dirichlet eigenspace at \(k^2\) on \(\Omega\). For \(e\in E\), set \(r_e=\partial_{\nu_+}e|_{\partial D_+}\), with normal pointing out of \(D_+\), and \(g_e=(S^+r_e)|_{D_+}\), where \(S^\pm\) are the single layers of \(\Phi^\pm\) on \(\partial D_+\). Let \(K\) be the set of angular distributions \(\alpha\) for which \(g_e=H\alpha\) throughout \(D_+\) for some \(e\in E\). Define
\[
K_d=K\cap\{\ a\delta_d+b\delta_{-d}+f:\ a,b\in\mathbb C,\ f\in C^\infty(S^2)\ \},
\qquad A_d(a\delta_d+b\delta_{-d}+f)=(a,b).
\]
Then \(A_d(K_d)=\mathbb C^2\). There exist two fixed profiles in \(K_d\) for which the determinant of the degree-\(L\) Gram matrix with weights \(1/(1+\ell(\ell+1))\) is \((\log L)^2/(4\pi^2)+O(\log L)\).

For the application, assume the specific archived local two-wall existence statement J10. At \(k=1,d=e_3\), for every sufficiently small \(t>0\) it supplies two strictly nested analytic sphere deformations converging in \(C^2\) to concentric spheres of radii \(a\) and \(b=a+2\pi\), with a common outgoing scattered field under
\[
 I_t=t p+(1-t)q_0+c_1(t)Q_1+c_2(t)Q_2.
\]
Here \(q_0\) is a finite linear combination of regular spherical waves of degrees zero and three, and \(Q_1,Q_2\) are regular waves of degrees one and two. The coefficient of the degree-zero wave in \(q_0\) is nonzero. Under precisely this existence input, for each prescribed \(k,d\) there are strictly nested CB obstacles giving the rank and Gram conclusions above, although their far fields for the prescribed pure \(p_d\) are different. In normalized coordinates the pure-plane \(L^2(S^2)\) discrepancy is bounded below by a positive constant independent of all sufficiently small \(t>0\). The smooth part of the first normalized incident profile uses only harmonic degrees at most three.

## Proof

For the mixed incidence \(I=H(\delta_d+h)\), let \(U\) be the inner obstacle's physical total field. Its restriction to the exterior of the outer obstacle is the outer obstacle's total field by Rellich's lemma and continuation on that connected exterior. On the outer wall \(U\) is smooth from both sides since it lies in the inner obstacle's fluid. Both wall values are zero. Thus \(e=U|_\Omega\) belongs to \(E\) and its trace \(r_e\) is the actual exterior normal derivative of the outer total field. This retains all of \(\Omega\).

For completeness let \(W=I\) inside \(D_+\) and \(W=I-U\) outside. The values match across \(\partial D_+\). The exterior-minus-interior normal derivative jump is \(-r_e\). Integration by parts gives \((\Delta+k^2)W=-r_e\,\delta_{\partial D_+}\), which is also the equation for \(S^+r_e\). The difference is a whole-space homogeneous solution, outgoing at infinity. It is zero by the outgoing uniqueness theorem for the whole space (zero imaginary flux on any enclosing sphere gives zero far field, then Rellich and continuation). Hence \(g_e=I\). In particular \(\alpha_1=\delta_d+h\) is in \(K_d\).

The conjugate \(\bar e\) is another member of the same eigenspace and \(r_{\bar e}=\bar r_e\). Direct integration over the sphere gives
\[
 (S^+-S^-)\bar r_e(x)
 =\frac{ik}{8\pi^2}\int_{S^2}e^{ik\omega\cdot x}
     \int_{\partial D_+} e^{-ik\omega\cdot y}\bar r_e(y)\,dS_y\,d\sigma(\omega).
\]
Indeed \(\int_{S^2}e^{ik\omega\cdot z}d\sigma=4\pi\sin(k|z|)/(k|z|)\), with the continuous value at zero. The inner integral is smooth in \(\omega\). Since \(S^-\bar r_e=\overline{S^+r_e}\), on \(D_+\) this gives
\[
 g_{\bar e}=H(\delta_{-d}+h_2),\qquad
 h_2(\omega)=\overline{h(-\omega)}
  +\frac{ik}{8\pi^2}\int_{\partial D_+}e^{-ik\omega\cdot y}\bar r_e(y)\,dS_y .
\]
Consequently \(\alpha_2=\delta_{-d}+h_2\) lies in \(K_d\). The two point masses have disjoint supports and are independent modulo smooth densities. The images of \(\alpha_1,\alpha_2\) are the two coordinate vectors. All of these identities are linear source identities in the original physical geometry. No antipodal far-field measurement is used.

To check the quantitative assertion, choose any orthonormal spherical harmonic basis \(Y_{\ell m}\) for area measure. Pair each profile with \(\overline{Y_{\ell m}}\), denote the resulting coefficients by \(\alpha_{i,\ell m}\), and form \(G_{ij}(L)=\sum_{\ell\le L,m}w_\ell\alpha_{i,\ell m}\overline{\alpha_{j,\ell m}}\). The addition theorem gives an atom's diagonal contribution \(\sum_{\ell\le L}w_\ell(2\ell+1)/(4\pi)=(\log L)/(2\pi)+O(1)\). For opposite atoms the summands have the additional factor \((-1)^\ell\), giving a bounded sum. Smooth densities have square-summable coefficients with every power weight by repeated application of the sphere Laplacian, so all cross terms involving a smooth density are absolutely summable. The two diagonal entries are \((\log L)/(2\pi)+O(1)\) and the off-diagonal entries are \(O(1)\). The determinant formula follows. All profiles are fixed before \(L\) increases.

For J10 choose one sufficiently small positive \(t\) and divide the *whole mixed scattering solution* by \(t\). Linearity gives incidence \(p+[(1-t)q_0+c_1Q_1+c_2Q_2]/t\) and the same scattered response for its two obstacles. Every regular zonal wave \(j_\ell(r)P_\ell(e_3\cdot\hat x)\) has density \(P_\ell(e_3\cdot\omega)/(4\pi i^\ell)\) by the plane-wave spherical harmonic expansion, also at \(x=0\) by continuity. In particular the bracket divided by \(t\) is \(Hh_t\) for a smooth density in degrees at most three. Its nonzero constant coefficient persists for \(0<t<1\). This proves the claimed mixed matching. All tails above degree three of \(\alpha_1\) agree exactly with the prescribed atom.

At \(t=0\) the pure-plane far fields of the two concentric balls differ. In degree one the incident plane has nonzero coefficient; the Dirichlet scattered coefficient for radius \(s\) is that coefficient times \(-j_1(s)/h_1^{(1)}(s)\). Both real-axis Hankel denominators are nonzero by their Wronskian. With \(b=a+2\pi\), use \(j_1(s)=(\sin s-s\cos s)/s^2\) and \(y_1(s)=(-\cos s-s\sin s)/s^2\). They give
\[
 j_1(b)y_1(a)-j_1(a)y_1(b)=\frac{b-a}{a^2b^2}\ne0.
\]
Equality of the two degree-one ratios would force this determinant to vanish. Let \(\eta>0\) be the \(L^2\)-norm of the pure-plane far-field difference at the two balls. The full exterior Dirichlet scattering solution and far field for a fixed smooth incident field depend continuously on a small \(C^2\) diffeomorphic deformation of a smooth obstacle. One direct justification uses a fixed large outer sphere, its exact outgoing DtN condition and the \(H^1\) variational problem with zero inner trace for the total field. Pull back by maps agreeing with the identity near the outer sphere. The coefficients of the volume gradient and mass forms converge in \(L^\infty\), hence the bounded variational operators converge in norm into the dual. The base truncated direct problem is invertible at each real \(k>0\) by exterior Dirichlet uniqueness, the Fredholm alternative and the outgoing DtN reduction. Its inverse persists by Neumann series. The incident forcing on the outer sphere is fixed, so the outer traces converge in \(H^{1/2}\); the outgoing lift maps this trace continuously to its far field. The small normal sphere graphs have the required diffeomorphisms by a radial cut-off extension. Therefore the discrepancy is at least \(\eta/2\) for all sufficiently small \(t>0\). This justifies the pure-plane distinction without interpreting \(h_t\ne0\) alone as such a distinction.

For general preassigned \(k,d\), choose an orthogonal \(O\) with \(O e_3=d\), put \(y=kO^Tx\), and transform each material by \(x=Oy/k\). The plane becomes \(e^{ikd\cdot x}\) with coefficient one. The smooth angular density rotates by \(O\), and the FF4 far field becomes \(k^{-1}F_1(O^T\theta)\) where \(F_1\) denotes the corresponding normalized-frequency far field. Strict inclusion, all three connectivity conditions and the entire smooth boundary persist. Mixed equality and pure inequality follow at these fixed data.

## Connection with the historical source

The J10 assumption is the local entire-incidence family in the corrected C095 carrying proof, in the section headed “Actual local auxiliary two-zero-wall continuation with the prescribed full plane-insertion direction”. The degree bound and \(b=a+2\pi\) are explicit in its construction C. The C095 erratum at equation J1 preserves the derivatives on the input of the Leibniz product. The argument above uses the local family before the remote tori, the degree argument for returning the auxiliary controls to zero, or any disconnected-obstacle conclusion. The distinct profiles test exactly the definition of \(K_d\) in C135. If the local existence input holds, the proposed universal rank bound and its corresponding subquadratic logarithmic Gram bound both fail on one fixed nested CB geometry. The weaker question whether the *pure* \(\delta_d\) lies in \(K\) for some legal pair remains open.

The present audit object treats J10 as the explicit premise stated above. Its independent verification has a different scope from an audit of the complete construction of J10 or of the original CB conjecture.

