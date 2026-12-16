# N211. The horizontal exit law is independent of terminal angle in the weak limit

Use NHJ27-lines with the fixed short test and the true marked union, $d=\operatorname{cap} K_n\asymp\ell_n$, $D_n=1+\log(1/\ell_n)=o(\log n)$, exterior map $x=\Phi(z)$, $g(x)=-\log|z|$. Retain the angular coordinate of the contact counting measure
\[
 d\gamma_n(\zeta,Y)=\frac{d\theta}{2\pi}
        \sum_{\substack{y\ {\rm joint\ over}\ \Phi(\zeta)\\ |y|>1}}
                       \delta_{y/n}(dY),\qquad\zeta=e^{i\theta}.
\]
Here $\alpha_n=\|\gamma_n\|$, $f_n=\int\sum\log^+|y|\,d\theta/(2\pi)$ as there. Let $a_0=2/k$. On the sequence of NHJ27-lines, every weak limit of $\gamma_n/\alpha_n$ is
\[
                        \lambda(d\zeta)\,\nu(dY),                     \tag{1}
\]
where $\lambda$ is its own angular marginal and $\nu$ has density $1/(4a_0\cosh(\pi x/(2a_0)))$ on the respective lines $Y=x\pm i a_0$. No uniformity of $\lambda$ or independence of two vertices in a joint diagram is asserted.

Fix $c\in\mathbb C$, $|\Im c|>a_0$. Let $\psi$ equal $(Y-c)^{-1}+1/c$ outside a small disk around $c$ with closure in $|\Im Y|>a_0$, made smooth and bounded inside by a cutoff. For all integers $m$ and every sufficiently large $n$ we have
\[
 \left|\int \zeta^m\psi(Y)\,d\gamma_n\right|
       \le C_c(1+|m|)(C_*/d)^{|m|+1}\frac{f_n}{n}.                  \tag{2}
\]
This divided by $\alpha_n$ is at most $n^{-1+o(1)}$ for $|m|=o(\log n/(1+D_n))$ on the selected sequence. Negative powers are important.

### 1. A trace with two small errors

Use a fixed smooth cutoff $\chi(y)$ vanishing at $|y|\le1$ and equal to one for $|y|\ge2$. Put
\[
        q(y)=\chi(y)\psi(y/n),\qquad
        B_m(z)=z^m\!\sum_{y\ {\rm joint\ over}\ \Phi(z)}q(y).
\]
On compact subdisks away from zero only compact clusters occur. The trace is zero for $|z|<c_*d$ for an absolute $c_*>0$ depending on the experiment. Indeed $|y|\ge1$ gives a fixed upper bound on $|x|$ by R2243, and near zero $\Phi(z)=d/z+O(\ell_n)$. Thus the pole usually preventing negative moments does not enter this trace.

Only two regions contribute to the nonholomorphic terms:
\[
 \begin{array}{c|cc}
     &|\Delta q|&|\partial_{\bar y}q|\\ \hline
  1\le|y|\le2 &O_c(1/n)&O_c(1/n)\\
  y/n\text{ in the disk about }c &O_c(1/n^2)&O_c(1/n).
 \end{array}                                                        \tag{3}
\]
In the first line use $\psi(0)=0$. On regular charts the Laplacian of $B_m$ sums
\[
       z^m (\Delta q)(y)|y'|^2+
                 4m z^{m-1}(\partial_{\bar y}q)(y)\overline{y'} .     \tag{4}
\]
This formula holds distributionally through ramification by pulling back a compactly supported test function to the normalization of each contributing cluster and integrating by parts. Equivalently, the power parametrizations give locally integrable squares of derivatives and no point mass. The trace vanishes in a neighborhood of $z=0$.

Write $F_n(y)=\sum_x g(x)$ over all joint points above $y$. In the first error band
\[
       \int\sum_{1\le|y|\le2}g(x)|y'|^2\,dA(z)
            =\int_{1\le|y|\le2} F_n(y)\,dA(y)\le C f_n,               \tag{5}
\]
by the area change with all marks and the radial mean inequality in NMA26-reciprocal. On the second band the corresponding integral is $O_c(n^2 e^{-c'n})$ by the off-strip estimate for $F_n(nY)$ in NHJ27-lines. That estimate uses the actual plane and full scattered term and holds for every large $n$ in fixed compact subsets exterior to the strip.

An additional elementary estimate needed in (4) is
\[
               \int g(x)\#\{|y|\ge1\}\,dA(z)\le C f_n .               \tag{6}
\]
In fact the count is at most $(\log 2)^{-1}\sum\log^+(2|y|)$. The latter sum is subharmonic in $z$, zero near 0, and its circular means are at most the terminal mean $f_n(1/2)=O(f_n)$. To justify the terminal comparison, the means at $|z|=e^{-\delta}$ are precisely the truncated reciprocal values in NMA26-reciprocal, by (2) there, increasing to the asserted terminal mean. The price estimate at a fixed smaller cutoff follows by (7) there and NMA26-price (2), since all labels on $[1/2,1]$ have negligible expected count, those above 1 but below 2 do as well, and the remaining count is bounded by $f_n/\log2$. Finally integrate $g=-\log|z|$ in the disk.

Use (3)–(6), Cauchy–Schwarz for the one-derivative term and the lower bound on $|z|$ wherever a summand is active. This gives
\[
           \frac1{2\pi}\int g(x)|\Delta B_m|\,dA(z)
            \le C_c(1+|m|)(C_*/d)^{|m|+1} f_n/n .
\]
Apply the disk Green formula at zero up to radius $r<1$ and then let $r\uparrow1$. The trace has radial limits almost everywhere by nonzero terminal values of $\Phi$, local properness and continuity across collisions. The sum of $\log^+(2|y|)$ at these radii converges in $L^1$ by convergence of its integrals and nonnegativity. It dominates the modulus of the trace up to a fixed factor for each fixed $m$ near the outer circle. Thus the angular means pass to the contact law. Restoring the cutoff at $1<|y|<2$ costs at most $C_c f_n/n$ since $\psi$ vanishes at zero. This proves (2).

### 2. Independence

By NHJ27-lines the normalized measures are tight, and any weak limit $\gamma$ has second marginal $\nu$ as specified above. Write $\lambda$ for its first marginal. Since $f_n/\alpha_n=O(\log n)$, (2) gives for every continuous real $B$ on the circle
\[
       \int B(\zeta)\frac{1}{Y-c}\,d\gamma
                      =-\frac1c\int B\,d\lambda,\qquad |\Im c|>a_0 .
\]
Use trigonometric polynomials of both signs and uniform approximation. The limiting law lies on the two lines. Subtract the same relation for $\lambda\otimes\nu$ using $B=1$. This gives a finite real signed measure $\sigma_B$ on the two lines whose Cauchy transform vanishes above and below them.

On a line $c=t+iL$ above the support write $(Y-c)^{-1}$ as $i\int_0^\infty e^{-i\xi(Y-c)}\,d\xi$. This is uniformly absolutely integrable on the two banks. Fourier uniqueness in $t$ implies $\int e^{-i\xi Y}\,d\sigma_B=0$ for $\xi>0$. Use the opposite half-axis below the support for $\xi<0$. The conjugated exponent at $-\xi$ gives a second identity since $\sigma_B$ is real. The two real-axis Fourier transforms on the banks have coefficient matrix with rows $(e^{a_0\xi},e^{-a_0\xi})$ and $(e^{-a_0\xi},e^{a_0\xi})$, invertible for $\xi\ne0$. Continuity at zero and Fourier uniqueness give $\sigma_B=0$. This proves (1).

This separates the high position from the projected exit angle at fixed resolution. It neither forces a positive angular density everywhere nor controls tests depending on a moving neighboring germ. It does not state independence at the fine phase scale of NDT28.