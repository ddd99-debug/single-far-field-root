# NQR49-5. Full mixed countertest and the term that distinguishes the plane on real deformations

A single prescribed wave has no free scalar coefficient in the original problem. To test the scope of NQR49-1 to NQR49-4, consider an auxiliary matched axial input $\mu=\delta+h_s$ with $h_s$ smooth, as in the genuine mixed construction R998. Write $P_0=H\mu$, $a_D=F_D\mu$ and $h_D=-\langle\mu,F_D\mu\rangle$. Assume $a_D\ne0$, as in R998. Then $\Im h_D=-c\|a_D\|^2/2<0$. Now the scalar flux of the free incident wave is
\[
 \Xi_D=\int_{\partial D}\overline{P_0}\,\partial_\nu P_0\,dS
      =\int_D e(P_0)\,dx,\qquad
 e(P_0)=|\nabla P_0|^2-k^2|P_0|^2=\tfrac12\Delta|P_0|^2.                \tag{1}
\]
It is real, and is identically zero for every wall when $P_0=p$.

## With the coefficient adjusted, the index loss and the rate persist

If the scalar wall conditions are taken as
\[
 U|_{\partial D}=\alpha P_0,\quad
 \int_{\partial D}\bar P_0\,\partial_\nu U=(\Xi_D+\tau)\alpha ,
\]
then (1) and (2) of NQR49-1 hold with $\mu$ in place of $\delta$. Indeed the extra flux $\alpha\Xi_D$ cancels. Every real comparison in NQR49-3 in the unweighted angular space still applies with this replacement. Specifically the angular functional $\delta^*F_D$ is replaced by $\mu^*F_D$, bounded in the same shell norm. For a shell eigenfunction use $\ell(u)=\int_{\partial B}\bar P_0\partial_{\nu_B}u$ with identical value on the inner wall. On the exact matching input $u_*$ it has value $h$. The transformations $M_D$ and the scaled form have the same algebra. Thus the index is $m$ at nonzero small real $\tau$, and $m-1$ at zero. The approximation bound (2) in NQR49-4 is unchanged to leading order. In the lower bound subtract the bounded $L^2$ norm of the modulation of $h_s$ from the projected norm of the point mass. In the upper construction simply add $h_s$ itself. Hence the $4\pi\,d(t,0)\tau^2/n_\tau^2$ asymptotic also persists with the corresponding physical $d(t,0)$.

This does not give a pole quotient in the original coordinates. At zero parameter the modified operators now fix $\mu$, not necessarily $\delta$. In the actual R998 pair the original Dirichlet matching correction at the atom is unique in the axial smooth class and nonzero. Thus the original matching hypothesis with $\delta$ cannot be used for that pair.

## With a frozen coefficient, some actual axial deformation detects every smooth admixture

Freeze the conormal coefficient at $\Xi_D$ for a given body and impose **the same number** on deformations $D_t$. At the undeformed body the input $\mu$ is transparent for this test. At the deformed one its exact modified response is
\[
  (\widehat S_{D_t}-I)\mu
   = ic\,a_{D_t}\frac{-\Delta_t}{h_{D_t}-\Delta_t},
                    \qquad \Delta_t=\Xi_{D_t}-\Xi_D.                  \tag{2}
\]
This follows by substituting $\tau=-\Delta_t$ in the adjusted expression. The denominator is nonzero for small displacements by the strict optical identity. In particular an arbitrary smooth admixture which is not zero cannot keep this response zero under all small outward axial deformations.

Here is a proof with a finite first nonzero order for a suitable deformation. If $e(P_0)$ vanished identically, $|P_0|^2$ would be nonnegative harmonic on all of $\mathbb R^3$ and constant. The constant is positive by Fourier injectivity of the nonzero incident distribution. A global smooth real phase $\varphi$ exists then by simple connectivity of space. Helmholtz gives $\Delta\varphi=0$, $|\nabla\varphi|^2=k^2$. Taking a Laplacian shows $|\nabla^2\varphi|^2=0$, so $P_0$ is a constant times a single plane. The fixed unit atom and Fourier injectivity force $P_0=p$, $h_s=0$.

Otherwise $e(P_0)$ is real analytic and nonzero somewhere. On a complete smooth axial wall there is a least $j\ge0$ such that its $j$th normal derivative along the straight material normals is nonzero somewhere. If all those derivatives vanished on the full wall, analytic continuation on every normal line would give zero throughout an open collar and then everywhere. By continuity and axial symmetry choose a smooth nonnegative axial velocity $v$, positive on a patch, supported where that derivative has one strict sign. A normal displacement by $t v$ gives
\[
 \Delta_t=
    \frac{t^{j+1}}{(j+1)!}\int_{\partial D}
           v^{j+1}\partial_\nu^{\,j}e(P_0)\,dS + O(t^{j+2}).          \tag{3}
\]
Use the ordinary tubular Jacobian $1+O(t)$ and the vanishing of all lower derivatives. The nonzero coefficient is independent of any strict convexity or wall analyticity. A sufficiently small deformation retains the topology and the strict gap. Thus (2) detects the change exactly for all sufficiently small positive $t$ on this actual path.

For the pure plane $\Xi_D=0$ remains fixed for **every** deformed body, so both modified operators keep the two pole zeros under arbitrary such variations. This genuine distinction alone does not force incompatibility. Its proof uses (1) in the material of each body individually and does not require a second wall. In particular at a hypothetical pure match the index loss of NQR49-3 is exactly what the persistent pole predicts, with no contradiction from the other shell modes. A step still missing is to combine that persistent zero with a restriction on the actual inter-wall comparison that fails for every such pair. One cannot infer this step from positivity or by discarding the scalar flux of the mixed tests.
