## 3. The dual from an antisymmetric harmonic function

We need the estimates (K1) uniformly on **all finite sums**
$$
                 q=q_{\rm pol}+\sum_d b_d Q_d,                    \tag{L4}
$$
where $q_{\rm pol}$ is an arbitrary polynomial. The precise paired bound we prove is
$$
          |b_i^-+b_i^+|+|\Delta_i b_i^+|
                      \le C e^{C_0 i}\|q\|_+.                    \tag{L5}
$$
This avoids the inverse separation of the two nodes. The auxiliary harmonic calculation below concerns only the norm of this system of *test functions*. The exact Helmholtz correction (L3) is retained.

### 3.1. A decaying factor in the seam direction

Use $1<\lambda_0<\lambda$. Choose $p_j=c/[j\log^{\lambda_0}(e+j)]$, $j\ge1$, with $c>0$ so small that $\sum p_j<1/4$. Use
$$
 \phi(s)=e^{is}\prod_{j\ge1}
         \frac{\sin(p_j s+i)}{(p_j s+i)\sinh(1)} .
$$
Here and in complex arguments $i$ as the imaginary unit will be clear from context. This product is entire by normal convergence. The individual sinc factor is the characteristic function at $p_js$ of a probability on $[-1,1]$ with density proportional to $e^{-y}$. Hence $\phi$ has frequencies supported in $[3/4,5/4]$ by summing independent bounded variables. The integral bound and sine formula give
$$
 |\phi(s+i b)|\le C\exp(C|b|-c' |s|/\log^{\lambda_0}(e+|s|))
                           \qquad(s,b\in\mathbb R).               \tag{L6}
$$
Indeed each factor costs at most $e^{p_j|b|}\min(1,C/(p_j|s|))$, and the first $c'|s|/\log^{\lambda_0}(e+|s|)$ factors gain a fixed factor for large $|s|$. Thus every polynomial moment in $s$ vanishes, also for each fixed imaginary translation, by the frequency gap. In a fixed strip $|\Im s|\le2$ the function has no zeros and $|\phi'/\phi|\le C$. This follows from the logarithmic derivative of the sinc factors as $1+p_j\Im s\ge1/2$ and $\sum p_j<\infty$. Consequently $|\phi(s)|\ge e^{-C|s|}$ on the real axis.

### 3.2. How the true poles act

For an entire function $g$ satisfying
$$
        |g(t+i b)|\le C_g \exp(-A t+2\pi|b|),
                             \quad t\ge0,\ b\in\mathbb R,         \tag{L7}
$$
where $A$ is a sufficiently large **fixed** constant, set
$$
 W(t,x,s)=x\,\mathop{\rm avg}_{\omega\in S^2}
           g(t+i x\omega_1)\phi(s+i x\omega_2).
$$
This auxiliary $W$ is unrelated to the physical outgoing difference. The sphere average has total mass one. It is harmonic in $(t,x,s)$, with value zero and $x$ derivative $g(t)\phi(s)$ at $x=0$. Indeed expand the entire functions in $x$ on compact sets. The sphere average of $(\omega_1 X+\omega_2 Y)^{2l}$ is $(X^2+Y^2)^l/(2l+1)$ by rotation and integration, as an identity of polynomials. Thus the coefficient of $x^{2l+1}$ is $(-1)^l(\partial_t^2+\partial_s^2)^l[g(t)\phi(s)]/(2l+1)!$, and the even coefficients vanish. This proves the equation. The function is antisymmetric under $a\leftrightarrow u$. In the quadrant $a,u\ge0$, so $|x|\le t$, it is bounded by
$$
 C C_g \exp[-c t-c|s|/\log^{\lambda_0}(e+|s|)]
$$
by (L6)–(L7) and the large choice of $A$.

Let $h(u,s)=W(u/\sqrt2,u/\sqrt2,s)$ for $u\ge0$, extended oddly in $u$. This is continuous, since $W$ has the factor $x$. We have $\|h/v\|_2\le C C_g$ by the decay and $\lambda_0<\lambda$, and all polynomial moments vanish by the $s$ frequency gap and Fubini. Let $V$ be the Poisson integral with data $h$ in $a>0$. It is bounded harmonic, continuous to the boundary, odd in $u$. Then
$$
              V(a,u,s)-V(u,a,s)=W(t,x,s)
                     \qquad(a,u>0).
$$
Both sides have the same values on the two faces of the quadrant. Uniqueness of bounded harmonic functions here follows by odd reflections through both faces, then Liouville. Indeed one can first reflect across a face away from the edge and then across the other plane, where the reflected function has continuous zero values including at the edge. These are harmonic Dirichlet reflections, with no extension of the physical wall being posited.

The point $(a,u,s)=\rho e_m$ is on the diagonal. It follows that
$$
     \int h Q_\rho^0=\rho^3(\partial_x V)(\rho e_m)
                         =\tfrac12\rho^3g(c_m\rho)\phi(s_m\rho).
$$
Put $\beta_i=s_{m_i}/c_{m_i}$, $c=c_{m_i}$ in any formula for group $i$. In view of (L3),
$$
  \int h Q_i^\pm =
     \tfrac12(\rho_i^\pm)^3 \phi(\beta_i z_i^\pm)
                         \mathcal L_i g(z_i^\pm),                 \tag{L8}
$$
where
$$
 \mathcal L_i g(z)=g(z)+\int_0^1 L_{z/c}(v')\, (v')^{-3}
        \frac{\phi(\beta_i z/v')}{\phi(\beta_i z)}\,g(z/v')\,dv' .
$$
The integrals interchange directly, for instance by the uniform bound on $Q_{\rho/v'}^0$ and integrability of $h$. In estimating the analytic perturbation of the identity near a pair we use
$$
 \left|\frac{\phi(\beta_i z/v')}{\phi(\beta_i z)}\right|
        \le C \exp\big[C |z|(1/v'-1)\big],
                    \qquad |z-i|\le1/4,\quad 0<v'\le1 .            \tag{L9}
$$
To see this, compare along the segment using the bounded logarithmic derivative when $|\beta_i z(1/v'-1)|\le1$ or the whole segment stays in the strip. Otherwise leaving the strip requires $1/v'-1$ bounded below by a fixed large constant. Now use (L6) for the numerator and the strip lower bound for the denominator.

### 3.3. Uniform interpolation at the perturbed integer pairs

Use the entire function
$$
 B(z)=\sin^2(\pi z)
             \prod_{j\ge i_0}\frac{(z-z_j^-)(z-z_j^+)}{(z-j)^2}.
$$
For $|z-j|\ge1/8$ for all those integers, the product is bounded above and below in modulus by fixed positive constants. Indeed the sum of $C r^3/(j|z-j|)$ is uniformly bounded, by Cauchy–Schwarz and the integer spacing, and each ratio change is small. The product converges normally off the centers. The removable values and the maximum principle on disks give $|B(z)|\le C e^{2\pi|\Im z|}$ everywhere. Write
$$
       D_i(z)=(z-z_i^-)(z-z_i^+),\qquad B_i(z)=B(z)/D_i(z).
$$
On $|z-i|\le1/4$, $B_i$ has modulus bounded above and below by positive constants by the same product with the $i$ factor removed and the sine divided by its central zero.

Seek an entire function of the form
$$
 g(z)=e^{-A z}B(z)\sum_{j\ge i_0}
       \frac{\alpha_j+\delta_j(z-z_j^-)}{D_j(z)},\qquad
       \|b\|_*=\sup_j j(|\alpha_j|+|\delta_j|)<\infty .            \tag{L10}
$$
All singularities are removable. Outside the disks of radius $1/8$ the sum converges normally and is bounded by $C\|b\|_*$, using again $\sum1/(j|z-j|)$. The maximum principle on those disks applied before multiplying by $e^{-Az}$ proves (L7) with $C_g=C\|b\|_*$.

For each $i$ divide $\mathcal L_i g(z)$ by $e^{-Az}B_i(z)$ near the pair. Report its value at $z_i^-$ and its divided difference between the two nodes with denominator $z_i^+-z_i^-$. The term from $g$ alone gives exactly $(\alpha_i,\delta_i)$ since all other terms vanish at those two points. The normalized integral is holomorphic for $|z-i|<1/4$ and bounded there by
$$
                       C r^2 i^{-2}\|b\|_* .
$$
Indeed $|L_{z/c}(v')|\le C r^2 i^{-2}(v')^{3/2}$ and (L7) and (L9), with $A$ fixed sufficiently large, leave exponential decay $C\exp[-c' i(1/v'-1)]$ after division by $e^{-A z}B_i(z)$. Cauchy bounds the divided difference by the same type of bound independently of the tiny spacing. The sequence map is identity plus an operator of norm $O(r^2)$ in the displayed norm. It is invertible by the Neumann series.

For a given group $k$, prescribe (L8) equal to $1,1$ there, or respectively $0,\Delta_k$, and zero elsewhere. After division by $\tfrac12(z/c)^3\phi(\beta_i z)e^{-Az}B_i(z)$ the resulting value and difference sequence has norm at most $C e^{C_0 k}$. Indeed on the target disk the prescribed values come from either $1$ or $(z-z_k^-)/c_{m_k}$, and the lower bounds and Cauchy apply. Thus (L10) supplies $g$ satisfying (L7) at this cost. Integrating (L4) against the two resulting $h$ and using weighted Cauchy–Schwarz proves (L5).

