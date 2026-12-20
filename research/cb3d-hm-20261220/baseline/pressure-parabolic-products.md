# Transformed products in the nonlinear parabolic germ

Author derivation using [the parabolic construction](parabolic.md) and [the linear commutator estimates](pressure-parabolic-linear.md). This result changes the prescribed higher graph coefficients. It retains a fixed nonzero leading displacement at the same sixth degree and improves the factorial loss. It does not prove convergence at a fixed positive radius or realize an outgoing exterior field.

## 1. Prescription and conclusion

Keep the model phases, graph symmetry and missing harmonic coefficients of §§1–4 of parabolic.md. Set all free zero-trace harmonic additions of the corrections equal to zero. In the graph variable use
\[
                 z=t^{-1}\mathscr T^{-1}(Pb),
       \qquad b=\frac{\mathscr T(tz)}P ,
\]
where $\mathscr T$ acts separately by the signed-axis transform $T_n$ at frequency $n$, with $T_{-n}=T_n$. Fix an even integer $K\ge6$ and $\eta\in\mathbb R\setminus\{0\}$. Prescribe the even powers of $z$ to be exactly $\eta t^K\cos\varphi$. Start every unknown at index $K$. In particular
\[
                  b(t,\varphi)=\eta t^K\cos\varphi+O(t^{K+1}).
\]
The higher even powers of the **physical graph** $b$ are now outputs.

Put $g=K-1$. There are unique formal solutions with these choices, real and even in angle, satisfying both (140) to every order, with
\[
  \|b_k\|_{\ell^1}+\|z_k\|_{\ell^1}+
         \|h^{(1)}_k\|_{\ell^1}+\|h^{(5)}_k\|_{\ell^1}
                   \le C^k(k!)^{1/g},\qquad
            |n|\le\lfloor(k-3)/(K-3)\rfloor .                            \tag{PP1}
\]
Here the norm and support are in the angular Fourier variable. Constants can depend on $K,L,\eta$. The corresponding finite truncations at degree $N\ge K$ give actual local Helmholtz solutions uniformly bounded on disks of radius $c N^{-1/g}$ in both transverse coordinates with a fixed angular strip, and exponentially small boundary residual on the two graphs on disks of one-quarter that radius. In particular $K=6$ gives a fifth-root factorial and radius of order $N^{-1/5}$. Increasing $K$ changes the prescription and the constants are not uniform as $K\to\infty$. A [separate cubic coupling](pressure-parabolic-curvature.md) permits $K=2$ by changing the free second-phase harmonics.

## 2. The new linear rows

Write $A_n=T_n^{-1} t T_n$ and $\Gamma=Q/P$. In the coordinates of (141) the two equations are
\[
       h^{(1)}+z+N_1=0,\qquad
       h^{(5)}+\mathcal R z+N_5=0,\qquad
       \mathcal R_n z=t^{-5}\Gamma(A_n)(tz).
\]
The same $N_a$ as in (141) is evaluated with $b=\mathscr T(tz)/P$. By (PA6), for output index $j$ with $|n|\le j$, the shift $d\ge0$ of $\mathcal R_n$ costs at most $C^{d+1}$. The diagonal is one and shift one vanishes. In the differenced missing row at $j\equiv1\bmod4$, $j\ge9$, shift two has the positive coefficient (135). It solves for $z_{j-2}$ and the first row solves for $z_j$. At nonmissing indices determine the two $h$ terms after the corresponding $z$ is known. Below the start all terms vanish. In particular if $j-2<K$ but $j\ge K$ the differenced equation has no forcing at that level. All nonlinear terms have the index form (142), now including extra shifts from each $\mathscr T(tz)/P$. Those shifts are nonnegative. The earlier triangular order therefore remains valid.

For the estimates, keep the **common part and the difference** as separate unknowns:
\[
       h=h^{(1)},\qquad w=h^{(5)}-h^{(1)} .
\]
Use the first row and the difference row at all indices, including the nonmissing ones. Since $\mathcal R-I$ starts with shift two and nonlinear terms first enter at $j\ge2K-1$, $w$ starts at $K+2$. Assign grades
\[
       p(z_k)=p(h_k)=k-1,\qquad p(w_k)=k-3.
\]
All are at least $g=K-1$. The output at row $j$ has grade $p=j-1$ on the first row and $p=j-3$ on the difference row, irrespective of whether that row is missing. In fact the latter determines either $w_j$ or $z_{j-2}$. Unary losses are nonnegative. The identity from $h_j$ to $z_j$ and shift two from $w_j$ to $z_{j-2}$ have zero loss and neither can be followed immediately by another zero-loss unary term.

A product has the index
\[
        j=k+\sum_{\alpha=1}^r(\ell_\alpha-1)+d .
\]
For a correction $k$ is the index of $h_k$ or $w_k$ and $r\ge1$ is the number of graph inputs of indices $\ell_\alpha$. For a model term the coefficient is that of $u^r v^{k+a-r}$ in $H^{(a)}$, with $r\ge3$ and $k\ge1$. Here $d\ge0$ is the total extra shift, including transforms and analytic multipliers after their leading powers are removed. Write $D=p-\sum p_i$ for the loss from the children, and $e=0$ on the first row and $e=2$ on the difference row. Then
\[
 D=\begin{cases}
       d-e                &\text{for a common correction } h_k,\\
       d                  &\text{for a difference correction } w_k,\\
       k+d-1-e            &\text{for a model term}.
    \end{cases}                                                     \tag{PP2}
\]
Thus $D\ge-2$. For the common correction on the difference row, $d=1$ is impossible: none of the direct or inverse transforms or the multiplier $t/P$ has shift one. At $d=0$ one must use the cancellation in §4.

For counting and frequency support use the separate reduced grade $\bar p=p-2$, whose loss at an $m$-child node is $\bar D=D+2(m-1)\ge0$, since a product has at least two children. Every nonzero leaf is the prescribed graph input of grade $\bar p=K-3$ with angular frequency one in absolute value. Hence each unknown has frequency at most $\lfloor\bar p/(K-3)\rfloor$ in absolute value. This argument does not assume any analytic summability of a global exterior solution.

## 3. A mixed-frequency estimate

We need to avoid a repeated cost of order $p^{d/2}$ on the single largest child of a product. Throughout this section $M,q,d\ge0$ are integers, $n,\nu$ signed angular frequencies, and $s\ge0$ is a bound on $|n-\nu|$. Suppose
\[
                       |\nu|\le C_0(M+1).
\]
For each $\epsilon>0$ there is $C_\epsilon$ such that
\[
 \left|[t^{M+q+d}]T_n^{-1}\left(t^q T_\nu t^M\right)\right|
             \le C_\epsilon^{d+1}\exp(\epsilon(s+q)).                \tag{PP3}
\]
The dependence on $C_0,L$ is suppressed. The point is that the cost of $M$ itself has disappeared, and the exponential in $s+q$ is arbitrarily small.

### 3.1. The mismatch of the two frequencies

Let $U=T_n^{-1}T_\nu$, $N_n=1+|n|$, $\Delta=\nu^2-n^2$ and $Q_0(t)=(\sqrt L+t)^{-2}$. Intertwining gives
\[
                     [\partial_t^2,U]=\Delta Q_0(A_n) U .
\]
Use divided powers $e_j=t^j/j!$ as in (PA4). Write $u_{M,d}=[e_{M+d}]Ue_M$ and $r_{M,d}=[e_{M+d}]Q_0(A_n)e_M$. By (PA5) and ordinary multiplication of series in $A_n$,
\[
             |r_{M,d}|\le C^{d+1}(M+d+N_n+1)^d .
\]
Indeed a product with $q'$ copies has $q'+\sum d_i=d$, each copy contributes at most one extra power of $M+d+N_n+1$ beyond its $d_i$, and all decompositions have an exponential count. We have $u_{M,0}=1$, $u_{M,1}=0$, and for $d\ge2$,
\[
 u_{M,d}=\mathbf1_{M\ge2}u_{M-2,d}
            +\Delta\sum_{a=0}^{d-2}r_{M+a,d-2-a}\,u_{M,a}.
\]
Set $J=M+d$, $X=J+N_n+1$. In unrolling the recurrence with $l$ potential insertions, the $l$ indices of the $r$ factors sum to $d-2l$. There are at most $2^d$ such lists. The counts of ordinary descents by two before each insertion have sum at most $\lfloor J/2\rfloor$, since every step reduces the current total index. There are at most
\[
   \binom{\lfloor J/2\rfloor+l}{l}\le J^l/l!
\]
such choices because $2l\le d$. There is no descent choice after the terminal coefficient at shift zero. The estimate on $r$ remains valid with $X$ throughout the path. Thus for $d\ge2$ converting back to ordinary powers gives
\[
 \left|[t^{M+d}]Ut^M\right|
   \le C^{d+1}(X/J)^d
             \sum_{l\le d/2}\frac{(|\Delta| J/X^2)^l}{l!}.
\]
Here $J!/M!\ge(J/\exp(1))^d$. We have $|\Delta|\le s(|n|+|\nu|)\le C s X$ and $X/J\le C(1+s/J)$. For every small $\epsilon'>0$ the truncated exponential sum is bounded by $C_{\epsilon'}^d e^{\epsilon' s}$ by rescaling its argument. Also $(1+s/J)^d\le C_{\epsilon'}^d e^{\epsilon' s}$ since $d\le J$ and $\log(1+x)\le\epsilon' x+C_{\epsilon'}'$. This proves (PP3) at $q=0$, after reducing $\epsilon'$. Shifts zero and one were already specified.

### 3.2. Multiplication by an arbitrary power

Factor the general operator as $A_n^q U$. Consider $A_n^q$ on $t^{M'}$ for $M'\ge M$ at extra shift $d'$ above its inherent shift $q$. For $q\ge1$ a path has $q$ divided-power factors from (PA5) with nonnegative extra shifts $d_i$ summing to $d'$. We use the majorant in (PA5) with $u_0=1$ and $u_{d_i}\le C^{d_i}$ for positive shifts, enlarging $C$ once. Thus the path costs
\[
       C^{d'}(M'+q+d'+N_n+1)^{d'}
                   \prod_{i=1}^q (M_i+1)
\]
in divided powers, with $M_i$ the successive input powers along the path. Multiplication by $M'!/(M'+q+d')!$ cancels those $q$ distinct factors **exactly**. The remaining $d'$ factorial factors are at least the product of the first $d'$ integers after $M'$. If $d'>0$ this bounds the ordinary coefficient per path by
\[
       C^{d'}\left(1+\frac{s+q}{M'+d'}\right)^{d'}
                        \le C_{\epsilon'}^{d'}e^{\epsilon'(s+q)} .
\]
For $d'=0$ the coefficient is one. The number of paths is $\binom{q+d'-1}{d'}\le C_{\epsilon'}^{d'}e^{\epsilon'q}$ by the generating function $(1-z)^{-q}$ at a small fixed positive $z$. Combining the two factors of $A_n^q U$ and splitting the total shift into the two nonnegative shifts costs at most $d+1$ terms. This proves (PP3) after choosing $\epsilon'$ small.

In particular if $t^q$ in (PP3) is multiplied by a holomorphic function of norm $B$ on a fixed disk of radius $R$, the bound becomes
\[
                   B C_{\epsilon,R}^{d+1}e^{\epsilon(s+q)} .         \tag{PP4}
\]
Expand that function through degree $d$; the additional index in the exponential is at most $d$ and is absorbed into the base. No estimate depends on the absolute size of the input degree $M$.

## 4. Applying the mixed estimate to every product

For a product node let $m$ be its number of unknown children. Choose a child of maximal grade $p_0$, breaking ties by their order, and put $s=\sum_{i\ne0}p_i$. Thus $|n-\nu|\le s$ for the output frequency $n$ and the chosen child's frequency $\nu$. We claim the multiplier after summing its internal transform choices is bounded by
\[
 C_\epsilon^{D+m+1}e^{\epsilon s}
     \begin{cases}
       p^{r-1} &\text{for the common correction on the difference row at }d=0,\\
       p^r &\text{for every other correction},\\
       1 &\text{for a model term}.
     \end{cases}                                                     \tag{PP5}
\]
It is important that the $p^r$ is absent in the model case.

Indeed, in the exceptional term $d=0$ on the difference row all shifts vanish, the direct $u$ exponent is $r$ and the multiplier $t/P$ contributes its constant one. The normalized coefficient of $u^r v^{k+a-r}$ in the pre-transform harmonic polynomial, at a nonmissing index $k$, is
\[
             \binom{k+a}{r}
                    \frac{\cos((k+a-2r)\pi/4)}{\cos((k+a)\pi/4)} .
\]
The cosine ratio is unchanged on replacing $a=1$ by $a=5$. Both terms multiply the **same** $h_k$ and graph children. Their difference therefore costs at most $C^{r+1}p^{r-1}$ by
\[
       \binom{k+5}{r}-\binom{k+1}{r}=\sum_{j'=1}^{4}\binom{k+j'}{r-1}.
\]
Use zero binomials for out-of-range indices. Missing $k$ has $h_k=0$. This proves the exceptional estimate without taking absolute values before subtraction.

For the other terms, for a correction of harmonic degree $k+a$ choose an initial $u$ exponent $i\le r$ and a resulting exponent $r$ after the direct $u$ transform. The harmonic coefficient costs at most $\sqrt2\binom{k+a}{i}\le C^{i+1}p^i$. The direct $u$ transform from $i$ to $r$ costs at most $C^{r-i+1}p^{r-i}$ by the disk of radius comparable to $1/(1+|n_h|)$, where $n_h$ is the frequency of the correction. The remaining $v$ factor is $T_{n_h}t^{k+a-i}$. For a model term the factor is just $t^{k+a-r}$, with the original coefficient bounded by $C^{k+1}$ through analyticity. Its $k$ is controlled by $D$ in (PP2).

Before the final inverse transform the graph factors have the form
\[
     P(t)^{-r}\prod_{\alpha=1}^r T_{n_\alpha}t^{\ell_\alpha+1}
\]
times the unknown coefficients. A graph child thus has exponent $M_i=\ell_\alpha+1$ before its direct transform. A correction child has exponent $M_i=k+a-i$ as above, where $i$ in the latter expression denotes the chosen $u$ exponent. If a model term is used add its fixed exponent $k+a-r$. Let $M$ be the exponent of the maximal-grade child. Removing $T_\nu t^M$, the remaining factors are of the form $t^q G(t)$, where
\[
    q=\sum_{\rm other\ children}M_i-r
                      +\mathbf1_{\rm model}(k+a-r)\ge0 .
\]
For a chosen correction, the other graph powers are all at least seven. For a chosen graph in a correction term with $r=1$, the remaining correction power is at least $k+a-1\ge6$. With $r\ge2$ the $r-1$ other graph powers suffice. For model terms $r\ge3$. Thus this removal never creates a Laurent singularity. Also $q\le C(s+m+\mathbf1_{\rm model}k)$.

On a sufficiently small fixed disk of radius $R$ the function $G$ has norm at most $C^{m+1}e^{CRs}$. In fact the remaining direct transforms after dividing by their monomials have bounds $C e^{CR(1+|n_i|)}$ by the segment estimate in §2 of pressure-parabolic-linear.md, since the ratio of inner to outer powers has modulus at most one. The other factor $(t/P)^r$ costs at most $C^r$. Choose $R$ small depending on $\epsilon$. If the chosen child is a graph then $|\nu|\le M$. If it is a correction and $M\ge k/2$, we have $|\nu|\le2M$. Use (PP4) with a sufficiently small exponential constant. Its shift is the remaining part of $d$ after the $u$ shift. The factors involving $q$ are absorbed into the desired exponential in $s$ and into $C_\epsilon^{D+m+1}$. If instead the chosen child is a correction with $M<k/2$, then $r\ge i>k/2$ and $|\nu|<2r$. Directly use the fixed-disk bounds for $T_n^{-1}$ and $T_\nu$ after dividing out the leading powers, with $|n|\le2r+s$. This costs $C^{m+1}e^{C R(1+r+s)} R^{-d}$ up to a larger constant, also sufficient. In both cases the choices of $i$ cost at most $r+1$, and $d\le D+2$. This proves (PP5). Since all estimates are independent of individual Fourier assignments subject to their known supports, convolution in the angular $\ell^1$ norm costs only the product of the child norms.

## 5. Absorbing the secondary grades

For any such product with $p=D+\sum p_i$ and every $p_i\ge g$, one has
\[
      \frac{p!}{\prod_i p_i!}
         \ge C_g^{-(D+m+1)} p^{D+g(m-1)}\,e^{c_0 s},
                           \qquad c_0=(\log 2)/2 .                   \tag{PP6}
\]
To verify this put $q_i=p_i-g$ for $i\ne0$, and $b=p_0+\sum_{i\ne0}q_i=p-D-g(m-1)$. Factor the quotient as
\[
        \frac{p!}{b!}\,
        \frac{b!}{p_0!\prod_{i\ne0}q_i!}\,
        \prod_{i\ne0}\frac{q_i!}{(q_i+g)!}.
\]
The first factor is at least $(p/\exp(1))^{D+g(m-1)}$. In the second, successively adjoining $q_i$ to a previous sum $S\ge p_0\ge q_i$ costs a binomial $\binom{S+q_i}{q_i}\ge2^{q_i}$. The last product is bounded below by $\prod_{i\ne0}(q_i+g)^{-g}$, which costs at most $C_g^{m-1}\exp(c_0\sum q_i)$ in the denominator. Since $\sum_{i\ne0}q_i=s-g(m-1)$, the result follows.

At a correction node $m=r+1$. If $D\ge0$, then $D+g(m-1)\ge gr$. Otherwise it is the common correction at $d=0$ in the difference row, and $D+g(m-1)=gr-2\ge g(r-1)$, enough for the improved cost in (PP5). For a model node there is no $p^r$ to absorb and $D+g(m-1)>0$. Choose $\epsilon<c_0/g$. On dividing each unknown by $(p!)^{1/g}$ the multiplier (PP5) is now at most $C^{D+m+1}$. Linear terms have cost $C^{D+1}$ after normalization by the reduced linear bound in §2. The potentially singular first look-ahead diagonal was divided out there.

The rooted-tree count in §5.3 of parabolic.md applies using the reduced grade $\bar p=p-2$ with leaf grade $K-3$. Explicitly there are at most $\bar p/(K-3)$ leaves, fewer branching nodes than leaves and at most $\bar p$ positive-loss unary nodes. Zero-loss unary terms cannot repeat consecutively by §2. Thus there are $O(p)$ nodes. Ordered tree shapes have at most exponential count by balanced-parenthesis coding, and the nonnegative reduced losses $\bar D$ sum to at most $\bar p$ so also have exponential count by weak compositions. From the leaves and losses all grades are determined. Phase and unknown types have bounded cost per node. The model degree and transform shift at a model node have at most $C^{D+m+1}$ choices by (PP2). The maximal-grade child was chosen by a deterministic rule. The product of all normalized costs is bounded by $C^p$ since the sums of reduced losses, numbers of children and numbers of nodes are all $O(p)$. This proves the coefficient estimates for $z,h,w$ and hence for both $h^{(a)}$.

Reconstruct $b=\mathscr T(tz)/P$ **once**, with no iterative cost. A term at index $\ell\le k$ in $z$ has angular frequency $|n|\le(\ell-3)/(K-3)$; the fixed-disk bound for the transform after division by the leading power and the analytic multiplier $t/P$ give cost at most $C^{k+1}$ per coefficient. Enlarging the exponential base in (PP1) bounds this last sum. Angular support is unchanged by these last operators. This proves (PP1).

## 6. Truncations and limits

Keep the physical graph coefficients $b_k$ through $N$ and the correction traces $h_k^{(a)}$ through $N$. Apply the exact two direct transforms to the finite harmonic sums and divide by $\sqrt\rho$ as in §6 of parabolic.md. This gives actual Helmholtz solutions locally and retains the given leading graph coefficient as a function of angle. On disks $|u|,|v|\le c N^{-1/g}$ and a fixed small angular strip, the angular factors, normalized harmonic polynomial extension and direct transforms cost at most $C^{k+1}$ at index $k$. The estimate $(k!)^{1/g}N^{-k/g}\le1$ makes the series uniformly bounded by taking $c$ small. For the graph retain the first $K$ powers before summing; the remaining factor $(k!)^{1/g}N^{-(k-K)/g}$ is at most $k^{K/g}$, still allowing a geometric sum. Thus the graph is $O(|t|^K)$ there and substitution on a smaller disk is valid.

Omitting indices above $N$ cannot change a coefficient through degree $N+a$ in the physical trace of phase $a$, by the nonnegative shifts in the graph and correction products. On the disk $|t|\le c/(4N^{1/g})$ the uniform bound and the zero Taylor coefficients therefore give $C e^{-c'N}$ residual on each wall by symmetry. These are local, freely chosen fields. Their aperture still tends to zero, their residual need not vanish identically, and no construction here verifies the matching of the full exterior pressure under the prescribed incident plane.
