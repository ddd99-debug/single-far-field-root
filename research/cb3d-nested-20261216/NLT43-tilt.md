# NLT43-2. Tilted projections at two positive prices, without a total tie bound

In the same physical one-sheet setting as NLT43-1, the finite-mass assumption on $-\Delta m$ can be dispensed with for the following conclusion. Let $\nu_0\le-\Delta m$ be a finite compact restriction to physical charged arcs, $v$ its minimal potential, $\mu$ the corresponding Brownian path law, and consider only the components it charges. In particular $0<v\le m$ there. On a joint terminal path put
\[
       \alpha=\lim v/s_x,\qquad \beta'=\lim v/s_y .
\]
These exist by NGP40-01. On the part where $\alpha,\beta'>0$, set $b=\alpha/\beta'=\lim s_y/s_x$. Then
\[
                        \frac{d\log y}{d\log x}\longrightarrow b       \tag{1}
\]
almost surely. In particular the law on this part of the terminal measure gives zero mass to every fixed $b>0$, and has a final strict active choice. If the path visits ties arbitrarily late it must have **both** prices zero. This last implication uses that along the tie subsequence the two prices are equal, and that one-price positivity would consequently give two positive prices.

This proves a restriction even when there are unboundedly many unpriced or low-price interior sheets near the same chart. We do not claim that ordinary unweighted graphs over fixed boxes are unique in this generality.

## 1. Finite tests and the selected terminal atom

Use the compactness and boundary constructions of NLT43-1 §§1–2. Boundedness of $m$ and compactness of its superlevels there are independent of its total mass. Every positive superharmonic $w\le v$ is its own minimal potential and has mass at most $\nu_0(\mathcal C)$. Use $\min(1,v/t)$ in the proof of (2) there. The analogues of the list and conditional atom calculation (3) hold verbatim with $v$ instead of $m$, since they only use a finite source, its potential bounded by both projected Green functions, existence of the price limits and positivity on the relevant components. Denote the conditional law of the output $y$ given the circle endpoint $\xi$ of $x$ by $\kappa_\xi$ in the convention $d\theta\,\kappa_\xi$. Thus the actual positive-price output $\eta$ has atom exactly $\alpha$. This excludes duplicates from branches with price zero for the same reason as in NLT43-1 §2. Use (4)–(6) there for $w\le v$, including the terminal reweighting by $w/v$ when this has a limit.

Fix a typical joint path with both prices positive. Use logarithmic coordinates centered at the successive points $x_0,y_0$ of the path, $s=s_x(x_0)$, $b_0=s_y(y_0)/s\to b$,
\[
      X=\log(x/x_0)/(s r),\quad Y=\log(y/y_0)/(s r),\quad W=Y-bX ,
\]
where $r\downarrow0$ will decrease slowly. Put $u=v/s_x$, and for fixed rational $0<c<\alpha$ set
\[
                  f_c=(v-cs_x)_+/s .
\]
This is a nonnegative subharmonic function on the rescaled boxes for late times: the compact source of $v$ is absent. We claim
\[
       \limsup\int_{|X|<A,\ |Y|<B} f_c\,dA_X\le\pi A^2(\alpha-c).      \tag{2}
\]
To localize at $\eta$ take the same $h_I=P1_{\partial\mathbb D\setminus I}$ for rational arcs $I$ containing $\eta$. The positive difference
\[
  (v-cs_x)_+-
       \left(\min(v,e h_I(y))-\min(v,c s_x,e h_I(y))\right)
\]
is a linear combination of four superharmonic functions bounded by $v$ (expand the first term). It equals $s f_c$ throughout the box for small fixed rational $e>0$, since $h_I(y)\le C_I s_y$ there and $s_y/s_x\to b$. For terminal $x$-circle exits all ratios of the four terms to $v$ have limits. In particular for $h_I$ use $v/s_y$ at a dying $y$ and the Poisson formula of NLT43-1 §3, and use $v\to0$ at an interior $y$. The difference divided by $v$ has limit zero at outputs outside $I$ up to null angular endpoints. It is bounded by one and at $\eta$ bounded by $(\alpha-c)/\alpha$. Formula (4) of NLT43-1, its averaged limit and its terminal reweighting therefore bound the limsup in (2) by
\[
                   \pi A^2\{\alpha-c+\kappa_\xi(I\setminus\{\eta\})\}.
\]
Now let $I$ decrease to $\eta$. This proves (2). In particular the unweighted $X$ area on $\{u>c\}$ in any bounded box is uniformly bounded by using $f_{c/2}$, since there $s_x/s\to1$. These estimates are valid even at arbitrarily small chosen radii $r$.

## 2. Energy in the high-price region

For either slot $i=x,y$ and every fixed compact interval $[p,P]\subset(0,\infty)$ the measure
\[
 d\Lambda_i=\mathbf1_{\{p<v/s_i<P\}}
       \frac{|\nabla v-(v/s_i)\nabla s_i|^2}{s_i}\,dA
\]
is finite outside the compact support of $\nu_0$ and may be set to zero on that support. Indeed integrate the charges of $\min(v,t s_i)\le v$ in $p<t<P$ and apply coarea exactly as in NLT43-1 §4. The calculation is local where both functions are harmonic. It uses no finite bound on the total charge of $m$. Take countably many rational intervals and apply (6) of NLT43-1 to their $x$ projections.

On any bounded rescaled box, in the region $u>c$ the two ratios $v/s_i$ are bounded below by fixed positive constants and above by one, since $s_y/s_x\to b$. Choose the fixed rational intervals with buffers. The estimates give, for $r\downarrow0$ sufficiently slowly,
\[
 \begin{split}
 \int_{\{u>c\}}\left|dY-b\,dX\right|^2&\longrightarrow0,\\
 \int |df_c|^2&\longrightarrow0 .                                    \tag{3}
 \end{split}
\]
To check the scaling explicitly, $\int_{\{u>c\}}|\nabla v-(v/s_i)\nabla s_i|^2dA$ is bounded by $C s$ times the $\Lambda_i$ mass over the disk $|\log(x/x_0)|<s/2$, which is $o(s)$. Make this $o(s^2 r^2)$ by slow decrease of $r$. Subtraction of the two errors and division by $v/s_y$ controls $\nabla s_y-(s_y/s_x)\nabla s_x$. Use the Cauchy–Riemann equations and the bounded $X$ area on the indicated region to replace $s_y/s_x$ by $b$ in the scaled norm. For the second line write $\nabla v-c\nabla s_x$ as the $x$ error plus $(u-c)\nabla s_x$; the latter contributes $O(r^2)$ after division by $s^2$ in the energy. Outside $\{u>c\}$ the positive part has zero weak derivative a.e. Use both thresholds $c$ and $c/2$ (and their area bounds) on the same sequence. In particular the estimate is available after passing to a subsequence of any sequence of arbitrarily late times.

## 3. A full weighted sheet and exclusion by a tilted projection

Apply the product-measure argument of NLT43-1 §5 now to $f_c\,dA_X$ on $(X,W)$ space. The test in Stokes has the extra term involving $df_c\wedge dX$, tending to zero by (3) and the unweighted $X$ area bound on $\{u>c\}$. The term involving $dW$ also tends to zero there, and $f_c$ is uniformly bounded on compact boxes. Thus every local weak limit is $dA_{\mathbb C}(X)\,d\sigma_c(W)$ with total $\sigma_c$ mass at most $\alpha-c$ by (2). The same is true at $c/2$.

For a holomorphic curve $z=(X,W)$ in a ball about a point of the curve, measured from that point, and any nonnegative subharmonic weight $f$ on the normalization, one has
\[
             \int_{|z|<R} f\,(dA_X+dA_W)\ge \pi R^2 f(0).
\]
Indeed the nonnegative function $\log(R/|z|)+(|z|^2/R^2-1)/2$ has both value and normal derivative zero on the ball boundary. Its Laplacian is $2(dA_X+dA_W)/R^2-\Delta\log|z|$ in measure notation. Integration against $f$, or first against smooth local approximations to the positive part of a harmonic function, gives the inequality since $\Delta\log|z|$ has at least $2\pi$ mass at the center and is nonnegative. Use regular radii then approximation. All balls used are inside the scaled charts.

Apply this to $f_c$ at the center. The $f_c\,dA_W$ mass tends to zero by (3); $f_c(0)\to\alpha-c$. Closed-ball comparison gives $\sigma_c=(\alpha-c)\delta_0$. Likewise $\sigma_{c/2}=(\alpha-c/2)\delta_0$. Applying the same ball inequality at any other point off the limiting line shows that **$f_{c/2}\to0$ uniformly on fixed compact sets away from $W=0$**. Hence $f_c$ vanishes there for all sufficiently late scales. It is this exact vanishing for the higher threshold, rather than convergence of the unweighted sheets, that permits a change of projection.

Suppose (1) fails along a sequence of regular points with
$|dW/dX|\ge\epsilon>0$ at the current center. The path avoids the discrete critical points. Take
\[
        l=X-\lambda W,\qquad
                \lambda=(dX/dW)_{\rm center},\quad|\lambda|\le1/\epsilon .
\]
Thus $l$ has a critical point at the center. It is not constant on the component: if $d\log y/d\log x$ were identically a constant different from $b$, the first line of (3), together with the positive weighted sheet just proved, would already be impossible. Equivalently one may first dispose of all constant quotients by (3) and (2) with the lower area bound.

On $|l|<1$ sum $f_c$ over the projected part $|W|<1$, with multiplicities. This is a nonnegative subharmonic function of $l$. Indeed the scaled region is bounded also in $X,Y$, and $f_c$ is identically zero near the lateral wall $|W|=1$. Local finite projection and removability at critical values give the claim on a cover of the base disk. The value at zero is at least $2 f_c(0)$ by ramification. On the other hand its area integral divided by $\pi$ is at most $\alpha-c+o(1)$. In fact
\[
      \int_{|l|<1,\,|W|<1} f_c\,dA_l
           =\int_{|l|<1,\,|W|<1} f_c\,dA_X+o(1)
\]
by (3), bounded $\lambda$ and Cauchy–Schwarz. The right side is at most $\pi(\alpha-c)+o(1)$ by the line concentration and (2), first restricting to $|W|<\eta$ and $|X|<1+\eta/\epsilon$ then sending $\eta\downarrow0$. The submean inequality is contradicted since $\alpha-c>0$. This avoids treating $f_c\,dA_X$ as an unweighted analytic cycle or assuming that there are no extra branches of very small price.

The derivative conclusion follows along the full final path, since any bad sequence admits the slow-radius subsequence used for (3). Point polarity for the meromorphic quotient and the physical transverse arcs now exclude every fixed positive atom as in NLT43-1 §6. This proves the assertion.

## Scope

Repeated terminal ties require both prices zero for every relevant compact source as above. If only one price is zero, strict order is still eventual by the other price. This argument does not give a positive price at one end in the unrestricted infinite-charge case. In particular two coordinate clocks on which the minimal compact potential is asymptotically negligible have not been ruled out. No appeal to smooth continuation through the physical continuum, an artificial auxiliary wave, or a stationary angular density is used.
