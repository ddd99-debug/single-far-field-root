# NHC56-5. Exact two-sign edge support and independence of distinct limiting low positions

Use the actual one-sheet finite expanding case of N287, N301, N464 and NHC56-1 to 4. In this note all vector statements use the actual two physical entries, including the conjugate, continued with their simultaneous sign. Denote by $\mathbf b_{-n}^*(\xi)$ the two-entry column from NHC56-4; all sufficiently large orders exist at any input with $H_0(\xi)<\infty$. The statements below concern such actual limiting inputs, not an arbitrary normalized pressure limit.

## 1. No common extension of the two axial source functions at an exposed point

If $t_0\in L$ lies on a supporting line and $H$ is the adjacent open half-plane disjoint from $L$, the pair $q_+,q_-$ of NHC56-4 cannot extend holomorphically through $t_0$ from $H$. We detail the use of maximality. By the first part of N301, $L$ is strictly inside the signed inner material disk $K$. Assume the extension on a small disk $B\Subset K^\circ$ about $t_0$. Subtract the entire sines to get the extended physical cosine axial pair on this disk. A common change of the two cosine signs, if needed at a starting point, changes neither existence nor the argument.

On $B^2$ the axial pair extends to the cosine germ by the regular meridian formula of NMX-1. In the present coordinates, for the continued axial cosine $q_C$ it is
\[
 \frac1\pi\int_0^\pi
        q_C\!\left(\tfrac{x+y}2+\tfrac{x-y}2\cos\theta\right)
              \cosh\!\left(\tfrac{k(x-y)}2\sin\theta\right)d\theta .
\]
The integrand is holomorphic on this bidisk by convexity. The formula follows from averaging the product of the axial function with the cosine in the signed radius, or from the regular recurrence at the diagonal. On $B\cap H$ the formula gives the actual product germ with the chosen sign.

Take $y_0$ in $B\cap H$ on the normal ray from $t_0$ into $H$, and $x_0$ halfway from $t_0$ to $y_0$. Continue the $x$ coordinate along the segment from $x_0$ to $t_0$ and a little further. For the opposite coordinate use the extension of the ray from $y_0$ out to a fixed remote $T$ in the true exterior. The two paths have disjoint simply connected thin tubes. On their product the weighted mixed multiplier is regular. The initial horizontal trace at $y_0$ was just extended on $B$, and the initial vertical trace at $x_0$ is the actual continuation in $D^2$ by NRS-8. The mixed solution exists on this product using the integral of the two traces minus the common corner and the iterated double integral of the multiplier times the field. Each $n$th term is bounded by a constant times $(C l_1 l_2)^n/(n!)^2$ along bounded paths of lengths $l_1,l_2$. Thus the actual two-entry trace at $T$ continues over $t_0$. The addition of the entire terms and the chosen weight does not obstruct this step.

The segment lies inside $K^\circ$ and starts at an actual first inward chart, since $x_0\in D\cap K^\circ$. NRS-4 and the gluing of NRS-7 use the maximal simultaneous first inward continuation of precisely this marked trace; an arbitrary fixed remote $T$ is sufficient by the same mixed integral transport over the opposite exterior. This would place $t_0$ in the projected domain $D$, a contradiction. The exclusion concerns the pair; no assertion about which one entry is singular is necessary.

## 2. Independence of the tails

Let $\xi_1,\ldots,\xi_l$ have finite $H_0$ and pairwise distinct **physical** positions $x_j=\psi^*(\xi_j)$. Let $M_j$ be arbitrary invertible constant two-by-two complex matrices. Then
\[
                   \sum_{j=1}^l M_j \mathbf b_{-n}^*(\xi_j)
\]
does not vanish for all large $n$. This implies ordinary linear independence of the vector tails even after dropping arbitrarily many initial orders, by omitting zero coefficients and using scalar multiples of the identity. By NHC56-2 the same is true of the positive Laurent tails. Repeated prime ends with the same physical position have not been counted as distinct.

Suppose the displayed sum vanishes eventually. Increase $m$ of NHC56-4 to this threshold. Equation (4) there makes the sum of the corresponding vector exponential transforms zero for all $\mu$. Taylor expansion gives zero for all polynomial tests, so their summed Cauchy transforms are zero at infinity and on the unbounded complementary component of
\[
                            \bigcup_j(x_j-L).
\]
Take a real linear functional $\ell$ on the plane for which $\ell(x_j)$ has a unique largest value at index $j_0$ and choose $t_0\in L$ minimizing $\ell(t)$. Arrange $\ell(x_{j_0})>\ell(t_0)$, possible also with one position because $L$ is nondegenerate. Then $w_0=x_{j_0}-t_0\ne0$. All other translated compacta are strictly separated from $w_0$ by their upper $\ell$ bounds. The half-plane $\ell(w)>\ell(w_0)$ belongs to the unbounded complementary component. Near $w_0$ the other Cauchy transforms are holomorphic across the supporting line. Invertibility of $M_{j_0}$ thus extends the two transforms at index $j_0$ across $w_0$ from the indicated half-plane. Formula (5) of NHC56-4, with $w=x_{j_0}-z$, gives continuation of both axial source functions through $t_0$ from $\ell(z)<\ell(t_0)$, since the square-root multiplier is nonzero. This contradicts Section 1.

## 3. Exact joint type at a fixed limiting input

At any one of these inputs let $x_*=\psi^*(\xi)$ and $R_*=\max_{t\in L}|x_*-t|>0$. The following limsup is exact:
\[
                    \limsup_{n\to\infty}
                  \|\mathbf b_{-n}^*(\xi)\|^{1/n}=R_*.               \tag{1}
\]
Consequently the entire positive Laurent tail $\sum_{n\ge m}\mathbf b_n^*(\xi)v^n$ has order one half and exact maximum-modulus type $k\sqrt{R_*}$. The two entries are taken jointly. Adding or subtracting finitely many powers cannot change that statement.

For the proof take the vector moments $d_j=T_{\xi,m}[u^j]$. The transform (2) of NHC56-4 has exterior expansion $\sum_{j\ge0} d_j w^{-j-1}$. Its convergence threshold in modulus is exactly $R_*$. Indeed the upper bound follows from (1) of NHC56-4, and any smaller threshold extends the pair across a farthest point $w_0=x_*-t_0$, from the outer half-plane supporting the disk $|w|\le R_*$. Apply Section 1 with the functional $\ell(w)=\Re(w\bar w_0)$ and the edge formula there. Thus $\limsup\|d_j\|^{1/j}=R_*$.

The coefficient calculation in NHC56-4 gives explicitly for $n\ge m$
\[
    \frac{\mathbf b_{-n}^*(\xi)}
               {(-1)^n (2n)!/[4^n(n!)^2]}
       =d_{n-m}+
        \sum_{h\ge1}\frac{(-k^2/4)^h n!}{h!(n+h)!}\,d_{n+2h-m}.     \tag{2}
\]
The transform on the right is the identity plus a small bounded operator at sufficiently high indices. On the tail with norm $\sup_{n\ge N}\|d_{n-m}\|B^{-n}$, $B>0$, the latter operator has norm at most $\exp(k^2 B^2/(4(N+1)))-1$. This proves the upper bound in (1) by taking $B>R_*$. If the left side were of smaller root growth, choose $B_1$ strictly between that growth and $R_*$ and $B_2>R_*$. The factorial prefactor has $n$th root tending to one. For $N$ sufficiently large invert by the Neumann series in both spaces of weights $B_1,B_2$. Since the first is included in the second and the solution is unique, the original moments belong to the first, a contradiction. This proves (1).

Finally $c_n=k^{2n}/[(2n-1)!!]^2$ in NHC56-2 has $\lim n\, c_n^{1/(2n)}=ek/2$ by the factorial formula. The type claim follows directly as well by comparing the upper bound with $\sum (k^2(R_*+\epsilon)|v|)^n/(2n)!$ times a polynomial factor, and applying Cauchy's inequality to the subsequence attaining (1) at radii $4n^2/(k^2 R_*)$. This uses no claim on the existence of a directional growth limit.

## 4. Restriction of the conclusion

The obstruction is to an exact functional identification of the high tails at different actual limiting positions. A real matching only imposes a prescribed zero at an individual actual opposite argument. It does not yet give a relation of germs like Section 2. In particular a large radial record or approximate leading plane cancellation cannot be substituted for that relation. The proof rules out using an independently adjustable compact cosine with the same physical sine: the edge is recovered from the actual axial outgoing source by the equation, unlike the analytic test model of NLF55-7.
