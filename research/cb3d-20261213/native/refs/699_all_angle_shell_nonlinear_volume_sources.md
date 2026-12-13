# A nonlinear shell source giving the complete measured angular column and the calibrated point-source correction

## Statement

Fix the original unit plane at any \(k>0,d\in S^2\) and suppose two physical CB bodies with \(\bar A\Subset B\) have identical full complex FF4. Write \(W=B\setminus\bar A,\ U=U_A|_{\bar W}\). Let \(V\) be any complex Helmholtz reference smooth and nowhere zero on \(\bar W\), smoothly extendible as a homogeneous Helmholtz field to a neighborhood of \(\bar B\). Define \(Z=U/V\), choose \(\lambda\notin Z(\bar W)\), and let \(m\) be the winding about \(\lambda\) of \(Z\) on any path from the inner to the outer wall. This integer is independent of the chosen path.

The compact volume density
\[
   f_{V,\lambda}(x)={\bf1}_{W}(x)\,V(x)
               \frac{\nabla Z(x)\cdot\nabla Z(x)}{Z(x)-\lambda}
\]
has the following exact entire-angle transform for every complex \(\zeta\in\mathbb C^3,\ \zeta\cdot\zeta=k^2\):
\[
       \int_W e^{-i\zeta\cdot x} f_{V,\lambda}(x)\,dx
                     =-2\pi i\,m\,F(\zeta/k).                             \tag{1}
\]
Here \(F\) on the complex quadric is the continuation by the original compact boundary representation. In particular the density is nonradiating at the physical wavenumber if \(m=0\), and gives the complete measured column on scaling by \(-1/(2\pi i m)\) otherwise. Both assertions concern all observation angles for the original fixed incidence, independently of the chosen test \(V\). For every \(j\ge0\), the compact density \({\bf1}_W V Z^j(\nabla Z\cdot\nabla Z)\) is nonradiating in every direction.

One may instead take \(V=\Phi_k(x-y)\) for any point \(y\in A\), where \(\Phi_k=e^{ik|x|}/(4\pi|x|)\) has no real zeros. In that case the right side of (1) is \(-2\pi i m [F(\zeta/k)-\lambda e^{-i\zeta\cdot y}]\). The auxiliary point is a test of the original plane-wave eigenfunction, and no point-source experiment is required.

For any shell eigenfunction \(U\) with Dirichlet zero on **both** walls the identities continue to hold with \(F\) defined by the outer conormal transform. There is a converse density test in the measured problem. Fix any strict pair of original solids and compute the actual \(U_A\) at the prescribed plane, requiring its trace on \(\partial B\) to be zero. This trace condition alone suffices for a full original match by uniqueness in the exterior of \(B\). Formulas (1) do not by themselves impose that trace for a trial eigenfunction.

## Proof

The field \(U\) vanishes on both boundary components by trace from the common exterior. Its conormal on the outer wall is the physical conormal of \(B\), so that \(F(\zeta/k)=-\int_{\partial B}e^{-i\zeta\cdot x}\partial_\nu U\,dS\). For real observation directions this is the far-field formula for the zero-extended sound-soft total with the outgoing fundamental solution for \(-\Delta-k^2\); the same compact integral defines its holomorphic continuation. The connected shell admits paths joining the two walls because the exterior of \(A\) and an inner collar of \(\partial B\) are connected. Explicitly a path from any shell point in the exterior of \(A\) to infinity meets this collar before its first exit from \(B\).

As \(Z=0\) on the whole boundary, extend \(Z\) continuously as zero both inside \(A\) and outside \(B\). The map \((Z-\lambda)/(-\lambda)\) to \(\mathbb C^*\) on \(\mathbb R^3\) admits a continuous logarithm \(L\), chosen zero inside \(A\). It is smooth on the shell up to its walls and equals \(2\pi i m\) outside \(B\); these constants use connectedness of the own material and the outer fluid. This proves the stated path independence. The same argument works for the monopole reference, since only the ratio on the closed shell is extended by zero, not the reference across its pole.

On \(W\), \(U=VZ\) implies
\[
        V\Delta Z+2\nabla V\cdot\nabla Z=0.
\]
Use the single-valued function on this shell
\[
             T=V[(Z-\lambda)L-Z].
\]
Locally the bracket is a holomorphic function of \(Z\), with derivatives \(L\) and \(1/(Z-\lambda)\) on its chosen branch. Thus the product rule gives \((\Delta+k^2)T=f_{V,\lambda}\) in \(W\). On the inner wall both its value and its outward derivative vanish. On the outer wall, with normal outward from \(B\), the data are
\[
      T=-2\pi i m\lambda V,\qquad
      \partial_\nu T=2\pi i m(\partial_\nu U-\lambda\partial_\nu V).
\]
The equality in the normal derivative uses \(Z=0\) on that wall. For any Helmholtz test \(v\) smooth through \(\bar B\), bilinear Green in \(W\) gives
\[
   \int_W v f_{V,\lambda}
    =2\pi i m\left(\int_{\partial B} v\partial_\nu U\,dS
     -\lambda\int_{\partial B}(v\partial_\nu V-V\partial_\nu v)\,dS\right).
\]
The second integral is zero when \(V\) is regular throughout \(B\) by Green there; for \(V=\Phi_k(\cdot-y)\) it equals \(-v(y)\) by its point-source equation or small-sphere excision. Taking \(v=e^{-i\zeta\cdot x}\) yields exactly (1) and its corrected version. For large \(|\lambda|\) the image winding vanishes. Expanding the bounded Cauchy kernel in \(1/\lambda\) proves the full angular moment assertions, also in the monopole case. Equivalently they follow from the compactly zero-extended \(V Z^{j+2}\), whose value and first derivatives vanish on the two walls. Vanishing of the real spherical transform is exactly nonradiation for any of these compact integrable sources. The final converse uses that \(\bar A\Subset B\) and that the restriction of the actual outgoing solution outside \(B\), with the zero Dirichlet trace stipulated there, is the unique scattering solution of \(B\).
