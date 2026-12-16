# NQR49-4. Sharp size of the eigenvalue disappearing at two-sided division

Keep NQR49-3, and fix any sufficiently small real inward-pair expansion parameter $t>0$ there (the inner obstacle expands). On axial $L^2(S^2,d\theta)$ the compact self-adjoint operator $L_t^\tau$ has for small nonzero $\tau$ precisely one negative eigenvalue tending to zero as $\tau\to0$. Write it $-\mu_t(\tau)$ and set $n_\tau\log n_\tau=\log(1/|\tau|)$ with $n_\tau>1$. Then
\[
             \mu_t(\tau)\sim 4\pi\, d(t,0)\frac{\tau^2}{n_\tau^2},
 \qquad
 d(t,0)=\frac{ct}{|h|^2}
      \min_{\phi\in E_0}\int_{\partial A} v|\partial_{\nu_A}(u_*+\phi)|^2
                  \,dS + O(t^2).                                  \tag{1}
\]
This is an iterated limit. The other $m-1$ eigenvalues at fixed $t$ need no uniform lower bound as $t\downarrow0$. The coefficient $d(t,0)$ is the actual Schur coefficient in NQR49-3, before the small-$t$ expansion.

## Cost of the singular vector

The sharp angular cost used here is
\[
 \|Tg-u_*\|_{H^1(\Omega)}\le C|\tau|\quad\Longrightarrow\quad
          \|g\|_{L^2}\ge(1-o(1))\,n_\tau/\sqrt{4\pi}               \tag{2}
\]
for each fixed $C$. There also exist axial $g_\tau$ of norm $(1+o(1))n_\tau/\sqrt{4\pi}$ with shell error $o(|\tau|)$. The estimate is a one-point version of the approximation argument in NRL-5. Here is a direct proof avoiding any continuation across $A$. The difference of regular incident waves $Hg-p$ inside $A$ is the free single layer of the difference of physical conormals on $A$, by the same representation as NQR49-1. Its $L^2$ norm on a fixed ball compact in $A$ is bounded by $C_1|\tau|$ using the weak normal derivative bound from the shell. The ball can have arbitrary center $b$, including when $A$ avoids the axis. Center the spherical expansion there using the unit-modulus multiplier $e^{ik b\cdot\omega}$ on the density. In degree $l$ the incident radial multiplier is $4\pi i^l j_l(kr)$, of radial $L^2$ norm bounded below by $\exp(-l\log(l+1)-C_2(l+1))$. This follows on a sufficiently small fixed annulus from the power series and leading term $(kr)^l/(2l+1)!!$. Hence with
\[
 j_\pm=\left\lfloor n_\tau\pm C_3 n_\tau/\log n_\tau\right\rfloor
\]
and $C_3$ large, projection up to $j_-$ of the modulated $g-\delta$ has $L^2$ norm $o(1)$. The modulated point mass has projected norm $(j_-+1)/\sqrt{4\pi}$ by spherical harmonic addition. This proves (2). For the upper construction use the unmodulated spherical projection through $j_+$ of $\delta$. Its tail on a fixed ball containing the obstacles is $o(|\tau|)$ in $H^2$, by the same series with upper bound $\exp(-l\log(l+1)+C_4(l+1))$ in each incident block, including any fixed number of derivatives. Continuity of the outgoing Dirichlet solution from the incident trace to shell $H^1$ gives the desired bounds. No angular nonaxisymmetry of the upper approximant is required.

## The disappearing eigenvalue

The compact comparisons converge in operator norm on angular $L^2$ as $\tau\to0$. By (2) of NQR49-3 all but one negative eigenvalue remain separated from zero. In the completed space at fixed $t$, completing the square with the invertible $W$ block from NQR49-3 gives
\[
 \langle g,L_t^\tau g\rangle=
      -d(t,\tau)|\tau y|^2+
      B_\tau(w+\tau y r_\tau),\qquad Tg=y u_*+w,\quad w\in W .       \tag{3}
\]
Here $r_\tau\in W$ is continuous at zero and the bounded self-adjoint form $B_\tau$ has $m-1$ negative dimensions with the remaining part uniformly positive for small $|\tau|$ at the fixed $t$. These assertions follow from the bounded inverse of its limit on $W$ and the block proof of NQR49-3.

Inside the $m$-dimensional negative spectral subspace of $L_t^\tau$, impose that $w+\tau y r_\tau$ be in the positive spectral subspace of $B_\tau$. At most $m-1$ constraints leave a nonzero $g$. Then $y\ne0$ by (3) and injectivity of $T$. Scale to $y=1$. Strict negativity gives $\|w\|=O(|\tau|)$. Formula (2) and the lower bound $-d(t,\tau)\tau^2$ in (3) show
\[
        \mu_t(\tau)\le \frac{4\pi d(t,0)\tau^2}{n_\tau^2}\,(1+o(1)).
\]

For the reverse bound take the upper approximation $g_\tau$ after (2) and add $\tau f_\tau$ with $Tf_\tau\to-r_0$ and $\|f_\tau\|=o(n_\tau/|\tau|)$, using density and a sufficiently slow diagonal choice. Rescale the sum to $y=1$, which only requires a factor $1+o(|\tau|)$ because $r_0\in W$. Call this vector $g_0^\tau$. It has norm $(1+o(1))n_\tau/\sqrt{4\pi}$ and $w+\tau r_\tau=o(|\tau|)$. Fix $m-1$ angular vectors $g_1,\ldots,g_{m-1}$ with $Tg_j\in W$ spanning a negative subspace of $B_0$. They exist by density, correcting the scalar projection exactly with one fixed vector having $y\ne0$. For $g=a g_0^\tau+\sum b_jg_j$, (3) then gives
\[
 \langle g,L_t^\tau g\rangle\le
       -(d(t,0)-o(1))\tau^2|a|^2-c_0\sum |b_j|^2
\]
for some fixed $c_0>0$, by absorbing the $o(|\tau|)|a|\|b\|$ error. Its angular norm squared is at most $(1+o(1))n_\tau^2|a|^2/(4\pi)+O(n_\tau)\sum |b_j|^2$. The min-max principle on this $m$-dimensional subspace proves the reverse bound and (1).

In particular a real-analytic family of compact angular kernels can have this nonanalytic disappearance exactly at the pole correction. It occurs at an accumulation point of eigenvalues, so arguments based on an isolated-eigenvalue expansion at zero would be invalid. This calculation supplies no sign conflict with the real spectral comparison.
