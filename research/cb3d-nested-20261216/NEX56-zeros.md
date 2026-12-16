# NEX56-03. A weighted Dirichlet estimate uniform in the number and ramification of moving zeros

Use plane area divided by $\pi$ for Dirichlet integrals. Let $B$ be any finite Blaschke product of positive degree on the unit disk, $h$ holomorphic there, $h/B$ holomorphic, and $P(q)=\log((1+q)/(1-q))$ for $0\le q<1$. For $0<\gamma<1/2$,
\[
 \sup_{z\in\mathbb D}|h(z)| e^{-\gamma P(|B(z)|)}
 \le \sqrt{\frac{\pi}{\sin(2\pi\gamma)}}
 \left(\int_{\mathbb D}|h'(z)|^2 e^{-2\gamma P(|B(z)|)}
                                \frac{dA(z)}{\pi}\right)^{1/2}.     \tag{1}
\]
It suffices here to take $h$ bounded with finite unweighted Dirichlet integral. The argument also gives the same conclusion for $h\in H^2$ with finite displayed integral. The right side does not use the locations of individual zeros. In particular replacing many coincident limiting labels by a reduced zero divisor will be permitted.

## Proof

Disk automorphisms preserve the weighted integral by the conformal change of variables and preserve the hypotheses on $h,B$. Thus evaluate at zero, rotating the value of $B$ so $q=B(0)\ge0$. If $q=0$ the assertion there is immediate. Otherwise $h/B\in H^2$ because $B$ is finite and bounded away from zero near the boundary. Multiplying $h$ on the circle by $\bar B$ and taking the mean gives
\[
     \sum_{n\ge1} h_n\bar B_n=(q^{-1}-q)h(0)
\]
for Taylor coefficients. By radial integration and angular orthogonality the left side is
\[
      \int_{\mathbb D}h'(z)\overline{(B(z)-q)/z}\ \frac{dA(z)}{\pi}.
\]
For the weighted version the product is integrable by the estimate below and Cauchy–Schwarz, and the same identity follows by passage from concentric disks since both coefficient sequences are square summable.

Write $B=\phi_q\circ b$ with $\phi_q(z)=(q-z)/(1-qz)$ and $b(0)=0$. For every fixed radius $r<1$, the angular mean of
$|B-q|^2 e^{2\gamma P(|B|)}$ is at most the corresponding mean for $\phi_q$. Indeed the function $|\eta-q|^2e^{2\gamma P(|\eta|)}$ is subharmonic on the disk by its subharmonic logarithm. Compose with $\phi_q$, take the harmonic majorant with its own data on the radius-$r$ circle and compose with $b$, using $|b(z)|\le|z|$ and the mean identity at zero. Consequently
\[
\begin{split}
 I&=\int_{\mathbb D}\left|\frac{B(z)-q}{z}\right|^2
            e^{2\gamma P(|B(z)|)}\frac{dA(z)}{\pi} \\
 &\le (1-q^2)^2\int_{\mathbb D}
                 \frac{e^{2\gamma P(|\eta|)}}{|1-q\eta|^2}
                                                \frac{dA(\eta)}{\pi} \\
 &= (1-q^2)^2 \int_0^1 \frac{2r}{1-q^2r^2}
                             \left(\frac{1+r}{1-r}\right)^{2\gamma} dr .
\end{split}                                                        \tag{2}
\]
In the inequality use $\eta=\phi_q(z)$ after replacing $B$ in the angular means. Set $u=1-r^2$ and bound $(1+r)^{4\gamma}\le2^{4\gamma}$. The last integral in (2), excluding the factor $(1-q^2)^2$, is at most
\[
 2^{4\gamma}\int_0^\infty\frac{u^{-2\gamma}}{1-q^2+q^2u}\,du
 =2^{4\gamma} q^{4\gamma-2}(1-q^2)^{-2\gamma}
                        \frac{\pi}{\sin(2\pi\gamma)}.
\]
This is the elementary beta integral. Thus
$[q/(1-q^2)]^2 e^{-2\gamma P(q)} I\le\pi/\sin(2\pi\gamma)$,
since $2q/(1+q)\le1$. Apply weighted Cauchy–Schwarz in the coefficient identity to obtain (1).

The formula is unchanged in the right half-plane by using its finite Blaschke products and an arbitrary biholomorphic disk parametrization there. This is an analytic estimate for the varying set of zeros. Applying it to a nonzero physical anchor itself would require such divisibility, which we do not assume.
