# Two radial derivatives, angular derivatives and variable radial scale

HM author calculation. This supplements the equal-degree argument in
hm-20261220/diamond-angles.md and uses the same notation for the
three-ray identity (D3) and the jets (D4) of diamond.md. Here the
degrees are $m<l$, both $2\bmod4$, and $u=A_1,\ v=A_2$.

## Comparison domain

Use either the real angular circle $\phi=\theta$ or a small complex
circle $\phi=\Phi(\theta)$ about a point of it as in diamond-angles
§2. The parametrization is analytic with nonvanishing derivative and
$uv\ne0$ on the circle. Take a nonzero analytic periodic function
$\rho(\theta)$ with values in a sufficiently narrow sector about the
positive real ray, and put
$$
 r=\rho(\theta)s,\quad 0<s<R,\quad D=s\partial_s,\quad
 \partial_\phi\big|_r=\Phi'^{-1}\left(\partial_\theta-
                       (\rho'/\rho)D\right).
$$
For the real circle $\rho$ may be any strictly positive real analytic
function. On a complex circle, its argument must be small enough to
use all traces and their prescribed radial strips, with a margin.
Then the estimates hold in a fixed complex neighborhood of
$(\log s,\theta)$.

Let $H$ be minus the common exposed graph on these angles supplied by
the simple root construction of diamond-angles §2. That argument uses
only that *each* leading coefficient is nonvanishing along the
continuation path. The orders need not agree. The two unique flat
roots agree first near a real interval by the common physical graph
and then along the path. The germ $H$ is nonzero by the same
two-real-zeros test there. Indeed if the trace at zero vanished
identically on a real interval, angular continuation would give zero
on the full circle. Wherever the physical flat graph differs from
zero, Taylor's formula and the second zero give
$$
 \partial_\xi w(0,t,\phi)=-h(t,\phi)\int_0^1(1-y)
                \partial_{\xi\xi} w(yh(t,\phi),t,\phi)\,dy.
$$
Taking all angular derivatives on those open sets and passing to an
accumulating angle after division by $t^{m-1}$ would kill every
derivative of $u$ there. This contradicts real analyticity.

Put $K=h(-r,\phi)$ on the buried side, $a=H(r,\phi)$,
$b_\pm=H(\pm ir,\phi)$,
$$
 Z=-i b_++i b_-,\qquad E=a+K-Z,\qquad X=2Z+E.
$$
The four inputs are single-valued, uniformly flat and holomorphic on
a strip about real $(\log s,\theta)$. The function
$H(\rho(\theta)s,\Phi(\theta))$ is holomorphic and uniformly flat in
$|\arg s|<\pi/2+\delta_1$ with $\delta_1>0$. Indeed the arguments of
$\rho$ may be chosen inside the strict margins of the original
sectors, shrinking angles and $s$ once. The kernel identity (D3)
persists by analytic continuation in $r$ and $\phi$, starting on
the original real angles. Its series is normally convergent on a
smaller strip for small radius, as also follows from the ordered
integral estimates below. In particular the angular change and radial
scaling are made *after* the identities at fixed original $r,\phi$.

## Selection of the large real weights

Let $\|\cdot\|_n$ denote $L^2(s^{-2n}ds/s\,d\theta)$ for $0<s<R$,
where $R=n^{-1-\epsilon}$, and $N$ the sum of the three norms of
$a,b_+,b_-$. There is a sequence $n_0\to\infty$ such that uniformly
for real $n_0\le n\le2n_0$,
$$
       (C/R)^n=o(N)n^{-j}
       \quad(C>0,\ j\text{ fixed}).
$$
This notation means $(C/R)^n n^j/N\to0$. Indeed apply the first
part of diamond-weight.md to one nonzero angular Fourier coefficient
of $H(\rho s,\Phi)$. It gives the lower bound
$n_0^{(1+2\epsilon)n_0}$ up to a fixed factor at $n_0$. Cutting the
norm at $R_n$ instead of $R_{n_0}$ costs at most $C R_n^{-n_0}$ on
the removed part by boundedness. On the retained part the gain is
at least $R_n^{-(n-n_0)}$, proving the assertion.

We always select weights with $|\sin(n\pi/2)|\ge c_*>0$.
The Mellin proof of diamond-weight.md §3 in $L^2_\theta$ gives
$\|Z\|_n\ge cN$ since the squared modulus of the homogeneous
multiplier is $4(\sin^2(n\pi/2)+\sinh^2(\pi\tau/2))$.
The Fourier endpoint error is $O(R^{-n})$ in this Hilbert norm.
Write $L_*=N+\|K\|_n$.

## Local strip bound at a variable radius

We need a joint strip in the two variables because a physical angular
derivative can contain a radial derivative after the change. Let
$F$ be one of the four inputs and $0<x\le1$. On each unit interval
$b\le y=-\log s\le b+1$, starting at $b_0=-\log R$ and then
$b=b_0+1,b_0+2,\ldots$, put
$$
 B_b=C_0 n(1+b),\qquad F_x(y,\theta)=e^{ny}F(xe^{-y},\theta).
$$
The supremum over constant imaginary shifts of size $\le 2/B_b$
in both variables of the $L^2(dy\,d\theta)$ norm on a slightly
enlarged unit interval is at most
$$
 C\|F_x\|_{L^2([b-1,b+2]\times\mathbb S^1)}
                    +C e^{-4n(b+1)} .                       \tag{V1}
$$
Here and below the real interval enlargement on the left can for
example be $1/4$ at each end.

For proof, $F_x$ is holomorphic on a fixed complex neighborhood of
the larger real box with sup at most $C e^{n(b+3)}$, uniformly in
$x$. After affine rescaling of the radial interval to $[-1,1]$,
substitute $\cos\eta$ for its variable and take the joint Fourier
series in $\eta,\theta$. The coefficients decay exponentially after
payment of this sup. Truncation at degree $\lfloor B_b\rfloor$ in
each variable gives a polynomial in the radial coordinate and a
trigonometric polynomial in angle.
 The truncation error is
$\le C e^{-4n(b+1)}$ even on a smaller fixed complex neighborhood
of the larger interval, for $C_0$ sufficiently large. This follows
directly from the cosine series on a fixed ellipse surrounding
$[-1,1]$.

For a polynomial of degree at most $B_b$, its $q$-th derivative
on a fixed interior interval costs at most $(C B_b)^q$ in $L^2$
relative to the original norm. Indeed for degree $j$ Legendre
polynomials $P_j$, the derivatives $P_j^{(q)}$ are orthogonal with
weight $(1-z^2)^q$ and their squared norm divided by
$\|P_j\|_2^2$ equals $(j+q)!/(j-q)!$ for $q\le j$. To check both
claims integrate by parts $q$ times. The symmetric operator
$(-1)^q\partial_z^q(1-z^2)^q\partial_z^q$ preserves each space of
polynomials of bounded degree, with this leading coefficient on
degree $j$, so it diagonalizes in the orthogonal basis. The
interior interval pays at most a fixed exponential in $q$.
Angular derivatives cost $B_b$ each by the Fourier basis. Taylor
summation proves the required estimate on the shifted interior
interval. Together with the truncation error this proves (V1).

Use Cauchy's formula on nested strips, with a small commensurate
real interval shrink. Each derivative of the input on these strips
costs $C j B_b$ if the strip losses are in $O(j)$ equal steps.
The same is true for the physical derivatives $D,\partial_\phi$
at fixed $r$ after weighting. In fact $D=-\partial_y$ on unweighted
functions and conjugation adds only $n$. The coefficients in the
change of variables are bounded analytic functions. A bounded
holomorphic multiplier costs its strip sup. This argument in
$L^2$ follows by integrating the Cauchy formula over shifted circles,
taking the norm inside, and using the real interval margins. Thus
no endpoint loss in $b$ is needed.

On summing squares over $b$ with bounded overlap, the main norm on
the right of (V1) costs
$$
 C x^n(\|F\|_n+C R^{-n}).
$$
This follows by changing $s$ to $xs$ on the radially enlarged union
$0<s< eR$. The same statement holds with the supremum of any
bounded positive scalar slab factors paid before summation. We use
the negligible second term of (V1) with its full exponential. Hence
it remains negligible after any fixed powers of $s^{-1},B_b$ and
the convergent sums below.

## Ordered kernels and subtraction

Put $m_1=m,m_2=l,\ A_1=u,A_2=v$, and
$$
 P_i=A_i^{-1}P A_i,\qquad b_i=B_i/A_i
             =-\frac{P A_i}{4(m_i+1)A_i}.
$$
Here $P_i$ is a conjugated operator, while $b_i$ is a function.
Divide the two instances of (D3) by $r^{m_i-1}A_i$. In order
$f(r),g(r),f(ir),f(-ir)$ the four normalized local values are
$$
 a(1+r^2b_i+O(r^3)),\quad K(1+r^2b_i+O(r^3)),\quad
 -i b_+(1-r^2b_i+O(r^3)),\quad i b_-(1-r^2b_i+O(r^3)).
$$
The remainders divided by $r^3$ are bounded holomorphic multipliers
on the smaller strips. The integral terms use these inputs at $rx$
with weight $x^{m_i-1}$ and the kernel conjugated by $A_i$.

For clarity, in each kernel with parameter $y'=\pm rx$ the part
containing $j\ge1$ factors of the potential has the factor
$$
       r^{2j}(1-x^2)^{j-1}.                              \tag{V2}
$$
The remaining action on shifted inputs costs $C^j B_b^{2j}$ in
(V1), including its return to the original box. Two extra $D$
derivatives cost at most an additional $C^j B_b^2$.
Indeed the first insertion is a single diagonal integration,
and each further insertion has one ordered integration in each
characteristic variable $(\pm r+y')/2,(\pm r-y')/2$. After scaling
to unit intervals the volume is at most $1/((j-1)!)^2$.
Each potential has bounded analytic coefficients on the indicated
strips and acts with at most two derivatives. The Cauchy bound
$(Cj B_b)^{2j+2}$ is absorbed by the ordered volume up to $C^j$.
The factor $r$ in $dy'$ gives exactly the power in (V2). Radial
derivatives of these factors add only polynomial losses in $j$,
absorbed by the same exponential base. In the original coordinates
the potential arguments are independent of $\phi$ at fixed $r$.
The pulled back operators are the stated conjugates, so the same
bounds hold after rescaling.

First use a single row. The full kernel costs
$O(R^2 B_{b_0}^2/n)$ in norm by geometric summation and the
$x^n$ moment. Indeed $|r|B_b\le C R B_{b_0}=o(1)$, and positive
powers of $s$ dominate the fixed logarithms. The local corrections
cost $O(R^2)$. It follows that
$\|E\|_n=o(L_*)$, so $L_*=O(N)$ and $\|X\|_n\ge cN$.

Subtract the two rows and divide by $r^2$. We claim
$$
 (b_1-b_2)X+\tfrac14(\mathcal I_mP_1-\mathcal I_lP_2)X=e,
 \qquad \sum_{j=0}^2\|D^j e\|_n=o(n)N.                    \tag{V3}
$$
Here $\mathcal I_m F(s)=\int_0^1 x^{m-1} F(sx)\,dx$.
The leading kernel with one insertion and constant potential has
the factor $r^2 P_i/4$ in the first pair of traces and its negative
in the second pair. Thus the leading integral uses $X=a+K+Z$,
precisely the same unknown as the first noncancelled local terms.

For details, write $B=B_{b_0}$. Each bound below multiplies
$O(N)$ and includes up to two extra $D$ derivatives.

* The local errors cost $O(R B^2)$.
* All $j\ge3$ terms of (V2), even without subtraction, cost
  $O(R^4 B^8/n^3)$. Keep two powers of $1-x^2$, integrate
  against $x^n$, and sum the remaining geometric series.
* Input corrections of order $(rx)^2$ for $j=1,2$ cost at most
  $O(R^2 B^4/n+R^4 B^6/n^2)$ without subtraction.
* At $j=2$ with uncorrected inputs the conjugation difference
  lowers the angular order by at least one. The other difference
  of dilation weights is bounded by $C(1-x)$. The two costs are
  $O(R^2 B^5/n^2+R^2 B^6/n^3)$. Indeed conjugation preserves
  the highest coefficient, also in the pulled-back coordinates.
* For $j=1$ beyond the constant potential one gains an extra $r$
  also after logarithmic differentiation. The same two savings
  under subtraction cost $O(R B^3/n+R B^4/n^2)$.

All bounds are $o(n)$ since $R=n^{-1-\epsilon}$ and
$B=O(n\log n)$. In taking slab suprema here, for each fixed
positive $q$ and fixed $p$, $e^{-qb} B_b^p$ is decreasing for
$b\ge b_0$ at large $n$. All estimates used the full angular
dependence of the inputs, including in the radial scaling.
This proves (V3).

## The differential constraint

Put
$$
 P=p L,\qquad p=2c^{-2},\quad L=\partial_\phi^2+\mu,\qquad
 \mu=k^2 a_{\rm rim}^2+1/4 ,
$$
where $c=\sqrt{a_{\rm rim}}$ is the geometric parameter of
diamond.md. Since $(D+m)\mathcal I_m=1$, applying
$-4uv(D+m)(D+l)/p$ in (V3) gives
$$
 \|\mathscr L X\|_n=o(n)N,\quad
 \mathscr L X=C(D+m)(D+l)X-(D+l)vL(uX)+(D+m)uL(vX),
 \quad C=\frac{vLu}{m+1}-\frac{uLv}{l+1}.                 \tag{V4}
$$
All physical angular derivatives commute with $D$ by the displayed
coordinate formula. Choose a fixed smooth cutoff equal to one for
$s<R/2$ and zero at $s\ge3R/4$ by scaling a fixed profile in $s/R$.
Replace $X$ by this cutoff times $X$. All its lost norms and extra
terms in (V4) are $O((2/R)^n)$ up to constants because each fixed
derivative of the inputs is bounded. Thus the same estimates hold
with a function supported in $0<s<R$, whose norm is at least $cN$.
The transform in $\log s$ after multiplication by $s^{-n}$
takes $D$ to $n+i\tau$ without boundary distributions. In particular
any uniform $L^2(d\theta)$ lower bound $c n$ for the transformed
operator contradicts (V4).
