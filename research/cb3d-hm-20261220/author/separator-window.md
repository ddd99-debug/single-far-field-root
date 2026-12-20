# A cubic spectral window from the transmitting aperture

HM author theorem. This uses the physical **complex total**, including both its signs and phases without splitting. It does not require (B3), the finite number of covering balls, a separation between pieces, any diameter bound, or any limit geometry. A separate use with the two large real signs is given at the end.

## 1. Result

Use the matching geometry, labels and distributed parameter $\alpha$ of separator.md, unit frequency, and
$$
         S=K\cup Z,\qquad Z\subset\bar H\cap\Pi,\quad
         \Pi=\{x=0\},\quad b=\operatorname{cap}_N Z.
$$
Here $Z$ is compact, $K=\bar A\cap\bar B$, and $D_j\cap\Pi=\varnothing$ for $j=A,B$. In particular $H\cap\Pi\subset Z$. The mirror choice is $Z=\bar I$, $D_A=H\cap\{x>0\}$, $D_B=M D_A$. A larger planar cut may first be reduced to its intersection with $\bar H$ as in separator.md §3. Assume $\alpha$ and $b$ are below absolute positive thresholds.

If distinct bodies match for the given unit incident plane then $b>0$. There is a $j$ and a normalized cutoff $f$ of the actual total $U_j$ on $D_j$ such that, for **every** open $O$ with $D_j\subseteq O\subseteq H$, the zero extension obeys
$$
 \begin{split}
 \|\mathbf1_{[0,2]}(L_O)(L_O-1) f\|_2&\le C b^3,\\
 \|\mathbf1_{(2,\infty)}(L_O) f\|_2&\le C b^2 .
 \end{split}                                                   \tag{CW1}
$$
Here $L_O$ is the full Dirichlet Laplacian. Thus at least half the squared mass is in $[1-C' b^3,1+C' b^3]$ with absolute $C'$. The same cutoff works simultaneously for all these regions. In the mirror case both $D_A,D_B$ have such a window and on $H$ it contains an eigenvalue in each mirror parity. One may require $J$-evenness when the geometry, cut, labels and data preserve $J$ commuting with the mirror.

We also prove, with $M_s=\sup_{\mathbb R^3\setminus S}|W|$ for the selection in separator.md and $M$ the maximum physical amplitude of that file,
$$
             M_s\ge c/\alpha,\qquad M\ge c/(\alpha b).          \tag{CW2}
$$
For the usual single aperture and material contained in a ball of radius $\epsilon$ the error in (CW1) at low energies is $O(b^3)$ with $b\le4\pi\epsilon$, even if the aperture capacity is much smaller than $\epsilon$. Unlike the two-sign statement this gives an actual spectral window about one. It does not alone count two levels in the same chamber.

## 2. Physical estimates at the aperture

Set
$$
 T=\max_j\sup_Z|\widetilde U_j|,\qquad
 N^2=\sum_j\|U_j\|_{L^2(D_j)}^2 ,
$$
where the tilde denotes zero extension through the true material. Take $T=0$ for the empty cut part $Z$. First,
$$
 M_s\alpha\ge c,\qquad
           \sup_Y\|W-p\|_{L^2(B_1(Y))}\le C M_s\alpha .        \tag{CW3}
$$
Indeed in separator.md §§2–3 the estimate (S4) uses only the supremum of the selection, and the contradiction from division by the prescribed nonvanishing plane uses that estimate. Explicitly the distribution $(-\Delta-1)W$ is tested against cutoff free convolutions using the $L^\infty$ bound of $W$ itself. If the right side went to zero, then on translated balls the zero extension from $E$ would be close in $L^2$ to the translated incident plane times $\mathbf1_E$. Its Caccioppoli bound gives local compactness. The translated unit phases converge along a subsequence and division forces a limiting characteristic function in $H^1$ on a connected ball. A ball with both fluid and filled fractions bounded below exists by the genuine bounded Dirichlet piece and translation in §3 there, a contradiction. This step would not follow from a bound on the exterior with a prescribed unphysical source.

Use $a>b$ small and the smooth Newtonian trial $v$ and local Helmholtz supersolutions $P_Y$ from (C4),(C5) of separator-cubic.md. Their construction there uses just $\operatorname{cap}_N Z$. Thus $v=1$ near $Z$, $0\le v\le1$, $\int v^4\le C a^3$, $\int|\nabla v|^2\le a$, and
$$
 \|v\|_{L^2(B_R(Y))}\le C a R^{1/2},\qquad
 v\le P_Y\le v+C a,\quad (-\Delta-1)P_Y\ge0
                                         \quad\text{on } B_1(Y).
$$

The following replacement for the fixed-annulus comparison is useful:
$$
           |W(X)|\le C M_s\alpha+T(v(X)+C a)
                                      \qquad(X\notin S).       \tag{CW4}
$$
For each fixed complex phase $\eta$ of modulus one, at every point of $K$ the upper limit of $\Re(\eta W)$ is at most zero since both actual extensions vanish there. At $Z$ it is at most $T$ since either actual value can be selected. On $B_1(Y)$ the positive part of
$$
             \Re(\eta W)-T P_Y-\epsilon\,\frac{\sin |X-Y|}{|X-Y|}
$$
extended by zero through $S$ is a Helmholtz subsolution for each $\epsilon>0$. It vanishes in a neighborhood of the cut on compact subballs by the strict upper-limit inequality. Elsewhere use convex truncation of the subsolution. Its positive lift by $e^t$ is subharmonic in four dimensions, so its value at $Y\notin S$ is bounded by $C\|W\|_{L^2(B_1(Y))}\le C M_s\alpha$ by (CW3). Take $\epsilon\downarrow0$ and maximize in the phase to obtain (CW4). In particular $M_s\le C T$ by absorption, so $T>0$.

Let $M=\max_j\|\widetilde U_j\|_\infty$. Each $|\widetilde U_j|$ on the complement of $D_j$ satisfies (CW4), also at $K,Z$. The real physical mean estimate
$$
  |\widetilde U_j(Y)|
       \le C R^{-3/2}\|\widetilde U_j\|_{L^2(B_R(Y))}
                                       \quad(0<R\le1)           \tag{CW5}
$$
holds by subharmonicity of $e^{2t}|\widetilde U_j|^2$ through the actual wall. With $R=1$ this gives
$$
       M\le C N+C M_s\alpha+C a T,\qquad M\le C' N
$$
by the bound $M_s\le C T\le C M$ and smallness. On the omitted part within $|x|<1/2$ the hemisphere comparison of (C9) applies to every projection with the same constants:
$$
              |U_j(X)|\le C M |x|+C T(v(X)+a).                 \tag{CW6}
$$
This uses the projected lift and the Poisson solution with opposite constant hemispherical data. The true wall off $Z$ has zero trace on $\partial D_j$, and at $Z$ the supersolution $T P_Y$ dominates. No equality of the two fields on $H$ is required.

Apply (CW5) at $Y\in Z$ with $R=L a<1/2$. The ball is in $|x|\le R$. Split it into the omitted and remaining parts and use (CW6),(CW4). Then
$$
           T\le C M R+C M_s\alpha+C T(a/R+a).
$$
Choose the absolute $L$ large and $a,\alpha$ small. Since $M_s\le C T$ this gives $T\le C a M$. A zero $b$ would contradict $T>0$ on sending $a\downarrow0$ at the fixed geometry. Hence take $a=2b$. We have proved (CW2) and
$$
          T\le C a M,\qquad M\le C N,\qquad
      \max_j\sup_{|x|\le a}|\widetilde U_j|\le C a M.           \tag{CW7}
$$
Only the usual distributed smallness of $S$ entered (CW3). No whole-space capacity bound on $K$ was used.

## 3. A residual with small integral norm

Take a smooth even $0\le\psi\le1$ supported on $(-1,1)$, equal to one near zero. Put
$$
                      \chi=v^4\psi(x/a)^2.
$$
The Newtonian construction yields
$$
 \int \chi\le C a^3,\qquad
 \int |\Delta\chi|+\int_{\chi>0}\frac{|\nabla\chi|^2}{\chi}
                                                    \le C a .  \tag{CW8}
$$
For the gradient use $\chi=(v^2\psi)^2$. In the Laplacian, $\Delta(v^4)=12v^2|\nabla v|^2-4v^3\mu$ for the smooth nonnegative density of mass at most $a$. The mixed term costs at most
$C a^{-1}(\int v^6)^{1/2}(\int|\nabla v|^2)^{1/2}\le C a$, and the slab second derivative costs $C a^{-2}\int v^4\le C a$.

Test on the **whole true fluid** to avoid an aperture boundary term. The exact real energy identity gives
$$
 \int_{G_j}\chi |\nabla U_j|^2
       =\int_{G_j}\left(\chi+\tfrac12\Delta\chi\right)|U_j|^2
       \le C a^3 M^2 .                                        \tag{CW9}
$$
The normal trace terms of the squared modulus vanish on the true wall. A large outer cutoff may be passed to the limit since $\chi,\nabla\chi,\Delta\chi$ are integrable and each fixed physical field with its first derivatives is bounded. The $L^1$ gradient bound follows from (CW8) by Cauchy–Schwarz. Use (CW7) on the entire support of the cutoff and its derivatives.

Choose $j$ with $\|U_j\|_{L^2(D_j)}\ge N/\sqrt2$ and set $f_0=(1-\chi)U_j$ there, extended by zero to $O$. Then
$$
 \begin{split}
  \|f_0\|_2 &\ge N/\sqrt2-Ca^{5/2}M\ge cN,\\
  (L_O-1)f_0 &= r,\qquad
  r=\big(2\nabla\chi\cdot\nabla U_j+(\Delta\chi)U_j\big)
                                     \mathbf1_{D_j},\\
  \|r\|_1&\le C a^2 M,\qquad \operatorname{supp} r\subset\{|x|\le a\}.
 \end{split}                                                   \tag{CW10}
$$
Indeed $f_0\in H^1_0(D_j)$ by positive level approximation of its real and imaginary signs. The internal boundary $\partial D_j\cap H$ is in $Z$ and $\chi=1$ in its neighborhood, so the equation has no extra interface term on any $O$. The residual is in $L^2$ at each fixed geometry without a uniform bound in this norm. For the integral estimate combine (CW8),(CW9) by weighted Cauchy–Schwarz on the gradient term and use (CW7) for the remaining term.

## 4. The low spectral test through the open plane

For every bounded open $O$ with $O\cap\Pi\subset Z$ one has
$$
 \sup_{X\in O,\ |x|\le a}|\phi(X)|
      \le C a\|\phi\|_2,\qquad
            \phi\in\operatorname{Ran}\mathbf1_{[0,2]}(L_O).    \tag{CW11}
$$
This estimate includes $O=H$, where the selected opening remains a genuine fluid passage. No Lipschitz bound on $O$ is needed.

Normalize $\|\phi\|_2=1$ and put $g=(L_O+1)\phi$. Both $\|\phi\|_\infty$ and $\|g\|_\infty$ are bounded by absolute constants. Indeed the Dirichlet resolvent $(L_O+1)^{-1}$ is dominated in absolute value by convolution with the full-space kernel $e^{-|X|}/(4\pi|X|)$ acting on the absolute value of the load, extended by zero. For each projected real solution the difference from this nonnegative comparison has positive part in $H^1_0(O)$ by approximation from compact supports. Testing proves domination. The kernel is in $L^2(\mathbb R^3)$ and the norms of $(L_O+1)^j\phi$ are at most $3^j$ for $j=1,2$. Interior values are smooth by the finite spectral expansion.

Let $T_\phi=\sup_{O\cap\Pi}|\phi|$, zero for the empty intersection. For each projection the positive part $q=(\Re(\eta\phi))_+$ extended by zero satisfies
$$
                  (-\Delta+1)q\le \|g\|_\infty
                                       \quad\text{on }\mathbb R^3 .
$$
For a direct proof smooth the positive part convexly with value and derivative zero at zero, derivative in $[0,1]$, and test the true equation with the derivative of this smoothing times a nonnegative compact test. This test belongs to $H^1_0(O)$ by the vanishing derivative at zero. The second derivative term is nonnegative, and convexity bounds the smoothed value by its argument times the derivative. Pass to the limit. The trace of the extension on $\Pi\setminus O$ is zero almost everywhere by trace convergence of compactly supported approximants on $O$.

On each open half-space the comparison
$$
             q\le \|g\|_\infty(1-e^{-|x|})+T_\phi v            \tag{CW12}
$$
follows by the positive-part test. The first term solves the constant-load equation there and $(-\Delta+1)v=\mu+v\ge0$. On the plane the trace comparison holds since $v=1$ on $Z$. The positive difference is compactly supported in the closed half-space by boundedness of $O$ and has zero half-space trace, so it is an admissible energy test. Taking all projections gives (CW12) for $|\phi|$ off the plane.

At a point $Y$ of $O\cap\Pi$, the inequality $-\Delta q\le\|g\|_\infty$ gives the mean bound on $B_R(Y)$ with extra $C R^2$ by adding a positive multiple of $|X-Y|^2$. The extension is continuous near that center. Use (CW12) under the average, (C4) and the phase realizing $|\phi(Y)|$. This gives
$$
                   T_\phi\le C R+C T_\phi a/R .
$$
Taking $R=L a$ with large absolute $L$ gives $T_\phi\le C a$. Now (CW12) proves (CW11).

## 5. Spectral consequence

By (CW10),(CW11) and duality, the low spectral part of $r$ has $L^2$ norm at most $C a^3 M$. The full resolvent satisfies $\|(L_O+1)^{-1}r\|_2\le C\|r\|_1$ by the same positive kernel bound and its $L^2$ norm. Its multiplier on $f_0$ is $(\lambda-1)/(\lambda+1)$, at least $1/3$ for $\lambda>2$. This gives the second estimate in (CW1) after normalization by $\|f_0\|_2\gtrsim M$. On the remaining spectrum outside $|\lambda-1|\le C'b^3$ the first estimate bounds the mass norm by $C/C'$. Taking $C'$ large and $b$ small gives the claimed window.

For the mirror case average the potential in advance under the required finite isometries. The Newtonian bounds persist and $v$ still equals one on a neighborhood of $Z$. Both omitted masses equal $N/\sqrt2$. The reflected copies are disjoint and their normalized sum and difference on $H$ satisfy (CW1) with constants multiplied by at most $\sqrt2$. The spectral projections commute with the parities. This proves the result, including $J$-evenness when imposed.

## 6. Separate sign windows on the nodal regions

Under the extra finite-ball hypotheses of separator-cubic.md, the chosen real signs there give a further conclusion. For either of those signs choose a body $j$ carrying at least half the squared omitted sign mass. The Dirichlet spectrum of
$$
                         D_j\cap\{u_j>0\}
$$
has the same cubic window with concentration of its own normalized cutoff sign. For a mirror either body works. Here $u_j$ is the nonnegative part of that choice of signed projection, so the two sets on a fixed mirror half are disjoint. Indeed (C6),(C8)–(C10) and (C3) there give the whole-slab sign bound $C a N$ for that sign alone, since $C_{m,\rho}M_0=o(T)$. Identity (CW9) holds for the same true sign by testing the real equation with $\chi$ times its positive part. The residual calculation then applies **inside the indicated open sign set**, with its zero traces handled by positive level approximation. Apply (CW11) and §5 to this set as its own $O$. No extension of the residual equation across an interior nodal set is asserted. Thus these two sign windows do not by themselves give two eigenvalues near one on the unsplit chamber.
