# NST29. The analytic map predicting the new angle, or the price of replacement

Use the same marked law as N215 with $m=Ln$, $v=\log m$, and both projections $X,Y$ through the first joint stop. Continue $X$ to its own contact with $K_m$ if it has not yet contacted, which requires no label after the joint stop. The full $X$ terminal angle is $\theta_X$. The event $D=\{|Y_*|\le1\}$ and auxiliary completed unit angle $\zeta$ of $Y$ have the meaning of N215. Write
\[
 {\cal R}=D\cap\{\text{at least one marked high over }X_m\},\qquad
       Z=\Phi_m^{-1},\quad B(W)=\tanh(\pi W/(4a_0)),
                   \quad a_0=2/k,\quad c_0=B'(0).
\]
Thus $\mathcal R$ is measured using the **joint** loss and a high over the later $X$ projection. It is not defined by a new high over $Y_*$. If $Y$ has contacted before $X$, even a high at $X_m$ coming from a return of the original label is included in $\mathcal R$.

There is a single analytic map $P_m$ of the exterior of $K_m$ into the unit disk with unimodular boundary values almost everywhere on the no-high set. It is constructed below from the whole marked contact. There is an $\mathcal F$-measurable unit constant $\lambda$ depending on the starting history and chosen mark. On an initial event $A$ of probability tending to one the following actual coupling holds, with some $c>0$,
\[
 \boxed{\displaystyle
     \mathbb E_*\mathbf1_{A\cap D}
          |\zeta-\lambda P_m(X_m)|^2
        \le C v\,\mathbb P_*(A\cap{\cal R})+O(m^{-c}).}              \tag{1}
\]
Here $P_m(X_m)$ means the boundary value on the $X$ disk. One may include any further $\mathcal F$-measurable restriction in $A$ with the same constants and no division by its mass. For example, if $\mathbb P_*(A\cap{\cal R})=o(\alpha_m/v^2)$, this predicts $\zeta$ to unscaled $o_{\Pr}(1)$ accuracy even on the true new-high events of N215 of mass comparable with $\alpha_m/v$ inside $A$. If the prediction has a nonvanishing mean squared error there, then $\mathcal R$ must have mass at least a fixed multiple of $\alpha_m/v^2$. This conclusion alone gives no simultaneous high at the joint stop.

## 1. The angular function

Define on the exterior and within the enlarged strip
\[
             L(y)=\log\frac{mB(y/m)}{c_0 y\,Z(y)} .                  \tag{2}
\]
Its real part is unambiguous. Use the logarithm of the numerator quotient $mB(y/m)/(c_0 y)$ continuous from zero within $|\Im(y/m)|\le a_0+\eta<2a_0$ and lift $-\log Z(y)$ continuously along each marked path. Then for $|y|\le1$,
\[
       \Re L(y)=g_m(y)+O(m^{-2}),\qquad
       e^{-i\Im L(y)}=Z(y)/|Z(y)|+O(m^{-2}).
\]
For $|y|>1$ in this strip, $0\le\Re L(y)\le C v$ at all large $m$. Indeed $|B(W)|\asymp\min(1,|W|)$ uniformly on the strip, and $g_m(y)=s_m+\log|y|+O(\ell_m/|y|)$ there. The lower bound uses $s_m\to\infty$. On the whole enlarged strip in the exterior we have $-C\le\Re L\le Cv$, using $0\le g_m(y)\le s_m+O(1)$ on the small disk.

At each angular contact on the $X$ disk with a unique high $y$ lying in this enlarged strip, set $V(\theta_X)=\Re L(y)$. Set $V=0$ otherwise. Let $\mathcal V(x)$ be holomorphic on the exterior including infinity, with real part the Poisson extension of $V$ and $\Im{\cal V}(\infty)=0$. Define
\[
        P_m(x)=e^{-{\cal V}(x)},\qquad
        \lambda=\exp[-i\Im\{L(Y_n)-{\cal V}(X_n)\}].
\]
The nonnegative boundary function is positive on a positive-measure set by NDT28-phase, hence $|P_m|<1$. In fact $-\log P_m(\infty)\sim\alpha_m v$ by the bank law and the whole count estimate. To see this, on any fixed compact bank window $\Re L=v+s_m+O(1)$, the complement of growing windows has vanishing relative high mass, $s_m=o(v)$ and the multiplicity excess is power small.

## 2. Martingale comparison including the rare loss

Take $A$ to require the starting $Y_n/m$ to lie in a smaller horizontal and vertical rectangle as in NST29-unwrapped. In particular $\Pr_*(A)\to1$. Stop the two-coordinate motion additionally on first reaching the boundary $|\Im(Y/m)|=a_0+\eta$ or $|\Re(Y/m)|=c_\eta m$ of the larger rectangle, with the same strict margins in the horizontal and vertical bands as in NST29-hazard. Such an escape on $A$ costs $O(e^{-c'm})$ by the smooth cutoff, the occupation bound and the subharmonic vertical rectangle comparison of NST29-moments §1. Without that escape, after the joint stop keep $Y$ frozen and run $X$ to its own contact. On escape stop the martingale entirely. Up to this augmented terminal time consider
\[
                 U={\cal V}(X)-L(Y).
\]
It is a continuous conformal local martingale with real part uniformly bounded by $Cv$ at each fixed $m$, since both projections follow the marked holomorphic edge until the joint stop and $Y$ is constant afterwards. Equivalently, its two real coordinates have equal bracket and zero cross bracket. The real martingale is bounded, and the increment of the imaginary martingale is square integrable by the clock identity and localization. Limits of the analytic uniformizations at a contacted coordinate are angular limits along the Brownian path. The continuous argument of $Z(Y)$ at a $Y$ hit is well defined since the lifted disk path has a nonzero terminal value. A simultaneous stop uses the same limits.

At a nonescaped endpoint on $D^c$, $X$ contacts first. The tracked $Y_*$ is a high and is in the defining strip, hence $\Re U_{\rm end}=0$ unless the high is nonunique. The excess error probability is power small even after selection at $n$. Indeed the $X$ continuation from its original start has its ordinary terminal law before weighting by the high count at $n$. The excess of that count above one has power-small expectation by NFA28-gap. Apply the same bound at $m$ to the unweighted terminal law and divide by $\alpha_n$. At an endpoint on $D$, $|\Re L(Y_*)|\le g_m(Y_*)+O(m^{-2})$. Its mean on $D$ is power small by N215 §1. On $D\setminus{\cal R}$ the real part of $\mathcal V$ at the full $X$ contact is zero. Consequently for $j=1,2$ we have
\[
 M_j=\mathbb E_*\mathbf1_A|\Re U_{\rm end}|^j
                 \le C v^j \mathbb P_*(A\cap{\cal R})+O(m^{-c}).    \tag{3}
\]
Here the estimate for the squared low error uses $g_m\le Cv$ on $|y|\le1$. Any further initial restriction in $A$ preserves the inequalities.

The clock identity and the martingale maximal inequality give
\[
 \mathbb E_*\mathbf1_A\sup_t|U_t-U_{\rm start}|^2\le C M_2.          \tag{4}
\]
For the angle use the stronger weak bound
\[
 \mathbb P_*(A,\sup_t|\Im(U_t-U_{\rm start})|>q)\le C M_1/q
                                      \quad(q>0).                  \tag{5}
\]
Indeed the real martingale exceeds $q$ in absolute value with probability at most $M_1/q$ on $A$ by conditional maximal bounds. Exclude starts already beyond $q$. Stop at its first meeting with either $\pm q$. The stopped real value has second moment on the remaining initial event bounded by $q M_1$ by optional sampling of its absolute value. Equality of clocks and the maximal inequality for the imaginary increment now prove (5). Integrating the tail of the squared increment truncated at 4 gives an upper bound $C M_1$ for the corresponding expected squared phase difference.

On $D$ the completed angular error has
\[
   \mathbb E_*\mathbf1_D \left|\zeta-\frac{Z(Y_*)}{|Z(Y_*)|}\right|^2
            \le 2\,\mathbb E_*\mathbf1_D\,g_m(Y_*)=O(m^{-c}).
\]
This follows from the conditional mean $Z(Y_*)$ of the completed unit angle by the disk Poisson law. On $A\cap(D\setminus{\cal R})$ away from escape, $P_m(X_m)$ is unimodular. By (2) and the phase form of (5), the predicted angle $\lambda P_m(X_m)$ differs from $Z(Y_*)/|Z(Y_*)|$ in squared mean by at most $C M_1+O(m^{-c})$ on this event. Bound the remaining angle difference on $\mathcal R$ or escape trivially by 2. This proves (1).

The map controls the unit angle, with an unwrapped path estimate (4) as well. There is no derivative estimate allowing replacement of that angle inside an arbitrarily high-frequency physical pressure test, and $\lambda$ depends on initial data. The map was constructed from the actual terminal incidence only for the proof. No auxiliary wave was added.