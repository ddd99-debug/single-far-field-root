# Four exact simultaneous decreases with all physical jet constraints

## KD1. Radial selection

Each of the three quadratic forms in KC4 is strictly positive on a single nonzero real radial profile satisfying (KB.3) with any nonzero even angular factor. Indeed vanishing of $b_D$ would give zero Cauchy data on the open vertical side for $U_D$, hence zero data everywhere by continuation. The same applies to vanishing of $h$ for $U_N$. Use (KC.4) for strict positivity of the third form; a zero gradient gives a constant, which is zero by decay or the Dirichlet side. Also $|C_0|>0$ everywhere.

Fix such a radial $\varphi_0(t)$ with compact positive support and the four additional fractional cancellations. Take three distinct size factors $r_i=1,2,3$. At first use disjointly supported smooth real even angular bumps $\eta_i$, one for each radial profile, and set
$$
           \varphi(t,\theta;x)=
                 \sum_{i=1}^3 x_i\eta_i(\theta)\varphi_0(t/r_i).
$$
Rescaling by $r$ changes $d$ to $r d(t/r)$. The Poisson extension and $h$ are correspondingly multiplied by $r$ in scaled variables, $b_D$ has factor one and $B$ has factor $r^2$. The three quadratic contributions thus scale by $r,r^3,r^4$, respectively. The supports being disjoint, there are no cross terms between the three angular factors. At $x_*=(1,1,1)$ the three-by-three derivative matrix has nonzero determinant: after row and column factors the columns are $(r_i,r_i^3,r_i^4)^{\mathsf T}$. Replace each angular bump by a sufficiently close real even trigonometric polynomial. The radial moment conditions are unchanged, and the derivative determinant and positive values persist by continuity. This fixes the family in KB1.

## KD2. True solved path

Use the scaled tuple
$$
 \left(
    \frac{\Psi}{L^2\delta},\quad
    \frac{4X_3}{b^2 L^2\delta^3},\quad
    \frac{\Phi-4X_3}{2\beta b^2 L^2\delta^4},\quad
    \frac{X_4}{D^2},\quad
    \frac{\ell(N-g)}D
 \right).
$$
By (KB.4) and (KC.6) it tends in every fixed finite derivative norm on the parameter balls to
$$
                   (Q_1(x),Q_3(x),Q_4(x),
                              \|\mathcal L z\|_2^2,(z_i)_{i\ge1}).
$$
Take the parameter segment $(x,z)=(s x_*,s e_0)$, $2^{-n/2}\le s\le1$. The limiting derivative is invertible at each point by KD1 and $\mathcal L e_0\ne0$. A small fixed neighborhood of this compact segment lies in the bounded parameter sets used above, chosen with spare room. For all sufficiently small $\delta$ there is a smooth parameter correction tending to zero with its first derivative on this segment, taking the actual tuple to **exactly**
$$
              (s^2 Q_1(x_*), s^2 Q_3(x_*),s^2 Q_4(x_*),
                                 s^2\|\mathcal L e_0\|_2^2,0).
$$
For example at each segment parameter subtract the limiting inverse derivative times the error of the actual tuple from its desired value. Uniform continuity and $C^1$ convergence give a contraction on a common small ball about the uncorrected parameter. The solutions depend smoothly on $s$, including on slightly larger intervals, and their derivative convergence follows by implicit differentiation. This is applied **after** taking the smooth exact jet limit of JA on each finite room. There is no limiting choice of a material in the pressure-accuracy index.

Thus (KA.1) holds with
$$
 \begin{split}
   p_1 &= b^2 L^2\delta^3 \big[ Q_3(x_*)+2\beta\delta Q_4(x_*)\big],\\
   p_2 &= L^2\delta Q_1(x_*),\qquad
   p_3 = b^2L^2\delta^3 Q_3(x_*)/4,\qquad
   p_4 = D^2\|\mathcal L e_0\|_2^2 .
 \end{split}
$$
Every one is strictly positive. The extra observations vanish **exactly** even on the descending path. Uniform parameter estimates of KB1 and the summation of JH guarantee the small prescribed geometry heights and speeds in the fixed charts. Both radial frequencies and all subsequent carrier supports are chosen once for this entire path. The protected pressure estimates are those of JH3 with KB1 on the full parameter ball; $\delta$ may be decreased depending on the chosen finite accuracy, compact interval and observations. This proves KA.

## KD3. What this gives for the cumulative estimate

If the maximum graph speed at the chosen order is $\tau_r$ on such a path, its cost from $s$ to the final point is at most $\tau_r s$. In decreasing unit-speed $s$ time the derivative of the first loss is $-2p_1 s$. One may take $m_{j,r}=2p_1\,2^{-(j+1)/2}/\tau_r$ for the successive finite intervals in (9) with this actual reference geometry. There is no positive uniform lower bound on $p_1$ in this construction. In particular the finite-stage cost assertion does not pass to an infinite sequence from one fixed initial room. Taking larger requested $n$ is allowed to refine the initial passage system, change the carrier scales and decrease the initial loss. All the ingredients of (JA.1) are preserved even with these true simultaneous finite descents. The unsolved step is still to pay the entire tail on a fixed legal starting geometry or to prove a general obstruction to such completion.
