# NPJ57-7. Which actual shell modes can carry a nonpositive cost difference?

Use the whole space $E$ and the physical maps of NPJ57-1. Define
\[
 E_{\rm r}=\{u\in E:q_A^u\in{\rm ran}\, K_A\}.
\]
The range here is the actual operator range on $L^2$, not its closure. The following gives a finite-dimensional sign constraint independent of any assumed angular representation of the other shell modes.

* Each $u\in E_{\rm r}$ is obtained from boundary data $h$ on $A$ for which the outgoing and incoming transfers to $B$ are identical. In particular $(T-\overline T)h=0$, where $\overline T h=\overline{T\bar h}$. One has $q_A^u=K_A h$, $q_B^u=K_B T h$, with $h$ unique.
* On $E_{\rm r}$ one has
\[
       \frac{G_B^\lambda(u)-G_A^\lambda(u)}{\lambda}
                  \longrightarrow \|h\|^2-\|Th\|^2
\]
as forms. On its orthogonal complement in $E$ this quotient tends uniformly to $+\infty$ on the unit sphere.
* More strongly, for any sequence of unit shell modes $u_j$ and $\lambda_j\downarrow0$ for which that quotient stays bounded above, each limit point $u$ belongs to $E_{\rm r}$, and the limit inferior along a subsequence converging to $u$ is at least $\|h\|^2-\|Th\|^2$. Thus for small parameters the dimension of a nonpositive subspace of the difference on $E$ cannot exceed the nonpositive index of the displayed limiting form on $E_{\rm r}$. A mode with merely bounded angular cost need not be in $E_{\rm r}$.
* For a physical match, $\operatorname{span}_{\mathbb C}\{u_*,\bar u_*\}$ has zero intersection with $E_{\rm r}$, by NPJ57-3, and the gap on that span has the larger quantitative scale of NPJ57-4.

## Proof

The positive operator $K_D$ is injective by Rellich uniqueness. It commutes with conjugation because $kK_D$ is the imaginary part $(\Lambda_D^+-\Lambda_D^-)/(2i)$ of the physical Dirichlet-to-Neumann operator. The equality follows from the outgoing flux with the amplitude convention of NPJ57-1, polarized, and bilinear reciprocity gives $\Lambda_D^-=(\Lambda_D^+)^*$ and $\Lambda_D^- h=\overline{\Lambda_D^+\bar h}$. The identities extend from smooth traces by continuity of the far form.

The trace transfer $T$ has dense range. Indeed if a density on $B$ annihilates the range then the corresponding outgoing single layer on $B$ vanishes at all points of $A$, by testing the traces of interior point sources. It therefore vanishes inside $B$ by interior continuation, and by continuity of the trace and exterior uniqueness vanishes outside as well. Its normal derivative jump gives the zero density. Consequently $T^*$ is injective. If $q_A^u=K_A h$, then
\[
     T^*q_B^u=q_A^u=T^* K_B T h
\]
implies $q_B^u=K_B T h$. Applying this to $\bar u$ and using reality gives $T\bar h=\overline{Th}$. Conversely if $T h=\overline T h$, the two solutions with trace $h$ and opposite radiation conditions give
\[
                  u=(V^+[h]-V^-[h])/(2ik)
\]
on the shell, with both boundary values zero and pressure $K_Ah$ at $A$. For $L^2$ data the difference is smooth to the inner wall since it has zero trace and is smooth on an interior parallel; one can also approximate by smooth data and use the smoothing radiation difference. At $B$ the common trace gives pressure $K_B T h$. This proves the first assertion.

For the quotient on that finite-dimensional space, spectral calculus gives $H_A^\lambda\to h$, $H_B^\lambda\to T h$. Moreover $Z_A^\lambda=P_A h+o(\sqrt\lambda)$, since the multiplier for
$\lambda^{-1/2} P_A\,\lambda(K_A+\lambda)^{-1}$ in the singular basis is $\sqrt{\lambda t}/(t+\lambda)$ on spectral value $t>0$, bounded and tending to zero. The same estimate holds on $B$ and $P_A h=P_B T h$. Apply (1) of NPJ57-1.

For the stronger statement let
$N_j^2=\|H_A^{\lambda_j}(u_j)\|^2+\|H_B^{\lambda_j}(u_j)\|^2$.
If $N_j$ is unbounded along a subsequence tending to infinity, divide both normal equations by $N_j$. Since the shell pressures are bounded and both $K_D$ injective, both normalized vectors converge weakly to zero. Compactness of $T$ makes the mixed term divided by $N_j^2$ vanish. Formula (1) of NPJ57-1 then makes the quotient at least $(1-o(1))N_j^2$, impossible. Thus $N_j$ stays bounded. Passing to weak limits gives $q_A^u=K_A h$ and the other limit is $Th$ by the first part. Weak lower semicontinuity and compactness of the transfer in the mixed term prove the stronger assertion. The index statement follows by taking limits of orthonormal frames in the fixed finite space $E$, applying the assertion to every fixed vector of coefficients. No sign on the finite limiting form has been assumed.