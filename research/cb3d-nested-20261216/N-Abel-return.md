# N327. A bounded anchor and its limiting opposite trace at the same axial access

Use the weighted cosine of N325. Take a cleared straight approach to $a_*$ as in that note and normalize by $a=a_*+v x$, $t=a_*+v y$, $0<x<y\le T$, $|v|=1$. It suffices that at every sufficiently late position on the ray **one** of the actual roots stay in a fixed compact part of $D$ (the index can vary). Keep the finite collar hypothesis of N323. In this note $Y(x,y)$ denotes the actual weighted cosine in these coordinates with a fixed nonzero constant removed so that the weight is $\sqrt{y-x}$. Use both real radiation entries. Then for a bounded analytic trace $F_T(x)=Y(x,T)$ on the ray,
\[
 \Gamma_T(y)=\lim_{x\downarrow0}(Y(x,y)-F_T(x))
\]
exists on $0<y\le T$. If $\lim_{y\downarrow0}\Gamma_T(y)=g$ exists, then
\[
                            F_T(x)\longrightarrow -g .              \tag{1}
\]
In particular in the normalization with the remote anchor the common $F$ has a limit as well. No boundary values at any other access to the same point are used.

## 1. Bounds and the regular axis condition

N325 §1 works with one compact root since at every instant it bounds the primitive for both components. Hence $F_T$ is bounded and $\Gamma_T$ exists. In fact $F_T$ is bounded on a small sector around the ray. On a disk of sufficiently small fixed relative radius about any sufficiently small positive $x$, at least one root still lies in a larger fixed compact subset of $D$ at every point. Indeed the monic coefficients of the opposite disk values are uniformly bounded on larger disks by clearance. Use Cauchy and continuity of the unordered roots on bounded coefficient sets, taking the radius fraction sufficiently small. Transport the derivative estimate to these disks by the same integration over paths of length $O(x)$. The change to the fixed anchor $T$ uses a bounded compact path, with fixed turn. In particular $|F_T'(x)|\le C/x$.

In these coordinates $Y_{xy}=(1/(4(y-x)^2)+v^2 h^2)Y$ with $h=k/2$. Let $f(s)$ be the regular unweighted diagonal cosine along $0<s\le T$. For $0<x<y\le T$,
\[
 Y(x,y)=\frac{\sqrt{y-x}}\pi
    \int_x^y\frac{ f(s)\cos(k v\sqrt{(s-x)(y-s)})}
                         {\sqrt{(s-x)(y-s)}}\,ds .                   \tag{2}
\]
This is the analytic regular-axis formula N86, now integrated on the straight segment. For the cosine part alone the needed regularity is NRS-8. Use the local even recurrence first, then continue along the compact subinterval in $D$ on that determination. The data of (2) need not be uniformly bounded at 0.

We claim $f(x)=O(x^{-1/2})$. Put $g_1(s)=f(s)/\sqrt{T-s}$ and $G(x)=\pi F_T(x)/\sqrt{T-x}$. At $y=T$ the kernel in (2) is the upper Abel kernel times $1+(s-x)b(x,s)$ with $b$ smooth on the closed triangle. Apply the upper Abel integral once more. For $x>0$, changing the order gives
\[
 \int_x^T\frac{G(u)}{\sqrt{u-x}}\,du
    =\pi\int_x^T g_1(s)\,ds+\int_x^T (s-x)b_1(x,s)g_1(s)\,ds
\]
with smooth bounded $b_1$ by scaling the intervening interval to $[0,1]$. The left derivative is $O(x^{-1/2})$ near 0 since $G$ is regular at $T$, $G'(u)=O(1/u)$ near zero, and $\int_x^T (u-x)^{-1/2}du/u\le\pi/\sqrt x$. Thus
$|g_1(x)|\le C x^{-1/2}+C\int_x^{T/2}|g_1(s)|ds$ near zero, absorbing the integrable fixed upper end. Backward Gronwall proves the claim. Consequently
\[
        |Y(x,y)|\le C\sqrt{(y-x)/x}\qquad(0<x<y\le 2x,\ y\ \text{small}).
                                                                    \tag{3}
\]
This estimate excludes the singular logarithmic branch of the scaled equation.

## 2. A limiting problem on the quadrant $0<s<t$

Take any sequence $\delta\downarrow0$. Pass to a normal limit $F_T(\delta s)\to F_0(s)$ near the positive real axis, bounded on it. Compact tests and integration of the mixed equation give
\[
 Y(x,y)=F_T(x)+\Gamma_T(y)-
     \int_0^x\!\int_y^T
       \left(\frac1{4(z-u)^2}+v^2 h^2\right)Y(u,z)\,dz\,du.          \tag{4}
\]
The identity first uses $y>0$ fixed and the bounded anchor, so the lower limit is legitimate. For $x/y\le\theta<1$ this gives a uniform bound depending on $\theta$ if $\Gamma_T$ has limit $g$. In fact the absolute coefficient integral over the rectangle is bounded by $\frac14\log(1/(1-\theta))+h^2 T^2$, and iterated integrals are bounded by its powers divided by a factorial by ordering just one variable. On each individual rectangle the boundedness needed before iteration holds from the compact estimates and $y>0$.

Rescale (4). On fixed $0<s<t$, $Y(\delta s,\delta t)$ tends to the unique bounded-on-each-such-rectangle solution of
\[
       Y_0(s,t)=f_0(s)-\frac14\int_0^s\int_t^\infty
                        \frac{Y_0(u,z)}{(z-u)^2}\,dz\,du,\qquad
                         f_0=F_0+g .                               \tag{5}
\]
Indeed the constant-potential part contributes $O(\delta)$ on each rectangle, and the ordered series with only the singular kernel passes term by term by domination, with uniformly summable tails. By (3), $Y_0(s,t)=O_s(\sqrt{t-s})$ as $t\downarrow s$.

## 3. Exact inversion of the logarithmic coefficient

For $0<z\le1$ put
\[
 P(z)=\frac{\sqrt z}{\pi}\int_0^1
          \frac{du}{\sqrt{u(1-u)(1-(1-z)u)}} .
\]
Then $P(1)=1$ and $(1-z)P''-P'+P/(4z^2)=0$. This follows by expanding the integral at $z=1$, using the coefficients $[\binom{2n}{n}/4^n]^2$ before multiplication by $\sqrt z$, and then continuation. Hence the solution of (5) with unit step input at $b$ is zero for $s<b$ and $P((t-s)/(t-b))$ for $s\ge b$: differentiate and integrate from $s=b$ and $t=\infty$. For a smooth input with a limit at zero use the superposition of steps, integrating by parts. For the bounded locally analytic $f_0$ here, truncate it first to be constant near zero and use the ordered series to pass to the limit. This gives
\[
 Y_0(s,t)= f_0(s)P((t-s)/t)
  +\int_0^s [f_0(s)-f_0(b)]\,
                    \partial_b P((t-s)/(t-b))\,db .
\]
The coefficient of $\sqrt z\log(1/z)$ in $P$ at zero is $1/\pi$. The coefficient of $z^{-1/2}\log(1/z)$ in $P'$ is $1/(2\pi)$ and $|P'|\le C z^{-1/2}(1+|\log z|)$. To verify, compare the integral on $1-u\le1/2$ to $\int_0^{1/2} dr/\sqrt{r(r+z)}=\log(1/z)+O(1)$, with bounded error by the factor $1+O(r)$ in the integrand. The derivative of the integral is $O(1/z)$ by the same endpoint bound with an extra $1/(r+z)$. The rest is regular.

Divide by $\sqrt{t-s}\log(1/(t-s))$ and pass to the diagonal. The difference in brackets has a first order zero at $b=s$ and the differentiated kernel after division is bounded by $C_s (s-b)^{-3/2}$. Thus (3) forces
\[
       \frac{f_0(s)}{\sqrt{s}}+
       \frac12\int_0^s\frac{f_0(s)-f_0(b)}{(s-b)^{3/2}}\,db=0 .
\]
This is the derivative of $\int_0^s f_0(b)/\sqrt{s-b}\,db$, by subtracting $f_0(s)$ before differentiation. The integral tends to zero at 0, so it vanishes identically. Applying the Abel integral again gives $\pi\int_0^s f_0=0$ and $f_0=0$. Every subsequential limit is the same, proving (1). The remote anchor differs from $F_T$ up to constant normalization by a term having a limit, as in N325 §1.

Regularity of (2) and the exact factor $1/4$ are both necessary for this deduction. The rational and exponential rigidity needed to use it with competing walls comes separately from N323. No limit of $\Gamma_T$ at 0 has been assumed in the scattering problem.
