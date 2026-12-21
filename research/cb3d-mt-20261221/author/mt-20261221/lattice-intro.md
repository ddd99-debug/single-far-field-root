# Simultaneous real jets and a lattice of genuine pairs

Use all conventions of kelvin.md. We retain $\lambda>1$. The following refinement adds exact zeros at both endpoints of many intervals. The scale $r$ is chosen only once at the end. All required estimates are uniform for sufficiently small $r$, including for arbitrarily many pairs. The points used are exactly on the prescribed physical schedule. At the end of this section all statements involving the scale $r$ are for one fixed choice.

## 1. The actual schedule on a perturbed lattice

Let $i\ge i_0$ be an integer, and $m_i$ the exponent of 2 dividing $i$. Write
$$
 \theta_m=\pi/[12(m+1)],\qquad c_m=\cos\theta_m,\quad s_m=\sin\theta_m,
 \qquad e_m=(a_m,a_m,s_m),\quad a_m=c_m/\sqrt2
$$
in the $(a,u,s)$ frame. Use
$$
 X_i^\pm=P+(r/\rho_i^\pm)e_{m_i},\qquad
 \rho_i^- = r(D+(2j_i)^{1/3}),\qquad
 \rho_i^+= r(D+(2j_i+1)^{1/3}).
$$
Choose $j_i$ in the progression $2^{m_i}(2l-1)$, $l\ge1$, so that $z_i^-=c_{m_i}\rho_i^-$ is as near $i$ as possible (choose the smaller index at a tie). Write $z_i^+=c_{m_i}\rho_i^+$ and $d=(i,\pm)$ for an individual node. Uniformly for $i\ge i_0$, with small $r$ and $rD\le1$,
$$
    |z_i^\pm-i|\le C r^3/i,\qquad
    \Delta_i=\rho_i^+-\rho_i^-\asymp r^3/i^2 .
$$
Indeed the ideal real index is comparable to $(i/r)^3$, and rounding changes it by at most $2^{m_i}\le i$. Apply the mean value theorem. All groups are disjoint because different directions have disjoint progressions and for the same direction there is unit separation in the unperturbed $z$ lattice. The first selected index is past any fixed prefix for sufficiently small $r$. For every fixed $m$ there are at least
$$
                 C_m H_1^{1/3}                                    \tag{L1}
$$
selected $j_i\le H_1$ with $m_i=m$ when $H_1$ is sufficiently large. This follows by counting $i\le c r H_1^{1/3}$ in the corresponding arithmetic progression. Constants can depend on the one final material. Indeed in each direction $\sum_i 1/\rho_i^-$ diverges, but $\sum_i(\rho_i^-)^{-1-\epsilon}<\infty$ for every $\epsilon>0$, and $\sum_i 1/j_i<\infty$. The first divergence is not the required Blaschke condition.
