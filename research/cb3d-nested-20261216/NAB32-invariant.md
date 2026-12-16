# NAB32-4. All positive metric additions preserving the actual translation commutators

Keep N227 and the original volume space $X$ of outgoing restrictions, including all angular orders. Put $F r=a_r$ with $r=e^{ik|x|}a_r(\hat x)/|x|+O(|x|^{-2})$. In this note a commutator form means the difference
$\langle T_j f,g\rangle-\langle f,T_jg\rangle$ on the common smooth domain, not the formal commutator of two unbounded operators. NAB32-2 shows that changing this form by a smooth finite-rank perturbation can imitate all the coupled equations on a nonmatching pair. Here we locate the exact restriction that prevents such imitation.

## Positive invariant additions

Let $L$ be a bounded positive semidefinite sesquilinear form on $X$. Then
\[
              L(T_j f,g)=L(f,T_j g),\quad j=1,2,3                    \tag{1}
\]
on the original smooth domain if and only if there is a finite positive measure $\mu$ on the **real** unit sphere such that
\[
                       L(f,g)=\int_{S^2}\bar a_f a_g\,d\mu .          \tag{2}
\]
The measure is unique and no inverse of the compact far-field Gram is used. In particular there are no extra toroidal periods in this statement about all three generators, even though the one-generator quotient has a second defect in NJR31-2.

To prove this, quotient the smooth domain by the null space of $L$ and complete, denoting the map into the completion by $j_L$. By (1) and $\sum T_i^2=k^2$,
\[
            \sum_i L(T_i r,T_i r)=k^2 L(r,r).
\]
The three descendants $S_i$ of $T_i$ are well defined, bounded, selfadjoint and commuting on the completion. Their joint spectral measure is supported on $|\xi|=k$. For $y\in A$ let
\[
                 r_y(x)=\frac{e^{ik|x-y|}}{4\pi|x-y|}.
\]
They are genuine smooth outgoing fields on the full inner exterior, smooth in the pole locally in $X$, with $\partial_{y_i} r_y=-i T_i r_y$. Since $A$ is connected,
\[
         j_L r_y=\exp[-i(y-y_0)\cdot S]j_L r_{y_0}
\]
for any fixed $y_0\in A$, by differentiating the product with the inverse exponential along interior paths. The spectral theorem gives (2) on all these vectors with $\mu$ equal to $(4\pi)^2$ times the scalar spectral measure at $j_L r_{y_0}$ transported by $\xi\mapsto\xi/k$, since $a_{r_y}=e^{-ik\theta\cdot y}/(4\pi)$.

The monopoles with centers in $A$ span densely in $X$. Indeed if $h\in X$ annihilates them, its incoming free volume potential with load $1_\Omega h$ is zero in $A$ by conjugating those pairings. The potential is locally $H^2$ and has both traces zero on $\Gamma_A$. Green's formula on the exterior against any smooth outgoing field gives $\langle h,r\rangle=0$, with the remote Wronskian zero. This proves density. The amplitude is bounded from $X$ to $C(S^2)$ by the strictly interior parallel and outgoing representation of N227. Thus (2) extends to all of $X$. Uniqueness follows by equality of the Fourier transforms of compact measures on the open set $k(A-A)$ and real analyticity. The converse follows immediately from the real angular multiplier law.

The positivity requirement on the addition itself matters. For a nonreal point $\zeta$ on the complex direction quadric, $a_f(\zeta)$ is continuous on the outgoing space by the compact-surface representation. The bounded Hermitian form
\[
       \overline{a_f(\zeta)}a_g(\bar\zeta)
              +\overline{a_f(\bar\zeta)}a_g(\zeta)
\]
satisfies (1) but is indefinite. The two evaluations are independent already on monopoles by the distinct exponentials on $A$. Adding a sufficiently small multiple to the volume norm keeps the total norm equivalent. No positive-measure classification of signed additions is asserted.

## What is preserved for the coupled test

Let now $L$ be any bounded Hermitian form satisfying (1) for which the new inner product on $X$ given by the original one plus $L$ is equivalent. No sign of $L$ is needed here. The addition may be extended in any manner giving an equivalent total metric on $X+\mathbb Cp$. Use the actual $u=U_A$, $s=u-p$, $b_j=(T_j-kd_j)s$ with the **original prescribed** plane. Let $B_j=T_j-kd_j$.

Suppose the following null test holds in the new metric:
\[
 \sum_j\langle b_j,\psi_j\rangle_{\rm new}=0
 \qquad \text{whenever}\quad \psi_j\in X^\infty,\quad
                                   \sum_j B_j\psi_j=0 .              \tag{3}
\]
It follows, in particular, from $B_j^{*,{\rm new}} f=b_j$ with any common $f$. In (3) the added terms vanish identically by (1) and $b_j=B_j s$. In the unchanged volume pairing, integration by parts with $u|_{\Gamma_A}=0$ gives
\[
            \sum_j\langle b_j,\psi_j\rangle
                      =i\int_{\Gamma_B}\bar u\,\nu_B\cdot\psi\,dS
                      \quad\text{on that null space}.               \tag{4}
\]

In fact even the two families of tests in the first row of N227 (2) suffice to force the full outer zero trace. For any smooth outgoing vector $r$ use $\psi=(\nabla-ikd)\times r$. This is the antisymmetric family in that row and has zero modified divergence. Its normal component is $p\,\nu_B\cdot\operatorname{curl}(\bar p r)$. Integrate by parts on the closed smooth wall in (4) to obtain
\[
       \int_{\Gamma_B}
           [\nu_B\times\nabla_{\Gamma_B}(p\bar u)]\cdot\bar p r\,dS=0.
\]
The traces of outgoing fields from $A$ are dense in $L^2(\Gamma_B)$. If a charge annihilates all the monopoles, its incoming single layer on $B$ is zero in $A$, hence in the connected material $B$ by unique continuation, then in the exterior by zero trace and radiation, and the jump removes the charge. This also applies componentwise. Thus $p\bar u$ is constant on the connected entire wall, or $u=c p$ there. Next take $\psi=(\nabla+ikd)r$ for a scalar outgoing monopole $r=r_y$. Its modified divergence is zero by Helmholtz and it is precisely the summed family in that row. The remaining boundary integral, apart from the constant $\bar c$, is
\[
            \int_{\Gamma_B}(\bar p\partial_\nu r
                                  -r\partial_\nu\bar p)\,dS=-\bar p(y),
\]
nonzero. Therefore $c=0$. In the opposite direction an actual match gives both null families by (4), for every invariant metric addition.

The measurement content of these conditions is thus exactly protected by the three commutator forms, even for the signed examples above. A smooth correction to the incident plane makes the derivatives of $u$ after removal of $p$ nonoutgoing, so the use of $b_j=B_js$ in (3) with the outgoing $s$ is specific to the prescribed plane. The conclusion does not eliminate the physical case $c=0$. It identifies how the finite-rank imitation in NAB32-2 necessarily changes the genuine operators and why reweighting the real angular Gram alone cannot repair the missing separation.