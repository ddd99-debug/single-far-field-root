# Exact high harmonic test of the coupled phase inverse

This completes a hostile test of the implication that an actual scalar boundary chart and the quadratic phase cancellation yield a bounded inverse for the coupled physical phase equations. The test uses actual outgoing Helmholtz variations, not an abstract smoothing model. It is a local operator obstruction and does not exclude a nonlinear branch obtained in a more suitable variable-domain space.

# definition def:analytic-spectral-norms

## statement

Use normalized spherical area and the real orthonormal axisymmetric basis $\psi_\ell=\sqrt{2\ell+1}P_\ell(\mu)$. For $s,\sigma\in\mathbb R$, define on coefficient sequences

\[
 \|h\|_{s,\sigma}^2=\sum_{\ell\geq0}(1+\ell)^{2s}e^{2\sigma\ell}|h_\ell|^2.
\tag{63}
\]

The completion is denoted $\mathcal H^s_\sigma$. At $\sigma=0$ it is a Sobolev sequence norm equivalent to the usual axisymmetric spherical $H^s$ norm. Positive $\sigma$ imposes exponential angular regularity. All test functions used below are real polynomials, so they belong to every such space.

Suppose a complex Helmholtz seed vanishes at two spheres $a<b$ and, after a fixed unit phase rotation used only for coordinates, has derivatives

\[
 g_a=c_a(1+i\alpha Y),\qquad g_b=c_b(1+i\beta Y),
 \quad Y=P_3(\mu),\quad c_a c_b\ne0,
\tag{64}
\]

with $c_a,c_b,\alpha,\beta$ real. This includes the exact degree-zero/degree-three seed with $\alpha=v$, $\beta=-\kappa v$.

# lemma lem:actual-coupled-phase-linearization

## statement

For a polynomial $f=\sum f_\ell\psi_\ell$, define $E_a f(r,\mu)=\sum f_\ell h_\ell(r)\psi_\ell(\mu)/h_\ell(a)$. Its outer trace is $\mathcal P f$. All field formulas here use phase-rotated coordinates. For real polynomial $h$, put $V_h=E_a(-g_a h)$; the unrotated physical variation is $\gamma V_h$. The first derivative of the inner phase residual in the scalar real-root chart is zero. The outer phase derivative is

\[
 Lh=-\operatorname{Im}\mathcal P(g_a h)
                  +\beta Y\operatorname{Re}\mathcal P(g_a h).
\tag{65}
\]

These variations have zero incident derivative. They are legitimate directions of the actual analytic field chart: for each fixed $h$, $U_0+\varepsilon\gamma V_h$ lies in that chart for sufficiently small real $\varepsilon$. The candidate graphs given by the chart are actual positive strictly nested analytic graphs. Only their inner phase derivative vanishes; their exact phase residuals are not asserted to vanish.

## proof

The inner trace is $-g_a h$, whose real and imaginary parts are $-c_a h$ and $-c_a\alpha Yh$. The derivative of its real root is therefore $h$. Its phase derivative is $-c_a\alpha Yh+\alpha Yc_a h=0$. At the outer sphere the trace is $-\mathcal P(g_a h)$. Applying the outer phase derivative $\dot B-\beta Y\dot A$ gives(65). Since $g_a h$ is a polynomial, its outgoing extension is a finite sum of outgoing spherical waves and is holomorphic at every positive radius in both independent variables $(r,\mu)$. On each fixed product neighborhood it has finite norm. Thus a sufficiently small scalar multiple is in the actual chart. Adding it changes no incident part.

# lemma lem:unavoidable-fixed-analytic-width-loss

## statement

Put $\rho=a/b$ and $\eta=\log(b/a)>0$. For any real $s,t,\sigma,\tau$ with $\tau-\sigma<\eta$, the exact operator(65) extends compactly from $\mathcal H^s_\sigma$ to $\mathcal H^t_\tau$. More precisely, for

\[
 e_n=(1+n)^{-s}e^{-\sigma n}\psi_n
\]

one has

\[
 \|e_n\|_{s,\sigma}=1,\qquad
 \|Le_n\|_{t,\tau}\leq C(1+n)^{t-s}
                      e^{-(\eta+\sigma-\tau)n}.
\tag{66}
\]

The same obstruction survives any finite number of scalar gauges, any finite collection of added scalar control columns, and any bounded invertible linear changes of the specified input and output norms. Specifically, if $\Lambda_1,\ldots,\Lambda_m$ are continuous real linear functionals on $\mathcal H^s_\sigma$, there are real polynomials $u_N$ of unit input norm, supported in degrees $N,\ldots,N+m$, for which every $\Lambda_j(u_N)=0$ and $\|Lu_N\|_{t,\tau}\to0$. Hence no bounded linear left inverse on this gauged subspace, and no norm estimate with any fixed finite Sobolev loss when $\sigma=\tau$, is possible.

The conclusion is a necessary obstruction only. It asserts neither a bounded inverse at the threshold $\tau-\sigma=\eta$ nor nonlinear nonexistence.

## proof

The explicit finite Hankel formula gives

\[
 h_\ell(r)=-i(2\ell-1)!!\,r^{-\ell-1}z_\ell(r),
 \qquad z_\ell(r)\to1
\]

at every fixed positive radius. Consequently $p_\ell=\rho^{\ell+1}z_\ell(b)/z_\ell(a)$ and

\[
 |p_\ell|\leq C_0\rho^\ell\quad(\ell\geq0).
\tag{67}
\]

The finitely many initial indices are absorbed into $C_0$, since their denominators do not vanish. Multiplication by $Y$ has bandwidth three in the Legendre basis. Its matrix coefficients have absolute value at most $\|Y\|_\infty\leq1$, by orthonormality. Formula(65) has two such multiplications and a diagonal propagation, so its matrix has bandwidth at most six. For a contributing entry $L_{\ell n}$ every propagation index differs from $n$ by at most three. Thus

\[
 L_{\ell n}=0\ (|\ell-n|>6),\qquad
 |L_{\ell n}|\leq C_1\rho^n.
\tag{68}
\]

Constants absorb the finite factors $\rho^{-3}$, the number of bands, and the coefficients in(64). The polynomial and exponential output weights at $\ell$ differ from their values at $n$ by bounded factors on these finitely many bands, proving(66). Conjugating by the two diagonal norm weights yields finitely many weighted shifts whose coefficients tend to zero, because the remaining exponential has strictly negative exponent. Truncating each such shift to finitely many columns gives operator-norm convergence to a finite-rank operator. This proves compactness directly.

The $m+1$ dimensional real span of $e_N,\ldots,e_{N+m}$ has a nonzero intersection with the common kernel of the $m$ functionals. Choose a unit vector $u_N$ in that intersection. The uniform version of(66) on this fixed-length block, followed by Cauchy--Schwarz, makes its output norm tend to zero. Therefore an estimate $\|u\|_{s,\sigma}\leq C\|Lu\|_{t,\tau}$ on this subspace is impossible. Adding finitely many scalar control columns produces a map $(u,c)\mapsto Lu+Bc$; take the same $u_N$ and $c=0$. Adding the gauges as output coordinates also does nothing since they vanish. Bounded invertible coordinate changes preserve this contradiction by their upper and lower norm bounds. This covers finite controls without assuming that the controls themselves annihilate high modes.

Finally, when $\sigma=\tau$, the strictly decaying exponential dominates every fixed choice of $t-s$. Thus no fixed finite derivative loss restores the lower estimate.

# lemma lem:no-differentiable-inverse-in-these-norms

## statement

Suppose a nonlinear reduced physical phase map is differentiable at the seed in one of the norm pairs of the preceding lemma, with derivative $L$ on the zero-incident directions(65), with or without the stated finite gauges and controls. It cannot have a differentiable local inverse whose derivative is bounded in those norms. The same applies after a differentiable change of coordinates having bounded invertible derivative in those norms.

## proof

The chain rule for an inverse gives a bounded left inverse to the derivative on those directions. Applying it to $u_N$ would give $1\leq C\|Lu_N\|_{t,\tau}\to0$, a contradiction. This is an implication conditional on the indicated norm differentiability; it does not presume the nonlinear phase map is defined between every one of these completed sequence spaces. The actual polynomial field directions used to derive its derivative were already constructed above.

# Why the hostile test matters and where it stops

The scalar real-root chart is an actual analytic map with no angular derivative loss, and the weighted velocity formula explains the quadratic real correction geometrically. Nevertheless the remaining exact physical transfer across the annulus suppresses the test directions exponentially. Finite phase/amplitude parameters and bounded changes cannot remove that loss. This attacks the proposed inverse using the same PDE, radiation condition, two seed boundaries, and first-order reality constraints. The finite regular incident part of the seed is still auxiliary. A more singular norm change or moving analytic domains could evade the obstruction; constructing that theory, with controlled nonlinear residuals and admissible geometry, is precisely the unresolved local implication. Even its success would leave the separate global requirement of eliminating all auxiliary incidence.
