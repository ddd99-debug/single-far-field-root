# Exact angular matching on two full circles with actual radiation

We test a construction that puts all singularities inside the material common to the two obstacles. In contrast to the disk continuation test, this approach deliberately leaves a singular set in the annulus. The construction would make the two true solutions equal even in the hidden chamber. This requires an additional genuine resonant constraint there. All calculations are at the specified coefficient-one $p=e^{ikz}$, $k>0$. A ring density here designs a candidate field. Its support must be strictly inside both materials when testing a physical completion.

## 1. Geometry and exact consequences

In the mirror plane take circles $r=a,b$, $0<a<b$, and put $N$ distinct carriers at $x=0$, $a<c_1<\cdots<c_N<b$. Use $u=r(\sin\phi,\cos\phi)$. Set
$$
 U=p+\sum_j\int_0^{2\pi}
     \frac{\exp(ik|X-(0,c_j\sin\psi,c_j\cos\psi)|)}
          {|X-(0,c_j\sin\psi,c_j\cos\psi)|}
                 \lambda_j(\psi)\frac{d\psi}{2\pi}.                 \tag{S1}
$$
Use complex periodic distributions of finite order, including ordinary smooth functions. The $4\pi$ normalization has been absorbed, and the FF4 coefficient of the correction is $4\pi$ times the sum of the corresponding Fourier transforms of the measures or distributions, with measure $d\psi/(2\pi)$. The correction is outgoing, even in $x$, and smooth analytic off the carriers. Even densities also preserve $J$. Take the trial walls to cross the plane transversally along these two circles with nonzero finite slope $f_r$ in graphs $x=f(u)$ and with the disk $r<a$ in the hidden component. Require both full walls to avoid every carrier and the carriers to lie in the common material. A zero trace on the whole of one such legal wall would give the prescribed physical solution there and, by reflection, a second physical solution with identical FF4. The return would have $h_I=0$. In particular $U$ in $H$ would vanish on its whole boundary and have two independent real phases there. Independence follows by continuation off the carriers to infinity where a real projection of the traveling wave cannot decay. They would both be $x$-even, and $J$-even for even densities. This mechanism does not stand in for the case of nonzero aperture derivative.

For $F(r,\phi)=U(0,r,\phi)$ it is necessary that
$$
             F=F_r=0\quad\text{at }r=a,b\text{ for every }\phi.   \tag{S2}
$$
Indeed $U_x=0$ by parity and differentiate the true wall trace. At the inner circle this uses the special source-free representation through the hidden chamber. At either circle $R$, suppose $A=F_{rr}(R,\cdot)\ne0$ at a given angle. Write $s=r-R$. The equation gives $U_{xx}=-A$ there and $U_{xxr}=-F_{rrr}-A/R$. Consequently a true graph at that angle has
$$
 f_r=\epsilon=\pm1,\qquad
 \epsilon f_{rr}=-\frac{2 F_{rrr}}{3 A}-\frac{1}{R}.
                                                                    \tag{S3}
$$
Here Taylor expansion gives $F=\tfrac12 A s^2+\tfrac16 F_{rrr}s^3+\cdots$, and the coefficient of $s^3$ in $U(f,r,\phi)$ is $-F_{rrr}/3-A/(2R)-A\epsilon f_{rr}/2$. Thus the quotient must be real. Higher rows likewise remain to be paid.

## 2. A transfer formula retaining the entire azimuth spectrum

For each $m\in\mathbb Z$ let $n=|m|$. Define the modal kernel
$$
 L_m(r,c)=\int_0^{2\pi} e^{-im\phi}
  \frac{\exp(ik\sqrt{r^2+c^2-2rc\cos\phi})}{\sqrt{r^2+c^2-2rc\cos\phi}}
                  \frac{d\phi}{2\pi}.
$$
It depends only on $n$. Set $q=\min(r,c)/\max(r,c)$, $d_n=4^{-n}\binom{2n}n$. As $n\to\infty$, locally uniformly off $r=c$,
$$
       (q^n d_n)^{-1} L_m(r,c)
               = |r^2-c^2|^{-1/2}+O(1/n) .                       \tag{S4}
$$
This estimate holds in every fixed differentiability norm **after** extracting the indicated factors.

Indeed write $R_0=\max(r,c)$ and $\zeta=q e^{i\phi}$. The squared distance is $D=R_0^2(1-\zeta)(1-q^2/\zeta)$. Divide the $n$th Fourier coefficient by $q^n$ to take the Laurent coefficient of $\zeta^n$. For $q^2<|\zeta|<1$ the integrand before projection is
$$
  (1-\zeta)^{-1/2}B(\zeta)+i\,\sin(k\sqrt D)/\sqrt D,\qquad
 B(\zeta)= R_0^{-1}(1-q^2/\zeta)^{-1/2}\cos(k\sqrt D).
$$
Both $B$ and the sine quotient are analytic on an annulus containing the unit circle, uniformly in a fixed complex neighborhood of each separated real pair $(r,c)$, with the branch given by the binomial series. Subtract $B(1)$ and factor out $1-\zeta$ in the difference. The resulting analytic Laurent series has exponentially decreasing coefficients in both directions. Convolution with the coefficients of $(1-\zeta)^{1/2}$, of size $O((1+n)^{-3/2})$ for $n\ge0$, gives an error of this same size. The sine quotient contributes an exponentially small term. This proves (S4) by $d_n\asymp n^{-1/2}$ and Cauchy estimates for the parameters.

## 3. Two-ended interpolation and its cost

For $2p$ rings take the $2p$ rows of values and radial derivatives through order $p-1$ on each of the two circles. Denote this square matrix by $M_n$. For **every** choice of $2p$ distinct radii as above it is invertible at all sufficiently high $n$, with inverse norm $\le C^{n+1}$. This assertion is on the full complex problem.

Within the $a$ rows multiply the interpolated function by $(r/a)^{-n}$ before differentiating. Within the $b$ rows multiply by $(r/b)^n$. These triangular row operations have determinant one and at most polynomial cost for fixed $p$. For any $p$ columns the lower-radius determinant now has the form
$$
    d_n^p\prod_j(a/c_j)^n\,
          [\det(\partial_a^i(c_j^2-a^2)^{-1/2})_{0\le i<p,j}+O(1/n)] .
$$
The displayed leading determinant is nonzero. Replace derivatives in $a$ by derivatives in $a^2$ with nonzero triangular scaling, extract the powers of order $-1/2$ from columns, and use the Vandermonde determinant in $(c_j^2-a^2)^{-1}$. The $b$ determinant has the corresponding nonzero coefficient for $(b^2-c_j^2)^{-1/2}$ and factors $(c_j/b)^n$. Expand the determinant along the first $p$ rows. The unique exponentially largest assignment puts the first $p$ radii at $a$ and the last $p$ at $b$, since the ratio $ab/c_j^2$ decreases strictly. Thus there is no asymptotic cancellation. The inverse bound follows by cofactors. More precisely if $c_p<\sqrt{ab}<c_{p+1}$, divide each column by $d_n\max(a/c_j,c_j/b)^n$ after those row operations. The matrix tends to the block diagonal matrix of the two Vandermonde-type blocks, with exponentially small off-diagonal blocks and $O(1/n)$ errors on the diagonal. The scaled inverse is uniformly bounded for large $n$.

For each fixed $n$ the $2p$ row functions in $c$ are independent on $(a,b)$. Near $c=a$ the row of order zero there has a logarithmic singularity, the row of order $i>0$ has a nonzero leading constant times $(c-a)^{-i}$, and the rows at $b$ are analytic. One can check the asserted asymptotics directly. For the real kernel term use $v=2\sin(\phi/2)$ near $\phi=0$ and distance squared $(c-r)^2+rc v^2$. With constant leading weight the integral of the reciprocal distance over a fixed symmetric interval is $2(rc)^{-1/2}\operatorname{arsinh}(\delta\sqrt{rc}/|c-r|)$. The difference weight has size $O(v^2+(c-r)^2)$ after symmetrizing and including the cosine of the distance. Differentiating $i$ times gives an integrated error bounded by $C_i\int_0^\delta (|c-r|+v)^{1-i}dv$, lower order than the leading singularity. The imaginary part and separated region stay smooth. Eliminate the rows in descending order and repeat at $b$.

It follows that for each $n$ there exist $2p$ evaluation nodes with nonzero determinant. The determinant as a function of ordered nodes is analytic and not identically zero. Choose a box of separated nodes, with the first and last $p$ groups as close to their respective endpoints as desired. The high-order estimates are uniform on its compact closure. Avoid the zero sets of the finitely many remaining determinants in this open box. This is a selection rule using genuine radii, not a choice of different supports for different orders.

Suppose the prescribed jet rows are periodic analytic functions in $\phi$ on both circles. Choose $d>0$ strictly inside their common strip of analyticity. Their coefficients are bounded by $C e^{-dn}$. The same holds after subtracting the exact incident coefficients $i^n J_n(kr)$ and their derivatives. Choose the groups above so $\max(a/c_j,c_j/b)>e^{-d/2}$ for every chosen node. The interpolation gives a common array of densities with
$$
         |\lambda_{j,m}|\le C(1+n)^{p+1} e^{-dn/2}.                \tag{S5}
$$
They are analytic, with normal Fourier convergence of (S1) and all derivatives on the two rings of observation. In case of even data uniqueness preserves evenness in $\phi$. For factorial target bounds $C D^n/n!$ one obtains factorial bounds on the densities even for arbitrarily spaced radii whenever the equations are solvable, since only finitely many modes may fail invertibility. Derivatives of each fixed order of the incident coefficients have the factorial bound by the Bessel power series.

This calculation matches **all** azimuths on both rims. For example one may take $p=4$, prescribe the zero and first rows of (S2), and take any analytic $A_R(\phi)\ne0$ for the second derivative and $A_R(\phi)B_R(\phi)$ with real analytic $B_R$ for the third. Formula (S3) then produces real candidate curvatures. It gives no real sheet beyond these orders. Even the controls satisfying (S5) can grow rapidly as $p$ increases. There is no fixed support or convergent density estimate in a limit of infinitely many radial conditions.

## 4. The four-ring attempt is impossible

For $N\le4$ pad with zero densities at arbitrary new distinct radii to reach four. Take $p=2$. All right sides in the density equations of (S2) are the negative of the actual incident rows. Thus every density has a factorial Fourier bound by §3. Finite exceptional azimuths do not change this conclusion.

Here is precisely the use of the compact-cut proof in R191. The axis is the $x$ axis, transverse radius $r$ and direction $e_z$. For an arbitrary bounded complex axial disk, take $|r|$ large, set the azimuth of the observer to zero, and compute each projection of (S1) using its **single** Fourier mode on each source ring. The outgoing branch of the distance is $r-c_j\cos\psi+O(1/r)$ uniformly in the axial disk. Thus $r e^{-ikr}(U-p)$ has coefficients bounded by $C D^{|m|}/|m|!$, holomorphic even at $1/r=0$. Normal summation at $\xi=e^{i\phi}$ gives an entire angular germ and growth at most $C e^{C(1+|\mu|)}$, with $\mu=(\xi+\xi^{-1})/2$. The conjugate physical germ has the same bounds after removal of the conjugate phase. These are exactly the estimates established in the opening exterior paragraph of R191. That paragraph used a rotational reference to obtain them. Here the source calculation gives them without assuming such a reference.

In detail, in the connected legal fluid the coefficients of the Taylor series in rotation have zero exponential root uniformly on compact complex subcharts at infinity. The three-circle propagation argument of R191 applies on overlapping fluid balls because $U$ is the actual analytic solution there. It propagates this zero root to every compact fluid path, together with periodicity and agreement under small rotations staying in the path charts. If the wall were transverse to the azimuth vector on some chart, it would have the graph $\phi=f(r,x)$. The meridian construction of R191 uses a path in the fluid starting next to this wall at the same meridian, avoids the axis and goes out along a horizontal ray (perpendicular to the axis). It approximates the meridian by rational $r(t)=t+P(1/(1+t))$, $x(t)=H(1/(1+t))$ with its initial point fixed.

The holomorphic products along this path, including the exterior disk, allow the individual compact cut $K$ of R191 in the parameter plane with connected complement containing the positive ray and its endpoint. The wall gives an arc in the common zero set of $W(t,\xi)$ and $\overline{W(\bar t,1/\bar\xi)}$ above an interval of real $t$. The two estimates just verified give
$$
          |t|\le C\exp(C(1+|\mu|)),\qquad
          |\Im(k(\mu-1)t)|\le C(1+|\mu|)
$$
on that common zero set, by multiplying the modulus equations and then taking their ratio. Apply R191, **Compact-cut argument**, with these hypotheses. It first uses the bounded strip tangent comparison on $|\mu-1|\le n$ and the cut ends to bound $t$ independently of $\mu$. Then polynomial separation from $K$ and subharmonic comparison over the $\mu$-fibers force $t$ constant on every irreducible curve component. Local finiteness of the branches contradicts the wall arc. The connected fluid, two actual conjugate phases, and linear dependence on $\mu$ of the exponential bound are essential to this invocation.

Thus a legal physical wall of (S1) in this case would have to rotate about the $x$ axis. Its mirror would rotate too. Equality would then give all rotated incident directions, impossible on a nonempty bounded difference chamber by independence of the distinct planes and its finite-dimensional Dirichlet eigenspace (R191, **Returning to the original pair**). This proves the exclusion. The same last argument applies to any finite number of carriers if every density has a factorial bound as above. Prescribing finitely many jet rows by factorial data without leaving free modes is especially dangerous for this reason.

