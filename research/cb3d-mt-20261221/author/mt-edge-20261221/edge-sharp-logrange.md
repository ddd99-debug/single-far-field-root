# A widening angular window at logarithmic flatness

Use all assumptions of **edge-sharp-log.md**, §1 including (L1), and put $\lambda(r)=e^{-d_0(\log r)^2}$.

**Theorem.** At a match, for some $c>0$, every $L\ge0$ admits $C_L$ such that
$$
        |H_n(r)|\le C_L r^L\lambda(r),
       \qquad 0<|n|r\le c\sqrt{\log(1/r)} .                      \tag{W1}
$$
This holds for sufficiently small $r>0$, uniformly in these frequencies. The order of choices is $c$ first, then $L$, then the cutoff on $r$. No condition (V1) on curvature is needed. This result with (L1) is complementary to **edge-sharp-moving.md** with no imposed rate.

## 1. The scale estimate for the true fields

Let $P$ be a point of the circular seam. In the fluid side of the analytic **reference** sheet for the first wall, use the smooth extension of the true total as in §2 of **edge-sharp-log**. Subtract $\mathcal T$ and write the difference as $Z_0$. In a fixed small neighborhood, with $t$ the distance to $P$, one has for every fixed order $j$
$$
               |\partial^j Z_0|\le C_j t^{-D_j}\lambda(t).       \tag{W2}
$$
The constants may be uniform along the seam. The same holds on the opposite reference fluid for the reflected extension. The point is to retain the same coefficient $d_0$ up to polynomial factors.

The trace on the analytic sheet and the equation residual with all fixed derivatives obey these estimates. Take the integral difference to the actual zero trace using (L1) and smoothness of the extension. For the residual use the gap argument in **edge-sharp-log**, §2. Here $|s|\le Ct$ in the collar, and $|s|^{-D}\lambda(|s|)$ increases for small $|s|$. Replacing $t$ by $Ct$ costs only polynomial factors. Lift the trace by keeping it constant in the analytic transverse coordinate. Subtract this lift, flatten the analytic sheet and localize by a smooth cutoff near $P$. The resulting flat function $v$ in a small half-ball is zero on the entire boundary, and solves a uniformly elliptic equation with analytic coefficients and right-hand side $f$ bounded by $Ct^{-D}\lambda(t)$, with analogous derivative bounds. The flattened radius can be used by comparability. Use divergence form with symmetric positive principal matrix and bounded analytic zeroth-order coefficient. Shrink the radius for coercivity by Poincaré.

Decompose $f$ by smooth shells at dyadic radii $t_j$ with fixed proportional widths. Let $v_j$ be the corresponding zero-trace solutions. The energy estimate gives $\|v_j\|_{H^1}\le C t_j^{-D'}\lambda(t_j)$, and $v=\sum v_j$. This series converges through every fixed order on a smaller half-ball avoiding the spherical rim, since fixed derivatives of the shell data still have polynomial losses only. Here the local Dirichlet estimates up to a flat bottom follow by testing tangential difference quotients with cutoffs and recovering second normal derivatives by the equation, iterating and using Sobolev embedding. In particular the sup norm of $v_j$ there is bounded by $C t_j^{-D''}\lambda(t_j)$. Out to a small fixed fraction of $t_j$ we use
$$
     |\partial^m v_j|\le C^{m+1}m!\,t_j^{-m-D''}\lambda(t_j)       \tag{W3}
$$
for all orders, increasing $D''$ if necessary.

Here are details of the factorial estimate. Rescale the homogeneous region to a fixed half-ball. Its coefficients have uniform bounds $C^{i+1}i!$ in derivative order $i$ by analyticity. Apply the cutoff energy estimate to tangential derivatives on nested concentric half-balls shrinking over a fixed width in $p+1$ equal steps. Write $A_j$ for the largest $H^1$ norm of such order $j$ derivatives on the $j$-th ball. For $1\le j\le p$ one obtains
$$
 A_j\le C(p+1) A_{j-1}
                +\sum_{i=1}^j \binom{j}{i} C^{i+1} i!\, A_{j-i}.
$$
Indeed the $L^2$ term before taking a gradient is bounded by $A_{j-1}$ on the preceding ball. Commutators involve gradients of lower derivatives times coefficient derivatives. Testing against the squared cutoff times the differentiated unknown gives the displayed bound by the quadratic inequality, with a cutoff derivative costing $C(p+1)$ and zero trace on the bottom. The recurrence gives $A_j\le(C_1(p+1))^j A_0$ by a geometric sum. Taking $p=j$ gives factorial estimates through one normal derivative on a fixed smaller ball. Solve for the second normal derivative in nondivergence form. Induction in total order $m$ and then normal count $l$ gives the $L^2$ bound $C_2 B^m D_1^l m! A_0$. Indeed when $i$ derivatives fall on a coefficient of the solved equation, $\binom{m-2}{i}i!(m-i)!\le m!$ applies, the remaining normal count is at most $l-1$, and the ratio to the claimed bound is at most $C_3 D_1^{-1}(C_3/B)^i$ after summing the finitely many equation terms. Increase $B$ and then $D_1$. Sobolev embedding after two more orders and rescaling give (W3).

All Taylor sections of $v$ at zero vanish. Subtract Taylor polynomials of order $m-1$ in the sum. For $t$ a small fraction of $t_j$ use (W3) on the remainder. For larger $t$ bound $v_j$ and the finite Taylor sum directly, at an extra exponential cost in $m$. Thus
$$
 |v|\le C^{m+1} t^m\sum_j t_j^{-m-D''}\lambda(t_j)
       \le C_4^{m+1} t^m\exp\big((m+D'')^2/(4d_0)\big).
$$
The last estimate is a Gaussian sum on a lattice of logarithmic radii. Take $m$ nearest to $2d_0\log(1/t)$ to prove (W2) in values. Fixed derivatives follow by the local estimates on balls or half-balls of radius comparable to $t$ away from the vertex, using the bounds on the residual and lift. Uniformity follows from the fixed rotational charts and smooth physical data.

Consequently the errors in (L3) and the residual in the reference sector, with each fixed derivative, are bounded by
$$
                     C_j t^{-D_j}\lambda(t)^2 .                  \tag{W4}
$$
For (L3) use Taylor at the reference wall: the first-order correction of the difference field is bounded by (W2) times $H$, and higher errors have at least two factors satisfying (L1) times ordinary bounded derivatives of the extension. This uses no estimate (W2) on the wrong side of the reference. For the equation residual in a gap take Taylor to second order at the true wall.

## 2. A weighted jump estimate with an adjustable outer radius

Write $T=\log(1/r)$, $N$ nearest to $3d_0 T$. We will use an outer disk of radius $A r$ in the parameter of (L7), choosing a large **fixed** $A$ after $L$, then making $r$ small. Suppose $1\le n$ and $nr\le c\sqrt T$, with $c\le1$. We repeat §§2–4 of **edge-sharp-log**. The full kernel bounds in the construction of (F4) on disks up to any fixed multiple of $A r$ are
$$
                      C\exp(C A n r)\le C_A r^{-1}
$$
for small enough $r$ depending on $A$. Indeed the ordered integral series is dominated by $\sum_j (CAnr)^{2j}/(j!)^2\le e^{2CAnr}$. A fixed number of derivatives costs only fixed powers of $r^{-1}$ by Cauchy on larger disks.

The pieces $C$ of (L7) and their fixed derivatives through order two therefore have bounds
$$
          C_A t^{-D}\lambda(t), \qquad t=|v|\le Ar.
$$
Their $\bar\partial$ errors have the stronger bound $C_A t^{-D}\lambda(t)^2$ by (W4), as do the jumps with two fixed tangential derivatives. The normal derivative jumps have the same bound by the $\bar\partial$ identities. In these statements $D$ is independent of $A$. To see this, apply the indicated kernel bounds to the real-slice path integrals and their residual errors in (L5). The endpoints and paths have radii at most a **fixed chart multiple of $t$** independent of $A$, so the losses in (W2),(W4) from changing that argument are fixed. The extra kernel losses $r^{-j}$ cost at most $A^j t^{-j}$. The differentiated (L6) errors along either exposed curve, with second variable on the same scale or in the disk of radius $C r$, also obey $C_A t^{-D}\lambda(t)^2$ at parameter $t$ by this argument. These fixed derivative bounds require only a finite enlargement of $D$.

For either $C$ or a first derivative subtract the jump correction of **edge-sharp-log**, §4. It and its first derivatives obey the bound with $\lambda^2$ after increasing $D$ independently of $A$. The corrected function $B$ satisfies
$$
 \frac{|B(v)|}{|v|^N}
  \le C_A\left((Ar)^{-N-D}\lambda(Ar)
             +\sup_{0<t\le Ar} t^{-N-D}\lambda(t)^2\right),
                   \qquad |v|\le Ar/2 .
$$
This follows by the Cauchy formula with area term, using flatness to remove the inner circle. The supremum is at $Ar$ for sufficiently small $r$ because $4d_0\log(1/(Ar))>N+D$. Thus it suffices to keep the first term and absorb the correction by the same bound. Relative to $r^{-N}\lambda(r)$ the first term costs at most $C_A r^{d_0\log A-D}$ by the choice of $N$. We obtain the following estimate for both instances of (L8) and their first derivatives, including their analogues on $g^*(s)$. For **any** fixed $K>0$ we can choose $A$ so that
$$
                 C_K \lambda(r)r^K (s/r)^N,
                        \qquad 0<s\le r,                         \tag{W5}
$$
is an upper bound. Here the second evaluation uses a parameter $is+O(s^2)$ or its conjugate. The resulting factor $(1+O(r))^N$ is bounded. The residual errors in (L6) with fixed derivatives also obey (W5) by the same supremum estimate with $\lambda^2$. We may choose $A$ once to cover all the finite losses used next.

## 3. Inversion with the integral gain

Use the coupled notation $Y=F_+$, $D_*=F_+-F_-$, $f=f_+$ of **edge-sharp-moving**, §5, with (V7). For a function of $g(t)$ and $w$ use the sup norm weighted by $(r/t)^p$ over $0<t\le r$, $|w|\le C_0 r$, with $p=N-4$ and $C_0$ fixed to contain the two Schwarz values. These norms are finite by ordinary flatness at the fixed $r,n,N$. Let $B_0$ denote the weighted norm of $f(g(t))$. In these norms integration over $0<\xi<t$ costs $r/(p+1)$, since $\int_0^t(\xi/r)^p d\xi=t(t/r)^p/(p+1)$. A fixed number of polynomial losses applied to the (W5) errors can be met by taking $K$ sufficiently large, as long as powers of $t^{-1}$ at zero total at most four. Below $E$ denotes a bound of size $C_L\lambda(r)r^{L+3}$, taking the initial $K$ larger if needed. Division by the simply vanishing difference of Schwarz arguments and one derivative together cost at most $t^{-2}$.

With $b_n=n^2 r^2/(p+1)$, (L6) gives
$$
 \|Y\|\le 2B_0+E,\qquad
 \|Y-f\|\le C b_n B_0+E,\qquad
 \|Y_w\|\le C n^2r B_0/(p+1)+E
$$
if $b_n$ is sufficiently small. For $D_*$ subtract (L6) evaluated at its first Schwarz argument to eliminate its unknown free term. Its integrand is $n\lambda_* Y+c_-D_*$. Consequently
$$
 \|D_*\|\le C n r^2 B_0/(p+1)+E,\qquad
 \|(D_*)_w\|\le C n r B_0/(p+1)+E ,
$$
absorbing a term of size $C b_n\|D_*\|$ first. All absorption constants are determined on the fixed chart by the coefficients, independent of the outer number $A$.

Finally take the divided difference of the two Schwarz instances for $D_*$ as in **edge-sharp-log**, §5. Differentiate in $t$ and divide by $n g'(t)$. The endpoint differs from $\lambda_*(0,0) f(g(t))$ by at most $C(r+b_n)B_0+E$ in weighted norm, since $(c_-/n)D_*$ costs $C b_n B_0+E$. For the integral term, the $w$ derivative of the integrand after division by $n$ costs
$$
            C(1+n^2r/(p+1))B_0+E.
$$
Integration costs $r/(p+1)$ once again, and derivatives of the interpolated Schwarz argument are bounded. It follows that
$$
            |\lambda_*(0,0)| B_0\le C(r+b_n)B_0+E .
$$
Since $\lambda_*(0,0)=-1/b^2$ and $p+1\sim3d_0 T$, a fixed sufficiently small $c$ in (W1) gives absorption. This proves the error estimate for all the quantities needed from (F4). Repeat on the conjugate parametrization, so both first-variable values in (F4) are covered. Evaluating at $t=r$ and using (L3), with a division by a simply vanishing factor, proves (W1) for positive frequencies and then by reality for negative ones.

## 4. A test with all frequencies moving

In the same meridian chart consider the actual graph prescription
$$
 H(s,\theta)=\sum_{m\ge2}e^{-d_0(\log m)^2}
         e^{-m|s|-1/(m|s|)}\cos(m\theta),\qquad H(0,\theta)=0 .
$$
This is a local shape test only. The graph is smooth flat at the seam and holomorphic in every fixed smaller positive radial sector, with angle strip proportional to $|s|$ there. To check (L1), put $t=m|s|$, $T=\log(1/|s|)$. The weight relative to $\lambda(|s|)$ is $\exp(-2d_0 T\log t-d_0(\log t)^2)$. For small $t$, the supremum against $e^{-1/t}$ **can cost $\exp(O(T\log T))$**, so (L1) at that exact $d_0$ does not follow. One must account for that cost. A version satisfying (L1) with a genuine lower bound in the window is obtained as follows.

Use instead the profiles
$$
 H(s,\theta)=\lambda(|s|)\sum_{m\ge2}
                   e^{-m|s|-1/(m|s|)}\cos(m\theta).              \tag{W6}
$$
All the assertions just made about smooth flatness and holomorphic sectors hold for this version as well, by normal convergence and real derivative estimates. Now a fixed derivative costs only fixed powers of $|s|^{-1}$ times $\lambda$, by summing the rapidly decaying profile and its derivatives at mesh $|s|$. Thus (L1) holds. Each fixed frequency is itself negligible relative to $\lambda$, so (L2) alone would allow that test. But at $s=1/m$ the coefficient of order $m$ has magnitude $\lambda(1/m)e^{-2}/2$. This contradicts (W1). Consequently (W6) cannot be the actual local graph of a true match with the stipulated jets. This does not prove that every angular spectrum compatible with smooth flatness is excluded.

## 5. The logarithm correction for the first profile in §4

The first profile of §4, with coefficients $e^{-d_0(\log m)^2}$ times the displayed scale factors, can also be ruled out by the same mechanism, with an adjusted weight. We give details because an uncorrected estimate at the endpoint would not justify this conclusion.

Set
$$
     \lambda_1(r)=\exp(-d_0 T^2+2d_0 T\log T),\qquad T=\log(1/r)>1 .
$$
If (L1) is imposed with $\lambda_1$ throughout, (W1) holds with $\lambda_1$ as well. Indeed the ratio at any fixed multiple of $r$ costs a polynomial, and the weight is increasing at small radii. The only adjustment in §1 is the lattice sum. For $m$ nearest $2d_0 T$ let $x=\log(1/t_j)$. On a sufficiently large half-line $x\ge x_0$, the exponent
$$
       (m+D'')x-d_0 x^2+2d_0 x\log x
$$
has second derivative at most $-d_0$. Its first derivative at $T$ is $O(1+\log T)$. The tangent quadratic upper bound at $T$ shows that the lattice sum is bounded by a constant times the exponential of its value at $T$ plus $O((1+\log T)^2)$ in the exponent. This added cost is absorbed by a polynomial in $r^{-1}$. The finite other terms cause no loss. After multiplication by $C^{m+1}r^m$ this proves (W2) with the new weight. In §2 the supremum of $t^{-N-D}\lambda_1(t)^2$ is still at the right endpoint for $N$ nearest $3d_0T$, since the logarithmic derivative changes by only $O(1+\log T)$ at that endpoint and has the same strict sign throughout. For fixed $A$, $\lambda_1(Ar)/\lambda_1(r)$ costs $r^{-2d_0\log A}\exp(O_A(1+\log T))$, sufficient for all choices of $K$. This proves the asserted variant.

For the first profile, put $t=m|s|$, $T=\log(1/|s|)$. When $t\le1$, the ratio of $e^{-d_0(\log m)^2-1/(2t)}$ to $\lambda(|s|)$ is at most
$$
           \exp(2d_0 T\log T+O(T)),
$$
by maximizing $2d_0 T\log(1/t)-1/(2t)$ on that interval. For $t\ge1$ the corresponding ratio is at most one. The remaining factors $e^{-t-1/(2t)}$ absorb all fixed polynomial losses in $t,t^{-1}$ from differentiating, and the mesh sum costs $O(|s|^{-1})$ after the corresponding external powers of $|s|^{-1}$. Thus the first profile satisfies (L1) with $\lambda_1$. At $s=1/(m\log m)$ the modulus of its $m$-th coefficient is
$$
       \tfrac12 e^{-d_0(\log m)^2-\log m-1/\log m}.
$$
Since $T=\log m+\log\log m$, $\log\lambda_1(s)=-d_0(\log m)^2+O((\log\log m)^2+1)$. The coefficient is therefore larger than $s^2\lambda_1(s)$ for large $m$, contrary to the variant of (W1). Multiplication of the $m$-th term by $(1-s^2)^{m/2}$ has no effect on this test: it tends to one at those samples and its fixed derivatives on a small real collar cost at most polynomial factors. This gives the same exclusion for the spherical scalar profile written using $\Re(\alpha_z+i\alpha_y)^m$, when that is the actual $H$ with $s=\alpha_x$. The assertion is about actual scalar heights and does not assume that an arbitrary embedded perturbation retains its modes under regraphing.

The full profile of §5 illustrates a limitation of (V3) taken by itself. Its $M_N$ in (V2) satisfies
$$
       \log M_N=N^2/(4d_0)+N\log N+O(N).
$$
For the upper bound put $t=m|s|$ in each term, use $\sup t^{-N} e^{-1/t}\le (N/e)^N$ and sum $m^N e^{-d_0(\log m)^2}$ by comparison on unit logarithmic intervals with a Gaussian. The lower bound follows from the coefficient nearest $\log m=N/(2d_0)$, $t=1/N$. For $m\le c/R_N$ the logarithm of $m$ is at most $\eta N/(4d_0)+O(\log N)$, strictly below the optimizer by a fixed multiple of $N$. The same supremum estimate with $N+L$ now gains $e^{-c' N^2}$ against $M_N$. Hence these coefficients indeed pass the test (V3) alone. The physical field estimate (W2) is what allows the wider window in this logarithmic regime.
