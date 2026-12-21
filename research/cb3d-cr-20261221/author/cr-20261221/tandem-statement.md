## Descent while keeping the entire resonant eigenspace at one

Retain the physical hypotheses, coordinates, fixed $O$, fixed four-power operator and Robin loss $\Phi$ above. Suppose the **full** room Dirichlet eigenspace at one is nonempty, with orthonormal real basis $e_1,\ldots,e_m$. Put $p_i=\partial_{\nu_Q}e_i|_I$, $n_i=\partial_{\nu_Q}e_i|_\Sigma$, $N=\mathrm{span}_{\mathbb R}\{n_i\}$. Assume the full matrix map
$$
       h\longmapsto\left(\int_I h p_i p_l\right)_{i,l=1}^m           \tag{J1}
$$
on real compactly supported smooth speeds is onto the real symmetric matrices. This is automatic for $m=1,2$. Alternatively require symmetry under $J(x,y,z)=(x,-y,z)$ of the material and of all changes, with a parity basis. In this case require surjectivity just onto the two symmetric parity blocks on the invariant speeds, and a nonzero even eigenspace. This includes even multiplicity two plus odd multiplicity one whenever that four-entry map has full rank.

For every $0<\varepsilon<1$ there is a fixed real self-adjoint operator $D$ on $L^2(\Sigma;\mathbb R^2)$ with $\|D-\mathrm{Id}\|\le\varepsilon$ depending only on the fixed face and optional symmetry, such that for
$$
          \Psi=\min_{f\in N\times N}
                       \langle g-f,D(g-f)\rangle                    \tag{J2}
$$
the following hold. The operator $D$ is used only as a norm on the two residuals and is not part of either boundary condition. It remains fixed for all moves. We use $\varepsilon$ independently of the positive parameter of the Robin impedance.

* At every mismatch, a true smooth buried motion exists which strictly decreases **both** $\Phi$ and $\Psi$, with exact preservation of the entire eigenspace multiplicity at one, the parity dimensions if imposed, and all geometric conditions. If the optimal fit $f$ is nonzero, the two differentials on this constrained manifold are linearly independent. When $f=0$ the pressure improvement can be made strictly quadratic while the Robin improvement is linear.

* With nonzero fit there is an exact local motion $\Phi(t)=(1-t)\Phi(0)$ and $\Psi(t)=(1-t)\Psi(0)$ for small $t$, repeated at the updated point. There is a uniform small relative interval on compact smooth families on which the rank hypotheses persist, the full spectral gaps persist and the fit and the two losses stay away from zero. No uniform control near zero is assumed.
* If the ordinary unweighted pressure distance squared has nonzero constrained differential, the two independent differentials assertion also holds for this ordinary distance squared and $\Phi$. At other configurations the claimed general pressure assertion uses the fixed equivalent norm (J2).

In every case $\Psi$ is bounded above and below by $1\pm\varepsilon$ times the unweighted squared distance. Its zero would give an exact physical match. The theorem asserts no global path or terminal example.
