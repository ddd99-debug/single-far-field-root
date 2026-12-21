# Three radial profiles for all angular frequencies

## Y7. The flat moment table

The two same-face kernels together give, in the variables $t=(s-R)/K$, $y=q/K$, the direct coefficient $K^{-1}a(t,y)\,dt\,dy$, where
$$
   a(t,y)=\pi^{-1}(t^2+y^2)^{-3/2},\qquad
   m_k(t)=\int_{\mathbb R} a(t,y)e^{iky}\,dy,\qquad k\ge0.          \tag{Y.16}
$$
Use $\langle k\rangle=1+k$ in the rest of this chapter. Write $v=s/R=1+\tau t$ and
$$
          W_\tau(t)=
          \exp[-4\tau^{-2}(\sqrt v+1/\sqrt v-2)]\quad(v>0),
$$
extended by zero to $v\le0$. At $\tau=0$ use $e^{-t^2}$. We claim that for all sufficiently small $\tau>0$, $d_{\max}>0$, there are real profiles $\phi_j(t,k)$, $j=0,1,2$, vanishing at $t=0$ and with
$$
                           \int\phi_j(t,k)\,dt=0                   \tag{Y.17}
$$
such that
$$
 \begin{split}
 \langle k\rangle^{-1}\int e^{-dkt}m_k(t)\phi_j(t,k)\,dt &= {\bf1}_{j=0},\\
 \int e^{-dkt}(t+\tau t^2/2)m_k(t)\phi_j(t,k)\,dt &= {\bf1}_{j=1},\\
 -\frac{\langle k\rangle}{k}\int e^{-dkt}\partial_k m_k(t)
                                           \phi_j(t,k)\,dt &= {\bf1}_{j=2}.
 \end{split}                                                       \tag{Y.18}
$$
At $k=0$ the last line means the continuous limit. The first line uses symmetric principal value. The profiles are combinations of $t^p W_\tau$ for $p=1,2,4,6$, with coefficients bounded by $C\langle k\rangle^{\min(p,4)}$.

To prove this, first take $d=\tau=0$ and as column basis take $t^p W_0$, $p=1,2,4$, each with a multiple of $t^6 W_0$ subtracted to give zero mean, multiplied by $\langle k\rangle^p$. The odd column supplies the nonzero second entry and is zero in the other rows. For the even columns, with $x=t^2$ the weights in (Y.16) and the negative $k$ derivative divided by $k$ are positive multiples of
$$
            f(x)=\int_0^\infty e^{-x z-k^2/(4z)}\,dz,\qquad
            g(x)=\int_0^\infty e^{-x z-k^2/(4z)}\,\frac{dz}{z}.
$$
This follows by integrating the Gaussian representation of $(t^2+y^2)^{-3/2}$. For $k=0$ subtract $g(1)$ in the second weight before taking the limit; this is allowed by zero mean. The function $f$ is strictly decreasing and $g'/f'$ is strictly increasing as a function of $x$. Indeed it is the reciprocal of the mean of $z$ under density proportional to $e^{-x z-k^2/(4z)}$, whose derivative is minus its strictly positive variance. Hence the evaluation determinant of $1,f,g$ at three distinct increasing positive arguments is nonzero with constant sign. Pairing these three functions against $x,x^2,x^3$ with the Gaussian measure transferred from the real line gives a nonsingular matrix. Expand the determinant and symmetrize the three integration variables to obtain the integral of the two evaluation determinants on ordered triples; the other determinant is a positive product of powers and the Vandermonde. All products in this calculation are integrable, also at zero. The zero-mean constraint therefore leaves the required invertible two by two matrix.

At large $k$ rescale $t=x/k$ in the integrals. We have $m_k(t)=k^2 m_1(kt)$ and $\partial_k m_k(t)=k (\partial_\eta m_\eta)(kt)|_{\eta=1}$. The limiting columns use $x^p$ instead of the zero-mean polynomials because the subtractions at degree six disappear. Again the odd moment is positive. For the even pair the ratio $g/f$ at $k=1$ is strictly increasing in the squared argument: it is the expectation of $1/z$ under the same measure, with strictly positive derivative by the strict covariance sign. The two-column determinant is thus again nonzero. This proves the uniform inverse bound at $d=\tau=0$.

For the continuity on the compactified parameter set take the same scaled columns with $W_\tau$ and their own zero-mean subtractions. The subtraction coefficients before scaling are bounded and converge. Indeed $W_\tau$ has uniformly rapid decay with all fixed polynomial weights, also with fixed powers of $1/v$. For $|t|\ge1$ it is bounded by $C e^{-c\sqrt{|t|}}$ uniformly by the formula in $v$, absorbing the powers after reducing $c$. Near zero the columns are uniformly smooth. The Gaussian formulas bound $m_k$ by $C|t|^{-2} e^{-c k|t|}$ and the second weight $g$ for $k>0$ by
$$
                 C(1+|\log(k|t|)|)e^{-c k|t|}.
$$
For the latter split the $z$ integral at $1/t^2$ and $k^2$ when $k|t|$ is small, and otherwise extract the exponential by the inequality between the arithmetic and geometric means before scaling. The first bound also holds for $\partial_t^l m_k$ with a factor $C_l |t|^{-l}$ after reducing $c$. At $k\downarrow0$, subtract $g(1)$ as before. Then $|g(t^2)-g(1)|\le 2|\log|t||$ by differentiating under the integral. The additional term with $(e^{-d k t}-1)g(t^2)$ goes to zero in the pairing by the displayed bound. For the first line near $t=0$ subtract the odd linear term with an even cutoff. At large $k$ the same subtraction works in $x=kt$ variables. These estimates give continuity and dominated passage to all the limits above, taking $d_{\max}$ sufficiently small. Compactness gives (Y.18) with the claimed coefficient estimates.

## Y8. Actual global controls

Use a parameter $d$ for which the current shifted charts exist. The shape variable for a circle is a triple $a=(a_0,a_1,a_2)$ of real even $L^2(S^1)$ functions. On the entire positive reference use the following added scalar in V1:
$$
   \sum_{j=0}^2\sum_{l\in\mathbb Z} a_{j,l}\,
       \frac{\phi_j((s-R)/K,K|l|)}{s/R}
              \,T_l\, e^{-d|l|s}\,\mathcal B_R(s),\qquad s=U_* .    \tag{Y.19}
$$
Here $T_l$ is (V.1), equal to $e^{il\theta-|l|\sigma(s)}$ on the collar. The divisor $s/R$ cancels the leading radial size of the physical pressure at the source in (Y.5) divided by $2R$. The velocity is zero on the buried arm before the three-control retuning. Its Taylor coefficients at the seam are all zero. For a finite ordered list of decreasing radii take
$$
 \mathcal B_R(s)=
   \prod_{R'>R}\left(\frac{1-s/R'}{1-R/R'}\right)^{16}
   \prod_{R'<R}\left(\frac{1-R'/s}{1-R'/R}\right)^{16}.             \tag{Y.20}
$$
The products run over the other readings. Thus no point on any reading moves in these directions. When a new smallest $R$ is inserted, its multiplier on the scale $s=R v$ differs from one by $O(R|v-1|)$ times a fixed polynomial in $v$; constants can depend on all earlier circles. For an earlier profile the additional multiplier tends to one with all its effects in real smooth norms, by the flatness at zero. We only need these assertions one insertion at a time.

At fixed $R,\tau,d>0$ formula (Y.19) gives a bounded map from the three real $L^2$ spaces to **every fixed real smooth norm**, with bounds at most polynomial in $1/R$ as $R$ decreases for this insertion, with the earlier list fixed. Indeed each derivative costs only fixed powers of $1/R$, $1/s$ and $1+|l|$ on the collar, with $e^{-d |l|s}$ and the rapid weight in $v$ still available. Use $s=Rv$ to sum the weighted series. On the rest of the reference $s$ is bounded away from zero and $T_l$ is smooth with fixed derivative costs polynomial in $1+|l|$ since its base has modulus at most one even at the poles. At fixed list the high-frequency tail in each real norm is bounded by $C\exp(-c M^{1/3})\|a\|_2$ beyond $|l|=M$, by minimizing $c_R/\sqrt s+d|l|s$. Constants in this last statement can depend on all radii. In shifted real charts at any parameter $d'<d$ the required fixed derivatives have bounds polynomial also in $(d-d')^{-1}$ by the same estimates with $d-d'$ replacing $d$. The multiplier (Y.20) has harmless fixed powers in these estimates.

## Y9. Complex graph convergence norm

The same direction is analytic on the open positive arm and on a uniform smaller disk of type (NC1) in the **reference** positive variable $u$, at real angles. The complex norm we keep consists of the supremum divided by $|u|^2$ on this disk, also summed absolutely over the angular terms, and fixed complex neighborhoods of the remaining compact part as in V3. Here and below fix a short positive lower bound for $d$, independent of the number of future circles.

Indeed near the seam $s=U_*$ differs from $u$ by an exponentially flat term with the same derivative bounds in the sector of V. The logarithm of $R_*/R_c$ is exponentially flat as well. Thus on $\Re u>D|u|^2$ near zero with $D$ fixed sufficiently large,
$$
 \Re s\ge \tfrac12\Re u,\qquad
              |T_l e^{-d|l| s}|\le e^{-c|l|\,|u|^2}
$$
for real angular arguments. The real parts of $\sqrt v,1/\sqrt v$ are bounded below by fixed multiples of their moduli. Consequently every fixed power of $v$ and its reciprocal, including the powers of $t$ in (Y.19), can be used with the rapid decay at both ends, for constants depending on $\tau$. Summing first over $l$ costs fixed powers of $|u|^{-1}$, absorbed by this decay with polynomial factors in $1/R$. On the remaining compact open arm take small fixed complex neighborhoods with $\Re s>c_1>0$, and with the modulus of the base in $T_l$ at most $\exp(d_{\min} c_1/2)$ by continuity, where $d_{\min}$ is the indicated positive lower bound. This proves the complex norm estimate, again polynomial in $1/R$.

In taking sums of these directions we keep their total change small in that norm. All previous positive corrections of V can still be used on their smaller common complex regions. On the actual graph the difference of the new physical positive-coordinate parameter from $u$ is exponentially flat owing to the factor $\ell$ of V1, since the total scalar remains bounded. The derivative of this difference is exponentially flat on a smaller disk by Cauchy's estimate on disks of radius $c|u|^2$. On $\Re u>D'|u|^2$ with $D'$ sufficiently larger, those small disks are available, so the contraction for the inverse parameter in V3 still applies. This verifies (NC1) for the actual graph; in this argument its angular variable need only be real. The same complex norm gives analyticity at every open positive point. For example on a fixed compact subinterval of the disk away from zero, the angular exponential decay just proved supplies ordinary analytic angular neighborhoods as well. In fact on any such compact set one can bound the sum of the suprema with a sufficiently small common angular strip, by reserving half the angular damping in the displayed bound. In the construction the summable complex allowances include this half-damping version of the estimate. No finite angular cutoffs of the old readings have to be imposed on the physical problem.
