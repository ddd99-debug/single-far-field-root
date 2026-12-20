# Infinite azimuthal superpositions and a cylindrical crossing germ

This is an author calculation for the half-turn test. The outgoing correction below is a complete infinite series, not a finite multipole surrogate. The two angular tails can have very different growth. We first prove a physical obstruction on the whole class and then build fields in the class that pass a full-circle crossing test to any prescribed finite order, with exact optical balance. The obstruction applies after arbitrary changes within the class, including the outer part of a proposed wall.

## 1. A one-sided growth test about the incident axis

Keep any prescribed $k>0$ and unit plane $p=e^{ikd\cdot x}$. Let the affine axis be $o+\mathbb R d$. In coordinates based at $o$ use normalized complex spherical harmonics with azimuth $\phi$ about this axis. Let $f_{\ell m}$ be the harmonic coefficients of
\[
                 e^{ik\omega\cdot o}F_D(\omega;d,k)
\]
in the FF4 convention. Suppose some $A,C>0$ and nonnegative numbers $u_m$, $m\in\mathbb Z$, satisfy
\[
 \begin{split}
 |f_{\ell m}|&\le C\frac{A^\ell u_m}{(2\ell+1)!!},\\
 \lim_{m\to\infty}u_{\pm m}^{1/m}&=0.
 \end{split}                                                       \tag{S1}
\]
Suppose for **one** of the two signs, say the positive one, that along some sequence $N_j\to\infty$,
\[
         \log\left(2+\log^+\sum_{m\ge0}u_m N_j^m\right)
                                     =o(\log N_j).                 \tag{S2}
\]
Use zero for $\log^+0$. This includes one tail supported on finitely many modes, a Gaussian tail, or a decay $\exp[-m(\log(m+2))^2]$ on that sign. On the other sign the supergeometric assumption in (S1) is the only rate requirement.

**Theorem.** Under (S1)–(S2) every original legal hard realizer is invariant under **all** rotations about $o+\mathbb R d$. In particular no such column solves (T) for that axis. No star shape, common source sphere, extra observations, or assumption on a second obstacle is used. Conversely a body invariant about this axis satisfies the estimates, since its true column has only $m=0$ and obeys the compact source bound. Thus these angular hypotheses characterize full axial symmetry on attainable columns. They do not give uniqueness between arbitrary fully axial bodies.

The analytic transport below adapts the meridian argument of R193. The subpower comparison is motivated by 50-OT1 and 50-OC2, and the use of opposite angular ends by P177 Proposition 210 and 72-MP8. Those nonaxial arguments have a nonconstant angular phase in the incident plane. It is constant in azimuth here. We use a two-boundary annular comparison for this axial case and do not invoke a nonaxial conclusion.

### Proof. The physical infinity germ

Write $\rho,z$ for cylindrical radius and height, $w=e^{i\phi}$, and $p_c=e^{ikd\cdot o}$. At large complex $\rho$, for $z$ in any fixed bounded complex disk, take $r=(\rho^2+z^2)^{1/2}=\rho+O(1/\rho)$. The true total in the exterior germ has the form
\[
       U=p_c e^{ikz}+\rho^{-1} e^{ik\rho}\mathcal A(\rho,z,w)
\]
with $\mathcal A$ holomorphic for all $w\ne0$ and at radial infinity. On $1\le |w|\le N$ it satisfies
\[
             |\mathcal A|\le C'\left(1+\sum_{m\ge0}u_m N^m\right).  \tag{S3}
\]
To see this, the outgoing harmonic of degree $\ell$ is the spherical Hankel function $h_\ell^{(1)}(kr)$ times the measured coefficient and a factor of modulus $k/(4\pi)$, by separation on any enclosing sphere and the outgoing condition. Evaluation at azimuth zero costs at most $C_0^{\ell+1}$, since the polynomial addition formula at $(\rho/r,0,z/r)$ and its conjugate bounds the squared row norm by $(2\ell+1)P_\ell((|\rho|^2+|z|^2)/|r|^2)/(4\pi)$. Here $P_\ell$ is the Legendre polynomial, at most exponential on a bounded interval by its recurrence. At a general angular parameter the factor is $w^m$. The elementary finite Hankel formula gives, for $|r|\ge S$,
\[
        |kr e^{-ikr}h_\ell^{(1)}(kr)|
               \le e^{2kS}(2\ell-1)!!/(kS)^\ell .
\]
Indeed the absolute values of the polynomial terms at $|r|=S$ in increasing inverse powers have backward ratio $2kS j/((\ell+j)(\ell-j+1))\le 2kS/(\ell-j+1)$. Choose $S$ so $A C_0/(kS)<1/2$ and then the cylindrical cutoff accordingly. The remaining factors $\rho/r$ and $e^{ik(r-\rho)}$ are bounded. Summing first over $\ell\ge|m|$ proves (S3) and normal convergence on every compact angular annulus, including near radial infinity in the variable $1/\rho$.

For the converse assertion in the theorem, the far field is the Fourier integral of the true compact smooth wall charge up to sign. The regular radial function $j_\ell(k|y-o|)$ is bounded by $C (kR_0)^\ell/(2\ell+1)!!$ on a fixed containing ball by its power series. The harmonic row norm on the real sphere is $\sqrt{(2\ell+1)/(4\pi)}$, absorbed by increasing $A$. Invariance at axial incidence implies only $m=0$ by covariance and exterior uniqueness.

### Transport from a hypothetical transverse wall to infinity

For clarity we include the continuation steps for a general smooth physical wall. Let $Q_\alpha$ denote rotation through $\alpha$ about the chosen line, and $X$ its real generator. If $X$ is not tangent to the wall somewhere, a small smooth wall chart is $\phi=g(\rho,z)$ near a point of positive radius. Choose a close fixed angle $\phi_*$ on the true fluid side at this basepoint, still in the chart.

At every fluid point the local $U(Q_\alpha x)$ has a Taylor series in $\alpha$ with holomorphic coefficient functions $X^j U(x)/j!$. The limit superior of the $j$th roots of their suprema on a far complex ball is zero by the entire angular dependence above. This property propagates through the connected true exterior. Along each compact path there is a chain of sufficiently small overlapping complex balls. On the larger concentric chart balls the coefficients are bounded by $C^{j+1}$ by local analyticity and Cauchy's inequalities for small rotation angles. The three-circle inequality along complex lines bounds the supremum on an intermediate ball by a geometric interpolation of the outer and inner suprema. Hence the zero root bound passes to the intermediate ball, and then to the next inner ball. One can take a common small chart radius on a compact path and step by less than one fourth of it. The resulting angular series is entire in $\alpha$ on a fixed local complex neighborhood of each fluid point. Its periodicity follows by the identity theorem in the spatial variable from the far region. The short-angle shift law follows first for small angles by the actual field, then for all complex angles by holomorphic uniqueness. Thus the continuation depends on $w\in\mathbb C^*$ and represents the true field along each short fluid arc. At the chart based at $\phi_*$ it vanishes at $w=e^{ig(\rho,z)}$ for nearby real base variables, by continuity at the real wall.

Choose a fluid path from this chart to a distant horizontal outward ray. Its finite piece may avoid the axis by a small perturbation in the open fluid. Parametrize by $\lambda\ge0$ starting at the chart point, with $\rho_{\rm path}=\lambda+\mathrm{const}$ and $z_{\rm path}$ constant on the ray. Approximate $\rho_{\rm path}-\lambda$ and $z_{\rm path}$ uniformly by real polynomials in $(1+\lambda)^{-1}$, keeping their initial values by a constant correction. These are uniform approximations of continuous functions on $[0,1]$ including the endpoint at infinity. With sufficient accuracy the resulting rational $\rho(\lambda),z(\lambda)$ lift by the original continuous azimuth to a path of positive radius in the true fluid, by clearance on its compact piece and divergence at the end. At complex infinity $\rho(\lambda)=\lambda+O(1)$ and $z(\lambda)=O(1)$.

Along any compact interval of the parameter, nearby fixed base angles may be taken in successive fluid charts. The short-angle shift law gives the same holomorphic angular function on consecutive overlaps, first for real nearby $\lambda$, then for complex $\lambda$. Taking small disks centered along the real interval gives a single branch on a thin complex neighborhood times all of $\mathbb C^*$. Possible loops in the spatial projection are harmless since continuation is in the path parameter. At the far end it agrees with (S3), which applies on a full neighborhood of complex infinity. We may therefore take $D=\mathbb C\setminus K$ connected with $K$ compact, conjugation invariant, such that $[0,\infty)\subset D$ and the resulting function $W(\lambda,w)$ is holomorphic on $D\times\mathbb C^*$. For example take a large closed disk for the cut and remove from it a thin open notch containing its nonnegative radius and extending slightly past zero to the left. Extend this notch through the right edge, with overlap with the exterior of the disk only where the two branches agree. This construction does not use any physical continuation through the material.

Both $W$ and $W^\sharp(\lambda,w)=\overline{W(\bar\lambda,1/\bar w)}$ vanish over each sufficiently small real $\lambda\ge0$ at the azimuth of the transverse wall. At large $|\lambda|$ the outgoing and conjugate expressions take the form
\[
  W=p_c e^{ikz(\lambda)}+\lambda^{-1}e^{ik\lambda} A_+(\lambda,w),
 \quad
  W^\sharp=\overline{p_c} e^{-ikz(\lambda)}+
                  \lambda^{-1}e^{-ik\lambda} A_-(\lambda,w).
\]
The extra bounded factors preserve (S3) for $A_+$ on $1\le |w|\le N$ and for $A_-$ on $1/N\le |w|\le1$.

### Common zero curves on the angular annulus

The common zero set is proper, since on the positive ray at large radius the incident plane has modulus one and the outgoing term decays. Its local dimension is at most one. At its points with $|\lambda|$ large the exact product of the two equations gives $|\lambda|^2=|A_+ A_-|$. Consequently $|\lambda|$ is bounded over any compact angular annulus, including $|w|=1$. Let $C_1\ge1$ bound $|\lambda|$ both there and on $K$.

For $N=N_j$ take $L=L_j\ge 8 C_1$ so that $\log L_j=o(\log N_j)$ and, on all common zeros,
\[
  \Im\lambda\le L\quad(1\le|w|\le N),\qquad
 -\Im\lambda\le L\quad(1/N\le|w|\le1).                             \tag{S4}
\]
Indeed the first equation and (S3) bound $k\Im\lambda$ above by a constant plus $\log^+\sum_{m\ge0}u_m N^m$ at large radius, since $z(\lambda)$ is bounded. The other equation gives the second inequality. Increase the constant for bounded radius. No upper bound at the uncontrolled angular end of each individual amplitude is needed.

Let $Y$ be an irreducible one-dimensional common zero component. On the outer annulus set
\[
                   q=\frac{\lambda}{2iL-\lambda}.
\]
By (S4) it has modulus at most one. At the inner circle and at all cut limits $\lambda\in K$, its modulus is at most $C_1/L$. On the portion of $Y$ with $1\le |w|\le N$ the logarithmic comparison yields
\[
        \log |q|\le \left(1-\frac{\log|w|}{\log N}\right)
                                                       \log(C_1/L).
\]
For each fixed annulus the closure is bounded by the product estimate, and additional limits away from the angular boundaries can only lie on $K$. A positive interior excess would contradict the maximum principle on local analytic branches. More explicitly one can add a sufficiently small positive multiple of $|\lambda|^2+|w|^2$ to a strictly positive excess test and keep its maximum above the boundary bounds. Its pullback to each nonconstant local holomorphic parametrization is strictly subharmonic off isolated critical points and has no interior maximum, including at a ramification point. The local parametrizations here can be obtained by Weierstrass preparation and a finite power covering of the punctured coordinate disk, which separates the roots off the discriminant and gives removable bounded branches at the center. This comparison also covers a component with constant angular coordinate.

For $1\le |w|\le\sqrt N$ we obtain $|q|\le\sqrt{C_1/L}<1/2$ and hence $|\lambda|\le4\sqrt{C_1 L}$. On the inner annulus apply the same proof with $1/w$ and $-\lambda$. Therefore
\[
            |\lambda|\le4\sqrt{C_1 L_j}
                  \qquad (N_j^{-1/2}\le|w|\le N_j^{1/2})           \tag{S5}
\]
on $Y$. In particular $\log^+|\lambda|=o(\log N_j)$ throughout those annuli.

We show $Y$ has constant $\lambda$. Pick $(\lambda_0,w_0)\in Y$ and a polynomial $Q$ with $\sup_K|Q|\le1$ and $|Q(\lambda_0)|>1$. Such separation follows from connectedness of the complement of $K$. For a direct proof, $1/(z-\lambda_0)$ on $K$ can be uniformly approximated by polynomials by moving the pole along a path to infinity in that complement. At a sufficiently far point the geometric series works. Moving back in finitely many steps each shorter than half the current distance to $K$ uses the geometric series in the inverse of the old denominator and polynomial approximation of its powers. Subtracting $(z-\lambda_0)$ times the approximation from one and rescaling gives $Q$.

On $\mathbb C^*$ define the supremum over each $w$ fiber of $Y$ of $\log^+|Q(\lambda)|$, with floor zero also on empty fibers. It is upper semicontinuous and finite by the compact-annulus bound and the value zero on cut limits. It is subharmonic by comparison on any closed disk contained in $\mathbb C^*$. A harmonic majorant on its boundary is nonnegative throughout that disk, so the comparison with $\log |Q|$ on the curve uses the same maximum argument, including at the cut. The circular maximum of this subharmonic function is convex in $\log|w|$ by logarithmic harmonic interpolation. By (S5) it is $o(\log N_j)$ on both ends $\log|w|=\pm\tfrac12\log N_j$. A nonzero secant slope of a convex function would contradict one of these bounds. Thus the circular maximum is constant and positive. It is attained at an interior point of $Y$ by compactness and the zero cut floor. The maximum modulus principle makes $Q(\lambda)$ constant on the irreducible component and hence $\lambda$ constant.

Finally each isolated zero and each one-dimensional component thus accounts for only one $\lambda$. Equivalently, in a small chart there are only finitely many local branches and on each $\lambda$ is constant. Second countability gives at most countably many projected values. This contradicts the interval of common zeros coming from the transverse wall. Therefore $X$ is tangent everywhere and its flow on the complete compact wall leaves the wall invariant. The material itself is invariant too, since a rotation path from an interior point cannot hit an invariant boundary. This proves the theorem.

## 2. A cylindrical crossing model with a genuinely infinite correction

We test the obstruction by building data with a prescribed non-flat signed root pair around a whole crossing circle. Set $k=1$, $d=e_Z$, $o=0$, $R=8$, $r_c=2$. Take $X,Y,Z$ real, $\rho_X=\sqrt{Y^2+Z^2}$, $s=R/r$, $\chi=u_X$ and $u=(\chi,\sqrt{1-\chi^2}\sin\phi,\sqrt{1-\chi^2}\cos\phi)$. Here $\phi$ is the meridian angle about $X$, while $m$ always denotes the azimuthal index about $Z$. The half-turn sends $(\chi,\phi)$ to $(-\chi,-\phi)$.

Use the real cylindrical Helmholtz solution
\[
   W=\cos X+b(\rho_X),\qquad b''+\rho_X^{-1}b'+b=0,\qquad
                   b(R)=-1,\quad b'(R)=0 .
\]
This is analytic near the circle $X=0,\rho_X=R$. Its quadratic term there is $\tfrac12((\rho_X-R)^2-X^2)$, since $b''(R)=1$. Thus it has two local real radial sheets exchanged by the half-turn. In $(s,\chi)$ they have leading terms $s=1\pm\chi+O(\chi^2)$. The cylindrical standing wave is used only for its local data. It is not an incident field or an outgoing correction.

**Construction.** For any fixed integer $d_0\ge4$, one can choose a single actual pure-plane plus outgoing field $U$ with even $m$, satisfying the FF4 optical identity, and
\[
 \begin{split}
   U(s,0,\phi)&=W(s,0,\phi)+O((s-1)^{d_0+1}),\\
   U_\chi(s,0,\phi)&=W_\chi(s,0,\phi)+O((s-1)^{d_0+1})=O((s-1)^{d_0+1}).
 \end{split}                                                       \tag{S6}
\]
These identities hold on the entire circle, with holomorphic remainders. Both azimuthal tails about $Z$ are infinite. One has the growth (S2), while the other can exceed every finite-order bound in the normalized near-field angular expansion. The construction also gives a uniform two-root contour near that circle, with roots agreeing with those of $W$ up to $O(|\chi|^{d_0})$. Nevertheless no adjustment within (S1)–(S2) can give a full real nonsymmetric wall. Unlike a defect at a selected cap, this last obstruction does not require a cap location, a target wall beyond the one in (T), or a bound on the data norm.

### Keeping the corrective azimuths inside a finite band

Let $D=d/dv$ for the variable $v=u_Z$. Write $N_n^{(q)}(v)$ for $D^q P_{n+q}(v)$ divided by its value at one. Those normalizations are nonzero by the Legendre recurrence. The normalized polynomials have
\[
   vN_n^{(q)}
   =\frac{n+2q+1}{2n+2q+1}N_{n+1}^{(q)}
                  +\frac{n}{2n+2q+1}N_{n-1}^{(q)}.                 \tag{S7}
\]
The final term is omitted for $n=0$. This follows by differentiating the Legendre generating function, which gives $D^q P_{n+q}$ proportional to the coefficient of $z^n$ in $(1-2vz+z^2)^{-q-1/2}$. Logarithmic differentiation gives the three-term recurrence, and at $v=1$ the generating function is $(1-z)^{-2q-1}$. Also $|N_n^{(q)}(v)|\le1$ for real $|v|\le1$, since at $v=\cos\psi$ one factors the generating function as the product of two binomial series at $ze^{i\psi}$ and $ze^{-i\psi}$, both having positive coefficients before the phase factors. By (S7), every monomial $v^k$ is a positive combination of the normalized polynomials of degrees at most $k$, with coefficients summing to one.

Use two row indices $j=0,1$, corresponding respectively to value and $\chi$ derivative at $\chi=0$. Fix $M\ge1$. We need a degree-$\ell$ spherical harmonic, even under the prescribed half-turn, with the selected row
\[
                   u_Y^j N_n^{(M+2j)}(v),\qquad
       \ell=n+2a+2j,\quad 0\le a\le M,                            \tag{S8}
\]
the other row zero, and only $|m|\le 2M+2j$ about $Z$.

Here is a direct verification. In row zero take the real cosine harmonics of orders $2p$ about $Z$, and in row one the sine harmonics of orders $2p+2$. The former are even under $X\mapsto-X$ and the latter odd. In row one differentiating the sine at $X=0$ contributes a nonzero constant divided by $u_Y$, since the azimuth about $Z$ has $\chi$ derivative $-1/u_Y$ there. Thus, removing $u_Y^j$ from the selected row and nonzero numerical factors, the available polynomials are
\[
                (1-v^2)^p D^{2p+2j}P_\ell(v),\qquad
              0\le p\le\min(M,\lfloor(\ell-2j)/2\rfloor).
\]
The formula extends polynomially through the poles. By the differentiated Legendre equation
\[
 (1-v^2)D^{q+2}P_\ell
   =2(q+1)vD^{q+1}P_\ell-
                  [\ell(\ell+1)-q(q+1)]D^qP_\ell ,
\]
their span is the span of $v^pD^{p+2j}P_\ell$ in the same range. Indeed iterating gives a triangular relation with nonzero diagonal. The identity $DP_{\ell-1}=vDP_\ell-\ell P_\ell$ gives another triangular change to $D^{p+2j}P_{\ell-p}$. Their degrees are $\ell-2p-2j$. If $\ell<2M+2j$ these span all polynomials of the given parity through $\ell-2j$. Otherwise repeatedly use
\[
 (2b+1)D^qP_b=D^{q+1}P_{b+1}-D^{q+1}P_{b-1}
\]
to put each derivative order $p+2j$ at the common order $M+2j$. The resulting basis has the same degrees $\ell-2p-2j$ and a nonzero triangular diagonal, since at each step the first term preserves degree and the second lowers it by two. This contains (S8).

Importantly the harmonic lift in (S8) costs at most a fixed power of $1+\ell$, uniformly in $M$. To see this, switch to an orthonormal harmonic basis about $X$. On the $\chi=0$ great circle the row map is diagonal in its own Fourier variable $\phi$, separately on even and odd reflection subspaces. For order $b\ge0$ of the same parity as $\ell$, the squared value factor is
\[
 \frac{2\ell+1}{4\pi}\,
   \frac{\binom{2n_1}{n_1}}{4^{n_1}}
   \frac{\binom{2n_2}{n_2}}{4^{n_2}},\qquad n_{1,2}=(\ell\pm b)/2 .
\]
This follows by evaluating the associated Legendre polynomial at zero. For the other parity the derivative has the squared value factor at degree $\ell-1$ multiplied by $(\ell^2-b^2)(2\ell+1)/(2\ell-1)$ by the associated Legendre derivative identity. Negative orders have the same bounds. Since $\binom{2n}{n}/4^n\ge1/(2n+1)$, the reciprocals of all nonzero factors cost only fixed powers. Parseval on the circle and $|u_Y^j N_n^{(M+2j)}|\le1$ give the asserted norm. This avoids dependence on a growing triangular change-of-basis condition number.

### A field with both untruncated tails

Begin with the unit plane and the outgoing monopole $i\lambda e^{ir}/(4\pi r)$, $3\pi\le\lambda\le5\pi$. Add the seed
\[
 v_{\rm seed}=\delta\sum_{\substack{m\ge2\\m\ \rm even}}
  \left[A_m(u_X+i u_Y)^m+B_m(u_X-i u_Y)^m\right]
                           \frac{h_m^{(1)}(r)}{h_m^{(1)}(R)},
\quad
 \begin{cases}
 A_m=\exp[-m\log^2(m+2)],\\
 B_m=\exp[-m\sqrt{\log(m+2)}].
 \end{cases}                                                       \tag{S9}
\]
These are homogeneous harmonic restrictions of degree $m$. Both sequences are supergeometric, so every fixed complex radial compactum off zero and bounded angular chart has normal convergence with derivatives, by the Hankel formula. At $\chi=0$, after removing $u_Y^j$, the two rows of the numerator use polynomials proportional to $(1-v^2)^{m/2-j}$ with factors at most $m+1$. The same holds with an additional polynomial cost in $m$ for each fixed $s$ derivative near one. Thus their entire functions of $v$ have absolutely summable Taylor coefficients with every exponential weight. The same holds for the incident plane and its fixed radial derivatives in row zero. Its row one vanishes.

Choose $\delta>0$ small enough that the seed far field has supremum below $1/20$ and $|v_{\rm seed}|<1/16$ for $r\ge9$. These choices follow by absolute convergence of the seed and the following uniform estimates, also used below. Write
\[
 h_\ell^{(1)}(r)=-i(2\ell-1)!!\,r^{-\ell-1}H_\ell(r).
\]
Then $H_\ell(r)\to1$ uniformly on compact disks and with fixed derivatives there. Indeed $H_\ell=e^{ir}\sum_{m=0}^{\ell}(-ir)^m/m!\prod_{a=0}^{m-1}2(\ell-a)/(2\ell-a)$ by the finite Hankel formula, and the products are at most one and tend to one for fixed $m$. The real denominators are nonzero by the Bessel Wronskian. For large $\ell$, $1/|h_\ell^{(1)}(R)|\le 2R^{\ell+1}/(2\ell-1)!!$. The polynomial in $1/r$ giving $r e^{-ir}h_\ell^{(1)}(r)/h_\ell^{(1)}(R)$ has modulus bounded by $C(8/9)^\ell$ on $|1/r|=1/9$ by that same estimate on $H_\ell$, hence in the entire disk by the maximum principle.

### Exact payment for the two rows

Choose a large integer $L$ and let $M=L+d_0$. For each $j=0,1$ prescribe the jets of the difference needed between $W$ and the present field in (S6), removing $u_Y^j$. Expand these in $N_n^{(M+2j)}$ using (S7). For each derivative order through $d_0$ the resulting coefficients $d_{jn}$ of that row, interpreted as a vector of Taylor coefficients in $s-1$, satisfy
\[
                \sum_{n\ge0}D_0^n |d_{jn}|\le C_{D_0}
                            \qquad(D_0\ge1) ,
\]
uniformly in $L$ and $\lambda$. In fact each such sum is bounded by the corresponding absolute Taylor sum in $v$ by the positive monomial expansion. The cylinder model in these rows is independent of $v$. In row one the removed factor poses no singularity at the poles by the polynomial formulas.

For fixed $n,j$ take $\ell_q=n+2(L+q)+2j$ for $0\le q\le d_0$. Let $Y_{jnq}$ be the degree-$\ell_q$ lift (S8), using $a=L+q$. Solve for $x_{jnq}$ by matching the $d_0+1$ Taylor coefficients of
\[
     \sum_{q=0}^{d_0} x_{jnq} s^{\ell_q+1}
                    H_{\ell_q}(R/s)/H_{\ell_q}(R)
\]
to $d_{jn}$. Divide both sides by $s^{n+2L+2j+1}$ before extracting Taylor coefficients. The matrices then converge uniformly in $n,j$ as $L\to\infty$ to $(\binom{2q}{i})_{0\le i,q\le d_0}$. The limit is invertible by polynomial interpolation at the distinct numbers $2q$. Take $L$ large enough for a uniformly bounded inverse. The transformed right side costs only $C(1+n+L)^{d_0}|d_{jn}|$. Thus the correction
\[
          v_{\rm pay}=\sum_{j,n,q}x_{jnq}
                       \frac{h_{\ell_q}^{(1)}(r)}{h_{\ell_q}^{(1)}(R)}
                                      Y_{jnq}(u)
\]
satisfies both rows exactly, with normal convergence and derivatives in each bounded angular chart and on compact radial sets away from zero. The uniform polynomial cost of the harmonic lift, the harmonic row estimate under complex rotations, and the exponential-weight summability above justify these claims. At $r_c$ the ratio costs at most $C(R/r_c)^{\ell_q+1}$, with the same estimate for the seed. Thus the true coefficient data on the inner sphere are square summable. There are only even $Z$ azimuths. The polynomial bounds in $1/r$ at infinity give normal convergence of $r e^{-ir}(v_{\rm seed}+v_{\rm pay})$ there, angularly smooth on the real sphere, proving the three-dimensional Sommerfeld condition and the usual FF4 formula with multiplier $4\pi(-i)^{\ell+1}/h_\ell^{(1)}(R)$ on the terms written at $R$.

The far field of $v_{\rm pay}$ tends to zero uniformly as $L\to\infty$, since all its degrees are at least $2L$, the FF4 multipliers have double-factorial decay and the other costs grow at most polynomially times the uniformly summable data. Likewise $v_{\rm pay}$ tends uniformly to zero on $r\ge9$ by the factor $(8/9)^{\ell_q}$. Choose $L$ so the two suprema are $<1/20$ and $<1/16$, respectively, for all $\lambda$ in the given interval. The full optical defect
\[
                   \|F\|_2^2/(16\pi^2)-\Im F(e_Z)
\]
differs from $\lambda^2/(4\pi)-\lambda$ by at most $(2\lambda/10+1/100)/(4\pi)+1/10$. It has opposite signs at the two endpoints. Taking any zero by continuity gives (S6) and the asserted flux condition. The incident coefficient has remained one.

At all $|m|>2M+2$ the only nonzero terms of the entire angular correction are the two seed tails. These prove (S1) with $u_m=A_m$, $u_{-m}=B_m$ at the large even indices, zero at odd indices and suitable finite values for the low indices, after absorbing polynomial factors in $A^\ell$. For (S2), split the sum at $m=\exp(\sqrt{2\log N})$. The larger terms in index have $A_m N^m\le N^{-m}$, and the logarithm of the smaller-index sum is $O(\exp(\sqrt{2\log N})\log N)$ with a constant for the finitely many adjusted modes. This gives (S2) even without a sparse subsequence. On the other hand the negative end of the actual outgoing amplitude at any fixed real $r>R$ on the equatorial orbit $u_Z=0$ is of infinite order. Indeed on $|w|=N^{-1}$ the maximum modulus bounds below each negative Laurent coefficient times $N^m$. For $m$ an even integer nearest $N^b$ with any fixed $b>0$, the logarithm of this lower bound is
\[
          m(\log N-\sqrt{\log(m+2)}+\log(R/r))+O(1).
\]
This uses the $H_m$ estimate and (S9), with the finite-band payments absent there. The two-end comparison in §1 does not require a finite order at this end.

### Roots, walls and the remaining range

By the exact spherical-coordinate Helmholtz equation
\[
  s^2U_{ss}+(1-\chi^2)U_{\chi\chi}-2\chi U_\chi+
                 (1-\chi^2)^{-1}U_{\phi\phi}+R^2 U/s^2=0 ,
\]
the two Cauchy rows (S6) imply $U-W=O((|s-1|+|\chi|)^{d_0+1})$ locally uniformly in the full real circle parameter. Indeed the recurrence for each next $\chi$ coefficient differentiates in $s$ at most twice, and angular derivatives preserve the vanishing degrees since the given jets hold identically along the circle. The quadratic term common to $U,W$ is $R^2((s-1)^2-\chi^2)/2$. For a uniform contour choose $\eta>0$ sufficiently small that on $|s-1|=\eta$ the higher Taylor terms of $U(s,0,\phi)$ are bounded by $R^2\eta^2/8$, using the convergent series on a fixed larger disk. Shrink the $\chi$ interval until the change in $U$ there is at most $R^2\eta^2/8$. The modulus margin is $R^2\eta^2/4$ and Rouché counts exactly two roots including the merger. Substitution $s=1+\chi y$ and division by $\chi^2$ reduces at zero to simple roots $y=\pm1$. Analytic implicit inversion gives unique labeled branches and the comparison to the real model branches to order $O(|\chi|^{d_0})$ in $s$. The half-turn interchanges the labels since it reverses $\chi$.

For a global real test take the midpoint and signed half-gap of the real cylinder branches near $\chi=0$, with half-gap starting as $\chi$. Blend with a smooth even cutoff to $\mu=1,\ H=\chi/4$ outside a small strip, maintaining $\mu\pm H\in(1/2,3/2)$ and $H/\chi\ge1/4$. Use radii $R/(\mu\pm H)$. The two solids are smooth positive radial balls about the origin, exchanged by the half-turn, with connected exteriors. The materials contain $r\le r_c$ with a strict margin. Their common exterior is connected, their difference room has the hemisphere times interval parametrization, and the single crossing $\chi=0$ is regular including both fixed poles. It is orthogonal since $\mu=1$, $\nabla\mu=0$, $|\nabla H|=1$ on that circle. The symmetric difference volume is bounded below by
\[
       \frac{R^3}{3}\int_{|\chi|\ge1/2}
        \left|(1+\chi/4)^{-3}-(1-\chi/4)^{-3}\right|\,dS>0 .
\]
These are real test graphs. The true physical totals of these solids have not been identified with the constructed field. Indeed on $|\chi|\ge1/2$ one radius exceeds $9$, where the constructed field has modulus $>1-1/8-5/36>2/3$. More generally the theorem excludes **every** nonsymmetric legal wall for these data in the required sense. If an entire such wall outside the source sphere were zero, outgoing uniqueness would identify the column with its physical one, contradicting §1.

The uniform finite-band payment shows that one may change the real crossing model to high local accuracy without changing either asymptotic azimuthal tail. The global obstruction survives any such alterations preserving (S1)–(S2). To continue a counterexample search one must leave this class, for example by losing entire angular continuation or by paying greater growth at both ends. The argument does not exclude the general even-azimuthal spectrum, the general half-turn problem, or the full CB problem.
