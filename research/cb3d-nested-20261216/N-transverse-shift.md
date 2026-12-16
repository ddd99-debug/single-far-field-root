# N103. A transverse dilation separates the shifted volume source, including a toroidal residue

Let $\Omega=B\setminus\bar A$ be a true smooth shell and let $\phi$ be any scalar Dirichlet eigenfunction at $k^2$, allowing a complex eigenfunction in the entire space. Normalize $d=e_z$. Write $D=-i\nabla$, $L=\sigma\cdot D$ with the usual Hermitian Pauli matrices, $e_1=(1,0)^T$, $e_2=(0,1)^T$. This calculation uses the clamped dilation idea in 58-PV1, with a different load and a possible nonzero field in A.

**Scalar separation.** For any $\alpha\ge k>0$, no nonzero $\phi$ has
\[
      e^{-2i\alpha z}\phi\ \perp\
       \{\text{all smooth scalar Helmholtz solutions on }\bar\Omega\}
                             \quad\text{in }L^2(\Omega).                 \tag{1}
\]
**One spin component at tangency.** In the coaxial geometry suppose $\phi$ has order $-1$, that is $\phi=e^{-i\varphi}b(\rho,z)$ in cylindrical coordinates, with actual smooth three-dimensional regularity. Then at $\alpha=k$ even
\[
       e^{-2ikz}\phi e_1\ \perp\
                 \{h\text{ smooth on }\bar\Omega:Lh=k h\}              \tag{2}
\]
forces $\phi=0$. The test set in (2) can be taken in the sector with first component of order $-1$ and second of order zero. The argument includes an off-axis A, where an interior residue may survive the elementary spinor test.

## Proof

Use $H=-\Delta-k^2$ and set
\[
   f=e^{-2i\alpha z}{\bf1}_\Omega\phi,\qquad
   \psi=\Phi_k^+* f,\qquad G=e^{i\alpha z}\psi,\qquad
   c=k^2-\alpha^2,\qquad
   P=(\Delta+c)^2+4\alpha^2\partial_z^2 .
\]
The zero extension of $\phi$ is in $H^1$, so $G\in H^3_{\rm loc}$. Conjugating the two Helmholtz operators in succession gives in distributions
\[
     (-\Delta-c+2i\alpha\partial_z)G=e^{-i\alpha z}{\bf1}_\Omega\phi,
       \qquad PG=e^{-i\alpha z}H({\bf1}_\Omega\phi).
\]
The latter is a measure with the full smooth conormal on both banks, with the outward signs of the shell.

Under (1), tests by incoming fundamental solutions with poles in A and outside $\bar B$ give $\psi=0$ on both open sets. Under (2), the corresponding tests by incoming Dirac kernels $(L+k)\Phi_k^-$ give
\[
                       (L+k)\psi e_1=0
                     \quad\text{in A and outside }\bar B .
\]
Indeed the kernel adjoint is the outgoing one with variables interchanged, and away from its pole $(L-k)(L+k)\Phi_k^-=0$. Taking the angular sector projection of the test does not change the pairing by ordinary angular orthogonality, and it commutes with the Dirac system. In this case $\alpha=k$, so in both open sets
\[
                     G_z=0,\qquad (\partial_x+i\partial_y)G=0 .
\]
The second equation at order $-1$ gives $(\partial_\rho+1/\rho)b_G=0$ after the factor $e^{-i\varphi}$ is removed. Hence $G=C/(x+iy)$ locally off the axis. The exterior constant is zero by regularity on the free axis and unique continuation. The inner constant vanishes if A meets the axis, and need not be assumed zero otherwise.

In both problems $G$ has compact support and belongs to $H^3(\mathbb R^3)$. The transverse dilation
\[
                        X=x\partial_x+y\partial_y+1
\]
has $XG=0$ throughout A and the exterior of B, even with the allowed toroidal residue. It has zero trace on both walls. Consequently
\[
 0=\Re\langle XG,PG\rangle
     =2\int_{\mathbb R^3} |\xi_\perp|^2 (|\xi|^2-c)
              |\widehat G(\xi)|^2\,\frac{d\xi}{(2\pi)^3}.
\]
For clarity $X$ is skew symmetric in dimension three with these two differentiated directions. In the quadratic form the derivative of $4\alpha^2\partial_z^2$ contributes zero since it commutes with $X$, and the remaining commutator is $[\Delta,X]=2\Delta_\perp$. Compact smooth approximation in $H^3$ with bounded support justifies moving derivatives; the pairing on the left uses $XG\in H^2$ and $PG\in H^{-1}$. As $c\le0$, $G=0$ by Plancherel, hence $\phi=0$.

This gives a genuine shifted-source obstruction even though (2) did not make the intermediate scalar potential zero inside a torus. A test solely by entire scalar plane waves in (1) would ensure vanishing outside B but would not directly give the stated information in A. The two sets of poles were both used.
