# A check on attempting to remove the mean by a phase-modulated first variation

This is a diagnostic for the homogeneous narrow-profile limit of (B4)–(B5), with a different possible background pressure. It is not needed for the quadratic construction, and does not assert existence of a physical body realizing an arbitrary proposed pressure slope. It explains why simply replacing the unit winding by a variable phase in the leading operator is not a way to obtain full scalar rank.

## 1. What the reference jet forces

Take the same analytic rotational reference coordinates as (AR4). Suppose the phase and magnitude of a proposed nonzero transverse slope are $e^{i\varphi(\theta)}$ and $p(\theta)>0$ in the chart normalization. Here $\varphi$ is a smooth lift on the real line with periodic exponential. Put $w=\varphi'$, a smooth periodic function. Write the two real coordinates of the proposed background after removal of $e^{i\varphi}$ as $F,W$. For this calculation suppose both have mirror-symmetric jets through order four and zero wall trace, with quadratic terms $F_2=p AU$ and $W_2=0$. The principal operator on the transverse plane is $\Delta_{A,U}$. In the imaginary equation the only coupling from $F$ is $v(2w\partial_\theta+w')F$ where $v(0,0)=1$. Thus $W_3$ is harmonic with zero trace on $A=0$ and is symmetric under the linearized exchange, so it vanishes. This makes the symmetry of $W_4$ ordinary exchange symmetry in the flat coordinates as well, since all its lower terms vanish. We obtain
$$
 W_4=-\frac{2w p'+w'p}{12}\,A U(A^2+U^2),\qquad
 \frac{W_A}{F_A}(0,U,\theta)=\gamma U^2+O(U^3),\quad
      \gamma=-\frac{2w p'/p+w'}{12}.                             \tag{E1}
$$
Indeed $\Delta(AU(A^2+U^2))=12 AU$, and the remaining homogeneous harmonic at order four with zero trace is odd under exchange, so has zero coefficient. In particular the imaginary part of the wall-pressure correction at this order cannot be chosen independently of the proposed slope.

## 2. Exact leading normal calculation

We compute the homogeneous model with the real first Euler datum $b(t,\theta)$ in the scaled tangential wall variable $t$, smooth with compact support in $t$. The normal variable is $y$. Let $R$ be the harmonic Poisson extension of $b$. At the two-order shift the driven imaginary field has source $-(2w\partial_\theta+w')R$ and bottom datum $\gamma t^2 b$ by (E1). For this homogeneous model we take the decaying nonzero Fourier modes in the transverse tangential variable, reading only the indicated derivatives. In particular for the driven zero-trace part the normal derivative is $(w\partial_\theta+w'/2)|D_t|^{-1}b$, in the sense of the derivative of order $m+1$ used below. Ambiguity at frequency zero in this expression is immaterial since multiplication by $(i\xi)^{m+1}$ gives an integrable symbol on the smooth data. This is the same half-plane selection as in (B14).

For any $m\ge1$, the real homogeneous term is $R_m=\partial_y T$ for a homogeneous harmonic $T$ of degree $m+1$. Its two Cauchy coefficients determine it. Let $S R_m$ denote the harmonic of degree $m+2$ obtained by replacing $(t+iy)^m$ by $(t+iy)^{m+2}$ with the same complex coefficient in the real-part representation. The imaginary degree $m+2$ in this model equals
$$
          -y(w\partial_\theta+w'/2)T + \gamma S R_m .           \tag{E2}
$$
The first term has the required source and zero trace, and the correct normal coefficient by the identity $(i\xi)^{m+1}/|\xi|=-(i\xi)^{m-1}|\xi|$ and harmonicity of $T$. For the second term the bottom coefficient is clear. Its normal coefficient follows from
$$
    \frac{\partial_t^{m+1}|D_t|(t^2 b)(0)}{(m+1)!}
        = \frac{m+2}{m}
                 \frac{\partial_t^{m-1}|D_t|b(0)}{(m-1)!}.
$$
Indeed in frequency variables transfer the two derivatives from the transform of $b$ onto $(i\xi)^{m+1}|\xi|$. The twice-differentiated factor gives $-(m+1)(m+2)(i\xi)^{m-1}|\xi|$ without a point mass at zero, and the multiplication by $t^2$ contributes the other minus sign. The ratio is exactly that for the derivative of the imaginary monomials of degree $m+2$ and $m$. Both normal derivatives of the positive data use $-|D_t|$. This proves (E2).

## 3. A missing scalar even with a variable phase

After the first real antisymmetric row is held fixed, any varying real term $R_m$ is symmetric. Write $t+iy=R_*e^{i(\tau+\pi/4)}$ and
$$
          R_m=f(\theta) R_*^m\cos(m\tau).
$$
Then $T=f R_*^{m+1}\sin((m+1)\tau+\pi/4)/(m+1)$. The odd part of $yT$ is $f R_*^{m+2}\sin((m+2)\tau)/(2(m+1))$, and $S R_m=-f R_*^{m+2}\sin((m+2)\tau)$. Hence upon division by a fixed nonzero constant the second antisymmetric row of (E2) is
$$
        \mathcal A f
          = w f' +\left(\frac{2-m}{6}w'
                          -\frac{m+1}{3}w\frac{p'}p\right) f .  \tag{E3}
$$
If $w$ has no zeros, put $h=p^{(m+1)/3}|w|^{(m-2)/6}$. The right side is $w h(f/h)'$. The precise range on smooth periodic functions consists of those $g$ with $\int_0^{2\pi} g/(wh)=0$. Necessity is integration of a periodic derivative; sufficiency follows by taking the primitive. Thus even a nonconstant nonvanishing speed of the phase and a nonuniform magnitude leave one deficiency. Its weight need not be constant.

For $m\ge3$ zeros of $w$ cannot give surjectivity on smooth data either. A point with $w=w'=0$ already kills every output there. Otherwise the zeros are all simple and finitely many on the circle. If $(m-2)/6$ is not integral, on a component between consecutive zeros prescribe a nonzero smooth function of one sign supported in its interior and zero elsewhere. Near either end a solution would have to be a constant times $h$, hence zero on that end since the nonintegral power of a simple zero is not smooth. On this interval integration of $g/(wh)$ is impossible. If $l=(m-2)/6$ is an integer, choose a datum starting with a nonzero term of degree $l$ at one simple zero. The triangular Taylor recurrence for (E3) forces the coefficients of $f$ below degree $l$ to vanish: its diagonal in degree $j$ is $w'(\theta_0)(j-l)$. The degree $l$ equation then cannot be met.

This is an obstruction to a proposed **first-order limiting matrix** only. In particular it does not apply to the mean of the quadratic boundary term $-h_1\partial_A e_1$ in **edge-circle-signal.md**, (D2)–(D5).
