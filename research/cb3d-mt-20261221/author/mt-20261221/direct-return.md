# One bounded linear return for the sharp jet and the entire prescribed tails

## 1. The functional including all endpoints

Retain (H20) with the Hilbert space of sharp-high, $l=\lambda>1$, $Z=X/r$, $\kappa=\delta r$. Thus (H20) at $X=rZ$ is (D1), the potential integral with kernel $\cos(\kappa|Z-\xi/R^2|)/(R|Z-\xi/R^2|)$ and density $x_0 w_l^2$ for a Hilbert coordinate $x_0$. This chapter uses $x_0$ rather than the spatial variable $x$ for that coordinate. Its $Z_x$ derivative at $e_i/\rho_i$ is the pairing with $J K_i^\kappa$ from (D7).

Let $E$ be the analytic input of sharp-high §2 at frequency $\delta$. Suppose as there that its antisymmetric part under $M$ has no transverse modes of orders $0,\pm1,\pm2$. Denote that part by $E^-$, with normalization $(E-E\circ M)/2$. We replace the test space for (H23) by the linear span of **all** $JQ^\kappa$ of (D7) for the retained lists, each vector a finite sum. Define on the combinations
$$
  \mathscr L_E^*(Q)
       =-\sum_{n\ge3}\frac{r^n Q_n(\partial)E^-(0)}{(2n-1)!!}.      \tag{D24}
$$
For clarity, (D1) in this chapter refers only to the displayed potential after rescaling. There is no norm assumption on $E$ besides its fixed analytic radius and bound.

This is the desired functional. For the polynomial part it is (H23). For the single kernel $K_i^\kappa$ the value is
$$
              -\left.\partial_{Z_x} E(rZ)\right|_{Z=e_i/\rho_i}.
                                                                    \tag{D25}
$$
To verify it, decompose the analytic solution $E^-(rZ)$ into its regular spherical expansion $\sum_n A_n(Z)T_n(\kappa|Z|)$, with homogeneous harmonics $A_n$. The coefficients are the harmonic parts of its degree $n$ Taylor terms. This follows by angular projection and the regular radial ODE, or successive subtraction of harmonic leading terms continued by $T_n$ in (D8). For any homogeneous harmonic $P_n$, the contraction $P_n(\partial)$ at zero kills terms divisible by $|Z|^2$ in degree $n$ by trace-freeness. Thus $P_n(\partial)A_n=P_n(\partial_Z)E^-(rZ)|_{Z=0}$. The expansion converges with derivatives on fixed balls $|Z|\le1$ for sufficiently small $r$: for instance on a sphere of radius two the projection bounds are uniform, $T_n(2\kappa)$ is bounded away from zero by its series for small $\kappa$, and the ratio of radii suppresses all polynomial derivative factors.

The homogeneous term in $\xi$ of degree $n$ in the expansion of $|\widehat{\xi}-R Z|^{-1}$ is
$$
           C_n(\xi,Z)=R^n|Z|^n\mathrm P_n(\widehat\xi\cdot\widehat Z)
$$
with $\mathrm P_n$ the Legendre polynomial (by the generating series). Its contraction against $A_n$ is $(2n-1)!! A_n(Z)$: the highest term in $\mathrm P_n$ has coefficient $(2n-1)!!/n!$ and all other terms have traces. The derivative $\partial_{Z_x} C_n$ at the node is precisely the homogeneous term of $K_i^0$, since the undifferentiated Newton kernel after division by $R$ is the displayed generating function. As proved in (D8), the harmonic representative $Q_i$ multiplies this term by $T_n(\kappa/\rho_i)$. The derivative is tangent and gives no derivative on $T_n$. This proves (D25), since the symmetric analytic part has zero mirror derivative.

## 2. Uniform cost and the retained physical constraints

Let $\widehat Q_n$ denote the full-circle part with modes $|m|\ge3$. Only this part contributes to (D24), by angular orthogonality of the coefficient contraction. Inverting $D$ on the full circle costs an absolute constant in supremum norm by the summable Fourier coefficients $[im(1-m^2)(4-m^2)]^{-1}$ for $|m|\ge3$. Thus (D20)–(D21) bound $\widehat Q_n$ on the unit ball by $C d\,3^{-n}$. It is a harmonic polynomial, so its monomial coefficients are bounded by $C^{n+1}d$ using the ball Poisson formula on a fixed complex polydisk and Cauchy. For a fixed analytic bound $C_E$ on $E^-$ its derivatives have size $\le C^{n+1}n!C_E$, and $n!\le (2n-1)!!$. Writing $D_3$ for a bound on the cubic coefficients of $E^-$, we have for sufficiently small $r$
$$
      |\mathscr L_E^*(Q)|\le C d(r^3 D_3+r^4 C_E).                 \tag{D26}
$$
The constants depend on the analytic neighborhood and the fixed exponents. In particular they are independent of all the finite row counts, of the choice of sufficiently small $\kappa$, and of the prior schedules after the indicated starts. The series converges absolutely, and $d=0$ forces its value to be zero, so it gives a functional on the measured projected vectors.

Use the real Riesz representative on the closed span of these vectors. This **single** linear return $x_0'$ has the same bound (H24) with a new constant, and the norm continuity under uniform analytic bounds and coefficientwise convergence used in (H26)–(H27), by the geometric tail of (D24). Equations (H22), (D24) and (D25) give
$$
 \begin{split}
      &E+V_{x_0'}\text{ has a mirror-symmetric jet at zero},\\
      &\partial_x(E+V_{x_0'})(r e_i/\rho_i)=0
                                    \qquad\text{for all retained nodes}.
 \end{split}                                                       \tag{D27}
$$
The derivative in the second line is in the scaled physical coordinates $X$; multiplication by $r$ gives the $Z$ derivative. These are simultaneous identities, including all earlier rows, with no smallness deduced from a common Blaschke factor in the response and the gain. The norm bound is for auxiliary controls and the real graph and physical response will be returned by the nonlinear construction. It is not a uniform bound for arbitrary endpoint values in a normal-velocity norm.

## 3. Fixed choice of the physical sequence

We specify the quantifiers in the use of (D27). First fix $b,D$ as in sharp-close. Prescribe the finite prefix length, $\lambda>1$ and arbitrary sets $\mathcal J_m$ on their respective progressions with
$$
               \sum_{j\in\mathcal J_m} j^{-\alpha_m/3}<\infty,
                   \qquad \alpha_m=\pi/(2\psi_m),                 \tag{D28}
$$
separately for every $m$. Take the controls and geometry of the exposed-side modification in cost9-start, cost9-ring, cost9-close, replacing the high-order return according to its §7. For this purpose the constants of (D26) on the fixed small analytic neighborhood are chosen in advance. The choice of the $\kappa$ bound and those constants can precede the small central cubic parameter $c$, by (P26), the uniform weighted correction bounds and (P30) in the shifted-tail calculation, and (D20)–(D26). In this sentence only the weighted test bounds of that calculation are used. The old angular projection, input space, potential, its compactness and all low-mode identities are **unchanged**. Apply (D26) to the analytic input verified in cost9-close, using its cubic and higher coefficient bounds. This is (C7) with at most different fixed constants. Thus its order of choice of $c$, the finite family, $M$, $r$, then $\delta$ is allowed. Require also $\kappa=\delta r$ sufficiently small as above.

At these fixed scales take the retained nodes
$$
    \rho_{j,v}=\delta r(D+(2j+v)^{1/3}),\qquad
                  e_i=e_m,\qquad j\in\mathcal J_m,\quad v=0,1.
$$
Remove the indices up to a finite threshold separately for each $m$ in the shifted-tail construction, taking the threshold past the finite prefix and large enough for every remaining node to be in the unchanged central formula for $E+V_{x_0}$ with $\rho_{j,v}\ge100$. The condition (D28) is unchanged under the translation by the fixed $T_m$ in that proof since $T_m+\rho_{j,v}\asymp_{m,\kappa} j^{1/3}$ for large $j$. Thus both nodes are retained in every selected pair. The positive margins in the cone keep them in the actual exterior. The lists and starts are fixed on the whole return ball, not selected by individual evaluations of the map.

Now all hypotheses of cost9-close §7 hold by (D26)–(D27). The other finite coordinates and the two real exterior equations are retained verbatim. At the fixed point $x_0'=x_0$ and the scaled trial field is the actual real part of the physical field on the central half-box lying above the new graph. Rescaling (D27) therefore gives $\Re\partial_x U(X_j^v)=0$ on both retained endpoints of every direction, including the infinitely many simultaneous rows. The complex prefix is returned by the finite coordinates, and the full real jet, the exact isolated physical room level and the independent strict readings by the same fixed point as in cost9-close. This gives one body with fixed physical sizes, smooth complete boundary and positive volume margin. No passage between different materials for different numbers of directions or endpoint rows occurs. If a compact class is desired for the achieved schedule, the body and its constant sequence already suffice; alternatively use the smooth compactness of the returned graphs in that fixed construction. The bound makes no claim of uniformity in the prefix length or as $\lambda\downarrow1$.
