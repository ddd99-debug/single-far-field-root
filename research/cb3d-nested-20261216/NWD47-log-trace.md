# NWD47-4. The sharp chart exponent and a critical pullback trace estimate

This statement is independent of regularity or convergence of the compact physical profile. Use the active degree-two infinite chart setting of NEN45-7 with the persistent ordinary compact member and the same cleared joint straight access. Rotate the endpoint to disk value one. Set $w=(1-X)/(1+X)>0$ on the access, $D(p)=1-Y(w)$ where $Y$ is the joint disk coordinate and $p$ physical log time. Write $w=w(p)$, $t=\phi(p)$ for the real return. Then $D(p)\to0$, $D(p)/w(p)\to\infty$ and both physical-to-chart log slopes are bounded above and below by positive constants. Thus $w$ and $D$ are each comparable to their values at the start of any fixed unit $p$ interval. In what follows $D$ denotes disk depth, not an oscillation norm.

For each sufficiently late cell $I=[p,p+1]$, uniformly in real $t$,
\[
  \big\|\log^+(1/|\phi(q)-t|)\big\|_{L^2(dq,I)}
                           =o\big(D(p)/w(p)\big).                   \tag{1}
\]
In particular the log of the reciprocal oscillation on any fixed smaller real interval or log disk satisfies this same little-oh bound. The statement also holds for the logarithm of $1/|Y(w(q))-\lambda|$ **after** normalizing this distance by $D(p)$ for real $\lambda$ at comparable disk depth.

## 1. A vanishing coefficient in the Blaschke product bound

If $t$ is a distance at least one from the image of the cell the assertion is automatic. Otherwise take $\lambda=X(t)$, the disk coordinate at physical log time $t$ on the same ray. Thus $1-\lambda\asymp D(p)$. Consider on the whole outer collar the bounded holomorphic function
\[
    B_\lambda(X)=
             \prod_{j=1}^2\frac{\lambda-Y_j(X)}{1-\lambda Y_j(X)} .
\]
It is single-valued across the true ramification by symmetry. Its modulus is bounded by one. In the half-plane chart $U(w)=-\log|B_\lambda(X(w))|$ is nonnegative superharmonic on a fixed half-disk $|w|<R,\Re w>0$. At any fixed sufficiently small positive $a<R/8$, first taking $p$ sufficiently negative,
\[
                  U(a)\le C\frac{1-\lambda}{1-Y(a)} .               \tag{2}
\]
The compact member costs only $C(1-\lambda)$ because it remains in a fixed disk. The joint member uses the real identity
$1-(\lambda-Y(a))/(1-\lambda Y(a))=(1-\lambda)(1+Y(a))/(1-\lambda Y(a))$
and positivity of the fraction as $\lambda\to1$.

Put $b=w(p)\ll a$. The positive real segment $w([p,p+1])$ lies in $[b,C_0 b]$ by the slope comparison. On a fixed enlargement of this segment in a real-direction disk with center proportional to $b$, radius proportional to $b$, and closure in the right half-plane, we have
\[
 \|U\|_{L^2([b,C_0 b],dw/b)}\le C_1(a/b)\,U(a),                      \tag{3}
\]
where $C_1$ is independent of $a,b,p,\lambda$. Here $C_1(a/b)$ means the product by $a/b$. One verification uses the disk of center $a$, radius $a$. It contains every such fixed enlargement for small enough $b/a$ and belongs to the half-disk. Jensen at $a$ bounds the number, with multiplicity, of zeros in the enlargement by $C(a/b)U(a)$, since each costs at least $c b/a$. Remove those zeros by the Blaschke factors of the disk of center $a$. The quotient has modulus at most one by the maximum principle, including in the case of no continuous boundary data by division by finitely many factors and taking smaller concentric circles. Its negative log modulus is nonnegative superharmonic on the disk and harmonic on the enlargement. The infimum there is at most $C(a/b)U(a)$ on a small disk about $b$, as follows from the circular mean inequality at $a$ at radius $a-b$: an arc of relative length $\gtrsim b/a$ lies in that small disk. A fixed Harnack chain then gives the same upper bound along the real segment. Each removed logarithmic factor has uniformly bounded $L^2(dw/b)$ norm there. Indeed for its zero $\zeta=O(b)$ its reciprocal at real $u\in[b,C_0 b]$ is bounded by $C b/|u-\zeta|$ by the disk formula. This proves (3).

On the real cell the quotient $|\lambda-Y|/(1-\lambda Y)$ is at most $C|\phi(q)-t|$ when this last difference is below one, by the log slope comparison. Its negative logarithm is bounded by $U$. The change of measure $dq\asymp dw/b$ is uniform on the cell. Combining (2)–(3) and dividing by $D(p)/w(p)$ gives a limsup bounded by $C a/(1-Y(a))$, with constants independent of $a$. Now send $a\downarrow0$, using precisely the infinite chart ratio. This proves (1).

## 2. A trace estimate without a sum over flat levels

Fix a bounded interval $J$ in translated late log time. For $r\to-\infty$ put
\[
  T_r=\{p:\phi(p)-r\in J\},\qquad d_c(p)=w(p)/D(p).
\]
The following unscaled critical trace estimate holds on the actual whole preimage set:
\[
 \int_{T_r} |F(\phi(p)-r)|^2 d_c(p)\,dp
                      \ \le\ o(1)\,\|F\|_{H^{1/2}(\mathbb R)}^2      \tag{4}
\]
for smooth test functions. The constant tends to zero independently of $F$. If the access endpoint is supporting, so the open right half-plane in the physical axial coordinate about that endpoint belongs to the physical domain, the weight $e^{p-\phi(p)}$ may replace $d_c(p)$.

To prove (4) partition the earlier ray into unit cells indexed by integers $j$, retaining cells meeting $T_r$. Let $d_j=d_c(j)$. On these cells $D(j)$ is comparable to the depth at physical time $r$ with common constants, and $d_c(p)\asymp d_j$. For $j<k$ we have $d_j/d_k\le C e^{-c(k-j)}$ by the input log slope. Consider the Hilbert space with measure $d_c(p)\,dp$ on $T_r$. The integral operator of kernel
\[
       1+\log^+(1/|\phi(p)-\phi(q)|)
\]
between the $j,k$ cell subspaces has norm at most
$o(1)\sqrt{d_jd_k}/\max(d_j,d_k)$. Indeed bound its Hilbert–Schmidt norm by applying (1) in the variable belonging to the larger depth ratio $d$, holding the other fixed. The bound is uniform as $\sup T_r\to-\infty$. Thus its cell matrix is dominated by $o(1)e^{-c|j-k|/2}$ up to a fixed constant. Discrete convolution gives the full operator norm $o(1)$. This argument avoids a false summation of the separate one-cell bounds over arbitrarily long flat plateaus.

For completeness use the homogeneous-looking but inhomogeneous norm with Fourier density $(1+\xi^2)^{1/2}$. Pair a test $F$ with the push of any $L^2(d_c\,dp)$ density. Its dual norm squared uses the kernel with Fourier transform $(1+\xi^2)^{-1/2}$, a positive constant times
\[
                       \int_0^\infty s^{-1}e^{-s-x^2/(4s)}ds .
\]
This follows from the gamma integral and the Gaussian Fourier transform. The kernel is bounded by $C(1+\log^+(1/|x|))$ by splitting at $x^2$ and one. First truncate the $s$ integral to compact intervals, apply the operator bound to the absolute densities, and then pass by increasing intervals on the Fourier side. This gives (4) by duality.

At a supporting endpoint the chart mapping the physical right half-plane to the right half-plane is holomorphic and positive on the ray (compose the disk uniformization with the indicated Möbius map). Schwarz–Pick gives $0<d\log w/dp\le1$ there. Hence $e^{p-\phi(p)}\le w(p)/w(\phi(p))\asymp d_c(p)$. This proves the final assertion. For general nonsupporting clearance the two weights need not compare in this direction.

These estimates control actual logarithmic pullbacks in chart depth. By themselves they do not regularize the pressure, assume no critical points, or exclude a further wall.
