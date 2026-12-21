# A positive family with independent moment directions

## JE1. The leading two-variable control

In (JD.10) the ratio $\mu$ has the expansion
$$
 \mu=\mu_0+\mu_2s^2+O(s^3),\qquad
    2\mu_2=-\tfrac16(\mu_0''+2c_1'\mu_0'/c_1).                   \tag{JE.1}
$$
Indeed the relative-two term of the increasing derivative of the target is $-(b^2+Y)c/6$ after factoring off $s$, with zero fourth sine as in L2. The leading derivative is $2cs$. This gives (JE.1). In particular $\mu_2$ is nonzero at the two zeros of $\mu_0'$.

Use tensor entries
$$
          T_{ss}=X(t,\theta),\qquad
          T_{\theta\theta}=D(t),\qquad
          T_{s\theta}=s U(t,\theta),\qquad t=s/\delta ,
$$
with $X$ even, $U$ odd and $D$ independent of angle. Then the leading part of $-\mathcal R/c_1$ in scaled variables is
$$
 \mathcal R_0=
 (3+t\partial_t)(2\mu_2 X+\mu_0' U)
                       +(\mu_0''+2c_1'\mu_0'/c_1)D .             \tag{JE.2}
$$
To see this, the radial component in the divergence in (JD.10) has the factor $s^3(2\mu_2 X+\mu_0'U)$ times $4c_1^2$ at first order, and the angular component has $4c_1^2 s^2 D\mu_0'$. Terms with the other occurrence of $sU$ in the angular component cost two further powers. The error from these expansions and from $r\ge3$ in JD4 is $O(\delta)$ on any fixed $t$ interval in fixed norms with finite angular losses. This applies also on bounded complexified parameter neighborhoods where the slow amplitude formulas below are analytic.

For every moment required of $B$ in JB1 define the normalized outputs
$$
    \mathfrak m_{ik}=\int t^{-i}(\log t)^k\mathcal R(t,\theta)\,dt ,
                         \qquad i\ge-1.                           \tag{JE.3}
$$
Conversion to the actual $s$ moments uses $u_i$ and the triangular binomial rule of LM1. In scaled equations its matrix and inverse cost powers of $1+|\log\delta|$. For a test $w=t^{-i}(\log t)^k$, integration by parts gives
$$
 \int w (3+t\partial_t)X\,dt=
 (i+2)\int wX\,dt-k\int t^{-i}(\log t)^{k-1}X\,dt .              \tag{JE.4}
$$
The diagonal $i+2$ is positive for the whole range. Thus if $X$ and $U$ can vary independently on a compact inner interval, the moments of $-c_1\mathcal R_0$ are onto. Indeed prescribe the moments by the triangular inversion and the K2 duals. For the coefficient $2\mu_2 X+\mu_0' U$ use a real even scalar parameter function $V$ with
$$
       X-X_0=\frac{2\mu_2}{4\mu_2^2+(\mu_0')^2}V,\qquad
       U=\frac{\mu_0'}{4\mu_2^2+(\mu_0')^2}V .                   \tag{JE.5}
$$
This gives the required parity and a fixed inverse on a small angular strip by (JE.1). Take $V$ to be a sum of the radial duals, with the corresponding finite list of even angle functions as parameters.

## JE2. Vanishing base moments with a positive tensor

A zero base for (JE.3) at leading order must permit both signs of all the variations in JE1. The presence of index $-1$ makes this a nontrivial positivity question. We give an explicit choice.

First on $1<t<\infty$ take $X_\infty=t^{-5/2}\chi(t)$ where $\chi$ increases smoothly from zero at one to one at two, flat at both ends of the transition. Use, for instance, the ordinary quotient of the two positive flat functions $e^{-1/(t-1)}$ and $e^{-1/(2-t)}$ on $(1,2)$, namely the first divided by their sum. Let
$$
                D_\infty=(3+t\partial_t)X_\infty/6 .
$$
Both functions are positive for $t>1$, with smooth square roots flat at one. The latter follows directly near one by factoring $e^{-1/(t-1)}$ times smooth positive factors and at most a fixed power of $(t-1)^{-1}$ in the square roots. The condition (JE.1) makes (JE.2) identically zero for these functions with $U=0$. Every needed moment including $i=-1$ is absolutely integrable even with the log powers. Cut both functions off with the same smooth square cutoff equal to one through a large radius $R$ and zero by $2R$, a fixed function of $t/R$ at the transition. The moment errors tend to zero as $R\to\infty$, including the derivative term by (JE.4) or direct differentiation.

Now correct $D$ alone on a fixed open interior interval, say $3<t<4$, by the finite radial duals to impose all the moment equalities
$$
      \int w\,D =\tfrac16\int w(3+t\partial_t)X_0
$$
exactly for the compactly supported $X_0$. The corrections are arbitrarily small through any fixed derivative orders for large $R$, since the duals are fixed. Thus $D$ stays positive on the interior of support, with smooth square root. By (JE.1) these are the required zero moments at the base. Keep $R$ and the profiles fixed for the finite grade. The signs in (JE.1) are responsible for this cancellation. A purely signed, nonpositive tensor could not serve as the quadratic amplitude tensor.

## JE3. Realization by the four waves

The tensor above is realized exactly by the Hessians in JD3 for sufficiently small parameters. For the two coordinate covectors the Hessian of the positive homogeneous norm $\sigma$ has kernel the corresponding coordinate direction and is strictly positive in the other direction. Thus the first two carriers give independent diagonal entries, with smooth positive multipliers. At $s=0$ the other two Hessians have opposite nonzero mixed entries, and these signs and margins persist for small $s$. On an interval compactly inside $t>1$ take a small smooth square bump positive over all supports of the dual controls in (JE.5). Split it between the two mixed directions with positive coefficients cancelling their mixed entries. More explicitly, write the entries as $h_+,h_-$ with opposite signs and use weights equal to the bump divided by $|h_+|,|h_-|$, respectively. On the real baseline $|h_\pm|$ means its fixed sign times $h_\pm$, with the same holomorphic formulas on the strip. Change the weights by adding $sU/(2h_\pm)$ on the compact interior supports. The combined off-diagonal entry is $sU$. Subtract their diagonal contributions from the required $X,D$ and fill the remaining strictly positive interior diagonal entries by the two coordinate waves. Their amplitudes are the positive square roots of the resulting weights. Off the changed supports take the known smooth roots times the corresponding smooth metric factors. In the mixed directions use the original smooth bump root there as well. The parity under $\theta\mapsto-\theta$ interchanges the two mixed weights and preserves the diagonal ones by (JD.4).

All operations are analytic on a fixed small complex neighborhood of the control amplitudes at the chosen grade, with fixed scaled radial derivative bounds and finite angular losses. This follows from the strict interior margins on the supports of changes and the explicit roots off them. In particular (JE.2)–(JE.5) give an invertible linear leading system for the moments, with errors $O(\delta)$ before angular losses, while the tensor comes entirely from the single real height (JD.3).
