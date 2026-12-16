# N-AD. Positive Whittaker density of every annihilating parabolic derivative

Research lemma. It concerns complete cylindrical slices in the Hopf lift, including slices through the larger body when the field of the smaller body is used. It does not assert a sign after a slice has been cut at a true wall.

Choose any focus $c$ on the rotation axis. Write $r=|X-c|$ in physical space, $z=d\cdot(X-c)$, $\rho$ for distance from the axis,
\[
 x=r-z,\qquad y=r+z,\qquad \rho=\sqrt{xy},\quad
 p=e^{ik d\cdot c}e^{ik(y-x)/2}.
\]
Thus the variables of 75-FH4 are $x=|b|^2$, $y=|a|^2$. Let $u$ be the true pure total of the inner axial body and $w=u/p$. For $n=1,2,\ldots$ put
\[
 H_n(x,y)=y^{n/2}p\,\partial_y^n w,\qquad
 X_A=\max_{\bar A} x.
\]
The first one is $\sqrt y\,(v+T Y)/2$ in N46, with $T=\sqrt{x/y}$, $Y=u_\rho$, $v=u_z-iku$. In these coordinates $Y-Tv=2T p\,\partial_x w$. No reciprocal factor is used in that last formula.

For $x>X_A$ use the whole Hilbert space $L^2((0,\infty),dy)$ in the complementary variable. Let
\[
 B_n=-\partial_y y\partial_y-k^2y/4+n^2/(4y)
\]
with a selfadjoint realization from the compactly supported smooth core. If $P$ is any spectral projection of $B_n$, then
\[
 E_{n,P}(x)=\|P H_n(x,\cdot)\|_2^2
\]
is either identically zero or a strictly completely monotone function on $(X_A,\infty)$. In particular $(-1)^j\partial_x^j E_{n,P}(x)>0$ for every $j\ge0$ in the nonzero case. The assertion extends to any fixed finite linear combination of the fields obtained at different axial foci on the intersection of their complete-slice half-lines. It gives matrix positivity for those data, not for translations of zero extensions across a wall. No analytic real-wall assumption is needed.

## Field, axis, and spectral reduction

The weighted equation is
\[
 (\partial_x x\partial_x+\partial_y y\partial_y+k^2(x+y)/4)u=0.
\]
It follows either directly from $\rho,z$ or by radial reduction in each of the two lift planes. Gauging by $p$ gives $xw_{xx}+(1-ikx)w_x+yw_{yy}+(1+iky)w_y=0$. Differentiate $n$ times in $y$ and multiply by $p y^{n/2}$. The result is
\[
 ((x\partial_x)' + k^2x/4 + ink/2 - B_n)H_n=0,                 \tag{1}
\]
where the first operator is $h\mapsto(x h')'$.

The actual outgoing layer expansion has, uniformly at $x+y$ large,
\[
 w=1+ e^{ikx}\frac{1}{x+y}a\left(\frac{y-x}{y+x},\frac1{x+y}\right)
\]
for a smooth profile including both angular endpoints. Constant phase factors are in $a$. This follows by expanding the distance from a compact smooth wall at infinity and using the rotational invariance of the resulting smooth angular functions. In an axial endpoint chart, smooth invariant functions are smooth in the squared transverse radius by even Taylor expansion with remainder, which justifies the same estimates up to the endpoints. In particular $|H_n|\le C_n y^{n/2}(x+y)^{-1-n}$ at the far end and $H_n$ is square integrable in $dx\,dy$ on each $x>x_0>X_A$. On compact $x$ intervals there the same decay in $y$ holds after two $x$ derivatives, and $H_n=O(y^{n/2})$ times a smooth factor at $y=0$ by the genuine axis regularity.

For completeness, the real symmetric minimal operator has equal deficiency indices by conjugation and admits a selfadjoint extension. The actual $H_n(x,\cdot)$ belong to the closure of the minimal domain, so any such extension suffices. To check this use (1) for the square-integrable differential expression. At infinity a cutoff from $R$ to $2R$ gives commutator terms controlled by the tails of $H_n$ and $\partial_yH_n$, using the same expansion. At zero use a smooth cutoff between $\epsilon^2$ and $\epsilon$ linear in the scaled logarithmic variable before smoothing. Its first derivative is $O(1/(y|\log\epsilon|))$, and $(y\chi')'=O(1/(y|\log\epsilon|^2))$. The commutator is $O(y^{n/2-1}/|\log\epsilon|)$ there, tending to zero in $L^2$ even for $n=1$.

Apply the spectral theorem in $y$, writing $\lambda$ for the real spectral parameter, allowing multiplicity. Equation (1) becomes, on almost every spectral fiber,
\[
 (x g')'+(k^2 x/4-\lambda+ink/2)g=0 .                       \tag{2}
\]
For example first restrict to bounded spectral intervals, test in $x$ against a countable dense collection of smooth compactly supported functions, and use Fubini. The distributional equation gives classical solutions on the fibers. Their $x$-tails are square integrable by Fubini. Scalar fiber coordinates may equivalently be obtained on the countable cyclic summands of a spectral representation.

## The only square-integrable branch

Set $a=(n+1)/2+i\lambda/k$. A convenient explicit scalar solution of (2) is
\[
 g_\lambda(x)=e^{ikx/2}\int_0^\infty e^{-kxt}
                            t^{a-1}(1+it)^{-a}\,dt .           \tag{3}
\]
All powers on the positive integration path are principal. Indeed if $q=kx$ and $f(t)=t^{a-1}(1+it)^{-a}$, then $(t(1+it)f)'=(a+it)f$. Integration by parts gives the equation for the Laplace transform, equivalently (2). This differs by a nonzero scalar from the usual outgoing Whittaker or confluent hypergeometric normalization.

At infinity $g_\lambda=e^{ikx/2}\Gamma(a)(kx)^{-a}(1+O(x^{-1}))$ for each fixed $\lambda$. This follows by scaling the integral and expanding the smooth factor at zero, with the corresponding differentiated expansion to arbitrary finite order for the nonoscillatory factor. A second solution on the tail is $g_\lambda(x)\int_{x_0}^x [t g_\lambda(t)^2]^{-1}dt$ with $x_0$ sufficiently large. Integration by parts twice in the oscillation $e^{-ikt}$ gives a leading nonzero multiple of $e^{-ikx/2}x^{a-1}$, with smaller relative error. In detail the nonoscillatory integrand after removing the exponential has magnitude comparable to $x^n$, with the first two derivatives $O(x^{n-1})$ and $O(x^{n-2})$. The lower endpoint and remainder are $o(x^n)$, including $n=1$. This solution cannot be in $L^2$ for $n\ge1$, and (3) is therefore the sole admissible branch up to scalar. Nonvanishing of its gamma factor uses the standard Euler gamma function on $\Re a>0$.

## A positive Laplace density

Multiplying (3) by its conjugate and setting the sum of the two Laplace variables equal to $s$ gives
\[
 |g_\lambda(x)|^2=\int_0^\infty e^{-kxs}D_{n,\lambda}(s)\,ds .
\]
The convolution density has the following strictly positive expression for every $s>0$, with $\tau=\lambda/k$:
\[
 D_{n,\lambda}(s)=
 \frac{|\Gamma(a)|^2}{\Gamma(n+1)}
 \frac{s^n e^{2\tau\arctan s}}{(1+s^2)^{(n+1)/2}}
 \sum_{j=0}^\infty
 \frac{|(a)_j|^2}{(n+1)_j j!}
       \left(\frac{s^2}{1+s^2}\right)^j .                    \tag{4}
\]
To see this set $t=sv/(1+v)$ in the convolution. After the factor $s^n$ its integral becomes
\[
 \int_0^\infty v^{a-1}(1+(1+is)v)^{-a}(1-is+v)^{-\bar a}\,dv .
\]
Set $w=(1+is)v$ and rotate the ray back to the positive axis. The algebraic prefactor is $(1+is)^{\bar a-a}$. The two other factors are $(1+w)^{-a}(1+s^2+w)^{-\bar a}$, with their powers continuous in this closed sector. The integrals on the small and large circular arcs vanish since $\Re a>0$ and the integrand at infinity is $O(|w|^{-1-\Re a})$. Now $r=w/(1+w)$ gives
\[
 (1+is)^{\bar a-a}(1+s^2)^{-\bar a}
 \int_0^1 r^{a-1}(1-r)^{\bar a-1}
       (1-rs^2/(1+s^2))^{-\bar a}\,dr .
\]
Expanding the last factor and using the beta integral proves (4), including the positive real prefactor.

On every spectral fiber $H_n$ is $g_\lambda$ times a fixed vector $C(\lambda)$, measurable for instance by testing against $g_\lambda$ on one compact $x$ interval. Where the projection is retained, integrate (4) with measure $\|C(\lambda)\|^2d\mu(\lambda)$. Tonelli makes a positive Laplace mixture for $E_{n,P}$. This argument first yields equality for almost every $x$. The Laplace mixture finite at any smaller $x$ bounds all its derivatives on a neighborhood of a larger one. Density of the set of equality and continuity of the Hilbert norm then give equality at every $x>X_A$. Strict sign of all derivatives follows from $D_{n,\lambda}(s)>0$ on $(0,\infty)$.

The unprojected field cannot be identically zero. Otherwise $w$ is a polynomial of degree at most $n-1$ in $y$ at every exterior $x$ under consideration, and $w\to1$ as $y\to\infty$ at each fixed $x$ forces $w=1$ on that open set. Unique continuation contradicts the true zero wall.

## The absorption flux and the limitation

For a single fiber,
\[
 x\Im(\bar g_\lambda g_\lambda')=
          \frac{nk}{2}\int_x^\infty |g_\lambda(s)|^2\,ds>0
\]
by (2) and the asymptotic at infinity. The same identity holds after projection, with the Hilbert pairing and the scalar energy $E_{n,P}$. In particular every quotient $g_\lambda'/g_\lambda$ has strictly negative real part and strictly positive imaginary part. These are features of the actual complete slices. With a real smooth Herglotz admixture in the sense of an additional entire illumination with smooth, possibly complex density, the incoming term in $w$ has phase $e^{-iky}$, so differentiation in $y$ no longer improves it. On an open angular cone where its coefficient is nonzero, $H_n$ then has order $(x+y)^{n/2-1}$ with nonzero leading magnitude and is not in $L^2(dx\,dy)$. The pure-end selection is essential and the R998 construction does not satisfy it.

The strict gap $\max_{\bar B}x>X_A$ follows from the strict interior containment and the absence of a positive local maximum of $x$ in free space. However the additional wall cuts only part of the complete $y$ lines. The prescribed $H_1$ is proportional to the appropriate normal component of the pressure there, not a second zero trace. Replacing this by zero or truncating the norm to a moving interval does not follow from (4).
