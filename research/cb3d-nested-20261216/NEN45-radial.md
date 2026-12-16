# NEN45-7. A true radial alternative in the disk chart

Under N301, suppose on a final real-axis access there is a persistent ordinary companion and exactly one same-side joint value tending to the same disk endpoint. Write $X=\epsilon r$, $Y=\epsilon q$, $r,q\to1$, $\epsilon=\pm1$. Work in the active collar, so $q<r$. The other opposite disk value $Y_c$ stays compact. The following conclusion does not assume a split collar:
\[
      \frac{1-q}{1-r}\longrightarrow\Lambda\in(1,\infty],
             \qquad \frac{1-r}{r-q}\ \text{has finite variation}.     \tag{1}
\]
To prove it take the symmetric holomorphic function on the whole annulus
\[
            H(X)=\sum_{j=1}^2\frac{X+Y_j(X)}{X-Y_j(X)} .
\]
All summands have positive real part by the active inequality and no singularities at ramification after summation. On the real access each term is real and the compact term is bounded. The real part of $H$ on an outer annulus is the Poisson integral of a finite positive measure on the unit circle plus a harmonic function smooth to that circle, zero there. Indeed the mean on centered circles is affine in log radius and bounded at the outer end. Take a weak subsequential limit of the positive circle measures, solve the Dirichlet problem in subannuli with a fixed interior circle, and pass to the limit. Equivalently the individual angular modes are $c_j r^{|j|}+d_j r^{-|j|}$; subtract the Poisson modes of the limiting measure. The remaining modes $d_j(r^{-|j|}-r^{|j|})$ have exponentially decaying coefficients by evaluation on a fixed interior circle, and the constant mode is a multiple of $\log r$.

Along the radius the Poisson kernel times $(1-r)/(1+r)$ equals
\[
                   \frac{(1-r)^2}{(1-r)^2+2r(1-\cos\theta)}
\]
for angular displacement $\theta$ from the endpoint. This is nonincreasing and its limit is the endpoint indicator. Thus $(1-r)H(\epsilon r)$ has a finite limit and bounded variation. The same is true of $(1-r)$ times the compact term: the two roots are separated, and the bounded monic coefficients and Cauchy imply $|Y_c'|\le C/(1-r)$ on the ray. Solving for $(1-r)/(r-q)$ from $(1-r)(r+q)/(r-q)$ gives (1). A finite $\Lambda$ occurs exactly at a positive endpoint atom.

With the straight physical clearance of N333, put $s=\log x$, $\phi(s)=\log y(e^s)$ when the two points are on this ray, and $a(s)=\log(1-r(e^s))$. On the real access $a'$ is bounded above and below by positive constants. Indeed the univalent inverse disk chart is real there after rotation, with derivative of fixed sign. On disks of radius comparable to $1-r$ it is finite, so Koebe gives one side of the derivative comparison by the distance to the omitted continuum. For the direct map use Schwarz–Pick on a physical disk of radius $c x$ by clearance. Since the distance to the omitted continuum is between $cx$ and $x$, these two estimates give precisely $c_1\le a'\le C_1$. Consequently (1) forces
\[
  \begin{array}{ll}
   \Lambda=\infty &: \phi(s)-s\to+\infty ,\\
   \Lambda<\infty &: 0<c_2\le\phi(s)-s\le C_2<\infty .
  \end{array}
\]
In particular the same-side ratio cannot tend to one, or even have one as a subsequential limit. In the finite case $a(\phi(s))-a(s)$ has finite variation and a limit $\log\Lambda>0$. If $a'(s)$ has a positive limit, or more generally $a(s+t)-a(s)$ has limits for every fixed $t$, the finite case is impossible by NEN45-6. In the latter formulation additivity and the two-sided slope bound make the limiting increments linear, and the bounds permit replacing $t$ by any convergent sequence of increments.

A rough conformal chart need not enjoy this regular variation on a cleared approach. For a model of the defect in inferring a physical opening solely from the radial assertion, take on a local logarithmic sector $a(s)=s+\delta\sin s$ with $0<\delta\ll1$. Then $a^{-1}(a(s)+c)-s$ is periodic nonconstant if $c$ is not a multiple of $2\pi$, although the increment in $a$ has exactly zero variation. The map $e^s\mapsto \exp(a(s))$ is univalent on a sufficiently narrow sector by the positive real derivative in logarithmic coordinates and a bounded imaginary range of width below $2\pi$. This is a local coordinate example only. It supplies no scattering field or global collar. The conclusion leaves the genuinely varying finite opening, the infinite opening and other accesses open.
