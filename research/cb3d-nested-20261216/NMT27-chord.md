# NMT27. Exclusion of a first-scale low label without any global graph assumption

This is an obstruction on the axial single-puncture alternative. Retain the normal-window and full-circle hypotheses at the start of NCV23-axis, namely the true high graph $A(u)/s\to\gamma e^u$ and
\[
 b(u)=b_0 e^{-u/\beta},\quad l=|b_0|\to0,\quad
 \delta=l/\beta,\quad L(1/l)=O(s),\quad
 \log\beta+\log(1/l)=o(\log s),\quad \beta\to\infty.
\]
The graph and its actual radial mark exist over each fixed disk for sufficiently large index, as in N169–171. We do not grant the full-circle estimate in every window of N173. Keep $h=\pm ik/2$. There is a fixed $C_0$ such that on every compact part of
\[
                          \Re(h\gamma e^u)>2C_0
\]
there is **no** other joint label at distance $O(\delta/s)$ from $b(u)$. This concerns any marked point of the reduced joint curve, including one initially given only on a local normalization. A low graph over expanding disks is not required. Both the true high graph and the real-space conjugate of the experiment are used. No arbitrarily selected continuation of the low graph through the region where the two signs exchange dominance is used.

## 1. A coordinate linearizing the true plane

Use $w=h(A+b)/s$ and its local inverse $u=u(w)$. Write $B(w)=b(u(w))$ and again $A=A(u(w))$. On compact subsets of a fixed simply connected logarithmic chart avoiding $w=0$, after fixing the branch by $u\sim\log(w/(h\gamma))$, the choices are holomorphic for large index with convergence of derivatives. This follows by the implicit function theorem or Rouché on small circles uniformly on compact sets. In particular $A=sw/h-B$, $B'=-B u'/\beta$, $|B'|\asymp\delta$ on each such compact, and all the fixed derivatives of $B$ of positive order are $O(\delta)$. Constants on compacts may depend on their location and size. The quantities in the following formulas are differentiated in $w$.

Denote by $U_\pm$ the actual totals for exponents $\pm h(t+B)$, and by $F_\pm(\xi)=U_\pm(\xi,\xi)$ their regular diagonal traces on a specified local radial mark. In particular the two diagonal marks are considered separately. The normalized logarithmic bounds
\[
   \log^+|F_\pm(B(w))|
      \le s\max(C_0,\pm\Re w)+o(s)                                  \tag{1}
\]
hold on each fixed compact in $|w|$ sufficiently large in the logarithmic chart. Here $C_0$ is independent of how far out the compact is chosen. On the corresponding growth side $\pm\Re w>2C_0$ we have the holomorphic relative expansion
\[
   F_\pm(B(w))=\kappa_\pm D_\pm(w)e^{\pm sw}(1+O(s^{-1})),\qquad
   D_\pm=\sqrt{(A-B)(\pm s)/B'}\exp(\mp h A B'/A'),                    \tag{2}
\]
where $\kappa_\pm$ is a fixed nonzero factor on a local disk with the chosen square roots, bounded above and below independently of $s$. The relative remainder can be differentiated on a smaller disk. These are the estimates of NCV23-axis §§1–3, with phase exactly linear instead of a general phase. Here and in (2) it suffices to take simply connected disks or rectangles. The logarithmic derivatives of $D_\pm$ and their first few derivatives are bounded on compact subsets.

We give details relevant to (1) and to the continuation used later. Fix $t_0=b_0\exp(-(-1+i\theta)/\beta)$ near the outer endpoint of a short radial comparison at angle $\theta=\Im u$ in a given chart. For $G_\pm=\sqrt{t-B}\,s_\pm(t,B)$ with $s_\pm$ the actual scattered term and $H_\pm=(G_\pm)_t$,
\[
 \partial_w H_\pm=B' V G_\pm,\quad V=h^2+1/(4(t-B)^2),\qquad
 G_\pm(t,w)=-\sqrt{A-B}e^{\pm sw}+\int_A^t H_\pm(\xi,w)\,d\xi .        \tag{3}
\]
The integral is on the continued lift from the high root. On the double annulus $l(1+1/(3\beta))\le |t|\le C s$ put $W(t)=1+(|t|-l)^{-2}$ and use the sup norm of $H_\pm/W$ as in NCV23-axis. On finite logarithmic strips containing the required lifts, $|V|\le C' W$ and $\int W|dt|\le C'(s+\delta^{-1})$ along paths to $A$. Thus (3) has homogeneous evolution bounded by $\exp(O(1+s\delta))=\exp(o(s))$ on paths of fixed bounded parameter length. The same facts apply during a horizontal continuation in $u$ from $i\theta$ to $u$. At the initial circle the series and multiplier bounds of NCV23-axis §1 give $\|H_\pm/W\|\le e^{C_0s+o(s)}$ with $C_0$ independent of the outer multiple $C$ and of the angle. The maximum of $\pm\Re[h(A+b)]/s$ on this horizontal path is at most $\max(0,\pm\Re w)+o(1)$ since the limit along the path is a fixed real multiple of $e^{\Re u}$. This proves the corresponding upper bound for the scattered term at $t_0$. It also holds for the unweighted total there because $|t_0-B|\gtrsim\delta$ and $\log(1/\delta)=o(\log s)$. To recover the diagonal use the exact Abel inverse below with the initial $O(\delta)$ portion of the path in $|\xi|\ge l$ and then this radial path. Cauchy on arbitrarily small fixed neighborhoods gives (1) by continuity of the limiting bound. Equivalently for a slack $\epsilon$ use neighborhoods on which the maximum increases by at most $\epsilon$, then let $\epsilon\downarrow0$. In the growth region the final horizontal portion of (3) is dominated by its endpoint with rate at least a fixed multiple of $s$; the proof of NCV23-axis §§1–3 gives (2). One may vary $\theta$ on small fixed charts, with the initial circular path and all the paths avoiding 0. All estimates are for fixed compacts first and $s\to\infty$ afterwards.

## 2. A low chord and contraction of the other sign

Assume a sequence of the prohibited labels exists, and pass to a convergent subsequence of the starting parameters. We may choose the sign $+$ to be the growing one. Write the endpoints of the proposed low chord as $B(w), B(w+2d)$, $v=w+d$. At the initial point $d=O(1/s)$ by the inverse chart and the supposed displacement. For either continuous radial mark use the physical three-dimensional axis formula
\[
 U_\pm(t,b)=\frac1\pi\int_t^b
     \frac{F_\pm(\xi)\cosh(k\sqrt{(\xi-t)(b-\xi)})}
          {\sqrt{(\xi-t)(b-\xi)}}\,d\xi .                             \tag{4}
\]
This is the regular solution determined by the axis trace as in NCV23-axis. It is used only locally with the mark of the chord. Substituting (2) on a growth disk gives
\[
 \frac{U_\pm(B(w),B(w+2d))}{F_\pm(B(v))}
     = I_0(\pm sd)+d Q_\pm(v) I_0'(\pm sd)+O(s^{-2}),\qquad
 Q_\pm=\frac{A'-B'}{2(A-B)}\mp h(AB'/A')'.                             \tag{5}
\]
Indeed the inverse parameter at the chord integration point of relative coordinate $q\in[-1,1]$ is
$v+qd+(B''/(2B'))(1-q^2)d^2+O(d^3)$. The axial measure is $dq/(\pi\sqrt{1-q^2})$ and the extra cosine factor is $1+O(\delta^2/s^2)$. The term with $1-q^2$ uses $I_0(z)-I_0''(z)=I_0'(z)/z$. Thus $Q_\pm=D_\pm'/D_\pm+B''/(2B')$. This calculation also applies to a local diagonal function with the same expansion and derivative bounds as (2), with (4) defining its chord test.

The initial zero selects a fixed simple nonzero zero $\zeta$ of $I_0$ after taking a subsequence. The growing equation alone selects, by Rouché and the implicit function theorem, a unique holomorphic root
\[
                   d(w)=\zeta/s-\zeta Q_+(w)/s^2+O(s^{-3})           \tag{6}
\]
near $sd=\zeta$ over each connected compact route in $\Re w>2C_0$ from the initial disk. Use the same mark, so no independent selection is made on the second equation. A joint curve through the initial point gives the other zero identity on an open subset of this graph, because the first equation has nonzero derivative in $d$. This remains true when the point was specified on a normalization. Analytic continuation of that identity along (6) gives the second zero throughout the chosen growth region. This uses no continuation of (6) outside it.

Fix a sufficiently large constant $C_1$ depending on $C_0,\zeta$, then $H$ large, then $L\gg HC_1$, all independent of $s$. Use the chart along a route in the right half-plane to the rectangle around $C_1+iL$ with real half-width $C_1/2$ and imaginary half-height $(H+1)C_1$. There the analytic function $f(w)=F_-(B(w))$ on the actual low mark has upper bound $e^{C_0s+o(s)}$ by (1). The exact zero relation from (4),(6) gives a constant $R_\zeta$ depending on $\zeta$ alone such that
\[
                 |f(w)|\le \tfrac12
                   \sup_{|z-w|\le R_\zeta/s}|f(z)| .                 \tag{7}
\]
In fact all points of the averaged chord have inverse parameters at distance at most $(3+3|\zeta|)/s$ from $w$ for sufficiently large $s$ by the Taylor formula. Subtract the value $f(w)$ in the unit average, bound the difference by Cauchy on a disk of radius $R_\zeta/s$, and absorb the $O(\delta^2/s^2)$ error of the cosine factor. One can take $R_\zeta=100(1+|\zeta|)$. Iterating over nested disks in the rectangle yields, with an absolute $c_\zeta>0$ depending only on $\zeta$,
\[
      |f(w)|\le \exp((C_0-c_\zeta C_1)s+o(s))                         \tag{8}
\]
within $C_1/8$ of the line segment $\Re w=C_1$, $|\Im w-L|\le HC_1$. Take for example $c_\zeta=(\log 2)/(8R_\zeta)$ and $C_1$ so large that $c_\zeta C_1>8(C_0+1)$. The important point is that the same mark appears in this exponential suppression and at the proposed low label.

## 3. A comparison chord across the two growth regions

Construct an auxiliary diagonal function $F^*(B(w))$ on a neighborhood of
\[
             \mathcal Q=\{|\Re w|\le C_1,\ |\Im w-L|\le HC_1\}.
\]
It obeys (2) for the **plus** sign throughout that neighborhood with some choice of the nonzero constant. On the right edge and its $O(1/s)$ neighborhoods it differs from the actual plus trace on the low mark by at most $\exp(C_0s+o(s))$. This auxiliary function is a device to evaluate the actual opposite sign at an analytic chord throughout the rectangle.

Take $w_e=-3C_1+iL$. For this comparison use fixed $\theta=\Im u(w_e)$, $t_0=b_0\exp(-(-1+i\theta)/\beta)$ as above. In (3) keep the plus forcing and replace the initial scattered derivative $H_+(t,w_e)$ by zero. Define $H^*,G^*$ by the resulting equation, with the same weight at $A$ and the same lift to $t_0$. On the slightly enlarged rectangle including $w_e$ this is a holomorphic linear equation. On a logarithmic strip in $t$ containing all the lifts involved, the primitive from the moving endpoint is an analytic bounded operator for each $s$. The norm used in §1 controls its composition with multiplication by $B'V$. Iterated integration gives existence and path independence. At $w_e$ the true $H_+$ is bounded in this norm by $e^{C_0s+o(s)}$, using the radial path of §1 with negative final real part. Hence throughout the enlarged rectangle
\[
      \|(H_+-H^*)/W\|_\infty\le e^{C_0s+o(s)},\qquad
               |G_+(t_0,w)-G^*(t_0,w)|\le e^{C_0s+o(s)} .           \tag{9}
\]
This uses the homogeneous logarithmic cost $o(s)$.

Start vertically through $w_e$ and then propagate horizontally. The vertical cost in $\|H^*/W\|_\infty$ is at most $\exp(-3C_1s+o(s))$. On the horizontal segment the rate $s$ of the forcing dominates the homogeneous rate $O(1+s\delta)$. Thus on an enlarged neighborhood of $\mathcal Q$ with real coordinate $>-2C_1$,
\[
     \|H^*/W\|_\infty\le C\delta s^{-1}\sqrt s\,e^{s\Re w},\qquad
     G^*(t,w)=-\sqrt{A-B}e^{s w}(1+O(\delta+s^{-1})).
\]
The last estimate integrates $W$ on the paths in §1. To keep the first correction put $l_t=H^*/G^*$, $D=(\partial_w G^*)/G^*$ at fixed $t$. Then $l_t,\partial_w l_t=O(\delta W/s)$ by Cauchy and $D(A)=s+O(1)$ by the exact anchor. Since $D_t=\partial_w l_t$, $D=s+O(1)$ throughout. Equation (3) implies
\[
             l_t=\frac{h B'}{A'}+
                    O\big(\delta s^{-1}|t-B|^{-2}
                              +\delta s^{-2} W(t)\big).
\]
Here $h/A'=h^2/(s-hB')$ and $|B'|=O(\delta)$. Integrate from $A$ to $t_0$ along outer and radial paths, with $\int |t-B|^{-2}|dt|=O(\delta^{-1})$. The result is
\[
 \frac{G^*(t_0,w)}{\sqrt{t_0-B}}
    =-\sqrt{\frac{A-B}{t_0-B}}\,
        \exp(sw-hAB'/A')(1+O(s^{-1})).                              \tag{10}
\]
Choose the $t$ lift to $t_0$ so that the actual determination at $t_0$ continues to the low chord mark. Both choices are allowed on the double annulus.

### The initial segment in the exact Abel inverse

For an actual unweighted value form
\[
        R(x)=\int_0^x\frac{U(t_0,t_0+v)}{\sqrt{x-v}}\,dv.
\]
Here $x=B(w)-t_0$, and $x,v$ in the inversion are increments. Formula (4) and a beta integral give, with $f_0(v)=F(t_0+v)/\sqrt v$,
\[
  R(x)=\int_0^x f_0(v)J(v,x)\,dv,\qquad
  J(v,x)=\sum_{j\ge0}\frac{4^{-j}\binom{2j}{j} k^{2j} v^j(x-v)^j}{(2j)!}.
\]
Since $J(x,x)=1$, differentiation and the Volterra resolvent give
\[
  f_0(x)=R'(x)+K(x,x)R(x)-\int_0^x K_v(v,x)R(v)\,dv.                 \tag{11}
\]
Here $K$ resolves $-J_x$ after differentiation and the formula integrates its action on $R'$ by parts. On disks of radius $O(\delta)$, $K=O(\delta)$ and $K_v=O(1)$ by the ordered integral series and Cauchy.

For the actual plus trace, first go from $t_0$ radially to $B(w_e)$, then take the image under $B$ of the straight segment from $w_e$ to the target. The initial radial path is in the comparison of §1 with negative final exponent, so $|U_+(t_0,\xi)|\le e^{C_0s+o(s)}$ there. In the very first part from parameter $-1$ to 0 this follows from the disk series on $|1/\xi|\le1/l$, including the regular diagonal. For the auxiliary function replace the first segment's data by zero and use $G^*(t_0,w)/\sqrt{t_0-B(w)}$ on the second part, omitting the bounded plane at $t_0$. Equivalently the first integral defining $R^*$ starts at $x_e=B(w_e)-t_0$, and so does the last integral of (11) for this auxiliary choice. Multiply (11) by $\sqrt{x}$ to define $F^*(B(w))$.

On this rectangle $B'(w)$ is uniformly close relative to $-B(iL)/(\beta iL)$ by first taking $L/(HC_1)$ sufficiently large and then $s$ sufficiently large. Thus $B$ is univalent, with chord lengths comparable to $\delta |w-w'|/L$. The initial radial segment has angle $\Im u(w_e)$ in the $u$ chart, different by at least a fixed positive multiple of $C_1/L$ from the angles for all the targets in the enlarged rectangle with $\Re w>-2C_1$. This follows first for $\arg w$ and then by convergence. The targets consequently stay at distance $\gtrsim\delta C_1/L$ from the radial segment. All paths lie in a disk about $t_0$ of radius $O(\delta)$ avoiding 0. Along the straight $w$ segment the argument decreases strictly, and $\Im u$ likewise decreases for large $s$, with derivative bounded away from zero in the affine parameter. Thus the joined path is simple. This justifies continuation of the Abel formulas with consistent square roots from the local formulas at the start. In the terminal kernel one can use the same square root for the two calculations. For $R^*$ the endpoint $x_e$ is separated from the targets and the square root is fixed on this simply connected rectangle by the parametrized straight segments. The resulting functions are holomorphic on a neighborhood of $\mathcal Q$.

By (9) the difference in the input data of the two inversions is at most $e^{C_0s+o(s)}$ on the paths. Integration against the square-root kernel preserves this cost. The path lengths are $O(\delta)$, and on the second segment chord lengths are comparable to the parameter distances times $\delta$ with constants fixed. On the initial radial segment one uses the integrable kernel on a straight line, even for nearby endpoints. The estimate on $R-R^*$ holds in a neighborhood of the target rectangle, so the terminal derivative costs $O(1/\delta)$ by Cauchy. The last term of (11) has the same bound by applying the path estimates for each earlier endpoint. This proves
\[
                    |F_+(B(w))-F^*(B(w))|\le e^{C_0s+o(s)}.          \tag{12}
\]

For the expansion of $F^*$, (10) holds through the last fixed portion of the straight segment, and the earlier part is exponentially smaller by the vertical and horizontal evolution bound before discarding the initial term. The square-root endpoint integral gives
\[
         R^*(x)=\frac{G^*(t_0,w)}{\sqrt{t_0-B(w)}}
                     \sqrt{\pi B'(w)/s}\,(1+O(s^{-1})).
\]
Indeed the path from $w$ backwards is $w-\nu t$ for a unit complex $\nu$ with $\Re\nu$ bounded below. The kernel with differential contributes $\sqrt{B'(w)\nu}\,t^{-1/2}(1+O(t))dt$ up to a fixed sign, and the exponential is $e^{-s\nu t}$. The leading amplitude in (10) has bounded logarithmic derivative. Integration gives the stated result. The derivative of the remainder is controlled by Cauchy on smaller fixed sets, hence $R^{*\,\prime}(x)=(s/B')R^*(x)(1+O(s^{-1}))$. In the last integral of (11), $R^*$ at earlier points is $O(|R^*(x)|)$ by the same estimate near the endpoint and exponential smallness on earlier portions. Thus (11) and multiplication by $\sqrt{x}$ give the plus expansion (2) for $F^*$ throughout the rectangle. The genuine growing trace in (2) follows from the same endpoint argument and (3) starting on the initial circle as in NCV23-axis.

## 4. Moving the analytic test, not the actual low branch

Apply (4) now as a local test with diagonal function $F^*$. Its zero near $sd=\zeta$ is a holomorphic function $d^*(w)$ on a neighborhood of $\mathcal Q$, by (5) and uniform separation of this simple zero. It satisfies (6) throughout. On the right edge the actual and comparison tests with the plus sign differ by at most $\exp(C_0s+o(s))$ by (12). After division by the actual growing diagonal factor there the error is at most $\exp((C_0-C_1)s+o(s))$. The divided equation in the variable $sd$ has derivative bounded away from zero near the simple root, with the analytic error bounded on a fixed larger disk. Consequently
\[
           s|d^*(w)-d(w)|\le\exp((C_0-C_1)s+o(s))
                              \qquad(\Re w=C_1).                     \tag{13}
\]
The exact minus chord vanishes at $d(w)$. Its derivative with respect to $sd$ near that root has bound $\exp((C_0-c_\zeta C_1)s+o(s))$ by (4),(8) and Cauchy. Hence the following holomorphic function on the rectangle is exponentially small on the right:
\[
  T(w)=\frac{e^{sw}}{D_-(v^*)}
        U_-(B(w),B(w+2d^*(w))),\qquad v^*=w+d^*(w),\qquad
  |T(w)|\le\exp((2C_0-c_\zeta C_1)s+o(s))\quad(\Re w=C_1).
\]
All square roots in $D_-$ can be chosen there, and its modulus and reciprocal cost only $\exp(o(s))$. Elsewhere on the rectangle (1),(4) give the rough upper bound $\exp((C_1+C_0)s+o(s))$.

On the left edge use the genuine minus expansion in (5), which is valid there because $\Re w=-C_1$. The test is now made at the plus displacement (6). The evenness of $I_0$ and oddness of $I_0'$ give
\[
 \begin{split}
    T(w)
      &=-\kappa_- e^{-\zeta}\frac{\zeta I_0'(\zeta)}s
                      (Q_+(w)+Q_-(w))+O(s^{-2})\\
      &=-\kappa_- e^{-\zeta}\frac{\zeta I_0'(\zeta)}s
                       \frac{A'-B'}{A-B}+O(s^{-2}).                  \tag{14}
 \end{split}
\]
The quotient converges to $1/w$ with its derivatives on compact subsets. The sign of $\kappa_-$ is consistent along the left segment by the continuous choices and the local expansion. In particular this term is nonzero and has no fast oscillation left in $w$.

Put $w_*=-C_1+iL$, $a=c_\zeta/(16C_1)$. Integrate $T(w)\exp(a s(w-w_*)^2)$ around the rectangle. On the right edge the exponential multiplier costs at most $\exp(4a C_1^2 s)$, which is absorbed by the right-hand decay. On the two horizontal edges the additional exponent is at most $a s C_1^2(4-H^2)$. Choose $H$ so large that this absorbs the rough upper bound, then $L$ as required above. All three edges contribute exponentially little. On the left the multiplier is the nonoscillating Gaussian $e^{-a s(\Im w-L)^2}$. By (14) the integral along that edge has magnitude comparable with $s^{-3/2}$, since the leading coefficient after multiplication by $s$ at $w_*$ is bounded away from zero and its variation on the Gaussian scale is $o(1)$. This contradicts Cauchy's theorem.

The argument is local in the high normal window. It removes the global holomorphic low-graph premise from the first-zero-scale exclusion of NCV23-axis. It uses only the two signs of the original experiment in the chord tests, with the exact linear plane phase on the high graph. For general mixed incidence the forcing in (3) would contain the additional incident components and the expansions (2),(5) with these phases and amplitudes would not follow. The construction does not exclude a low germ further than every fixed multiple of $\delta/s$, provide a first-scale approach of a prescribed low germ, or establish the required starting cost in every normal window. No assertion concerning the other continuation alternatives is made.
