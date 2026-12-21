# Paying for increasing exact buried-edge conditions without losing a near-optimal true pressure step

This proof concerns actual fixed-envelope buried updates in CR VI, with the true incident and loads of G1 and F1. It gives a conditional correction to a quantitative pressure step. At the cost of a negligible part of that step's genuine gain, one can exactly clear an increasing finite list of the independent necessary conditions on the reentrant intersection field. The cost is summable in every fixed smooth norm on a path of the indicated quality. One can also retain a full, separated, controllably resonant Dirichlet cluster and bound the cost to the second pressure residual. This does not establish a forward invariant family.

## EP1. Statement

Fix the envelope \(O\), the true incident \(e^{iz}\), the one-room geometry, and one fixed bounded symmetric coercive-imaginary impedance as in G1. Keep the true \(Z,g,\Sigma\), its measure and the impedance unchanged. Use a compact smooth family with positive chart margins as in G7. The actual exterior pressure has a first-order expansion \(g=sG(\theta)+o(s)\) on \(\Sigma\), with complex notation for the two real phases and \(s\) the distance into the face. Assume \(G\) smooth and nonzero on some open arc of the edge. This hypothesis is weaker than the two-direction margin used by the coded step.

Write \(D=A\cap MA\), \(Y\) for its true total, and \(a_\psi(Y)\) for the first projected coefficient of F1, \(\mu=2/3\) at the reentrant angle. All tests below use this same real physical field interpreted as a complex pair, with the bilinear convention. The tests can be chosen as a countable dense subset of smooth complex seam functions, fixed before the updates using \(G\) only.

Consider any sequence of actual pressure steps within the family. Write \(\tau=\sqrt{\Phi_i}\to0\) for the starting norm, use a hat for the endpoint of the given step, and assume
\[
                 \Delta=\Phi_i-\widehat\Phi>0,\qquad
                 \Delta=\tau^{2+o(1)} .                               \tag{EP1}
\]
A fixed positive relative decrease is allowed, as is the small-step rate in the full trace coding calculation. The notation means \(\log\Delta/\log\tau\to2\). There are true additional smooth buried changes at the hatted states, of cost at most \(\tau^{1-o(1)}\) in each fixed \(C^m\) norm, with the following properties.
\[
 \begin{split}
             a_{\psi_l}(Y_{\rm new})&=0\qquad(1\le l\le p(\tau)),
                       \qquad p(\tau)\longrightarrow\infty ,\\
             |\Phi_{\rm new}-\widehat\Phi|&=o(\Delta).
 \end{split}                                                            \tag{EP2}
\]
For these functions \(p(\tau)\) one may always pass to a sufficiently slowly growing initial segment of the test list.

Optionally suppose every hatted room has its **full** Dirichlet cluster of fixed multiplicity at one, with uniform outside gaps and the unrestricted real matrix rank condition (J1) of the tandem calculation persisting on the compact family. No extra symmetry of speeds is imposed. The correction can keep this exact cluster including all levels in it, and for the fixed bounded positive definite metric with bounded inverse defining the full pressure distance \(\Psi\) in (J2) can also give
\[
                      |\Psi_{\rm new}-\widehat\Psi|=o(\Delta).          \tag{EP3}
\]
For this optional estimate we use the uniform corner mode bounds of J2, or just the uniform bounds \( |e|\le K r^2,\ |\nabla e|\le K r,\ |\nabla^2 e|\le K\) near the seam for all unit Dirichlet modes of the cluster. These follow from its leading homogeneous quadratic expansion with a conormal remainder of order greater than two, on a family where those estimates are uniform. One may take the displayed bounds explicitly as hypotheses. If the original step decreases both objectives by at least a constant times \(\Delta\), the corrected step retains both decreases up to a relative error tending to zero. No existence of the original simultaneous quantitative step is asserted here.

## EP2. A suitable dense list and physical size bounds

Choose an arc \(J\) of compact closure on which \(|G|\ge c>0\). The list can be chosen so that
\[
        \{\Re(G\psi_l),\ \Im(G\psi_l):1\le l\le p\}
                    \text{ are real-linearly independent on } J        \tag{EP4}
\]
for every finite prefix. In fact repeat each member of a countable dense set of smooth complex tests infinitely often. At each stage perturb that member by \(\epsilon(u+i v)/G\) supported in \(J\), with \(u,v\) real smooth compactly supported there and independent modulo the earlier real span. Such functions exist by infinite dimension. In the real quotient by that span the two new components are independent except possibly for finitely many \(\epsilon\), as one sees by applying two linear functionals separating \(u,v\) and taking the determinant with a nonzero quadratic coefficient. The perturbation can be arbitrarily small in the first \(j\) smooth norms at stage \(j\), securing density.

In the calculations that follow use hatted states as new starting states, suppressing hats. Their pressure norm is at most \(\tau\). By (AI1) and (AI2) for any fixed \(p\), with \(a=(a_{\psi_l})_{l\le p}\), one has
\[
               |a(Y)|\le K_{p,\delta}\tau^{1-\delta}
                                      \qquad(0<\delta<1).              \tag{EP5}
\]
Also \(\chi=U_A|_\Sigma\) and the two jump functions in AI1 have fixed smooth norm bounds \(K_{m,\delta}\tau^{1-\delta}\). The full exterior physical fields have bounded smooth norms up to their own walls on these compact families.

We need a local comparison on the buried side. Use \(U_*\) from AI1, equal to the actual \(U_A\) on \(G_A\) and its mirror in the additional reflected room. In the truncated \(G_D\), \(Y-U_*\) has opposite jumps to \(U_*\) on the one cut \(M\Sigma\). Lift its value jump into the mirrored room, zero on the buried side. The lift can be bounded in energy by \(K\|J_0\|_{C^1}\) since \(J_0=0\) at the edge. For instance straighten the two faces to a quadrant in local charts, extend the face values constantly in the other direction with a fixed cutoff and take a partition of unity. After subtraction the difference is an energy field with zero physical boundary value. Its weak load is the remaining derivative jump paired with traces and the negative volume form of the lift. Thus by the outgoing truncated inverse on \(G_D\), uniform by compact smooth charts with fixed angle and positive margins,
\[
                \|Y-U_A\|_{H^1(Q)}
                   \le K_{\,\delta}\tau^{1-\delta}.                    \tag{EP6}
\]
In writing this weak equation the normal terms of \(U_*\) on the cut are its actual smooth derivatives from the two pieces. The outgoing incident difference is zero. This argument uses no uniform estimates on a degenerating port sequence.

Let \(N\) point from the buried material into the fluid. Write \(r\) for the transverse distance on \(I\) in the signed-distance chart of F1. Along the sequence the true smooth pressure satisfies
\[
 \partial_N U_A|_I=b_0(\theta)+r(-G(\theta)+o(1))+O(r^2),
              \qquad \|b_0\|_\infty\le K\tau^{1/2}.                    \tag{EP7}
\]
Indeed \(b_0\) equals the derivative into the internal test face of the physical trace \(\chi\) by orthogonality. At each compact limit, (G1) gives a true exact match. The limiting smooth \(U_A\) has zero gradient at the seam. If \(e_\Sigma,e_I\) are the two transverse unit tangent directions from the seam into \(\Sigma,I\), the outward material normal on \(I\) equals \(e_\Sigma\) there and the normal from \(Q\) into \(E\) equals \(-e_I\). The derivative along \(\Sigma\) of the latter conormal is \(-\nabla^2U_A(e_\Sigma,e_I)=G\) by agreement with \(Z\). The derivative along \(I\) of its material conormal is the opposite, since variations of the normals pair with the zero gradient. This gives (EP7) by compactness and smooth convergence in physical charts. At radius \(s\) the normal derivative in (EP6) is bounded in \(L^2(I\cap\{s<r<2s\})\) by \(K s^{-3/2}\tau^{1/2}\) using the interior of the smooth buried face at that scale. This deliberately loose estimate follows by the scaled local homogeneous Dirichlet \(H^2\) bound and scaled trace inequality on bounded-overlap balls of size comparable to \(s\) avoiding \(\Sigma\).

## EP3. Leading rank and nonlinear inversion

First keep \(p\) fixed. Take any \(s=\tau^{o(1)}\to0\). The notation means \(\log s/\log\tau\to0\). For real velocities \(h=\xi(r/s)\ell(\theta)\) with fixed smooth \(\xi\) compactly supported in \((1,2)\) and real smooth \(\ell\) supported in \(J\), the differential (F6) gives
\[
    d a_\psi[h]=
       \frac{2\mu}{\pi}s^{1-\mu}
        \left(\int_1^2 \xi(v)v^{-\mu}\,dv\right)
                 \int_\Gamma G\ell\psi\,d\theta
                   +o(s^{1-\mu}).                                    \tag{EP8}
\]
To see the error control, write \(W_\psi=W_0+W_1\) as in F4. On \(I\), \(\partial_N W_0=\mu r^{-1-\mu}\psi(1+O(r))\), using that \(N\) points into the sector, and \(dS=(1+O(r))\,dr\,d\theta\). The regular part has
\[
             \|\partial_N W_1\|_{L^2(I\cap\{s<r<2s\})}\le K_\psi s^{-1/2}.
\]
Use the dyadic proof in AI2 now with zero-Dirichlet boundary balls on \(I\) in place of interior balls. The source is \(O_\psi(r^{-1-\mu})\), the local energy is bounded, and angular Poincaré gives the needed volume estimate. Multiplication by the \(O(s)\) smooth wall pressure in (EP7) on this strip therefore gives \(O(s)\) in the integrated derivative. Replacing \(\partial_N Y\) by \(\partial_N U_A\) costs at most \(K_\psi s^{-2-\mu}\tau^{1/2}\) by (EP6) and the leading norm \(O(s^{-1/2-\mu})\). All terms involving \(\tau^{1/2}\) times fixed inverse powers of \(s\) are negligible. Equations (EP7) and (F6) now give (EP8), including its sign.

Choose a nonnegative nonzero \(\xi\). By (EP4) choose \(2p\) angular functions \(\ell\) giving an invertible real leading matrix in (EP8). For coefficient vector \(b\in\mathbb R^{2p}\) let the physical normal displacement be the sum of the corresponding probes times these coefficients. Extend into an ambient tube of width a small multiple of \(s\), with an ordinary smooth taper, avoiding the test face, edge and mirror plane. Apply the reflected displacement for the second material. This costs \(K_{m,p}s^{-m}|b|\) at each fixed order \(m\). For \(|b|\le c_p s\) the maps are diffeomorphisms with small \(C^1\) increments and identity in a tube of radius \(c'_p s\) at the edge. They preserve all physical conditions and the strict geometric margins for sufficiently small \(c_p\).

With the optional cluster constraint include finitely many additional restoring velocities of coefficient vector \(c\), supported a fixed distance from the edge. By (J1) and compactness one can work in a finite cover with uniformly invertible restoring matrices and uniformly smooth velocities. Dirichlet matrix differentiation and the local cluster construction of J1 give \(c=c(b)\) restoring the complete cluster exactly. For clarity the restricted energy minus mass matrix in the transported orthonormal spectral frame has bounded second derivatives of orders \(K_p s^{-2}\), \(K_p s^{-1}\), \(K_p\) in the \(bb,bc,cc\) blocks. These follow by the first-spatial-derivative bounds on the pulled forms, the common resolvent circle and differentiating the bounded inverses there. The derivative in \(b\) at zero costs \(K_p s^3\) by (J1), since the strip area is \(O(s)\) and the mode conormals on the strip are \(O(s)\). In the variables \(b/s,c\) the derivatives through order two are uniformly bounded and the restoring block has a bounded inverse. Thus the implicit function theorem in a common small scaled ball, or contraction with the initial restoring inverse, gives
\[
             |c(b)|\le K_p(s^3|b|+s^{-2}|b|^2),\qquad
             \|D^2 c\|\le K_p s^{-2}.                                \tag{EP9}
\]
The sign of the normal in the matrix map is immaterial for its rank. The other levels remain separated by the initial uniform gap and small form change. Without the constraint use \(c=0\).

In the composite map to \(a\), these corrections change the derivative at zero by \(O_p(s^3)\), since each remote derivative is bounded by the fixed-tube form argument of F5. The leading rank (EP8) persists. In the same scaled ball the full second derivative of \(a\) is bounded by \(K_p s^{-2-\mu}\). Indeed the pulled-back energy solution in the intersection exterior has derivatives through order two in variables \(b/s\) bounded by a fixed constant, including (EP9). This follows by differentiating the bounded inverse with the small \(C^1\) chart change. The derivative fields satisfy the unchanged homogeneous equation on the tube of radius \(c'_p s\). The norm of coefficient extraction from the energy norm on that smaller tube costs \(K_p s^{-\mu}\) by translating the cylinder estimate in F2. Specifically with \(t'=t+\log(c'_p s)\) its bounded coefficients and weighted error estimates are uniform, whereas \(e^{-\mu t}=(c'_p s)^\mu e^{-\mu t'}\). This gives the stated second derivative bound in \(b\).

Consequently, writing \(A\) for the real derivative at zero, the composite map is
\[
         a(b)=a(0)+A b+\mathcal R(b),\qquad
      \|A^{-1}\|\le K_p s^{-(1-\mu)},\qquad
      \|D\mathcal R(b)\|\le K_p s^{-2-\mu}|b|.
\]
There is an exact zero with
\[
                         |b|\le K'_p s^{-(1-\mu)}|a(0)| .               \tag{EP10}
\]
If \(a(0)=0\) take \(b=0\). Otherwise use \(b\mapsto-A^{-1}(a(0)+\mathcal R(b))\) in a ball of radius twice the inverse bound times \(|a(0)|\). By (EP5) and the scale condition this radius is smaller than every fixed power of \(s\) on a late tail, and the Lipschitz constant tends to zero. The contraction maps the ball into itself, proving (EP10). These actual endpoints have increments tending to zero in every fixed smooth norm and retain positive margins.

## EP4. Cost to the true objectives

For the physical trace the Eulerian derivative of the exterior solution has wall data \(-h\partial_N U_A\), including the remote restoring displacements. The normal wall sizes in (EP7), the strip area \(O(s)\) and (EP9) give \(L^2\) norm at most \(K_p s^{3/2}|b|\) for these data at the displacement (EP10). The transverse trace bound (B5) of the paired proof applies to the resulting solution. There is no direct evaluation term on the fixed face. The finite Taylor remainder in \(L^2(\Sigma)\) is \(O_p(s^{-2}|b|^2)\) by pulling back the smooth-wall truncated inverse as in B4, along the straight segment with final displacements \(b,c(b)\). It is negligible compared with \(s^{3/2}|b|\). Thus
\[
                        \|\chi_{\rm new}-\chi\|_2\le K_p s^{3/2}|b| .
\]
We need a difference estimate, since two constants in a norm equivalence alone cannot pay for a small prescribed gain. In the pairing of G5 with a unit \(L^2\) Robin test, use the old and new room solutions \(z,z_{\rm new}\) of that testing problem. Their traces differ in \(L^2\) by \(O_p(s^{-1}|b|)\) by the pulled variational forms. Each trace separately is bounded in \(H^1\) with zero rim values by G2. In the difference of the G5 identities put the change in \(\chi\) against the new test. Move both outgoing and incoming exterior maps to this test by bilinear symmetry, as in G5, for a bound \(K\|\chi_{\rm new}-\chi\|_2\). The remaining test-trace difference is paired against the old load correction, bounded in \(L^2\) by \(K\|\chi\|_{H^1}\le K\tau^{1/2}\) using (G4), the fixed impedance and interpolation. Hence the true pair of Robin traces changes in \(L^2\) by at most
\[
           K_p\big(s^{3/2}|b|+\tau^{1/2}s^{-1}|b|\big)
                           \le K'_p s^{3/2}|b| .
\]
Since the actual objective norm is the norm of that pair with a fixed bounded positive metric, (EP10) gives
\[
     \left|\sqrt{\Phi_{\rm new}}-\sqrt{\widehat\Phi}\right|
                    \le K_p s^{\mu+1/2}|a(0)| .                       \tag{EP11}
\]
All area and pressure data used here remain those of the one exposed envelope. The estimates are for a fully solved new pressure problem, not a frozen linear value.

Under the cluster hypotheses we also have
\[
           \sqrt{\widehat\Psi}\le K_\delta\tau^{1-\delta},
        \qquad
           \sqrt{\Psi_{\rm new}}\le
                  \sqrt{\widehat\Psi}+K_p s^{\mu-1/2}|a(0)| .           \tag{EP12}
\]
For the first bound use the current physical \(U_A\) restricted to the room, with trace \(\chi\) and zero buried trace. It has a room lift of these values of \(H^2\) norm bounded by \(K_\delta\tau^{1-\delta}\), by the coordinate extension used for (EP6) and the small \(C^2\) norm of \(\chi\). The difference between \(U_A\) and the lift has zero boundary value and \(L^2\) equation defect of this size. Projecting it onto the complete exact eigenspace leaves a remainder bounded by the same order in energy by the uniform outside gap, then in \(H^2\) by the right-angle estimate of G2. On \(\Sigma\) the actual physical derivative differs from \(g\) by the exterior derivative map applied to the zero extension of \(\chi\), also bounded by this order in \(L^2\) by (G4). Thus the two real projections supply a candidate in the minimization defining \(\widehat\Psi\), proving the first bound.

To transfer the optimal hatted modes to the new eigenspace, their volume coefficients in a real orthonormal basis are uniformly bounded. Indeed the normal trace frame on \(\Sigma\) has a uniform lower bound on the compact family by Cauchy uniqueness and continuity through the fixed spectral gap, and the fitted trace norm is bounded by comparison with the zero fit. Work with either such real mode \(e\) in the hatted chamber, and transport it by the actual chart \(T\) of the finite correction. Its residual in the weak energy-minus-mass equation pulled to the hatted chamber has dual norm \(O_p(s|b|)\) and \(L^2\) norm \(O_p(|b|)\). To see this, the part supported in the strip affects an ambient tube of volume \(O(s^2)\) where \(r\asymp s\). There the gradient and mass coefficients differ by \(O_p(|b|/s)\), their first derivatives by \(O_p(|b|/s^2)\). Use \(|e|\le K s^2,\ |\nabla e|\le K s,\ |\nabla^2 e|\le K\) there in the weak form for the dual bound and differentiate the flux once for the \(L^2\) bound. The remote correction costs \(O_p(|c|)\) in both norms by its fixed supports and uniform \(H^2\) estimates. This is absorbed by (EP9)–(EP10). The same bounds hold in the transported coordinates by bounded Jacobians.

Project the transported function onto the complete new eigenspace in the new room. The projection error satisfies the residual equation since both the projection and the targeted eigenspace are at one. Its energy norm is \(O_p(s|b|)\) by the uniform gap on the orthogonal complement, and its \(H^2\) norm is \(O_p(|b|)\) by G2. Thus its gradient trace on the loaded face has \(L^2\) norm at most \(K_p s^{1/2}|b|\) by the multiplicative trace inequality. For example apply the \(H^1\)-to-boundary inequality for the first derivatives, obtained by integrating the derivative of a cutoff times their squared modulus in Lipschitz boundary cylinders. The chart is identity near \(\Sigma\), so no transfer Jacobian or normal changes occur for these traces. Inserting the two projected candidates in the new minimization gives the upper estimate of (EP12). For the opposite inequality interchange the rooms. The new eigenspace enjoys the same uniform conormal frame bound for late members by convergence in the compact smooth charts. Its quadratic corner bounds hold uniformly under the stated hypotheses, or by the same J2 estimates on the precompact corrected family. The inverse map has the same scale-dependent bounds by inverse differentiation, with support in comparable tubes and the same remote estimate. The identical projection argument therefore gives
\[
       \left|\sqrt{\Psi_{\rm new}}-\sqrt{\widehat\Psi}\right|
                   \le K_p s^{\mu-1/2}|a(0)| .                         \tag{EP13}
\]
Alternatively the reverse bound on the distance follows directly from the one-sided estimate on every unit original mode. The map to the new modes is injective by its \(O_p(s|b|)\) volume error and bounded chart weights, hence onto by equal dimensions and boundedly invertible between these finite-dimensional frames. Every unit new trace combination is then close to an old one at the same rate. This argument needs only the original quadratic corner bounds.

## EP5. Scale choice, increasing lists and the unresolved budget

For the fixed list choose
\[
 B=1+|\log\tau|+\tau^2/\Delta+
                       |a(0)|/\tau+\sqrt{\widehat\Psi}/\tau,\qquad
                    s=B^{-30},
\]
omitting the last term when the spectral condition is not imposed. Then \(B\to\infty,\ B=\tau^{-o(1)}\) by (EP1), (EP5) and (EP12). Hence \(s\) has the prescribed scale. The weaker of the two exponents in (EP11), (EP13) is \(\mu-1/2=1/6>0\). The corresponding change of each norm is therefore at most \(K_p B^{-5}|a(0)|\le K_p B^{-4}\tau\). The old norms are at most \(B\tau\) and \(\Delta\ge\tau^2/B\). Squaring proves that each loss changes by at most \(K'_p B^{-2}\Delta\) on a sufficiently late tail. The total norms of the graph increments at each fixed order are bounded by \(K_{p,m}s^{-m-1+\mu}|a(0)|\), hence by \(\tau^{1-o(1)}\). Conversion to a common safe reference chart has uniform fixed-order bounds by compactness and the smooth inverse chart changes, as in the original pressure-step estimates.

Now choose increasingly late thresholds for list length \(p=1,2,\ldots\), applying the preceding argument for that finite list and all derivative orders \(0\le m\le p\). Take thresholds so that the relative change of each indicated loss is at most \(1/p\), the cost through these orders at most \(\tau^{1-1/p}\), and every required chart, inverse and strip condition holds. This is possible for any sequence in the statement and can be arranged uniformly when the estimates in (EP1) and family bounds have uniform moduli, by the same subsequence proofs. Use the increasing list lengths between thresholds, proving (EP2)–(EP3). The dense test list uses only the fixed pressure coefficient \(G\) and can be the same across all levels. The diagonal assertion gives no specified growth rate for its length.

If the preceding near-optimal steps remain available on a controlled trajectory after these corrections, the corrected gains retain (EP1). In a dyadic level the number of steps is then at most \(\tau^{-o(1)}\) in the level scale, and the corrections cost at most \(\tau^{1-o(1)}\) in each fixed norm over the whole level. Summation over small levels converges. This is a payment for the new edge conditions along such updates. The starting and corrected states have to remain in the regime furnishing the original quantitative gains and geometric bounds. No proof of that persistence, sufficiency of the reentrant conditions, or full matching example is given.
