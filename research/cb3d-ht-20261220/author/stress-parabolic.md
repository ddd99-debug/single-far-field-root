# Countertests of the parabolic-germ construction

Author-side checks of [parabolic.md](parabolic.md), §§1–6. No independent review verdict is given here. I find the stated formal nonlinearity and coefficient bounds consistent, including the low resonant collision and the two-degree look-ahead. A [separate linear parametrization](pressure-parabolic-linear.md) allows arbitrary analytic angular data for the leading curvature, with different free coordinates at higher orders. For the amended nonlinear prescriptions see [the transformed product estimates](pressure-parabolic-products.md) and [the cubic coupling](pressure-parabolic-curvature.md). These estimates control different specified data from the original nonlinear graph.

## 1. Geometry, inverse and collision

The gauge is essential. On a mode of order $n$, multiplication by $\sqrt\rho$ changes the cylindrical operator to $\partial_x^2+\partial_\rho^2+1+(1/4-n^2)/\rho^2$. The scale factor $S^2+T^2$ of the meridian metric splits this potential into exactly $V_n(u)+V_n(v)$. The reflection $x\mapsto-x$ swaps $S,T$ near the circle since both are positive. Symmetry in $u,v$ and evenness in $\varphi$ are extra conditions of this construction. For the gauged solutions the homogeneous terms are $uv$ and $u^5v+uv^5-(10/3)u^3v^3$ for the two stated phases. The gauge derivative in a shape derivative vanishes at the base zero trace. At the linear level the angular orders separate because the two base phases have order zero in angle.

For the signed integral transform, the endpoint coefficient at $-x$ is $2(K_x-K_t)(x,-x)$ even at negative $x$ if the integral is oriented. The diagonal coefficient is $V_n(x)+2(K_x+K_t)(x,x)$. The kernel equation is hyperbolic in $(x,t)$ with mixed derivative in the two characteristic coordinates given there. The inverse preserves both initial values. For $f_m=\mathcal T^{-1}t^m$,
\[
               f_m''=m(m-1)f_{m-2}+\sum_{q\ge0}v_{n,q}f_{m+q}.
\]
The terms on the right in increasing degree give precisely (137) after factorial normalization. At shift two, repeated descent in $m$ gives $v_n(\lfloor m/2\rfloor+1)$ in the normalized array, confirming both parities in (138).

A symmetric homogeneous harmonic polynomial of positive degree $j$ is a real multiple of $\Re(e^{-ij\pi/4}(u+i v)^j)$ since reflection about the bisector fixes exactly that direction. The trace factor $\cos(j\pi/4)$ is zero exactly at $j\equiv2\pmod4$. The two rows before relabeling are at degrees $4j+1$ of $S_1 b$ and $4j-3$ of $S_5 b$, the latter only for $j\ge1$. The first nontrivial collision thus gives one copy of $b_1=0$. At the next collisions, acting on the previous unknown of index $4j-1$ uses even input powers $4j$ and $4j+4$. Their shift-two difference is
\[
     -v_0/14+v_0/6+\frac{v_n}{2(4j+5)}-\frac{v_n}{2(4j+1)} ,
\]
which gives (135), positive for every $j\ge1$. Applying this formula at $j=0$ would introduce a nonexistent unknown of index $-1$.

In the majorant for (137), each potential step costs at most $D+1$ choices for the prior descent and potential indices of total size $d-2l$ cost at most $D^{d-2l}$, where $D=m+d$. There is no independent descent count needed after the last step reaches $d=0$, where the diagonal is fixed. The quotient by the last $d$ factorial factors gains $(e/D)^d$. Consequently (139) holds also when the potential index is large and the input index small. In the triangular recursion solving at $j'=4j-1$ uses the shift $d+2$, so the product bound requires $\lfloor(d+2)/2\rfloor\le d$ for $d\ge1$. Equality at $d=1,2$ is harmless with a sufficiently large exponential base. Directly,
\[
 \prod_{i=1}^j\left(1+\frac{1+n^2}{i+1}\right)
    =\frac{(j+2+n^2)!}{(2+n^2)!(j+1)!}
    \le\binom{j+1+n^2}{j}.
\]
This supports the Gaussian bound for the choice of free **even graph coefficients** in §3. It does not show that a Gaussian loss is necessary.

## 2. Indexing the nonlinear recursion

For the correction polynomial of degree $k+a$, let its $u$ exponent be $i$ before transformation. If the two direct shifts are $d_u,d_v$ and the postcomposition inverse shift is $d_0$, then $r=i+d_u$ and
\[
   j=k-i+d_v+\sum_{\alpha=1}^r\ell_\alpha+d_0
     = k+\sum_{\alpha=1}^r(\ell_\alpha-1)+d_u+d_v+d_0 .
\]
This checks in particular that adding degrees before graph composition does not double-count their cost. A correction term has $k\ge6$ and $r\ge1$, so both $k$ and the $\ell_\alpha$ are at most $j-5$. In the model term $k\ge1$ and $r\ge3$. The pure powers $u^0,u^1$ are absent in the nonlinear remainder by the zero trace and its linear subtraction, and $u^2$ vanishes by the equation on the whole axis. Each graph index at such a term is at most $j-10$. Thus neither phase creates a forward dependency via the look-ahead.

In the row at $j\equiv1\pmod4$ the diagonal $b_j$ cancels in subtraction, $b_{j-1}$ cannot appear at shift one, and $b_{j-2}$ has precisely (135). Consequently $b_{j-2}$ can be computed when its own index is reached, before $h_{j-2}^{(a)}$. At $j$ the first row fixes $b_j$ and the second then holds automatically. Below grade three the construction uses the prescribed zero initial terms, so the missing equations at $j=1,5$ add no inconsistency. The nonzero terminal coefficient at $k=6$ is $\eta\cos\varphi$ as a function of angle. It does have individual angular zeros.

## 3. Grade budget and rooted trees

At angular frequency $|n|\le j$ the raw shift-two coefficient in $S_a$ can grow linearly in $j$. It would be incorrect to apply the raw bound to the differenced equation and charge it only the reduced grade loss. The subtraction in (144) uses the identity
\[
   \ell_{m+2,d}
   =\frac{(m+2)(m+1)}{(m+d+2)(m+d+1)}\ell_{m,d}
       +\frac{\sum_{q=0}^{d-2}v_{n,q}\ell_{m+2+q,d-2-q}}
              {(m+d+2)(m+d+1)}.
\]
At $m=j-d+1$ the first multiplier minus one is $O(d/(1+j))$. The second summand already loses two shifts in every inverse coefficient and its potential growth is canceled by the denominator. Repeating at $m+2$ proves the one-power gain; terms multiplying a nondiagonal coefficient of $P/t$ or $Q/t^5$ have already spent at least two shifts. This covers $d=3$ too, which costs a reduced grade loss of one.

At a product node the grade losses are exactly those in §5.2. In the dangerous case of one graph factor on a correction, $r=1,e=2,d=0$ permits zero grade loss. It still has **two** children. In fact, if $m$ is the number of children,
\[
   D+3(m-1)-(2r+d)=
   \begin{cases}
       3r-e &\text{for a correction},\\
       k+3r-6-e &\text{for a model term}.
   \end{cases}
\]
The lower bounds are one and two, respectively. The factorial inequality of §5.3 follows by maximizing the product of child factorials at fixed sum with every child at least three, then bounding the geometric mean of the last $D+3(m-1)$ factors by $p/e_{\rm nat}$ from below, where $e_{\rm nat}=\exp(1)$. Its square root suffices for the cost $p^{r+d/2}$. The same argument at a unary node uses $\lfloor d/2\rfloor-1\le(d-2)/2$ in the subtracted row.

For (145), the direct $u$ transform on a monomial uses the kernel on $|u|\le c/(1+|n|)$ after division by the original power. The corresponding norm is uniformly bounded there, since on the integration segment the ratio of the inner power to the outer one has modulus at most one. The loss at shift $r-i$ is therefore at most $C^{r-i+1}p^{r-i}$. Together with the binomial cost $C^{i+1}p^i$ this costs $C^{r+2}p^r$. In $v$ either every intermediate input degree is at least $k/2$, allowing inversion of the unit triangular array at cost $C^q(1+k)^{q/2}$, or $r\ge i>k/2$, which absorbs the fixed-disk exponential $e^{C(1+|n|)}$ into $C_1^{r+1}$. The last inverse shift sees output degree $j+a\ge p$ and frequency at most $p$. This last frequency bound comes from the input grades before applying (145), not from a presumed analytic summability of all modes.

Each nonzero tree ends only at copies of $b_6$, of grade three and frequency $1$ in absolute value. The grade budget in fact gives
\[
                        |n|\le \lfloor p/3\rfloor
\]
by summing leaf frequencies. A zero-loss unary node is an $h$ passing directly to its simultaneous $b$; such a child cannot in turn be a zero-loss unary node. A zero-loss branching node remains counted by the leaf bound. The total node count is therefore $O(p)$. The grades are recovered from the leaves and node losses. One does not need an independent factor $p$ at every node for assigning an input index. In particular, at a model product node $k+d=D-2r+3+e$ has at most $C^{D+m+1}$ nonnegative splits. This confirms the exponential count after removing the square-root factorial. It does not imply ordinary convergence of the formal series.

## 4. The meaning of the truncation

On the shrinking bidisk of radius $c/\sqrt N$, the term at index $6\le k\le N$ obeys $\sqrt{k!}\,N^{-k/2}\le1$. To retain a visible factor $|t|^6$ in the graph use instead $\sqrt{k!}\,N^{-(k-6)/2}\le k^3$. The polynomial factor can be absorbed in the geometric sum after fixing $c$. Exact direct transforms applied to the finite input polynomials still solve the PDE. The omitted coefficient of index $>N$ in either unknown has first possible trace degree at least $N+1+a$, even after composition. Thus the residual has vanishing coefficients at least through $N+a$ for phase $a$, enough for the stated exponential estimate on the smaller concentric disk. The gauge is bounded and nonvanishing there. The two graphs retain locally independent normals near the circle for each truncation.

Neither the exact local Helmholtz equation nor the exponential boundary error identifies a global exterior solution for the prescribed plane. The shrinking domains and freely specified Cauchy coefficients are genuine limitations.
