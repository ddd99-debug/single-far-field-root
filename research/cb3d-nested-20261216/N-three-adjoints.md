# N227. The three spatial derivatives and the Hilbert adjoints on the outgoing space

In this note $X$ is the $L^2(\Omega)$ closure of the restrictions to the shell of **all** smooth outgoing Helmholtz solutions on $G_A$, without an angular restriction. Use the ordinary three-dimensional norm and scalar product conjugate-linear in the first entry. Take $P=P_X$, $Q=1-P$ and $D_j=-i\partial_{x_j}$, with the same differential expression $T_j$ on the dense invariant subspace of smooth outgoing restrictions in $X$. The latter is closable by distributional differentiation. Write $B_j=T_j-kd_j$ and use Hilbert adjoints on $X$. All identities below involving adjoints are proved by testing on this particular domain. Use in particular $T_j$ on the original domain when writing $T_i T_j$.

Let $u$ be the restriction of the actual matched unit-plane total, $s=u-p$, $M=\|u\|^2$, $f=Pu$, $e=Qu=Qp$. Write $b_j=(D_j-kd_j)u=B_js$, so $b_j$ is itself in the smooth outgoing domain. Then
\[
 B_j^* f=b_j,\qquad P D_j u=T_j^* f,\qquad Q D_j u=kd_j e.        \tag{1}
\]
Indeed, the Dirichlet traces give $\langle u,D_j r\rangle=\langle D_j u,r\rangle$ for every smooth outgoing $r$. The equation $D_j u-kd_j u=B_j s$ uses the exact free incidence in the actual exterior. Conversely, for an added smooth Herglotz density $h$, the nonoutgoing component of the $j$-th derivative difference is the corresponding entire Herglotz wave of density $k(\theta_j-d_j)h$. No nonzero such wave lies in $X$: on an interior parallel of $A$ take limits of both Cauchy data by interior estimates, then pass to the limit on an outer collar by the outgoing representation. This gives an outgoing continuation of the entire field, impossible by uniqueness in the whole space. This also proves $e\ne0$. Thus the mixed examples do not pass all three derivative membership tests.

Two systems follow, one for the outward derivatives of $s$, the other for the Hilbert adjoints on $f$:
\[
\begin{split}
 \langle b_i,B_j r\rangle-\langle b_j,B_i r\rangle&=0,\qquad
 \sum_j\langle b_j,(T_j+kd_j)r\rangle=0,\\
 B_i B_j^* f-B_j B_i^* f&=0,\qquad
 \sum_j(T_j+kd_j)B_j^* f=0.                                  \tag{2}
\end{split}
\]
The first row follows by moving (1) over and using commutation and $\sum T_j^2=k^2$. The second holds strongly by commutation on $s$. We do not assert $B_i^* b_j$ separately exists in the first row. The smoothness of $B_j^* f$ established in (1) suffices for the second row.

The ordinary shell commutator with $x_j$ gives $\langle u,D_j u\rangle=0$. Hence
\[
\begin{split}
 \langle f,T_j^*f\rangle&=-kd_j\|e\|^2,\qquad
 \sum_j\|T_j^* f\|^2=k^2\|f\|^2,\\
 \sum_j\|T_j s\|^2&=k^2\|s\|^2,\qquad
 \Im\langle d\cdot T s,s\rangle=0.
\end{split}                                                        \tag{3}
\]
For the first line subtract the complementary terms of (1) using the exact Dirichlet energy. In the first row of (2) set $r=s$ in the summed test and take real and imaginary parts for the second line.

For a further pointwise-in-direction constraint, let $K_\theta\in X$ represent the continuous linear far-amplitude evaluation $r\mapsto r_\infty(\theta)$ on the outgoing restrictions, where $r=e^{ik|x|}r_\infty(\hat x)/|x|+O(|x|^{-2})$. It exists by the same Cauchy data bound and is in every adjoint domain with $T_j^*K_\theta=k\theta_j K_\theta$ for real $\theta$. There is **no** need for $K_\theta$ to belong to the original unbounded domain. With the adjoint convention above, for $f$ in (1)
\[
          (B_j^* f)_\infty(\theta)=k(\theta_j-d_j)s_\infty(\theta).
\]
Thus all three amplitude functions have a common scalar factor, which is precisely the actual scattered pattern up to normalization. If $K_\theta$ is also in the graph closure of a real combination $T_n=n\cdot T$, then $(\theta-d)\cdot n=0$ implies
$\langle (T_n-k n\cdot d) K_\theta, f\rangle=0$. The graph condition need not be presumed to take the amplitude itself.

The last relation of (2) alone is an equation on adjoint derivatives. No positivity follows by formally commuting a $T_i$ past a $T_j^*$; boundary contributions would be lost. Nor can the inequalities in NJR31-3 be reversed, by N225. The displayed identities are necessary constraints for investigation, not a separation argument.
