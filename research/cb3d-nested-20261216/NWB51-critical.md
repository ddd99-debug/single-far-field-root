# NWB51-1. What can really be imposed at the negative critical conductivity

Use the exact fixed-plane gauge and full space $V$ of NSF50-1. Thus $p=e^{ikz}$, $\Lambda$ is the exterior, outgoing, $p$-gauged conormal on $\Gamma=\partial B$, $\gamma$ the shell outer trace, and $Dg$ the far coefficient of outgoing data $pg$ there. Write
\[
 R_z=(zI+K)^{-1},\quad C=D\gamma,\quad c_0=k/(16\pi^2).
\]
In this note the resolvent variable $z$ is independent of the physical height in formulae for $p$. Use the full three-dimensional gradient inner product in $V$ or its invariant axial sector. For real $t$ use $R_t$ away from $0,-1$. No inverse at $-1$ is assumed.

The map
\[
        {\cal U}w(t)=\sqrt{c_0/\pi}\, C R_t w                        \tag{1}
\]
is isometric from $V$ into $L^2(\mathbb R_t;L^2(S^2))$. For any real $s$ including $-1$,
\[
 \int_{\mathbb R}\frac{\|{\cal U}w(t)\|^2}{|t-s|^2}\,dt<\infty
   \quad\Longleftrightarrow\quad
       w=(sI+K)v,\qquad \gamma v=0\quad(v\in V).                      \tag{2}
\]
When finite the integral is $\|v\|_V^2$. To prove these assertions apply the argument of NSF50-1 to any $w\in V$. For $m_w(z)=\langle w,R_z w\rangle_V$,
\[
     \Im m_w(z)=|\Im z|\|R_z w\|^2+c_0\|C R_z w\|^2
                   \quad(\Im z<0).
\]
The only candidate exceptional real masses are at $0,-1$. The projection-plus-compact calculation and injectivity there in NSF50-1 do not depend on the source. At either $s$ the vectors $yR_{s-iy}w$ converge weakly to zero by that injectivity and their uniform norm bound. Hence the scalar Cauchy representation has no point masses. Its measure is $\|{\cal U}w(t)\|^2dt$, of mass $\|w\|_V^2$ by infinity. This proves (1).

If the integral of (2) is finite, dividing $\Im m_w(s-iy)$ by $y$ shows that $R_{s-iy}w$ stays bounded and $C R_{s-iy}w\to0$. Any weak limit $v$ then has $(sI+K)v=w$ and $\gamma v=0$ by the strict exterior flux or Rellich. Conversely, if this equation holds then $C R_t w=(s-t)C R_t v$ and (1) gives (2). In this case
\[
 R_{s-iy}w\to v\ \text{in }V,\quad
 C R_{s-iy}w=o(\sqrt y),\qquad
 m_w(s-iy)=\langle w,v\rangle+iy\|v\|^2+o(y).                        \tag{3}
\]
Indeed the norm identity divided by $y$ tends by (2) to $\|v\|^2$, forcing strong convergence and the stated flux bound. Since $(K-K^*)v=0$, $w=(sI+K^*)v$, giving the last expansion by pairing. The same argument works for non-tangential approach by domination of the Cauchy integrand after division by $|\Im z|$.

## Actual full pressure subspaces

Let $E$ be the full shell Dirichlet eigenspace at $k^2$, and put $q_\phi=\partial_{\nu_B}\phi$ with the material normal. For $w=\gamma^*h$, $h\in H^{-1/2}(\Gamma)$, the finite-slope alternatives in (2) at $s=\pm1$ are precisely
\[
 \begin{array}{c|c|c}
  s & h & v\\ \hline
    1 & \bar p q_\phi & \bar p\phi\\
   -1 & -p q_\phi & p\phi
 \end{array}
 \qquad(\phi\in E).                                                   \tag{4}
\]
This follows by conjugating the volume equations in the Dirichlet subspace and integrating by parts for the remaining conormal. In particular $\langle w,v\rangle=0$ and $\|v\|_V^2=2k^2\|\phi\|^2$ using the Dirichlet commutator with height. The finite-slope subspaces are conjugate. For the actual match $h=ik\nu_z-\Lambda1$ lies in the first row and $-\bar h$ in the second. There is no claim that $h$ itself lies in the second.

For arbitrary $\phi,\psi\in E$ the two vectors in the last column of (4) are orthogonal. Indeed $sI+K$ on each sends it to the annihilator of the two zero traces, and $K^*$ agrees with $K$ there. Moving the operator in the cross pairing thus proves orthogonality using the opposite parameters. Consequently every combination of the two slope quotients satisfies the exact identity
\[
 \frac{c_0}{\pi}\int_{\mathbb R}
 \left\|\frac{C R_t\gamma^*(\bar p q_\phi)}{1-t}
             +\frac{C R_t\gamma^*(-p q_\psi)}{-1-t}\right\|^2dt
            =2k^2(\|\phi\|^2+\|\psi\|^2).                             \tag{5}
\]
This explains why a cross-slope test alone does not yield a contradiction, even with the negative exceptional point fully controlled.

For a source outside either of the two finite-slope subspaces, the corresponding weighted norm is infinite, not merely nonzero. The estimates here do not replace this dichotomy by a claim of bounded holomorphic continuation through the critical real point.
