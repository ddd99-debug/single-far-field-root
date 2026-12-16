# NHC56-3. A convergent same-source expansion at the actual high survivors

Use NHC56-1 and NHC56-2. N464 now gives both the tail (1) of NHC56-1 and
\[
                  \int_M e^{c_1|b|^{-1/2}}\,d\ell<\infty
                     \quad\text{for some }c_1>0.                   \tag{1}
\]
The conclusion allows $c_1$ arbitrarily small. There is no assumption that it covers the physical source type in an unweighted $L^1$ estimate.

Use the same true source and put $A(Z)=\sum_{j\ge1} a_j Z^j$ with $|a_j|\le C(1+j)^P$ as in NHC56-1. Define the modal analytic functional by
\[
 Q_j[g]=\frac1{2\pi i}\int_{\Gamma_r}
                              \phi(t)^j e^{ikt} g(t)\,dt,\qquad
                   \phi=\psi^{-1}.
\]
Take $C_j(x,y)=Q_j[\cos(kR_t)/R_t]$, and $G_j(x,v)=\sqrt v C_j(x,x+v)$. The subscript $j$ here denotes the *source* index, distinct from the Laurent index of NHC56-2. All signs in the modal sum are taken by the same continuations. Let $\mathcal P_{<m}$ be the ordinary Laurent projection onto $|l|<m$ in $v$, on the full high annulus of NHC56-2. Choose an integer $m\ge1$ with $m/2+1/4>P+1$.

For all sufficiently high actual outputs $|b(\xi)|<r_h$ the following holds a.e., with $x=\psi^*(\xi)$ and $v=\psi(b(\xi))-x$:
\[
 \begin{split}
 G^*(\xi,v)
   &=\left(\mathcal P_{<m}G\right)^*(\xi,v)
      +\sum_{j\ge1} a_j
                \left((1-\mathcal P_{<m})G_j\right)^*(\xi,v),\\
       G^*(\xi,v)&=-\sqrt v\,[e^{ik(2x+v)/2}+S(x,x+v)] .            \tag{2}
 \end{split}
\]
The second equation uses the **actual** high output, with its cosine determination and the matching choice of the weight from the true zero. The entire sine is given by (3) of NHC56-1. In the first equation the series of absolute values is finite a.e. and belongs to $L^p$ on the high marks for some $p>0$. Its tails tend to zero in that $L^p$ sense. The same assertion holds for the first line with the right side evaluated at $v'=\lambda v$ on fixed compact sets $0<\lambda_0\le|\lambda|\le\lambda_1$ if the high cut is chosen sufficiently small. No equality to the plane at $v'$ is asserted. The finite Laurent input and its angular values in (2) are fixed by the physical profile, and in the interior (2) of NHC56-2 expresses all of them by derivatives from just the first two negative orders outside the projection.

## 1. The true one-cut estimate

Use $X=s\xi$, $X$ close to the circle, and $x=\psi(X)$. Fix $0<r_c<s_0<1$ sufficiently near the circle, and take $s_0<s<1$. All relevant low coordinates are bounded. Choose $R_0$ sufficiently large that $|v|>R_0$ puts $y=x+v$ outside the compact inside of $\Gamma_{r_c}$ with a fixed buffer, and that $|v|$ dominates all $|x-t|$ for $t$ on or inside that curve by a factor at least eight.

In the definition of $G_j$, move the contour $\Gamma_r$, $r>s$, to $\Gamma_{r_c}$, with a slit from $t=x$ to $\Gamma_{r_c}$ along $t=\psi(u\xi)$, $r_c\le u\le s$. The only branch point in the swept annulus is $x$. Cauchy on the slit annulus gives an outer-curve integral and the two lips of this slit, because the circle shrinking to $x$ costs $O(\sqrt{|t-x|})$ for fixed $x$. On the swept outer curve the sign is followed continuously from one end of the slit to the other. Apart from $e^{ikt}\phi(t)^j$ the weighted kernel is, with the appropriate sign,
\[
        u_0^{-1/2} L(v,u_0),\qquad u_0=x-t,\qquad
        L(v,u)=(1+u/v)^{-1/2}\cos(k\sqrt{u(v+u)}).                 \tag{3}
\]
This deformation uses the whole cosine of the same compact source. It cannot be applied to an independent correction such as that in NLF55-7.

For each $n\ge0$, the coefficient of $u^n$ in $L$ is a Laurent polynomial in $v$ of degrees between $-n$ and $n$. Indeed expand the cosine as $\sum_{r\ge0}(-k^2)^r u^r(v+u)^r/(2r)!$ and the first factor by its binomial series. Uniformly for $u$ in the required bounded set,
\[
        |(1-\mathcal P_{<m})L(v,u)|
                        \le C_m |u|^m e^{C_m\sqrt{|v|}}            \tag{4}
\]
when $|v|$ is sufficiently large. Subtract the Taylor polynomial through $m-1$ first. On an enlarged fixed $u$ disk, Cauchy and the elementary cosine estimate bound the remainder by the right side of (4). Its finite Laurent projection is bounded using a fixed sufficiently large $v$ circle and costs at most $C_m |u|^m(1+|v|)^m$, absorbed into (4). The lower $u$ powers were killed exactly. On the outer-curve part $|u_0|$ is bounded above and below for $s\ge s_0$ by compact separation of the two chart regions. This part costs $C_m r_c^j e^{C_m\sqrt{|v|}}$.

On the slit define
\[
  H_0(\xi)=1+\left(\int_{r_c}^1|\psi'(u\xi)|^2\,du\right)^{1/2}.
\]
It belongs to $L^2$ by bounded area of the image, and for almost every $\xi$,
\[
                 |x-\psi(u\xi)|\le H_0(\xi)(1-u)^{1/2}.
\]
Applying (4) on the lips and using Cauchy–Schwarz gives
\[
\begin{split}
 &C_m e^{C_m\sqrt{|v|}}H_0^{m-1/2}
         \int_{r_c}^{s} u^j(1-u)^{m/2-1/4}|\psi'(u\xi)|\,du\\
 &\hspace{12mm}\le
 C'_m e^{C_m\sqrt{|v|}}H_0^{m+1/2}
                               (1+j)^{-m/2-1/4}.                 \tag{5}
\end{split}
\]
For the last integral square the first two factors, bound $u^{2j}\le e^{-2j(1-u)}$ and integrate. The same right side absorbs the outer-curve term. This proves the bound uniformly in the input radius $s$ and all large $v$. It holds for fixed transverse derivatives by Cauchy on a high buffer.

## 2. Angular passage, critical exponential cost and the finite terms

For each fixed input in the open collar and any compact family in the high annulus, the modal series before projection equals the true cosine by NHC56-1, with compact convergence. Each projected summand has a radial limit locally uniformly in $v$ for a.e. $\xi$. Indeed use $H_0(\xi)<\infty$ and the integrable majorant in (5) on the slit. For each fixed $u<1$ the moving endpoint $\psi(s\xi)$ tends to $\psi^*(\xi)\in L$, distinct from $\psi(u\xi)\in D$, so the square-root signs continue to a nonzero limit at that $u$. The outer arc has the same compact separation. For $s$ increasing along a fixed ray use the same choice of a determination throughout.

The true finite coefficients have ordinary angular limits and a common finite positive moment on the low collar. By the short tail of N464, the short anchor moduli raised to a small positive exponent have circle means bounded uniformly on the collar. A positive subharmonic power of each such modulus is bounded there by a constant plus the Poisson extension of an $L^2$ function, by taking the exponent smaller, using weak limits on increasing circles and the fixed inner bound as in NOP54-3. The radial maximal inequality, or the arc estimate of NLF55-3 §1, gives a common positive moment for the radial supremum. Take the finite list of short anchors, both signs and determinations. The radial physical leg length is at most a constant plus $H_0$, and the required starting crossings can be put in a fixed compact collar by enlarging $H_0$ to start earlier. N454 at one fixed sufficiently large $v$ circle now gives a common positive moment for the radial supremum of $G$ on that circle. Its finitely many Laurent coefficients have the same bound. Their angular existence follows from ordinary Hardy limits on a sign chart, or from NOP54-3 by weighting on fixed buffered high tests and dividing by the a.e. nonzero weight. The pure graph identity uses the ordinary completion of NLT43. No differentiability of the angular trace in the low variable is assumed.

Finally multiply (5) by $|a_j|\le C(1+j)^P$. The numerical series is summable by choice of $m$. At the actual high marks and all the permitted transverse displacements the dominating random factor is at most
\[
          C H_0(\xi)^{m+1/2} \exp(C_m' |b|^{-1/2}) .
\]
By Hölder and (1) this has a positive moment, choosing $p$ so small that $2pC_m'<c_1$ and $2p(m+1/2)\le2$. The finite part is controlled by the radial supremum already obtained times a polynomial in $1/|b|$, also with some positive moment. This proves (2) and the assertions about the series. The argument dominates the **pointwise sum** by one function in $L^p$, without using a triangle inequality at $p<1$. It does not assert unweighted $L^1$ integrability.

The same-source formulas thus pass from compact pairs to the actual high contacts with finitely many explicitly determined Laurent orders left separate. Evaluation in this sense is available at $\lambda=1$ despite the arbitrary critical exponent. There is no implication that the zero continues to $\lambda\ne1$, nor a sign or a lower bound on an unweighted pressure pairing.
