# NPJ57-1. The nonlocal radiation pairing on the whole shell space, with an exact difference of regularized costs

Use the physical shell $\Omega=B\setminus\bar A$ and its entire complex Dirichlet eigenspace $E$ at $k^2$ (or the complete axial subspace). Material normals are used at both walls. Put $q_D^u=\partial_{\nu_D}u$ for $u\in E$. All integrations on a complete wall are three-dimensional surface integrals, hence include $2\pi\rho$ on axial products. Inner products are conjugate linear in the first factor. Unless expressly restricted below, auxiliary outgoing tests need not be axial.

Let $P_D h$ be the far amplitude of the exterior outgoing Dirichlet solution $V$ with trace $h$ on $\partial D$, in the convention $V=e^{ikR}(P_D h)(\omega)/R+O(R^{-2})$. Let $T$ send inner Dirichlet data to the trace of the outgoing solution on $B$. These maps extend compactly from $L^2$ on the source wall to the respective target $L^2$, by the smooth Green or combined-potential kernels on separated sets. Define
\[
 K_D=P_D^*P_D,\quad
 H_D^\lambda(u)=(K_D+\lambda I)^{-1}q_D^u,\quad
 Z_D^\lambda(u)=P_D H_D^\lambda(u),\quad
 G_D^\lambda(u)=\langle q_D^u,H_D^\lambda(u)\rangle,\qquad\lambda>0 .
\]
Thus $G_D^\lambda$ is the squared dual norm of the full pressure on the outgoing trace space with squared norm $\|P_Dh\|^2+\lambda\|h\|^2$. This is a positive definite finite form on $E$ because a Dirichlet eigenfunction with zero full pressure vanishes. No mode is removed by assuming prior angular representability. The maximizing test is $H_D^\lambda$ up to scalar, and $G_D^\lambda=\|Z_D^\lambda\|^2+\lambda\|H_D^\lambda\|^2$. Those traces are smooth by the equation for $H_D^\lambda$.

By both zero traces of each $u$,
\[
      T^*q_B^u=q_A^u,\qquad P_A=P_B T .
\]
The first is the second Green identity for $\bar u$ against each outgoing test, with opposite shell orientations. In particular
\[
\begin{split}
 G_B^\lambda(u)-G_A^\lambda(u)
   &=\|Z_B^\lambda(u)-Z_A^\lambda(u)\|^2\\
   &\quad+\lambda\left(\|H_B^\lambda(u)\|^2+\|H_A^\lambda(u)\|^2
              -2\Re\langle H_B^\lambda(u),T H_A^\lambda(u)\rangle\right).
                                                               \tag{1}
\end{split}
\]
Indeed the mixed scalar product of the two optimal responses with the inner one transported to $B$ equals $\langle q_B^u,TH_A^\lambda(u)\rangle=G_A^\lambda(u)$. A negative contribution from the transfer cannot simply be discarded. The compactness of the transfer alone gives no uniform operator-norm contraction when the $L^2$ norms have their physical weights.

If a true pure match exists, let $U$ denote the actual common field, $u_*=U|_\Omega$, and $f$ the outgoing amplitude of $U-p$. For every outgoing $V$ on $G_D$, with amplitude $z=P_Dh$, one has the two exact functionals
\[
 \langle q_D^{\bar u_*},h\rangle=4\pi z(-d),\qquad
 \langle q_D^{u_*},h\rangle=4\pi z(d)-2ik\int_{\mathbb S^2}\bar f z\,d\omega .
                                                               \tag{2}
\]
For the first use the bilinear Green form of $U,V$. The outgoing-outgoing term cancels. The plane contribution is
$\lim_R\int_{S_R}(V\partial_Rp-p\partial_RV)=4\pi z(-d)$
by integration in the polar cosine, averaging over the latitude circles for nonaxial $V$. In the second apply the same argument to $\bar U$ and $V$, retaining the incoming-outgoing Wronskian $-2ik\int\bar f z$. In particular $u_*,\bar u_*$ are independent, since the two opposite evaluation functionals cannot cancel by a smooth density. One can test the putative equality on all outgoing multipoles centered at any fixed point inside $A$. Their far amplitudes are the finite spherical harmonic sums times a common plane phase, which detect these distributions.

More generally a smooth extra illumination changes (2) by smooth angular functionals representing its incoming branch. The two evaluation terms alone are therefore insufficient to reject mixed incident constructions. Formula (1) holds without any assumption of a measured coincidence, for all genuine shell modes. In (2) the same functional for each wall uses the actual coincidence. Each separate wall by itself would give (2) with its own $f$.