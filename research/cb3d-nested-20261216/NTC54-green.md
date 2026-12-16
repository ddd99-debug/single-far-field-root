# NTC54-1. Positive transmission from the pure singularity to the wall by a two-point Green test

This is a single-body formula retaining the exact prescribed outgoing end. It also applies to either of the two actual bodies in a match. All notation $D_D,\mathscr P,\mathscr B_D,\Phi,Q_D,F,E,L_0,L_1,Z_D$ is from NFA53-1,2,5,6,8,10. Write $\alpha=1+t e^{i\theta}$, $n=e^{i\theta}$, $l=in$, $E_n=n^t\mathcal E n$, $E_l=l^t\mathcal E l$, where
\[
          \mathcal E=w_*(\rho\,Dw\,Dw^t\,d\rho dz)
\]
on the actual exterior meridian. We use densities off $t=0$, with angular mean denoted by brackets $\langle\cdot\rangle$ including the factor $1/(2\pi)$. The density convention is valid by NFA53-7 or the nonvanishing of the Jacobian on a distant cone and analyticity. Set
\[
 \begin{split}
 Z_*&=4\pi^2 Z_D-\mathscr P/t^3,\qquad
 C_D^*=\Phi(1)+\mathscr B_D+\int_{G_D}|\nabla |U-p||^2\,d^3X .
 \end{split}
\]
By NCM36-03, $C_D^*$ contains only the far terms and the true pressure term $-\frac12\int_{\partial D}(X\cdot\nu_D)|q_D|^2$. In particular no modulus energy is left in $C_D^*$. The whole extension $Q_D=D_D+\Phi-\mathscr P/t$ is continuous at the pole and its pole value is $C_D^*$ minus the modulus energy. This finite part is essential here.

Choose $2/5<a<1$, $b=1-a$ and $R>s>\max(1,\sup |w-1|)$. The parameters $R,s$ are target radii. Write $Q[t](\theta)=Q_D(1+t e^{i\theta})$, with $Q[0]$ denoting the pole value. We construct a nonnegative kernel $H(t,\theta)$, a radial coefficient $d_0(t)$, a nonnegative outer boundary density $\Pi_R(\theta)$ and constants $c,p_0>0$ below. In particular $d_0\le p_0$, and
\[
 A_n=p_0-d_0+aH\ge0,\qquad A_l=H\ge0,\qquad
 W=(1+a)H-d_0=A_n+A_l-p_0 .
\]
Then one has the absolutely convergent identity
\[
\begin{split}
 &Q[1](\pi)+cQ[s](0)
   +4\pi^2\int_0^R t\langle A_n E_n+A_l E_l\rangle\,dt
   + |F|\int_{(L_0\cup L_1)\cap\{t<R\}}
                [A_n(n\cdot E)^2+A_l(l\cdot E)^2]\,d\ell\\
 &=\langle\Pi_R Q[R]\rangle+p_0 C_D^*
      +p_0|F|\int_{(L_0\cup L_1)\cap\{t<R\}}(n\cdot E)^2\,d\ell
      +\int_0^R t\left\langle W Z_*+3H\mathscr P/t^3\right\rangle\,dt .
                                                                    \tag{1}
\end{split}
\]
Here $Q[1](\pi)$ is precisely the wall target, and $s$ and $R$ are beyond the entire target support of inverse points. Both the radial energy and the transverse energy on the left have nonnegative weights. There is a strictly positive weight of the finite part from the incident pole, going in the direction absent from the one-sided heat comparison. The signed inverse term $W Z_*$ still has no sign at finite radii.

## 1. The operator, Green function and first harmonic cancellation

Use
\[
             \mathcal L_a=\partial_t^2+\frac at\partial_t+
                                   \frac a{t^2}\partial_\theta^2
\]
with self-adjoint reference measure $t^a dt\,d\theta/(2\pi)$. This uses two positive directions of the real Hessian. The singular end $t=0$ has a nonzero Dirichlet weight. For integer $m\ge0$ put
\[
    \beta_m=\tfrac12(b+\sqrt{b^2+4am^2}),\quad
    g_m(t,u)=\frac{(t\wedge u)^{\beta_m}}{2\beta_m-b}
           \left[(t\vee u)^{b-\beta_m}
                 -R^{b-2\beta_m}(t\vee u)^{\beta_m}\right].
\]
The Fourier kernel $G_{u,\phi}=\sum_{m\in\mathbb Z} g_{|m|}(t,u)e^{im(\theta-\phi)}$ solves $-\mathcal L_a G=\delta_{u,\phi}$ in the reference measure. In fact the roots of the radial equation are $\beta_m,b-\beta_m$, the jump of $t^a g_m'$ at $u$ is $-1$, and its values vanish at both ends. The density of harmonic measure on the outer circle is $-R^a\partial_t G(R,\theta)$ and the coefficient of the constant pole value is $1-(u/R)^b$.

For detail on positivity, the series converges smoothly away from the source by radial separation for $t\ne u$ and by local elliptic regularity in the open annulus away from the source. Near $t=u$ the large positive-index coefficients equal
\[
  \frac{(tu)^{b/2}}{2\sqrt a\,m}
             e^{-\sqrt a\,m|\log(t/u)|}+O(m^{-2})
\]
uniformly on a sufficiently small closed radial neighborhood, from the explicit formula including the exponentially small term at $R$. The summed principal part is a positive multiple of $-\log|1-e^{-\sqrt a|\log(t/u)|+i(\theta-\phi)}|$. Thus the kernel tends to positive infinity at its source with logarithmic size. It tends uniformly to zero at both ends, so the minimum principle on punctured annuli gives positivity and hence the asserted outer density is nonnegative.

Use
\[
 K=G_{1,\pi}+cG_{s,0},\quad
 c=\frac{1-R^{-1-a}}{s^{-a}-sR^{-1-a}},\qquad
 p_0=1-R^{-b}+c(1-(s/R)^b),\qquad
 \Pi_R=-R^a\partial_t K(R,\cdot).
\]
Since $\beta_1=1$, the first angular harmonics cancel identically for $t<1$. For small $t$,
\[
                  K(t,\theta)=\frac{p_0}b t^b+O(t^{\beta_2})
                                                                    \tag{2}
\]
uniformly with any fixed number of $t\partial_t$ and $\partial_\theta$ derivatives. The inequality $\beta_2+a>2$ is equivalent to $a>2/5$ by $\beta_2(\beta_2+a-1)=4a$. Choose a sufficiently large $C$ so
\[
     m_0(t)=\max(0,p_0 t^b/b-Ct^{\beta_2})\le K(t,\theta)
\]
everywhere. For this take the bound in (2) first and increase $C$ until the positive support lies in that neighborhood. Set
\[
         H=t^{a-1}(K-m_0),\qquad d_0=t^a m_0' .
\]
Thus $d_0\le p_0$ a.e., $H=O(t^{a+\beta_2-1})$, and $p_0-d_0=O(t^{a+\beta_2-1})$ near zero. At the one corner of $m_0$ either derivative value can be used, with no effect even on the ray integrals.

## 2. Deriving the identity

Let $\mathcal R=2\pi|F|E E^t(\mathcal H^1|_{L_0}+\mathcal H^1|_{L_1})$, with planar area as reference, and let $\mathcal R_n,\mathcal R_l$ denote its two diagonal entries in the frame $n,l$. From the cofactor Hessian in NFA53-5 extended through the wall target by NFA53-8,
\[
 \begin{split}
 \mathcal L_a Q
  &=4\pi^2(E_l+a E_n)-(1+a) Z_*-3\mathscr P/t^3
                      +\mathcal R_l+a\mathcal R_n,\\
 \bar Q'(t)&=t(4\pi^2\overline E_n-\overline Z_*
                                         +\overline{\mathcal R}_n).
                                                                    \tag{3}
 \end{split}
\]
Indeed the trace-free angular term from the two cuts has zero diagonal in this frame. The cofactor of $D^2(-\mathscr P/t)$ has diagonal $\mathscr P/t^3,-2\mathscr P/t^3$. The second equation is the angular mean of $tQ_t+Q_{\theta\theta}=t^2 n^t(\operatorname{cof}D^2Q)n$.

Testing with $K$ and retaining the pole boundary term gives
\[
   \int t^a\langle K\mathcal L_a Q\rangle\,dt
      =-Q[1](\pi)-cQ[s](0)+\langle\Pi_R Q[R]\rangle+p_0 Q[0].
                                                                    \tag{4}
\]
The left side at this step is interpreted by cutoff at zero. Split $K=K-m_0+m_0$. In the $m_0$ term take the angular mean and integrate once in $t$. Its value is
\[
                   -\int_0^R d_0(t)\bar Q'(t)\,dt .
\]
The other term gives the integral of $H$ times the first equation of (3) against $t\,dt\,d\theta/(2\pi)$. Using the second equation of (3) for the $m_0$ term, the signed coefficient is $-W$ and the radial energy coefficient is $aH-d_0$. The finite part at the pole makes up this latter possible loss, because in the pure exterior
\[
          Q[0]=C_D^*-4\pi^2\int_0^R t\overline E_n\,dt .
\]
Indeed the last integral with its factor is the three-dimensional modulus energy, since $R$ exceeds the entire modulus range. Moving this term to the left gives $A_n$. Finally add the same explicit nonnegative $p_0\mathcal R_n$ integral to both sides. This proves (1).

## 3. Justification at the singularities

The signed $Z_*$ term is integrable in planar measure by the positive power of NFA53-8 near zero, and locally bounded elsewhere. The radial energy has finite total mass by the outgoing expansion as in NCM36-03. The transverse energy satisfies the crude bound
\[
   \int_{\{\eta<|s_D|<2\eta\}}\rho |Dw|^2d\rho dz=O(1/\eta)
                  \qquad(\eta\downarrow0),\quad s_D=w-1 .
\]
In fact $|s_D|+|Dw|\le C/\text{distance}$ outside a fixed physical ball, and $|s_D|>\eta$ bounds the physical radius by $C/\eta$. Since $H=O(t^{a+\beta_2-1})$ with exponent strictly greater than 1, a dyadic sum proves integrability of $H E_l$ and $H/t^3$ in planar measure at zero. The rays have finite length here, and $d_0$ stays bounded. The second equation of (3) shows $\bar Q'$ is integrable near zero. In particular the angular mean is absolutely continuous there, using continuity and local absolute continuity on punctured intervals.

At a nonzero target the semiconvexity in NFA53-8 shows the Hessian measure of $Q$ has absolute mass $O(r)$ on a ball of small radius $r$, locally uniformly. This follows by adding a fixed quadratic and integrating the bounded gradient of a convex function against a cutoff of gradient $O(1/r)$, then using positivity to bound each entry by the trace. The same bound applies to $\mathcal E$ by the Hessian formula and bounded signed part there. Hence the logarithmic kernels in (1) and (4) are integrable even at the wall point. The identity with Green functions can be obtained on compact interior annuli by averaging each source over a smooth compact probability approaching the point. The corresponding kernels converge off the point and have uniformly integrable logarithmic singularities against these measures by the same mass bound, so one can pass to the limit.

For precision at zero, multiply $K$ by a radial cutoff rising smoothly from 0 to 1 on $\epsilon<t<2\epsilon$ with derivatives bounded by $C_j\epsilon^{-j}$. In the integration by parts putting $\mathcal L_a$ on the kernel, the end contributions there have bounded total variation by (2). With $Q$ replaced by its pole value they give $p_0 Q[0]$ by the flux of the radial term in (2); continuity suffices for the limit. An outer cutoff at $R$ analogously gives $\langle\Pi_R Q[R]\rangle$. In transferring the derivatives back on the $m_0$ portion, the extra term from the inner cutoff is bounded by $C\int_\epsilon^{2\epsilon}|\bar Q'|\,dt$ and tends to zero. Piecewise smooth $m_0$ is admissible for this single integration by parts by approximation or splitting at its corner. All displayed terms of the final formula are absolutely convergent.

The mixed R998 experiment does not give the same representation with that finite compensation. By NFA53-7 the signed average at its actual action pole leaves a nonzero cubic excess, and the radial energy has infinite mass there. The separate compensated terms on the right of (1) then cannot be split in this way. In the pure problem the construction really uses the outgoing condition; no additional illumination or artificial continuation has entered.